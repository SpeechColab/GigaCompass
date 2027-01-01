"""Check the public diagnostic scopes independently of the page generator."""
from collections import Counter
from decimal import Decimal
import runpy
from unittest import TestCase
from unittest.mock import patch

from scripts import build, snapshot


class DiagnosticMetrics(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.folder = build.FROZEN
        cls.rows = snapshot.rows(cls.folder, "metrics.csv")
        cls.selection = snapshot.read(cls.folder / "selections.json")
        cls.cards = {path: snapshot.read(cls.folder / "configurations" / path)
                     for path in cls.selection["configurations"]}

    def test_distribution(self):
        profiles = list(self.rows[0])[7:]
        self.assertEqual([sum(r[m] != "" for r in self.rows) for m in profiles],
                         [203, 203, 199, 203, 203, 203, 203, 203, 203, 203])
        cells = [r[m] for r in self.rows for m in profiles]
        self.assertEqual((len(cells), cells.count(""), sum(Decimal(n) == 0 for n in cells if n)),
                         (2030, 4, 61))
        self.assertEqual([self.rows[i - 1]["Subset"] for i in range(194, 204)], ["English"] * 5 + ["Chinese"] * 5)
        self.assertEqual({r["Benchmark"] for r in self.rows if r["Role"] == "Main Value"},
                         {g["Benchmark"] for g in snapshot.rows(self.folder, "benchmarks.csv")})

    def test_unavailable_playback_intervals(self):
        missing = {(model, n) for n, row in enumerate(self.rows, 1)
                   for model in self.selection["models"] if not row[model]}
        indices = {125, 126, 129, 130}
        card = self.cards["fdb-v1-5/gpt-realtime-2.json"]
        self.assertEqual(missing, {(card["model"], n) for n in indices})
        self.assertEqual(set(card["unavailable"]), set(map(str, indices)))
        self.assertTrue(all(self.rows[n-1]["Role"] == "Diagnostic" for n in indices))
        self.assertEqual(card["groups"]["fdb-v1-5"]["evaluation"]["scored"], 498)

    def test_measured_diagnostics(self):
        counts = Counter()
        for card in self.cards.values():
            for index, meta in card.get("observations", {}).items():
                if "operation" not in meta:
                    continue
                counts[card["benchmark_id"]] += 1
                expected = meta["numerator_or_sum"]
                if meta["operation"] != "count":
                    expected /= meta["count"]
                if meta["operation"] == "percent":
                    expected *= 100
                actual = self.rows[int(index)-1][card["model"]]
                self.assertAlmostEqual(float(actual), expected)
        self.assertEqual(counts, {"open-audio-bench": 12, "tau2-bench": 2,
                                  "fdb-v3": 5, "fdb-v1": 8, "fdb-v1-5": 32,
                                  "dna": 10, "cdna": 10})

    def test_observation_scope_and_estimates(self):
        observations, estimates = Counter(), set()
        for path, card in self.cards.items():
            for key, scope in card.get("observations", {}).items():
                i = int(key)
                row = self.rows[i - 1]
                self.assertNotEqual(row["Role"], "Main Value")
                self.assertTrue(row[card["model"]])
                self.assertGreater(scope["count"], 0)
                self.assertTrue(scope["unit"] and scope["method"])
                observations[i] += 1
                if scope.get("estimated"):
                    estimates.add((path, i, scope["count"]))
        self.assertEqual((len(observations), sum(observations.values())), (90, 375))
        self.assertEqual(estimates, {("fdb-v3/moss-live.json", i, n) for i, n in ((65, 97), (66, 99), (68, 73))})
        self.assertEqual((self.folder / "benchmarks/fdb-v3.md").read_text().count("**Estimated**"), 3)
        speech = self.cards["speech-fc/moss-live.json"]
        self.assertIn("1,905/1,914", speech["groups"]["speech-fc"]["comparison"])
        self.assertEqual(sum(speech["scoring"]["technical_skips"].values()), 9)
        self.assertAlmostEqual(float(speech["metrics"]["51"]["value"]), 100 * 1426 / 1905)
        for p, n in (("gpt-live-1", 20), ("gpt-live-astra-medium", 24), ("qwen-audio-3.1-live", 83)):
            card = self.cards[f"fdb-v1/{p}.json"]
            self.assertAlmostEqual(float(card["metrics"]["98"]["value"]), n / 137)

    def test_pause_boundaries_and_prefix_scope(self):
        rules = runpy.run_path(str(self.folder / "protocols/scoring.py"))
        classify = rules["synthetic_pause_takeover"]
        self.assertTrue(classify(True, 1000, 0))
        self.assertTrue(classify(True, 999, 4))
        self.assertFalse(classify(True, 999, 3))
        self.assertFalse(classify(False, 2000, 4))
        skip = rules["ignore_startup"]
        pcm = b"x" * 4800
        args = dict(profile="gpt-live-astra-medium", subset="Synthetic Pause", first_event=True)
        self.assertFalse(skip(pcm, **args))
        with patch.dict(skip.__globals__, PREFIX=rules["sha256"](pcm).hexdigest()):
            for profile in ("gpt-live-1", "gpt-live-astra-medium"):
                self.assertTrue(skip(pcm + b"tail", **dict(args, profile=profile)))
            for override in ({"profile": "gpt-realtime-2"}, {"first_event": False},
                             {"subset": "Synthetic User Interruption"}):
                self.assertFalse(skip(pcm, **dict(args, **override)))
            self.assertFalse(skip(pcm[:-1], **args))
            self.assertFalse(skip(b"y" + pcm[1:], **args))


    def test_means_and_denominators(self):
        for mid, valid, prompts, instructions in (("doubao-seed-realtime-1.0", 199, 345, 498),
                                                ("gpt-live-astra-medium", 197, 343, 496)):
            voice = self.cards[f"voicebench/{mid}.json"]
            oab = self.cards[f"open-audio-bench/{mid}.json"]
            self.assertEqual(oab["subsets"]["AlpacaEval"]["planned"], 199)
            self.assertEqual(oab["subsets"]["AlpacaEval"]["scored"], valid)
            self.assertEqual([voice["observations"][str(i)]["count"] for i in range(33, 37)],
                             [prompts, instructions] * 2)
            model = voice["model"]

            def value(i):
                return float(self.rows[i - 1][model])

            self.assertAlmostEqual(value(9), (5 * value(1) + 100 * (value(32) + value(193))) / 7)
            self.assertAlmostEqual(value(16), (4 * value(10) + value(15)) / 5)
            self.assertAlmostEqual(value(180), sum(self.cards[f"dna/{mid}.json"]["observations"][str(i)]["count"]
                                                    for i in range(181, 186)) / 831)
            self.assertAlmostEqual(value(187), sum(self.cards[f"cdna/{mid}.json"]["observations"][str(i)]["count"]
                                                    for i in range(188, 191)) / 2725)

    def test_metric_anchors_and_filter_binding(self):
        for card in self.cards.values():
            if card["benchmark_id"] == "voicebench":
                continue
            for key, metric in card["metrics"].items():
                self.assertEqual(metric["section"], f"Metric {key}")
                self.assertIn(int(key), card["subsets"][metric["subset"]]["rows"])
            if card["benchmark_id"] == "fdb-v1" and card["model_id"] in ("gpt-live-1", "gpt-live-astra-medium"):
                diagnostic = card["observations"]["98"]
                self.assertEqual(diagnostic["activity_filter"], card["protocol"]["activity_filter"])
                self.assertEqual(diagnostic["pcm_prefix_sha256"], card["scoring"]["startup_sha256"])
                self.assertTrue(diagnostic["first_event_only"])
                self.assertIn("Synthetic Pause", card["scoring"]["startup_subsets"])
