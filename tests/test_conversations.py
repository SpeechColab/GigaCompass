import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from gigacompass.benchmarks.conversations import example, schedule, interact, Environment
from gigacompass.trials import replay
from gigacompass.provider import Response


class Modes(unittest.TestCase):
    def test_no_carry_or_rubric_leak(self):
        seen = []

        class Actor:
            def generate(self, req):
                seen.append((len(req.history), req.audio_wav))
                return Response(text="ok")

            def assess(self, history, checks, cue):
                return [True, cue]

        with TemporaryDirectory() as tmp:
            for i in ("1", "2"):
                (Path(tmp) / (i + ".wav")).write_bytes(i.encode())
            rows, _ = example("audio-mc")
            report = replay("audio-mc", rows, None, root=Path(tmp), provider=Actor())
        self.assertEqual(seen, [(0, b"1"), (1, b"2")] * 2)
        self.assertEqual(report["metrics"]["apr"], .5)
        self.assertEqual(report["metrics"]["ars"], .75)

    def test_incomplete_excluded(self):
        rows, predictions = example("audio-mc")
        predictions[1]["checks"] = [True]
        result = replay("audio-mc", rows, predictions)
        self.assertEqual(result["coverage"]["excluded"], 1)
        self.assertEqual(result["metrics"]["apr"], 1)

    def test_paired_directions_and_clock(self):
        rows, pred = example("fdb-v1-5")
        timeline = list(schedule(rows[0]["fields"]["schedules"]))
        self.assertEqual([x["at_ms"] for x in timeline], [0, 0, 160, 160, 320, 320])
        self.assertEqual(replay("fdb-v1-5", rows, pred)["metrics"]["score"], 100)
        pred[1]["label"] = "C_RESPOND"
        self.assertEqual(replay("fdb-v1-5", rows, pred)["metrics"]["score"], 75)
        self.assertIsNone(replay("fdb-v1-5", rows, pred[:-1])["metrics"]["score"])
        pred[0]["tracks"] = ["output"]
        with self.assertRaises(ValueError):
            replay("fdb-v1-5", rows, pred)

    def test_tau_idempotence_and_state(self):
        rows, pred = example("tau-voice")
        outcome = replay("tau-voice", rows, pred)
        self.assertEqual(outcome["cases"][0]["calls"], 1)
        self.assertEqual(outcome["metrics"]["task_success"], 1)
        self.assertEqual(outcome["metrics"]["interaction"], 0)
        agent_states = []

        class Agent:
            def respond(self, prompt, history, state, context):
                agent_states.append(state)
                return dict(text="confirmed", actions=pred[0]["actions"])

        saved = interact(rows[0]["scenario"], Agent(), "retail")
        self.assertEqual(len(saved["actions"]), 1)
        self.assertEqual(agent_states, [{}, {"reserved": True}])
        with self.assertRaisesRegex(ValueError, "Conflicting"):
            env = Environment({})
            env.apply(pred[0]["actions"][0])
            env.apply({"call_id": "tool-1", "updates": {}})
