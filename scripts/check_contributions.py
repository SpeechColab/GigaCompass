"""Exercise additive PR checks on local Git objects in disposable repositories."""
import argparse
from contextlib import contextmanager
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from gigacompass.datasets import encode, fingerprint
from gigacompass.manifests import discover
from gigacompass.scaffold import create
from gigacompass.submissions import export
from gigacompass.trials import replay, runners


@contextmanager
def working_directory(path):
    previous = Path.cwd()
    try:
        os.chdir(path)
        yield
    finally:
        os.chdir(previous)


def propose(root, kind, invalid):
    with working_directory(root):
        if kind == "benchmark":
            path = create(kind, "local-asr", "asr", discover())
            if invalid:
                (path / "tests/sample.jsonl").write_text('{"id":"dup"}\n{"id":"dup"}\n')
        elif kind == "provider":
            path = create(kind, "local-control", None, discover())
            # A data-only reviewer must never import the proposed adapter.
            (path / "local_control.py").write_text("raise AssertionError('Do not import proposal')\n")
            spec = json.loads((path / "model.example.yaml").read_text())
            if invalid:
                spec["provider"] = "missing-provider"
            dest = root / "configs/models/local-control.yaml"
            dest.parent.mkdir()
            dest.write_text(encode(spec))
        else:
            report = replay("bba", *runners()["bba"].example("bba"))
            package = export(report, discover(), "gpt-live-1", {})
            if invalid:
                package["metrics"]["mean"] = 42
                del package["package_id"]
                package["package_id"] = fingerprint(package)
            dest = root / "submissions/s2s" / (package["package_id"] + ".json")
            dest.parent.mkdir(parents=True)
            dest.write_text(encode(package))


def check(kind, invalid):
    with TemporaryDirectory() as tmp:
        folder = Path(tmp)
        repo = folder / "proposal"
        repo.mkdir()
        env = {k: os.environ[k] for k in ("PATH", "SYSTEMROOT", "LANG") if k in os.environ}
        env.update(HOME=tmp, GIT_CONFIG_NOSYSTEM="1", PYTHONNOUSERSITE="1", PYTHONUTF8="1")

        def git(*args):
            return subprocess.check_output(["git", "-c", "user.name=Fixture", "-c",
                                            "user.email=fixture@example.org", *args],
                                           cwd=repo, env=env, text=True).strip()

        git("init", "-q", "-b", "fixture")
        git("commit", "--allow-empty", "-qm", "fixture base")
        base = git("rev-parse", "HEAD")
        propose(repo, kind, invalid)
        git("add", ".")
        git("commit", "-qm", "proposal")
        head = git("rev-parse", "HEAD")
        result = subprocess.run([sys.executable, "-B", "-m", "gigacompass.contributions",
                                 *(["--results-only"] if kind == "result" else []),
                                 "--repo", str(repo), base, head],
                                cwd=ROOT, env=env, capture_output=True, text=True)
        if invalid:
            if result.returncode != 2 or "Contribution rejected" not in result.stderr:
                raise RuntimeError("Expected rejection for " + kind)
            outcome = "rejected"
        else:
            if result.returncode:
                raise RuntimeError("Unexpected rejection for " + kind)
            obj = json.loads(result.stdout)
            if (obj["review"] != "pending" or obj["packages"] != int(kind == "result")
                    or obj["bundles"] != int(kind != "result")):
                raise RuntimeError("Unexpected review state")
            outcome = "pending"
        return dict(kind=kind, invalid=invalid, outcome=outcome, tree=git("rev-parse", "HEAD^{tree}"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    cases = [check(k, invalid) for k in ("benchmark", "provider", "result") for invalid in (False, True)]
    digest = sha256((ROOT / "gigacompass/contributions.py").read_bytes()).hexdigest()
    evidence = dict(scope="local-git-only", checker_sha256=digest, cases=cases,
                    workflow_trigger_verified=False, independent_review=False)
    if args.output:
        with args.output.open("x", encoding="utf-8") as out:
            out.write(json.dumps(evidence, indent=2) + "\n")
    print("Local Git review verified 3 pending proposals and 3 expected rejections")


if __name__ == "__main__":
    main()
