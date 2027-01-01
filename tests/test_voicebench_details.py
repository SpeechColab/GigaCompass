"""Check VoiceBench links and attribution against the immutable release."""
import re
import unittest
from copy import deepcopy

from scripts import build, provenance, snapshot, voicebench


class VoiceBenchDetails(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.folder = build.FROZEN
        groups = list(snapshot.scoring(cls.folder))
        cls.index, cls.selected_results = provenance.resolve(
            cls.folder, build.LATEST, groups)
        cls.cards = voicebench.load(cls.folder, groups, cls.index, cls.selected_results)
        cls.selected = {g["id"]: rows for g, _, rows in groups if g["benchmark_id"] == "voicebench"}

    def test_every_model_and_metric_link(self):
        observed = blank = 0
        self.assertEqual(len(self.cards), 10)
        self.assertEqual(len(self.selected), 3)
        for slug, rows in self.selected.items():
            page = (self.folder / "benchmarks" / (slug + ".md")).read_text(encoding="utf-8")
            cells = {int(line.split("|")[1]): line.strip("|").split(" | ")[6:]
                     for line in page.splitlines() if re.match(r"^\| \d+ \|", line)}
            self.assertEqual(cells.keys(), rows.keys())
            for pos, (model, mid) in enumerate(self.index["models"].items()):
                path = f"configurations/voicebench/{mid}.md"
                self.assertIn(f"[View config](../{path})", page)
                view = (self.folder / path).read_text(encoding="utf-8")
                self.assertEqual(view, voicebench.page(self.cards[mid], build.table))
                for number, row in rows.items():
                    value = row[model]
                    cell = cells[number][pos].strip()
                    if not value:
                        self.assertEqual(cell, "—")
                        blank += 1
                        continue
                    section = self.cards[mid]["metrics"][str(number)]["section"]
                    self.assertEqual(cell, f"[{value}](../{path}#{voicebench.anchor(section)})")
                    block = view.split(f"\n## {section}\n")[1].split("\n## ")[0]
                    self.assertIn(f'| {number} | {row["Metric"]} | {row["Scale"]} | {value} |', block)
                    observed += 1
        self.assertEqual((observed, blank), (150, 0))

    def test_coverage_and_settings(self):
        card = self.cards["qwen-audio-3.1-live"]
        subset = card["subsets"]["AlpacaEval Full"]
        self.assertEqual(card["metrics"]["2"]["value"], "4.443031266560679")
        self.assertEqual([subset[key] for key in ("planned", "scored", "direct", "delegated")],
                         [636, 629, 263, 366])
        self.assertEqual(subset["scoring"]["parameters"]["temperature"], 0.5)
        self.assertIsNone(card["inference"]["temperature"])
        self.assertEqual(self.cards["gpt-live-1"]["inference"]["reasoning_effort"], "low")
        self.assertEqual(self.cards["gpt-realtime-2"]["inference"]["reasoning_effort"], "high")

    def test_supplemental_means(self):
        for mid in ("doubao-seed-realtime-1.0", "gpt-live-astra-medium"):
            card = deepcopy(self.cards[mid])
            self.assertIsNotNone(card["metrics"]["2"]["value"])
            card["subsets"]["AlpacaEval Full"]["score_100"] -= 1
            with self.subTest(model=mid), self.assertRaisesRegex(ValueError, "five-subset score"):
                voicebench.validate(card, self.folder.name, card["model"], mid, self.selected, self.selected_results)

    def test_seven_subset_mean_must_match_current_components(self):
        for mid, item in self.cards.items():
            card, selected = deepcopy(item), deepcopy(self.selected)
            values = card["metrics"]
            expected = (5 * float(values["1"]["value"]) + 100 * (
                float(values["32"]["value"]) + float(values["193"]["value"]))) / 7
            with self.subTest(model=mid):
                self.assertAlmostEqual(float(values["9"]["value"]), expected)
                # Even matching CSV and card values must pass the independent formula check.
                selected["voicebench"][9][card["model"]] = values["9"]["value"] = str(expected - 1)
                with self.assertRaisesRegex(ValueError, "seven-subset diagnostic mean"):
                    voicebench.validate(card, self.folder.name, card["model"], mid, selected, self.selected_results)

    def test_invalid_detail_rejected(self):
        mid = "qwen-audio-3.1-live"
        for path, value in [
            (("snapshot",), "wrong-snapshot"),
            (("groups", "voicebench", "config_id"), "other"),
            (("groups", "voicebench", "score"), "0"),
            (("metrics", "2", "value"), "4.44"),
            (("metrics", "7", "section"), "IFEval"),
            (("subsets", "AlpacaEval Full", "direct"), 999),
            (("subsets", "IFEval", "excluded_indices"), [0]),
        ]:
            card = deepcopy(self.cards[mid])
            target = card
            for key in path[:-1]:
                target = target[key]
            target[path[-1]] = value
            with self.subTest(path=path), self.assertRaises(ValueError):
                voicebench.validate(card, self.folder.name, card["model"], mid, self.selected, self.selected_results)
