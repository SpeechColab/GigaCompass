import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from gigacompass.profiles import service_ids
from gigacompass.collection import SUPPORTED, TOOLS, fixture, grade, run
from gigacompass.datasets import encode
from gigacompass.manifests import discover, read
from gigacompass.qwen_live import LiveError
from gigacompass.submissions import export
from gigacompass.trials import runners


class CollectionTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.out = self.root / "private"

    def example(self, name):
        folder = self.root / name
        fixture(name, folder)
        return folder / "manifest.jsonl"

    def test_simulated_models_never_use_network(self):
        data = self.example("fdb-v3")
        with patch.dict(os.environ, {}, clear=True), patch("socket.socket.connect", side_effect=AssertionError):
            for model in service_ids():
                dest = self.root / model
                obs = run("fdb-v3", data, dest, model, 1, simulated=True)
                self.assertEqual(len(obs[0]["tracks"]), 1)
                report = grade(data, dest)
                self.assertEqual(report["coverage"]["valid"], 1)
                self.assertIsNone(report["metrics"]["semantic_pass_at_1"])
                obj = export(report, discover(), model, read(dest / "settings.json"))
                self.assertEqual(obj["origin"], "simulation")

    def test_missing_and_bound_grades(self):
        for name in SUPPORTED:
            if name in TOOLS:
                continue
            data = self.example(name)
            dest = self.root / (name + "-run")
            obs = run(name, data, dest, "qwen-audio-3.1-live", 1, simulated=True)[0]
            self.assertEqual(grade(data, dest)["coverage"]["missing"], 1)
            item = runners()[name].example(name)[1][0].copy()
            for key in ("tracks", "turns", "mode", "actions", "state", "events"):
                item.pop(key, None)
            item.update(observation_sha256=obs["observation_sha256"],
                        judge=dict(model="fixture", version="1", rubric="v1"))
            path = dest / "judgments.jsonl"
            path.write_text(encode(item))
            self.assertEqual(grade(data, dest, path)["coverage"]["valid"], 1)
            path.write_text(encode(dict(item, observation_sha256="a" * 64)))
            with self.assertRaises(ValueError):
                grade(data, dest, path)

    def test_preflight_and_audio_integrity(self):
        data = self.example("speech-fc")
        with patch("gigacompass.collection.adapter", side_effect=AssertionError):
            with self.assertRaises(ValueError):
                run("speech-fc", data, self.out, "qwen-audio-3.1-live", 1, simulated=False)
        self.assertFalse(self.out.exists())
        obs = run("speech-fc", data, self.out, "qwen-audio-3.1-live", 1, simulated=True)
        self.assertEqual(grade(data, self.out)["coverage"]["valid"], 1)
        (self.out / obs[0]["tracks"][0]["audio"]["path"]).write_bytes(b"changed")
        with self.assertRaises(ValueError):
            grade(data, self.out)
        with self.assertRaises(FileExistsError):
            run("speech-fc", data, self.out, "qwen-audio-3.1-live", 1, simulated=True)

    def test_failed_session_is_not_retried(self):
        data = self.example("fdb-v3")
        with patch("gigacompass.collection.simulate", side_effect=LiveError("fixture")) as f:
            run("fdb-v3", data, self.out, "qwen-audio-3.1-live", 2, simulated=True)
            f.assert_called_once()
        result = grade(data, self.out)["coverage"]
        self.assertEqual((result["errors"], result["missing"]), (1, 1))
