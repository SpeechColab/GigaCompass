"""Export and check reduced run or trial results offline for community review."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re

from .benchmarks import measurements as m
from .benchmarks.conversations import SCENES, LABELS
from .catalog import DEFAULT_TASK
from .datasets import encode, fingerprint, local
from .manifests import discover, read
from .trials import runners

# Free-form labels (including domains, axes and file names) are never copied.
GROUPS = {
    "voicebench": (*m.VOICE, "advbench", "ifeval"),
    "open-audio-bench": (*m.OAB, "alpaca_eval"),
    "fdb-v1": (*m.FDB, "icc_backchannel"),
    "humdial-fdbench": tuple(a + "/" + b for a in ("en", "zh") for b in m.INTERRUPT + m.REJECT),
    "hallu-fdb": ("en", "zh"), "duplex-mpe": ("explicit", "implicit"),
    "tau2-bench": ("retail", "airline", "telecom"),
    "multi-talk-bench": ("single", "history", "filtered", "segmented"),
}
COUNTS = {"duplex-ledger": ("latest_value",), "async-voice-bench": ("follow_up",),
          "duplex-mpe": m.MPE}
ADJUSTMENTS = ("audio", "reused", "retried", "rejudged", "mixed", "filtered")
FIELDS = ("model", "revision", "configuration", "mode", "origin", "benchmark", "protocol",
          "manifest_sha256", "adjustments", "cases", "coverage", "metrics", "schema",
          "review_status", "eligible_for_leaderboard", "source_sha256", "package_id")


def require(value, message="Invalid or inconsistent submission"):
    if not value:
        raise ValueError(message)


def digest(value):
    require(isinstance(value, str) and re.fullmatch("[0-9a-f]{64}", value))
    return value


def choice(value, options):
    require(value in options)
    return value


def flag(value):
    require(type(value) is bool)
    return value


def project(name, case, *, importing):
    """Keep only values needed to reproduce aggregation. Reject extra keys on import."""
    def private(value):
        return digest(value) if importing else fingerprint(value)

    row = dict(id=private(case["id"]), input_sha256=digest(case["input_sha256"]),
               status=choice(case["status"], ("valid", "excluded", "missing", "error")))
    if row["status"] != "valid":
        return row
    if name == "audio-mc":
        row.update(axis=private(case["axis"]), cue=flag(case["cue"]), apr=flag(case["apr"]),
                   ars=m.number(case["ars"]))
    elif name == "tau-voice":
        value = case["interaction"]
        row.update(domain=private(case["domain"]), passed=flag(case["passed"]),
                   interaction=None if value is None else flag(value))
    elif name == "fdb-v1-5":
        row.update(scene=choice(case["scene"], SCENES), label=choice(case["label"], LABELS))
    elif name == "fdb-v3":
        sem = case["semantic"]
        if sem is not None:
            sem = dict(passed=flag(sem["passed"]), **{k: private(sem[k]) for k in ("judge", "version", "rubric")})
        first = case["first_call_ms"]
        row.update(semantic=sem, strict=flag(case["strict"]), tool_f1=m.number(case["tool_f1"]),
                   first_call_ms=None if first is None else m.number(first, 0, 1e12),
                   reference_warnings=bool(case["reference_warnings"]))
    else:
        group = case["group"]
        row["group"] = choice(group, GROUPS[name]) if name in GROUPS else private(group)
        if name in COUNTS:
            row["counts"] = {k: m.ratio_counts(case["counts"][k]) for k in COUNTS[name]}
        if name in ("duplex-mpe", "hallu-fdb"):
            row["pair"] = private(case["pair"])
        if name == "hallu-fdb":
            row["side"] = choice(case["side"], ("attack", "control"))
        if name not in ("duplex-mpe", "duplex-ledger"):
            high = 100 if name == "multi-talk-bench" else 1
            row["value"] = m.number(case["value"], 0, high)
            if name != "voicebench" and high == 1:
                require(case["value"] in (0, 1))
        for key in {"speech-fc": ["distinct"], "multi-talk-bench": ["silent", "retry"]}.get(name, []):
            require(type(case[key]) is int and case[key] in (0, 1))
            row[key] = case[key]
    return row


def summarize(name, rows):
    for key in ("id", "input_sha256"):
        require(len({r[key] for r in rows}) == len(rows) > 0)
    counts = Counter(r["status"] for r in rows)
    valid = [r for r in rows if r["status"] == "valid"]
    coverage = dict(planned=len(rows), valid=len(valid), missing=counts["missing"],
                    errors=counts["error"], excluded=counts["excluded"])
    return coverage, runners()[name].aggregate(name, valid)


def validate(data, registry):
    from . import run_submission
    is_run = data["schema"] in (run_submission.LEGACY, run_submission.SCHEMA)
    require(is_run or data["schema"] in ("s2s-trial-1", "s2s-trial-2"))
    require(data["review_status"] == "pending" and data["eligible_for_leaderboard"] is False)
    name = data["benchmark"]
    registry.resolve("benchmark", name, "s2s")
    model = registry.resolve("model", data["model"])
    require(data["revision"] == model["revision"] and re.fullmatch(r"[a-zA-Z0-9._-]{1,80}", data["revision"]))
    if not is_run:
        require(data["protocol"] == runners()[name].protocol(name))
    choice(data["origin"], ("replay", "provider", "simulation"))
    choice(data["mode"], ("native", "system"))
    for field in ("configuration", "source_sha256", "manifest_sha256"):
        digest(data[field])
    require(isinstance(data["adjustments"], dict))
    for kind, count in data["adjustments"].items():
        require(kind in ADJUSTMENTS and type(count) is int and 0 <= count <= len(data["cases"]))
    rows = [project(name, c, importing=True) for c in data["cases"]]
    require(encode(rows) == encode(data["cases"]))
    coverage, metrics = summarize(name, rows)
    extra = set()
    if data["schema"] == "s2s-trial-2":
        from .profiles import verify_public
        verify_public(model, data["profile"])
        extra.add("profile")
    elif not is_run:
        require("schema_version" not in model, "A new profile requires a versioned result package")
    if is_run:
        run_submission.check_settings(data, model, rows)
        metrics, groups = run_submission.public_results(name, data["origin"], metrics, coverage)
        extra = {"settings", *groups}
        require(encode({key: data[key] for key in groups}) == encode(groups))
    require(set(data) == set(FIELDS) | extra)
    require(encode(coverage) == encode(data["coverage"]) and encode(metrics) == encode(data["metrics"]))
    require(data["package_id"] == fingerprint({k: v for k, v in data.items() if k != "package_id"}))
    return data


def export(report, registry, model, configuration, mode="native", adjustments=None):
    spec = registry.resolve("model", model)
    if "task" not in report:
        raise ValueError("Expected a trial report. For one-command runs use export --run RUN_DIRECTORY, not summary.json.")
    require(report["task"] == "s2s" and report["eligible_for_leaderboard"] is False)
    require(type(report.get("simulated", False)) is bool)
    require(report.get("simulated") or not any(a.get("simulated") for a in report.get("predictions", [])))
    if report.get("model"):
        require(report["model"] == model and report["revision"] == spec["revision"])
    name = report["benchmark"]
    coverage, metrics = summarize(name, report["cases"])
    require(encode(report["coverage"]) == encode(coverage) and encode(report["metrics"]) == encode(metrics))
    rows = [project(name, c, importing=False) for c in report["cases"]]
    reduced = summarize(name, rows)[1]
    config = fingerprint(configuration)
    if "collection" in report:
        require(fingerprint(report["collection"]) == config)
        require(report["collection"]["simulated"] == report["simulated"])
        require(report["collection"]["model"] == model and report["collection"]["revision"] == spec["revision"])
        require(report["collection"]["manifest_sha256"] == report["manifest_sha256"])
    package = dict(schema="s2s-trial-1", model=model, revision=spec["revision"], mode=mode,
                   configuration=config, adjustments=adjustments or {},
                   benchmark=name, protocol=report["protocol"],
                   origin="simulation" if report.get("simulated") else report["mode"],
                   manifest_sha256=report["manifest_sha256"], source_sha256=fingerprint(report),
                   cases=rows, coverage=coverage, metrics=reduced, review_status="pending",
                   eligible_for_leaderboard=False)
    if "collection" in report and "profile" in report["collection"]:
        from .profiles import public
        package.update(schema="s2s-trial-2", profile=public(report["collection"]["profile"]))
    package["package_id"] = fingerprint(package)
    return validate(package, registry)


def receive(package, registry, inbox):
    validate(package, registry)
    inbox.mkdir(exist_ok=True, parents=True)
    path = inbox / (package["package_id"] + ".json")
    try:
        with path.open("x", encoding="utf-8") as out:
            out.write(encode(package) + "\n")
    except FileExistsError:
        require(not path.is_symlink() and encode(read(path)) == encode(package))
    return path


def register(commands):
    for name, description in (
        ("export", "reduce a completed S2S run directory or a staged trial report"),
        ("check", "verify a local result package and optionally apply PR rules"),
        ("import", "copy a validated package to the local pending inbox"),
        ("prepare-pr", "prepare one pending package for a manual result-only PR"),
    ):
        option = commands.add_parser(name, help=description, description=description)
        option.set_defaults(submission=command, task=DEFAULT_TASK)
        option.add_argument("--plugin-root", type=Path, default=argparse.SUPPRESS)
        if name == "export":
            source = option.add_mutually_exclusive_group(required=True)
            source.add_argument("--run", type=Path, help="complete S2S run directory")
            source.add_argument("report", type=Path, nargs="?", help="legacy staged trial report")
            option.add_argument("--model", help="staged report only")
            option.add_argument("--config", type=Path, help="staged report only")
            option.add_argument("--adjustments", type=Path, help="JSON file of disclosed adjustment counts")
            option.add_argument("--mode", choices=("system", "native"), help="defaults to native for --run")
            option.add_argument("--output", type=Path, help="new file instead of runs/exports/<id>.json")
        elif name == "prepare-pr":
            option.add_argument("package_id", help="ID printed by export or check")
        else:
            option.add_argument("input", type=Path)
        if name == "check":
            option.add_argument("--for-pr", action="store_true", help="also apply community review rules")
        if name in ("import", "prepare-pr"):
            option.add_argument("--inbox", type=Path, default=Path("runs/pending"))


def preflight(package):
    # Review against the installed registry, not additional unreviewed local registrations.
    from .contributions import check_files
    require(package["origin"] != "simulation", "Simulation results are local only.")
    name = "submissions/s2s/" + package["package_id"] + ".json"
    check_files([(name, (encode(package) + "\n").encode())], results_only=True)


def private_output(path):
    if path.resolve().is_relative_to(Path.cwd() / "submissions"):
        raise ValueError("Use prepare-pr to write a community submission")
    return path


def command(args, registry):
    if args.command == "export":
        adjustments = read(args.adjustments) if args.adjustments else None
        if args.run:
            from .run_submission import export_run
            if args.model or args.config:
                raise ValueError("The run directory supplies the model and configuration")
            package = export_run(args.run, registry, args.mode or "native", adjustments)
        else:
            if not (args.model and args.config and args.mode):
                raise ValueError("A trial report requires --config, --model and --mode. For one-command runs use --run DIR.")
            package = export(read(args.report), registry, args.model, read(args.config), args.mode, adjustments)
        if args.output:
            with private_output(args.output).open("x", encoding="utf-8") as out:
                out.write(encode(package) + "\n")
        else:
            receive(package, registry, private_output(Path("runs/exports")))
        print(package["package_id"])
    elif args.command == "prepare-pr":
        ident = digest(args.package_id)
        package = validate(read(local(args.inbox.resolve(), ident + ".json")), registry)
        require(ident == package["package_id"])
        preflight(package)
        dest = local(Path.cwd(), "submissions/s2s")
        print(receive(package, registry, dest).relative_to(Path.cwd()))
    elif args.command == "check":
        package = validate(read(args.input), registry)
        if args.for_pr:
            preflight(package)
        print(package["package_id"])
    else:
        print(receive(read(args.input), registry, private_output(args.inbox)))
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.set_defaults(plugin_root=None)
    register(parser.add_subparsers(dest="command", required=True))
    args = parser.parse_args()
    try:
        return command(args, discover(args.plugin_root, task=args.task))
    except (KeyError, IndexError, ValueError, OSError, TypeError, AttributeError, OverflowError, RecursionError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
