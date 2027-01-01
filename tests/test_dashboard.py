"""Offline dashboard contract for the S2S release."""
import json
import unittest
from decimal import Decimal

from scripts import build, leaderboard, snapshot


class OfflineDashboard(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.page = (build.FROZEN / "index.html").read_text(encoding="utf-8")
        cls.data = json.loads(cls.page.split('id="results">')[1].split("</script>")[0])

    def test_single_file_and_order(self):
        self.assertEqual(leaderboard.render(build.FROZEN, build.ROOT / "web"), self.page)
        self.assertEqual(self.page, (build.ROOT / "site/index.html").read_text(encoding="utf-8"))
        self.assertIn("connect-src 'none'", self.page)
        self.assertNotIn("<script src=", self.page)
        self.assertIn('<html lang="en">', self.page)
        self.assertNotIn('data-action="language"', self.page)
        ids = ["scores", "inputs", "raw", "coverage"]
        positions = [self.page.index(f'<section id="{key}"') for key in ids]
        self.assertEqual(positions, sorted(positions))

    def test_every_score_opens_its_own_configuration(self):
        folder = build.FROZEN
        index = snapshot.read(folder / "selections.json")
        cards = self.data["cards"]
        self.assertEqual(set(cards), set(index["configurations"]))
        for key, card in cards.items():
            self.assertEqual(card, snapshot.read(folder / "configurations" / key))
        groups = {g["name"]: g for g in self.data["groups"]}
        scores = snapshot.rows(folder, "benchmarks.csv")
        self.assertEqual(len(groups), len(scores))
        for row in scores:
            g = groups[row["Benchmark"]]
            for i, name in enumerate(self.data["models"]):
                record = cards[f'{g["benchmark_id"]}/{index["models"][name]}.json']
                self.assertEqual(record["model"], name)
                self.assertEqual(record["groups"][g["id"]]["score"], row[name])
                self.assertEqual(g["v"][i], row[name])
                self.assertEqual(g["display"][i], snapshot.display(row[name]))
        for metric in self.data["raw"]:
            g = groups[metric["name"]]
            for i, name in enumerate(self.data["models"]):
                record = cards[f'{g["benchmark_id"]}/{index["models"][name]}.json']
                stored = record["metrics"][str(metric["row"])]
                self.assertEqual(stored["value"], metric["v"][i])
                self.assertEqual(stored["subset"], metric["inputs"])
                self.assertEqual(stored["metric"], metric["rule"])

    def test_scoring_inputs_and_coverage(self):
        folder = build.FROZEN
        matrix = {(r["Group"], r["Model"]): r for r in snapshot.rows(folder, "configuration-matrix.csv")}
        expected = {r["Benchmark"]: r for r in snapshot.rows(folder, "core-coverage.csv")}
        for g in self.data["groups"]:
            for model, scopes in zip(self.data["models"], g["subsetCoverage"], strict=True):
                row = matrix[g["name"], model]
                self.assertEqual(list(scopes), [row["Ranked subset coverage"], row["Diagnostic subset coverage"]])
            self.assertEqual(g["coverage"], [expected[g["name"]][m] for m in self.data["models"]])
        for r in self.data["raw"]:
            if r["role"] != "Main Value":
                self.assertIsNone(r["aligned"])
                continue
            for value, shown in zip(r["v"], r["aligned"], strict=True):
                n = Decimal(value) * (100 if r["scale"] == "0–1" else 1)
                self.assertEqual(shown, snapshot.display(str(n if r["direction"] == "Higher" else 100 - n)))
