"""Read-only descriptions of one-command runs. Never construct a service client."""
from importlib.util import find_spec

from .benchmarks import fdb_judge
from . import profiles
from .collection import CONTINUOUS, TOOLS
from .episodes import PROGRAMS
from .interactions import TASKS as TOOL_TASKS
from .run_session import check_resume, credential_keys, credential_values, missing_keys


def live_keys(service, judge):
    return credential_keys(service, judge["model"] != "local-rules")


def inference(model, service):
    profile = profiles.resolve(model)
    plan = dict(profile["effective"], profile_sha256=profile["profile_sha256"], sources=profile["sources"])
    plan.update({k: v for k, v in plan["parameters"].get("delegation", {}).items() if k != "type"})
    return plan


def capabilities(name):
    required = ["audio_input"]
    if name == "fdb-v3" or name in PROGRAMS or name in CONTINUOUS:
        required.append("duplex")
    if name in TOOLS or name in TOOL_TASKS:
        required.append("tool_calling")
    if name == "fdb-v3" or name in TOOL_TASKS:
        required.append("mock_tool_reply")
    return required


def scoring(config):
    judge = config["judge"]
    return dict(scorer=config.get("scorer", fdb_judge.SCORER),
                judge=judge["model"], judge_version=judge.get("version"),
                asr=judge.get("asr"))


def check(args, config, folder, synthetic):
    """Describe the selected mode after normal input, limit and protocol checks."""
    if args.resume:
        check_resume(folder, config)
    errors = []
    if not args.resume and folder.exists():
        errors.append("Output exists. Pick a new run ID or use --resume with matching settings.")
    if synthetic:
        errors.append("Template is offline only. Supply authorized data for live inference.")

    replay = args.replay_from is not None
    service, model, judge = config["provider"], config["model"], config["judge"]
    plan = dict(benchmark=args.benchmark, model=args.model, dry_run=True,
                mode="replay" if replay else "live" if args.live else "simulate",
                protocol=config["protocol"], selected=config["planned"], available=config["available"],
                selection="manifest order", output=str(folder), scoring=scoring(config),
                required_env=[], missing_env=[], sends=[], may_incur_charges=args.live)
    if not replay:
        plan["inference"] = inference(model, service)
    if replay:
        if "profile" in config:
            plan["recorded_profile"] = config["profile"]
        plan["recorded_provider"] = service["id"]
        plan["recorded_revision"] = model["revision"]
        plan["simulated_source"] = config["simulated"]
    elif args.live:
        plan["required_capabilities"] = capabilities(args.benchmark)
        for entry in (model, service):
            for key in plan["required_capabilities"]:
                if not entry["capabilities"].get(key):
                    errors.append(f"{entry['id']} lacks {key}")
        if service.get("adapter_revision", model["revision"]) != model["revision"]:
            errors.append("Model and provider adapter revisions differ.")
        if service.get("pinned_model", model["model"]) != model["model"]:
            errors.append("Provider requires its pinned model.")
        keys = live_keys(service, judge)
        values = credential_values(keys, args.env_file)
        missing = missing_keys(values)
        workspace = values.get("BAILIAN_WORKSPACE_ID")
        if workspace and "BAILIAN_WORKSPACE_ID" not in missing:
            from .qwen_live import endpoint
            try:
                endpoint(workspace)
            except ValueError:
                errors.append("Invalid BAILIAN_WORKSPACE_ID.")
        plan.update(required_env=keys, missing_env=missing)
        if missing:
            errors.append("Set the missing environment variables or supply --env-file.")
        if find_spec("aiohttp") is None:
            errors.append("Install gigacompass[s2s] for aiohttp.")
        plan["sends"].append("Inference provider: input audio, instructions and applicable tool data")
        if judge.get("asr"):
            plan["sends"].append("OpenAI ASR: response audio")
        if judge["model"] != "local-rules":
            plan["sends"].append("OpenAI Judge: reference data and predictions, possibly tool arguments")
        if args.benchmark in ("duplex-mpe", "hallu-fdb"):
            plan["selection_note"] = "Keep both sides of a pair together to compute paired scores."
        plan["billing"] = ("Live execution may use multiple requests per case. Resume reuses saved checkpoints. "
                           "Unfinished requests may be billed again. Access and balance are not checked.")
    plan.update(ready=not errors, errors=errors)
    return plan
