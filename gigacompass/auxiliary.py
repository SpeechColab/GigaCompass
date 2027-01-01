"""Explicit, independently versioned ASR, delegation and judgment steps."""
from copy import deepcopy
from dataclasses import asdict, dataclass
import json
from typing import Callable

from .benchmarks.fdb_probe import canonical
from .datasets import fingerprint
from .manifests import unique


@dataclass(frozen=True)
class Stage:
    name: str
    model: str
    version: str
    prompt: str
    parser: str
    temperature: float = 0.0


def recipe(version="v1", rubric="exact", delegate=False):
    if rubric not in ("exact", "names"):
        raise ValueError("Unknown rubric")
    stages = [Stage("asr", "fixture-transcript", "1", "Read the simulated audio channel", "text-v1")]
    if delegate:
        stages.append(Stage("delegate", "fixture-delegate", "1", "Normalize tool calls", "calls-v1"))
    stages.append(Stage("judge", "local-" + rubric, version,
                        "Compare names and arguments with multiplicity" if rubric == "exact"
                        else "Compare names with multiplicity", "binary-v1"))
    return [asdict(s) for s in stages]


def transcript(inputs, stage):
    # No speech recognition is claimed for a synthetic silent WAV.
    return json.dumps({"text": inputs["text"] or ""})


def passthrough(inputs, stage):
    return json.dumps({"calls": inputs["calls"]})


def compare(inputs, stage):
    actual, expected = inputs["calls"], inputs["expected"]
    if stage.model == "local-exact":
        correct = canonical(actual) == canonical(expected)
    elif stage.model == "local-names":
        correct = sorted(c["function"] for c in actual) == sorted(c["function"] for c in expected)
    else:
        raise ValueError("Unknown judge")
    return json.dumps(dict(score=int(correct), reason="match" if correct else "mismatch"))


def parse(raw, parser):
    data = json.loads(raw, object_pairs_hook=unique)
    if isinstance(data, dict):
        if parser == "text-v1" and isinstance(data.get("text"), str):
            return {"text": data["text"]}
        if parser == "calls-v1" and isinstance(data.get("calls"), list):
            canonical(data["calls"])
            return {"calls": data["calls"]}
        if (parser == "binary-v1" and type(data.get("score")) is int and data["score"] in (0, 1)
                and isinstance(data.get("reason"), str) and data["reason"].strip()):
            return {"score": data["score"], "reason": data["reason"]}
    raise ValueError("Invalid structured output")


class Pipeline:
    """Callers inject trusted local callables, never module paths from run files."""

    def __init__(self, specs, *, clients: dict[str, Callable] | None = None, parsers=None):
        self.stages = [Stage(**spec) for spec in specs]
        if [s.name for s in self.stages] not in (["asr", "judge"], ["asr", "delegate", "judge"]):
            raise ValueError("Expected ASR, optional delegation and judge")
        self.clients = {"fixture-transcript": transcript, "fixture-delegate": passthrough,
                        "local-exact": compare, "local-names": compare, **(clients or {})}
        self.parsers = {k: parse for k in ("binary-v1", "text-v1", "calls-v1")}
        self.parsers.update(parsers or {})
        for stage in self.stages:
            if (stage.model not in self.clients or stage.parser not in self.parsers
                    or not stage.version or not stage.prompt):
                raise ValueError("Stage requires a known client, parser, version and prompt")

    @property
    def specs(self):
        return [asdict(s) for s in self.stages]

    def assess(self, prediction, reference, cache, audio=None):
        material = dict(calls=prediction["calls"], text=prediction["text"],
                        response_kind=prediction.get("response_kind", "answer"),
                        audio_sha256=prediction["audio_sha256"])
        entries = []
        for stage in self.stages:
            data = deepcopy(material)
            if stage.name == "asr":
                data.pop("calls")
            if stage.name == "judge":
                data["expected"] = deepcopy(reference)
            spec = asdict(stage)
            key = fingerprint(dict(stage=spec, inputs=data))
            entry = dict(stage=spec, cache_key=key, cached=key in cache)
            entries.append(entry)
            if key in cache:
                result = cache[key]
            else:
                if stage.name == "asr":
                    data["audio"] = audio
                try:
                    raw = self.clients[stage.model](data, stage)
                except Exception as exc:
                    entry.update(status="service_error", category=type(exc).__name__)
                    break
                try:
                    result = self.parsers[stage.parser](raw, stage.parser)
                    # Custom parsers must obey the same typed boundary as built-ins.
                    expected = {"asr": "text-v1", "delegate": "calls-v1", "judge": "binary-v1"}
                    result = parse(json.dumps(result, allow_nan=False), expected[stage.name])
                except (TypeError, KeyError, IndexError, ValueError, AttributeError):
                    entry.update(status="parse_error")
                    break
                cache[key] = result
            entry.update(status="ok", result=result)
            material.update(result)
        return entries
