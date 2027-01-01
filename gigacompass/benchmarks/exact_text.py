"""Small offline adapter test for text and WAV requests. Scores are diagnostic."""
import json

from ..demo import silence
from ..provider import Request, Response


class FixtureProvider:
    @classmethod
    def from_model(cls, configuration):
        if configuration["model"] != "fixed-response" or configuration["revision"] != "1":
            raise ValueError("Unknown fixture model")
        return cls()

    def generate(self, request):
        return Response(text="" if request.audio_wav is not None else "hello")


def request_for(case, modality, root):
    uid = case["id"]
    if not isinstance(uid, str) or not uid or not isinstance(case["expected"], str):
        raise ValueError("A sample needs an ID and text reference")
    if modality == "text":
        if not isinstance(case.get("text"), str):
            raise ValueError("Missing text input")
        return Request(uid, None, case["text"])
    if case.get("silence") is True:
        wav = silence(16000)
    else:
        clip = (root / case["audio"]).resolve()
        if not clip.is_relative_to(root) or clip.suffix.lower() != ".wav":
            raise ValueError("Expected a local WAV")
        wav = clip.read_bytes()
    return Request(uid, wav, "")


def evaluate(spec, data, *, provider, replay=None, audio_root=None, limit=None):
    if replay or not provider or (limit is not None and limit < 1):
        raise ValueError("Use a provider and a positive limit for exact-text")
    root = (audio_root or data.parent).resolve()
    cases = [json.loads(line) for line in data.read_text(encoding="utf-8").splitlines() if line.strip()]
    for case in cases:
        if "fields" in case:
            case["expected"] = case["target"]["text"]
            if spec["input"] == "text":
                case["text"] = case["fields"]["text"]
            else:
                media, = case["media"]
                case["audio"] = media["path"]
    if not cases or len({c["id"] for c in cases}) != len(cases):
        raise ValueError("Provide unique sample IDs and at least one sample")
    outcomes = []
    for sample in cases[:limit]:
        request = request_for(sample, spec["input"], root)
        try:
            response = provider.generate(request)
            if not isinstance(response, Response) or not isinstance(response.text, str):
                raise ValueError("Expected a text response")
            status = "match" if response.text == sample["expected"] else "mismatch"
        except Exception:
            status = "error"
        outcomes.append({"id": request.sample_id, "status": status})
    errors = sum(r["status"] == "error" for r in outcomes)
    correct = sum(r["status"] == "match" for r in outcomes)
    valid = len(outcomes) - errors
    return {
        "task": spec["task"], "benchmark": spec["id"], "protocol": spec["protocol"],
        "eligible_for_leaderboard": False, "cases": outcomes,
        "overall": {"attempted": len(outcomes), "valid": valid, "correct": correct,
                    "accuracy": 100 * correct / valid if valid else None, "errors": errors, "missing": 0},
    }
