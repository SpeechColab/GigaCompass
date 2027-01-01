"""SpeechFCEval task. Labels stay on the evaluator side of the provider boundary."""
from __future__ import annotations

import hashlib
import json
from collections import Counter, defaultdict
from dataclasses import dataclass

from ..provider import Request, Response

INVENTORY = {
    "SpeechFC_BFCL_Single": 578,
    "SpeechFC_BFCL_Parallel": 372,
    "SpeechFC_SmartInteract": 668,
    "SpeechFC_ACEBench_Single": 208,
    "SpeechFC_ACEBench_Parallel": 88,
}
PROMPT = "You are a helpful assistant and asked to generate text tokens."


def decode(value):
    return json.loads(value) if isinstance(value, str) else value


def lines(path):
    with path.open(encoding="utf-8-sig") as f:
        for n, line in enumerate(f, 1):
            if not line.strip():
                continue
            try:
                record = json.loads(line)
                if not isinstance(record, dict):
                    raise ValueError
            except ValueError:
                raise ValueError(f"Expected one JSON object at line {n}") from None
            yield record


def key(category, sample):
    if not isinstance(sample, str) or not sample.strip():
        raise ValueError("Missing sample identifier")
    if "###" in sample:
        prefix, local = sample.split("###", 1)
        if not local or (category and prefix != category):
            raise ValueError("Category does not match the sample ID")
        return sample
    if not category:
        raise ValueError("Short sample IDs require a category")
    return f"{category}###{sample}"


def call(value):
    """Normalize a flat call, a provider tool_call, or a public answer mapping."""
    if not isinstance(value, dict):
        raise ValueError("Invalid function call")
    fn = value.get("function", value)
    if not isinstance(fn, dict):
        raise ValueError("Invalid function")
    if "name" in fn:
        name, args = fn["name"], decode(fn.get("arguments", {}))
    elif len(fn) == 1:
        name, args = next(iter(fn.items()))
    else:
        raise ValueError("Missing function name")
    if not isinstance(name, str) or not name or not isinstance(args, dict):
        raise ValueError("Expected a function name and an arguments object")
    return name, args


@dataclass(frozen=True)
class Case:
    uid: str
    category: str
    wav: str
    digest: str | None
    tools: tuple[dict, ...]
    expected: tuple

    def request(self, root):
        media = (root / self.wav).resolve()
        if not media.is_relative_to(root) or not media.is_file():
            raise ValueError(f"Audio unavailable for {self.uid}")
        audio = media.read_bytes()
        if not (audio.startswith(b"RIFF") and audio[8:12] == b"WAVE" and len(audio) > 44):
            raise ValueError(f"Expected WAV audio for {self.uid}")
        if self.digest and hashlib.sha256(audio).hexdigest() != self.digest:
            raise ValueError(f"Audio digest mismatch for {self.uid}")
        # Copy nested schemas so an adapter cannot alter evaluator defaults.
        tools = tuple(json.loads(json.dumps(self.tools)))
        return Request(self.uid, audio, PROMPT, tools)


def read_case(row):
    if "fields" in row:
        category = row["groups"].get("category") or row["groups"]["subset"]
        uid = key(category, row["id"])
        media, = row["media"]
        filename, digest = media["path"], media.get("sha256")
        tools = row["fields"].get("functions", row["fields"].get("tools"))
        expected = row["target"].get("calls")
        if expected is None:
            expected = row["target"]["messages"][-1]["tool_calls"]
    else:
        category = row["category"]
        uid = key(category, row["dataset_key"])
        filename, digest = row["file_name"], row.get("sha256")
        tools = decode(row["function"])
        expected = decode(row["ground_truth"])
    if not isinstance(tools, list) or not isinstance(expected, list):
        raise ValueError("Expected lists of tools and reference calls")
    functions = tuple(t.get("function", t) for t in tools)
    if not all(isinstance(t, dict) and t.get("name") for t in functions):
        raise ValueError("Missing tool definition")
    return Case(uid, category, filename, digest, functions, tuple(map(call, expected)))


def fold(x):
    if isinstance(x, str):
        return x.lower()
    if isinstance(x, dict):
        return {k.lower(): fold(v) for k, v in x.items()}
    if isinstance(x, list):
        return list(map(fold, x))
    if type(x) is int:
        return float(x)
    return x


def accepts(prediction, target, defaults):
    """Apply the historical per-argument alternatives, omission and default rules."""
    for field in target.keys() - prediction.keys():
        values = target[field]
        if not isinstance(values, list):
            return False
        if "" not in values and (field not in defaults or defaults[field] not in values):
            return False
    for field, value in prediction.items():
        if field not in target:
            if field not in defaults or defaults[field] != value:
                return False
            continue
        allowed = target[field]
        choices = (isinstance(allowed, list)
                   and any(type(option) is type(value) for option in allowed))
        matched = value in allowed if choices else value == allowed
        if not matched:
            return False
    return True


def distinct_matches(edges):
    """Check for a one-to-one pairing even when two candidate calls overlap."""
    assigned = {}

    def assign(i, seen):
        for j in edges[i]:
            if j in seen:
                continue
            seen.add(j)
            if j not in assigned or assign(assigned[j], seen):
                assigned[j] = i
                return True
        return False

    return all(assign(i, set()) for i in range(len(edges)))


def judge(case, calls):
    if len(calls) != len(case.expected):
        return False, False
    defaults = {}
    for tool in case.tools:
        schema = tool.get("parameters") or tool.get("arguments") or {}
        defaults[tool["name"]] = fold({k: v["default"] for k, v in schema.get("properties", {}).items()
                                      if isinstance(v, dict) and "default" in v})
    edges = []
    for name, arguments in calls:
        edges.append([i for i, (fn, target) in enumerate(case.expected)
                      if fn == name and accepts(fold(arguments), fold(target), defaults.get(fn, {}))])
    # Keep the historical membership check and expose duplicate-call ambiguity separately.
    historical = all(edges)
    return historical, historical and distinct_matches(edges)


def predictions(path):
    result = {}
    for record in lines(path):
        uid = key(record.get("category"), record.get("dataset_key") or record.get("id"))
        if uid in result:
            raise ValueError(f"Duplicate prediction for {uid}")
        if record.get("error"):
            result[uid] = None
            continue
        if "calls" in record:
            calls = record["calls"]
        elif isinstance(record.get("messages_trace"), list):
            calls = next((m["tool_calls"] for m in record["messages_trace"]
                          if m.get("role") == "assistant" and m.get("tool_calls")), [])
        else:
            raise ValueError(f"Missing calls or trace for {uid}")
        if not isinstance(calls, list):
            raise ValueError(f"Expected a list of calls for {uid}")
        result[uid] = calls
    return result


def summarize(outcomes):
    counts = Counter(item["status"] for item in outcomes)
    errors = counts["missing"] + counts["error"]
    valid = len(outcomes) - errors
    return dict(attempted=len(outcomes), valid=valid, errors=counts["error"], missing=counts["missing"],
                correct=counts["match"], accuracy=100 * counts["match"] / valid if valid else None,
                one_to_one_correct=sum(item.get("one_to_one", False) for item in outcomes))


def evaluate(data, *, replay=None, provider=None, audio_root=None, limit=None):
    if (replay is None) == (provider is None):
        raise ValueError("Select exactly one prediction source")
    if limit is not None and limit < 1:
        raise ValueError("Limit must be positive")
    cases = [read_case(row) for row in lines(data)]
    ids = {case.uid for case in cases}
    if len(ids) != len(cases) or not cases:
        raise ValueError("The manifest must be nonempty with unique sample IDs")
    saved = predictions(replay) if replay is not None else {}
    if saved.keys() - ids:
        raise ValueError("Prediction IDs outside the manifest")
    root = (audio_root or data.parent).resolve()
    selected = cases[:limit]
    groups = defaultdict(list)
    outcomes = []
    for case in selected:
        item = {"id": case.uid, "subset": case.category}
        if replay is not None:
            raw = saved.get(case.uid)
            if raw is None:
                item["status"] = "error" if case.uid in saved else "missing"
        else:
            request = case.request(root)
            try:
                response = provider.generate(request)
                if not isinstance(response, Response):
                    raise TypeError("Expected Response")
                raw = response.calls
            except Exception as exc:
                item.update(status="error", error_type=type(exc).__name__)
                raw = None
        if "status" not in item:
            try:
                if not isinstance(raw, (list, tuple)):
                    raise ValueError
                calls = tuple(map(call, raw))
            except (TypeError, ValueError):
                item.update(status="error", error_type="InvalidCall")
            else:
                match, strict = judge(case, calls)
                item.update(status="match" if match else "mismatch", one_to_one=strict)
        outcomes.append(item)
        groups[case.category].append(item)
    totals = summarize(outcomes)
    return {
        "benchmark": "speech-fc", "protocol": "speech-fc-snapshot-v1",
        "mode": "replay" if replay is not None else "provider",
        "manifest_sha256": hashlib.sha256(data.read_bytes()).hexdigest(),
        "prediction_sha256": hashlib.sha256(replay.read_bytes()).hexdigest() if replay else None,
        "manifest_size": len(cases), "limit": limit,
        "matches_inventory_counts": Counter(c.category for c in selected) == INVENTORY,
        "eligible_for_leaderboard": False, "overall": totals,
        "subsets": {k: summarize(v) for k, v in sorted(groups.items())}, "cases": outcomes,
    }
