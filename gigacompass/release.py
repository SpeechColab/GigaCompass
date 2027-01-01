"""Reconstruct a pinned archive and build a separate, review-only scorecard."""
from collections import defaultdict
import csv
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
import hashlib
import math
from pathlib import Path
import re
from statistics import mean

from .datasets import fingerprint
from .manifests import read
from .submissions import digest

LOCK = "ed402c2a9d9f65e0daee55910954813c3827040439bf75d42deb1f249410c4b0"
SNAPSHOT = Path("results/s2s/snapshots/2027-01-01")
VERSION = "2027-01-01"
# Notes are confined to the historical display. They never confer eligibility.
NOTES = {
    ("FDB v1.0", "gpt-realtime-2"): (["V"], "High effort. Scored 213/216 pause, 119/119 smooth-turn and 200/200 interruption examples."),
    ("FDB v1.5", "gpt-realtime-2"): ([], "Four optional latency values unavailable. All eight behavior inputs count."),
    ("SpeechFC", "gpt-live-1"): (["A"], "Adjusted input. 460 retries including 313 shortened pauses."),
    ("SpeechFC", "moss-live"): (["V"], "1,905/1,914 scored (99.53%). 9 technical skips."),
    ("AudioMC", "gpt-live-1"): (["V"], "450 of 452 dialogues scored."),
    ("AudioMC", "gpt-realtime-2"): (["V"], "449 of 452 dialogues scored."),
    ("MultiTalkBench", "gpt-live-1"): (["M", "R"], "20 single connections and 84 text-history handoffs."),
    ("MultiTalkBench", "gpt-realtime-2"): (["M", "V"], "28 full sessions and 72 segmented, 100 of 104 scored."),
    ("MultiTalkBench", "qwen-audio-3.1-live"): (["V"], "101 of 104 scored. Six roles judged again."),
    ("HalluFDB", "gpt-live-1"): (["M"], "Six English items used supplementary judgments."),
    ("HalluFDB", "qwen-audio-3.1-realtime-flash"): (["M"], "One English item used a supplementary judgment."),
    ("MultiTalkBench", "gpt-live-astra-medium"): (["M"], "20 single sessions and 84 text-history handoffs."),
    ("MultiTalkBench", "doubao-seed-realtime-1.0"): (["M"], "20 single sessions and 84 native-history handoffs."),
    ("Tau2Bench", "gpt-live-1.2-astra-high"): (["V"], "362 successes in 448 valid attempts out of 450. Nine cell rates weighted equally."),
    ("BBA", "gpt-live-1.2-astra-high"): (["V"], "888 correct among 999 eligible spoken responses."),
    ("AudioMC", "gpt-live-1.2-astra-high"): (["V"], "448 of 452 dialogues scored."),
    ("MultiTalkBench", "gpt-live-1.2-astra-high"): (["V"], "100 of 104 sessions scored after four content filters."),
    ("Tau2Bench", "gpt-live-astra-medium"): (["R", "V"], "347 successes in 446 valid attempts out of 450. Nine cell rates weighted equally."),
    ("HumDial-FDBench", "doubao-seed-realtime-1.0"): ([], "Published mean rounded from 67.075 to 67.08."),
}


def check(test, message="Invalid release policy or input"):
    if not test:
        raise ValueError(message)


def checksum(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def complete(values, weights):
    if any(values[k] is None for k in weights):
        return None
    return math.fsum(values[k] * weights[k] for k in weights)


def rank(rows, key):
    values = [r[key] for r in rows if r[key] is not None]
    for row in rows:
        row[key + " rank"] = None if row[key] is None else 1 + sum(x > row[key] for x in values)


def summarize(models, weights, groups, cells):
    rows = []
    for model in models:
        row = {"Model": model}
        for cap in weights:
            required = {k: g["weight"] for k, g in groups.items() if g["capability"] == cap}
            row[cap] = complete({k: cells.get((model, k)) for k in required}, required)
        row["Overall"] = complete(row, weights)
        rows.append(row)
    for key in [*weights, "Overall"]:
        rank(rows, key)
    return sorted(rows, key=lambda r: r["Overall rank"] or len(rows) + 1)


def normalized(value, scale, direction):
    check(scale in ("0–1", "0–100") and direction in ("Higher", "Lower"))
    if value is None or value == "":
        return None
    score = float(value) * (100 if scale == "0–1" else 1)
    check(0 <= score <= 100)
    return score if direction == "Higher" else 100 - score


def matches(expected, actual):
    if not expected:
        check(actual is None, "Unexpected imputation")
    else:
        check(actual is not None and math.isclose(float(expected), actual, rel_tol=0, abs_tol=1e-9),
              "Frozen score mismatch")


def archive(folder=SNAPSHOT):
    lock = folder / "SHA256SUMS"
    check(checksum(lock) == LOCK, "Snapshot lock mismatch")
    for line in lock.read_text(encoding="utf-8").splitlines():
        expected, name = line.split("  ")
        check(not (folder / name).is_symlink() and checksum(folder / name) == expected,
              "Frozen asset changed " + name)

    def table(key):
        with (folder / (key + ".csv")).open(encoding="utf-8-sig", newline="") as f:
            return list(csv.DictReader(f))

    meta = read(folder / "release.json")
    weights = {r["name"]: r["weight"] for r in meta["capabilities"]}
    models = meta["models"]
    profile_ids = {p["display_name"]: mid for mid, p in meta["profiles"].items()}
    check(set(profile_ids) == set(models) and len(profile_ids) == len(meta["profiles"]), "Profile names")
    inputs = defaultdict(list)
    for i, row in enumerate(table("metrics"), 1):
        if row["Role"] == "Main Value":
            inputs[row["Benchmark"]].append((i, row))
    details, groups, values = [], {}, {}
    for b, cover in zip(table("benchmarks"), table("core-coverage"), strict=True):
        key = b["Benchmark"]
        check(key == cover["Benchmark"] and key not in groups)
        groups[key] = dict(capability=b["Capability"], weight=float(Fraction(b["Weight"])),
                           inputs=[i for i, _ in inputs[key]])
        for model in models:
            parts = []
            for i, r in inputs[key]:
                check(r["Capability"] == b["Capability"])
                value = normalized(r[model], r["Scale"], r["Direction"])
                parts.append(dict(row=i, metric=r["Metric"], subset=r["Subset"],
                                  raw=r[model], direction=r["Direction"], scale=r["Scale"], aligned=value))
            available = [p["aligned"] for p in parts if p["aligned"] is not None]
            score = mean(available) if len(available) == len(parts) else None
            rounding = meta.get("group_rounding", {}).get(key, {}).get(model)
            if rounding is not None and score is not None:
                check(rounding == "half_up_2dp", "Unknown group rounding")
                score = float(Decimal(str(score)).quantize(Decimal(".01"), rounding=ROUND_HALF_UP))
            coverage = f"{len(available)}/{len(parts)}"
            check(coverage == cover[model])
            matches(b[model], score)
            values[model, key] = score
            flags, reason = NOTES.get((key, profile_ids[model]), ([], b["Notes"] or "Included in the published score."))
            if score is None:
                reason = "Missing required inputs in the snapshot."
            details.append(dict(model=model, group=key, capability=b["Capability"], observed=score,
                                flags=flags, reason=reason, parts=parts, coverage=coverage, rule=b["Rule"]))
    overall = summarize(models, weights, groups, values)
    for row, original in zip(overall, table("overall"), strict=True):
        check(row["Model"] == original["Model"], "Frozen ordering changed")
        for key in [*weights, "Overall"]:
            matches(original[key], row[key])
            matches(original["Rank" if key == "Overall" else key + " rank"], row[key + " rank"])
    gaps = []
    for detail in details:
        for part in detail["parts"]:
            if part["aligned"] is None:
                gaps.append(dict(model=detail["model"], group=detail["group"], capability=detail["capability"],
                                 metric=part["metric"], subset=part["subset"], row=part["row"],
                                 status="missing_input"))
    return dict(version=VERSION, lock=LOCK, frozen_at=meta["frozen_at"], weights=weights, groups=groups,
                gaps=gaps,
                models=models, details=details, overall=overall)


def template(history):
    return dict(version="review-1", parent=LOCK, mode="system", comparison="original",
                weights=history["weights"], models=history["models"],
                groups={key: dict(g, primary={}, protocol=None, dataset=None, scorer=None)
                        for key, g in history["groups"].items()})


def label(value):
    check(isinstance(value, str) and re.fullmatch(r"[\w][\w .,·/()&+-]{0,95}", value)
          and value == value.strip() and not re.search(r"gh[pousr]_|github[_]pat_|sk-[A-Za-z0-9]{12}", value, re.I))
    return value


def validate_policy(policy):
    check(set(policy) == {"version", "parent", "mode", "comparison", "weights", "models", "groups"})
    check(policy["parent"] == LOCK and policy["version"] != VERSION and policy["mode"] in ("system", "native"))
    label(policy["version"])
    label(policy["comparison"])
    names = policy["models"]
    weights, groups = policy["weights"], policy["groups"]
    check(isinstance(names, list) and len(set(names)) == len(names) > 0)
    check(isinstance(weights, dict) and isinstance(groups, dict) and weights and groups)
    for key in [*names, *weights, *groups]:
        label(key)
    check(not (set(weights) & {"Model", "Overall", "Overall rank"}) and
          not any(k.endswith(" rank") for k in weights))
    check({g["capability"] for g in groups.values()} == set(weights))
    inputs = set()
    for g in groups.values():
        check(set(g) == {"weight", "primary", "protocol", "dataset", "scorer", "capability", "inputs"})
        check(isinstance(g["inputs"], list) and g["inputs"])
        for metric in g["inputs"]:
            check(type(metric) is int and metric > 0 and metric not in inputs)
            inputs.add(metric)
        for field in ("protocol", "dataset", "scorer"):
            if g[field] is not None:
                digest(g[field])
        for model, config in g["primary"].items():
            check(model in names)
            digest(config)
    for items in [list(weights.values())] + [
            [g["weight"] for g in groups.values() if g["capability"] == cap] for cap in weights]:
        check(all(type(v) in (float, int) and 0 < v <= 1 for v in items)
              and math.isclose(math.fsum(items), 1, rel_tol=0, abs_tol=1e-12), "Invalid weights")


def reviewed(policy, records):
    """Process only independently reviewed, pre-aligned inputs. Never read an inbox."""
    validate_policy(policy)
    names, groups = policy["models"], policy["groups"]
    chosen, details, seen = {}, [], set()
    for r in records:
        check(set(r) == {"model", "group", "mode", "comparison", "configuration", "protocol", "dataset",
                         "scorer", "evidence", "review", "coverage", "inputs", "policy", "flags"})
        key = r["model"], r["group"]
        check(r["model"] in names and r["group"] in groups and r["policy"] == fingerprint(policy))
        check(r["review"] in ("verified", "reference", "provisional", "excluded"))
        check(r["mode"] in ("system", "native"))
        label(r["comparison"])
        check(isinstance(r["flags"], list) and all(f in ("A", "V", "M", "R", "B", "*", "D", "T", "S")
                                                  for f in r["flags"]))
        for field in ("protocol", "dataset", "scorer", "evidence", "configuration"):
            digest(r[field])
        check(r["evidence"] not in seen, "Duplicate review record")
        seen.add(r["evidence"])
        g = groups[r["group"]]
        valid, planned = r["coverage"]
        check(type(valid) is int and type(planned) is int and 0 <= valid <= planned and planned > 0)
        check(set(r["inputs"]) == {str(k) for k in g["inputs"]})
        parts = list(r["inputs"].values())
        check(all(v is None or (type(v) in (float, int) and 0 <= v <= 100) for v in parts))
        score = mean(parts) if None not in parts else None
        reasons = []
        if g["primary"].get(r["model"]) != r["configuration"]:
            reasons.append("Not the predeclared primary")
        if any(r[f] != policy[f] for f in ("mode", "comparison")):
            reasons.append("Different mode or comparison group")
        if any(g[f] != r[f] for f in ("protocol", "dataset", "scorer")):
            reasons.append("Protocol, dataset or scorer not matched")
        if valid != planned or score is None:
            reasons.append("Incomplete coverage")
        if r["review"] != "verified":
            reasons.append("Review status " + r["review"])
        if not reasons:
            check(key not in chosen, "Multiple eligible primary results")
            chosen[key] = score
        details.append(dict(r, observed=score, ranked=None if reasons else score,
                            reason=". ".join(reasons) or "Eligible"))
    return dict(policy=policy, policy_sha256=fingerprint(policy), details=details,
                overall=summarize(names, policy["weights"], groups, chosen))


def changes(history, policy):
    base = template(history)
    diff = []
    for field in ("weights", "groups"):
        for key in sorted(set(base[field]) | set(policy[field])):
            old, new = base[field].get(key), policy[field].get(key)
            if old != new:
                diff.append(dict(field=field, key=key, before=old, after=new))
    for key in ("models", "mode", "comparison"):
        if base[key] != policy[key]:
            diff.append(dict(field=key, before=base[key], after=policy[key]))
    return diff
