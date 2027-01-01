import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from gigacompass.collection import fixture, grade, inputs, run
from gigacompass.episodes import drive, program
from gigacompass.interactions import Sandbox, replay
from gigacompass.provider import Response


class InteractionTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def cases(self, name, count):
        path = self.root / name
        fixture(name, path)
        return inputs(name, path / "manifest.jsonl", count)

    def test_three_domains_and_private_state(self):
        rows, paths = self.cases("tau2-bench", 3)
        ops = []
        for row, path in zip(rows, paths):
            row.update(target={"answer": "private label"}, scenario={"initial": {"secret": "private db"}})
            def respond(request):
                self.assertNotIn("private", repr(request))
                tool, = request.tools
                ops.append(tool["name"])
                return Response(text="OK", calls=(dict(function=tool["name"],
                                args=dict(ticket="same", value="A")),)), {}

            output = drive({}, "tau2-bench", row, [p.read_bytes() for p in path], respond)
            self.assertEqual(len(output[0][0]["effects"]["events"]), 2)
            self.assertEqual(output[1][0]["effects"]["events"], [])
        self.assertEqual(ops[::2], ["reserve_seat", "reserve_item", "set_plan"])

    def test_callback_order_and_binding(self):
        name = "async-voice-bench"
        (row,), _ = self.cases(name, 1)
        data = self.root / name / "manifest.jsonl"
        out = self.root / "out"
        obs, = run(name, data, out, "qwen-audio-3.1-live", 1, simulated=True)
        tracks = obs["tracks"]
        self.assertEqual(tracks[0]["effects"]["pending"], ["demo-1"])
        self.assertEqual(tracks[1]["effects"]["pending"], [])
        result = replay(row, tracks)
        self.assertEqual([e["kind"] for e in result["events"]], ["dispatch", "callback"])
        self.assertLess(result["events"][0]["ms"], result["events"][1]["ms"])
        grades = out / "grades.jsonl"
        grades.write_text(json.dumps(dict(id=row["id"], observation_sha256=obs["observation_sha256"],
                          judge=dict(model="mock", version="1", rubric="local"), events=[])))
        with self.assertRaisesRegex(ValueError, "overwrite"):
            grade(data, out, grades)
        tracks[0]["effects"]["pending"].clear()
        with self.assertRaisesRegex(ValueError, "Inconsistent"):
            replay(row, tracks)

    def test_no_injected_tool_or_conflicting_retry(self):
        env, step = Sandbox({}), dict(domain="retail")
        def call(op, v):
            return (dict(function=op, args=dict(ticket="t", value=v)),)
        with self.assertRaises(ValueError):
            env.advance(step, call("external", "a"), 100)
        env.advance(step, call("reserve_item", "a"), 200)
        with self.assertRaises(ValueError):
            env.advance(step, call("reserve_item", "b"), 300)

    def test_turn_identity_and_context(self):
        (row,), _ = self.cases("async-voice-bench", 1)
        row["fields"]["agent_context"]["answer"] = "private"
        self.assertNotIn("private", program("async-voice-bench", row)[0])
        row["fields"]["turns"][0]["turn_id"] = "u2"
        with self.assertRaises(ValueError):
            program("async-voice-bench", row)

    def test_dialogue_prompt_isolation(self):
        rows, paths = self.cases("audio-mc", 1)
        prompts = []

        def reply(req):
            prompts.append(req.prompt)
            return Response(text="hello"), {}

        for prompt in ("First conversation", "Second conversation"):
            rows[0]["fields"]["system_prompt"] = prompt
            drive({}, "audio-mc", rows[0], [p.read_bytes() for p in paths[0]], reply)
        self.assertEqual(prompts[2], "Second conversation")
        self.assertIn("hello", prompts[3])
