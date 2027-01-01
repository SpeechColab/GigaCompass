"""Public metadata checks including deliberately absent measurements."""
from contextlib import redirect_stderr, redirect_stdout
import csv
import hashlib
import io
import json
from pathlib import Path
import unittest

from gigacompass.__main__ import main
from gigacompass.manifests import discover
from scripts import accounting, build, snapshot


class Disclosures(unittest.TestCase):
    root = Path(__file__).resolve().parents[1]
    folder = build.FROZEN

    @classmethod
    def setUpClass(cls):
        cls.groups = {g["id"]: g for g in snapshot.read(cls.folder / "scoring.json")["groups"]}
        cls.by_name = {g["name"]: g for g in cls.groups.values()}
        cls.rows = snapshot.rows(cls.folder, "configuration-matrix.csv")

    def card(self, name, model="gpt-live-1"):
        return snapshot.read(self.folder / "configurations" / name / (model + ".json"))

    def test_numeric_snapshot_independent_of_labels(self):
        # Pin ten series, including blanks, zeros, capability and overall ranks.
        values = []
        for name, start in (("metrics.csv", 7), ("benchmarks.csv", 5), ("overall.csv", 0)):
            with (self.folder / name).open(encoding="utf-8-sig", newline="") as source:
                values.append([row[start:] if start else row[:-1] for row in csv.reader(source)])
        self.assertEqual(hashlib.sha256(json.dumps(values).encode()).hexdigest(),
                         "e1cd50e99164df425f01357b5ad5651b5db2b3c699d65a2edf3eec539b6ed43f")

    def test_planned_coverage_for_every_safety_profile(self):
        for slug, key in (("dna", "180"), ("cdna", "187")):
            for row in self.rows:
                if self.by_name[row["Group"]]["id"] != slug:
                    continue
                card = self.card(slug, row["Runner ID"])
                a = card["groups"][slug]["sample_accounting"]
                with self.subTest(benchmark=slug, model=card["model"]):
                    self.assertAlmostEqual(float(card["metrics"][key]["value"]), a["scored"] / a["planned"])
                    self.assertAlmostEqual(float(row["Sample coverage (%)"]), 100 * a["scored"] / a["planned"], delta=0.005)
                    card["observations"][key]["count"] += 1
                    with self.assertRaisesRegex(ValueError, "planned questions"):
                        accounting.validate(card, self.groups[slug])

    def test_matrix_and_languages(self):
        for row in self.rows:
            spec = self.by_name[row["Group"]]
            self.assertEqual(row["Runner ID"], Path(row["JSON"]).stem)
            card = self.card(spec["benchmark_id"], row["Runner ID"])
            group = card["groups"][spec["id"]]
            info = group["sample_accounting"]
            self.assertEqual(info["scope_status"], "All scopes reported")
            self.assertTrue(info["denominator_rule"] and row["Scoring rule"])
            self.assertEqual(row["Evaluator"], group["evaluation"]["evaluator"])
            self.assertNotIn(row["Evaluator"], ("", "—"))
            self.assertEqual(row["Sample unit"], info["unit"])
            for field, key in (("Planned", "planned"), ("Valid at collection", "collected_valid"),
                               ("Scored", "scored"), ("Numerator", "numerator"), ("Denominator", "denominator")):
                self.assertEqual(row[field], str(info.get(key, "")))
            self.assertEqual(row["Sample coverage (%)"], f"{100 * int(row['Scored']) / int(row['Planned']):.2f}")
            count = len(spec["inputs"])
            self.assertEqual(row["Core inputs"], f"{count}/{count}")
        for path in [*self.folder.glob("*.csv"), *self.folder.glob("*.json"),
                     *self.folder.glob("benchmarks/*.md"), *self.folder.glob("configurations/*/*.json"),
                     *self.folder.glob("configurations/*/*.md"), *build.RESULTS.glob("records/*/*.json")]:
            self.assertNotRegex(path.read_text(encoding="utf-8"), r"[\u4e00-\u9fff]", path.name)
        for name in {g["benchmark_id"] for g in self.groups.values()}:
            for suffix, heading in (("", "Sample coverage and failure handling"), ("_zh-CN", "样本覆盖与异常处理")):
                page = self.root / "tasks/s2s/benchmarks" / name / ("README" + suffix + ".md")
                text = page.read_text(encoding="utf-8")
                self.assertIn("## " + heading, text)
                self.assertIn("configuration-matrix.csv", text)

    def test_accounting_units_and_missing_data(self):
        def info(name, model):
            return self.card(name, model)["groups"][name]["sample_accounting"]

        qa = info("hallu-qa", "moss-live")
        self.assertEqual([qa[k] for k in ("planned", "judged", "scored", "numerator")], [450, 450, 450, 298])
        partial = info("speech-fc", "qwen-audio-3.1-live")
        self.assertEqual(partial["scored"], 1911)
        self.assertEqual(partial["coverage_percent"], round(100 * 1911 / 1914, 2))
        ledger = info("duplex-ledger", "gpt-live-1")
        self.assertEqual((ledger["collected_valid"], ledger["scored"], ledger["denominator"]), (849, 848, 1696))
        self.assertEqual(info("hallu-qa", "gpt-live-1")["scored"], 449)
        self.assertEqual(self.card("hallu-qa")["inference"]["backend"], "gpt-6.1-sol")
        self.assertEqual(info("hallu-fdb", "gpt-live-1")["ranked_subsets"], ["English"])
        self.assertEqual(info("hallu-fdb", "gpt-live-1")["denominator"], 499)
        self.assertEqual(sum(self.card("bba", m)["inference"]["response_mode"] == "S2S"
                             for m in snapshot.read(self.folder / "selections.json")["models"].values()), 10)

    def test_session_settings_and_routing(self):
        routed = 0
        for row in self.rows:
            model = row["Runner ID"]
            if model == "gpt-realtime-2":
                self.assertEqual(row["Reasoning effort"], "high")
                self.assertEqual(row["Voice"], "alloy" if row["Group"] == "τ-Voice 1.0" else "marin")
            if model == "moss-live":
                self.assertEqual(row["Voice"], "Not recorded")
                self.assertEqual(row["Turn detection"], "Not specified or echoed")
            if model == "seeduplex":
                self.assertEqual(row["Delegation"], "False")
            spec = self.by_name[row["Group"]]
            ev = self.card(spec["benchmark_id"], model)["groups"][spec["id"]]["evaluation"]
            if route := ev.get("routing"):
                routed += 1
                field = {"collected": "collected_valid", "scored": "scored"}[route["basis"]]
                if "not_delegated" in route:
                    self.assertTrue({"direct", "silent_without_delegation"}.isdisjoint(route))
                    parts = ("delegated", "not_delegated")
                else:
                    parts = ("delegated", "direct", "silent_without_delegation")
                self.assertEqual(sum(route[k] for k in parts), ev[field])
        self.assertEqual(routed, 92)
        qwen = self.card("async-voice-bench", "qwen-audio-3.1-live")
        routing = qwen["groups"]["async-voice-bench"]["evaluation"]["routing"]
        self.assertEqual((routing["delegated"], routing["direct"], routing["confirmed_by_receipt"]), (30, 70, 25))
        astra = self.card("fdb-v1-5", "gpt-live-astra-medium")
        routing = astra["groups"]["fdb-v1-5"]["evaluation"]["routing"]
        self.assertEqual((routing["delegated"], routing["direct"]), (191, 307))

    def test_ranked_and_collected_populations(self):
        model = "gpt-live-1.2-astra-high"
        for row in self.rows:
            if row["Group"] == "HumDial-FDBench":
                self.assertEqual(row["Planned"], "4999")
                self.assertIn("ZH ", row["Ranked subset coverage"])
                self.assertIn("EN ", row["Ranked subset coverage"])
            elif row["Group"] == "HalluFDB":
                self.assertEqual(row["Planned"], "1000")
                self.assertEqual(int(row["Denominator"]) * 2, int(row["Scored"]))
                self.assertIn("English", row["Ranked subset coverage"])
                self.assertNotIn("Chinese", row["Ranked subset coverage"])
                self.assertIn("Chinese", row["Diagnostic subset coverage"])
        for bid, raw, valid, scored, percent in (("humdial-fdbench", 9083, 4991, 4986, "99.74"),
                                                 ("hallu-fdb", 2000, 1000, 1000, "100.00")):
            card = self.card(bid, model)
            row = next(r for r in self.rows if r["Group"] == self.groups[bid]["name"] and r["Runner ID"] == model)
            self.assertEqual((int(row["Valid at collection"]), int(row["Scored"]), row["Sample coverage (%)"]),
                             (valid, scored, percent))
            group = card["groups"][bid]
            self.assertEqual(group["evaluation"]["collected_valid"], raw)
            if bid == "humdial-fdbench":
                group["collection_breakdown"]["clean_recordings"] -= 1
            else:
                group["evaluation"]["subsets"]["Chinese"]["diagnostic"] = False
            with self.assertRaises(ValueError):
                accounting.validate(card, self.groups[bid])

    def test_collection_partition_mismatch(self):
        card = self.card("humdial-fdbench")
        detail = card["groups"]["humdial-fdbench"]["evaluation"]["subsets"]["ZH"]
        detail["planned"] += 1
        with self.assertRaises(ValueError):
            accounting.validate(card, self.groups["humdial-fdbench"])

    def test_protocol_and_denominator_tampering(self):
        for bid, field in (("hallu-fdb", "english_pairs"), ("async-voice-bench", "followups"),
                           ("bba", "numerator"), ("duplex-mpe", "metric_counts")):
            card = self.card(bid)
            if bid == "duplex-mpe":
                card["scoring"][field]["155"]["numerator"] -= 1
            else:
                card["scoring"][field] -= 1
            with self.assertRaises(ValueError):
                accounting.validate(card, self.groups[bid])
        card = self.card("hallu-fdb")
        card["scoring"]["protocol_by_language"]["English"] = "Paper"
        with self.assertRaises(ValueError):
            accounting.validate(card, self.groups["hallu-fdb"])

    def test_distinguish_omissions(self):
        self.assertEqual(accounting.field_status({}, "backend"), "Not recorded")
        self.assertEqual(accounting.field_status({"delegation": False}, "backend"), "Not applicable")
        self.assertEqual(accounting.field_status({"temperature": 0}, "temperature"), "Recorded")
        self.assertEqual(accounting.field_status({"conflicting_fields": ["voice"]}, "voice"), "Conflicting records")
        qwen = self.card("voicebench", "qwen-audio-3.1-live")
        self.assertEqual(accounting.field_status(qwen["inference"], "temperature"), "Service default")


class TaskDiscovery(unittest.TestCase):
    def listing(self, *args):
        output = io.StringIO()
        with redirect_stdout(output), redirect_stderr(io.StringIO()):
            self.assertEqual(main(["list", *args]), 0)
        return output.getvalue().splitlines()

    def test_tasks(self):
        self.assertEqual(len(self.listing("providers")), 8)
        self.assertEqual(self.listing("providers", "--task", "asr"), ["offline"])
        self.assertEqual(self.listing("models", "--task", "asr"), ["offline"])
        self.assertEqual(len(self.listing("providers", "--task", "s2s")), 7)
        profiles = self.listing("models", "--task", "s2s", "--details")
        self.assertEqual(len(profiles), 11)
        self.assertTrue(any("gpt-live-1-astra-medium" in r and r.endswith("gpt-6-astra\tmedium") for r in profiles))
        with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as exc:
            main(["list", "providers", "--task", "nonexistent"])
        self.assertEqual(exc.exception.code, 2)

    def test_alias_identity_and_conflicts(self):
        registry = discover(task="s2s")
        profile = registry.resolve("model", "gpt-live-1")
        self.assertIs(profile, registry.resolve("model", "gpt-live-1-sol-low"))
        self.assertNotIn("aliases", profile)
        for aliases in (["gpt-live-1"], ["gpt-live-1-sol-low"], ["alias", "alias"], ["new-id"], "bad"):
            with self.assertRaises(ValueError):
                registry.add("model", dict(profile, id="new-id", aliases=aliases))
        with self.assertRaises(ValueError):
            registry.add("model", dict(profile, id="gpt-live-1-sol-low"))
