"""Offline integration and failure boundaries for the checkpointed diagnostic."""
from contextlib import redirect_stdout, redirect_stderr
from io import StringIO
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from gigacompass import runstore, workflow
from gigacompass.__main__ import main
from gigacompass.auxiliary import Pipeline, recipe
from gigacompass.benchmarks.speech_fc import lines
from gigacompass.provider import Response
from gigacompass.profiles import service_ids
from gigacompass.qwen_live import MODEL

SEED = "seeduplex"


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.runs = self.root / "runs"
        for item in (patch.dict(os.environ, {}, clear=True),
                     patch("socket.getaddrinfo", side_effect=AssertionError("No DNS")),
                     patch("socket.socket.connect", side_effect=AssertionError("No network"))):
            item.start()
            self.addCleanup(item.stop)

    def cli(self, *args, expected=0):
        output = StringIO()
        with redirect_stdout(output), redirect_stderr(StringIO()):
            rc = main([*args, "--runs-root", str(self.runs)])
        self.assertEqual(rc, expected, output.getvalue())
        return output.getvalue()

    def start(self, name="initial", *extra, action="evaluate", model=MODEL, expected=0):
        return json.loads(self.cli(action, "--simulate", "--run", name, "--model", model,
                                   "--example", "--benchmark", "fdb-v3", "--data-root",
                                   str(self.root / "data"), *extra, expected=expected))

    def folder(self, name="initial"):
        return workflow.find_run(self.runs, name)

    def test_all_models_to_report(self):
        for index, model in enumerate(service_ids()):
            with self.subTest(model=model):
                name = f"run{index}"
                report = self.start(name, model=model)
                self.assertEqual(report["model"], model)
                self.assertFalse(report["eligible_for_leaderboard"])
                counts = report["overall"]
                self.assertEqual((counts["valid"], counts["zero"], counts["attempts"]), (2, 1, 2))
                self.assertEqual(counts["accuracy"], .5)
                self.assertIn("Verified", self.cli("verify", "--run", name))
                self.assertIn("0.5", self.cli("report", "--run", name))
                path = self.folder(name)
                self.assertEqual(len(list((path / "audio").glob("*.wav"))), 2)
                trace = runstore.read(path / "events/00000000-0001.json")
                self.assertEqual(trace["transport"]["mock_replies"], 1)
                self.assertEqual(trace["events"][-1]["kind"], "complete")
                self.assertNotIn("expected_tool_calls", (path / "predictions.jsonl").read_text())

    def test_rejudge_is_immutable_and_versioned(self):
        initial = self.start("parent", "--delegate", model=SEED)
        folder = self.folder("parent")
        before = runstore.read(folder / "run.json")
        for name, args, expected, hits in [
                ("same", [], .5, 2), ("second", ["--judge-version", "v2"], .5, 0),
                ("relaxed", ["--rubric", "names"], 1., 0)]:
            child = json.loads(self.cli("score", "--run", "parent", "--save", name, *args))
            self.assertEqual(child["overall"]["accuracy"], expected)
            self.assertEqual(child["parent"]["identity"], before["identity"])
            result = self.folder(name)
            self.assertEqual((folder / "predictions.jsonl").read_bytes(),
                             (result / "predictions.jsonl").read_bytes())
            judgments = list(lines(result / "judgments.jsonl"))
            self.assertEqual(len(judgments), 6)
            self.assertEqual(sum(e["cached"] for e in judgments), 4+hits)
            runstore.check(result)
        self.assertEqual(initial["overall"]["correct"], 1)
        self.assertEqual(runstore.read(folder / "run.json"), before)
        runstore.check(folder)
        with self.assertRaises(SystemExit):
            self.cli("score", "--run", "parent", "--save", "parent")

    def test_infer_without_grading(self):
        report = self.start("only", "--limit", "1", action="infer")
        self.assertEqual(report["status"], "inferred")
        self.assertIsNone(report["overall"]["accuracy"])
        self.assertFalse((self.folder("only") / "judgments.jsonl").read_text())
        result = json.loads(self.cli("score", "--run", "only", "--save", "scored"))
        self.assertEqual(result["overall"]["accuracy"], 1)

    def test_kill_mid_request_and_resume(self):
        original = workflow.collect
        called = []

        def interrupt(folder, sample, index, number, config, generate):
            def fake(model, request):
                called.append(request.sample_id)
                if index == 1:
                    raise KeyboardInterrupt
                return Response(), {}
            return original(folder, sample, index, number, config, fake)

        with patch.object(workflow, "collect", interrupt), self.assertRaises(KeyboardInterrupt):
            self.start()
        folder = self.folder()
        with runstore.writer(folder), self.assertRaisesRegex(ValueError, "active"):
            workflow.resume(folder)
        result = json.loads(self.cli("resume", "--run", "initial"))
        self.assertEqual(called, ["tokyo", "paris"])
        self.assertEqual(result["overall"]["attempts"], 3)
        self.assertEqual(result["overall"]["valid"], 2)
        self.assertEqual(result["overall"]["zero"], 2)
        self.assertEqual([p["number"] for p in lines(folder/"predictions.jsonl")], [1, 2])
        self.assertEqual(list(lines(folder/"failures.jsonl"))[0]["reason"], "interrupted")
        self.assertEqual(workflow.resume(folder), result)

    def test_exhausted_transport_and_no_retry_on_wrong(self):
        original = workflow.collect

        def fail(folder, sample, index, number, config, generate):
            def fake(model, request):
                if not index:
                    raise TimeoutError("never expose diagnostics")
                return Response(), {}
            return original(folder, sample, index, number, config, fake)

        with patch.object(workflow, "collect", fail):
            report = self.start(expected=1)
        self.assertEqual(report["status"], "incomplete")
        counts = report["overall"]
        self.assertEqual((counts["attempts"], counts["zero"], counts["errors"]), (3, 1, 1))
        self.assertIsNone(counts["accuracy"])
        self.assertNotIn("never expose", (self.folder() / "failures.jsonl").read_text())
        self.assertEqual(json.loads(self.cli("resume", "--run", "initial", expected=1)), report)

    def test_malformed_judgment_is_not_an_answer(self):
        with patch("gigacompass.auxiliary.compare", return_value='{"score":true,"reason":"x"}'):
            report = self.start(expected=1)
        self.assertEqual(report["overall"]["breakdown"], {"parse_error": 2})
        self.assertIsNone(report["overall"]["accuracy"])
        result = json.loads(self.cli("score", "--run", "initial", "--save", "fixed",
                                     "--judge-version", "v2"))
        self.assertEqual(result["overall"]["accuracy"], .5)

    def test_interrupted_judging_reuses_successful_checkpoints(self):
        from gigacompass.auxiliary import compare
        calls = []

        def interrupted(data, stage):
            calls.append(data["expected"])
            if len(calls) == 2:
                raise KeyboardInterrupt
            return compare(data, stage)

        with patch("gigacompass.auxiliary.compare", interrupted):
            with self.assertRaises(KeyboardInterrupt):
                self.start()
            report = json.loads(self.cli("resume", "--run", "initial"))
        self.assertEqual(len(calls), 3)
        self.assertEqual(calls[1], calls[2])
        self.assertEqual(report["overall"]["attempts"], 2)
        self.assertEqual(report["overall"]["correct"], 1)

    def test_silence_refusal_and_injected_judge(self):
        original = workflow.collect

        def produce(folder, sample, index, number, config, generate):
            def fake(model, request):
                return Response(refused=bool(index)), {}
            return original(folder, sample, index, number, config, fake)

        with patch.object(workflow, "collect", produce):
            result = self.start()
        self.assertEqual(result["overall"]["responses"], {"silence": 1, "refusal": 1})
        self.assertEqual(result["overall"]["zero"], 2)
        config = recipe()
        config[-1].update(model="example-refusal", parser="example-v1")
        pipeline = Pipeline(config, clients={"example-refusal": lambda data, s: data["response_kind"]},
                            parsers={"example-v1": lambda raw, p: dict(score=int(raw == "refusal"), reason=raw)})
        changed = workflow.score(self.folder(), "custom", pipeline=pipeline)
        self.assertEqual(changed["overall"]["correct"], 1)
        self.assertEqual(changed["overall"]["valid"], 2)

    def test_reject_changed_artifacts_and_traversal(self):
        self.start()
        folder = self.folder()
        for name in ("config.yaml", "samples.jsonl", "predictions.jsonl", "inputs/0.wav",
                     "events/00000000-0001.json", "audio/00000001-0001.wav",
                     "checkpoints/00000001-0001-end.json"):
            path = folder / name
            data = path.read_bytes()
            path.write_bytes(data+b"x")
            with self.assertRaises(ValueError):
                workflow.resume(folder)
            path.write_bytes(data)
        runstore.check(folder)
        with self.assertRaises(SystemExit):
            self.start("../outside")
        with self.assertRaises(SystemExit):
            self.start("bad", "--delegate")
        with self.assertRaises(SystemExit):
            self.cli("infer", "--run", "bad", "--model", MODEL, "--benchmark", "fdb-v3")

    def test_injected_stages_do_not_see_reference_until_judge(self):
        config = recipe(delegate=True)
        touched = []

        def transcribe(inputs, stage):
            self.assertEqual(inputs["audio"], b"abc")
            self.assertNotIn("expected", inputs)
            touched.append(stage.name)
            return '{"text":"time"}'

        def delegate(inputs, stage):
            self.assertEqual(inputs["text"], "time")
            self.assertNotIn("expected", inputs)
            touched.append(stage.name)
            return '{"calls":[]}'

        def judge(inputs, stage):
            self.assertEqual(inputs["expected"], [])
            touched.append(stage.name)
            raise ConnectionError("hidden")

        services = {"fixture-transcript": transcribe, "fixture-delegate": delegate, "local-exact": judge}
        cache = {}
        data = dict(text="", calls=[], audio_sha256="audio")
        for _ in range(2):
            last = Pipeline(config, clients=services).assess(data, [], cache, b"abc")[-1]
            self.assertEqual(last["status"], "service_error")
        self.assertEqual(touched, ["asr", "delegate", "judge", "judge"])
        config[0]["version"] = "changed"
        Pipeline(config, clients=services).assess(data, [], cache, b"abc")
        self.assertEqual(touched.count("asr"), 2)
