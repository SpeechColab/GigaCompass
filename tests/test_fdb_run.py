"""End-to-end runner checks. Never send requests or load a personal key."""
from contextlib import redirect_stderr, redirect_stdout
import io
import json
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock, patch

from gigacompass import fdb_run
from gigacompass.fdb_submission import export_run
from gigacompass.manifests import discover
from gigacompass.__main__ import main
from gigacompass.benchmarks import fdb_judge
from gigacompass.datasets import encode, read
from gigacompass.provider import Response
from gigacompass.qwen_live import LiveError
from gigacompass.standard_input import validate


def lines(file):
    return [json.loads(line) for line in file.read_text().splitlines()]


class FDBRun(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.data = self.root / "data"
        self.file = self.data / "manifest.jsonl"
        self.runs = self.root / "runs"
        self.model = "gpt-live-1"
        self.out = self.runs / "s2s/fdb-v3" / self.model / "test"
        self.args = ["run", "fdb-v3", "--model", self.model, "--data", str(self.data),
                     "--runs-root", str(self.runs), "--all"]
        fdb_run.example(self.data)
        self.rows = lines(self.file)

    def cli(self, *args):
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            return main(list(args))

    def rewrite(self):
        self.file.write_text("".join(encode(row) + "\n" for row in self.rows))

    def test_input(self):
        self.assertEqual(self.cli("validate-data", "fdb-v3", "--data", str(self.file)), 0)
        before = self.file.read_bytes()
        rows, paths = validate(self.file, fdb_run.check_case)
        self.assertEqual(len(rows[0]["media"][0]["sha256"]), 64)
        self.assertEqual(paths[0][0].name, "one.wav")
        self.assertEqual(before, self.file.read_bytes())
        for bad in (dict(id="demo-1"), dict(extra=True), dict(groups=[]), dict(fields={}),
                    dict(media=[dict(path="../other.wav")]), dict(media=[dict(path="audio/one.wav", channels=2)]),
                    dict(media=[dict(path="audio/one.wav", sha256="x")]), dict(media=[]),
                    dict(target=dict(expected_tool_calls=[dict(function="missing", args={})]))):
            with self.subTest(bad=bad):
                self.rows[1] = dict(rows[1], **bad)
                self.rewrite()
                with self.assertRaisesRegex(ValueError, "line 2"):
                    validate(self.file, fdb_run.check_case)
        self.file.write_text('{"id":"a","id":"b"}\n')
        with self.assertRaisesRegex(ValueError, "duplicate"):
            validate(self.file, fdb_run.check_case)
        self.file.write_bytes(before)
        paths[0][0].write_bytes(b"not a WAV")
        with self.assertRaisesRegex(ValueError, "line 1"):
            validate(self.file, fdb_run.check_case)

    def test_simulation_and_replay(self):
        with patch("gigacompass.fdb_run.adapter", side_effect=AssertionError), \
                patch.object(fdb_judge, "request", side_effect=AssertionError):
            self.assertEqual(self.cli(*self.args, "--simulate", "--run-id", "test"), 0)
            folder = self.out / "aggregation"
            summary = read(folder / "summary.json")
            self.assertEqual(summary["simulated_pass_at_1"], 0.5)
            self.assertIsNone(summary["semantic_pass_at_1"])
            self.assertFalse(summary["eligible_for_leaderboard"])
            self.assertEqual(summary["coverage"], 1)
            self.assertEqual(len(lines(self.out / "scores.jsonl")), 2)
            self.assertEqual(lines(self.out / "judgments.jsonl")[1]["missing"], ["add_to_cart"])
            self.assertTrue((folder / "report.md").is_file())
            self.assertIn("difficulty,hard", (folder / "subsets.csv").read_text())
            with self.assertRaises(SystemExit):
                self.cli(*self.args, "--simulate", "--run-id", "test")
            self.file.unlink()
            self.assertEqual(self.cli("aggregate", "--run", str(self.out)), 0)
            self.assertEqual(summary, read(folder / "summary.json"))
            (self.out / "audio/000000.wav").write_bytes(b"changed")
            with self.assertRaises(SystemExit):
                self.cli("aggregate", "--run", str(self.out))

    def test_live_guards(self):
        with patch.dict(os.environ, {}, clear=True), patch("gigacompass.fdb_run.adapter") as adapter:
            for options in ([], ["--live"], ["--live", "--simulate"], ["--simulate", "--judge-model", "gpt-4o"]):
                with self.assertRaises(SystemExit):
                    self.cli(*self.args, *options)
            for row in self.rows:
                row["metadata"] = {}
            self.rewrite()
            with self.assertRaises(SystemExit):
                self.cli(*self.args, "--live")
            self.assertFalse(self.runs.exists())
            adapter.assert_not_called()

    def test_live_boundary_and_judge_resume(self):
        for row in self.rows:
            row["metadata"] = {}
        self.rewrite()
        env = self.root / ".env"
        env.write_text("OPENAI_API_KEY=mock-key-only\nUNRELATED=discard\n")
        args = [*self.args, "--live", "--env-file", str(env)]
        client = Mock(evidence={})

        def generate(request):
            self.assertFalse(hasattr(request, "target"))
            self.assertNotIn("UNRELATED", os.environ)
            if request.sample_id == "demo-1":
                return Response(calls=())  # Genuine zero without a paid judgment.
            call = dict(function="search_products", args={"query": "lamp"})
            tool = json.loads(request.on_call("c1", call))
            second = dict(function="add_to_cart", args={"product_id": tool["products"][0]["product_id"]})
            request.on_call("c2", second)
            return Response(calls=(call, second))

        client.generate.side_effect = generate
        good = dict(passed=True, reason="fixture", model="gpt-4o")
        with patch.dict(os.environ, {}, clear=True), patch.dict(sys.modules, {"aiohttp": Mock()}), \
                patch("gigacompass.fdb_run.adapter", return_value=client), \
                patch.object(fdb_judge, "request", side_effect=[good, LiveError("rate_limited"), good]) as judge:
            self.assertEqual(self.cli(*args, "--run-id", "test"), 1)
            self.assertNotIn("OPENAI_API_KEY", os.environ)
            summary = self.out / "aggregation/summary.json"
            partial = read(summary)
            self.assertEqual(partial["statuses"], {"valid": 1, "judge_error": 1})
            self.assertEqual(partial["coverage"], 0.5)
            self.assertIsNone(partial["semantic_pass_at_1"])
            with self.assertRaisesRegex(ValueError, "Incomplete evidence"):
                export_run(self.out, discover())
            self.assertEqual(self.cli("aggregate", "--run", str(self.out)), 1)
            self.assertEqual(read(summary), partial)
            self.assertEqual(self.cli(*args, "--resume", "test"), 0)
            self.assertEqual(self.cli("aggregate", "--run", str(self.out)), 0)
            self.assertEqual(read(summary)["semantic_pass_at_1"], 0.5)
            self.assertEqual(read(summary)["passed"], 1)
            # Exercise the provider-shaped path in a temporary checkout with mock responses only.
            previous = Path.cwd()
            try:
                os.chdir(self.root)
                package = export_run(self.out, discover())
                self.assertEqual(package["origin"], "provider")
                self.assertEqual(package["metrics"]["semantic_pass_at_1"], 0.5)
                ident = package["package_id"]
                dest = Path("runs/exports") / (ident + ".json")
                self.assertEqual(self.cli("export", "--run", str(self.out)), 0)
                self.assertEqual(self.cli("check", str(dest), "--for-pr"), 0)
                self.assertEqual(self.cli("import", str(dest)), 0)
                self.assertEqual(self.cli("prepare-pr", ident), 0)
                candidate = Path("submissions/s2s") / dest.name
                self.assertEqual(read(candidate), package)
                self.assertNotIn("mock-key-only", candidate.read_text())
                self.assertEqual(self.cli("prepare-pr", ident), 0)
                candidate.write_text("{}")
                with self.assertRaises(SystemExit):
                    self.cli("prepare-pr", ident)
                self.assertEqual(candidate.read_text(), "{}")
            finally:
                os.chdir(previous)
            self.assertEqual(client.generate.call_count, 2)
            self.assertEqual(judge.call_count, 3)
            for path in self.out.rglob("*"):
                if path.is_file():
                    self.assertNotIn(b"mock-key-only", path.read_bytes())
            self.rows[1]["fields"]["system_prompt"] += " changed"
            self.rewrite()
            with self.assertRaises(SystemExit):
                self.cli(*args, "--resume", "test")
            self.assertEqual(client.generate.call_count, 2)

    def test_inference_failure(self):
        for row in self.rows:
            row["metadata"] = {}
        self.rewrite()
        client = Mock()
        client.generate.side_effect = LiveError("authentication")
        with patch.dict(os.environ, {"OPENAI_API_KEY": "unused"}), patch.dict(sys.modules, {"aiohttp": Mock()}), \
                patch("gigacompass.fdb_run.adapter", return_value=client):
            self.assertEqual(self.cli(*self.args, "--live", "--run-id", "test"), 1)
        summary = read(self.out / "aggregation/summary.json")
        self.assertEqual(summary["statuses"], {"inference_error": 1, "not_attempted": 1})
        self.assertIsNone(summary["semantic_pass_at_1"])
        self.assertEqual(client.generate.call_count, 1)

    def test_judge_http_contract(self):
        spec = fdb_judge.profile("gpt-4o", False)
        with patch.dict(os.environ, {"OPENAI_API_KEY": "unused"}), \
                patch("http.client.HTTPSConnection") as connect:
            reply = connect.return_value.getresponse.return_value
            reply.status = 200
            for correct in (False, "false"):
                content = encode(dict(correct=correct, explanation="example"))
                reply.read.return_value = encode(dict(id="id", model="gpt-4o", choices=[
                    dict(finish_reason="stop", message=dict(content=content))])).encode()
                if type(correct) is bool:
                    self.assertFalse(fdb_judge.request(spec, {})["passed"])
                else:
                    with self.assertRaises(LiveError):
                        fdb_judge.request(spec, {})
            reply.status = 429
            with self.assertRaisesRegex(LiveError, "rate_limited"):
                fdb_judge.request(spec, {})
            self.assertEqual(connect.call_args.args[0], "api.openai.com")

    def test_dynamic_reference_uses_matched_call_not_position(self):
        expected = self.rows[1]["target"]["expected_tool_calls"] + [
            dict(function="track_order", args={"order_id": "ABC"})]
        actual = [expected[2], expected[0], dict(function="add_to_cart", args={"product_id": "P101"})]
        outputs = [{}, {"status": "success", "products": [{"product_id": "P101"}]}, {}]

        def grade(answer):
            return fdb_judge.assess(expected, actual, fdb_judge.profile("gpt-4o", False),
                                    lambda i, pair: dict(passed=answer if i == 1 else True),
                                    [dict(output=value) for value in outputs])

        result = grade(False)
        self.assertTrue(result["passed"])
        self.assertFalse(result["checks"][1]["original_verdict"]["passed"])
        self.assertEqual(result["checks"][1]["resolved"], {"product_id": "P101"})
        actual[-1]["args"]["product_id"] = "unrelated"
        self.assertFalse(grade(True)["passed"])
        actual[-1]["args"]["product_id"] = "P101"
        actual.reverse()
        self.assertFalse(grade(True)["passed"])

    def test_single_selection_validates_entire_manifest(self):
        self.rows[1]["target"]["expected_tool_calls"][1]["args"]["product_id"] = "$RESULT_2.foo"
        self.rewrite()
        with patch("gigacompass.fdb_run.adapter") as make_client, self.assertRaises(SystemExit):
            self.cli(*self.args[:-1], "--limit", "1", "--live")
        make_client.assert_not_called()
        with self.assertRaisesRegex(ValueError, "line 2: Invalid reference"):
            validate(self.file, fdb_run.check_case)

    def test_published_simulation(self):
        from gigacompass.fdb_report import publish

        public = Path(__file__).resolve().parents[1] / "examples/fdb-v3/output"
        with patch("gigacompass.fdb_run.adapter", side_effect=AssertionError), \
                patch.object(fdb_judge, "request", side_effect=AssertionError):
            self.assertEqual(self.cli(*self.args, "--simulate", "--run-id", "demo"), 0)
        actual = self.out.with_name("demo")
        config = read(public / "config.json")
        self.assertIs(config["simulated"], True)
        self.assertIs(config["eligible_for_leaderboard"], False)
        self.assertEqual(config, read(actual / "config.json"))

        def stable(obj):
            # The local clock changes with every run, including timestamps inside events.
            if isinstance(obj, list):
                return [stable(item) for item in obj]
            if isinstance(obj, dict):
                return {k: stable(v) for k, v in obj.items()
                        if k not in ("elapsed_ms", "first_call_ms", "timing_ms", "provider_ms", "planned_ms")}
            return obj

        for name in ("samples.jsonl", "observations.jsonl", "judgments.jsonl", "scores.jsonl"):
            self.assertEqual(stable(lines(public / name)), stable(lines(actual / name)), name)
        for folder in (public, actual):
            for row in lines(folder / "observations.jsonl"):
                # The handshake shifts the first frame, but not the 20 ms playback schedule.
                times = [e["planned_ms"] for e in row["transport"]["timeline"] if e["kind"] == "sent"]
                for i, timestamp in enumerate(times):
                    self.assertAlmostEqual(timestamp - times[0], 20 * i, delta=0.002)

        # Rebuild the published tables with the original local timings.
        saved = public / "aggregation"
        summary = publish(self.root, config, lines(public / "scores.jsonl"),
                          len(lines(public / "observations.jsonl")))
        self.assertEqual(read(saved / "summary.json"), summary)
        self.assertEqual(stable(summary), stable(read(actual / "aggregation/summary.json")))
        for name in ("report.md", "metrics.csv", "subsets.csv", "exclusions.csv"):
            self.assertEqual((saved / name).read_bytes(), (self.root / "aggregation" / name).read_bytes())
