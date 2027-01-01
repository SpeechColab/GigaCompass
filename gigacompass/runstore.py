"""Local, single-writer run directories with immutable per-attempt checkpoints."""
from contextlib import contextmanager
from datetime import datetime, timezone
from hashlib import sha256
import os
from pathlib import Path
import subprocess
import platform
from tempfile import NamedTemporaryFile, TemporaryDirectory

from .benchmarks.speech_fc import lines
from .datasets import encode, fingerprint, local, read
from .download import digest
from .manifests import slug


def now():
    return datetime.now(timezone.utc).isoformat()


def atomic(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=path.parent, delete=False, prefix=".writing-") as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(stream.name, path)


def put(path, value):
    atomic(path, (encode(value) + "\n").encode())


def jsonl(path, rows):
    atomic(path, "".join(encode(row) + "\n" for row in rows).encode())


def environment():
    package = Path(__file__).parent
    sources = {str(p.relative_to(package)): digest(p) for p in sorted(package.rglob("*.py"))}
    revision = None
    if (package.parent / ".git").exists():
        try:
            revision = subprocess.check_output(["git", "-C", str(package.parent), "rev-parse", "HEAD"],
                                               stderr=subprocess.DEVNULL, text=True, timeout=4).strip()
        except (OSError, subprocess.SubprocessError):
            pass
    return dict(python=platform.python_version(), platform=platform.system(), commit=revision,
                package_sha256=fingerprint(sources), dependencies="standard-library")


def seal(folder, names):
    return {n: digest(local(folder, n)) for n in names}


def verify_files(folder, manifest):
    for name, expected in manifest.items():
        if digest(local(folder, name)) != expected:
            raise ValueError(f"Run artifact changed: {name}")


@contextmanager
def writer(folder):
    # Advisory locks are released even if the process dies mid-request.
    import fcntl
    with local(folder, ".lock").open("a") as handle:
        try:
            fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise ValueError("Run already active") from None
        yield


def location(root, model, run_id):
    base = Path(root).resolve()
    run_id = slug(run_id)
    if list(local(base, "s2s/fdb-v3").glob("*/" + run_id)):
        raise ValueError("Run already exists. Resume or choose another ID")
    return local(base, f"s2s/fdb-v3/{model}/{run_id}")


def create(root, config, manifest, samples, inputs, parent=None):
    folder = location(root, config["model"]["id"], config["run_id"])
    folder.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=folder.parent) as tmp:
        stage = Path(tmp)
        put(stage / "config.yaml", config)  # JSON is a YAML subset.
        put(stage / "environment.json", environment())
        put(stage / "data_manifest.json", manifest)
        jsonl(stage / "samples.jsonl", samples)
        names = ["config.yaml", "environment.json", "data_manifest.json", "samples.jsonl"]
        for path in ("audio", "events", "inputs", "checkpoints", "cache"):
            (stage / path).mkdir()
        for i, data in enumerate(inputs):
            name = f"inputs/{i}.wav"
            if sha256(data).hexdigest() != samples[i]["media"][0]["sha256"]:
                raise ValueError("Input digest mismatch")
            atomic(stage / name, data)
            names.append(name)
        if parent:
            for name in ("checkpoints", "audio", "events"):
                for src in (parent / name).iterdir():
                    if not src.name.startswith("."):
                        atomic(stage / name / src.name, src.read_bytes())
            atomic(stage / "prior.jsonl", (parent / "judgments.jsonl").read_bytes())
            names.append("prior.jsonl")
        files = seal(stage, names)
        put(stage / "identity.json", dict(files=files, created=now(), identity=fingerprint(files)))
        stage.rename(folder)
    return folder


def checkpoint(folder, name, data):
    path = local(folder, "checkpoints/" + name + ".json")
    if path.exists():
        raise ValueError("Attempt already recorded")
    put(path, dict(record=data, sha256=fingerprint(data)))


def history(folder, samples):
    records = []
    for path in sorted(local(folder, "checkpoints").glob("*.json")):
        saved = read(local(folder, "checkpoints/" + path.name))
        data = saved["record"]
        if saved["sha256"] != fingerprint(data):
            raise ValueError("Damaged checkpoint")
        index = data["index"]
        if (index < 0 or samples[index]["id"] != data["id"]
                or data["sample_sha256"] != fingerprint(samples[index])
                or path.stem != f'{index:08}-{data["number"]:04}-{data["phase"]}'):
            raise ValueError("Mismatched attempt")
        verify_files(folder, data.get("files", {}))
        records.append(data)
    return records


def check(folder, include_outputs=True):
    record = read(local(folder, "identity.json"))
    if record["identity"] != fingerprint(record["files"]):
        raise ValueError("Invalid run identity")
    verify_files(folder, record["files"])
    config = read(folder / "config.yaml")
    if folder.name != config["run_id"] or folder.parent.name != config["model"]["id"]:
        raise ValueError("Unexpected run path")
    if include_outputs:
        history(folder, list(lines(folder / "samples.jsonl")))
        state = read(local(folder, "run.json"))
        if state["identity"] != record["identity"]:
            raise ValueError("Mismatched run")
        verify_files(folder, state["artifacts"])
        summary = read(local(folder, "summary.json"))
        if any(state.get(k) != v for k, v in summary.items()):
            raise ValueError("Run state differs from summary")
        if state["checkpoints"] != seal(folder, checkpoint_names(folder)):
            raise ValueError("Checkpoint set changed")
    return config


def checkpoint_names(folder):
    return [str(p.relative_to(folder)) for name in ("checkpoints", "cache")
            for p in sorted(local(folder, name).glob("*.json"))]


class StepCache(dict):
    """Only parsed, successful stage outputs are durable across interruptions."""
    def __init__(self, folder):
        super().__init__()
        self.root = local(folder, "cache")
        for path in self.root.glob("*.json"):
            saved = read(local(self.root, path.name))
            if saved["sha256"] != fingerprint([path.stem, saved["value"]]):
                raise ValueError("Changed stage checkpoint")
            super().__setitem__(path.stem, saved["value"])

    def __setitem__(self, key, value):
        put(local(self.root, key + ".json"), dict(sha256=fingerprint([key, value]), value=value))
        super().__setitem__(key, value)
