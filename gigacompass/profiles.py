"""Resolve data-only S2S profiles without importing plug-ins or reading credentials."""
from copy import deepcopy
import re


# Policy belongs to a wire protocol, never to a profile ID. A new profile cannot
# change the transport, authentication, sample rates or the allowed parameter set.
LIVE = "openai-live"
SEED = "seed-duplex"
QWEN_LIVE = "qwen-live"
DEFAULTS = {
    LIVE: dict(voice="marin", delegation=dict(type="responses", reasoning_effort="low")),
    "openai-realtime": dict(voice="marin"),
    "qwen-realtime": dict(voice="longanqian_v3.1"),
    QWEN_LIVE: dict(voice="yunshu", frontend="qwen-audio-4.0-realtime-preview"),
    SEED: dict(voice="zh_female_vv_jupiter_bigtts"),
    "doubao-seed-realtime": dict(voice="zh_female_vv_jupiter_bigtts"),
    "moss-live": {},
}
FORMAT = 2
FIELDS = {"schema_version", "id", "display_name", "provider", "provider_version", "model", "parameters"}


def _require(ok, message):
    if not ok:
        raise ValueError(message)


def _object(value, allowed, path):
    _require(isinstance(value, dict), f"Expected an object at {path}")
    for key in value:
        _require(key in allowed, f"Unsupported field {path}.{key}")


def _name(value, path):
    _require(isinstance(value, str) and re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._-]{0,127}", value)
             and not value.lower().startswith(("sk-", "ghp_", "github_pat_")), f"Invalid {path}")


def supported(model):
    return model.get("provider") in DEFAULTS


def normalize(spec, provider):
    """A v2 profile inherits protocol capabilities and the adapter revision."""
    _require(type(spec["schema_version"]) is int and spec["schema_version"] == FORMAT,
             "Unknown model schema_version")
    _object(spec, FIELDS, "profile")
    _require(supported(spec), "No S2S profile adapter for this provider")
    _require(spec.get("provider_version") == provider["version"], "Missing or wrong provider_version")
    label = spec.get("display_name", spec["id"])
    _require(isinstance(label, str) and label.strip() and label.isprintable() and len(label) <= 120,
             "Invalid display_name")
    _require(provider.get("adapter_revision"), "Missing adapter revision")
    return dict(spec, revision=provider["adapter_revision"], capabilities=dict(provider["capabilities"]))


def validate(model, provider):
    if not supported(model):
        return
    _require(model.get("provider_version") == provider["version"], "Missing or wrong provider_version")
    _name(model["model"], "model")
    _require(model["revision"] == provider["adapter_revision"], "Adapter revision mismatch")
    _require(provider.get("pinned_model", model["model"]) == model["model"], "Expected pinned model")
    _require(not any(enabled and not provider["capabilities"].get(cap)
                     for cap, enabled in model["capabilities"].items()), "Unsupported profile capability")
    if "schema_version" not in model:
        # Keep the original files intact for historical result verification.
        allowed = {"id", "provider", "provider_version", "model", "revision", "capabilities"}
        if model["provider"] in (LIVE, SEED):
            allowed.add("backend")
        _object(model, allowed, "model")
        if "backend" in model:
            _name(model["backend"], "backend")
    parameters(model)


def parameters(model):
    """Expand declared parameters with the same rules for preview and transport."""
    protocol = model["provider"]
    defaults = DEFAULTS[protocol]
    supplied = model.get("parameters", {})
    allowed = set(defaults)
    if protocol == "openai-realtime":
        allowed.add("reasoning_effort")
    _object(supplied, allowed, "parameters")
    result = deepcopy(defaults)
    if "reasoning_effort" in supplied:
        effort = supplied["reasoning_effort"]
        _require(effort in ("low", "medium", "high"), "Unsupported parameters.reasoning_effort")
        result["reasoning_effort"] = effort
    for key in ("voice", "frontend"):
        if key in result:
            result[key] = supplied.get(key, defaults[key])
            _name(result[key], "parameters." + key)
    if protocol == LIVE:
        raw = supplied.get("delegation", {})
        _object(raw, {"type", "backend", "reasoning_effort"}, "parameters.delegation")
        delegation = result["delegation"]
        delegation.update(raw)
        if "schema_version" not in model:
            delegation["backend"] = model.get("backend")
        _require(delegation["type"] == "responses", "Expected parameters.delegation.type=responses")
        _name(delegation.get("backend"), "parameters.delegation.backend")
        _require(delegation["reasoning_effort"] in ("low", "medium", "high"),
                 "Unsupported parameters.delegation.reasoning_effort")
    if model.get("delegate"):
        _require(protocol == SEED and "schema_version" not in model, "Unsupported optional delegation")
        _name(model.get("backend"), "backend")
        result["delegation"] = dict(type="ark", backend=model["backend"])
    return result


def resolve(model):
    """Snapshot only public, effective inference settings. Provenance is outside the digest."""
    from .datasets import fingerprint
    values = parameters(model)
    effective = dict(schema_version=FORMAT, provider=model["provider"],
                     provider_version=model["provider_version"], adapter_revision=model["revision"],
                     model=model["model"], parameters=values)
    sources = {}
    supplied = model.get("parameters", {})
    for key, value in values.items():
        if isinstance(value, dict):
            for field in value:
                explicit = field in supplied.get(key, {}) or field in model
                sources[key + "." + field] = "profile" if explicit else "provider_default"
        else:
            sources[key] = "profile" if key in supplied else "provider_default"
    return dict(effective=effective, profile_sha256=fingerprint(effective), sources=sources)


def verify_saved(profile, provider):
    from .datasets import fingerprint
    effective = profile["effective"]
    _require(effective["provider"] == provider and fingerprint(effective) == profile["profile_sha256"],
             "Saved inference profile changed")


def public(profile):
    """Only the registered effective settings and digest may enter a new result package."""
    return {key: profile[key] for key in ("effective", "profile_sha256")}


def verify_public(model, profile, *, replay=True):
    """Compare with the trusted registry even when an edited package rehashes itself."""
    expected = public(resolve(model))
    if replay and model["provider"] == SEED and model.get("backend") and profile != expected:
        expected = public(resolve(dict(model, delegate=True)))
    _require(profile == expected, "Saved inference profile differs from registration")


def service_ids(registry=None, required=()):
    if registry is None:
        from .manifests import discover
        registry = discover(task="s2s")
    return tuple(item["id"] for item in registry.entries("model")
                 if supported(item) and all(item["capabilities"].get(key) for key in required))


def report_lines(config):
    profile = config.get("profile")
    if not profile:
        return []
    info = profile["effective"]
    params = info["parameters"]
    pairs = [("Service model", info["model"]), ("Provider", info["provider"])]
    for key in ("frontend", "voice"):
        if key in params:
            pairs.append((key.title(), params[key]))
    pairs.extend((k.replace("_", " ").title(), v) for k, v in params.get("delegation", {}).items())
    pairs.append(("Profile SHA-256", profile["profile_sha256"]))
    return ["", "## Requested inference settings", ""] + [f"- {k} · `{v}`" for k, v in pairs]
