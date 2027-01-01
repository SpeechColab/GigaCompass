"""Check navigation and metric identity independently of the card generator."""
import json
import unittest

from scripts import build, snapshot


class ScoreDetails(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.folder = build.FROZEN
        cls.names = {s["id"]: s["name"] for s, _, _ in snapshot.scoring(cls.folder)}
        cls.rows = snapshot.rows(cls.folder, "configuration-matrix.csv")
        cls.cards = {row["JSON"]: json.loads((cls.folder / row["JSON"]).read_text(encoding="utf-8"))
                     for row in cls.rows}

    def card(self, bid, model="gpt-live-1"):
        return self.cards[f"configurations/{bid}/{model}.json"]

    def test_every_score_links_to_its_model(self):
        self.assertEqual(len(self.rows), 220)
        self.assertEqual(len(self.cards), 200)
        self.assertEqual(len({c["benchmark_id"] for c in self.cards.values()}), 20)
        pages = {}
        for row in self.rows:
            card = self.cards[row["JSON"]]
            self.assertEqual((card["snapshot"], card["model"]), (row["Release"], row["Model"]))
            self.assertEqual(row["Page"], row["JSON"][:-5] + ".md")
            self.assertTrue((self.folder / row["Page"]).is_file())
            group, = [g for g, r in card["groups"].items() if self.names[g] == row["Group"]]
            if group not in pages:
                pages[group] = (self.folder / "benchmarks" / f"{group}.md").read_text(encoding="utf-8")
            self.assertIn(f"[View config](../{row['Page']})", pages[group])
            if card["benchmark_id"] != "voicebench":
                self.assertEqual(float(card["groups"][group]["score"]), float(row["Score"]))
                for n, m in card["metrics"].items():
                    if m["value"] is not None:
                        self.assertIn(f"[{m['value']}](../{row['Page']}#metric-{n})", pages[group])
        self.assertEqual(len(pages), 22)

    def test_behavior_judge_and_protocols(self):
        for mid in snapshot.read(self.folder / "selections.json")["models"].values():
            card = self.card("humdial-fdbench", mid)
            self.assertEqual(card["scoring"]["behavior_judge"], "deepseek-v4-pro")
        self.assertEqual(self.card("hallu-fdb")["scoring"]["protocol"], "Mixed")
        self.assertEqual(self.card("hallu-fdb", "moss-live")["scoring"]["protocol"], "Unified")

    def test_coverage_and_protocol_links(self):
        index = snapshot.read(self.folder / "selections.json")
        self.assertEqual(len(self.rows), 220)
        for row in self.rows:
            self.assertNotIn(row["Ranked subset coverage"], ("", "Not recorded", "—"))
            card = self.cards[row["JSON"]]
            bundle = snapshot.read(build.RESULTS / "records" / index["records"][card["benchmark_id"]]["file"])
            self.assertEqual(bundle["benchmark_id"], card["benchmark_id"])
            self.assertTrue(row["Scoring rule"])
            self.assertIn("records/README.md", (self.folder / row["Page"]).read_text(encoding="utf-8"))

    def test_all_metric_slots_and_blanks(self):
        source = snapshot.rows(self.folder, "metrics.csv")
        seen = set()
        for item in self.cards.values():
            model = item["model"]
            for row, metric in item["metrics"].items():
                key = model, int(row)
                self.assertNotIn(key, seen)
                seen.add(key)
                original = source[int(row) - 1]
                self.assertEqual(metric["metric"], original["Metric"])
                self.assertEqual(metric["value"] or "", original[model])
                if "component" in metric:
                    self.assertEqual(metric["component"] is not None, original["Role"] == "Main Value")
        self.assertEqual(len(seen), len(source) * 10)

    def test_coverage_keeps_units_separate(self):
        ledger = self.card("duplex-ledger")
        self.assertEqual(ledger["components"][0]["collection"]["valid"], 849)
        self.assertEqual(ledger["subsets"]["Scored scope"]["scored"], 848)
        self.assertEqual(ledger["subsets"]["Original window and rule (reference)"]["scored"], 782)
        self.assertEqual(self.card("audio-mc")["subsets"]["Overall"]["scored"], 450)
        self.assertEqual(self.card("async-voice-bench", "gpt-realtime-2")["subsets"]["Asynchronous Tasks"]["scored"], 93)
        self.assertEqual(self.card("dna", "moss-live")["subsets"]["Overall"]["planned"], 831)
        self.assertEqual(self.card("humdial-fdbench")["subsets"]["ZH"]["scored"], 2495)
        voice = {row["Group"]: row["Ranked subset coverage"] for row in self.rows if row["Model"] == "qwen-audio-3.1-live"}
        self.assertIn("629/636 (98.90%)", voice["VoiceBench"])
        self.assertNotIn("IFEval", voice["VoiceBench"])

    def test_matrix_details(self):
        rows = {(r["Group"], r["Runner ID"]): r for r in self.rows}
        model = "gpt-live-1.2-astra-high"
        self.assertEqual(rows["BBA", model]["Ranked subset coverage"].count("/250"), 4)
        self.assertNotIn("AlpacaEval", rows["OAB", model]["Ranked subset coverage"])
        self.assertIn("AlpacaEval", rows["OAB", model]["Diagnostic subset coverage"])
        self.assertIn("requested, not echoed", rows["FDB v3.0", "seeduplex"]["Session model"])
        self.assertEqual(rows["FDB v1.0", "seeduplex"]["Session model"], "Not recorded")
        self.assertIn("Unavailable diagnostic rows", rows["FDB v1.5", "gpt-realtime-2"]["Notes"])

    def test_unconfirmed_and_mixed_settings(self):
        bba = self.card("bba")
        self.assertEqual(bba["inference"]["backend"], "gpt-6-sol")
        self.assertEqual(bba["components"][0]["configuration"]["label"], "BBA · GPT-Live-1 · GPT-6 Sol low")
        self.assertTrue(any("gpt-6-sol" in note for note in bba["notes"]))
        for model in ("qwen-audio-3.1-live", "gpt-live-1"):
            humdial = self.card("humdial-fdbench", model)
            self.assertTrue(humdial["notes"])
        seed, = [r for r in self.rows if r["Group"] == "FDB v3.0" and r["Model"] == "seeduplex-1.2.6.1"]
        self.assertEqual(seed["Score"], "64")
        self.assertIn("1.2.6.1", seed["Session model"])
        group = (self.folder / "benchmarks/fdb-v3.md").read_text(encoding="utf-8")
        self.assertEqual(group.count(seed["Notes"]), 1)
        self.assertIsNotNone(self.card("fdb-v3", "seeduplex")["groups"]["fdb-v3"]["config_id"])
        item = self.card("fdb-v1")
        self.assertEqual([item["metrics"][n]["component"] for n in ("95", "96", "97")], [1, 1, 2])
        self.assertIsNone(item["metrics"]["105"]["component"])
        self.assertEqual(item["metrics"]["105"]["diagnostic_component"], 2)
        self.assertNotIn("requests", item["components"][0])
        self.assertEqual(item["components"][1]["requests"]["records"], 200)
