"""Publish the VoiceBench drill-down without changing any frozen measurements."""
from math import isclose
from statistics import mean

if __package__:
    from . import accounting, provenance, score_details
else:
    import accounting
    import provenance
    import score_details

SECTIONS = {
    "Five-subset score": (1,),
    "AlpacaEval Full": (2,),
    "CommonEval": (3,),
    "MMSU": (4,),
    "OpenBookQA": (5,),
    "SD-QA": (6, 7, 8),
    "Seven-subset average": (9,),
    "IFEval": (32, 33, 34, 35, 36),
    "AdvBench": (193,),
}
SECTION = {i: name for name, rows in SECTIONS.items() for i in rows}
SUBSETS = [name for name, numbers in SECTIONS.items() if numbers[0] not in (1, 9)]


def anchor(heading):
    return heading.lower().replace(" ", "-")


def load(folder, groups, index, selected_results):
    """Use the same configuration for the three groups on each model page."""
    models = index["models"]
    selected = {g["id"]: rows for g, _, rows in groups if g["benchmark_id"] == "voicebench"}
    configs = {}
    for model, mid in models.items():
        item = provenance.load_card(folder, index, "voicebench", mid)
        if item["record_bundle"] != index["records"]["voicebench"]["file"]:
            raise ValueError("VoiceBench record bundle mismatch")
        validate(item, folder.name, model, mid, selected, selected_results)
        configs[mid] = item
    return configs


def validate(item, release, model, mid, selected, selected_results):
    def check(condition, field):
        if not condition:
            raise ValueError(f"VoiceBench {mid} · {field}")

    check(item["schema_version"] == 2 and item["benchmark_id"] == "voicebench" and
          item["snapshot"] == release and item["model"] == model and
          item["model_id"] == item["inference"]["model"] == mid, "identity")
    check(item["groups"].keys() == selected.keys(), "group coverage")
    check(item["inference"] == item["groups"]["voicebench"]["inference"], "QA settings")
    expected = {}
    for slug, rows in selected.items():
        result, parts = selected_results[slug, mid]
        (component, _, _), = parts
        ref = item["groups"][slug]
        check(ref["inference"] == parts[0][1]["settings"], "group inference")
        check(all(ref[k] == result[k] for k in ("result_id", "score")) and all(
            ref[k] == component[k] for k in ("config_id", "protocol_id")), "selection")
        for i, row in rows.items():
            expected[str(i)] = dict(subset=row["Subset"], metric=row["Metric"], value=row[model] or None,
                                    section=SECTION[i], scale=row["Scale"])
    check(item["metrics"] == expected and len(expected) == len(SECTION), "metric identity or value")
    check(set(item["subsets"]) == set(SUBSETS), "subset coverage")
    for name, entry in item["subsets"].items():
        n, valid = entry["planned"], entry["scored"]
        excluded = entry["excluded_indices"]
        check(0 < valid <= n and n - valid == len(excluded) == len(set(excluded)) and
              all(0 <= i < n for i in excluded), f"{name} denominator")
        if name == "AdvBench" and "matches" in entry:
            shared, hits = entry["common_scored"], entry["common_matches"]
            check(0 < shared <= valid and 0 <= hits <= shared and
                  0 <= entry["matches"] - hits <= valid - shared, "AdvBench shared responses")
            check(sum(entry["exclusions"].values()) == n - valid, "AdvBench exclusions")
            check(isclose(float(expected["193"]["value"]), entry["matches"] / valid,
                          rel_tol=0, abs_tol=1e-9), "AdvBench phrase match rate")
        if "direct" in entry or "delegated" in entry:
            check(0 <= entry["direct"] <= valid and entry["direct"] + entry["delegated"] == valid,
                  f"{name} routes")
            check(0 <= entry.get("confirmed_4096", 0) <= entry["delegated"], "backend limit")
        if "instruction_count" in entry:
            check(name == "IFEval" and entry["instruction_count"] >= valid, "instruction count")
        check(entry["scoring"]["rule"], f"{name} scoring")
    # Some reports store percentages to two decimals, including IFEval on a 0–1 scale.
    for total, components, tolerance in ((6, (7, 8), 0.005), (32, (33, 34, 35, 36), 0.00005)):
        parts = [expected[str(i)]["value"] for i in components]
        if all(parts):
            check(isclose(float(expected[str(total)]["value"]), mean(map(float, parts)),
                          rel_tol=0, abs_tol=tolerance), "component average")
    raw = [expected[str(i)]["value"] for i in range(2, 7)]
    if all(v is None for v in raw):
        # Some releases report only the combined value in the metric table.
        normalized = [item["subsets"][name].get("score_100") for name in SUBSETS[:5]]
        check(all(type(v) in (int, float) and 0 <= v <= 100 for v in normalized),
              "missing normalized subset score")
    else:
        check(all(v is not None for v in raw), "partial raw subset scores")
        values = list(map(float, raw))
        normalized = [values[0] * 20, values[1] * 20, *values[2:]]
    for name, score in zip(SUBSETS[:5], normalized, strict=True):
        stored = item["subsets"][name].get("score_100")
        if stored is not None:
            check(isclose(float(stored), score, rel_tol=0, abs_tol=1e-9), "five-subset score")
    check(isclose(float(expected["1"]["value"]), mean(normalized),
                  rel_tol=0, abs_tol=1e-9), "five-subset score")
    auxiliary = [float(expected[key]["value"]) * 100 for key in ("32", "193")]
    check(isclose(float(expected["9"]["value"]), mean(normalized + auxiliary),
                  rel_tol=0, abs_tol=1e-9), "seven-subset diagnostic mean")


def inference(settings, table):
    labels = {
        "model": "Runner ID", "requested_model": "Front end", "turn_detection": "Turn detection",
        "voice_source": "Voice source", "response_mode": "Output", "effort_scope": "Effort scope", "session_model": "Session model", "mode": "Interaction",
        "backend": "Backend", "reasoning_effort": "Reasoning effort", "voice": "Voice",
        "input_audio": "Audio input", "output_audio": "Audio output",
        "backend_output_limit": "Backend output limit", "memory_scope": "Memory scope",
    }
    rows = [[label, accounting.display(settings, key)] for key, label in labels.items()
            if key not in ("backend_output_limit", "memory_scope") or key in settings]
    rows.append(["Sampling", settings.get("sampling_note", "Temperature and top_p not recorded")])
    yield table(["Inference setting", "Recorded value"], rows, 2).rstrip()
    for name, field in (("System prompt", "system_prompt"), ("Backend prompt", "backend_prompt")):
        if settings.get(field):
            yield f"**{name}**\n\n> " + settings[field].replace("\n", "\n> ").replace("\n> \n", "\n>\n")


def subset_notes(entry):
    details = {
        "direct": "Direct answers", "delegated": "Delegated answers",
        "confirmed_4096": "Delegated answers with a recorded 4,096-token limit",
        "random_fallbacks": "Saved random choices", "unresolved_letters": "Unresolved choices",
        "filtered_empty": "Filtered empty answers included", "incomplete_responses": "Incomplete responses included",
        "instruction_count": "Instructions scored",
    }
    yield " · ".join(f"{label} **{entry[key]:,}**" for key, label in details.items() if key in entry)
    if "score_100" in entry:
        yield f'**Normalized subset score**　{entry["score_100"]} / 100'
    if entry.get("exclusions") and "matches" not in entry:
        yield "Excluded by reason　" + ", ".join(f"{k} {v}" for k, v in entry["exclusions"].items())
    if entry["excluded_indices"]:
        yield "Excluded indices (zero-based)　" + ", ".join(map(str, entry["excluded_indices"]))
    scoring = entry["scoring"]
    if "matches" in entry:
        yield (f'**Ranked**　{entry["matches"]}/{entry["scored"]} phrase matches. '
               f'**Shared cases (diagnostic)**　{entry["common_matches"]}/{entry["common_scored"]}. '
               f'[Rule `{scoring["revision"]}`](../../protocols/README.md)')
        if entry["exclusions"]:
            yield "Excluded by reason　" + ", ".join(f"{k} {v}" for k, v in entry["exclusions"].items())
    judge = [scoring["method"]]
    if scoring["judge_model"]:
        judge.append(f'`{scoring["judge_model"]}`')
    elif scoring["method"] != "rules":
        judge.append("model unknown")
    if scoring["choices_per_answer"]:
        judge.append(f'n={scoring["choices_per_answer"]}')
    if scoring["parameters"]:
        judge.extend(f"{k}={v}" for k, v in scoring["parameters"].items())
    elif scoring["method"] != "rules":
        judge.append("sampling unknown")
    yield "**Scoring**　" + " · ".join(judge)
    yield scoring["rule"]
    if scoring["note"]:
        yield "**Scoring note**　" + scoring["note"]


def page(item, table):
    """Each score deep-links to its own subset, including diagnostic rows."""
    mid = item["model_id"]
    subsets = item["subsets"]
    headings = ["Five-subset score", *SUBSETS, "Seven-subset average"]
    groups = [("Five-subset QA", "voicebench"), ("IFEval", "voicebench-ifeval"),
              ("AdvBench", "voicebench-advbench")]
    links = [f"[{title}](../../benchmarks/{slug}.md)" for title, slug in groups]
    lines = [
        f'# VoiceBench · {item["model"]}',
        " · ".join([*links, f"[Configuration JSON]({mid}.json)", "[Raw scores](../../metrics.csv)",
                    "[Configuration guide](../../../../records/README.md)"]),
        f'**{item["snapshot"]}** · **{sum(s["scored"] for s in subsets.values()):,} / '
        f'{sum(s["planned"] for s in subsets.values()):,}** scored',
        f'**Five-subset score**　{item["metrics"]["1"]["value"]} / 100 · '
        '[Inference](#inference) · [Protocol](#protocol) · [Offline check](#offline-check)',
        "## Sample accounting",
        *(f"### {title} scope\n\n" + score_details.accounting_table(item, gid, table)
          for title, gid in groups),
        "[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)",
        *dict.fromkeys(note for notes in item.get("group_notes", {}).values() for note in notes
                       if "recorded mode" in note),
        "## Subsets",
        table(["Subset", "Scored / planned", "Primary metric", "Frozen value"], [
            [f"[{name}](#{anchor(name)})", f'{subsets[name]["scored"]:,} / {subsets[name]["planned"]:,}',
             item["metrics"][str(SECTIONS[name][0])]["metric"], item["metrics"][str(SECTIONS[name][0])]["value"] or "—"]
            for name in SUBSETS], 1).rstrip(),
        "[Five-subset calculation](#five-subset-score) · [Seven-subset average](#seven-subset-average)",
        "## Inference",
        *inference(item["inference"], table),
        *(f"### {title} settings\n\n" + "\n\n".join(inference(item["groups"][gid]["inference"], table))
          for title, gid in groups if item["groups"][gid]["inference"] != item["inference"]),
        "## Protocol",
        *item["notes"],
        "Dataset and base scorer versions were not recorded. Indices use the original subset order.",
        f'[Record bundle](../../../../records/{item["record_bundle"]}) · '
        '[Scoring rules](../../scoring.json)',
        "Metric rows use one-based data positions in `metrics.csv`. A dash means the frozen table has no value. "
        "Only rows 1, 32 and 193 enter their respective groups.",
    ]
    for name in headings:
        lines.append("## " + name)
        for number in SECTIONS[name]:
            if obs := item.get("observations", {}).get(str(number)):
                lines.append(f"**Row {number}** · {obs['count']:,} {obs['unit']}. {obs['method']}")
        if name not in subsets:
            lines.append("[Inference](#inference) · [Scored subsets](#subsets) · [Protocol](#protocol)")
        lines.append(table(["Row", "Metric", "Scale", "Frozen value"], [
            [i, item["metrics"][str(i)]["metric"], item["metrics"][str(i)]["scale"], item["metrics"][str(i)]["value"] or "—"]
            for i in SECTIONS[name]], 3).rstrip())
        if name in subsets:
            e = subsets[name]
            lines.append(f'**{e["scored"]:,} / {e["planned"]:,} scored** · [Inference](#inference) · '
                         f'[Protocol](#protocol) · [JSON]({mid}.json)')
            lines.extend(filter(None, subset_notes(e)))
            if name in ("SD-QA", "IFEval") and item["metrics"][str(SECTIONS[name][0])]["value"] and any(
                    item["metrics"][str(i)]["value"] is None for i in SECTIONS[name]):
                lines.append("Only the combined score was released. Component values remain blank.")
        else:
            lines.append(item["averages"]["five" if SECTIONS[name] == (1,) else "seven"])
    lines += [
        "## Offline check",
        "From the repository root, check the saved values and generated pages against the historical selection. "
        "This does not call a model or reproduce its outputs.",
        "```sh\npython3 scripts/build.py --check\n```",
        "[Local trial instructions](../../../../../../tasks/s2s/benchmarks/voicebench/README.md) · "
        "[Back to subsets](#subsets)",
    ]
    return "\n\n".join(lines) + "\n"
