from copy import deepcopy
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from gigacompass.contracts import examples, validate_record
from gigacompass.datasets import fingerprint
from gigacompass.manifests import discover
from gigacompass.submissions import export, receive, validate
from gigacompass.trials import runners, replay


class SubmissionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.registry = discover()
        cls.records = {item["benchmark_id"]: item for item in examples()}

    def test_all_examples(self):
        for name, module in runners().items():
            with self.subTest(name=name):
                report = replay(name, *module.example(name))
                report["predictions"][0]["raw"] = "private-reply"
                obj = export(report, self.registry, "offline", {"url": "private-url"}, adjustments={"audio": 1})
                self.assertNotIn("private-", json.dumps(obj))
                self.assertFalse(obj["eligible_for_leaderboard"])
                self.assertEqual(report["coverage"], obj["coverage"])
                with TemporaryDirectory() as tmp:
                    path = receive(obj, self.registry, Path(tmp))
                    self.assertEqual(path, receive(json.loads(path.read_text()), self.registry, Path(tmp)))
                    self.assertEqual(len(list(Path(tmp).iterdir())), 1)

    def test_forged_packages(self):
        report = replay("bba", *runners()["bba"].example("bba"))
        original = export(report, self.registry, "offline", {})
        for fn in (lambda d: d.update(eligible_for_leaderboard=True),
                   lambda d: d.update(revision="other"), lambda d: d.update(protocol="unknown"),
                   lambda d: d["adjustments"].update(audio=500),
                   lambda d: d["cases"].append(d["cases"][0]),
                   lambda d: d["cases"][0].update(raw="unreviewed"),
                   lambda d: d["cases"][0].update(value=.5),
                   lambda d: d["coverage"].update(valid=2000),
                   lambda d: d["metrics"].update(mean=99)):
            data = deepcopy(original)
            fn(data)
            del data["package_id"]
            data["package_id"] = fingerprint(data)
            with self.assertRaises(ValueError):
                validate(data, self.registry)
        report["metrics"]["mean"] = 12
        with self.assertRaises(ValueError):
            export(report, self.registry, "offline", {})

    def test_composition(self):
        for fn in (lambda r: r["results"][0].update(eligibility="ranked"),
                   lambda r: r["results"][0]["components"][0].update(weight=.9),
                   lambda r: r["results"][0]["components"][0].update(scope=["pause", "pause"]),
                   lambda r: r["runs"][1].update(sample_ids=["a", "a"]),
                   lambda r: [x.update(sample_ids=["a"]) for x in r["runs"]],
                   lambda r: r["runs"][0].update(protocol_id="unknown"),
                   lambda r: r["results"][0].update(value=99),
                   lambda r: r["results"][0].update(model_id="gpt-live-1")):
            record = deepcopy(self.records["fdb-v1"])
            fn(record)
            with self.assertRaises((ValueError, KeyError)):
                validate_record(record)
        record = deepcopy(self.records["speech-fc"])
        record["runs"][0]["adjustments"]["shorter_pauses"] = 500
        with self.assertRaises(ValueError):
            validate_record(record)
