"""Public sample accounting for a single score, independent of input completeness."""
from decimal import Decimal, ROUND_HALF_UP
from math import isclose


def scope(card, spec):
    """Select scoring subsets only. Diagnostics can overlap or use other populations."""
    for name, subset in card["subsets"].items():
        if card["benchmark_id"] == "voicebench":
            group = {"AdvBench": "voicebench-advbench", "IFEval": "voicebench-ifeval"}.get(name, "voicebench")
            if group == spec["id"]:
                yield name, subset
        elif set(spec["inputs"]).intersection(subset["rows"]):
            yield name, subset


def validate_routing(scope):
    """Untriggered delegation may include silence. Only report direct answers if identified."""
    route = scope.get("routing")
    if not route:
        return
    total = {"scored": scope["scored"], "collected": scope["collected_valid"]}.get(route["basis"])
    if "not_delegated" in route:
        if "direct" in route or "silent_without_delegation" in route:
            raise ValueError("Overlapping routing counts")
        parts = [route["delegated"], route["not_delegated"]]
    else:
        parts = [route["delegated"], route["direct"], route["silent_without_delegation"]]
    if any(type(n) is not int or n < 0 for n in parts) or sum(parts) != total:
        raise ValueError("Routing counts do not match the declared scope")
    receipts = route.get("confirmed_by_receipt", 0)
    if type(receipts) is not int or not 0 <= receipts <= route["delegated"]:
        raise ValueError("Invalid delegation receipt count")


def sample_counts(record):
    values = tuple(record[k] for k in ("planned", "collected_valid", "scored"))
    planned, valid, scored = values
    if not all(type(n) is int for n in values) or not 0 <= scored <= valid <= planned or not planned:
        raise ValueError("Invalid sample counts")
    return values


def ranked_counts(group, gid, sections):
    """Keep routing on its original population, even when ranking uses a subset."""
    ev = group["evaluation"]
    raw = sample_counts(ev)
    validate_routing(ev)
    primary = []
    for subset in ev["subsets"].values():
        counts = sample_counts(subset)
        validate_routing(subset)
        if not subset["diagnostic"]:
            primary.append(counts)

    # Non-diagnostic detail rows partition the collection. Some groups only
    # report its aggregate. For HumDial these partitions can include references.
    if gid != "hallu-fdb" and primary and tuple(map(sum, zip(*primary))) != raw:
        raise ValueError("Inconsistent collection breakdown")
    ranked = raw
    if gid == "humdial-fdbench" and ev["unit"] == "recordings":
        # A recording collection includes both interactions and clean references.
        split = group.get("collection_breakdown", {})
        valid = split.get("interactions")
        clean = split.get("clean_recordings")
        if (type(clean) is not int or type(valid) is not int or clean < 0 or valid + clean != raw[1]
                or set(sections) != {"ZH", "EN"}):
            raise ValueError("Invalid HumDial interaction and reference counts")
        ranked = (sum(p["planned"] for p in sections.values()), valid,
                  sum(p["scored"] for p in sections.values()))
    elif "collection_breakdown" in group:
        raise ValueError("Unexpected reference recording counts")
    elif gid == "hallu-fdb":
        en = ev["subsets"]["English"]
        if en["diagnostic"] or not ev["subsets"]["Chinese"]["diagnostic"]:
            raise ValueError("Invalid HalluFDB language scope")
        ranked = sample_counts(en)
        # The collection can cover English only or both languages.
        zh = sample_counts(ev["subsets"]["Chinese"])
        if raw not in (ranked, tuple(a + b for a, b in zip(ranked, zh))):
            raise ValueError("Recording totals do not match the language breakdown")
    planned, valid, scored = ranked
    if not 0 <= scored <= valid <= planned or planned <= 0:
        raise ValueError("Invalid ranked sample counts")
    if all(p["scored"] is not None and p["planned"] is not None for p in sections.values()):
        if (sum(p["planned"] for p in sections.values()) != planned
                or sum(p["scored"] for p in sections.values()) != scored):
            raise ValueError("Ranked sample counts do not match the scoring subsets")
    return ranked


def counts(card, spec):
    """Never pool unrelated rates or infer a sample size from a rounded percentage."""
    sections = dict(scope(card, spec))
    if not sections:
        raise ValueError("Missing scored scope")
    policy = spec["sample_policy"]
    known = [s for s in sections.values() if s["scored"] is not None and s["planned"] is not None]
    for subset in sections.values():
        n, total = subset["scored"], subset["planned"]
        if n is not None and (type(n) is not int or n < 0):
            raise ValueError("Invalid scored count")
        if total is not None and (type(total) is not int or total <= 0 or n is not None and n > total):
            raise ValueError("Invalid planned count")
    status = "Not recorded"
    if len(known) == len(sections):
        status = "All scopes reported"
    elif any(s["scored"] is not None for s in sections.values()):
        status = "Partial"
    out = dict(unit=policy["unit"], scope_status=status, denominator_rule=policy["denominator_rule"])
    out["ranked_subsets"] = list(sections)
    parts = card.get("components", [])
    if len(parts) == 1 and "collection" in parts[0] and policy.get("same_collection_unit"):
        out["collected_valid"] = parts[0]["collection"]["valid"]
    if len(sections) == 1:
        s, = sections.values()
        n, total = s["scored"], s["planned"]
        if n is not None:
            out["scored"] = n
        if total is not None:
            out["planned"] = total
        if n is not None and total is not None:
            out.update(unscored=total - n, coverage_percent=round(100 * n / total, 2))
            if s.get("exclusions"):
                out["exclusion_reason"] = ", ".join(f"{key} ({count})" for key, count in s["exclusions"].items())
            if spec["id"] == "voicebench-ifeval" and s.get("instruction_count"):
                out["instructions"] = s["instruction_count"]
            if spec["id"] == "voicebench-advbench":
                out.update(numerator=s["matches"], denominator=n)
    # Collection coverage and a metric's denominator can have different units.
    group = card["groups"][spec["id"]]
    if group.get("evaluation"):
        planned, valid, scored = ranked_counts(group, spec["id"], sections)
        out.update(planned=planned, collected_valid=valid, scored=scored,
                   unscored=planned - scored, coverage_percent=round(100 * scored / planned, 2))
    scoring = card.get("scoring", {})
    for field in ("judged", "numerator", "denominator", "denominator_unit", "exclusion_reason"):
        if field in scoring:
            out[field] = scoring[field]
    if "numerator" in out:
        k, n = out["numerator"], out["denominator"]
        if type(k) is not int or type(n) is not int or n <= 0 or not 0 <= k <= n:
            raise ValueError("Invalid score fraction")
        score = Decimal(card["groups"][spec["id"]]["score"])
        expected = Decimal(100 * k) / n
        if "reported_decimals" in scoring:
            digits = scoring["reported_decimals"]
            if type(digits) is not int or digits not in (2, 3):
                raise ValueError("Invalid reporting precision")
            expected = expected.quantize(Decimal(1).scaleb(-digits), rounding=ROUND_HALF_UP)
        if abs(expected - score) > Decimal("1e-8"):
            raise ValueError("Numerator or denominator does not explain score")
    if "judged" in out and (type(out["judged"]) is not int or not 0 <= out["judged"] <= out["planned"]):
        raise ValueError("Invalid judgment count")
    return out


def validate(card, spec):
    item = card["groups"][spec["id"]]
    if counts(card, spec) != item["sample_accounting"]:
        raise ValueError("Stale sample accounting")
    if spec["id"] in ("dna", "cdna"):
        key = "180" if spec["id"] == "dna" else "187"
        scope = item["sample_accounting"]
        obs = card.get("observations", {}).get(key, {})
        if (obs.get("count") != scope["planned"] or obs.get("numerator_or_sum") != scope["scored"]
                or obs.get("operation") != "mean" or not isclose(
                    float(card["metrics"][key]["value"]), scope["scored"] / scope["planned"],
                    rel_tol=0, abs_tol=1e-9)):
            raise ValueError("Coverage must use scored responses over planned questions")
    if spec["id"] == "humdial-fdbench":
        subsets = card["subsets"]
        total = sum(subsets[lang]["scored"] for lang in ("ZH", "EN"))
        behavior = subsets["Track 2 · behavior"]["scored"]
        if (behavior is not None and total != behavior) or card["scoring"].get("behavior_interactions", total) != total:
            raise ValueError("Inconsistent interaction count")
    if spec["id"] == "duplex-mpe":
        rows = card["scoring"]["metric_counts"]
        if set(rows) != {str(n) for n in spec["inputs"]}:
            raise ValueError("Missing window count")
        for row, fraction in rows.items():
            k, n = fraction["numerator"], fraction["denominator"]
            if (type(k) is not int or type(n) is not int or not 0 <= k <= n or not n
                    or not isclose(k / n, float(card["metrics"][row]["value"]), rel_tol=0, abs_tol=1e-9)):
                raise ValueError("Inconsistent window rate")
    if spec["id"] == "async-voice-bench":
        s = card["scoring"]
        rate = float(card["metrics"]["82"]["value"])
        if not (0 <= s["followups_answered"] <= s["followups"] and s["followups"]
                and isclose(s["followups_answered"] / s["followups"], rate, rel_tol=0, abs_tol=1e-9)):
            raise ValueError("Inconsistent follow-up denominator")
    if spec["id"] == "hallu-fdb":
        en = card["subsets"]["English"]["scored"]
        s = card["scoring"]
        if (en is None or s["english_pairs"] * 2 != en or s["denominator"] != s["english_pairs"]
                or s["protocol"] != s["protocol_by_language"]["English"]
                or s["protocol"] not in {"Paper", "Mixed", "Unified"}
                or (s["protocol"] == "Mixed") != (s["english_supplementary_judgments"] > 0)):
            raise ValueError("Inconsistent English pair scope or protocol")


def field_status(settings, key):
    """Classify omitted settings only when the recorded request supports it."""
    if key in settings.get("conflicting_fields", ()):
        return "Conflicting records"
    if key == "reasoning_effort" and settings.get(key) is None and settings.get("effort_scope") not in (None, "Not specified"):
        return settings["effort_scope"]
    if key == "reasoning_effort" and settings.get("effort_source") == "Recorded profile label":
        return "Profile label only"
    v = settings.get(key)
    if v is None and key in ("backend", "reasoning_effort") and settings.get("delegation") is False:
        return "Not applicable"
    if key in ("temperature", "top_p") and v is None and settings.get("sampling_note", "").startswith("No explicit"):
        return "Service default"
    if isinstance(v, str) and v.lower() in ("default", "provider default", "service default (not sent)"):
        return "Service default"
    return "Not recorded" if v is None or v == "" else "Recorded"


def display(settings, key):
    state = field_status(settings, key)
    if state == "Profile label only":
        return f"{settings[key]} (profile label only)"
    return settings.get(key) if state == "Recorded" else state
