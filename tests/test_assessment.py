from contextlib import redirect_stdout
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from gigacompass.__main__ import main
from gigacompass.assessment import assess
from gigacompass.collection import QA, fixture, run
from gigacompass.trials import runners
from gigacompass.datasets import encode
from gigacompass.manifests import discover
from gigacompass.submissions import export

SPEC = dict(model="mock", version="1", rubric="fixture")
ASR = dict(model="local", version="2")


class AssessmentTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.out = self.root / "assessed"

    def collect(self, name, limit=1):
        path = self.root / name
        fixture(name, path)
        data = path / "manifest.jsonl"
        output = self.root / (name + "-run")
        run(name, data, output, "qwen-audio-3.1-live", limit, simulated=True)
        return data, output

    def test_fdb_incomplete_semantics(self):
        data, out = self.collect("fdb-v3", 2)

        def judge(name, row, text, calls):
            if row["id"] == "wrong":
                raise TimeoutError("private details")
            calls.clear()
            return True

        report = assess(data, out, self.out, judge=judge, judge_spec=SPEC)
        self.assertEqual(report["assessment"]["judged"], 1)
        self.assertIsNone(report["metrics"]["semantic_pass_at_1"])
        self.assertIn("judge_error", encode(report))
        self.assertNotIn("private details", encode(report))
        self.assertTrue(report["predictions"][0]["calls"])
        with self.assertRaises(ValueError):
            assess(data, out, self.out, judge=judge, judge_spec=SPEC)

    def test_qa_asr_separation(self):
        data, out = self.collect("bba")
        seen = []

        def asr(audio):
            seen.append(audio[:4])
            return "sample transcript"

        def judge(name, row, text, calls):
            seen.append(text)
            return dict(correct=False)

        report = assess(data, out, self.out, judge=judge, judge_spec=SPEC, transcribe=asr, asr_spec=ASR)
        self.assertEqual(seen, [b"RIFF", "sample transcript"])
        self.assertTrue(report["assessment"]["complete"])
        self.assertEqual(report["metrics"]["mean"], 0)
        self.assertNotIn("sample transcript", encode(report))
        self.assertTrue(report["simulated"])

    def test_invalid_judgment_withheld(self):
        data, out = self.collect("bba")
        for i, result in enumerate((dict(correct=1), dict(calls=[]), dict(correct=False, extra=True))):
            report = assess(data, out, self.root / str(i), judge=lambda *args: result,
                            judge_spec=SPEC, transcribe=lambda wav: "x", asr_spec=ASR)
            self.assertEqual(report["coverage"]["missing"], 1)
            self.assertEqual(report["assessment"]["cases"][0]["status"], "invalid_judgment")

    def test_replay_preserves_origin_and_collection(self):
        data, out = self.collect("fdb-v3")
        report = assess(data, out, self.out, judge=lambda *args: False, judge_spec=SPEC)
        replay = self.root / "second.json"
        with redirect_stdout(io.StringIO()):
            self.assertEqual(main(["trial", "fdb-v3", "--data", str(data), "--predictions",
                                   str(self.out / "report.json"), "--output", str(replay)]), 0)
        again = json.loads(replay.read_text())
        self.assertTrue(again["simulated"])
        self.assertEqual(again["collection"], report["collection"])
        self.assertEqual(again["observations_sha256"], report["observations_sha256"])
        self.assertEqual(export(again, discover(), "qwen-audio-3.1-live", report["collection"])["origin"], "simulation")
        again["simulated"] = False
        with self.assertRaises(ValueError):
            export(again, discover(), "qwen-audio-3.1-live", report["collection"])

    def test_each_single_turn_qa_contract(self):
        for name in QA:
            data, out = self.collect(name)
            label = runners()[name].example(name)[1][0].copy()
            del label["id"]
            report = assess(data, out, self.root / (name + "-review"), judge=lambda *args: label,
                            judge_spec=SPEC, transcribe=lambda wav: "fixture", asr_spec=ASR)
            self.assertEqual(report["coverage"]["valid"], 1, name)

    def test_empty_asr_skips_judge(self):
        data, out = self.collect("bba")
        report = assess(data, out, self.out, judge=lambda *args: self.fail(), judge_spec=SPEC,
                        transcribe=lambda wav: " ", asr_spec=ASR)
        self.assertEqual(report["assessment"]["cases"][0]["status"], "empty_transcript")
        self.assertIsNone(report["metrics"]["mean"])
