"""Offline case replay and explicitly selected, trusted batch adapters."""
from collections import Counter
from copy import deepcopy
import json

from .benchmarks.speech_fc import lines
from .datasets import fingerprint, local
from .download import digest
from .manifests import unique

METHODS = {"audio-mc": ("generate", "assess"), "tau-voice": ("respond", "reward"),
           "fdb-v1-5": ("paired",), "speech-fc": ("generate",), "fdb-v3": ("generate",)}

RUNNERS = {}


def register(names, module):
    for name in names:
        if name in RUNNERS:
            raise ValueError("Duplicate trial runner")
        RUNNERS[name] = module


def runners():
    if not RUNNERS:
        from .benchmarks import conversations, fdb_batch, measurements
        register(measurements.MODES, measurements)
        register(["audio-mc", "fdb-v1-5", "tau-voice"], conversations)
        register(["fdb-v3"], fdb_batch)
    return RUNNERS


def index(items, kind):
    by_id = {}
    for row in items:
        key = row["id"]
        if not isinstance(key, str) or not key.strip() or key in by_id:
            raise ValueError(f"Invalid or duplicate {kind} ID")
        by_id[key] = row
    if not by_id and kind == "input":
        raise ValueError("Empty input")
    return by_id


def media(items, root, allow_unhashed=False):
    """Return validated media paths. Never pass the reference to an adapter."""
    paths = []
    for item in items:
        path = local(root, item["path"])
        if not path.is_file() or (not (allow_unhashed and item.get("sha256") is None)
                                  and digest(path) != item["sha256"]):
            raise ValueError("Missing or mismatched media")
        paths.append(path)
    return paths


def replay(name, rows, predictions, *, root=None, provider=None):
    runner = runners()[name]
    examples = index(rows, "input")
    if (provider is None) == (predictions is None):
        raise ValueError("Select predictions or a provider")
    answers = index(predictions or [], "prediction")
    if answers.keys() - examples.keys():
        raise ValueError("Unknown prediction ID")
    if provider is not None and root is None:
        raise ValueError("Provide an input root for live adapters")
    verified = {}
    for uid, row in examples.items():
        runner.validate(name, row)
        if root is not None:
            items = runner.media_rows(name, row) if hasattr(runner, "media_rows") else row.get("media", [])
            verified[uid] = media(items, root, allow_unhashed=name == "audio-mc")
        item = answers.get(uid)
        if item is not None and "input_sha256" in item and item["input_sha256"] != fingerprint(row):
            raise ValueError("Prediction bound to a different input")
    bound_judges = {fingerprint(a["judge"]) for a in answers.values() if a.get("judge")}
    if len(bound_judges) > 1:
        raise ValueError("Separate judge versions into distinct trials")
    cases = []
    for uid, row in examples.items():
        item = answers.get(uid)
        if provider is not None:
            try:
                item = runner.predict(name, deepcopy(row), verified[uid], provider)
                item.update(id=uid, input_sha256=fingerprint(row))
            except (TimeoutError, OSError, RuntimeError) as exc:
                item = dict(id=uid, error=type(exc).__name__)
            answers[uid] = item
        result = dict(id=uid, input_sha256=fingerprint(row))
        if item is None:
            result["status"] = "missing"
        elif item.get("error"):
            result["status"] = "error"
        else:
            result.update(runner.score(name, row, item))
        cases.append(result)
    if len({fingerprint(a["judge"]) for a in answers.values() if a.get("judge")}) > 1:
        raise ValueError("Separate judge versions into distinct trials")
    counts = Counter(x["status"] for x in cases)
    valid = [x for x in cases if x["status"] == "valid"]
    synthetic = (any(row.get("synthetic") is True for row in examples.values()) or
                 any(a.get("simulated") is True for a in answers.values()))
    return dict(task="s2s", benchmark=name, protocol=runner.protocol(name), simulated=synthetic,
                eligible_for_leaderboard=False, mode="provider" if provider is not None else "replay",
                manifest_sha256=fingerprint(list(examples.values())),
                coverage=dict(planned=len(cases), valid=len(valid), missing=counts["missing"],
                              errors=counts["error"], excluded=counts["excluded"]),
                metrics=runner.aggregate(name, valid), cases=cases,
                predictions=list(answers.values()))


def prediction_source(path, name):
    if path.suffix == ".jsonl":
        return list(lines(path)), None
    data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)
    if data["benchmark"] != name or data["protocol"] != runners()[name].protocol(name):
        raise ValueError("Wrong benchmark or protocol")
    return data["predictions"], data


def read_predictions(path, name):
    return prediction_source(path, name)[0]


def command(registry, args):
    name = args.benchmark
    if name not in runners():
        raise ValueError("No batch protocol for this benchmark")
    if args.example:
        if args.data or args.provider or args.model:
            raise ValueError("Examples use fixed local predictions")
        rows, answers = runners()[name].example(name)
        root = None
    else:
        if not args.data or not any((args.provider, args.predictions, args.model, args.check_data)):
            raise ValueError("Provide --data and a prediction source")
        rows = list(lines(args.data))
        root = args.data.parent.resolve()
        answers = None
    if args.check_data:
        if args.example or args.output:
            raise ValueError("Use --check-data with an existing manifest only")
        runner = runners()[name]
        report = dict(benchmark=name, count=len(index(rows, "input")), files=0,
                      manifest_sha256=fingerprint(rows), protocol=runner.protocol(name))
        for row in rows:
            runner.validate(name, row)
            items = runner.media_rows(name, row) if hasattr(runner, "media_rows") else row.get("media", [])
            report["files"] += len(media(items, root, allow_unhashed=name == "audio-mc"))
        print(json.dumps(report, indent=2))
        return 0
    provider = None
    previous = None
    if args.predictions:
        answers, previous = prediction_source(args.predictions, name)
        if previous is not None:
            if "collection" in previous:
                settings = previous["collection"]
                limit = settings["limit"]
                if (type(limit) is not int or not 1 <= limit <= len(rows)
                        or settings["benchmark"] != name or settings["manifest_sha256"] != previous["manifest_sha256"]):
                    raise ValueError("Invalid collection prefix")
                rows = rows[:limit]
            if previous["manifest_sha256"] != fingerprint(rows):
                raise ValueError("The manifest changed")
    if args.model or args.provider:
        from .runtime import adapter
        from .planning import plan
        spec = registry.resolve("benchmark", name, "s2s")
        trial_spec = dict(spec, runner="trial-" + name)
        trial_spec["required"] = [*spec.get("required", []), "trial_" + name.replace("-", "_")]
        selected = plan(registry, trial_spec, model=args.model, provider=args.provider)
        if selected["errors"]:
            raise ValueError(". ".join(selected["errors"]))
        from .profiles import DEFAULTS
        if selected["provider"] in DEFAULTS:
            raise ValueError("Service diagnostics remain single-sample. Use evaluate --limit 1")
        config = registry.resolve("model", args.model) if args.model else None
        provider = adapter(selected["entrypoint"], config, methods=METHODS.get(name, ("collect", "assess")))
    report = replay(name, rows, answers, root=root, provider=provider)
    if args.example:
        report["simulated"] = True
    if previous is not None:
        report["replayed_from_sha256"] = fingerprint(previous)
        if previous.get("simulated") or previous.get("collection", {}).get("simulated"):
            report["simulated"] = True
        for key in ("model", "revision", "provider", "collection", "observations_sha256"):
            if key in previous:
                report[key] = previous[key]
    if provider:
        report["provider"] = selected["provider"]
        report["model"] = selected["model"]
        report["revision"] = selected["model_revision"]
    if args.output:
        content = json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False)
        with args.output.open("x", encoding="utf-8") as file:
            file.write(content + "\n")
    print(json.dumps({k: v for k, v in report.items() if k not in ("cases", "predictions")},
                     indent=2, allow_nan=False))
    return int(report["coverage"]["valid"] != len(rows))
