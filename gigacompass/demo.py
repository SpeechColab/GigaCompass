"""Offline adapter smoke test. The synthetic cases never enter the benchmark matrix."""
import io
import json
import wave

from .catalog import ROOT
from .provider import Provider, Request, Response


def silence(rate):
    audio = io.BytesIO()
    with wave.open(audio, "wb") as f:
        f.setparams((1, 2, rate, 0, "NONE", "PCM"))
        f.writeframes(b"\0\0" * (rate // 10))
    return audio.getvalue()


def run(provider: Provider, spec: str):
    fixture = json.loads((ROOT / "examples/fixture.json").read_text(encoding="utf-8"))
    wav = silence(fixture["sample_rate_hz"])
    observations = []
    for case in fixture["cases"]:
        request = Request(case["id"], wav, case["prompt"], tuple(fixture["tools"]))
        try:
            response = provider.generate(request)
            if not isinstance(response, Response):
                raise TypeError("Expected a Response")
            calls = list(response.calls)
            if not all(isinstance(c, dict) and isinstance(c.get("name"), str)
                       and isinstance(c.get("arguments"), dict) for c in calls):
                raise ValueError("Malformed tool call")
            status = "match" if calls == case["expected"] else "mismatch"
            observations.append({"id": case["id"], "status": status})
        except Exception as exc:
            # Avoid writing provider errors that may contain credentials or input data.
            observations.append({"id": case["id"], "status": "error", "type": type(exc).__name__})
    valid = sum(x["status"] != "error" for x in observations)
    return {"kind": "synthetic-demo", "eligible_for_leaderboard": False,
            "fixture": fixture["id"], "adapter": spec, "attempted": len(observations),
            "valid": valid, "errors": len(observations) - valid,
            "matches": sum(x["status"] == "match" for x in observations), "cases": observations}
