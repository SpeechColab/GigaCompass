from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from gigacompass.profiles import service_ids
from gigacompass import timeline
from gigacompass.collection import fixture, inputs, run, grade
from gigacompass.datasets import encode
from gigacompass.provider import Response
from gigacompass.simulation import Rehearsal
from gigacompass.manifests import discover


class PlaybackTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def example(self, name):
        folder = self.root / name
        fixture(name, folder)
        data = folder / "manifest.jsonl"
        (row,), (paths,) = inputs(name, data, 1)
        return data, row, [p.read_bytes() for p in paths]

    def test_one_session_with_disjoint_outputs(self):
        data, _, _ = self.example("audio-mc")
        for model in service_ids():
            out = self.root / model
            obs, = run("audio-mc", data, out, model, 1, simulated=True, rehearse=True)
            a, b = obs["tracks"]
            self.assertEqual((a["transcript"], b["transcript"]), ("Recording 1", "Recording 2"))
            self.assertEqual(a["trace"]["sent_pcm_sha256"], b["trace"]["sent_pcm_sha256"])
            self.assertEqual(a["end_ms"], b["start_ms"])
            self.assertEqual(len([e for e in a["trace"]["events"] if e["kind"] == "connected"]), 1)
            self.assertEqual(grade(data, out)["coverage"]["missing"], 1)

    def test_live_path_is_routed_to_session_method(self):
        data, row, _ = self.example("audio-mc")
        row.pop("synthetic")
        data.write_text(encode(row))
        model = "qwen-audio-3.1-live"
        fake = Rehearsal(discover().resolve("model", model))
        with patch("gigacompass.collection.adapter", return_value=fake), \
                patch("gigacompass.collection.simulate", side_effect=AssertionError):
            out = self.root / "recorded"
            item, = run("audio-mc", data, out, model, 1, simulated=False)
            self.assertEqual(len(item["tracks"]), 2)
            self.assertEqual(grade(data, out)["collection"]["execution"], timeline.PROTOCOL)

    def test_ledger_waits_for_audio_then_interrupts_and_returns_to_memory(self):
        name = "duplex-ledger"
        data, row, audio = self.example(name)
        row["fields"]["stages"][1] = dict(stage_id="s", action="wait_for_assistant_state",
                                          target_state="speaking", timeout_ms=2000, min_active_speech_ms=160)
        row["fields"]["stages"].insert(3, dict(stage_id="q", action="wait_for_assistant_silence", timeout_ms=2500))
        data.write_text(encode(row))
        obs, = run(name, data, self.root / "logs", "moss-live", 1, simulated=True, rehearse=True)
        first, second, third = obs["tracks"]
        self.assertTrue(160 <= second["start_ms"] < 1000)
        self.assertGreater(third["start_ms"] - second["start_ms"], 1000)
        self.assertEqual(third["variant"], "memory_qa")
        self.assertTrue(all(e["satisfied"] for e in first["trace"]["events"] if e["kind"] == "wait"))
        row["fields"]["stages"][1]["min_active_speech_ms"] = 2100
        with self.assertRaises(ValueError):
            timeline.validate(name, row)

    def test_timeout_keeps_failure_and_stops(self):
        data, row, _ = self.example("audio-mc")
        out = self.root / "timeout"
        with patch("gigacompass.simulation.Service.audio_chunk", return_value=bytes(96)), \
                patch("gigacompass.simulation.Service.scripted", return_value=None):
            obs, = run("audio-mc", data, out, "qwen-audio-3.1-live", 2, simulated=True, rehearse=True)
        self.assertEqual(obs["error"], "LiveError")
        self.assertEqual(grade(data, out)["coverage"]["missing"], 1)

    def test_two_humdial_tracks_use_distinct_calls(self):
        _, row, audio = self.example("humdial-fdbench")
        calls = []

        class Recorder:
            evidence = {}

            def generate(self, request):
                calls.append(request)
                return Response(text="answer")

        outputs = list(timeline.collect("humdial-fdbench", row, audio, Recorder()))
        self.assertEqual([meta["variant"] for meta, _, _ in outputs], ["interaction", "clean"])
        self.assertNotEqual(calls[0].audio_wav, calls[1].audio_wav)
        self.assertTrue(all(not r.history for r in calls))
