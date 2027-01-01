from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from gigacompass.audio import convert_wav
from gigacompass.collection import fixture, inputs, run
from gigacompass.episodes import drive, program, render
from gigacompass.provider import Response


class EpisodeTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def sample(self, name):
        folder = self.root / name
        fixture(name, folder)
        rows, paths = inputs(name, folder / "manifest.jsonl", 1)
        return rows[0], [p.read_bytes() for p in paths[0]]

    def test_history_is_local_and_cannot_read_rubrics(self):
        row, audio = self.sample("audio-mc")
        row["rubrics"] = ["secret reference"]
        row["turns"][0]["assistant_history"] = "secret history"
        seen = []

        def reply(request):
            seen.append(request)
            return Response(text="new reply"), {}

        for _ in range(2):
            drive({}, "audio-mc", row, audio, reply)
        self.assertEqual([len(r.history) for r in seen], [0, 1, 0, 1])
        self.assertIn("new reply", seen[1].prompt)
        self.assertNotIn("secret", str(seen))

    def test_humdial_preserves_missing_control(self):
        row, audio = self.sample("humdial-fdbench")
        def respond(request):
            self.assertFalse(request.history)
            return Response(text="ok"), {}
        self.assertEqual(len(drive({}, "humdial-fdbench", row, audio, respond)), 2)
        row["fields"]["audio_roles"].pop()
        row["media"].pop()
        self.assertEqual(len(drive({}, "humdial-fdbench", row, audio[:1], respond)), 1)

    def test_pcm_mix_and_preamble(self):
        row, audio = self.sample("duplex-mpe")
        _, steps = program("duplex-mpe", row)
        data, spans = render(steps[0], audio)
        self.assertEqual([s["first_sample"] for s in spans], [0, 1600, 2400])
        self.assertEqual(len(convert_wav(data).pcm), 2 * 4000)
        self.assertEqual(convert_wav(data).pcm[:3200], convert_wav(audio[0]).pcm)
        row["fields"]["turns"][1]["audio_index"] = 1
        with self.assertRaises(ValueError):
            program("duplex-mpe", row)

    def test_ledger_order_and_same_history(self):
        row, audio = self.sample("duplex-ledger")
        trace = drive({}, "duplex-ledger", row, audio, lambda r: (Response(text="ok"), {}))
        self.assertEqual([x["start_ms"] for x, _, _ in trace], [0, 170, 270])
        self.assertEqual(trace[-1][0]["history_size"], 2)
        for mutation in (dict(same_session=False), dict(action="reset")):
            invalid = deepcopy(row)
            invalid["fields"]["stages"][-1].update(mutation)
            with self.assertRaises(ValueError):
                program("duplex-ledger", invalid)

    def test_synthetic_live_rejected_before_loading_adapter(self):
        folder = self.root / "audio-mc"
        fixture("audio-mc", folder)
        with patch("gigacompass.collection.adapter", side_effect=AssertionError):
            with self.assertRaisesRegex(ValueError, "Generated cases"):
                run("audio-mc", folder / "manifest.jsonl", self.root, "qwen-audio-3.1-live", 1, simulated=False)
