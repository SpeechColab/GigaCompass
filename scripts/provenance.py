"""Validate the public score index, record bundles and configuration files."""
import hashlib
import json
import re


def check(ok, message):
    if not ok:
        raise ValueError("Invalid release · " + message)


def inference_value(settings, key):
    """Distinguish a disabled reasoning backend from missing request details."""
    value = settings.get(key)
    if value is None and key in ("backend", "reasoning_effort") and settings.get("delegation") is False:
        return "Not used"
    return value


def load_locked(path, expected):
    data = path.read_bytes()
    check(hashlib.sha256(data).hexdigest() == expected, str(path))
    return json.loads(data)


def resolve(folder, pointer, groups):
    """Bind each score to its public metric rows, model settings and protocol."""
    index = load_locked(folder / "selections.json", pointer["selections_sha256"])
    check(index["release_id"] == folder.name == pointer["snapshot"], "release ID")
    check(index["manifest_sha256"] == pointer["manifest_sha256"], "frozen release lock")
    load_locked(folder / "scoring.json", index["scoring_sha256"])
    bundles = {}
    root = folder.parents[1] / "records"
    for bid, ref in index["records"].items():
        name = ref["file"]
        check(re.fullmatch(r"[a-z0-9-]+/v[1-9][0-9]*\.json", name) and
              name.split("/")[0] == bid and (root / name).resolve().is_relative_to(root.resolve()),
              "record path")
        bundle = load_locked(root / name, ref["sha256"])
        check(bundle["benchmark_id"] == bid and bundle["schema_version"] == 2, "record identity")
        bundles[bid] = bundle
    models = index["models"]
    meta = json.loads((folder / "release.json").read_text(encoding="utf-8"))
    check(set(models) == set(meta["models"]), "model coverage")
    if "profiles" in meta:
        check({mid: name for name, mid in models.items()} ==
              {mid: profile["display_name"] for mid, profile in meta["profiles"].items()}, "profile names")
    check(len(set(models.values())) == len(models), "duplicate model identity")
    by_group = {g["id"]: (g, scores) for g, scores, _ in groups}
    check(set(bundles) == {g["benchmark_id"] for g, _, _ in groups}, "record coverage")
    expected = {f"{bid}/{mid}.json" for bid in bundles for mid in models.values()}
    check(all(re.fullmatch(r"[a-z0-9.-]+", mid) for mid in models.values()), "model path")
    check(expected == index["configurations"].keys() ==
          {p.relative_to(folder / "configurations").as_posix()
           for p in (folder / "configurations").rglob("*.json")}, "configuration coverage")
    selected = {}
    names = {mid: name for name, mid in models.items()}
    for result in index["results"]:
        gid, mid = result["group_id"], result["model_id"]
        check((gid, mid) not in selected and gid in by_group and mid in names, "duplicate or unknown result")
        check(result["result_id"] == f"{folder.name}-{gid}-{mid}", "result identity")
        group, scores = by_group[gid]
        check(result["score"] == scores[names[mid]], "score mismatch")
        bundle = bundles[group["benchmark_id"]]
        rows, parts = [], []
        for part in result["components"]:
            pid, cid = part["protocol_id"], part["config_id"]
            check(pid in bundle["protocols"], "unknown protocol")
            protocol = bundle["protocols"][pid]
            check(protocol["group_id"] == gid and protocol["metric_rule"] == group["rule"],
                  "protocol mismatch")
            cfg = bundle["configurations"].get(cid)
            check(cid is None or (cfg and cfg["model_id"] == mid), "configuration mismatch")
            check(part["inputs"] and all(type(i) is int for i in part["inputs"]), "invalid component")
            rows.extend(part["inputs"])
            parts.append((part, cfg, protocol))
        check(sorted(rows) == group["inputs"], "missing or repeated scoring inputs")
        selected[gid, mid] = (result, parts)
    check(len(selected) == len(groups) * len(models), "incomplete score matrix")
    return index, selected


def load_card(folder, index, benchmark, model):
    name = f"{benchmark}/{model}.json"
    root = folder / "configurations"
    path = root / name
    check(path.resolve().is_relative_to(root.resolve()), "configuration path")
    item = load_locked(path, index["configurations"][name])
    check(item["schema_version"] == 2 and item["snapshot"] == folder.name and
          item["benchmark_id"] == benchmark and item["model_id"] == model and
          item["inference"]["model"] == model and index["models"][item["model"]] == model,
          "configuration identity")
    return item
