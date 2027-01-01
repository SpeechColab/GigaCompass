"""A plan never imports a provider, contacts a service or prints values."""
import io
import json
import os
import sys
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from gigacompass.__main__ import main
from gigacompass.manifests import discover
from gigacompass.planning import plan


class Plans(unittest.TestCase):
    def setUp(self):
        self.registry = discover()
        self.spec = self.registry.resolve("benchmark", "speech-fc", "s2s")

    @patch.dict(os.environ, {}, clear=True)
    def test_registered_models_and_live_scope(self):
        models = [m for m in self.registry.entries("model") if m["id"] != "offline"]
        self.assertTrue({"gpt-live-1", "seeduplex", "gpt-realtime-2", "moss-live",
                         "qwen-audio-3.1-live", "qwen-audio-3.1-realtime-plus",
                         "qwen-audio-3.1-realtime-flash", "doubao-seed-realtime-1.0"}
                        <= {m["id"] for m in models})
        fdb = self.registry.resolve("benchmark", "fdb-v3", "s2s")
        report = plan(self.registry, fdb, model="qwen-audio-3.1-live")
        self.assertEqual(report["missing"], ["BAILIAN_WORKSPACE_ID", "DASHSCOPE_API_KEY"])
        self.assertFalse(report["static_checks_passed"])
        for model in models:
            report = plan(self.registry, fdb, model=model["id"])
            self.assertTrue(report["missing"])
            self.assertIsNotNone(report["entrypoint"])
            self.assertFalse(report["static_checks_passed"])

    @patch.dict(os.environ, {"VOLCENGINE_SPEECH_API_KEY": "marker",
                             "ARK_API_KEY": " **** "}, clear=True)
    def test_direct_and_delegated(self):
        doubao = "doubao-seed-realtime-1.0"
        direct = plan(self.registry, self.spec, model=doubao)
        self.assertEqual(direct["missing"], [])
        self.assertEqual(list(direct["environment"]), ["VOLCENGINE_SPEECH_API_KEY"])
        with self.assertRaisesRegex(ValueError, "requires the seeduplex"):
            plan(self.registry, self.spec, model=doubao, delegate=True)
        for delegate in (True, False):
            result = plan(self.registry, self.spec, model="seeduplex", delegate=delegate)
            self.assertEqual(result["missing"], ["ARK_API_KEY"] if delegate else [])
            self.assertNotIn("marker", json.dumps(result))
            self.assertEqual("ARK_API_KEY" in result["environment"], delegate)
        with self.assertRaises(ValueError):
            plan(self.registry, self.spec, model="offline", delegate=True)

    def test_capabilities_and_no_import(self):
        with patch("gigacompass.runtime.import_module", side_effect=AssertionError):
            report = plan(self.registry, self.spec, model="offline")
            self.assertIn("tool_calling", str(report["errors"]))
            report = plan(self.registry, self.spec, provider="custom:Adapter")
            self.assertTrue(report["warnings"])
            self.assertNotIn("custom", sys.modules)
            with self.assertRaisesRegex(ValueError, "Unknown model"):
                plan(self.registry, self.spec, model="missing")

    def test_offline_will_not_invoke_unverified_provider(self):
        sink = io.StringIO()
        with patch("gigacompass.__main__.adapter") as adapter, redirect_stderr(sink):
            with self.assertRaises(SystemExit):
                main(["evaluate", "silence", "--task", "asr", "--offline", "--provider", "user:API"])
            adapter.assert_not_called()
        self.assertIn("offline provider", sink.getvalue())

    @patch.dict(os.environ, {}, clear=True)
    def test_collection_is_independent_of_probe(self):
        from gigacompass.planning import matrix
        from gigacompass.collection import SUPPORTED
        with patch("socket.socket.connect", side_effect=AssertionError):
            report = matrix(self.registry, "s2s", model="seeduplex")
            self.assertEqual(report["collection_counts"]["simulation"], len(SUPPORTED))
            selected = {p["benchmark"]: p for p in report["plans"]}
            voice = selected["voicebench"]
            self.assertEqual(voice["status"], "unsupported")
            self.assertIn("--simulate", voice["collection"]["command"])
            self.assertEqual(voice["collection"]["live"], "needs_setup")
            self.assertEqual(selected["fdb-v1-5"]["collection"]["sessions_per_sample"], 2)
            self.assertTrue(selected["audio-mc"]["collection"]["simulation"])
            self.assertEqual(selected["audio-mc"]["collection"]["live"], "needs_setup")
            self.assertEqual(selected["audio-mc"]["collection"]["execution"], "persistent-pcm-v1")
            self.assertEqual(matrix(self.registry, "s2s", model="seeduplex",
                                    delegate=True)["collection_counts"]["simulation"], 2)

    def test_static_model_and_provider_requirements(self):
        self.registry.add("provider", dict(id="acme", version="1", entrypoint="not_imported:Adapter",
                                           capabilities=dict(tool_calling=True, audio_input=True),
                                           auth=dict(api_key_env="ACME_PROVIDER")))
        self.registry.add("model", dict(id="model-one", revision="2026", provider="acme",
                                        model="one", capabilities=dict(tool_calling=False, audio_input=True),
                                        auth=dict(api_key_env="ACME_MODEL")))
        self.registry.validate()
        with patch.dict(os.environ, {"ACME_PROVIDER": " ", "ACME_MODEL": "****"}, clear=True):
            result = plan(self.registry, self.spec, model="model-one")
            self.assertEqual(result["missing"], ["ACME_MODEL", "ACME_PROVIDER"])
            self.assertIn("Missing model capabilities tool_calling", result["errors"])
            self.assertNotIn("not_imported", sys.modules)
            self.assertEqual(result["model_revision"], "2026")

    def test_cli_preflight_and_cached_evaluate(self):
        with tempfile.TemporaryDirectory() as root:
            base = ["--task", "asr", "--benchmark", "silence", "--data-root", root]

            def run(args, expected=0):
                sink = io.StringIO()
                with redirect_stdout(sink):
                    self.assertEqual(main(args), expected)
                return json.loads(sink.getvalue())

            report = run(["plan", *base, "--model", "offline"])
            self.assertFalse(report["cache_present"])
            self.assertFalse(list(Path(root).iterdir()))
            result = run(["prepare", *base, "--example"])
            self.assertTrue(run(["plan", *base, "--model", "offline"])["cache_present"])
            summary = run(["evaluate", *base, "--model", "offline", "--offline"])
            self.assertEqual(summary["overall"]["correct"], 1)
            self.assertEqual(summary["dataset"]["sha256"], result["sha256"])
            self.assertNotIn(root, json.dumps(summary))
            failed = run(["plan", "--benchmark", "voicebench", "--model", "gpt-live-1"], 1)
            self.assertFalse(failed["static_checks_passed"])
            self.assertIn("Catalog only", str(failed["errors"]))
