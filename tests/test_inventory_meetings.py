import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from gigacompass.assessment import assess
from gigacompass.collection import fixture, grade, run
from gigacompass.datasets import encode
from gigacompass.inventory import audit
from gigacompass.meetings import collect
from gigacompass.provider import Response
from gigacompass.qwen_live import LiveError
from gigacompass.trials import runners


class InventoryTest(unittest.TestCase):
    def test_speech_parallel_multiplicity(self):
        rows, _ = runners()["speech-fc"].example("speech-fc")
        row, = rows
        row["groups"]["category"] = "SpeechFC_BFCL_Parallel"
        row["target"]["calls"] *= 2
        report = audit("speech-fc", rows)
        self.assertEqual(report["expected_calls"], {"2": 1})
        self.assertEqual(report["repeated_tool_rows"], 1)
        self.assertFalse(report["matches_counts"])
        with self.assertRaises(ValueError):
            audit("speech-fc", rows * 2)

    def test_voicebench_qa5_and_separate_extras(self):
        rows, grades = runners()["voicebench"].example("voicebench")
        missing = audit("voicebench", rows[1:])
        self.assertEqual(missing["missing_qa5"], ["alpacaeval_full"])
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            fixture("voicebench", folder / "input")
            data = folder / "input/manifest.jsonl"
            dest = folder / "replies"
            run("voicebench", data, dest, "qwen-audio-3.1-live", len(rows), simulated=True, rehearse=True)
            labels = {x.pop("id"): x for x in grades}
            result = assess(data, dest, folder / "review", judge=lambda name, row, *_: labels[row["id"]],
                            judge_spec=dict(model="local", version="1", rubric="example"),
                            transcribe=lambda wav: "reply", asr_spec=dict(model="test", version="1"))
            self.assertAlmostEqual(result["assessment"]["qa5_percent"], 92)
            self.assertFalse(result["assessment"]["inventory"]["matches_counts"])
            self.assertEqual(result["metrics"]["ifeval"], .8)


class MeetingTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.name = "multi-talk-bench"
        fixture(self.name, self.root / "demo")
        self.data = self.root / "demo/manifest.jsonl"
        self.row = json.loads(self.data.read_text().splitlines()[0])
        self.row["fields"].update(segment_ends_ms=[40, 80], carry_transcript=True)

    def test_all_samples_in_order_and_offline_regrade(self):
        for carry in (True, False):
            self.row["fields"]["carry_transcript"] = carry
            self.data.write_text(encode(self.row))
            out = self.root / str(carry)
            obs, = run(self.name, self.data, out, "qwen-audio-3.1-live", 1, simulated=True, rehearse=True)
            tracks = obs["tracks"]
            self.assertEqual([t["first_sample"] for t in tracks], [0, 640, 1280])
            self.assertEqual(tracks[-1]["end_sample"], 1600)
            self.assertEqual(tracks[0]["prompt_sha256"] != tracks[1]["prompt_sha256"], carry)
            labels = out / "labels.jsonl"
            labels.write_text(encode(dict(id=obs["id"], observation_sha256=obs["observation_sha256"],
                                          judge=dict(model="mock", version="1", rubric="test"),
                                          score=50, silent=False, role_retry=False)))
            result = grade(self.data, out, labels)
            self.assertEqual(result["metrics"]["groups"], {"history" if carry else "segmented": 50})

    def test_missing_transcript_stops_before_next_session(self):
        data = (self.data.parent / "silent.wav").read_bytes()
        stream = collect(self.row, "public", data, lambda req: (Response(), {}))
        next(stream)
        with self.assertRaises(LiveError):
            next(stream)

    def test_boundaries_checked_before_inference(self):
        self.row.pop("synthetic")
        for cuts in ([100], [], [50, 50], [90, 20]):
            self.row["fields"]["segment_ends_ms"] = cuts
            self.data.write_text(encode(self.row))
            with patch("gigacompass.collection.adapter", side_effect=AssertionError), self.assertRaises(ValueError):
                run(self.name, self.data, self.root / "out", "qwen-audio-3.1-live", 1, simulated=False)
