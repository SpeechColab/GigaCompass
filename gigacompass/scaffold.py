"""Create local, offline contribution examples without changing central indexes."""
import json
from pathlib import Path

from .manifests import slug


def write_json(path, data):
    with path.open("x", encoding="utf-8") as stream:
        json.dump(data, stream, indent=2)
        stream.write("\n")


def create(kind, name, task, registry):
    name = slug(name)
    root = Path.cwd()
    if kind == "provider":
        target = root / "configs/providers" / name
        module = name.replace("-", "_")
        spec = {"id": name, "version": "1", "entrypoint": f"{module}:Adapter",
                "capabilities": {"text_input": True, "text_output": True}}
    else:
        modality = registry.resolve("task", task)["inputs"][0]
        target = root / "tasks" / task / "benchmarks" / name
        spec = {
            "id": name, "task": task, "version": "1", "name": name,
            "input": modality, "output": "text", "runner": "exact-text", "example": True,
            "protocol": name + "-v1", "required": [modality + "_input", "text_output"],
            "metric": {"id": "accuracy", "direction": "higher"},
        }
    registry.add(kind, spec)
    registry.validate()
    if not target.resolve().is_relative_to(root):
        raise ValueError("Destination outside project")
    target.mkdir(parents=True, exist_ok=False)
    test = target / "tests"
    test.mkdir()
    if kind == "provider":
        (target / (module + ".py")).write_text(
            'from gigacompass.provider import Response\n\n\nclass Adapter:\n'
            '    @classmethod\n    def from_model(cls, configuration):\n'
            '        if configuration["model"] != "local-example":\n'
            '            raise ValueError("Unsupported model")\n        return cls()\n\n'
            '    def generate(self, request):\n        return Response(text="hello")\n',
            encoding="utf-8")
        write_json(target / "model.example.yaml", {
            "id": name, "revision": "1", "model": "local-example", "provider": name,
            "provider_version": "1", "capabilities": spec["capabilities"],
        })
        body = f"""An offline text adapter. Put this folder on PYTHONPATH to trust and execute the adapter.
Copy `model.example.yaml` to `configs/models/{name}.yaml` to register the example model.
Use environment variable names for credentials. Keep secrets outside manifests.
"""
        command = ["evaluate", "greeting", "--task", "text", "--provider", spec["entrypoint"], "--example"]
        check = 'self.assertEqual(result["overall"]["correct"], 1)'
    else:
        fixture = {"id": "sample-1", "expected": "" if modality == "audio" else "hello"}
        fixture.update({"text": "Say hello"} if modality == "text" else {"silence": True})
        (test / "sample.jsonl").write_text(json.dumps(fixture) + "\n", encoding="utf-8")
        write_json(test / "expected.json", {"accuracy": 100.0, "valid": 1})
        body = f"""Synthetic v1 smoke test using one generated {modality} input. No external data or judge.
The offline provider returns a fixed response. The exact-text runner measures exact matches
among valid responses. Errors are counted separately. These results cannot enter a ranking.

Before replacing this example, document the source, redistribution license, dataset revision,
split, sampling, preprocessing, input prompt, required capabilities, runner settings, scoring
denominators and differences from the upstream protocol. Version the new protocol.

Run `gigacompass validate benchmark {name} --task {task}` from the project root.
"""
        command = ["evaluate", name, "--task", task, "--provider", "offline",
                   "--data", str((test / "sample.jsonl").relative_to(root))]
        check = ('expected = json.loads((Path(__file__).parent / "expected.json").read_text())\n'
                 '        self.assertEqual({k: result["overall"][k] for k in expected}, expected)')
    (target / "README.md").write_text(f"# {name}\n\n" + body + f"""
Run the offline test from the project root with
`python -m unittest discover -s {test.relative_to(root).as_posix()}`.
""", encoding="utf-8")
    test_code = f'''import json
import os
from pathlib import Path
import subprocess
import sys
import unittest


class OfflineTest(unittest.TestCase):
    def test_adapter(self):
        env = dict(os.environ, PYTHONPATH=str(Path(__file__).resolve().parents[1]))
        command = [sys.executable, "-m", "gigacompass"] + {command!r}
        result = json.loads(subprocess.check_output(command, env=env))
        self.assertFalse(result["eligible_for_leaderboard"])
        {check}
'''
    (test / "test_offline.py").write_text(test_code, encoding="utf-8")
    write_json(target / (kind + ".yaml"), spec)
    return target
