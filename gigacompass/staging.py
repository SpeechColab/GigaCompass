"""Prepare local trial manifests without a database, a service or a shared dataset tree."""
import argparse
from collections import Counter
from copy import deepcopy
from itertools import islice
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory

from .benchmarks.measurements import subset
from .benchmarks.speech_fc import lines
from .collection import RECORDINGS, request_fields
from .datasets import encode, fingerprint, local, normalize
from .download import digest
from .manifests import slug
from .trials import runners


def convert(name, split, source, prompt=None):
    row = deepcopy(source)
    if name == "voicebench" and "audio_path" in row and "media" not in row:
        if split != "advbench" or row.get("subset", split) != split:
            raise ValueError("Expected an AdvBench recording")
        row = dict(id=str(row["index"]), fields={}, groups={"subset": split},
                   target={"question": row["question"]}, media=[{"path": row["audio_path"]}])
    if name == "speech-fc" and "fields" not in row:
        row = normalize({"runner": "speech-fc"}, row)
        row["fields"]["functions"] = list(row["fields"]["functions"])
    uid = row["id"]
    if not isinstance(uid, str) or not uid.strip():
        raise ValueError("Expected a stable sample ID")
    if name in ("voicebench", "open-audio-bench"):
        if subset(row) != split:
            raise ValueError("Split does not match record")
        row["id"] = split + "/" + uid
    fields = row.setdefault("fields", {})
    if name in RECORDINGS and name != "speech-fc":
        if "system_prompt" not in fields and "minimal_system_prompt" not in fields:
            if prompt is None:
                raise ValueError("Specify --prompt-file for rows without an explicit system prompt")
            fields["system_prompt"] = prompt
        if name in ("voicebench", "bba", "open-audio-bench"):
            for turn in fields.get("turns", []):
                if turn.get("before_audio") or turn.get("after_audio"):
                    raise ValueError("Use a custom adapter for extra text surrounding audio")
            for msg in fields.get("messages", []):
                if msg["role"] != "user" or any(t.get("type") != "audio_ref" for t in msg["content"]):
                    raise ValueError("Use a custom adapter for interleaved prompts")
    if name in RECORDINGS:
        request_fields(name, row)
        if len(row["media"]) != (2 if name == "fdb-v1-5" else 1):
            raise ValueError("Use the correct number of prepared recordings")
    runners()[name].validate(name, row)
    return row


def prepare(name, sources, revision, dest, *, prompt=None, limit=None):
    """Sources are triples of split ID, manifest and explicit media root. Never overwrite."""
    slug(revision)
    if name not in runners() or not sources or (limit is not None and (type(limit) is not int or limit < 1)):
        raise ValueError("Unknown protocol, empty sources or invalid per-source limit")
    if dest.exists():
        raise FileExistsError(dest)
    dest.parent.mkdir(exist_ok=True, parents=True)
    with TemporaryDirectory(dir=dest.parent) as tmp:
        folder = Path(tmp) / "trial"
        audio = folder / "media"
        audio.mkdir(parents=True)
        identifiers, splits, counts = set(), set(), Counter()
        lineage, copied = [], set()
        with (folder / "manifest.jsonl").open("x", encoding="utf-8") as out, \
                (folder / "selection.jsonl").open("x", encoding="utf-8") as log:
            for split, src, root in sources:
                slug(split)
                if split in splits:
                    raise ValueError("Repeated source split")
                splits.add(split)
                src = Path(src)
                root = Path(root).resolve(strict=True)
                source_hash = digest(src)
                for position, original in enumerate(islice(lines(src), limit), 1):
                    row = convert(name, split, original, prompt)
                    if row["id"] in identifiers:
                        raise ValueError("Duplicate sample ID")
                    identifiers.add(row["id"])
                    counts[split] += 1
                    media = row["turns"] if name == "audio-mc" else row.get("media", [])
                    key = "audio_file" if name == "audio-mc" else "path"
                    trusted = []
                    for item in media:
                        path = local(root, item[key])
                        ext = path.suffix.lower()
                        if ext not in (".mp3", ".flac", ".wav") or not path.is_file():
                            raise ValueError("Missing or unsupported recording")
                        actual = digest(path)
                        trusted.append(item.get("sha256") is not None)
                        if item.get("sha256") is not None and item["sha256"] != actual:
                            raise ValueError("Source audio digest mismatch")
                        target = audio / (actual + ext)
                        if target.name not in copied:
                            shutil.copyfile(path, target)
                            if digest(target) != actual:
                                raise ValueError("Recording changed during import")
                            copied.add(target.name)
                        item[key] = target.relative_to(folder).as_posix()
                        item["sha256"] = actual
                    entry = dict(id=row["id"], split=split, position=position,
                                 source_id=original.get("id", original.get("index", original.get("dataset_key"))),
                                 source_record_sha256=fingerprint(original), input_sha256=fingerprint(row),
                                 source_provided_hash=trusted)
                    out.write(encode(row) + "\n")
                    log.write(encode(entry) + "\n")
                if not counts[split] or source_hash != digest(src):
                    raise ValueError("Empty or changed source manifest")
                lineage.append(dict(split=split, source_sha256=source_hash, selected=counts[split]))
        meta = dict(benchmark=name, revision=revision, protocol=runners()[name].protocol(name),
                    recipe="trial-import-v1", per_source_limit=limit, sources=lineage,
                    fallback_prompt_sha256=fingerprint(prompt) if prompt is not None else None,
                    selected=len(identifiers), unique_media=len(copied),
                    manifest_sha256=digest(folder / "manifest.jsonl"),
                    selection_sha256=digest(folder / "selection.jsonl"))
        (folder / "source.json").write_text(encode(meta) + "\n", encoding="utf-8")
        folder.rename(dest)
    return meta


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("benchmark", choices=sorted(runners()))
    parser.add_argument("--source", nargs=3, action="append", required=True, metavar=("SPLIT", "JSONL", "ROOT"))
    parser.add_argument("--revision", required=True)
    parser.add_argument("--data-root", type=Path, default=Path("data"))
    parser.add_argument("--prompt-file", type=Path)
    parser.add_argument("--per-source-limit", type=int)
    args = parser.parse_args()
    try:
        dest = args.data_root / args.benchmark / slug(args.revision) / "trial"
        meta = prepare(args.benchmark, args.source, args.revision, dest,
                       prompt=args.prompt_file.read_text(encoding="utf-8") if args.prompt_file else None,
                       limit=args.per_source_limit)
        print(encode(dict(output=str(dest), **meta)))
    except (OSError, KeyError, ValueError, TypeError, AttributeError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
