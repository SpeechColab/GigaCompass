"""Local FDB v3 aggregation. Only fully judged selections get a Pass@1."""
from collections import Counter, defaultdict
import csv
import io

from .profiles import report_lines
from .benchmarks import fdb_batch, fdb_judge
from .runstore import atomic, put


def metrics(scores, simulated):
    valid = [s for s in scores if s["status"] == "valid"]
    stats = fdb_batch.aggregate("fdb-v3", valid)
    rate = stats.pop("semantic_pass_at_1")
    if len(valid) != len(scores):
        rate = None
    return dict(planned=len(scores), passed=sum(s["passed"] for s in valid),
                coverage=len(valid) / len(scores), complete=len(valid) == len(scores),
                semantic_pass_at_1=None if simulated else rate,
                simulated_pass_at_1=rate if simulated else None, **stats)


def table(path, columns, records):
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=columns, lineterminator="\n")
    writer.writeheader()
    for row in records:
        # Spreadsheet readers should treat identifiers and group labels as text.
        writer.writerow({k: "'" + v if isinstance(v, str) and v.lstrip().startswith(("=", "+", "-", "@"))
                         else v for k, v in row.items()})
    atomic(path, stream.getvalue().encode())


def summary(config, scores, observed):
    simulated = config["simulated"]
    stats = metrics(scores, simulated)
    result = dict(run_id=config["run_id"], benchmark=config["benchmark"], model=config["model"]["id"],
                  judge=config["judge"]["model"], scorer=fdb_judge.SCORER,
                  simulated=simulated, eligible_for_leaderboard=False,
                  available=config["available"], collected=observed, statuses=dict(Counter(
                      s["status"] for s in scores)), **stats)
    return result, stats


def publish(folder, config, scores, observed):
    dest = folder / "aggregation"
    dest.mkdir(exist_ok=True)
    simulated = config["simulated"]
    result, stats = summary(config, scores, observed)
    put(dest / "summary.json", result)
    table(dest / "metrics.csv", ("metric", "value"), (dict(metric=k, value=v) for k, v in stats.items()))
    groups = defaultdict(list)
    for score in scores:
        for key in ("domain", "difficulty", "scenario_id"):
            if key in score["groups"]:
                groups[(key, score["groups"][key])].append(score)
    table(dest / "subsets.csv", ("group", "value", *stats),
          (dict(group=k, value=v, **metrics(items, simulated)) for (k, v), items in sorted(groups.items())))
    table(dest / "exclusions.csv", ("id", "status", "category"),
          (dict(id=s["id"], status=s["status"], category=s.get("category", ""))
           for s in scores if s["status"] != "valid"))
    label = "Offline simulation" if simulated else "Live evaluation"
    report = [f"# FDB v3 · {label}", "", f"Model: {result['model']} · Judge: {result['judge']}",
              "", f"Collected {observed} of {stats['planned']} selected from {config['available']}. "
              f"Judged {stats['judged']}, passed {stats['passed']}.",
              "", "Pass@1 is a fraction. An incomplete selection has no overall Pass@1. "
              "Strict accuracy and tool F1 describe the judged cases only.",
              "", "| Metric | Value |", "| --- | ---: |"]
    for key, value in stats.items():
        report.append(f"| {key} | {value if value is not None else '—'} |")
    report += ["", "[Subsets](subsets.csv) · [Exclusions](exclusions.csv) · "
               "[Case scores](../scores.jsonl) · [Run settings](../config.json)", ""]
    report.extend(report_lines(config))
    atomic(dest / "report.md", "\n".join(report).encode())
    return result
