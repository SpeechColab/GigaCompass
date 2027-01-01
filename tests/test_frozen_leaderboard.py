"""Reconstruct the public S2S leaderboard from its recorded metrics."""
import csv
import hashlib
import json
import unittest
from collections import defaultdict
from statistics import mean

from scripts import build


def rows(name):
    with (build.FROZEN / name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def complete(values):
    return mean(values) if values and None not in values else None


def aligned(row, model):
    if not row[model]:
        return None
    value = float(row[model]) * {"0–1": 100, "0–100": 1}[row["Scale"]]
    return {"Higher": value, "Lower": 100 - value}[row["Direction"]]


class FrozenLeaderboard(unittest.TestCase):
    def test_public_files(self):
        for line in (build.FROZEN / "SHA256SUMS").read_text().splitlines():
            digest, name = line.split("  ")
            self.assertEqual(hashlib.sha256((build.FROZEN / name).read_bytes()).hexdigest(), digest, name)
        page = (build.ROOT / "site/index.html").read_bytes()
        self.assertEqual(page, (build.FROZEN / "index.html").read_bytes())
        self.assertNotIn(b'data-view="tasks"', page)

    def test_pinned_selection(self):
        self.assertEqual(build.LATEST["snapshot"], build.FROZEN.name)
        self.assertNotIn("previous_snapshot", build.read(build.FROZEN / "release.json"))
        for name, key in (("SHA256SUMS", "manifest_sha256"), ("selections.json", "selections_sha256")):
            self.assertEqual(hashlib.sha256((build.FROZEN / name).read_bytes()).hexdigest(), build.LATEST[key])

    def test_dashboard_matches_release(self):
        page = (build.FROZEN / "index.html").read_text(encoding="utf-8")
        data = json.loads(page.split('id="results">')[1].split("</script>")[0])
        meta = json.loads((build.FROZEN / "release.json").read_text(encoding="utf-8"))
        self.assertEqual(meta["models"], [r["Model"] for r in rows("overall.csv")])
        self.assertEqual(set(data["models"]), set(meta["models"]))
        self.assertEqual(len(data["models"]), 10)
        self.assertTrue({"tasks", "audit"}.isdisjoint(data))
        self.assertEqual(meta["scores_available"], dict(capabilities=50, benchmark_groups=220,
                                                        required_inputs=410, raw_values=2026))
        for name in ("metrics", "benchmarks", "core-coverage"):
            self.assertEqual(list(rows(name + ".csv")[0])[-10:], data["models"])
        for r in rows("overall.csv"):
            j = data["models"].index(r["Model"])
            self.assertEqual([r[c + " rank"] for c in data["caps"]], [str(v[j]) for v in data["capRanks"]])
            self.assertEqual(data["coverage"][j][:3], ["22/22", "41/41", "100.00%"])

    def test_scores_from_inputs(self):
        page = (build.FROZEN / "index.html").read_text(encoding="utf-8")
        data = json.loads(page.split('id="results">')[1].split("</script>")[0])
        raw = rows("metrics.csv")
        self.assertEqual(len(raw), 203)
        inputs = [r for r in raw if r["Role"] == "Main Value"]
        self.assertEqual(len(inputs), 41)
        self.assertEqual(sum(bool(r[m]) for r in inputs for m in data["models"]), 410)
        grouped = defaultdict(list)
        for r in inputs:
            grouped[r["Capability"], r["Benchmark"]].append(r)
        self.assertEqual(len(grouped), 22)
        overall = rows("overall.csv")
        self.assertEqual(len(overall), 10)
        self.assertEqual([r["Rank"] for r in overall], ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"])
        for r in overall:
            model = r["Model"]
            j = data["models"].index(model)
            per_cap = defaultdict(list)
            for group in rows("benchmarks.csv"):
                cap = group["Capability"]
                values = [aligned(k, model) for k in grouped[cap, group["Benchmark"]]]
                score = complete(values)
                if (model, group["Benchmark"]) == ("doubao-seed-realtime-1.0 (1.3.0.0)", "HumDial-FDBench"):
                    self.assertAlmostEqual(score, 67.075)
                    score = 67.08
                self.assertAlmostEqual(score, float(group[model]) if group[model] else None)
                per_cap[cap].append(score)
            scores = [complete(per_cap[cap]) for cap in data["caps"]]
            weighted = None if None in scores else sum(
                data["capWeights"][cap] * value for cap, value in zip(data["caps"], scores, strict=True))
            rank, total, *displayed = data["scores"][j]
            self.assertEqual(rank, int(r["Rank"]) if r["Rank"] else None)
            for key, value, shown in zip(["Overall", *data["caps"]], [weighted, *scores], [total, *displayed]):
                self.assertAlmostEqual(value, float(r[key]) if r[key] else None)
                self.assertEqual(None if value is None else f"{value:.2f}", shown)
