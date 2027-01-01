"""FDB v3 tool trace replay. No external tool dispatch."""
from collections import Counter
from copy import deepcopy
import math
from statistics import mean

from . import fdb_probe
from ..provider import Request, Response


def protocol(name):
    return "fdb-v3-batch-local-v1"


def validate(name, row):
    fields, target = row["fields"], row["target"]
    fdb_probe.validate(fields, target)
    tools = {t["name"] for t in fields["tools"]}
    if len(tools) != len(fields["tools"]) or any(
            c["function"] not in tools for c in target["expected_tool_calls"]):
        raise ValueError("Duplicate tool or undeclared reference function")
    if len(row["media"]) != 1:
        raise ValueError("Expected one recording per FDB v3 case")


def predict(name, row, paths, provider):
    fields = row["fields"]
    request = Request(row["id"], paths[0].read_bytes(), fields["system_prompt"], tuple(fields["tools"]))
    response = provider.generate(request)
    if not isinstance(response, Response):
        raise ValueError("Expected Response")
    return dict(calls=list(response.calls), text=response.text)


def score(name, row, prediction):
    expected = row["target"]["expected_tool_calls"]
    tools = {t["name"]: t["parameters"] for t in row["fields"]["tools"]}
    warnings = []
    for call in expected:
        schema = tools[call["function"]]
        flags = sorted(set(schema.get("required", [])) - call["args"].keys())
        extra = sorted(call["args"].keys() - schema.get("properties", {}).keys())
        if flags or extra:
            warnings.append(dict(function=call["function"], missing=flags, unlisted=extra))
    calls, ids, events = [], {}, [{"event": "open"}]
    last = 0
    for raw in prediction["calls"]:
        args = raw["args"]
        if not isinstance(args, dict) or not isinstance(raw["function"], str):
            raise ValueError("Invalid tool call")
        call = dict(function=raw["function"], args=args)
        cid = raw.get("call_id")
        if cid is not None:
            if not isinstance(cid, str) or not cid:
                raise ValueError("Malformed call ID")
            if cid in ids:
                if ids[cid] != call:
                    raise ValueError("Conflicting call ID")
                events.append(dict(event="duplicate", call_id=cid))
                continue
            ids[cid] = call
        when = raw.get("elapsed_ms")
        if when is not None:
            if type(when) not in (float, int) or not math.isfinite(when) or when < last:
                raise ValueError("Invalid event time")
            last = when
        events.append(dict(event="call", call_id=cid, elapsed_ms=when, function=call["function"]))
        events.append(dict(event="mock_reply", call_id=cid, executed=False,
                           known_tool=call["function"] in tools))
        calls.append(call)
    events.append(dict(event="close"))
    strict = fdb_probe.canonical(calls) == fdb_probe.canonical(expected)
    actual_names, expected_names = (Counter(c["function"] for c in group) for group in (calls, expected))
    common = sum((actual_names & expected_names).values())
    length = len(calls) + len(expected)
    semantic = prediction.get("semantic")
    if semantic is not None:
        if (type(semantic.get("passed")) is not bool or
                not all(isinstance(semantic.get(k), str) and semantic[k].strip()
                        for k in ("judge", "version", "rubric"))):
            raise ValueError("Expected a versioned semantic judgment")
    return dict(status="valid", strict=strict, tool_f1=2 * common / length if length else 1,
                semantic=semantic, reference_warnings=warnings, events=events,
                first_call_ms=events[1].get("elapsed_ms"))


def aggregate(name, valid):
    versions = {(s["judge"], s["version"], s["rubric"])
                for v in valid if (s := v["semantic"]) is not None}
    if len(versions) > 1:
        raise ValueError("Separate judge versions and protocols")
    judged = [v["semantic"]["passed"] for v in valid if v["semantic"] is not None]
    times = [v["first_call_ms"] for v in valid if v["first_call_ms"] is not None]
    return dict(strict_accuracy=mean(v["strict"] for v in valid) if valid else None,
                tool_selection_f1=mean(v["tool_f1"] for v in valid) if valid else None,
                first_call_ms=mean(times) if times else None, timed=len(times),
                semantic_pass_at_1=mean(judged) if judged and len(judged) == len(valid) else None,
                judged=len(judged), reference_alerts=sum(bool(v["reference_warnings"]) for v in valid))


def example(name):
    calls = [dict(function="lookup", args={"code": n}) for n in (1, 2)]
    fields = {"system_prompt": "Use the lookup tool.",
              "tools": [dict(name="lookup", parameters=dict(properties={"code": {"type": "integer"}}))]}
    rows = [dict(id=key, fields=deepcopy(fields), media=[{"path": "synthetic.wav"}],
                 target=dict(expected_tool_calls=deepcopy(calls if key == "multi" else calls[:1])))
            for key in ("multi", "wrong", "none", "duplicate", "timeout", "missing")]
    first = dict(calls[0], call_id="a", elapsed_ms=120)
    predictions = [dict(id="multi", calls=[first, dict(calls[1], call_id="b", elapsed_ms=250)]),
                   dict(id="wrong", calls=calls[1:]), dict(id="none", calls=[]),
                   dict(id="duplicate", calls=[first, first]), dict(id="timeout", error="timeout")]
    return rows, predictions
