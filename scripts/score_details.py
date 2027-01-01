"""Check public model settings and render developer-facing result pages."""
import csv
import io
from math import isclose
from collections import defaultdict

if __package__:
    from . import accounting, provenance
else:
    import accounting
    import provenance


def label(value):
    if value is None or value == "":
        return "Not recorded"
    if isinstance(value, dict):
        return ", ".join(f"{k}={v}" for k, v in value.items()) or "Not recorded"
    return str(value)


def percentage(n, total):
    return round(100 * n / total, 2) if n is not None and total else None


def coverage(n, total):
    if n is None and total is None:
        return "—"
    pct = percentage(n, total)
    return f"{n}/{total} ({pct:.2f}%)" if pct is not None else f"{label(n)} / {label(total)}"


def validate(item, group, rows, selection):
    result, parts = selection
    check = provenance.check
    check(set(item["groups"]) == {group}, "group identity")
    ref = item["groups"][group]
    check(all(ref[k] == result[k] for k in ("result_id", "score")), "score reference")
    for k in ("protocol_id", "config_id"):
        check(ref[k] == (parts[0][0][k] if len(parts) == 1 else None), "configuration reference")
    check(len(parts) == len(item["components"]), "component count")
    bindings = {}
    for n, ((part, config, protocol), c) in enumerate(zip(parts, item["components"], strict=True), 1):
        check(all(c[k] == v for k, v in part.items()) and c["configuration"] == config, "component settings")
        check(item["protocol"] == protocol and item["scoring"]["rule"] == protocol["metric_rule"],
              "scoring rule")
        check(config or (item["notes"] and not c.get("requests")), "missing configuration note")
        if config and len(parts) == 1:
            check(all(item["inference"].get(k) == v for k, v in config["settings"].items()),
                  "inference settings")
        bindings.update(dict.fromkeys(part["inputs"], n))
        if "requests" in c:
            req = c["requests"]
            check(req["records"] > 0 and sum(v["count"] for v in req["variants"]) == req["records"],
                  "request counts")
        if "collection" in c:
            counts = c["collection"]
            check(0 <= counts["valid"] <= counts["planned"], "collection counts")
    subsets = defaultdict(list)
    check(set(item["metrics"]) == set(map(str, rows)), "metric rows")
    for number, row in rows.items():
        metric = item["metrics"][str(number)]
        subsets[row["Subset"]].append(number)
        check(all(metric[k.lower()] == row[k] for k in ("Subset", "Metric", "Scale", "Direction", "Role"))
              and metric["value"] == (row[item["model"]] or None), "metric definition or value")
        check(metric["section"] == f"Metric {number}", "metric anchor")
        check(metric["component"] == bindings.get(number), "metric configuration")
        if "diagnostic_component" in metric:
            check(number not in bindings and 1 <= metric["diagnostic_component"] <= len(parts),
                  "diagnostic configuration")
    check(subsets.keys() == item["subsets"].keys(), "subset coverage")
    for name, numbers in subsets.items():
        section = item["subsets"][name]
        count, total = section["scored"], section["planned"]
        check(numbers == section["rows"] and section["coverage_percent"] == percentage(count, total),
              "subset rows or percentage")
        check(count is None or (count >= 0 and (total is None or count <= total)), "subset count")


def group_subsets(item, group):
    for name, section in item["subsets"].items():
        if item["benchmark_id"] == "voicebench":
            assigned = {"AdvBench": "voicebench-advbench", "IFEval": "voicebench-ifeval"}.get(name, "voicebench")
            if group != assigned:
                continue
        yield name, section


def subset_coverage(item, gid):
    """Report ranked partitions once, keeping other metric populations separate."""
    group = item["groups"][gid]
    account = group["sample_accounting"]
    scopes = {k: item["subsets"][k] for k in account["ranked_subsets"]}
    details = group["evaluation"]["subsets"]
    # A group can have one aggregate input and a finer breakdown of those cases.
    # The language totals for HumDial, however, can include clean references.
    if len(scopes) == 1:
        parts = {k: v for k, v in details.items() if not v["diagnostic"]}
        if parts:
            scopes = parts

    def key(name):
        # Tau2Bench labels the same domains with "Audio / " in the metric table.
        return name.removeprefix("Audio / ").casefold()

    ranked = {key(k) for k in (*scopes, *account["ranked_subsets"])}
    diagnostics = {}
    for name, v in group_subsets(item, gid):
        if key(name) not in ranked and v["scored"] is not None:
            diagnostics[key(name)] = (name, v)
    for name, v in details.items():
        if v["diagnostic"] and key(name) not in ranked:
            diagnostics[key(name)] = (name, v)

    def render(parts):
        return " · ".join(f"{name} {coverage(v['scored'], v['planned'])}" for name, v in parts)

    return render(scopes.items()), render(diagnostics.values())


def observation_scope(item, number):
    """The count may describe a reference set, a subset or the inputs to a derived value."""
    obs = item.get("observations", {}).get(str(number))
    if not obs:
        return ""
    qualifier = "Estimated · " if obs.get("estimated") else ""
    return f"{qualifier}{obs['count']:,} {obs['unit']}"


def validate_observations(item):
    for key, reason in item.get("unavailable", {}).items():
        metric = item["metrics"][key]
        provenance.check(reason and metric["value"] is None and metric["role"] == "Diagnostic",
                         "invalid missing diagnostic")
    for key, meta in item.get("observations", {}).items():
        metric = item["metrics"].get(key)
        provenance.check(metric and metric["value"] is not None and metric.get("role") != "Main Value"
                         and type(meta.get("count")) is int and meta["count"] > 0
                         and all(isinstance(meta.get(k), str) and meta[k].strip() for k in ("unit", "method"))
                         and isinstance(meta.get("estimated", False), bool), "invalid diagnostic scope")
        if "operation" in meta:
            value = meta["numerator_or_sum"]
            op = meta["operation"]
            provenance.check(op in ("mean", "count", "percent"), "unknown diagnostic operation")
            if op != "count":
                value = value / meta["count"] * (100 if op == "percent" else 1)
            provenance.check(isclose(value, float(metric["value"]), rel_tol=0, abs_tol=1e-8),
                             "diagnostic value mismatch")


ACCOUNT_COLUMNS = {
    "unit": "Sample unit", "scope_status": "Counts for ranked subsets",
    "planned": "Planned", "collected_valid": "Valid at collection", "judged": "Judged",
    "scored": "Scored", "unscored": "Unscored", "coverage_percent": "Sample coverage (%)",
    "instructions": "Instructions scored", "numerator": "Numerator", "denominator": "Denominator", "denominator_unit": "Denominator unit",
    "denominator_rule": "Denominator rule", "exclusion_reason": "Exclusion reason",
}


def accounting_table(card, gid, table):
    item = card["groups"][gid]
    info = item["sample_accounting"]
    rows = [[title, label(info[key])] for key, title in ACCOUNT_COLUMNS.items() if key in info]
    ev = item.get("evaluation")
    if ev:
        broader = any(ev[k] != info.get(k) for k in ("planned", "collected_valid", "scored"))
        if broader:
            rows.append(["Ranked subset coverage", subset_coverage(card, gid)[0]])
        rows.extend([["ASR" if k == "asr" else k.replace("_", " ").capitalize(), label(ev[k])]
                     for k in ("source", "scoring_input", "asr", "evaluator")])
    text = table(["Measure", "Ranked scope"], rows, 2).rstrip()
    if ev:
        if broader:
            counts = coverage(ev["collected_valid"], ev["planned"])
            text += f"\n\n**Full collection** · {counts} valid {ev['unit']}. The routing counts below use this broader scope."
            if split := item.get("collection_breakdown"):
                text += f" Includes {split['interactions']} interactions and {split['clean_recordings']} clean recordings."
        if route := ev.get("routing"):
            counts = [[k.replace("_", " ").capitalize(), str(v)] for k, v in route.items()]
            text += "\n\n" + table(["Routing", "Recorded value"], counts, 2).rstrip()
    if ev and ev["subsets"]:
        data = []
        for name, part in ev["subsets"].items():
            scope = name + (" (diagnostic)" if part["diagnostic"] else "")
            route = part.get("routing", {})
            data.append([scope, part["unit"], part["planned"], part["collected_valid"], part["scored"],
                         part.get("score_100", "—"), route.get("delegated", part.get("delegated", "—")),
                         route.get("not_delegated", "—"), part.get("direct", "—"),
                         route.get("confirmed_by_receipt", "—"),
                         label(part["overrides"]) if part.get("overrides") else "—"])
        text += "\n\n" + table(["Collection subset" if broader else "Subset", "Unit", "Planned", "Collected", "Scored", "Score / 100",
                                  "Delegated", "Not delegated", "Direct", "Confirmed by receipt",
                                  "Settings differing from group"], data, 2).rstrip()
    return text


def metric_counts(item):
    scoring = item.get("scoring", {})
    for row, counts in scoring.get("metric_counts", {}).items():
        yield row, counts["numerator"], counts["denominator"]
    if "followups_answered" in scoring:
        yield "82", scoring["followups_answered"], scoring["followups"]


def disclosure(item):
    """Describe the available settings, without turning a profile name into request evidence."""
    components = item.get("components", [])
    if len(components) > 1:
        return "By component"
    if any(part.get("requests") for part in components):
        return "Includes request details"
    if item["inference"].get("effort_source"):
        return "Effort from profile label"
    if any(item["inference"].get(k) is not None for k in
           ("session_model", "voice", "backend", "input_audio", "temperature", "delegation")):
        return "Includes session settings"
    if item["inference"].get("response_mode") or item["inference"].get("mode"):
        return "Response mode available"
    return "Session settings not recorded"


MATRIX_COLUMNS = (
    "Release", "Capability", "Group", "Model", "Runner ID", "Score", "Core inputs",
    "Sample unit", "Planned", "Valid at collection", "Scored", "Sample coverage (%)",
    "Ranked subset coverage", "Diagnostic subset coverage", "Exclusion reason",
    "Requested model", "Session model", "Response mode", "Voice", "Turn detection",
    "Delegation", "Backend", "Reasoning effort", "Scoring input", "ASR", "Evaluator",
    "Numerator", "Denominator", "Denominator unit", "Scoring rule", "Notes", "Page", "JSON",
)


def matrix_row(index, spec, group_rows, item):
    gid, bid = spec["id"], spec["benchmark_id"]
    group = item["groups"][gid]
    model, mid = item["model"], item["model_id"]
    settings = group.get("inference", item["inference"])
    ev = group["evaluation"]
    account = group["sample_accounting"]
    available = sum(group_rows[i][model] != "" for i in spec["inputs"])
    ranked, diagnostic = subset_coverage(item, gid)
    path = f"configurations/{bid}/{mid}"
    notes = list(item.get("group_notes", {}).get(gid, item["notes"]))
    if len(item.get("components", [])) > 1:
        notes.append("See component settings for each scoring input.")
    if item.get("unavailable"):
        notes.append("Unavailable diagnostic rows: " + ", ".join(item["unavailable"]) + ".")

    def setting(field):
        value = accounting.display(settings, field)
        if field == "session_model" and settings.get("session_version_source"):
            return f"{value} ({settings['session_version_source']})"
        return value

    return {
        "Release": index["release_id"], "Capability": spec["capability"], "Group": spec["name"],
        "Model": model, "Runner ID": mid, "Score": group["score"],
        "Core inputs": f"{available}/{len(spec['inputs'])}",
        "Sample unit": account["unit"], "Planned": account["planned"],
        "Valid at collection": account["collected_valid"], "Scored": account["scored"],
        "Sample coverage (%)": f"{account['coverage_percent']:.2f}",
        "Ranked subset coverage": ranked, "Diagnostic subset coverage": diagnostic,
        "Exclusion reason": account.get("exclusion_reason", ""),
        "Requested model": setting("requested_model"), "Session model": setting("session_model"),
        "Response mode": setting("response_mode"), "Voice": setting("voice"),
        "Turn detection": setting("turn_detection"), "Delegation": setting("delegation"),
        "Backend": setting("backend"), "Reasoning effort": setting("reasoning_effort"),
        "Scoring input": ev["scoring_input"], "ASR": ev["asr"], "Evaluator": ev["evaluator"],
        "Numerator": account.get("numerator", ""), "Denominator": account.get("denominator", ""),
        "Denominator unit": account.get("denominator_unit", account["unit"] if "numerator" in account else ""),
        "Scoring rule": spec["rule"], "Notes": " ".join(notes), "Page": path + ".md", "JSON": path + ".json",
    }


def matrix(index, groups, cards):
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=MATRIX_COLUMNS, lineterminator="\n")
    writer.writeheader()
    for spec, _, group_rows in groups:
        for mid in index["models"].values():
            item = cards[spec["benchmark_id"], mid]
            writer.writerow(matrix_row(index, spec, group_rows, item))
    return output.getvalue()


def page(item, title, table, record):
    group, choice = next(iter(item["groups"].items()))
    mid = item["model_id"]
    marker = choice.get("comparison")
    suffix = f" · {marker}" if marker else ""
    lines = [
        f"# {title} · {item['model']}",
        f"[Compare models](../../benchmarks/{group}.md) · [Configuration JSON]({mid}.json) · "
        f"[Record bundle](../../../../records/{record}) · [Scoring rules](../../scoring.json) · "
        "[Configuration guide](../../../../records/README.md)",
        f"**{item['snapshot']}**　Score **{choice['score']} / 100**{suffix} · "
        "[Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)",
        *item["notes"],
        "## Sample accounting",
        accounting_table(item, group, table),
        "[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)",
        "## Inference",
        "**" + disclosure(item) + ".** Not recorded means there is no confirmed value. "
        "Service default means the parameter was omitted. Check each field separately.",
    ]
    if len(item["components"]) == 1:
        settings = item["groups"][group].get("inference", item["inference"])
        rows = [[key, label(accounting.display(settings, key))] for key in settings]
        lines.append(table(["Setting", "Recorded value"], rows, 2).rstrip())
    else:
        lines.append("This score combines different settings. Each component lists its scoring inputs.")
    for i, c in enumerate(item["components"], 1):
        cfg = c["configuration"]
        rows = [["Configuration", cfg["label"] if cfg else "Not recorded"]]
        if cfg:
            rows.extend([k, label(v)] for k, v in cfg["settings"].items())
        if "reuse" in c:
            rows.append(["Shared front end", c["reuse"]])
        if "collection" in c:
            counts = c["collection"]
            rows.extend([["Mode", counts["recorded_mode"]],
                         ["Valid / planned at collection", coverage(counts["valid"], counts["planned"])]])
        stats = c.get("statistics", {})
        rows.extend([k, label(v)] for k, v in stats.items())
        if stats.get("delegated") is not None and stats.get("scored"):
            rows.extend([["Direct", stats["scored"] - stats["delegated"]],
                         ["Delegated / scored", coverage(stats["delegated"], stats["scored"])]])
        if "quality_judge" in c:
            rows.append(["Interruption quality judge", c["quality_judge"]])
        if "requests" in c:
            req = c["requests"]
            rows.append(["Request scope", f"{req['records']} · {req['scope']}"])
            for variant in req["variants"]:
                rows.append([f"Settings ({variant['count']})", label(variant["settings"])])
        lines += [f"### Component {i}", " · ".join(f"[Row {r}](#metric-{r})" for r in c["inputs"]),
                  table(["Setting", "Value"], rows, 2).rstrip()]
    scoring = item["scoring"]
    def scoring_value(key, value):
        if value is None:
            if key == "judge_model" and scoring.get("behavior_judge"):
                return scoring["behavior_judge"] + " (behavior)"
            if key == "asr" and scoring.get("answer_source") in ("Generated text (S2T)", "Final native captions"):
                return "Not applicable"
        return label(value)
    lines += ["## Scoring", table(["Field", "Value"],
              [[k, scoring_value(k, v)] for k, v in scoring.items() if k not in ("trial_counts", "metric_counts")] +
              [[k, label(item["protocol"][k])] for k in ("dataset_revision", "scorer_revision")], 2).rstrip()]
    fractions = [[f"[{r}](#metric-{r})", item["metrics"][r]["metric"], f"{k}/{n}"]
                 for r, k, n in metric_counts(item)]
    if fractions:
        lines += ["### Counts by metric", table(["Row", "Metric", "Numerator / denominator"], fractions, 1).rstrip()]
    if trials := item["scoring"].get("trial_counts"):
        lines += ["### Task success by domain and trial",
                  table(["Domain", "Trial (zero-based)", "Passed / scored"],
                        [[t["domain"], t["trial"], f'{t["passed"]}/{t["scored"]}'] for t in trials], 1).rstrip()]
    inventory = item["protocol"]["inventory_candidates"]
    if inventory:
        lines += ["Dataset inventory sizes can differ from the number of scored examples.",
                  table(["Input list", "Items"], [[v["subset"], v["count"]] for v in inventory]).rstrip()]
    lines += ["## Subsets",
              "Scored counts can differ from valid inputs at collection. A dash indicates an unknown count.",
              table(["Subset", "Scored / planned", "Metric rows"],
                    [[s, coverage(x["scored"], x["planned"]),
                      " · ".join(f"[{n}](#metric-{n})" for n in x["rows"])]
                     for s, x in item["subsets"].items()], 3).rstrip()]
    for i, c in enumerate(item["components"], 1):
        if c.get("additional_counts"):
            lines += [f"### Additional counts for component {i}",
                      table(["Subset", "Scored"],
                            [[v.get(k, "—") for k in ("subset", "scored")]
                             for v in c["additional_counts"]], 2).rstrip()]
    for number, m in item["metrics"].items():
        n = m["component"] or m.get("diagnostic_component")
        link = f"[Component {n}](#component-{n})" if n else "Diagnostic only"
        detail = ""
        if obs := item.get("observations", {}).get(number):
            detail = f"**{observation_scope(item, number)}**. {obs['method']}\n\n"
            if "operation" in obs:
                fields = [[k, label(v)] for k, v in obs.items() if k not in ("method", "inference")]
                fields.extend([k, label(v)] for k, v in obs.get("inference", {}).items())
                detail += table(["Diagnostic setting", "Value"], fields, 2).rstrip() + "\n\n"
        elif reason := item.get("unavailable", {}).get(number):
            detail = f"**Unavailable** · {reason}\n\n"
        lines += [f"## Metric {number}", detail + table(["Subset", "Metric", "Scale", "Value", "Role"],
                  [[m["subset"], m["metric"], m["scale"], m["value"] or "—", m["role"]]], 5).rstrip(),
                  link + " · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)"]
    return "\n\n".join(lines) + "\n"
