"""Render the standalone S2S dashboard from a release directory, without service calls."""
import json
from decimal import Decimal
from pathlib import Path
import sys

if __package__:
    from . import score_details, snapshot
else:
    import score_details, snapshot


def aligned(row, value):
    if not value:
        return None
    scaled = Decimal(value) * {"0–1": 100, "0–100": 1}[row["Scale"]]
    return snapshot.display(str(100 - scaled if row["Direction"] == "Lower" else scaled))


def payload(folder):
    release = snapshot.read(folder / "release.json")
    selection = snapshot.read(folder / "selections.json")
    rules = snapshot.read(folder / "scoring.json")
    metrics = snapshot.rows(folder, "metrics.csv")
    models = list(metrics[0])[7:]
    profiles = [selection["models"][name] for name in models]
    caps = [c["name"] for c in release["capabilities"]]

    def indexed(filename, key):
        return {r[key]: r for r in snapshot.rows(folder, filename)}

    overall = indexed("overall.csv", "Model")
    coverage = indexed("coverage.csv", "Model")
    group_scores = indexed("benchmarks.csv", "Benchmark")
    core = indexed("core-coverage.csv", "Benchmark")
    cards = {key: snapshot.read(folder / "configurations" / key)
             for key in sorted(selection["configurations"])}
    groups = []
    for group in rules["groups"]:
        name = group["name"]
        values = [group_scores[name][m] for m in models]
        subsets = []
        for model, profile, value in zip(models, profiles, values):
            card = cards[f"{group['benchmark_id']}/{profile}.json"]
            if (card["model"] != model or card["model_id"] != profile
                    or card["benchmark_id"] != group["benchmark_id"]
                    or card["snapshot"] != release["snapshot"]
                    or card["groups"][group["id"]]["score"] != value):
                raise ValueError(f"Configuration mismatch: {name} / {model}")
            subsets.append(score_details.subset_coverage(card, group["id"]))
        groups.append(dict(group, v=values, subsetCoverage=subsets, display=[snapshot.display(v) for v in values],
                           notes=group_scores[name]["Notes"],
                           coverage=[core[name][m] for m in models]))

    return {
        "snapshot": release["snapshot"], "frozenAt": release["frozen_at"][:19].replace("T", " "),
        "models": models, "profileIds": profiles, "caps": caps, "groups": groups,
        "capWeights": rules["capability_weights"], "rounding": release["rounding_examples"],
        "scores": [[int(overall[m]["Rank"]), *(snapshot.display(overall[m][k]) for k in ["Overall", *caps])]
                   for m in models],
        "capRanks": [[int(overall[m][c + " rank"]) for m in models] for c in caps],
        "coverage": [[coverage[m][k] for k in ["Scored benchmarks", "Core inputs", "Coverage", *caps]]
                     for m in models],
        "raw": [dict(row=idx, name=r["Benchmark"], inputs=r["Subset"], rule=r["Metric"],
                     scale=r["Scale"], role=r["Role"], direction=r["Direction"],
                     v=[r[m] or None for m in models],
                     aligned=[aligned(r, r[m]) for m in models] if r["Role"] == "Main Value" else None)
                for idx, r in enumerate(metrics, 1)],
        "cards": cards,
    }


def render(folder, web):
    def source(name):
        return (web / name).read_text(encoding="utf-8")

    data = json.dumps(payload(folder), ensure_ascii=False, separators=(",", ":"), allow_nan=False)
    return (source("page.html").replace("@@CSS@@", source("styles.css"))
            .replace("@@JS@@", source("leaderboard.js")).replace("@@DATA@@", data.replace("<", "\\u003c")))


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    results = root / "results/s2s"
    current = snapshot.read(results / "latest.json")["snapshot"]
    sys.stdout.buffer.write(render(results / "snapshots" / current, root / "web").encode("utf-8"))
