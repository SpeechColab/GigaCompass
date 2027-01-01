"""Check the public examples as data and exercise the offline release boundaries."""
from contextlib import redirect_stderr, redirect_stdout
from copy import deepcopy
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from gigacompass import batch_report, fdb_report, run_cases
from gigacompass.__main__ import main
from gigacompass.catalog import ROOT
from gigacompass.contributions import check_files
from gigacompass.datasets import encode, fingerprint
from gigacompass.manifests import discover, read
from gigacompass.runner import RUNNERS
from gigacompass.run_submission import export_run, records, reduce_verified, verify_config
from gigacompass.submissions import validate
from gigacompass.trials import runners


class RunPackages(unittest.TestCase):
    def setUp(self):
        self.registry = discover()
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for target in ("socket.socket.connect", "socket.getaddrinfo", "gigacompass.batch_run.adapter",
                       "gigacompass.run_judge.post"):
            guard = patch(target, side_effect=AssertionError("Network or provider access"))
            guard.start()
            self.addCleanup(guard.stop)

    def run_demo(self, name, *selection):
        data = self.root / "data" / name
        runs = self.root / "runs"
        with redirect_stdout(StringIO()), redirect_stderr(StringIO()):
            self.assertEqual(main(["template", name, "--output", str(data)]), 0)
            self.assertEqual(main(["run", name, "--model", "gpt-live-1", "--data", str(data),
                                   "--runs-root", str(runs), "--run-id", "demo", "--simulate", *selection]), 0)
        return runs / "s2s" / name / "gpt-live-1/demo"

    def test_s2s_submission_ignores_unrelated_invalid_task(self):
        folder = self.run_demo("bba", "--all")
        bad = self.root / "tasks/unrelated/task.yaml"
        bad.parent.mkdir(parents=True)
        bad.write_text('{"id":"unrelated","version":"1","inputs":[]}', encoding="utf-8")
        package = self.root / "reduced.json"
        pending = self.root / "pending"

        def cli(*args, error=None):
            err = StringIO()
            with redirect_stdout(StringIO()), redirect_stderr(err):
                argv = ["--plugin-root", str(self.root), *map(str, args)]
                if error is None:
                    self.assertEqual(main(argv), 0)
                else:
                    with self.assertRaises(SystemExit) as exc:
                        main(argv)
                    self.assertEqual(exc.exception.code, 2)
                    self.assertIn(error, err.getvalue())
            return err.getvalue()

        cli("validate", error="Invalid modalities")
        cli("list", "results", "--task", "unknown", error="Unknown task")
        self.assertIn("runs/pending/", cli("list", "results"))
        cli("aggregate", "--run", folder)
        cli("export", "--run", folder, "--output", package)
        cli("check", package)
        cli("import", package, "--inbox", pending)
        # Task isolation must not disable the result-only PR checks.
        cli("prepare-pr", read(package)["package_id"], "--inbox", pending, error="local only")

    def test_output_examples(self):
        catalog = (ROOT / "tasks/s2s/README.md").read_text(encoding="utf-8")
        for name in RUNNERS:
            with self.subTest(benchmark=name):
                src = ROOT / "examples" / name / "output"
                self.assertIn(f"(../../examples/{name}/output/README.md)", catalog)
                for doc in ("README.md", "README_zh-CN.md"):
                    guide = ROOT / "tasks/s2s/benchmarks" / name / doc
                    self.assertIn(f"examples/{name}/output/README.md", guide.read_text(encoding="utf-8"))
                config = read(src / "config.json")
                self.assertEqual(config["benchmark"], name)
                self.assertIs(config["simulated"], True)
                self.assertIs(config["eligible_for_leaderboard"], False)
                samples, obs, grades, scores = [records(src / (k + ".jsonl")) for k in
                                                ("samples", "observations", "judgments", "scores")]
                self.assertTrue(all(r["metadata"]["synthetic"] is True for r in samples))
                self.assertEqual(config["samples_sha256"], fingerprint(samples))
                self.assertEqual(config["planned"], len(samples))
                out = self.root / name
                out.mkdir()
                for row, reply, grade, score in zip(samples, obs, grades, scores, strict=True):
                    self.assertEqual({r["id"] for r in (row, reply, grade, score)}, {row["id"]})
                    self.assertEqual(reply["input_sha256"], fingerprint(row))
                    if name != "fdb-v3":
                        self.assertEqual(grade["observation_sha256"], fingerprint(reply))
                        self.assertEqual(grade["judge"], config["judge"])
                        calculated = runners()[name].score(name, run_cases.native(name, row), grade)
                        self.assertEqual(score, dict(calculated, id=row["id"], groups=row["groups"],
                                                     sample_sha256=fingerprint(row), input_sha256=fingerprint(row)))
                if name == "fdb-v3":
                    summary = fdb_report.publish(out, config, scores, len(obs))
                else:
                    summary = batch_report.publish(out, config, scores, len(obs), len(grades))
                self.assertEqual(read(src / "aggregation/summary.json"), summary)
                for file in ("metrics.csv", "report.md", "subsets.csv", "exclusions.csv"):
                    self.assertEqual((out / "aggregation" / file).read_bytes(),
                                     (src / "aggregation" / file).read_bytes())
                _, settings, origin = verify_config(config, self.registry)
                package = reduce_verified(config, self.registry, settings, origin, samples, obs, grades, scores, summary)
                self.assertEqual(package, read(src / "package.json"))
                self.assertEqual(package["origin"], "simulation")
                self.assertEqual(package["coverage"]["valid"], len(samples))
                for key in ("tracks", "transcript", "system_prompt", "receipt", "scenario", "run_id"):
                    self.assertNotIn(f'"{key}":', encode(package))
                self.assertNotIn(".wav", encode(package))
                path = "submissions/s2s/" + package["package_id"] + ".json"
                with self.assertRaisesRegex(ValueError, "local only"):
                    check_files([(path, encode(package).encode())], results_only=True)

    def test_missing_group_or_pair_stays_missing(self):
        for name in ("voicebench", "open-audio-bench", "duplex-mpe", "hallu-fdb"):
            with self.subTest(name=name):
                folder = self.run_demo(name, "--limit", "1")
                package = export_run(folder, self.registry)
                self.assertEqual(package["coverage"]["valid"], 1)
                self.assertGreater(package["settings"]["available"], 1)
                self.assertIsNone(package["group_scores_100"][name])
                self.assertIn(name, package["missing_groups"])
                self.assertFalse(package["groups_complete"])

    def test_inconsistent_run(self):
        folder = self.run_demo("speech-fc", "--all")
        before = {p: p.read_bytes() for p in folder.rglob("*") if p.is_file()}
        package = export_run(folder, self.registry)
        self.assertEqual(package["group_scores_100"], {"speech-fc": 50})
        self.assertEqual(before, {p: p.read_bytes() for p in folder.rglob("*") if p.is_file()})
        for file in ("scores.jsonl", "observations.jsonl", "judgments.jsonl", "aggregation/summary.json",
                     "evidence/000001.judgment.json", "evidence/000000.observation.json"):
            with self.subTest(file=file):
                p = folder / file
                p.unlink()
                with self.assertRaises((ValueError, FileNotFoundError)):
                    export_run(folder, self.registry)
                self.assertFalse(p.exists())
                p.write_bytes(before[p])
        result = folder / "aggregation/summary.json"
        obj = read(result)
        obj["group_scores_100"]["speech-fc"] = 100
        result.write_text(encode(obj))
        with self.assertRaisesRegex(ValueError, "Summary differs"):
            export_run(folder, self.registry)

    def test_rehashed_inconsistent_package(self):
        package = read(ROOT / "examples/voicebench/output/package.json")
        for change in (
            lambda d: d.update(origin="provider"),
            lambda d: d["settings"].update(judge="local-rules"),
            lambda d: d["settings"].update(asr="custom"),
            lambda d: d["settings"].update(execution="other"),
            lambda d: d["settings"].update(scorer="other"),
            lambda d: d["settings"].update(simulated=False),
            lambda d: d["cases"][0].update(transcript="private"),
            lambda d: d["cases"][0].update(value=0),
            lambda d: d["group_scores_100"].update(voicebench=0),
            lambda d: d["missing_groups"].update(voicebench="unreviewed"),
            lambda d: d.update(groups_complete=False),
            lambda d: d["metrics"].update(qa5=0),
        ):
            data = deepcopy(package)
            change(data)
            del data["package_id"]
            data["package_id"] = fingerprint(data)
            with self.assertRaises(ValueError):
                validate(data, self.registry)
