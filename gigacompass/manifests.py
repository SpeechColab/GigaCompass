"""Static discovery. Reading a contribution never imports its Python code."""
import json
import re
import math
from pathlib import Path

from .catalog import ROOT, catalog
from . import profiles

RUNNERS = ("exact-text", "speech-fc", "fdb-v3-probe", "local")
SCOPED = {"benchmark", "protocol", "run", "result"}
KINDS = SCOPED | {"task", "model", "config", "provider", "release"}
PATHS = {
    "task": "tasks/*/task.yaml",
    "benchmark": "tasks/*/benchmarks/*/benchmark.yaml",
    "provider": "configs/providers/*/provider.yaml",
    "model": "configs/models/*.yaml",
    "result": "results/*/submissions/*/result.json",
}


def slug(value):
    if not isinstance(value, str) or not re.fullmatch(r"[a-z0-9][a-z0-9_-]{0,95}", value):
        raise ValueError(f"Invalid ID {value!r}")
    return value


def identifier(kind, name):
    if kind == "model" and isinstance(name, str) and len(name) <= 96:
        if re.fullmatch(r"[a-z0-9][a-z0-9_-]*(?:[.][a-z0-9][a-z0-9_-]*)+", name):
            return name
    return slug(name)


def unique(pairs):
    data = {}
    for k, v in pairs:
        if not isinstance(k, str) or k in data:
            raise ValueError(f"Invalid or duplicate field {k!r}")
        data[k] = v
    return data


def read(path):
    text = path.read_text(encoding="utf-8")
    try:
        value = json.loads(text, object_pairs_hook=unique)
    except json.JSONDecodeError:
        if path.suffix != ".yaml":
            raise
        try:
            import yaml
        except ImportError as exc:
            raise ValueError("Install gigacompass[yaml] for non-JSON YAML") from exc

        class Loader(yaml.SafeLoader):
            def construct_mapping(self, node, deep=False):
                return unique(self.construct_pairs(node, deep))

        try:
            value = yaml.load(text, Loader=Loader)
        except yaml.YAMLError as exc:
            raise ValueError(f"Invalid YAML in {path.name}") from exc
    if not isinstance(value, dict):
        raise ValueError(f"Expected an object in {path.name}")
    json.dumps(value, allow_nan=False)
    return value


class Registry:
    """One pinned version per (kind, task namespace, local ID) in a collection."""

    def __init__(self):
        self.items = {}
        self.local_runners = {}
        self.model_aliases = {}

    def add(self, kind, spec):
        if kind not in KINDS or not isinstance(spec, dict):
            raise ValueError(f"Invalid {kind} manifest")
        task = slug(spec.get("task")) if kind in SCOPED else None
        key = (kind, task, identifier(kind, spec.get("id")))
        aliases = []
        if kind == "model":
            # Keep command aliases out of effective requests and result fingerprints.
            spec = dict(spec)
            aliases = spec.pop("aliases", [])
            if not isinstance(aliases, list) or key[2] in self.model_aliases:
                raise ValueError(f"Invalid aliases or shadowed model {key[2]}")
            seen = {key[2]}
            for alias in aliases:
                identifier("model", alias)
                if alias in seen or alias in self.model_aliases or ("model", None, alias) in self.items:
                    raise ValueError(f"Duplicate model alias {alias}")
                seen.add(alias)
        if kind == "model" and "schema_version" in spec:
            spec = profiles.normalize(spec, self.resolve("provider", spec.get("provider")))
        version = spec.get("version", spec.get("revision"))
        if not isinstance(version, str) or not version.strip():
            raise ValueError(f"Missing version for {key}")
        if key in self.items:
            conflict = "Duplicate" if spec == self.items[key] else "Conflicting"
            raise ValueError(f"{conflict} {key}")
        self.items[key] = spec
        self.model_aliases.update(dict.fromkeys(aliases, key[2]))

    def resolve(self, kind, name, task=None, version=None):
        if kind == "model" and isinstance(name, str):
            name = self.model_aliases.get(name, name)
        key = (kind, task if kind in SCOPED else None, identifier(kind, name))
        if key not in self.items:
            raise ValueError(f"Unknown {kind} {name} in {key[1] or 'global'}")
        obj = self.items[key]
        if version is not None and obj.get("version", obj.get("revision")) != version:
            raise ValueError(f"Version mismatch for {kind} {name}")
        return obj

    def entries(self, kind, task=None):
        for (category, namespace, _), obj in self.items.items():
            if category == kind and (task is None or namespace == task):
                yield obj

    def validate(self):
        for (kind, task, name), spec in self.items.items():
            if task:
                self.resolve("task", task)
            if kind == "task":
                if not spec.get("inputs") or not all(x in ("audio", "text") for x in spec["inputs"]):
                    raise ValueError(f"Invalid modalities for {name}")
            if kind == "benchmark":
                if spec["input"] not in self.resolve("task", task)["inputs"]:
                    raise ValueError(f"Unsupported input for {name}")
                if not spec.get("name") or not spec.get("protocol"):
                    raise ValueError(f"Missing benchmark name or protocol for {name}")
                required = spec.get("required", [])
                if not isinstance(required, list) or not all(isinstance(k, str) for k in required):
                    raise ValueError("Expected a list of required capabilities")
                if spec.get("runner") == "exact-text" and spec.get("output", "text") != "text":
                    raise ValueError("The exact-text runner requires text output")
                if spec.get("fixture"):
                    for resource in spec["fixture"].values():
                        path = (ROOT / "examples" / resource).resolve()
                        if not path.is_relative_to(ROOT / "examples") or path.suffix != ".jsonl" or not path.is_file():
                            raise ValueError("Invalid packaged example")
                runner = spec.get("runner")
                if runner is not None and runner not in RUNNERS:
                    raise ValueError(f"Unknown runner for {name}")
                if runner == "local":
                    if (task, name) not in self.local_runners:
                        raise ValueError(f"Missing local runner for {task}/{name}")
                    if spec.get("output") not in ("text", "audio"):
                        raise ValueError(f"Expected text or audio output for {task}/{name}")
            if kind in ("provider", "model"):
                caps = spec.get("capabilities")
                if not isinstance(caps, dict) or not caps or not all(type(x) is bool for x in caps.values()):
                    raise ValueError(f"Expected boolean capabilities for {name}")
            if kind == "provider":
                if not re.fullmatch(r"[A-Za-z_]\w*(\.[A-Za-z_]\w*)*:[A-Za-z_]\w*", spec["entrypoint"]):
                    raise ValueError(f"Invalid provider entrypoint for {name}")
                for field in ("adapter_revision", "pinned_model"):
                    if field in spec and (not isinstance(spec[field], str) or not spec[field].strip()):
                        raise ValueError(f"Invalid {field} for {name}")
                if "runners" in spec:
                    if not isinstance(spec["runners"], list) or not all(
                            isinstance(r, str) and r for r in spec["runners"]):
                        raise ValueError("Declare a list of supported runners")
                    for field in ("input_rate", "output_rate"):
                        if type(spec.get(field)) is not int or not 8000 <= spec[field] <= 192000:
                            raise ValueError("Declare the provider audio sample rates")
                if "workspace_env" in spec and not re.fullmatch(r"[A-Z_][A-Z0-9_]*", spec["workspace_env"]):
                    raise ValueError("Expected a workspace environment variable name")
            if kind == "model":
                provider = self.resolve("provider", spec["provider"], version=spec.get("provider_version"))
                if not all(isinstance(spec.get(field), str) and spec[field].strip()
                           for field in ("model", "revision")):
                    raise ValueError(f"Missing service model or revision for {name}")
                profiles.validate(spec, provider)
            if kind in ("provider", "model"):
                auth = spec.get("auth", {})
                if not isinstance(auth, dict) or (auth and (
                        set(auth) != {"api_key_env"} or not isinstance(auth["api_key_env"], str)
                        or not re.fullmatch(r"[A-Z_][A-Z0-9_]*", auth["api_key_env"]))):
                    raise ValueError("Declare an environment variable name for authentication")
            if kind == "result":
                for field in ("benchmark_version", "model_version"):
                    if not isinstance(spec.get(field), str) or not spec[field].strip():
                        raise ValueError(f"Missing {field} for {name}")
                benchmark = self.resolve("benchmark", spec["benchmark"], task, spec["benchmark_version"])
                self.resolve("model", spec["model"], version=spec["model_version"])
                if benchmark["protocol"] != spec["protocol"]:
                    raise ValueError(f"Unknown protocol for {name}")
                if spec.get("review_status") != "pending" or spec.get("eligible_for_leaderboard") is not False:
                    raise ValueError("Candidate results must remain pending and unranked")
                if not isinstance(spec.get("metrics"), dict) or not spec["metrics"]:
                    raise ValueError("Missing candidate metrics")
                for key, value in spec["metrics"].items():
                    slug(key)
                    if type(value) not in (int, float) or not math.isfinite(value):
                        raise ValueError("Metrics must be finite numbers")
        return self


def _load_catalog(registry, task, folder):
    """Adapt an existing task's JSON catalog without requiring it for other tasks."""
    path = folder / task["catalog"]
    if path.parent != folder or path.resolve() != path or path.suffix != ".json":
        raise ValueError("Expected a JSON catalog in the task directory")
    for item in catalog(path):
        registry.add("benchmark", dict(
            id=item["id"], name=item["name"], task=task["id"], version=task.get("catalog_version", task["version"]),
            input="text" if item["protocol"]["input"].startswith("text") else "audio",
            protocol=task.get("protocols", {}).get(item["id"]) or
            item["protocol"].get("id") or item["id"] + "-snapshot-v1",
            runner=task.get("runners", {}).get(item["id"]), fixture=task.get("fixtures", {}).get(item["id"]),
            required=task.get("required", {}).get(item["id"], []), legacy=item,
        ))


def _local_runner(path):
    runner = path.with_name("runner.py")
    if not runner.is_file() or runner.resolve() != runner:
        raise ValueError(f"Expected a local runner.py beside {path}")
    return runner


def discover(root=None, *, task=None):
    """Load shared models and providers, plus one task or the full collection."""
    registry = Registry()
    root = Path.cwd().resolve() if root is None else Path(root).resolve()
    if task is not None:
        slug(task)
    for kind, pattern in PATHS.items():
        if task is not None and (kind == "task" or kind in SCOPED):
            pattern = pattern.replace("*/", task + "/", 1)
        for base in dict.fromkeys((ROOT, root)):
            for path in sorted(base.glob(pattern)):
                rel = path.relative_to(base)
                if not path.resolve().is_relative_to(base):
                    raise ValueError(f"Manifest outside project {rel}")
                if base != ROOT and (ROOT / rel).is_file() and path.read_bytes() == (ROOT / rel).read_bytes():
                    if kind == "benchmark":
                        installed = registry.local_runners.get((rel.parts[1], path.parent.name))
                        if installed and installed.read_bytes() != _local_runner(path).read_bytes():
                            raise ValueError(f"Conflicting runner.py for {rel}")
                    continue
                spec = read(path)
                expected = path.stem if kind == "model" else path.parent.name
                if spec.get("id") != expected or (kind in SCOPED and spec.get("task") != rel.parts[1]):
                    raise ValueError(f"Manifest path and ID disagree in {rel}")
                registry.add(kind, spec)
                if kind == "task" and spec.get("catalog"):
                    _load_catalog(registry, spec, path.parent)
                if kind == "benchmark" and spec.get("runner") == "local":
                    registry.local_runners[spec["task"], spec["id"]] = _local_runner(path)
    if task is not None:
        registry.resolve("task", task)
    return registry.validate()
