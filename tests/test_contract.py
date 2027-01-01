"""The provider examples, catalog labels and ranking boundary are independently testable."""
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
import wave

from gigacompass import demo, runtime
from gigacompass.catalog import catalog
from gigacompass.provider import Response
from gigacompass.release import rank
from scripts import build


class ProviderContract(unittest.TestCase):
    def test_two_adapters_same_inputs(self):
        for name in ("Structured", "Serialized"):
            spec = f"examples.adapters:{name}"
            report = demo.run(runtime.adapter(spec), spec)
            self.assertFalse(report["eligible_for_leaderboard"])
            self.assertEqual(report["attempted"], 2)
            self.assertEqual(report["valid"], 2)
            self.assertEqual([c["status"] for c in report["cases"]], ["match", "mismatch"])

    def test_no_answer_key(self):
        seen = []

        class Empty:
            def generate(self, request):
                seen.append(request)
                return Response()

        report = demo.run(Empty(), "empty")
        self.assertEqual((report["matches"], report["errors"]), (0, 0))
        self.assertEqual(len(seen), 2)
        self.assertFalse(hasattr(seen[0], "expected"))
        with wave.open(BytesIO(seen[0].audio_wav)) as audio:
            self.assertEqual((audio.getframerate(), audio.getnframes()), (16000, 1600))

    def test_failed_and_malformed_are_not_mismatches(self):
        class Broken:
            def generate(self, request):
                if request.sample_id == "case-1":
                    raise RuntimeError("private payload")
                return Response(calls=({"name": "test", "arguments": "unparsed"},))

        report = demo.run(Broken(), "broken")
        self.assertEqual((report["errors"], report["valid"]), (2, 0))
        self.assertNotIn("private payload", json.dumps(report))

    def test_local_reports_are_new_files(self):
        with TemporaryDirectory() as folder, patch.object(runtime, "ROOT", Path(folder)):
            runtime.save({"ok": True}, "test")
            with self.assertRaises(FileExistsError):
                runtime.save({}, "test")
            with self.assertRaises(ValueError):
                runtime.save({}, "../outside")

    def test_catalog_status(self):
        groups = build.read(build.FROZEN / "scoring.json")["groups"]
        entries = catalog()
        self.assertEqual(len(entries), 20)
        self.assertEqual({entry["id"] for entry in entries}, {g["benchmark_id"] for g in groups})
        for entry in entries:
            plan = entry["protocol"]
            self.assertTrue(all(plan[k] for k in ("input", "output", "prepare", "evaluate")))
            self.assertTrue(entry["note"].strip())
            expected = [i for g in groups if g["benchmark_id"] == entry["id"] for i in g["inputs"]]
            self.assertEqual(entry["highlights"], expected)

    def test_rank_ties_missing_and_zero(self):
        rows = [{"Overall": score} for score in [10, 10, None, 0]]
        rank(rows, "Overall")
        self.assertEqual([row["Overall rank"] for row in rows], [1, 1, None, 3])
