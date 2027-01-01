"""Shared entry points for trusted provider adapters and local reports."""
import json
from importlib import import_module
from pathlib import Path

ROOT = Path.cwd().resolve()


def adapter(spec, configuration=None, *, methods=("generate",)):
    module, sep, name = spec.partition(":")
    if not sep or not module or not name:
        raise ValueError("Use a trusted local adapter in module:Class form")
    if module == "examples.adapters" and (Path(__file__).parent / "examples/adapters.py").is_file():
        module = "gigacompass.examples.adapters"
    factory = getattr(import_module(module), name)
    if configuration is not None:
        instance = factory.from_model(configuration)
    else:
        instance = factory()
    for method in methods:
        if not callable(getattr(instance, method, None)):
            raise TypeError(f"Expected a provider with {method} method")
    return instance


def save(report, run_id):
    """Only write new run files below the ignored runs directory."""
    if Path(run_id).name != run_id or run_id in {"", ".", ".."} or "\\" in run_id:
        raise ValueError("Choose a run name without path separators")
    folder = ROOT / "runs"
    folder.mkdir(exist_ok=True)
    if folder.resolve() != folder:
        raise ValueError("Expected a local runs directory")
    with (folder / (run_id + ".json")).open("x", encoding="utf-8") as file:
        json.dump(report, file, indent=2)
        file.write("\n")
