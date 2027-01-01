import csv
from copy import deepcopy
from pathlib import Path
import tempfile
import unittest

from gigacompass.candidate import export
from gigacompass.datasets import fingerprint
from gigacompass.release import SNAPSHOT, archive, changes, checksum, reviewed, summarize, template


class ArchiveTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.history = archive(Path(__file__).parents[1] / SNAPSHOT)

    def test_legacy(self):
        h = self.history
        self.assertEqual(len(h["groups"]), 22)
        self.assertEqual(sum(len(g["inputs"]) for g in h["groups"].values()), 41)
        self.assertEqual(len(h["details"]), 220)
        self.assertEqual(sum(v["observed"] is not None for v in h["details"]), 220)
        self.assertEqual(sum(v["Overall"] is not None for v in h["overall"]), 10)
        row, = [d for d in h["details"] if d["group"] == "FDB v1.0" and d["model"] == "gpt-realtime-2 (high)"]
        self.assertAlmostEqual(row["observed"], 90.45383411580595)
        self.assertEqual(row["model"], "gpt-realtime-2 (high)")
        self.assertTrue(any(len(r["flags"]) > 1 for r in h["details"]))

    def test_missing_inputs_match_the_archive(self):
        h = self.history
        gaps = h["gaps"]
        self.assertEqual(gaps, [])
        expected = {(d["model"], d["group"], p["row"]) for d in h["details"]
                    for p in d["parts"] if p["aligned"] is None}
        self.assertEqual(expected, {(g["model"], g["group"], g["row"]) for g in gaps})

    def test_completed_flash(self):
        h = self.history
        flash = "qwen-audio-3.1-realtime-flash"
        row, = [r for r in h["overall"] if r["Model"] == flash]
        self.assertEqual(row["Model"], flash)
        self.assertEqual(row["Overall rank"], 5)
        self.assertEqual(round(row["Overall"], 2), 70.64)
        self.assertEqual(round(row["Full Duplex"], 2), 73.14)
        group, = [d for d in h["details"] if d["group"] == "HumDial-FDBench" and d["model"] == flash]
        self.assertEqual(group["coverage"], "4/4")
        self.assertEqual([round(p["aligned"], 2) for p in group["parts"]], [83.10, 84.90, 56.80, 54.00])
        self.assertAlmostEqual(group["observed"], 69.70)

    def test_snapshot_lock(self):
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / "SHA256SUMS").write_text("")
            with self.assertRaises(ValueError):
                archive(Path(folder))

    def test_views(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "candidate"
            policy = template(self.history)
            new = export(out, self.history, policy, [])
            self.assertTrue(all(r["Overall"] is None for r in new["overall"]))
            html = (out / "index.html").read_text(encoding="utf-8")
            self.assertIn('id="history" type="radio" name="view" checked', html)
            report = (out / "README.md").read_text(encoding="utf-8")
            self.assertLess(report.index("## Published scores"), report.index("## Candidate review"))
            for line in (out / "SHA256SUMS").read_text().splitlines():
                expected, filename = line.split("  ")
                self.assertEqual(checksum(out / filename), expected)
            with (out / "historical.csv").open(encoding="utf-8-sig") as f:
                rows = list(csv.DictReader(f))
                self.assertEqual(float(rows[0]["Overall"]), self.history["overall"][0]["Overall"])
                self.assertEqual([r["Model"] for r in rows], [r["Model"] for r in self.history["overall"]])
                self.assertTrue(all(None not in r for r in rows))
            with (out / "missing-inputs.csv").open(encoding="utf-8-sig") as f:
                rows = list(csv.DictReader(f))
            self.assertEqual(rows, [{k: str(v) for k, v in gap.items()} for gap in self.history["gaps"]])
            for page in ("README.md", "index.html"):
                self.assertIn("0 missing core inputs", (out / page).read_text(encoding="utf-8"))
            self.assertIn("90.45", (out / "index.html").read_text(encoding="utf-8"))
            with self.assertRaises(ValueError):
                export(out, self.history, policy, [])

    def setUp(self):
        self.policy = dict(template(self.history), weights={"Skill": 1}, models=["New Model"],
                           groups={"New Benchmark": dict(weight=1, capability="Skill", inputs=[1],
                                   primary={"New Model": "a" * 64}, protocol="b" * 64,
                                   dataset="c" * 64, scorer="d" * 64)})
        self.record = dict(model="New Model", group="New Benchmark", mode="system", comparison="original",
                           configuration="a" * 64, protocol="b" * 64, dataset="c" * 64, scorer="d" * 64,
                           evidence="e" * 64, review="verified", coverage=[2, 2], inputs={"1": 20},
                           policy=fingerprint(self.policy), flags=[])

    def test_preselected_configuration(self):
        other = dict(self.record, evidence="f" * 64, configuration="1" * 64, inputs={"1": 99})
        result = reviewed(self.policy, [other, self.record])
        self.assertEqual(result["overall"][0]["Overall"], 20)
        self.assertTrue(changes(self.history, self.policy))
        for change in (dict(mode="native"), dict(review="provisional"), dict(coverage=[1, 2]),
                       dict(inputs={"1": None}), dict(protocol="0" * 64), dict(comparison="other")):
            result = reviewed(self.policy, [dict(self.record, **change)])
            self.assertIsNone(result["overall"][0]["Overall"])

    def test_invalid_policy(self):
        for records in ([self.record] * 2, [self.record, dict(self.record, evidence="f" * 64)],
                        [dict(self.record, policy="1" * 64)], [dict(self.record, flags=["<script>"])]):
            with self.assertRaises(ValueError):
                reviewed(self.policy, records)
        for key, value in (("weights", {"Skill": .9}), ("version", "2027-01-01"), ("comparison", "<tag>")):
            with self.assertRaises(ValueError):
                reviewed(dict(self.policy, **{key: value}), [])

    def test_ties_and_missing_input(self):
        models = ["A", "B", "C"]
        groups = {x: dict(weight=.5, capability="One") for x in ("G", "H")}
        scores = {(model, group): 0 for model in models for group in groups}
        scores.pop(("B", "G"))
        result = summarize(models, {"One": 1}, groups, scores)
        self.assertEqual([r["Overall rank"] for r in result], [1, 1, None])
