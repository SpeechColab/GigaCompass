import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest

from gigacompass.contributions import additions, check_files
from gigacompass.manifests import discover
from gigacompass.scaffold import create
from gigacompass.submissions import export
from gigacompass.trials import replay, runners


class ContributionTests(unittest.TestCase):
    def test_three_contributions(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            previous = Path.cwd()
            try:
                os.chdir(root)
                create("benchmark", "extra", "asr", discover())
                adapter = create("provider", "local-demo", None, discover())
                (adapter / "local_demo.py").write_text("raise AssertionError('must never import')")
                model = root / "configs/models/local-demo.yaml"
                model.parent.mkdir()
                model.write_bytes((adapter / "model.example.yaml").read_bytes())
            finally:
                os.chdir(previous)
            r = replay("bba", *runners()["bba"].example("bba"))
            obj = export(r, discover(), "gpt-live-1", {})
            name = "submissions/s2s/" + obj["package_id"] + ".json"
            files = [(p.relative_to(root).as_posix(), p.read_bytes()) for p in root.rglob("*") if p.is_file()]
            package = [(name, json.dumps(obj).encode())]
            with self.assertRaises(ValueError):
                check_files(files + package)
            with self.assertRaises(ValueError):
                check_files(files, results_only=True)
            self.assertEqual(check_files(package, results_only=True)["packages"], 1)
            result = check_files(files)
            self.assertEqual(result["review"], "pending")
            self.assertEqual(result["bundles"], 2)
            obj["metrics"]["mean"] = 99
            with self.assertRaises(ValueError):
                check_files([(name, json.dumps(obj).encode())])
            with self.assertRaises(ValueError):
                check_files([item for item in files if not item[0].endswith("expected.json")])

    def test_rejects_private_and_invalid_content(self):
        for name, content in (("results/s2s/snapshots/score.json", "{}"),
                              ("configs/models/test.yaml", '{"api_key":"sensitive"}'),
                              ("configs/models/test.yaml", '{"password":"private-value"}'),
                              ("configs/models/test.yaml", '{"id":"test","provider":"absent"}'),
                              ("configs/models/a.yaml", '{"id":"a","id":"b"}'),
                              ("configs/models/../fake.yaml", "{}"),
                              ("configs/providers/unit/a.py", "x = 'sk-" + "x"*20 + "'")):
            with self.assertRaises(ValueError):
                check_files([(name, content.encode())])

    def test_archive_edit_rejected(self):
        with TemporaryDirectory() as tmp:
            def git(*args):
                return subprocess.check_output(["git", "-c", "user.name=Test", "-c",
                                                "user.email=test@example.org", *args], cwd=tmp).decode().strip()
            git("init", "-q")
            file = Path(tmp) / "history"
            file.write_text("frozen")
            git("add", "history")
            git("commit", "-qm", "base")
            base = git("rev-parse", "HEAD")
            file.write_text("overwritten")
            git("commit", "-qam", "edit")
            with self.assertRaises(ValueError):
                list(additions(tmp, base, git("rev-parse", "HEAD")))
