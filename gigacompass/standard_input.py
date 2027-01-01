"""Local six-field manifests shared by task runners. No source import or network access."""
import hashlib
import io
import json
from pathlib import Path
import wave

from .collection import audio_bytes
from .datasets import encode, local
from .manifests import unique

KEYS = {"id", "fields", "target", "media", "groups", "metadata"}


def check_audio(root, item):
    path = local(root, item["path"])
    if path.suffix.lower() not in (".wav", ".mp3", ".flac") or not path.is_file():
        raise ValueError("Expected a local WAV, MP3 or FLAC file")
    data = path.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if item.setdefault("sha256", digest) != digest:
        raise ValueError("Audio SHA256 mismatch")
    # Check source properties before the provider's downmix and resampling.
    try:
        with wave.open(io.BytesIO(data)) as reader:
            channels, _, rate, frames, _, _ = reader.getparams()
    except (wave.Error, EOFError):
        try:
            import soundfile
        except ImportError:
            raise ValueError("Install gigacompass[codecs] or supply PCM WAV files") from None
        with soundfile.SoundFile(io.BytesIO(data)) as reader:
            channels, rate, frames = reader.channels, reader.samplerate, reader.frames
    if not frames or not 8000 <= rate <= 192000:
        raise ValueError("Empty WAV or invalid sample rate")
    for key, expected in (("bytes", len(data)), ("sample_rate", rate), ("channels", channels),
                          ("duration_ms", round(frames * 1000 / rate))):
        actual = item.setdefault(key, expected)
        if type(actual) is not int or abs(actual - expected) > int(key == "duration_ms"):
            raise ValueError(f"Audio {key} mismatch")
    audio_bytes(path, item)
    return path


def validate(data, check_row, audio_root=None):
    """Return validated manifest rows and paths, preserving order and original labels."""
    data = Path(data)
    if data.is_dir():
        data = data / "manifest.jsonl"
    root = (audio_root or data.parent).resolve()
    rows, paths, seen = [], [], set()
    with data.open(encoding="utf-8-sig") as source:
        for number, line in enumerate(source, 1):
            try:
                row = json.loads(line, object_pairs_hook=unique)
                encode(row)  # Reject non-finite JSON numbers.
                if not isinstance(row, dict) or set(row) != KEYS:
                    raise ValueError("Expected exactly id, fields, target, media, groups, metadata")
                uid = row["id"]
                if not isinstance(uid, str) or not uid.strip() or uid in seen:
                    raise ValueError("Missing or duplicate sample ID")
                seen.add(uid)
                if not all(isinstance(row[k], dict) for k in ("fields", "groups", "metadata")):
                    raise ValueError("fields, groups and metadata must be objects")
                if not isinstance(row["media"], list) or not all(isinstance(m, dict) for m in row["media"]):
                    raise ValueError("Expected an array of media objects")
                check_row(row)
                paths.append([check_audio(root, item) for item in row["media"]])
                rows.append(row)
            except (KeyError, AttributeError, IndexError, TypeError, ValueError, RuntimeError, OSError,
                    ImportError, EOFError, wave.Error) as exc:
                raise ValueError(f"{data} line {number}: {exc}") from None
    if not rows:
        raise ValueError("Empty manifest")
    return rows, paths
