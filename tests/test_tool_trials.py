from copy import deepcopy
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from gigacompass.collection import fixture, grade, run
from gigacompass.datasets import encode
from gigacompass.interactions import TASKS
from gigacompass.manifests import read
from gigacompass.tool_trials import Trial, replay
from gigacompass.episodes import program


class ToolTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def sample(self, name):
        folder = self.root / name
        fixture(name, folder)
        data = folder / "manifest.jsonl"
        return data, json.loads(data.read_text().splitlines()[0])

    def test_rehearsal_uses_tool_return_and_is_not_a_measurement(self):
        with patch("gigacompass.collection.adapter", side_effect=AssertionError):
            for name in TASKS:
                data, row = self.sample(name)
                dest = self.root / (name + "-out")
                obs, = run(name, data, dest, "qwen-audio-3.1-live", 1, simulated=True, rehearse=True)
                tracks = obs["tracks"]
                first = tracks[0]["tool_records"][0]
                self.assertEqual(first["call"]["function"], row["fields"]["tools"][0]["name"])
                if name == "async-voice-bench":
                    self.assertIn("pending", first["output"])
                    self.assertEqual(tracks[1]["completed"][0]["output"], {"status": "confirmed"})
                else:
                    self.assertEqual(first["output"], {"status": "confirmed"})
                result = replay(name, row, *program(name, row), tracks)
                self.assertEqual(result["state"], {"reserved": True})
                self.assertEqual(grade(data, dest)["coverage"]["missing"], 1)
                self.assertTrue(read(dest / "settings.json")["simulated"])
                first["output"] = {}
                with self.assertRaises(ValueError):
                    replay(name, row, *program(name, row), tracks)

    def test_one_trial_per_row_and_no_reordered_events(self):
        _, row = self.sample("async-voice-bench")
        action = row["scenario"]["transitions"][0]
        call = {k: action[k] for k in ("function", "args")}
        env = Trial("async-voice-bench", row)
        reply = env.call(0, "t", call, 21)
        self.assertEqual(reply, env.call(0, "t", call, 22))
        with self.assertRaises(ValueError):
            env.call(0, "t", dict(call, args={}), 23)
        with self.assertRaises(ValueError):
            env.call(0, "v", call, 20)
        self.assertEqual(len(env.events), 1)
        env.begin(1, 29)
        self.assertTrue(env.env.state["reserved"])
        self.assertEqual(Trial("async-voice-bench", row).env.state, {})

    def test_check_entire_selection_before_constructing_a_service(self):
        data, row = self.sample("tau-voice")
        row.pop("synthetic")
        other = dict(deepcopy(row), id="other")
        with patch("gigacompass.collection.adapter", side_effect=AssertionError):
            for version in ("fixture-1", "different"):
                other["scenario"]["version"] = version
                data.write_text(encode(row) + "\n" + encode(other))
                with self.assertRaisesRegex(ValueError, "trial IDs"):
                    run("tau-voice", data, self.root / "unused", "qwen-audio-3.1-live", 2, simulated=False)

    def test_explicit_service_path_uses_injected_provider(self):
        data, row = self.sample("tau-voice")
        row.pop("synthetic")
        row["scenario"]["initial"] = {"secret": "private"}
        data.write_text(encode(row))
        from gigacompass.provider import Response

        class Provider:
            evidence = {"used": True}

            def generate(self, request):
                seen.append(request.prompt)
                call = dict(function="reserve_item", args=dict(ticket="demo-1", value="confirmed"))
                self.result = json.loads(request.on_call("ticket", call))
                return Response(text="reply", calls=(call,))

        seen = []
        service = Provider()
        with patch("gigacompass.collection.adapter", return_value=service):
            run("tau-voice", data, self.root / "trial", "qwen-audio-3.1-live", 1, simulated=False)
        self.assertEqual(service.result["status"], "confirmed")
        self.assertNotIn("private", str(seen))
        self.assertNotIn("confirmed", seen[0])
        self.assertIn("confirmed", seen[1])
