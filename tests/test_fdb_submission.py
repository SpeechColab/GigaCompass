"""Run, reduce, validate and locally stage FDB v3 results without network access."""
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from gigacompass.profiles import service_ids
from gigacompass import collection, runstore
from gigacompass.__main__ import main
from gigacompass.contributions import check_files
from gigacompass.datasets import encode, fingerprint
from gigacompass.manifests import read


class RunSubmission(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(os.chdir, Path.cwd())
        os.chdir(tmp.name)
        for target in ("socket.socket.connect", "socket.getaddrinfo", "gigacompass.fdb_run.adapter",
                       "gigacompass.benchmarks.fdb_judge.request"):
            blocker = patch(target, side_effect=AssertionError("Unexpected service access"))
            blocker.start()
            self.addCleanup(blocker.stop)
        self.model = "gpt-live-1"
        self.out = Path("runs/s2s/fdb-v3") / self.model / "demo"
        self.cli("template", "fdb-v3", "--output", "data/demo")
        self.args = ("run", "fdb-v3", "--model", self.model, "--data", "data/demo",
                     "--simulate", "--run-id", "demo")

    def cli(self, *args, reject=False):
        output, error = StringIO(), StringIO()
        with redirect_stdout(output), redirect_stderr(error):
            try:
                status = main(list(map(str, args)))
            except SystemExit as exc:
                if not reject:
                    self.fail(error.getvalue())
                self.assertEqual(exc.code, 2)
                return error.getvalue()
        self.assertFalse(reject, args)
        self.assertEqual(status, 0)
        return output.getvalue().strip()

    def test_round_trip_and_pr_boundary(self):
        self.cli(*self.args, "--all")
        before = {p: p.read_bytes() for p in self.out.rglob("*") if p.is_file()}
        ident = self.cli("export", "--run", self.out)
        self.assertEqual(self.cli("export", "--run", self.out), ident)
        self.assertEqual(before, {p: p.read_bytes() for p in self.out.rglob("*") if p.is_file()})
        path = Path("runs/exports") / (ident + ".json")
        package = read(path)
        self.assertEqual(self.cli("check", path), ident)
        self.assertEqual(package["coverage"]["valid"], 2)
        self.assertEqual(package["origin"], "simulation")
        self.assertIsNone(package["metrics"]["semantic_pass_at_1"])
        self.assertEqual(package["metrics"]["simulated_pass_at_1"], 0.5)
        self.assertEqual(package["review_status"], "pending")
        self.assertFalse(package["eligible_for_leaderboard"])
        for fragment in ("demo-1", "demo-2", "system_prompt", "lamp", "products", ".wav",
                         "transport", '"reason"', "checks", str(Path.cwd()), "run_id"):
            self.assertNotIn(fragment, path.read_text())
        inbox = Path(self.cli("import", path))
        self.assertEqual(inbox, Path("runs/pending") / path.name)
        self.assertEqual(self.cli("import", path), str(inbox))
        self.assertEqual(inbox.read_bytes(), path.read_bytes())
        self.assertIn("local only", self.cli("check", path, "--for-pr", reject=True))
        self.assertIn("local only", self.cli("prepare-pr", ident, reject=True))
        with self.assertRaisesRegex(ValueError, "local only"):
            check_files([("submissions/s2s/" + path.name, path.read_bytes())], results_only=True)
        self.cli("prepare-pr", "../exports/" + ident, reject=True)
        self.cli("import", path, "--inbox", "submissions/s2s", reject=True)
        self.assertFalse(Path("submissions").exists())
        self.assertFalse(Path("results").exists())
        inbox.write_text("{}")
        self.cli("import", path, reject=True)
        self.assertEqual(inbox.read_text(), "{}")

    def test_all_registered_audio_models(self):
        for model in service_ids():
            with self.subTest(model=model):
                self.cli("run", "fdb-v3", "--model", model, "--data", "data/demo",
                         "--simulate", "--all", "--run-id", "demo")
                out = self.out.parent.parent / model / "demo"
                ident = self.cli("export", "--run", out)
                path = Path("runs/exports") / (ident + ".json")
                self.assertEqual(self.cli("check", path), ident)
                package = read(Path(self.cli("import", path)))
                self.assertEqual(package["model"], model)
                self.assertEqual(package["metrics"]["simulated_pass_at_1"], 0.5)
                self.assertEqual(package["metrics"]["judged"], 2)
                self.cli("prepare-pr", ident, reject=True)

    def test_limit_adjustments_and_package_tampering(self):
        self.cli(*self.args, "--limit", 1)
        Path("counts.json").write_text('{"retried":1}')
        dest = Path("reduced.json")
        options = ("export", "--run", self.out, "--adjustments", "counts.json", "--output", dest)
        self.cli(*options)
        self.cli(*options, reject=True)
        self.assertEqual(read(dest)["settings"]["available"], 2)
        self.assertEqual(read(dest)["coverage"]["planned"], 1)
        self.assertEqual(read(dest)["adjustments"]["retried"], 1)
        for key, value in (("origin", "provider"), ("origin", "replay"),
                           ("settings.provider", "unknown"), ("settings.available", 0),
                           ("settings.judge", "other"), ("settings.token", "private"),
                           ("settings.judge_temperature", 1), ("settings.delegate", True),
                           ("coverage.valid", 0), ("metrics.simulated_pass_at_1", 0.125),
                           ("metrics.semantic_pass_at_1", 1), ("adjustments.retried", 2),
                           ("eligible_for_leaderboard", True), ("review_status", "approved")):
            with self.subTest(key=key):
                package = read(dest)
                parent, sep, child = key.partition(".")
                if sep:
                    package[parent][child] = value
                else:
                    package[key] = value
                del package["package_id"]
                package["package_id"] = fingerprint(package)
                Path("tamper.json").write_text(encode(package))
                self.cli("check", "tamper.json", reject=True)
                self.cli("import", "tamper.json", reject=True)
        self.assertFalse(Path("runs/pending").exists())

    def test_incomplete_or_changed_source(self):
        self.cli(*self.args, "--all")
        self.cli("export", "--run", self.out / "aggregation/summary.json", reject=True)
        self.cli("export", "--run", self.out, "--model", self.model, reject=True)
        for name in ("config.json", "samples.jsonl", "observations.jsonl", "judgments.jsonl",
                     "scores.jsonl", "aggregation/summary.json", "run.json",
                     "evidence/000000.judge-0.json", "evidence/000001.observation.json"):
            with self.subTest(name=name):
                path = self.out / name
                before = path.read_bytes()
                path.unlink()
                self.cli("export", "--run", self.out, reject=True)
                self.assertFalse(path.exists())
                path.write_text("{}\n")
                self.cli("export", "--run", self.out, reject=True)
                path.write_bytes(before)
        self.assertFalse(Path("runs/exports").exists())

    def test_simulated_collection_replay_cannot_be_submitted(self):
        source = Path("recorded").resolve()
        data = Path("fixture").resolve()
        collection.fixture("fdb-v3", data)
        obs, = collection.run("fdb-v3", data / "manifest.jsonl", source, self.model, 1, simulated=True)
        label = dict(id=obs["id"], observation_sha256=obs["observation_sha256"],
                     judge=dict(model="fixture", version="1", rubric="x"),
                     semantic=dict(judge="fixture", version="1", rubric="x", passed=True))
        runstore.jsonl(source / "review/judgments.jsonl", [label])
        self.cli("run", "fdb-v3", "--model", self.model, "--data", data, "--replay-from", source,
                 "--all", "--run-id", "demo")
        self.cli("export", "--run", self.out, "--output", "package.json")
        self.assertEqual(read(Path("package.json"))["origin"], "simulation")
        self.cli("check", "package.json", "--for-pr", reject=True)
