"""Immutable raw imports and separate deterministic, verified preparation recipes."""
from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory

from .audio import convert_wav
from .benchmarks.speech_fc import lines, read_case
from .catalog import ROOT
from .demo import silence
from .download import digest, download
from .manifests import RUNNERS, slug

# Frozen compatibility list for the four benchmarks with v1 caches before task isolation.
# New benchmarks always get a task namespace, even when prepared first.
_V1_CACHE_KEYS = {("s2s", "speech-fc"), ("s2s", "fdb-v3"), ("asr", "silence"), ("text", "greeting")}


def encode(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, allow_nan=False, separators=(",", ":"))


def fingerprint(obj):
    return hashlib.sha256(encode(obj).encode()).hexdigest()


def write(path, obj):
    path.write_text(encode(obj) + "\n", encoding="utf-8")


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def local(root, name):
    if not isinstance(name, str) or not name or "\\" in name or Path(name).is_absolute():
        raise ValueError("Expected a relative path")
    path = root / name
    if path.resolve() != path or ".." in Path(name).parts:
        raise ValueError("Expected a local path without symlinks or traversal")
    return path


def check_files(root, files):
    for name, expected in files.items():
        if digest(local(root, name)) != expected:
            raise ValueError(f"Cache SHA256 mismatch for {name}. Restore the source or use a new revision")


def normalize(spec, row):
    groups = dict(row.get("groups", {}))
    metadata = dict(row.get("metadata", {}))
    if spec["runner"] == "local":
        uid, fields, target = row["id"], row["fields"], row["target"]
        media = row.get("media", [])
        if not isinstance(fields, dict) or not isinstance(target, dict):
            raise ValueError("Local runner records need fields and target objects")
        if not isinstance(media, list) or len(media) != (1 if spec["input"] == "audio" else 0):
            raise ValueError("Expected one media item for audio, none for text")
    elif spec["runner"] == "fdb-v3-probe":
        from .benchmarks.fdb_probe import validate
        validate(row["fields"], row["target"])
        uid, media = row["id"], row["media"]
        fields = {k: row["fields"][k] for k in ("system_prompt", "tools")}
        target = {"expected_tool_calls": row["target"]["expected_tool_calls"]}
    elif spec["runner"] == "speech-fc":
        case = read_case(row)
        uid = case.uid
        groups["category"] = case.category
        fields = {"functions": case.tools}
        target = {"calls": [{"name": name, "arguments": args} for name, args in case.expected]}
        media = [{"path": case.wav, "sha256": case.digest}]
    else:
        uid = row["id"]
        fields = row.get("fields", row)
        target = {"text": row["target"]["text"] if "target" in row else row["expected"]}
        if not isinstance(target["text"], str):
            raise ValueError("Expected a text reference")
        if spec["input"] == "text":
            media = []
            fields = {"text": fields["text"]}
            if not isinstance(fields["text"], str):
                raise ValueError("Expected a text prompt")
        else:
            fields = {}
            media = row.get("media", [{"path": row.get("audio"), "sha256": row.get("sha256")}])
            if not isinstance(media, list) or len(media) != 1:
                raise ValueError("Expected exactly one audio input")
    if not isinstance(uid, str) or not uid.strip():
        raise ValueError("Missing sample ID")
    return dict(id=uid, fields=fields, target=target, media=media, groups=groups, metadata=metadata)


def import_source(spec, manifest, raw, audio_root, example):
    raw.mkdir()
    root = (audio_root or manifest.parent).resolve()
    target = raw / "records.jsonl"
    target.write_bytes(manifest.read_bytes())
    files = {"records.jsonl": digest(target)}
    for row in lines(target):
        if spec["input"] == "text":
            continue
        if example and row.get("silence") is True:
            continue
        item, = normalize(spec, row)["media"]
        name = item["path"]
        src = local(root, name)
        if src.suffix.lower() != ".wav" or not src.is_file():
            raise ValueError(f"Missing WAV {name}. Check the authorized dataset and audio root")
        if name not in files:
            dest = local(raw, name)
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(src.read_bytes())
            files[name] = digest(dest)
        if item.get("sha256") is not None and item["sha256"] != files[name]:
            raise ValueError(f"Source WAV SHA256 mismatch for {name}")
    return files


def transform(spec, raw, folder, source, recipe):
    folder.mkdir(parents=True)
    ids, subsets, files = {}, Counter(), {}
    with (folder / "records.jsonl").open("x", encoding="utf-8") as records, (
            folder / "transformations.jsonl").open("x", encoding="utf-8") as changes:
        for index, row in enumerate(lines(raw / "records.jsonl")):
            sample = normalize(spec, row)
            uid = sample["id"]
            if uid in ids:
                raise ValueError(f"Duplicate sample ID {uid}")
            ids[uid] = index
            groups = sample["groups"]
            subsets[groups.get("subset", groups.get("category", "all"))] += 1
            change = dict(id=uid, source_id=sample["metadata"].get("source_id", uid), index=index)
            if spec["input"] == "audio":
                item, = sample["media"]
                if item.get("type", "audio") != "audio":
                    raise ValueError("Expected one audio input")
                if source["origin"] == "example" and row.get("silence") is True:
                    data = silence(16000)
                    change["operation"] = "synthetic-silence"
                else:
                    change.update(operation="pcm16-mono", source_path=item["path"])
                    data = local(raw, item["path"]).read_bytes()
                audio = convert_wav(data, recipe["sample_rate"])
                change.update(audio.metadata())
                name = f"audio/{index:08}.wav"
                path = folder / name
                path.parent.mkdir(exist_ok=True)
                path.write_bytes(audio.wav)
                files[name] = change["sent"]["wav_sha256"]
                sample["media"] = [dict(type="audio", path=name, sha256=files[name])]
            else:
                change["operation"] = "text"
            records.write(encode(sample) + "\n")
            changes.write(encode(change) + "\n")
    if not ids:
        raise ValueError("Expected at least one sample")
    for name in ("records.jsonl", "transformations.jsonl"):
        files[name] = digest(folder / name)
    content = dict(source_sha256=fingerprint(source), recipe=recipe, files=files,
                   ids=list(ids), count=len(ids), subsets=subsets,
                   selection="all in input order, reject duplicate IDs", seed=None)
    write(folder / "manifest.json", dict(content, sha256=fingerprint(content),
                                        created_at=datetime.now(timezone.utc).isoformat()))


def locate(spec, root=None, revision="local", sample_rate=None):
    root = Path(root or os.environ.get("GIGACOMPASS_DATA_ROOT") or "data").expanduser().resolve()
    key = f"{slug(spec['id'])}/{slug(revision)}"
    task = slug(spec["task"])
    if (task, spec["id"]) in _V1_CACHE_KEYS:
        base = local(root, key)
    else:
        base = local(root, f".cache/{task}/{key}")
        # Reuse a third-party cache created before task isolation only for its original task.
        if spec.get("runner") != "local" and not base.exists():
            source = local(root, f"{key}/source.json")
            if source.is_file() and read(source).get("task") == task:
                base = source.parent
    recipe = dict(version="v1", sample_rate=sample_rate, task=spec["task"],
                  benchmark_version=spec["version"], runner=spec.get("runner"))
    name = "v1-native" if sample_rate is None else f"v1-{sample_rate}"
    return base, local(base, "prepared/" + name), recipe


def prepare(spec, *, root=None, revision="local", sample_rate=None, split="all",
            source_dir=None, data=None, audio_root=None, url=None, sha256=None,
            offline=False, example=False):
    if spec.get("runner") not in RUNNERS:
        raise ValueError("No dataset adapter for this catalog entry")
    if sample_rate is not None and (type(sample_rate) is not int or not 8000 <= sample_rate <= 192000
                                    or spec["input"] != "audio"):
        raise ValueError("Use a sample rate of 8000 to 192000 for audio only")
    base, folder, recipe = locate(spec, root, revision, sample_rate)
    identity = dict(task=spec["task"], benchmark=spec["id"], revision=revision, split=slug(split))
    supplied = sum(bool(x) for x in (data, source_dir, url, example))
    if supplied > 1 or (offline and supplied) or bool(url) != bool(sha256):
        raise ValueError("Choose one input or a verified offline cache. HTTPS ZIP requires --sha256")
    if audio_root and not (data or source_dir):
        raise ValueError("--audio-root requires local input")
    if example:
        if not spec.get("fixture") or spec["runner"] == "speech-fc":
            raise ValueError("For replay-only examples use evaluate --example")
        data = ROOT / "examples" / spec["fixture"]["data"]
    existing = base.exists()
    if existing:
        source = read(local(base, "source.json"))
        if source.pop("sha256") != fingerprint(source):
            raise ValueError("Invalid source metadata SHA256")
        if any(source[k] != v for k, v in identity.items()):
            raise ValueError("Cached dataset identity differs. Choose another revision")
        check_files(local(base, "raw"), source["files"])
        if url and (url != source["origin"] or sha256 != source["zip_sha256"]):
            raise ValueError("Source differs. Choose another revision")
    elif not supplied:
        raise ValueError("Cache missing. Use prepare with --source-dir, --data or --url and --sha256")
    reused = folder.is_dir()
    if offline and not reused:
        raise ValueError("Recipe not cached. Prepare it before using --offline")
    if not offline and (not reused or data or source_dir):
        base.parent.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(dir=base.parent) as tmp:
            stage = Path(tmp) / "dataset"
            stage.mkdir()
            raw = stage / "raw"
            if url and not existing:
                source_dir = Path(tmp) / "extracted"
                download(url, sha256, base.parent, source_dir)
            if source_dir:
                options = [source_dir / n for n in ("records.jsonl", "manifest.jsonl")
                           if (source_dir / n).is_file()]
                if len(options) != 1 or options[0].is_symlink():
                    raise ValueError("Provide exactly one records.jsonl or manifest.jsonl")
                data = options[0]
            if data:
                files = import_source(spec, data, raw, audio_root, example)
                current = dict(identity, origin="example" if example else url or "local",
                               files=files, zip_sha256=sha256)
                if existing and source != current:
                    raise ValueError("Source differs. Choose another revision")
                source = current
                write(stage / "source.json", dict(source, sha256=fingerprint(source)))
            if not reused:
                destination = stage / "prepared" / folder.name
                transform(spec, base / "raw" if existing else raw, destination, source, recipe)
                if existing:
                    destination.rename(folder)
                else:
                    stage.rename(base)
    manifest = read(local(folder, "manifest.json"))
    digest_id = manifest.pop("sha256")
    manifest.pop("created_at")
    if (fingerprint(manifest) != digest_id or manifest["source_sha256"] != fingerprint(source)
            or recipe != manifest["recipe"]):
        raise ValueError("Cache manifest mismatch. Restore the cache or choose another revision")
    check_files(folder, manifest["files"])
    return dict(identity, records=str(folder / "records.jsonl"), sha256=digest_id,
                count=manifest["count"], recipe=folder.name, reused=reused)
