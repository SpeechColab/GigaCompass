"""Static model selection and capability checks. No plug-in imports or service calls."""
from collections import Counter
import os
from importlib.util import find_spec
import re

from .datasets import locate
from . import profiles

def requirements(spec):
    """Static capabilities shared by discovery and preflight."""
    required = set(spec.get("required", []))
    required.add(spec["input"] + "_input")
    if spec.get("runner") == "local":
        required.add(spec["output"] + "_output")
    if spec.get("runner") == "exact-text":
        required.add("text_output")
    if spec.get("runner") == "speech-fc":
        required.add("tool_calling")
    return required


def compatible_entries(registry, kind, task):
    """Match at least one declared task runner. Do not load adapters or keys."""
    registry.resolve("task", task)
    specs = [(b["runner"], requirements(b)) for b in registry.entries("benchmark", task)
             if b.get("runner")]
    for entry in registry.entries(kind):
        provider = entry if kind == "provider" else registry.resolve("provider", entry["provider"])
        for runner, required in specs:
            if provider.get("runners") and runner not in provider["runners"]:
                continue
            if all(provider["capabilities"].get(k) and entry["capabilities"].get(k) for k in required):
                yield entry
                break


def plan(registry, spec, *, model=None, provider=None, delegate=False,
         root=None, revision="local", sample_rate=None):
    if sample_rate is not None and (spec["input"] != "audio" or not 8000 <= sample_rate <= 192000):
        raise ValueError("Use a sample rate of 8000 to 192000 for audio only")
    if bool(model) == bool(provider):
        raise ValueError("Select one model or provider")
    errors, warnings, keys, dependencies = [], [], [], []
    required = requirements(spec)
    if not spec.get("runner"):
        errors.append("Catalog only. No evaluation runner")
    target = model_spec = provider_spec = None
    if model:
        model_spec = registry.resolve("model", model)
        provider = model_spec["provider"]
    if delegate:
        if not model_spec or provider != "seed-duplex":
            raise ValueError("--delegate requires the seeduplex model")
        keys.append("ARK_API_KEY")
        required.add("delegation")
    profile = (profiles.resolve(dict(model_spec, delegate=delegate))
               if model_spec and profiles.supported(model_spec) else None)
    backend = profile["effective"]["parameters"].get("delegation", {}).get("backend") if profile else None
    if provider:
        if ":" in provider:
            if not re.fullmatch(r"[a-zA-Z_]\w*(\.[a-zA-Z_]\w*)*:[a-zA-Z_]\w*", provider):
                raise ValueError("Use module:Class for a trusted local provider")
            target = provider
            warnings.append("Custom code will run at evaluation. Capabilities and credentials are undeclared")
        else:
            provider_spec = registry.resolve("provider", provider)
            target = provider_spec["entrypoint"]
    for kind, entry in (("provider", provider_spec), ("model", model_spec)):
        if not entry:
            continue
        missing = sorted(key for key in required if not entry["capabilities"].get(key))
        if missing:
            errors.append(f"Missing {kind} capabilities " + ", ".join(missing))
        if entry.get("auth"):
            keys.append(entry["auth"]["api_key_env"])
    if provider_spec and provider_spec.get("runners"):
        if not model_spec:
            errors.append("Use --model to select a pinned service model")
        if spec.get("runner") not in provider_spec["runners"]:
            errors.append("Provider supports runners " + ", ".join(provider_spec["runners"]))
        if provider_spec.get("workspace_env"):
            keys.append(provider_spec["workspace_env"])
        if sample_rate not in (None, provider_spec["input_rate"]):
            errors.append(f"Use the native recording or {provider_spec['input_rate']} Hz")
        if target == "gigacompass.duplex:DuplexProvider":
            if find_spec("aiohttp") is None:
                dependencies.append("Install the s2s extra for aiohttp")
            warnings.append("Offline-tested adapter. One FDB diagnostic with --limit 1 only")
    if provider_spec and target and not target.startswith("gigacompass."):
        # A dotted find_spec could execute a package's __init__. Inspect the top level only.
        module = target.partition(":")[0].split(".")[0]
        if find_spec(module) is None:
            dependencies.append("Install the trusted provider module " + module)
    if model_spec and provider_spec:
        pinned = provider_spec.get("adapter_revision")
        if pinned and model_spec["revision"] != pinned:
            errors.append(f"Provider requires adapter revision {pinned}")
        if provider_spec.get("pinned_model") and provider_spec["pinned_model"] != model_spec["model"]:
            errors.append("Provider requires the pinned service model")
        if (delegate or provider == "openai-live") and not backend:
            errors.append("Missing backend model")
    if provider == "qwen-live":
        keys.append("BAILIAN_WORKSPACE_ID")
        if find_spec("aiohttp") is None:
            dependencies.append("Install the s2s extra for aiohttp")
        if spec.get("runner") != "fdb-v3-probe":
            errors.append("The Live probe currently supports fdb-v3 only")
        if sample_rate not in (None, 16000):
            errors.append("The Live probe uses 16000 Hz input")
        warnings.append("Single sample only. Use --limit 1. Local tool matching only")
    if backend:
        warnings.append("Uses a second model " + backend)
    if provider == "moss-live":
        warnings.append("MOSS uses server delegation and session-scoped memory")
    keys = sorted(set(keys))
    missing = [key for key in keys if os.environ.get(key, "").strip() in ("", "****")]
    if missing:
        dependencies.append("Missing environment variables " + ", ".join(missing))
    status = ("unsupported" if errors else "needs_setup" if dependencies else
              "unverified" if not provider_spec else "compatible")
    errors.extend(dependencies)
    _, folder, _ = locate(spec, root, revision, sample_rate)
    result = dict(task=spec["task"], benchmark=spec["id"], protocol=spec["protocol"],
                model=model, model_revision=model_spec and model_spec["revision"],
                service_model=model_spec and model_spec["model"], delegate=delegate,
                backend=backend, provider=provider, provider_version=provider_spec and provider_spec["version"],
                entrypoint=target, required=sorted(required), environment=keys, missing=missing,
                data_revision=revision, cache_present=(folder / "manifest.json").is_file(),
                status=status, static_checks_passed=not errors, errors=errors, warnings=warnings)

    if profile:
        result["profile"] = profile
    if spec["task"] == "s2s":
        from . import episodes
        from .collection import SUPPORTED, TOOLS, VERSION, route
        from .preview import capabilities
        from .trials import runners
        name = spec["id"]
        result["trial_protocol"] = runners()[name].protocol(name) if name in runners() else None
        if profile:
            supported = (name in SUPPORTED and model in profiles.service_ids(registry, capabilities(name))
                         and (not delegate or name in TOOLS))
            offline = name in episodes.PROGRAMS
            result["collection"] = {
                "protocol": (episodes.PROTOCOL if offline else VERSION) if supported else None,
                "simulation": supported,
                "transport": "audio" if supported else None,
                "execution": route(name) if supported else None,
                "live": ("unsupported" if not route(name) or not supported else
                         "needs_setup" if dependencies else "unverified"),
                "sessions_per_sample": (2 if name == "fdb-v1-5" else 1) if supported and not offline else None,
                "judgment": ("local-tools" if name in TOOLS else "external") if supported else None,
                "command": (f"python -m gigacompass.collection run {name} --model {model} --simulate"
                            + (" --delegate" if delegate else "")
                            + " --data MANIFEST --limit 1 --run NEW_DIRECTORY") if supported else None,
            }
    return result


def matrix(registry, task=None, **options):
    """Inspect every selected benchmark with the same policy as execution."""
    if task is not None:
        registry.resolve("task", task)
    plans = [plan(registry, spec, **options) for spec in registry.entries("benchmark", task)]
    result = {"plans": plans, "counts": dict(Counter(p["status"] for p in plans))}
    batch = [p["collection"] for p in plans if "collection" in p]
    if batch:
        result["collection_counts"] = dict(simulation=sum(c["simulation"] for c in batch),
                                           live=dict(Counter(c["live"] for c in batch)))
    return result
