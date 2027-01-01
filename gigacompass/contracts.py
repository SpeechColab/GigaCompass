"""Integrity checks for standalone contract examples, separate from the live index."""
import json
from math import isclose, isfinite

from .catalog import ROOT
from .manifests import Registry, read


def legacy_ids():
    return json.loads((ROOT / "tasks/s2s/legacy-ids.json").read_text(encoding="utf-8"))


def validate_record(record):
    """Check cross-references without promoting the draft into a release."""
    if record["schema_version"] != 2:
        raise ValueError("Unknown record version")
    ids = legacy_ids()
    benchmark = record["benchmark_id"]
    if benchmark not in ids["benchmarks"].values() or record["task_id"] != "s2s":
        raise ValueError("Unknown S2S benchmark")
    task = record["task_id"]
    refs = Registry()
    for kind, group in (("config", "configurations"), ("protocol", "protocols"),
                        ("run", "runs"), ("result", "results"), ("release", "releases")):
        for item in record[group]:
            if kind == "config" and item["model_id"] not in ids["models"].values():
                raise ValueError("Unknown model in example")
            refs.add(kind, dict(item, task=task))
    for run in record["runs"]:
        refs.resolve("config", run["config_id"])
        refs.resolve("protocol", run["protocol_id"], task)
        adjustments = run.get("adjustments", {})
        counts = list(adjustments.values())
        if any(type(v) is not int or v < 0 for v in counts):
            raise ValueError("Invalid adjustment counts")
        if adjustments.get("shorter_pauses", 0) > adjustments.get("retried", 0):
            raise ValueError("Adjusted retries exceed all retries")
        samples = run.get("sample_ids", [])
        if not isinstance(samples, list) or len(samples) != len(set(samples)) or not all(
                isinstance(v, str) and v.strip() for v in samples):
            raise ValueError("Duplicate or invalid samples")
        for metric in run.get("metrics", []):
            if "numerator" in metric or "denominator" in metric:
                n, d = metric.get("numerator"), metric.get("denominator")
                if type(n) is not int or type(d) is not int or not 0 <= n <= d or not d:
                    raise ValueError("Invalid denominator")
                if adjustments.get("retried", 0) > d:
                    raise ValueError("Retries exceed sample count")
            row = metric.get("legacy_row")
            if row is not None and not ids["rows"].get(str(row), "").startswith(task + "." + benchmark + "."):
                raise ValueError("Mismatched legacy row")
    selected = set()
    for result in record["results"]:
        refs.resolve("release", result["release_id"])
        key = (result["release_id"], result["model_id"], result["mode"])
        if result["role"] not in ("primary", "other"):
            raise ValueError("Unknown result role")
        if result["role"] == "primary":
            if key in selected:
                raise ValueError("More than one primary result")
            selected.add(key)
        if not result["components"] or not result["comparison_group"]:
            raise ValueError("Missing result provenance")
        seen, samples, protocols, configs = set(), set(), set(), set()
        weights = []
        metrics = []
        if result["mode"] not in ("system", "native"):
            raise ValueError("Unknown evaluation mode")
        if type(result["value"]) not in (int, float) or not 0 <= result["value"] <= 100:
            raise ValueError("Expected a score on the 0 to 100 scale")
        for part in result["components"]:
            run = refs.resolve("run", part["run_id"], task)
            if refs.resolve("config", run["config_id"])["model_id"] != result["model_id"]:
                raise ValueError("Component belongs to another model")
            protocols.add(run["protocol_id"])
            configs.add(run["config_id"])
            metrics.extend(run.get("metrics", []))
            if samples.intersection(run.get("sample_ids", [])):
                raise ValueError("Overlapping sample sets")
            samples.update(run.get("sample_ids", []))
            if "weight" in part:
                w = part["weight"]
                if type(w) not in (float, int) or not isfinite(w) or not 0 < w <= 1:
                    raise ValueError("Invalid component weight")
                weights.append(w)
            scope = part["scope"]
            if (not isinstance(scope, list) or not scope or len(set(scope)) != len(scope)
                    or not all(isinstance(v, str) and v.strip() for v in scope) or seen.intersection(scope)):
                raise ValueError("Duplicate or missing component scope")
            seen.update(part["scope"])
        if weights and (len(weights) != len(result["components"]) or not isclose(sum(weights), 1)):
            raise ValueError("Weights must cover all components and add up to one")
        if result["eligibility"] == "ranked" and (len(configs) != 1 or len(protocols) != 1
                or result["role"] != "primary" or result["verification"] != "rerun_verified"
                or refs.resolve("release", result["release_id"]).get("example_only")):
            raise ValueError("Ineligible run combination")
        if benchmark == "fdb-v1":
            parts = {k: m[k] for m in metrics for k in ("pause", "turn", "interruption") if k in m}
            if set(parts) != {"pause", "turn", "interruption"} or len(metrics) != 3 or any(
                    type(x) not in (int, float) or not 0 <= x <= 1 for x in parts.values()):
                raise ValueError("Invalid FDB v1 components")
            if not isclose(result["value"], 100 * (1 - parts["pause"] + parts["turn"] + parts["interruption"]) / 3):
                raise ValueError("FDB v1 formula mismatch")
        if benchmark in ("speech-fc", "bba") and len(metrics) == 1:
            if not isclose(result["value"], 100 * metrics[0]["numerator"] / metrics[0]["denominator"]):
                raise ValueError("Accuracy mismatch")
        if result["eligibility"] not in ("ranked", "reference", "provisional", "excluded"):
            raise ValueError("Unknown eligibility")
        if result["verification"] == "rerun_verified" and not record.get("verified_run"):
            raise ValueError("A rerun needs verification evidence")
    return record


def examples():
    return [validate_record(read(path)) for path in sorted((ROOT / "examples/contracts").glob("*.json"))]
