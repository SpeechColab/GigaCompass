import base64
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from gigacompass.benchmarks.fdb_probe import evaluate
from gigacompass.demo import silence
from gigacompass.provider import Request, Response
from gigacompass.qwen_live import LiveConnection, LiveError, FRONTEND, endpoint


class Socket:
    def __init__(self, events):
        self.events = iter(events)
        self.writes = []

    async def receive_json(self):
        return next(self.events)

    async def send_json(self, payload):
        self.writes.append(payload)


class LiveProtocol(unittest.IsolatedAsyncioTestCase):
    async def test_dotted_tool_and_existing_name_do_not_collide(self):
        ws = Socket([dict(type="session.updated")])
        conn = LiveConnection(ws, dict(mock_replies=0))
        req = Request("test", b"", "", (dict(name="currency.convert"), dict(name="currency_convert")))
        await conn.configure(req)
        first, second = ws.writes[0]["session"]["tools"]
        self.assertNotEqual(first["name"], second["name"])
        self.assertRegex(first["name"], r"^[a-zA-Z0-9_-]{1,64}$")
        self.assertEqual(second["name"], "currency_convert")
        ws.events = iter([dict(type="session.event", event=dict(type="response.output_item.done",
                         item=dict(type="function_call", call_id="a", name=first["name"], arguments="{}")))])
        self.assertEqual((await anext(conn.events())).payload["function"], "currency.convert")
        self.assertEqual(req.tools[0]["name"], "currency.convert")

    async def test_tool_round_trip_and_deduplication(self):
        call = dict(type="session.event", event=dict(type="response.output_item.done",
                    item=dict(type="function_call", call_id="one", name="clock", arguments="{}")))
        ws = Socket([dict(type="session.updated", session=dict(model=FRONTEND)),
                     dict(type="session.output_audio.delta", delta=base64.b64encode(b"xx").decode()),
                     call, call, dict(type="session.closed", usage=dict(seconds=2))])
        info = dict(sent_frames=0, output_bytes=0, mock_replies=0)
        conn = LiveConnection(ws, info)
        await conn.configure(Request("one", b"", "hello", (dict(name="clock"),)))
        await conn.send(0, bytes(640))
        events = conn.events()
        self.assertEqual((await anext(events)).kind, "audio")
        self.assertEqual((await anext(events)).kind, "tool")
        await conn.finish_input()
        self.assertEqual([e async for e in events], [])
        self.assertTrue(info["frontend_confirmed"])
        self.assertEqual(info["usage_seconds"], 2)
        self.assertEqual(info["mock_replies"], 1)
        self.assertEqual([e["type"] for e in ws.writes], ["session.update", "session.input_audio.append",
                                                         "session.item.create", "session.close"])
        self.assertEqual(ws.writes[2]["item"]["call_id"], "one")

    async def test_refuse_fallback_delegation_and_unsafe_host(self):
        for response in (dict(type="session.updated", session=dict(model="other")),
                         dict(type="session.delegation.created"), dict(type="error", error={})):
            with self.assertRaises(LiveError):
                await LiveConnection(Socket([response]), {}).configure(Request("one", b"", "test"))
        with self.assertRaises(ValueError):
            endpoint("other.example.org/path")


class Diagnostic(unittest.TestCase):
    def test_mismatch_is_replayable_without_another_call(self):
        with tempfile.TemporaryDirectory() as root:
            root = Path(root)
            wav = silence(16000)
            (root / "a.wav").write_bytes(wav)
            record = dict(id="a", fields=dict(system_prompt="tools", tools=[dict(name="clock", parameters={})]),
                          media=[dict(path="a.wav", sha256=hashlib.sha256(wav).hexdigest())],
                          target=dict(expected_tool_calls=[dict(function="clock", args={"city": "Paris"})]))
            data = root / "records.jsonl"
            data.write_text(json.dumps(record))
            seen = []

            class Local:
                def generate(self, request):
                    seen.append(request)
                    return Response(calls=(dict(function="clock", args={"city": "Rome"}),))

            with self.assertRaisesRegex(ValueError, "limit"):
                evaluate(data, provider=Local(), limit=2)
            report = evaluate(data, provider=Local(), limit=1)
            self.assertEqual(len(seen), 1)
            self.assertNotIn("Paris", str(seen[0]))
            self.assertFalse(report["eligible_for_leaderboard"])
            self.assertFalse(report["overall"]["exact_calls"])
            self.assertEqual(report["overall"]["errors"], 0)
            self.assertIsNone(report["semantic_pass_at_1"])
            saved = root / "report.json"
            saved.write_text(json.dumps(report))
            self.assertEqual(evaluate(data, provider=None, replay=saved, limit=1)["overall"], report["overall"])
            record["id"] = "other"
            data.write_text(json.dumps(record))
            with self.assertRaisesRegex(ValueError, "does not match"):
                evaluate(data, provider=None, replay=saved, limit=1)
