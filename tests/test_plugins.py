import io
import json
from pathlib import Path
import sys
from contextlib import redirect_stdout
import unittest
from unittest.mock import patch

from gigacompass.__main__ import main
from gigacompass.provider import Event

ROOT = str(Path(__file__).resolve().parents[1] / "examples/external")


class Plugins(unittest.TestCase):
    def cli(self, *args):
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(main(["--plugin-root", ROOT, *args]), 0)
        return json.loads(out.getvalue())

    def test_plan_and_evaluate_without_changing_task(self):
        with patch("socket.socket.connect", side_effect=AssertionError):
            result = self.cli("evaluate", "greeting", "--task", "text", "--example",
                              "--model", "hello-local")
            self.assertEqual(result["overall"]["correct"], 1)
            with patch.dict(sys.modules), patch.object(sys, "path", [ROOT, *sys.path]):
                sys.modules.pop("local_energy", None)
                result = self.cli("plan", "--model", "local-asr", "--task", "asr")
                self.assertNotIn("local_energy", sys.modules)
                self.assertEqual(result["counts"]["compatible"], 1)
                result = self.cli("evaluate", "silence", "--task", "asr", "--example",
                                  "--model", "local-asr")
                self.assertEqual(result["overall"]["correct"], 1)
                plugin = sys.modules["local_energy"].EnergyGate()
                self.assertEqual(list(plugin.stream([Event(0, "audio", b"\0\0")])),
                                 [Event(0, "text", "")])
                with self.assertRaises(ValueError):
                    list(plugin.stream([Event(5, "audio", b""), Event(1, "audio", b"")]))

    def test_missing_dependency(self):
        with patch("gigacompass.planning.find_spec", return_value=None):
            plan = self.cli("plan", "--model", "local-asr", "--task", "asr")["plans"][0]
            self.assertEqual(plan["status"], "needs_setup")
            self.assertIn("local_energy", str(plan["errors"]))
