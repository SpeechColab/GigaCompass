from contextlib import redirect_stdout
from hashlib import sha256
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from gigacompass.__main__ import main
from gigacompass.benchmarks.fdb_batch import example
from gigacompass.demo import silence
from gigacompass.provider import Response
from gigacompass.trials import replay


class Tools(unittest.TestCase):
    def setUp(self):
        self.rows, self.answers = example("fdb-v3")

    def run_batch(self):
        return replay("fdb-v3", self.rows, self.answers)

    def test_four_valid_and_two_technical(self):
        r = self.run_batch()
        self.assertEqual(r["coverage"], dict(valid=4, missing=1, errors=1, planned=6, excluded=0))
        self.assertEqual(r["metrics"]["strict_accuracy"], .5)
        self.assertEqual(r["metrics"]["tool_selection_f1"], .75)
        self.assertEqual(r["metrics"]["first_call_ms"], 120)
        self.assertEqual([e["event"] for e in r["cases"][3]["events"]],
                         ["open", "call", "mock_reply", "duplicate", "close"])
        self.assertIsNone(r["metrics"]["semantic_pass_at_1"])
        self.assertFalse(r["eligible_for_leaderboard"])

    def test_conflicts_and_invalid_clocks(self):
        self.answers[3]["calls"][1] = dict(self.answers[3]["calls"][0], args={})
        with self.assertRaisesRegex(ValueError, "Conflicting"):
            self.run_batch()
        self.answers[0]["calls"][1]["elapsed_ms"] = 101
        with self.assertRaisesRegex(ValueError, "time"):
            self.run_batch()

    def test_versioned_judge(self):
        for a in self.answers[:4]:
            a["semantic"] = dict(passed=True, version="1", judge="example", rubric="v1")
        self.assertEqual(self.run_batch()["metrics"]["semantic_pass_at_1"], 1)
        self.answers[0]["semantic"]["version"] = "v2"
        with self.assertRaisesRegex(ValueError, "Separate"):
            self.run_batch()

    def test_unknown_and_duplicate(self):
        self.answers.append(self.answers[1])
        with self.assertRaisesRegex(ValueError, "duplicate"):
            self.run_batch()
        self.answers[-1] = dict(id="foreign", calls=[])
        with self.assertRaisesRegex(ValueError, "Unknown"):
            self.run_batch()

    def test_reference_mismatch_preserves_reference(self):
        self.rows[0]["fields"]["tools"][0]["parameters"]["required"] = ["region"]
        self.assertEqual(self.run_batch()["metrics"]["reference_alerts"], 1)
        self.assertTrue(self.run_batch()["cases"][0]["strict"])

    def test_installed_cli_replay(self):
        with TemporaryDirectory() as tmp, redirect_stdout(io.StringIO()):
            folder = Path(tmp)
            report = folder / "report.json"
            self.assertEqual(main(["trial", "fdb-v3", "--example", "--output", str(report)]), 1)
            self.assertEqual(main(["trial", "fdb-v3", "--example", "--predictions", str(report)]), 1)
            self.assertEqual(json.loads(report.read_text())["coverage"]["valid"], 4)

    def test_real_manifest_resolved_before_inference(self):
        requests = []

        class Fixture:
            def generate(self, request):
                requests.append(request)
                return Response(calls=())

        with TemporaryDirectory() as tmp:
            f = Path(tmp) / "clip.wav"
            f.write_bytes(silence(16000))
            for row in self.rows:
                row["media"] = [{"path": f.name, "sha256": sha256(f.read_bytes()).hexdigest()}]
            self.rows[-1]["media"][0]["sha256"] = "bad"
            with self.assertRaisesRegex(ValueError, "media"):
                replay("fdb-v3", self.rows, None, provider=Fixture(), root=f.parent)
            self.assertFalse(requests)
            result = replay("fdb-v3", self.rows[:-1], None, provider=Fixture(), root=f.parent)
            self.assertEqual(len(requests), 5)
            self.assertFalse(hasattr(requests[0], "target"))
            self.assertEqual(result["metrics"]["strict_accuracy"], 0)
