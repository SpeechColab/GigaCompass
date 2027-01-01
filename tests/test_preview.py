"""First-use CLI contracts. No local credentials, sockets or provider clients."""
from contextlib import redirect_stderr, redirect_stdout
import io
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from gigacompass.profiles import service_ids
from gigacompass import fdb_run, run_judge
from gigacompass.__main__ import main
from gigacompass.benchmarks.measurements import QA
from gigacompass.manifests import discover
from gigacompass.runner import RUNNERS, describe


class Preview(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        for guard in (patch.dict(os.environ, {}, clear=True),
                      patch("socket.socket.connect", side_effect=AssertionError("Network")),
                      patch("socket.getaddrinfo", side_effect=AssertionError("DNS")),
                      patch("gigacompass.fdb_run.adapter", side_effect=AssertionError("Client")),
                      patch("gigacompass.batch_run.adapter", side_effect=AssertionError("Client"))):
            guard.start()
            self.addCleanup(guard.stop)

    def cli(self, *args, status=0):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = main(list(map(str, args)))
        self.assertEqual(code, status, out.getvalue() + err.getvalue())
        self.assertNotIn("private-fixture", out.getvalue() + err.getvalue())
        return json.loads(out.getvalue())

    def test_inspect_matrix(self):
        registry = discover()
        entries = list(registry.entries("benchmark", "s2s"))
        self.assertEqual({s["id"] for s in entries}, set(RUNNERS))
        for spec in entries:
            name = spec["id"]
            for model in service_ids(registry):
                info = describe(registry, spec, model)
                runner = info["runner"]
                self.assertTrue(runner["supported"])
                self.assertEqual(runner["selected_model"], model)
                self.assertIn("template " + name, info["next_step"])
                self.assertEqual(info["historical"]["verified_run"], "unverified")
                self.assertEqual(info["live_defaults"]["asr"], "whisper-1" if name in QA else None)
                self.assertEqual("OPENAI_API_KEY" in runner["required_env"],
                                 registry.resolve("model", model)["provider"].startswith("openai-") or name not in run_judge.RULES)
        legacy = self.cli("inspect", "fdb-v3", "--legacy")
        self.assertEqual(legacy, registry.resolve("benchmark", "fdb-v3", "s2s")["legacy"])
        info = self.cli("inspect", "fdb-v3", "--model", "gpt-live-1")
        self.assertEqual(info["runner"]["inference"]["backend"], "gpt-6.1-sol")
        self.assertEqual(info["live_defaults"]["judge"], "gpt-4o")
        self.assertEqual(info["historical"]["data_revision"], "unknown")
        self.assertFalse(self.cli("inspect", "fdb-v3", "--model", "offline")["runner"]["supported"])
        self.assertFalse(self.cli("inspect", "silence", "--task", "asr")["one_command"])

    def test_empty_registered_results(self):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            self.assertEqual(main(["--plugin-root", str(self.root), "list", "results"]), 0)
        self.assertEqual(out.getvalue(), "")
        self.assertIn("No registered results", err.getvalue())
        self.assertIn("results/s2s/README.md", err.getvalue())
        self.assertIn("runs/pending/", err.getvalue())

    def example(self):
        folder = self.root / "input"
        fdb_run.example(folder)
        return ["run", "fdb-v3", "--data", folder, "--runs-root", self.root / "runs",
                "--model", "qwen-audio-3.1-live", "--run-id", "example", "--limit", "1", "--dry-run"]

    def test_live_plan_no_calls_or_secret_values(self):
        args = [*self.example(), "--live", "--judge-model", "gpt-4o-mini-2024-07-18"]
        blocked = self.cli(*args, status=1)
        self.assertIn("Template is offline only", str(blocked["errors"]))
        self.assertEqual(blocked["missing_env"], ["BAILIAN_WORKSPACE_ID", "DASHSCOPE_API_KEY", "OPENAI_API_KEY"])
        path = self.root / "input/manifest.jsonl"
        cases = [json.loads(line) for line in path.read_text().splitlines()]
        cases[0]["metadata"] = {}
        path.write_text("".join(json.dumps(row) + "\n" for row in cases))
        env = self.root / "fixture.env"
        env.write_text("DASHSCOPE_API_KEY=private-fixture\nBAILIAN_WORKSPACE_ID=demo\nOPENAI_API_KEY=****\n")
        args.extend(["--env-file", env])
        self.assertEqual(self.cli(*args, status=1)["missing_env"], ["OPENAI_API_KEY"])
        self.assertFalse(os.environ)
        os.environ["OPENAI_API_KEY"] = "private-fixture"
        with patch("gigacompass.preview.find_spec", return_value=None):
            self.assertIn("aiohttp", str(self.cli(*args, status=1)["errors"]))
        with patch("gigacompass.preview.find_spec", return_value=object()):
            result = self.cli(*args)
        self.assertTrue(result["ready"])
        self.assertTrue(result["may_incur_charges"])
        self.assertEqual(result["scoring"]["judge"], "gpt-4o-mini-2024-07-18")
        self.assertEqual((result["selected"], result["available"]), (1, 2))
        self.assertFalse((self.root / "runs").exists())
        self.assertNotIn("DASHSCOPE_API_KEY", os.environ)
        os.environ["BAILIAN_WORKSPACE_ID"] = "private-fixture.invalid"
        self.assertIn("Invalid BAILIAN_WORKSPACE_ID", str(self.cli(*args, status=1)["errors"]))

    def test_simulation_checks_inputs_and_resume(self):
        args = [*self.example(), "--simulate"]
        plan = self.cli(*args)
        self.assertFalse(plan["may_incur_charges"])
        self.assertEqual(plan["required_env"], [])
        self.assertFalse((self.root / "runs").exists())
        with redirect_stdout(io.StringIO()):
            self.assertEqual(main([str(a) for a in args if a != "--dry-run"]), 0)
        self.assertIn("Output exists", str(self.cli(*args, status=1)["errors"]))
        args[args.index("--run-id")] = "--resume"
        self.assertTrue(self.cli(*args)["ready"])
        args[args.index("--limit") + 1] = "2"
        with self.assertRaises(SystemExit):
            self.cli(*args)
        (self.root / "input/manifest.jsonl").write_text("{}\n")
        with self.assertRaises(SystemExit):
            self.cli(*args)
