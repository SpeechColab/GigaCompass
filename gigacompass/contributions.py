"""Inspect additive contributions as data using the trusted base revision."""
import json
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

from .catalog import DEFAULT_TASK
from .manifests import discover, read, unique
from .submissions import validate

ALLOWED = re.compile(
    r"(?:configs/models/[\w.-]+\.yaml|configs/providers/[\w-]+/(?:[\w.-]+|tests/[\w.-]+)"
    r"|tasks/[\w-]+/(?:task\.yaml|benchmarks/[\w-]+/(?:[\w.-]+|tests/[\w.-]+))"
    r"|submissions/s2s/[0-9a-f]{64}\.json)")
SENSITIVE = re.compile(
    r"(?:gh[pousr]_[\w-]{16,}|github[_]pat_[\w-]{16,}|sk-[\w-]{15,}|-----BEGIN [A-Z ]*PRIVATE KEY"
    r"|https?://[^/\s]+:[^/\s]+@|(?<!\w)(?:api[_-]?key|password|authorization|access[_-]?token|secret)"
    r"""["']?\s*[:=]\s*["']?(?!\*{4})[^\s"']{6,}|/(?:mnt/workspace|cpfs_fun|home|Users|root)/)""",
    re.IGNORECASE)
LIMIT = 16 * 1024 * 1024


def require(condition, message):
    if not condition:
        raise ValueError(message)


def inspect_file(name, data):
    require(ALLOWED.fullmatch(name) and ".." not in name and not Path(name).name.startswith("."),
            "Only additive benchmark, provider, model and package paths are accepted")
    require(Path(name).suffix in (".py", ".yaml", ".json", ".jsonl", ".md"), "Unsupported contribution type")
    require(0 < len(data) <= LIMIT, "Empty or oversized file")
    text = data.decode("utf-8")
    require("\0" not in text and not SENSITIVE.search(text), "Unexpected private content")
    if name.endswith((".yaml", ".json", ".jsonl")):
        # Contribution manifests use the JSON subset. Do not load YAML extensions or imports.
        for item in text.splitlines() if name.endswith(".jsonl") else [text]:
            value = json.loads(item, object_pairs_hook=unique)
            require(isinstance(value, dict) and not SENSITIVE.search(json.dumps(value, allow_nan=False)),
                    "Review metadata and remove credentials or private paths")


def check_files(items, *, results_only=False):
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        changed, bundles, packages = set(), set(), []
        size = 0
        for name, data in items:
            size += len(data)
            require(size <= 4 * LIMIT and len(changed) < 500, "Split this contribution into smaller reviews")
            inspect_file(name, data)
            require(name not in changed, "Duplicate path")
            changed.add(name)
            path = root / name
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_bytes(data)
            if name.startswith("submissions/"):
                packages.append(path)
            elif "/benchmarks/" in name:
                bundles.add(("/".join(name.split("/")[:4]), "benchmark"))
            elif name.startswith("configs/providers/"):
                bundles.add(("/".join(name.split("/")[:3]), "provider"))
        require(changed, "Empty contribution")
        if results_only or packages:
            require(len(changed) == len(packages) == 1,
                    "Submit exactly one new result package, with no other files")
        for folder, kind in bundles:
            for member in ("README.md", kind + ".yaml", "tests/test_offline.py"):
                require(folder + "/" + member in changed, "Missing " + member)
            if kind == "benchmark":
                fixture = root / folder / "tests/sample.jsonl"
                expected = root / folder / "tests/expected.json"
                require(fixture.is_file() and expected.is_file(), "Missing sample or expected scores")
                samples = [json.loads(row) for row in fixture.read_text(encoding="utf-8").splitlines()]
                require(len({s["id"] for s in samples}) == len(samples) > 0, "Duplicate fixture ID")
                require(read(expected), "Missing expected metrics")
        registry = discover(root, task=DEFAULT_TASK if packages else None)
        for path in packages:
            package = validate(read(path), registry)
            require(path.stem == package["package_id"], "Submission name mismatch")
            require(package["origin"] != "simulation" and package["model"] != "offline",
                    "Simulation and offline fixtures are local only. Use a provider run or recorded replay.")
            if package["benchmark"] == "fdb-v3":
                require(package["coverage"]["valid"] == package["coverage"]["planned"] and
                        all(row["semantic"] for row in package["cases"]),
                        "FDB v3 requires a complete selection with semantic judgments")
        return dict(files=len(changed), bundles=len(bundles), packages=len(packages), review="pending")


def additions(repo, base, head):
    def git(*args):
        return subprocess.check_output(["git", "-C", str(repo), *args])

    def tree(rev):
        require(re.fullmatch("[0-9a-f]{40}", rev), "Use a pinned commit ID")
        files = {}
        for entry in git("ls-tree", "-rz", "--full-tree", rev).split(b"\0"):
            if entry:
                meta, name = entry.split(b"\t", 1)
                files[name.decode("utf-8")] = meta.decode("ascii").split()
        return files

    before, after = tree(base), tree(head)
    require(all(after.get(k) == v for k, v in before.items()),
            "Existing files changed. Use a separate maintainer review")
    for name in sorted(after.keys() - before.keys()):
        mode, kind, oid = after[name]
        require(mode == "100644" and kind == "blob", "Regular text files only")
        require(int(git("cat-file", "-s", oid)) <= LIMIT, "Contribution file too large")
        yield name, git("cat-file", "blob", oid)


def main():
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results-only", action="store_true")
    parser.add_argument("base")
    parser.add_argument("head")
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    args = parser.parse_args()
    try:
        print(json.dumps(check_files(additions(args.repo, args.base, args.head),
                                     results_only=args.results_only)))
    except (TypeError, ValueError, KeyError, OSError, AttributeError, OverflowError, RecursionError,
            subprocess.CalledProcessError):
        parser.error("Contribution rejected. Check paths, content, metadata, references and scoring.")


if __name__ == "__main__":
    main()
