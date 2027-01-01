"""Read a checked release. Output pages are separate from the signed-off CSVs."""
import csv
import json
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
from math import isclose
from statistics import mean


if __package__:
    from . import accounting, provenance, voicebench, score_details
else:
    import accounting, provenance, voicebench, score_details


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def rows(folder, name):
    with (folder / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def display(value):
    if not value:
        return "—"
    return str(Decimal(value).quantize(Decimal(".01"), rounding=ROUND_HALF_UP))


def scoring(folder):
    """Freeze the crosswalk and metric positions independently of future catalog edits."""
    meta = read(folder / "release.json")
    specs = read(folder / "scoring.json")
    require(specs["release_id"] == folder.name == meta["snapshot"], "Wrong release")
    metrics = rows(folder, "metrics.csv")
    scores = rows(folder, "benchmarks.csv")
    require(len(scores) == len(specs["groups"]), "Group count")
    ids, used = set(), set()
    weights = defaultdict(Fraction)
    for spec, score in zip(specs["groups"], scores, strict=True):
        slug, name = spec["id"], spec["name"]
        require(slug not in ids and slug.replace("-", "").isalnum(), "Duplicate or invalid group")
        ids.add(slug)
        require((name, spec["capability"], spec["weight"], spec["rule"]) ==
                tuple(score[k] for k in ("Benchmark", "Capability", "Weight", "Rule")), name)
        weights[spec["capability"]] += Fraction(spec["weight"])
        inputs = {i: r for i, r in enumerate(metrics, 1) if r["Benchmark"] == name}
        require(not used.intersection(inputs), "Repeated metric")
        used.update(inputs)
        core = [i for i, row in inputs.items() if row["Role"] == "Main Value"]
        require(core and core == spec["inputs"], "Changed scoring inputs for " + name)
        for model in meta["models"]:
            values = []
            for i in core:
                r = inputs[i]
                aligned = float(r[model]) * {"0–1": 100, "0–100": 1}[r["Scale"]]
                require(r["Capability"] == spec["capability"] and r["Direction"] in ("Higher", "Lower"),
                        "Metric assignment")
                values.append(100 - aligned if r["Direction"] == "Lower" else aligned)
            value = mean(values)
            rounding = meta.get("group_rounding", {}).get(name, {}).get(model)
            if rounding is not None:
                require(rounding == "half_up_2dp", "Unknown group rounding")
                value = float(Decimal(str(value)).quantize(Decimal(".01"), rounding=ROUND_HALF_UP))
            require(isclose(value, float(score[model]), rel_tol=0, abs_tol=1e-9), model + " " + name)
        yield spec, score, inputs
    require(len(used) == len(metrics) and all(w == 1 for w in weights.values()), "Metric coverage or weights")
    require(specs["capability_weights"] == {c["name"]: c["weight"] for c in meta["capabilities"]},
            "Changed capability weights")
    shares = {c: Decimal(str(w)) for c, w in specs["capability_weights"].items()}
    require(shares.keys() == weights.keys() and all(w > 0 for w in shares.values()) and
            sum(shares.values()) == 1, "Invalid overall weights")
    overall = rows(folder, "overall.csv")
    # Rebuild both compatibility exports from exactly the matrix inputs.
    core = rows(folder, "core-coverage.csv")
    summary = rows(folder, "coverage.csv")
    require(len(core) == len(scores) and [r["Model"] for r in summary] == meta["models"], "Input coverage rows")
    for row in summary:
        model = row["Model"]
        expected = defaultdict(int)
        for group, entry in zip(specs["groups"], core, strict=True):
            cap = group["capability"]
            total = len(group["inputs"])
            found = sum(metrics[i - 1][model] != "" for i in group["inputs"])
            require((entry["Capability"], entry["Benchmark"], entry[model]) ==
                    (cap, group["name"], f"{found}/{total}"), "Input coverage by group")
            expected[cap] += total
        count = sum(expected.values())
        require(all(row[cap] == f"{n}/{n}" for cap, n in expected.items())
                and row["Core inputs"] == f"{count}/{count}" and row["Missing inputs"] == "0"
                and row["Scored benchmarks"] == f"{len(scores)}/{len(scores)}" and row["Coverage"] == "100.00%",
                "Overall input coverage")
    require([r["Model"] for r in overall] == meta["models"], "Overall profile order")
    totals = [sum(Decimal(r[c]) * w for c, w in shares.items()) for r in overall]
    for row, total in zip(overall, totals):
        require(abs(total - Decimal(row["Overall"])) < Decimal("1e-9"), "Weighted overall score")
        require(int(row["Rank"]) == 1 + sum(v > total for v in totals), "Weighted overall rank")


def pages(folder, table):
    meta = read(folder / "release.json")
    models = meta["models"]
    weights = {c["name"]: c["weight"] for c in meta["capabilities"]}
    groups = list(scoring(folder))
    pointer = read(folder.parents[1] / "latest.json")
    index, selected = provenance.resolve(folder, pointer, groups)
    cards = {}
    for mid, config in voicebench.load(folder, groups, index, selected).items():
        score_details.validate_observations(config)
        cards["voicebench", mid] = config
        yield folder / "configurations" / "voicebench" / f"{mid}.md", voicebench.page(config, table)
    for spec, _, inputs in groups:
        bid = spec["benchmark_id"]
        if bid == "voicebench":
            continue
        for mid in index["models"].values():
            item = provenance.load_card(folder, index, bid, mid)
            score_details.validate(item, spec["id"], inputs, selected[spec["id"], mid])
            score_details.validate_observations(item)
            cards[bid, mid] = item
            path = folder / "configurations" / bid / f"{mid}.md"
            yield path, score_details.page(item, spec["name"], table, index["records"][bid]["file"])
    for spec, _, _ in groups:
        for mid in index["models"].values():
            accounting.validate(cards[spec["benchmark_id"], mid], spec)
    yield folder / "configuration-matrix.csv", score_details.matrix(index, groups, cards)
    for spec, score, inputs in groups:
        title = spec["name"]
        slug = spec["id"]
        catalog = spec["benchmark_id"]
        lines = [
            f"# {title} · {folder.name}",
            f'[All results](../../../README.md) · [Frozen leaderboard](../README.md) · '
            f'[Scoring rules](../scoring.json) · [Full precision](../metrics.csv)',
            f'**{spec["capability"]}** · {weights[spec["capability"]]:.0%} of overall · Weight within capability **{spec["weight"]}** · {score["Rule"]}',
        ]
        if score["Notes"]:
            lines.append("**Release note**　" + score["Notes"])
        lines.append("**Scoring denominator**　" + spec["sample_policy"]["denominator_rule"])
        if (folder / "protocols/README.md").is_file():
            lines.append("[Scoring protocols, denominators and exclusions](../protocols/README.md)")
        record = index["records"][catalog]["file"]
        lines += ["## Model configurations",
                  f"[Record bundle](../../../records/{record}) · "
                  "[All scores and configurations](../configuration-matrix.csv) · "
                  "[Configuration guide](../../../records/README.md)"]
        paths = {model: f"../configurations/{catalog}/{index['models'][model]}.md" for model in models}

        def cell(model, i, row):
            value = row[model]
            if value:
                anchor = voicebench.anchor(voicebench.SECTION[i]) if catalog == "voicebench" else f"metric-{i}"
                item = cards[catalog, index["models"][model]]
                link = f"[{value}]({paths[model]}#{anchor})"
                if item.get("observations", {}).get(str(i), {}).get("estimated"):
                    return link + " **Estimated**"
                if i in spec["inputs"] and (marker := item["groups"][slug].get("comparison")):
                    return link + f" · {marker}"
                return link
            return value or "—"

        summary, notes = [], []
        for model in models:
            item = cards[catalog, index["models"][model]]
            account = item["groups"][slug]["sample_accounting"]
            counts = score_details.coverage(account["scored"], account["planned"]) + " " + account["unit"]
            if len(account["ranked_subsets"]) > 1:
                counts += " · " + score_details.subset_coverage(item, slug)[0]
            elif slug == "hallu-fdb":
                counts += " (English)"
            value = display(score[model])
            if marker := item["groups"][slug].get("comparison"):
                value += f" · {marker}"
            summary.append([model, value, f"[View config]({paths[model]})", counts])
            group_notes = item.get("group_notes", {}).get(slug, item["notes"])
            if group_notes:
                notes.append(f"- **{model}**　" + " ".join(group_notes))
        lines += [table(["Model", "Score / 100", "Configuration", "Ranked sample coverage"], summary, 4).rstrip(),
                  "Coverage shows scored / planned samples for ranking. See the [matrix](../configuration-matrix.csv) for the ranked and diagnostic subsets."]
        if notes:
            lines += ["### Comparison notes", chr(10).join(notes)]
        lines.append("**Click a metric value below** to see its subset, inference settings and scoring method.")
        lines += ["## Metric detail",
                  "Row numbers count data rows in `metrics.csv` from one. Only **Main Value** rows "
                  "enter the group score. Values retain their original scales. A dash indicates missing data.",
                  table(["Row", "Subset", "Metric", "Scale", "Direction", "Role", *models],
                        [[i, *(r[k] for k in ("Subset", "Metric", "Scale", "Direction", "Role")),
                          *(cell(m, i, r) for m in models)] for i, r in inputs.items()], 6)]
        lines += ["## Reproduction",
                  f"Run `gigacompass inspect {catalog} --task s2s` for the current data sources. "
                  "Run `python3 scripts/build.py --check` to validate the archived scores offline. "
                  "Current provider defaults cannot identify historical settings."]
        yield folder / "benchmarks" / (slug + ".md"), "\n\n".join(lines) + "\n"


def links(folder, table):
    return table(["Capability", "Scored group", "Weight", "Core metrics"],
                 [[g["capability"], f'[{g["name"]}](snapshots/{folder.name}/benchmarks/{g["id"]}.md)',
                   g["weight"], len(g["inputs"])] for g, _, _ in scoring(folder)], 2)
