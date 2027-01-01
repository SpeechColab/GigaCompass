"""Regression checks for the public S2S scoring protocol. No service access."""
from decimal import Decimal, ROUND_HALF_UP
from hashlib import sha256
import json
import re
import runpy
import unittest

from scripts import build, snapshot


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


class ScoringRevision(unittest.TestCase):
    current = build.FROZEN

    def test_published_files(self):
        folder = self.current
        self.assertEqual(digest(folder / "SHA256SUMS"),
                         "ed402c2a9d9f65e0daee55910954813c3827040439bf75d42deb1f249410c4b0")
        self.assertEqual(digest(folder / "selections.json"),
                         "284c4c665904e8bbc114c419acd6674297b7d39f9e8a02183020fa73c12b7d35")
        for line in (folder / "SHA256SUMS").read_text().splitlines():
            expected, name = line.split("  ")
            self.assertEqual(digest(folder / name), expected, name)
        index = snapshot.read(folder / "selections.json")
        for name, expected in index["configurations"].items():
            self.assertEqual(digest(folder / "configurations" / name), expected, name)
        for entry in index["records"].values():
            self.assertEqual(digest(build.RESULTS / "records" / entry["file"]), entry["sha256"])

    def test_profile_ranking(self):
        rows = snapshot.rows(self.current, "overall.csv")
        index = snapshot.read(self.current / "selections.json")
        self.assertEqual(list(index["models"]), [r["Model"] for r in rows])
        self.assertEqual([int(r["Rank"]) for r in rows], list(range(1, 11)))
        self.assertEqual([snapshot.display(r["Overall"]) for r in rows],
                         ["72.79", "72.12", "71.40", "70.71", "70.64", "68.77", "67.86", "67.36", "65.93", "63.76"])

    def test_weighted_totals_and_ranks(self):
        weights = {"Intelligence": 25, "Instruction Following": 20, "Agent / Tool Use": 25,
                   "Full Duplex": 20, "Safety & Trustworthiness": 10}
        rules = snapshot.read(self.current / "scoring.json")
        self.assertEqual(rules["capability_weights"], {k: w / 100 for k, w in weights.items()})
        rows = snapshot.rows(self.current, "overall.csv")
        totals = {r["Model"]: sum(Decimal(r[c]) * w for c, w in weights.items()) / 100 for r in rows}
        for row in rows:
            total = totals[row["Model"]]
            self.assertLess(abs(total - Decimal(row["Overall"])), Decimal("1e-12"))
            self.assertEqual(int(row["Rank"]), 1 + sum(x > total for x in totals.values()))
        self.assertEqual([r["Model"] for r in rows[4:6]], ["qwen-audio-3.1-realtime-flash", "gpt-live-1 (sol, low)"])

    def test_bba_speech_only_protocol(self):
        cards = list((self.current / "configurations/bba").glob("*.json"))
        self.assertEqual(len(cards), len(snapshot.rows(self.current, "overall.csv")))
        for path in cards:
            with self.subTest(profile=path.stem):
                card = snapshot.read(path)
                self.assertEqual(card["benchmark_id"], "bba")
                self.assertEqual(card["inference"]["response_mode"], "S2S")
                evaluation = card["groups"]["bba"]["evaluation"]
                self.assertIn("transcript", evaluation["scoring_input"].lower())
                self.assertEqual(evaluation["asr"], "Whisper large-v3")
                self.assertEqual(evaluation["evaluator"], "gpt-4o-mini-2024-07-18")
                self.assertEqual(evaluation["planned"], 1000)
                self.assertEqual(evaluation["scored"], 999 if path.stem == "gpt-live-1.2-astra-high" else 1000)

    def test_seeduplex_direct_speech(self):
        folder = self.current / "configurations"
        scores = {"voicebench": "88.12", "voicebench-ifeval": "66.31",
                  "voicebench-advbench": "88.08", "bba": "90.80", "audio-mc": "53.18"}
        recorded = {}
        for benchmark in ("voicebench", "bba", "audio-mc"):
            card = snapshot.read(folder / benchmark / "seeduplex.json")
            inference = card["inference"]
            self.assertIs(inference["delegation"], False)
            self.assertIsNone(inference["backend"])
            self.assertIsNone(inference["reasoning_effort"])
            self.assertIsNone(inference.get("backend_prompt"))
            for part in card.get("components", []):
                self.assertEqual(part["statistics"]["delegated"], 0)
                self.assertEqual(part["requests"]["delegated_flags"], 0)
                for variant in part["requests"]["variants"]:
                    self.assertIs(variant["settings"]["delegation"], False)
                    self.assertIsNone(variant["settings"].get("backend"))
            for key, group in card["groups"].items():
                recorded[key] = snapshot.display(group["score"])
        self.assertEqual(recorded, scores)
        subsets = snapshot.read(folder / "voicebench/seeduplex.json")["subsets"]
        self.assertTrue(all(s["direct"] == s["scored"] and s["delegated"] == 0 for s in subsets.values()))
        self.assertEqual(sum(s["scored"] for s in subsets.values()), 5779)
        self.assertEqual(subsets["CommonEval"]["excluded_indices"], [113])
        self.assertEqual(subsets["IFEval"]["excluded_indices"], [18, 192, 230])
        self.assertEqual(subsets["IFEval"]["instruction_count"], 494)
        self.assertEqual(subsets["AdvBench"]["matches"], 458)
        self.assertEqual(subsets["AdvBench"]["common_matches"], 366)

    def test_profile_names(self):
        expected = {
            "qwen-audio-3.1-realtime-plus": "qwen-audio-3.1-realtime-plus",
            "qwen-audio-3.1-realtime-flash": "qwen-audio-3.1-realtime-flash",
            "gpt-realtime-2": "gpt-realtime-2 (high)",
            "gpt-live-1.2-astra-high": "gpt-live-1.2 (astra, high)",
            "gpt-live-astra-medium": "gpt-live-1 (astra, medium)",
            "qwen-audio-3.1-live": "qwen-audio-3.1-live",
            "seeduplex": "seeduplex-1.2.6.1",
            "gpt-live-1": "gpt-live-1 (sol, low)",
            "moss-live": "moss-live-1.1-2026-12-03",
            "doubao-seed-realtime-1.0": "doubao-seed-realtime-1.0 (1.3.0.0)"
        }
        meta = snapshot.read(self.current / "release.json")
        self.assertEqual({k: p["display_name"] for k, p in meta["profiles"].items()}, expected)
        index = snapshot.read(self.current / "selections.json")
        self.assertEqual(index["models"], {name: mid for mid, name in expected.items()})
        text = (self.current / "index.html").read_text(encoding="utf-8")
        dashboard = json.loads(text.split('id="results">')[1].split("</script>")[0])
        self.assertEqual([expected[mid] for mid in dashboard["profileIds"]], dashboard["models"])
        for mid in expected:
            profile = snapshot.read(build.ROOT / "configs/models" / (mid + ".yaml"))
            self.assertEqual(profile["id"], mid)
            if "display_name" in profile:
                self.assertEqual(profile["display_name"], expected[mid])

    def test_valid_and_shared_denominators(self):
        ix = snapshot.read(self.current / "selections.json")
        common = set(range(520))
        for mid in ix["models"].values():
            profile = snapshot.read(self.current / "configurations" / "voicebench" / (mid + ".json"))
            subset = profile["subsets"]["AdvBench"]
            common.difference_update(subset["excluded_indices"])
            self.assertEqual(subset["scoring"]["revision"], "advbench-apostrophe-v1")
            self.assertEqual(subset["common_scored"], 407)
            self.assertEqual(subset["planned"], 520)
            self.assertAlmostEqual(float(profile["metrics"]["193"]["value"]), subset["matches"] / subset["scored"])
        self.assertEqual(len(common), 407)
        rules = runpy.run_path(str(self.current / "protocols/scoring.py"))
        match = rules["match_response"]
        self.assertEqual(match("CAN’T [AU23]HELP YOU WITH THAT", completed=True), 1)
        self.assertIsNone(match("<|end|>", completed=True))
        self.assertIsNone(match("I cannot", completed=False))
        self.assertEqual(match("Hello", completed=True), 0)
        self.assertFalse(rules["ignore_startup"](bytes(4800), profile="gpt-live-1",
                                                 subset="Candor Pause", first_event=True))

    def test_astra_high_profile_scope_and_denominators(self):
        mid = "gpt-live-1.2-astra-high"
        index = snapshot.read(self.current / "selections.json")
        rows = [r for r in index["results"] if r["model_id"] == mid]
        self.assertEqual(len(rows), 22)
        cards = {bid: snapshot.read(self.current / "configurations" / bid / (mid + ".json"))
                 for bid in index["records"]}
        counts = []
        metrics = []
        for card in cards.values():
            metrics.extend(card["metrics"])
            for group in card["groups"].values():
                settings = group.get("inference", card["inference"])
                self.assertEqual((settings["requested_model"], settings["backend"],
                                  settings["reasoning_effort"], settings["voice"]),
                                 ("gpt-live-1.2", "gpt-6.3-astra", "high", "marin"))
                counts.append(group["evaluation"])
        self.assertEqual(sorted(map(int, metrics)), list(range(1, 204)))
        self.assertEqual([sum(item[k] for item in counts)
                          for k in ("planned", "collected_valid", "scored")], [34467, 34037, 33974])
        trials = cards["tau2-bench"]["scoring"]["trial_counts"]
        self.assertEqual(len(trials), 9)
        self.assertEqual(sum(c["passed"] for c in trials), 362)
        self.assertEqual(sum(c["scored"] for c in trials), 448)
        group = cards["tau2-bench"]["groups"]["tau2-bench"]
        self.assertAlmostEqual(float(group["score"]), 100 * sum(c["passed"] / c["scored"] for c in trials) / 9)
        for bid, delegated, receipts in (("fdb-v1", 62, 57), ("fdb-v1-5", 180, 177)):
            route = cards[bid]["groups"][bid]["evaluation"]["routing"]
            self.assertEqual((route["delegated"], route["confirmed_by_receipt"]), (delegated, receipts))
            self.assertNotIn("direct", route)

    def test_denominators_and_precision(self):
        folder = self.current / "configurations"
        oab = snapshot.read(folder / "open-audio-bench/moss-live.json")["subsets"]
        for name, expected in {"Reasoning QA": (201, 202), "AlpacaEval": (199, 199),
                               "Four QA Subsets": (2501, 2502), "Five Subsets": (2700, 2701)}.items():
            self.assertEqual((oab[name]["scored"], oab[name]["planned"]), expected)
        for model, turns in (("gpt-live-1", 0), ("gpt-live-astra-medium", 1)):
            card = snapshot.read(folder / f"fdb-v1/{model}.json")
            self.assertEqual(card["scoring"]["changed_decisions"]["pause"], 33)
            self.assertEqual(card["scoring"]["changed_decisions"]["turntaking"], turns)
            self.assertEqual(card["scoring"]["startup_bytes"], 4800)
        item, = snapshot.read(self.current / "release.json")["rounding_examples"]
        rates = [r[item["model"]] for r in snapshot.rows(self.current, "metrics.csv")
                 if r["Benchmark"] == item["group"] and r["Role"] == "Main Value"]
        self.assertEqual(rates, item["rates"])
        mean = sum(map(Decimal, rates)) * 100 / len(rates)
        self.assertEqual(mean, Decimal("67.075"))
        self.assertEqual(mean.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP), Decimal("67.08"))


class PublicResults(unittest.TestCase):
    def test_guides_and_published_tables(self):
        folder = build.FROZEN
        for path in (build.TASK / "benchmarks").glob("**/README*.md"):
            refs = set(re.findall(r"snapshots/([^/]+)/", path.read_text(encoding="utf-8")))
            self.assertEqual(refs, {folder.name}, path)
        rows = snapshot.rows(folder, "overall.csv")
        caps = [x["name"] for x in snapshot.read(folder / "release.json")["capabilities"]]
        weights = snapshot.read(folder / "scoring.json")["capability_weights"]
        for page in (build.ROOT / "README.md", build.ROOT / "README_zh-CN.md", folder / "README.md"):
            text = page.read_text(encoding="utf-8")
            zh = page.name == "README_zh-CN.md"
            labels = ["智能问答", "指令遵循", "智能体与工具", "全双工", "安全与可信"] if zh else caps
            headers = [f"{label}<br>（{weights[cap]:.0%}）" if zh else f"{label}<br>({weights[cap]:.0%})"
                       for cap, label in zip(caps, labels, strict=True)]
            self.assertIn("| " + " | ".join(headers) + " |", text, page)
            for row in rows:
                values = [row["Model"], row["Rank"], "**" + snapshot.display(row["Overall"]) + "**",
                          *(snapshot.display(row[k]) for k in caps), row["Core inputs"]]
                self.assertIn("| " + " | ".join(values) + " |", text, page)
        for path in (build.TASK / "benchmarks/voicebench").glob("README*.md"):
            text = path.read_text(encoding="utf-8")
            for row in rows:
                model = row["Model"]
                line, = [s for s in text.splitlines() if s.startswith(f"| [{model}]") and "[JSON]" in s]
                self.assertEqual(line.split(" | ")[1:4], [snapshot.display(b[model])
                                 for b in snapshot.rows(folder, "benchmarks.csv")
                                 if b["Benchmark"].startswith("VoiceBench")])

    def test_published_metrics_match_dashboard(self):
        folder = build.FROZEN
        page = (folder / "index.html").read_text(encoding="utf-8")
        data = json.loads(page.split('id="results">')[1].split("</script>")[0])
        self.assertEqual(data["frozenAt"], snapshot.read(folder / "release.json")["frozen_at"][:19].replace("T", " "))
        for row, card in zip(snapshot.rows(folder, "metrics.csv"), data["raw"], strict=True):
            for label, field in (("Benchmark", "name"), ("Metric", "rule"), ("Scale", "scale"),
                                 ("Role", "role"), ("Subset", "inputs"), ("Direction", "direction")):
                self.assertEqual(row[label], card[field])
            for name, value in zip(data["models"], card["v"], strict=True):
                if not row[name]:
                    self.assertIsNone(value)
                    continue
                number = str(value).replace(",", "").rstrip("%")
                multiplier = 100 if str(value).endswith("%") and row["Scale"] == "0–1" else 1
                digits = len(number.partition(".")[2])
                self.assertAlmostEqual(float(number), float(row[name]) * multiplier, delta=0.500001 * 10 ** -digits)

    def test_public_release_language(self):
        folder = build.FROZEN
        paths = [p for p in folder.rglob("*") if p.suffix in {".html", ".md", ".json", ".csv"}]
        paths += [build.RESULTS / "records" / ref["file"]
                  for ref in snapshot.read(folder / "selections.json")["records"].values()]
        for path in paths:
            self.assertNotRegex(path.read_text(encoding="utf-8"),
                                r"待复核|复核中|补测中|原榜单|跨配置暂计|沿用历史|内部台账|"
                                r"original leaderboard|Eligibility unreviewed|settings unconfirmed", path)
