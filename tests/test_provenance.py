"""Check source resolution independently of collection or model services."""
import json
import unittest
from copy import deepcopy
from unittest.mock import patch

from scripts import build, provenance, snapshot


class SelectionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.folder = build.FROZEN
        cls.groups = list(snapshot.scoring(cls.folder))
        cls.index, cls.selected = provenance.resolve(cls.folder, build.LATEST, cls.groups)

    def test_complete_matrix(self):
        manifest = snapshot.rows(self.folder, "configuration-matrix.csv")
        expected = (
            "Release,Capability,Group,Model,Runner ID,Score,Core inputs,Sample unit,Planned,Valid at collection,"
            "Scored,Sample coverage (%),Ranked subset coverage,Diagnostic subset coverage,Exclusion reason,"
            "Requested model,Session model,Response mode,Voice,Turn detection,Delegation,Backend,Reasoning effort,"
            "Scoring input,ASR,Evaluator,Numerator,Denominator,Denominator unit,Scoring rule,Notes,Page,JSON"
        ).split(",")
        self.assertEqual(list(manifest[0]), expected)
        self.assertTrue(all(len(r) == 33 and None not in r and None not in r.values() for r in manifest))
        self.assertEqual(len({(r["Group"], r["Runner ID"]) for r in manifest}), 220)
        self.assertEqual(len(manifest), 220)
        self.assertEqual(len({(r["Group"], r["Model"]) for r in manifest}), 220)
        self.assertEqual(len(self.index["configurations"]), 200)
        scopes = [c for _, parts in self.selected.values() for c, _, _ in parts]
        self.assertEqual(sum(len(c["inputs"]) for c in scopes), 410)
        self.assertTrue({"Trace", "Run IDs", "Task coverage", "Evidence", "Discrepancy"}.isdisjoint(manifest[0]))

    def test_public_inputs_only(self):
        forbidden = {"run_ref", "run_id", "task_id", "task_metrics", "trace", "audit", "component_audits",
                     "evidence", "artifact_sha256", "summary_sha256"}

        def check(obj):
            self.assertFalse(forbidden.intersection(obj), path)
            if "source_sha256" in obj:
                self.assertIn("upstream", obj, path)  # Public dataset checksum
            return obj

        files = list(build.RESULTS.rglob("*.json"))
        for path in files:
            json.loads(path.read_text(encoding="utf-8"), object_hook=check)
        self.assertEqual({p.name for p in self.folder.glob("*.csv")},
                         {"benchmarks.csv", "core-coverage.csv", "coverage.csv", "metrics.csv",
                          "configuration-matrix.csv", "overall.csv"})

    def test_only_selected_bundles_are_shipped(self):
        root = build.RESULTS / "records"
        self.assertEqual({item["file"] for item in self.index["records"].values()},
                         {p.relative_to(root).as_posix() for p in root.rglob("*.json")})
        self.assertEqual(len(self.index["records"]), 20)
        self.assertEqual(len(self.index["results"]), 220)

    def test_profile_parameters(self):
        for group, _, _ in self.groups:
            _, astra = self.selected[group["id"], "gpt-live-astra-medium"]
            _, doubao = self.selected[group["id"], "doubao-seed-realtime-1.0"]
            settings = astra[0][1]["settings"]
            self.assertEqual((settings["session_model"], settings["backend"], settings["reasoning_effort"]),
                             ("gpt-live-1", "gpt-6-astra", "medium"))
            self.assertEqual(doubao[0][1]["settings"]["session_model"], "1.3.0.0")
            self.assertFalse(doubao[0][1]["settings"]["delegation"])

    def test_selected_configurations(self):
        result, parts = self.selected["fdb-v3", "seeduplex"]
        self.assertEqual(float(result["score"]), 64)
        self.assertEqual(parts[0][1]["settings"]["session_model"], "1.2.6.1")
        for model in ("plus", "flash"):
            for group in ("tau2-bench", "tau-voice", "fdb-v1", "fdb-v1-5", "fdb-v3"):
                _, parts = self.selected[group, "qwen-audio-3.1-realtime-" + model]
                self.assertEqual(parts[0][1]["settings"]["turn_detection"], "smart_turn_v2")
        _, parts = self.selected["fdb-v1", "gpt-realtime-2"]
        self.assertEqual([c["inputs"] for c, _, _ in parts], [[95, 96, 97]])
        self.assertEqual(parts[0][1]["settings"]["reasoning_effort"], "high")
        for name in ("plus", "flash"):
            _, parts = self.selected["multi-talk-bench", "qwen-audio-3.1-realtime-" + name]
            self.assertEqual(parts[0][1]["settings"]["silence_ms"], 800)
        result, _ = self.selected["humdial-fdbench", "qwen-audio-3.1-realtime-flash"]
        self.assertEqual(float(result["score"]), 69.7)

    def test_configuration_integrity(self):
        index = deepcopy(self.index)
        index["configurations"]["bba/gpt-live-1.json"] = "0" * 64
        with self.assertRaises(ValueError):
            provenance.load_card(self.folder, index, "bba", "gpt-live-1")

    def test_reject_tampering(self):
        with self.assertRaises(ValueError):
            provenance.resolve(self.folder, dict(build.LATEST, selections_sha256="0"*64),
                               self.groups)
        for mistake in ("duplicate", "missing", "score", "config", "overlap", "protocol", "missing_file"):
            index = deepcopy(self.index)
            original = provenance.load_locked

            def load(path, expected):
                if path.name == "selections.json":
                    return index
                return original(path, expected)

            rows = index["results"]
            target = rows[0]["components"][0]
            if mistake == "duplicate":
                rows.append(rows[0])
            elif mistake == "missing":
                rows.pop()
            elif mistake == "score":
                rows[0]["score"] = "0"
            elif mistake == "config":
                target["config_id"] = rows[1]["components"][0]["config_id"]
            elif mistake == "protocol":
                target["protocol_id"] = "missing"
            elif mistake == "overlap":
                target["inputs"].append(target["inputs"][0])
            elif mistake == "missing_file":
                index["configurations"].popitem()
            with self.subTest(mistake=mistake), patch.object(provenance, "load_locked", load):
                with self.assertRaises(ValueError):
                    provenance.resolve(self.folder, build.LATEST, self.groups)
