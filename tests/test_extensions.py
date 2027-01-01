"""Regression checks for packaged resources, extensions and historical ID references."""
from contextlib import redirect_stderr, redirect_stdout
import csv
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from gigacompass.__main__ import main
from gigacompass.benchmarks import exact_text, speech_fc
from gigacompass.catalog import ROOT, catalog
from gigacompass.contracts import examples, legacy_ids, validate_record
from gigacompass.demo import silence
from gigacompass.manifests import Registry, discover, read
from gigacompass.provider import Response


class ExtensionContract(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def write(self, name, value):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(value))
        return path

    def test_new_task_and_benchmark_need_only_manifests(self):
        self.write("tasks/new-task/task.yaml", {"id": "new-task", "version": "1", "inputs": ["text"]})
        self.write("tasks/new-task/benchmarks/example/benchmark.yaml", {
            "id": "example", "name": "Example", "version": "1", "task": "new-task",
            "input": "text", "protocol": "demo-v1", "runner": "exact-text",
        })
        registry = discover(self.root)
        self.assertEqual(registry.resolve("benchmark", "example", "new-task")["input"], "text")
        self.assertEqual([r["legacy"] for r in registry.entries("benchmark", "s2s")], catalog())

    def test_task_scoped_discovery(self):
        self.write("tasks/broken/task.yaml", {"id": "broken", "inputs": []})
        with self.assertRaises(ValueError):
            discover(self.root)
        self.assertEqual(discover(self.root, task="asr").resolve("benchmark", "silence", "asr")["task"], "asr")
        with patch("gigacompass.manifests.ROOT", self.root):
            self.write("tasks/new/task.yaml", {"id": "new", "version": "1", "inputs": ["audio"]})
            self.assertEqual(discover(self.root, task="new").resolve("task", "new")["inputs"], ["audio"])

    def test_validate_keeps_full_collection_checks(self):
        count = len(discover(self.root).items)
        for args in ([], ["--task", "asr"], ["task", "asr"], ["benchmark", "speech-fc"]):
            output = io.StringIO()
            with redirect_stdout(output):
                self.assertEqual(main(["--plugin-root", str(self.root), "validate", *args]), 0)
            self.assertEqual(output.getvalue(), f"Validated {count} registered objects\n")

    def test_local_runner_manifest_and_implementation_must_agree(self):
        installed, project = self.root / "installed", self.root / "project"
        for root in (installed, project):
            self.write(root / "tasks/new/task.yaml", {"id": "new", "version": "1", "inputs": ["text"]})
            path = self.write(root / "tasks/new/benchmarks/b/benchmark.yaml", {
                "id": "b", "task": "new", "name": "B", "version": "1", "input": "text",
                "output": "audio", "protocol": "test", "runner": "local",
            })
            path.with_name("runner.py").write_text("# first")
        with patch("gigacompass.manifests.ROOT", installed):
            discover(project)
            path.with_name("runner.py").write_text("# changed")
            with self.assertRaisesRegex(ValueError, "Conflicting runner"):
                discover(project)
        self.write(path, dict(read(path), output="audoi"))
        with self.assertRaisesRegex(ValueError, "output"):
            discover(project)

    def test_local_runner_is_loaded_only_for_explicit_execution(self):
        self.write("tasks/new/task.yaml", {"id": "new", "version": "1", "inputs": ["text"]})
        path = self.write("tasks/new/benchmarks/greeting/benchmark.yaml", {
            "id": "greeting", "task": "new", "name": "Custom greeting", "version": "1",
            "input": "text", "output": "text", "protocol": "demo-v1", "runner": "local",
        })
        with self.assertRaisesRegex(ValueError, "runner.py"):
            discover(self.root)
        marker = path.with_name("executed")
        path.with_name("runner.py").write_text("""
from pathlib import Path
import json
from gigacompass.provider import Request

Path(__file__).with_name("executed").touch()

def evaluate(spec, data, *, provider, **options):
    row = json.loads(data.read_text())
    reply = provider.generate(Request(row["id"], None, row["fields"]["prompt"]))
    return {"overall": {"correct": int(reply.text == row["target"]["value"]), "errors": 0, "missing": 0}}
""")
        data = self.write("tasks/new/benchmarks/greeting/record.jsonl", {
            "id": "one", "fields": {"prompt": "Say hello"}, "target": {"value": "hello"},
        })

        def cli(*args, status=0):
            output = io.StringIO()
            with redirect_stdout(output), redirect_stderr(output):
                try:
                    code = main(["--plugin-root", str(self.root), *args])
                except SystemExit as exc:
                    code = exc.code
            self.assertEqual(code, status, output.getvalue())
            return output.getvalue()

        self.assertIn("Custom greeting", cli("list", "--task", "new"))
        cli("validate")
        flags = ["--task", "new", "--benchmark", "greeting", "--data-root", str(self.root / "data")]
        cli("plan", *flags, "--model", "offline")
        cli("prepare", *flags, "--data", str(data))
        command = ["evaluate", *flags, "--model", "offline", "--offline"]
        self.assertIn("--trust-runner", cli(*command, status=2))
        self.assertFalse(marker.exists())
        result = json.loads(cli(*command, "--trust-runner"))
        self.assertTrue(marker.exists())
        self.assertEqual((result["task"], result["overall"]["correct"]), ("new", 1))
        self.assertFalse(result["eligible_for_leaderboard"])
        self.assertIn("exact-text", cli("inspect", "greeting", "--task", "text"))

    def test_model_and_candidate_do_not_execute_or_publish(self):
        self.write("configs/providers/acme/provider.yaml", {
            "id": "acme", "version": "1", "entrypoint": "module_that_does_not_exist:Adapter",
            "capabilities": {"text_input": True},
        })
        self.write("configs/models/new.yaml", {"id": "new", "revision": "rev-1", "model": "mock",
                                               "provider": "acme", "capabilities": {"text_input": True}})
        candidate = dict(id="candidate", task="text", version="1", benchmark="greeting",
                         benchmark_version="1", model="new", model_version="rev-1",
                         protocol="greeting-v1", metrics={"accuracy": 50.0},
                         review_status="pending", eligible_for_leaderboard=False)
        path = "results/text/submissions/candidate/result.json"
        self.write(path, candidate)
        self.assertEqual(discover(self.root).resolve("result", "candidate", "text"), candidate)
        for change in ({"model": "missing"}, {"model_version": "old"}, {"benchmark_version": None},
                       {"protocol": "wrong"}, {"eligible_for_leaderboard": True}, {"metrics": {"x": "bad"}}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.write(path, {**candidate, **change})
                discover(self.root)

    def test_conflicts_and_dangling_references(self):
        registry = Registry()
        task = {"id": "foo", "version": "1", "inputs": ["audio"]}
        registry.add("task", task)
        for item in (task, dict(task, inputs=["text"]), dict(task, version="2")):
            with self.assertRaises(ValueError):
                registry.add("task", item)
        with self.assertRaises(ValueError):
            registry.resolve("task", "foo", version="2")
        with self.assertRaises(ValueError):
            registry.add("model", {"id": "../outside", "version": "1"})
        self.write("configs/models/acme.yaml", {"id": "acme", "provider": "missing",
                                               "capabilities": {"audio_input": True}, "revision": "1"})
        with self.assertRaisesRegex(ValueError, "Unknown provider"):
            discover(self.root)

    def test_data_only_parser(self):
        f = self.root / "bad.json"
        for invalid in ('{"id":"one","id":"two"}', '{"x":NaN}', '["not a mapping"]'):
            f.write_text(invalid)
            with self.assertRaises(ValueError):
                read(f)

    def test_requests_exclude_answers_and_hidden_state(self):
        seen = []

        class Recorder:
            def generate(self, request):
                seen.append(request)
                return Response(text="ok")

        for task, name, case in [("asr", "silence", {"silence": True}), ("text", "greeting", {"text": "Hello"})]:
            data = self.write("data.jsonl", dict(case, id="case", expected="hidden", future="private"))
            spec = discover(self.root).resolve("benchmark", name, task)
            result = exact_text.evaluate(spec, data, provider=Recorder())
            self.assertEqual(result["overall"]["valid"], 1)
            self.assertFalse(result["eligible_for_leaderboard"])
        self.assertEqual(seen[0].audio_wav[:4], b"RIFF")
        self.assertIsNone(seen[1].audio_wav)
        self.assertEqual(seen[1].prompt, "Hello")
        row = json.loads((ROOT / "examples/speech-fc/manifest.jsonl").read_text().splitlines()[0])
        (self.root / "one.wav").write_bytes(silence(16000))
        seen.append(speech_fc.read_case(row).request(self.root))
        self.assertNotIn("Tokyo", repr(seen[2]))
        for req in seen:
            self.assertNotIn("hidden", repr(req))
            self.assertNotIn("private", repr(req))
            self.assertFalse(hasattr(req, "expected"))

    def test_rows_and_historical_cases(self):
        ids = legacy_ids()
        directory = ROOT / "results/s2s/snapshots" / ids["snapshot"]
        with (directory / "metrics.csv").open(encoding="utf-8-sig") as stream:
            rows = {str(i): r for i, r in enumerate(csv.DictReader(stream), 1)}
        self.assertEqual(set(rows), set(ids["rows"]))
        self.assertEqual(len(set(ids["rows"].values())), 203)
        self.assertEqual(len(ids["models"]), 10)
        self.assertEqual(list(ids["models"]), list(rows["1"])[-10:])
        self.assertEqual(ids["benchmarks"], {r["name"]: r["id"] for r in catalog()})
        cases = {case["benchmark_id"]: case for case in examples()}
        calls = cases["speech-fc"]["runs"][0]
        self.assertEqual(calls["adjustments"]["shorter_pauses"], 313)
        self.assertAlmostEqual(cases["speech-fc"]["results"][0]["value"], 1197 / 1914 * 100)
        self.assertEqual([r["role"] for r in cases["bba"]["results"]], ["primary", "other"])
        self.assertEqual([r["meetings"] for r in cases["multi-talk-bench"]["runs"]], [20, 84])
        fdb = cases["fdb-v1"]
        self.assertEqual(fdb["results"][0]["eligibility"], "provisional")
        raw = [rows[str(m["legacy_row"])] for run in fdb["runs"] for m in run["metrics"]]
        self.assertEqual([r["Subset"] for r in raw], ["Candor Pause", "Smooth Turn-Taking",
                                                      "Synthetic User Interruption"])
        # This synthetic mixed-setting contract is independent of the ranked profile.
        values = [metric[key] for run in fdb["runs"] for metric in run["metrics"]
                  for key in ("pause", "turn", "interruption") if key in metric]
        actual = [float(r["gpt-realtime-2 (high)"]) for r in raw]
        self.assertAlmostEqual(100 * (1 - actual[0] + sum(actual[1:])) / 3, 90.45383411580595)
        self.assertAlmostEqual(100 * (1 - values[0] + sum(values[1:])) / 3, fdb["results"][0]["value"])
        fdb["results"][0]["components"][1]["scope"] = ["pause"]
        with self.assertRaisesRegex(ValueError, "scope"):
            validate_record(fdb)
        cases["bba"]["results"][1]["role"] = "primary"
        with self.assertRaisesRegex(ValueError, "primary"):
            validate_record(cases["bba"])
