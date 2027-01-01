"""One-record FDB v3 connectivity diagnostic. Semantic scoring is deliberately absent."""
from collections import Counter
import hashlib
import json

from ..provider import Request, Response
from ..qwen_live import LiveError
from .speech_fc import lines

PROTOCOL = "fdb-v3-local-tool-probe-v1"


def validate(fields, target):
    if not isinstance(fields["system_prompt"], str) or not fields["system_prompt"].strip():
        raise ValueError("Missing system prompt")
    tools = fields["tools"]
    if not tools or not all(isinstance(t.get("name"), str) and isinstance(t["parameters"], dict)
                            for t in tools):
        raise ValueError("Invalid tool schema")
    calls = target["expected_tool_calls"]
    if not isinstance(calls, list) or not all(isinstance(c["function"], str) and
                                               isinstance(c["args"], dict) for c in calls):
        raise ValueError("Invalid tool reference")


def canonical(calls):
    return Counter((c["function"], json.dumps(c["args"], sort_keys=True, allow_nan=False))
                   for c in calls)


def evaluate(data, *, provider, replay=None, audio_root=None, limit=None):
    if (replay is None) == (provider is None) or limit != 1:
        raise ValueError("Select a provider or saved report and set --limit 1")
    row = next(lines(data), None)
    if not row:
        raise ValueError("No records")
    fields, target = row["fields"], row["target"]
    validate(fields, target)
    media, = row["media"]
    root = (audio_root or data.parent).resolve()
    path = (root / media["path"]).resolve()
    if not path.is_relative_to(root):
        raise ValueError("Expected local WAV")
    audio = path.read_bytes()
    if hashlib.sha256(audio).hexdigest() != media["sha256"]:
        raise ValueError("Audio SHA256 mismatch")
    request = Request(row["id"], audio, fields["system_prompt"], tuple(fields["tools"]))
    item = {"id": request.sample_id, "wav_sha256": media["sha256"],
            "schema_sha256": hashlib.sha256(json.dumps(fields, sort_keys=True).encode()).hexdigest()}
    if replay:
        saved = json.loads(replay.read_text(encoding="utf-8"))
        previous, = saved["cases"]
        if (saved["protocol"] != PROTOCOL or saved["benchmark"] != "fdb-v3"
                or any(previous[k] != v for k, v in item.items())):
            raise ValueError("Recording, tools or sample ID does not match the saved probe")
        if previous["status"] not in ("match", "mismatch"):
            raise ValueError("A failed attempt cannot be replayed as a prediction")
    try:
        result = Response(calls=tuple(previous["calls"])) if replay else provider.generate(request)
        if not isinstance(result, Response):
            raise ValueError("Expected Response")
        matched = canonical(result.calls) == canonical(target["expected_tool_calls"])
        item.update(status="match" if matched else "mismatch", calls=list(result.calls))
    except Exception as exc:
        item.update(status="error", reason=str(exc) if isinstance(exc, LiveError) else type(exc).__name__)
    errors = int(item["status"] == "error")
    correct = int(item["status"] == "match")
    return dict(benchmark="fdb-v3", protocol=PROTOCOL, eligible_for_leaderboard=False,
                mode="replay" if replay else "provider", diagnostic_only=True,
                semantic_pass_at_1=None, cases=[item],
                transport=getattr(provider, "evidence", {}),
                overall=dict(attempted=1, errors=errors, valid=1-errors, missing=0,
                             correct=correct, exact_calls=None if errors else bool(correct)))
