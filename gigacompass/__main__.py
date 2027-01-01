"""Explore audio benchmarks, replay predictions, or exercise a trusted provider."""
import argparse
import json
import sys
from pathlib import Path

from .benchmarks import run_benchmark
from .catalog import DEFAULT_TASK, ROOT
from .datasets import prepare
from .demo import run
from . import profiles
from .planning import compatible_entries, matrix, plan
from .manifests import discover
from .runtime import adapter, save
from .scaffold import create


def parser_for_cli():
    parser = argparse.ArgumentParser(
        prog="python3 -m gigacompass", description=__doc__,
        epilog="New to S2S? Start with inspect fdb-v3 --model gpt-live-1. "
               "Use template, validate-data and run --simulate before trying live inputs. "
               "Add --dry-run to a run command for a local preview.")
    parser.add_argument("--plugin-root", type=Path, help="explicit local manifest collection instead of the working directory")
    commands = parser.add_subparsers(dest="command", required=True)
    from . import runner
    runner.register(commands)
    listing = commands.add_parser("list", help="list entries without importing provider code")
    listing.add_argument("kind", nargs="?", choices=["benchmarks", "tasks", "providers", "models", "results"],
                         default="benchmarks")
    listing.add_argument("--details", action="store_true", help="show model IDs, aliases, service IDs and providers")
    inspect = commands.add_parser("inspect", help="show current runner support and historical metadata offline")
    inspect.add_argument("benchmark")
    view = inspect.add_mutually_exclusive_group()
    view.add_argument("--model", help="show the current model, provider and required credential names")
    view.add_argument("--legacy", action="store_true", help="return the original catalog JSON")
    validate = commands.add_parser("validate", help="check registration and references offline")
    validate.add_argument("kind", nargs="?", choices=["benchmark", "task", "provider", "model", "result"])
    validate.add_argument("name", nargs="?")
    scaffold = commands.add_parser("create", help="create a local example and offline test")
    scaffold.add_argument("kind", choices=["benchmark", "provider"])
    scaffold.add_argument("name")
    demo = commands.add_parser("demo", help="exercise a local tool-call adapter on synthetic cases")
    demo.add_argument("--provider", default="examples.adapters:Structured", help="trusted module:Class")
    demo.add_argument("--save", metavar="NAME", help="write a new runs/NAME.json")
    evaluate = commands.add_parser("evaluate", aliases=["infer"], help="score predictions or invoke a provider")
    prep = commands.add_parser("prepare", help="import or verify a pinned dataset")
    check = commands.add_parser("plan", help="static provider checks without contacting services")
    check.add_argument("--all-tasks", action="store_true", help="plan across all registered tasks")
    for sub in (listing, inspect, validate, scaffold, evaluate, prep, check):
        sub.add_argument("--task", default=None if sub is listing else DEFAULT_TASK)
    evaluate.add_argument("benchmark", nargs="?")
    for sub in (prep, evaluate, check):
        sub.add_argument("--benchmark", dest="named_benchmark", required=sub is prep)
        sub.add_argument("--data-root", type=Path)
        sub.add_argument("--revision", default="local")
        sub.add_argument("--sample-rate", type=int)
    for sub in (prep, evaluate):
        data = sub.add_mutually_exclusive_group()
        data.add_argument("--source-dir", type=Path)
        data.add_argument("--data", type=Path, help="ground-truth JSONL manifest")
        data.add_argument("--example", action="store_true", help="use a packaged offline example")
        data.add_argument("--url", help="public HTTPS ZIP")
        sub.add_argument("--sha256", help="expected archive SHA256")
        sub.add_argument("--audio-root", type=Path, help="WAV root, defaults to manifest directory")
        sub.add_argument("--split", default="all", help="label for the selected source split")
        sub.add_argument("--offline", action="store_true", help="read only a previously verified dataset")
    for sub in (evaluate, check):
        source = sub.add_mutually_exclusive_group(required=sub is check)
        source.add_argument("--provider", help="trusted provider ID or module:Class")
        source.add_argument("--model", help="registered model ID")
        sub.add_argument("--delegate", action="store_true")
        if sub is evaluate:
            source.add_argument("--predictions", type=Path, help="saved predictions, joined by sample ID")
    evaluate.add_argument("--limit", type=int, help="use the first N records in manifest order")
    # Keep the existing help and --t abbreviation for --task. Local runners opt in explicitly.
    evaluate.add_argument("--t", dest="task", default=argparse.SUPPRESS, help=argparse.SUPPRESS)
    evaluate.add_argument("--trust-runner", action="store_true", help=argparse.SUPPRESS)
    evaluate.add_argument("--save", metavar="NAME", help="save aggregate and item verdicts in runs/")
    evaluate.add_argument("--simulate", action="store_true", help="exercise a synthetic service locally")
    evaluate.add_argument("--run", help="new checkpointed diagnostic ID")
    evaluate.add_argument("--retries", type=int)
    evaluate.add_argument("--judge-version")
    evaluate.add_argument("--rubric", choices=("exact", "names"))
    evaluate.add_argument("--runs-root", type=Path)
    batch = commands.add_parser("trial", help="replay a local batch or run a trusted adapter")
    batch.add_argument("benchmark")
    batch.add_argument("--data", type=Path)
    batch.add_argument("--example", action="store_true")
    batch.add_argument("--output", type=Path)
    trial_source = batch.add_mutually_exclusive_group()
    trial_source.add_argument("--check-data", action="store_true")
    trial_source.add_argument("--predictions", type=Path)
    trial_source.add_argument("--provider")
    trial_source.add_argument("--model")
    for action in ("resume", "score", "report", "verify"):
        cmd = commands.add_parser(action, help=action + " a local diagnostic run")
        cmd.add_argument("--run", required=True)
        cmd.add_argument("--runs-root", type=Path, default=Path("runs"))
        if action == "score":
            cmd.add_argument("--save", required=True, help="new child run ID")
            cmd.add_argument("--judge-version")
            cmd.add_argument("--rubric", choices=("exact", "names"))
    from . import submissions
    submissions.register(commands)
    return parser


def diagnostic(registry, args):
    from . import workflow, runstore
    if args.command in ("evaluate", "infer"):
        if not args.simulate:
            raise ValueError("Checkpointed diagnostics require --simulate")
        args.retries = 1 if args.retries is None else args.retries
        args.judge_version = args.judge_version or "v1"
        args.rubric = args.rubric or "exact"
        args.runs_root = args.runs_root or Path("runs")
        report = workflow.start(registry, args)
    else:
        folder = workflow.find_run(args.runs_root, args.run)
        if args.command == "resume":
            report = workflow.resume(folder)
        elif args.command == "score":
            report = workflow.score(folder, args.save, args.judge_version, args.rubric)
        else:
            runstore.check(folder)
            if args.command == "verify":
                print("Verified local run", args.run)
                return 0
            print((folder / "report.md").read_text(encoding="utf-8"), end="")
            report = runstore.read(folder / "summary.json")
            return int(bool(report["overall"]["errors"]))
    print(json.dumps(report, indent=2))
    return int(bool(report["overall"]["errors"]))


def selection(registry, spec, args):
    return plan(registry, spec, provider=args.provider, model=args.model, delegate=args.delegate,
                root=args.data_root, revision=args.revision, sample_rate=args.sample_rate)


def dataset(spec, args):
    return prepare(spec, root=args.data_root, revision=args.revision, sample_rate=args.sample_rate,
                   split=args.split, source_dir=args.source_dir, data=args.data, audio_root=args.audio_root,
                   url=args.url, sha256=args.sha256, offline=args.offline, example=args.example)


def evaluate(registry, args):
    if bool(args.benchmark) == bool(args.named_benchmark):
        raise ValueError("Specify exactly one benchmark")
    spec = registry.resolve("benchmark", args.benchmark or args.named_benchmark, args.task)
    if args.delegate and not args.model:
        raise ValueError("--delegate requires a model")
    if args.offline and (args.data or args.example or args.source_dir or args.url):
        raise ValueError("--offline requires an existing cache")
    if args.sha256 and not args.url:
        raise ValueError("--sha256 requires --url")
    if args.example:
        if args.sample_rate or args.revision != "local" or args.split != "all":
            raise ValueError("Use prepare for versioned examples")
        if args.predictions or args.audio_root:
            raise ValueError("Use --data for external predictions or audio")
        fixture = spec.get("fixture")
        if not fixture:
            raise ValueError("No packaged example for this benchmark")
        args.data = ROOT / "examples" / fixture["data"]
        if not (args.provider or args.model):
            if "predictions" in fixture:
                args.predictions = ROOT / "examples" / fixture["predictions"]
            else:
                args.provider = "offline"
    if not (args.predictions or args.provider or args.model):
        raise ValueError("Choose --predictions, --model or --provider")
    if args.predictions and args.audio_root:
        raise ValueError("--audio-root applies only to a provider run")
    if not spec.get("runner"):
        raise ValueError("Catalog-only benchmark. No runner has been registered.")
    runner_path = registry.local_runners.get((spec["task"], spec["id"]))
    if runner_path and not args.trust_runner:
        raise ValueError(f"Review {runner_path} and pass --trust-runner to execute it")
    selected = None
    if not args.predictions:
        selected = selection(registry, spec, args)
        if args.offline and selected["provider"] != "offline":
            raise ValueError("Use --offline only with the built-in offline provider or saved predictions")
        if selected["errors"]:
            raise ValueError(". ".join(selected["errors"]))
    cached = None
    if not args.example and (not args.data or args.model or args.sample_rate or args.data_root
                             or args.revision != "local" or args.split != "all"):
        cached = dataset(spec, args)
        args.data, args.audio_root = Path(cached["records"]), None
    provider = None
    if selected:
        configuration = None
        if args.model:
            configuration = dict(registry.resolve("model", args.model), delegate=args.delegate)
        try:
            provider = adapter(selected["entrypoint"], configuration)
        except Exception as exc:
            raise ValueError(f"Provider initialization failed ({type(exc).__name__}). "
                             "Check the entrypoint and from_model configuration") from None
    report = run_benchmark(spec, args.data, runner_path=runner_path, replay=args.predictions, provider=provider,
                           audio_root=args.audio_root, limit=args.limit)
    report["provider"] = selected["provider"] if selected else None
    if args.model:
        if selected.get("profile"):
            report["profile"] = selected["profile"]
        for key in ("model", "service_model", "model_revision", "provider_version", "delegate"):
            report[key] = selected[key]
    if cached:
        report["dataset"] = {k: v for k, v in cached.items() if k not in ("records", "reused")}
    return report


def discovery_task(args):
    """None requests a global operation such as full validation or cross-task planning."""
    if args.command == "validate" or (args.command == "plan" and args.all_tasks):
        return None
    if args.command == "list":
        if args.kind in ("benchmarks", "results"):
            return args.task or DEFAULT_TASK
        return args.task if args.kind in ("providers", "models") else None
    if args.command == "create" and args.kind == "provider":
        return None
    if args.command in ("template", "validate-data", "run", "aggregate", "trial"):
        return DEFAULT_TASK
    return getattr(args, "task", None)


def main(argv=None):
    parser = parser_for_cli()
    args = parser.parse_args(argv)
    try:
        if args.plugin_root and not args.plugin_root.is_dir():
            raise ValueError("Expected a plugin project directory")
        task = discovery_task(args)
        registry = discover(args.plugin_root, task=task)
        if isinstance(getattr(args, "model", None), str):
            args.model = registry.model_aliases.get(args.model, args.model)
        if hasattr(args, "submission"):
            return args.submission(args, registry)
        if args.command in ("template", "validate-data", "run", "aggregate"):
            from . import runner
            return runner.command(registry, args)
        if args.command == "trial":
            from .trials import command
            return command(registry, args)
        if args.command == "list":
            kind = args.kind[:-1]
            if args.details and kind != "model":
                raise ValueError("Use --details with list models")
            if task and kind in ("provider", "model"):
                entries = list(compatible_entries(registry, kind, task))
                if not entries:
                    print(f"No compatible {args.kind} for {task}.", file=sys.stderr)
            else:
                entries = list(registry.entries(kind, task))
            if args.details:
                print("Profile ID\tAlias\tService model\tProvider\tBackend\tEffort")
            if kind == "result" and not entries:
                hint = " Published scores: results/s2s/README.md. Local imports: runs/pending/." if task == DEFAULT_TASK else ""
                print(f"No registered results for {task}." + hint, file=sys.stderr)
            for entry in entries:
                if kind == "benchmark":
                    mode = entry["legacy"]["protocol"]["input"] if "legacy" in entry else entry["input"]
                    print(f"{entry['id']:24} {mode:14} {entry['name']}")
                else:
                    if args.details:
                        aliases = [a for a, key in registry.model_aliases.items() if key == entry["id"]]
                        params = profiles.parameters(entry) if profiles.supported(entry) else {}
                        delegation = params.get("delegation", {})
                        print(entry["id"], ", ".join(aliases) or "—", entry["model"], entry["provider"],
                              delegation.get("backend", "—"), params.get("reasoning_effort", delegation.get("reasoning_effort", "—")), sep="\t")
                    else:
                        print(entry["id"])
            return 0
        if args.command == "inspect":
            spec = registry.resolve("benchmark", args.benchmark, args.task)
            from .runner import describe
            result = spec.get("legacy", spec) if args.legacy else describe(registry, spec, args.model)
            print(json.dumps(result, indent=2, ensure_ascii=False))
            return 0
        if args.command == "validate":
            if args.kind:
                registry.resolve(args.kind, args.name, args.task)
            print("Validated", len(registry.items), "registered objects")
            return 0
        if args.command == "create":
            print(create(args.kind, args.name, args.task, registry))
            return 0
        if args.command == "plan" and (args.all_tasks or not args.named_benchmark):
            if args.named_benchmark or args.sample_rate:
                raise ValueError("Matrix planning uses native rates and all benchmarks in scope")
            result = matrix(registry, None if args.all_tasks else args.task, model=args.model,
                            provider=args.provider, delegate=args.delegate,
                            root=args.data_root, revision=args.revision)
            print(json.dumps(result, indent=2))
            return 0
        if args.command in ("prepare", "plan"):
            spec = registry.resolve("benchmark", args.named_benchmark, args.task)
            result = dataset(spec, args) if args.command == "prepare" else selection(registry, spec, args)
            print(json.dumps(result, indent=2, ensure_ascii=False))
            return int(bool(result.get("errors")))
        if args.command in ("infer", "score", "resume", "report", "verify") or (
                args.command == "evaluate" and (args.simulate or any(x is not None for x in (
                    args.run, args.runs_root, args.retries, args.judge_version, args.rubric)))):
            return diagnostic(registry, args)
        if args.command == "evaluate":
            report = evaluate(registry, args)
        else:
            report = run(adapter(args.provider), args.provider)
        if args.save:
            save(report, args.save)
    except (AttributeError, ImportError, KeyError, IndexError, TypeError, ValueError, OSError, OverflowError, RecursionError) as exc:
        parser.error(str(exc))
    if args.command == "evaluate":
        report.pop("cases")
        print(json.dumps(report, indent=2))
        return int(bool(report["overall"]["errors"] or report["overall"]["missing"]))
    print(json.dumps(report, indent=2))
    return 1 if report["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
