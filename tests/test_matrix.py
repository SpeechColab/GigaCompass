import io
import json
import os
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from gigacompass.__main__ import main
from gigacompass.manifests import discover
from gigacompass.planning import matrix, plan


class Compatibility(unittest.TestCase):
    def setUp(self):
        self.registry = discover()

    @patch.dict(os.environ, {}, clear=True)
    def test_matrix_no_io_or_import(self):
        with patch("socket.getaddrinfo", side_effect=AssertionError), \
                patch("gigacompass.runtime.import_module", side_effect=AssertionError):
            for model in self.registry.entries("model"):
                summary = matrix(self.registry, "s2s", model=model["id"])
                self.assertEqual(len(summary["plans"]), 20)
                if model["id"] != "offline":
                    fdb = next(p for p in summary["plans"] if p["benchmark"] == "fdb-v3")
                    self.assertEqual(fdb["status"], "needs_setup")
                    self.assertTrue(fdb["missing"])
                self.assertTrue(all(p["errors"] for p in summary["plans"] if p["status"] == "unsupported"))

    def test_all_tasks_and_raw_adapter(self):
        sink = io.StringIO()
        with redirect_stdout(sink):
            self.assertEqual(main(["plan", "--model", "offline", "--all-tasks"]), 0)
        result = json.loads(sink.getvalue())
        self.assertGreaterEqual(result["counts"]["compatible"], 2)
        self.assertIn("asr", {p["task"] for p in result["plans"]})
        raw = matrix(self.registry, "asr", provider="local:ASR")
        self.assertEqual(raw["plans"][0]["status"], "unverified")

    def test_new_model_must_match_adapter(self):
        self.registry.add("model", dict(self.registry.resolve("model", "offline"),
                                        id="local-v2", revision="2"))
        self.registry.validate()
        result = matrix(self.registry, "asr", model="local-v2")["plans"][0]
        self.assertEqual(result["status"], "unsupported")
        self.assertIn("adapter revision", str(result["errors"]))

    def test_unknown_task_fails(self):
        with self.assertRaises(ValueError):
            matrix(self.registry, "other", model="offline")
