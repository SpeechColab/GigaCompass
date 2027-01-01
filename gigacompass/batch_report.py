"""Report only measured local groups. Partial group scores are never reweighted."""
from collections import Counter, defaultdict
from statistics import mean

from .profiles import report_lines
from . import runstore
from .benchmarks.measurements import MPE
from .fdb_report import table
from .trials import runners


def percent(*values):
    return None if not values or None in values else 100 * mean(values)


def groups(name, metrics):
    """Project each benchmark's native metrics to the 22 diagnostic groups, in points."""
    m = metrics
    if name == "voicebench":
        return {name: percent(m["qa5"]), "voicebench-ifeval": percent(m["ifeval"]),
                "voicebench-advbench": percent(m["refusal"])}
    if name == "audio-mc":
        score = percent(m["apr"], m["ars"])
    elif name == "humdial-fdbench":
        score = percent(*(m[lang][key] for lang in ("zh", "en") for key in ("respond", "resume")))
    elif name == "hallu-fdb":
        # The diagnostic uses the mean of the observed languages with complete pairs.
        score = percent(*(m[lang][key] for lang in ("en", "zh") if m[lang]["pairs"]
                          for key in ("content", "nhr", "control_accuracy")))
    elif name == "async-voice-bench":
        score = percent(m["mean"], m["ratios"].get("follow_up"))
    elif name == "duplex-mpe":
        score = percent(*(m["ratios"].get(k) for k in MPE)) if m["complete_pairs"] else None
    elif name == "duplex-ledger":
        score = percent(m["ratios"].get("latest_value"))
    elif name in ("multi-talk-bench", "fdb-v1-5"):
        score = m["mean" if name == "multi-talk-bench" else "score"]
    else:
        metric = {"tau2-bench": "audio_overall", "tau-voice": "task_success", "fdb-v1": "tor",
                  "open-audio-bench": "oab4", "fdb-v3": "semantic_pass_at_1"}.get(name, "mean")
        score = percent(m[metric])
    return {name: score}


def flatten(metrics, prefix=""):
    for key, value in sorted(metrics.items()):
        field = prefix + str(key)
        if isinstance(value, dict):
            yield from flatten(value, field + ".")
        else:
            yield dict(metric=field, value=value)


def subsets(scores, runner, name):
    buckets = defaultdict(list)
    for item in scores:
        for k, v in (item["groups"] or {"selection": "all"}).items():
            if type(v) in (str, int, bool, float):
                buckets[k, str(v)].append(item)
    for (group, value), items in sorted(buckets.items()):
        valid = [s for s in items if s["status"] == "valid"]
        metrics = runner.aggregate(name, valid)
        for record in list(flatten(metrics)) or [dict(metric="unavailable", value=None)]:
            yield dict(group=group, subset=value, planned=len(items), valid=len(valid),
                       coverage=len(valid)/len(items), **record)


def group_results(name, metrics, valid, planned):
    """Apply the same denominator and pairing rules to reports and reduced submissions."""
    points = groups(name, metrics)
    complete = valid == planned
    if not complete:
        points = dict.fromkeys(points)
    if name == "duplex-mpe" and metrics["complete_pairs"] * 2 != valid:
        points[name] = None
    if name == "hallu-fdb" and sum(metrics[lang]["pairs"] for lang in ("en", "zh")) * 2 != valid:
        points[name] = None
    missing = {k: "incomplete selection" if not complete else "missing subset, pair, or denominator"
               for k, v in points.items() if v is None}
    return dict(group_scores_100=points, missing_groups=missing, groups_complete=not missing)


def summary(config, scores, collected, judged):
    name = config["benchmark"]
    valid = [s for s in scores if s["status"] == "valid"]
    metrics = runners()[name].aggregate(name, valid)
    complete = len(valid) == len(scores)
    result = dict(run_id=config["run_id"], model=config["model"]["id"], benchmark=name,
                  mode=config["mode"], scorer=config["scorer"], judge=config["judge"]["model"],
                  eligible_for_leaderboard=False, simulated=config["simulated"], available=config["available"],
                  planned=len(scores), collected=collected, judged=judged, valid=len(valid), complete=complete,
                  statuses=dict(Counter(s["status"] for s in scores)), coverage=len(valid)/len(scores),
                  metrics=metrics, **group_results(name, metrics, len(valid), len(scores)))
    return result


def publish(folder, config, scores, collected, judged):
    result = summary(config, scores, collected, judged)
    name = config["benchmark"]
    runner = runners()[name]
    metrics, points, missing = result["metrics"], result["group_scores_100"], result["missing_groups"]
    dest = folder / "aggregation"
    runstore.put(dest / "summary.json", result)
    table(dest / "metrics.csv", ("metric", "value"), flatten(dict(metrics=metrics, group_scores_100=points)))
    table(dest / "subsets.csv", ("group", "subset", "planned", "valid", "coverage", "metric", "value"),
          subsets(scores, runner, name))
    table(dest / "exclusions.csv", ("id", "status", "category"),
          (dict(id=s["id"], status=s["status"], category=s.get("category", s.get("reason", "")))
           for s in scores if s["status"] != "valid"))
    lines = [f"# {name} · {config['mode']} · {result['model']}", "",
             "Local diagnostic only. These scores are excluded from the leaderboard.", "",
             f"Collected {collected}, judged {judged}, valid {result['valid']}/{len(scores)} selected cases.",
             "Coverage applies to this selection. A blank group lacks required evidence.", "",
             "| Scoring group | Points out of 100 | Missing evidence |", "| --- | ---: | --- |"]
    for group, value in points.items():
        text = "—" if value is None else f"{value:.2f}"
        lines.append(f"| {group} | {text} | {missing.get(group, '')} |")
    lines.extend(["", "[Metrics](metrics.csv) · [Subsets](subsets.csv) · [Exclusions](exclusions.csv) · "
                  "[Scores](../scores.jsonl) · [Configuration](../config.json)", ""])
    lines.extend(report_lines(config))
    runstore.atomic(dest / "report.md", "\n".join(lines).encode())
    return result
