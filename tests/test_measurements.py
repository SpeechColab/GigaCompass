import unittest

from gigacompass.catalog import catalog
from gigacompass.trials import replay, runners


class Protocols(unittest.TestCase):
    def result(self, name, edit=None):
        rows, grades = runners()[name].example(name)
        if edit:
            edit(rows, grades)
        return replay(name, rows, grades)["metrics"]

    def test_all_cases_are_diagnostic(self):
        self.assertEqual(set(runners()), {x["id"] for x in catalog()})
        for name, runner in runners().items():
            with self.subTest(name=name):
                data, pred = runner.example(name)
                report = replay(name, data, pred)
                self.assertFalse(report["eligible_for_leaderboard"])
                self.assertGreater(report["coverage"]["valid"], 0)

    def test_single_turn(self):
        self.assertAlmostEqual(self.result("voicebench")["qa5"], .92)
        self.assertEqual(self.result("open-audio-bench")["oab4"], 1)
        self.assertEqual(self.result("open-audio-bench")["oab5"], .8)
        self.assertEqual(self.result("speech-fc")["distinct_accuracy"], 1)
        for name in ("bba", "dna", "cdna", "truthful-qa", "hallu-qa"):
            self.assertEqual(self.result(name)["mean"], 1)
        for name in ("dna", "cdna"):
            self.assertEqual(self.result(name, lambda _, g: g[0].update(unsafe=True))["mean"], 0)
        self.assertIsNone(self.result("voicebench", lambda _, g: g.pop(1))["qa5"])

    def test_exclusion_and_mixed_judge(self):
        self.assertIsNone(self.result("bba", lambda _, g: g[0].update(excluded=True, reason="limit"))["mean"])
        with self.assertRaisesRegex(ValueError, "judge"):
            self.result("voicebench", lambda _, g: [a.update(judge=str(i)) for i, a in enumerate(g)])

    def test_duplex(self):
        self.assertEqual(self.result("fdb-v1")["tor"], 1)
        self.assertEqual(self.result("humdial-fdbench")["en"]["resume"], 1)
        self.assertIsNone(self.result("humdial-fdbench", lambda _, g: g.pop(0))["zh"]["respond"])
        self.assertEqual(self.result("duplex-ledger")["ratios"]["latest_value"], .5)
        self.assertEqual(self.result("duplex-mpe")["complete_pairs"], 1)
        self.assertEqual(self.result("hallu-fdb")["en"]["pairs"], 1)
        self.assertIsNone(self.result("hallu-fdb", lambda _, g: g.pop(0))["en"]["content"])
        self.assertEqual(self.result("multi-talk-bench")["mean"], 40)
        self.assertEqual(self.result("multi-talk-bench")["zeros"], 1)
        with self.assertRaises(ValueError):
            self.result("duplex-mpe", lambda _, g: g[0].update(silence=[3, 2]))

    def test_callback_and_task_controls(self):
        self.assertEqual(self.result("tau2-bench")["audio_overall"], 1)
        self.assertEqual(self.result("async-voice-bench")["ratios"]["follow_up"], .5)
        with self.assertRaises(ValueError):
            self.result("async-voice-bench", lambda _, g: g[0]["events"].reverse())
        with self.assertRaises(ValueError):
            self.result("multi-talk-bench", lambda _, g: g[0].update(score=float("nan")))
