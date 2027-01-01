"""In-memory service transcripts. No account, external service or live socket is used."""
import asyncio
import base64
from contextlib import asynccontextmanager, redirect_stdout
from io import BytesIO, StringIO
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import wave

from gigacompass.__main__ import main
from gigacompass.demo import silence
from gigacompass.duplex import DuplexProvider
from gigacompass.manifests import discover
from gigacompass.network import status_error
from gigacompass.planning import plan
from gigacompass.protocols import address
from gigacompass.provider import Request, Response
from gigacompass.qwen_live import LiveError
from gigacompass.sessions import Session

from gigacompass.simulation import Service as SimulatedService, tick

PLUS = "qwen-audio-3.1-realtime-plus"
FLASH = "qwen-audio-3.1-realtime-flash"
LIVE = "gpt-live-1"
RT = "gpt-realtime-2"
SEED = "seeduplex"
MOSS = "moss-live"
DOUBAO = "doubao-seed-realtime-1.0"
MODELS = (PLUS, FLASH, LIVE, RT, SEED, MOSS, DOUBAO)
BACKEND = "doubao-seed-2-1-pro-260915"


class Service(SimulatedService):
    def __init__(self, name, delegate=False, error=None, reply=None):
        self.name = name
        super().__init__(dict(discover().resolve("model", name), delegate=delegate), error=error, reply=reply)


REQ = Request("one", silence(16000), "Select a tool.", ({"name": "clock", "parameters": {"type": "object"}},))
EXPECTED = {"function": "clock", "args": {"city": "Tokyo"}}


def adapter(name, delegate=False):
    return DuplexProvider.from_model(dict(discover().resolve("model", name), delegate=delegate))


class ProviderTests(unittest.TestCase):
    def setUp(self):
        self.block = patch("socket.socket.connect", side_effect=AssertionError("Network forbidden"))
        self.block.start()
        self.addCleanup(self.block.stop)

    def run_model(self, service):
        model = adapter(service.name, service.delegate)
        result = asyncio.run(model.run(REQ, connect=service.connect, scheduler=Session(sleep=tick)))
        return model.evidence, result

    def test_wait_for_delegation_before_close(self):
        class Delayed(Service):
            async def ark(self, model, question, request):
                # Let the sender finish all 255 audio frames first.
                while len(self.sent("input_audio_buffer.append")) < 255:
                    await asyncio.sleep(0)
                await asyncio.sleep(0)
                if self.sent("session.close"):
                    raise AssertionError("Ark response would arrive after close")
                return await super().ark(model, question, request)

        evidence, result = self.run_model(Delayed(SEED, delegate=True))
        self.assertEqual(result.calls, (EXPECTED,))
        self.assertEqual(evidence["backend_replies"], 1)

    def test_duplex_routes_plus_ark(self):
        routes = [(name, False) for name in MODELS] + [(SEED, True)]
        for name, delegate in routes:
            with self.subTest(name=name, delegate=delegate):
                s = Service(name, delegate)
                info, result = self.run_model(s)
                self.assertEqual(result.calls, (EXPECTED,))
                self.assertEqual(info["mock_replies"], 1)
                self.assertEqual(info["reported_model"], info["requested"])
                self.assertEqual(info["stage"], "closed")
                self.assertEqual(info["sent_frames"], 255)
                self.assertTrue(s.closed and info["socket_closed"])
                with wave.open(BytesIO(result.audio_wav), "rb") as audio:
                    self.assertEqual(audio.getframerate(), 48000 if name == MOSS else 24000)
                    self.assertEqual(audio.getnframes(), 48)
                if name == MOSS:
                    self.assertEqual(s.writes[0]["action"], "attach_session")
                    self.assertEqual(len(s.sent("playback.chunk.completed")), 1)
                    self.assertEqual(len(s.sent("playback.completed")), 1)
                    self.assertEqual(s.sent("response.create")[0]["response"]["call_ids"], ["abc"])
                    self.assertEqual(len([m for m in s.writes if isinstance(m, bytes) and len(m) == 640]), 255)
                else:
                    frame_type = "session.input_audio.append" if name == LIVE else "input_audio_buffer.append"
                    self.assertEqual(len(base64.b64decode(s.sent(frame_type)[0]["audio"])),
                                     960 if name in (RT, LIVE) else 640)
                if name == LIVE:
                    self.assertEqual(s.writes[0]["type"], "session.start")
                    self.assertEqual(info["reported_backend"], "gpt-6.1-sol")
                    self.assertEqual(len(s.sent("response.item.create")), 1)
                elif name in (SEED, DOUBAO):
                    self.assertEqual(s.writes[0]["type"], "session.create")
                    self.assertEqual(len(s.sent("input_audio_buffer.commit")), 1)
                    self.assertEqual(len(s.sent("session.close")), 1)
                    self.assertEqual(s.writes[0]["session"]["model"],
                                     "1.3.0.0" if name == DOUBAO else "1.2.6.1")
                    self.assertFalse(s.sent("response.create"))
                    self.assertEqual(s.ark_requests, [(BACKEND, "time?")] if delegate else [])
                    self.assertEqual(s.sent("conversation.item.create")[0]["items"][0]["call_id"], "abc")
                else:
                    config = s.sent("session.update")[0]["session"]
                    if name == RT:
                        self.assertEqual(config["reasoning"], {"effort": "high"})
                        self.assertEqual(info["reported_reasoning_effort"], "high")
                        self.assertEqual(config["audio"]["input"]["format"]["rate"], 24000)
                    if name in (PLUS, FLASH):
                        self.assertEqual(config["input_audio_format"], "pcm")
                    self.assertEqual(len(s.sent("conversation.item.create")), 1)
                if name not in (SEED, DOUBAO):
                    self.assertEqual(len(s.sent("response.create")), 1)
                self.assertEqual(info["termination"], "session.closed" if name in (MOSS, LIVE, SEED, DOUBAO)
                                 else "client_after_tail")

    def test_realtime_effort_mismatch(self):
        with self.assertRaisesRegex(LiveError, "reasoning_mismatch"):
            self.run_model(Service(RT, error="effort"))

    def test_doubao_native_turns_and_batched_tools(self):
        class Native(Service):
            async def send(self, data):
                if data["type"] == "session.create":
                    self.writes.append(data)
                    self.emit("session.created", session={"id": "session"})
                else:
                    await super().send(data)

            def doubao_turn(self):
                self.emit("response.created", response_id="first")
                self.emit("input_audio_buffer.speech_started")
                self.emit("conversation.item.input_audio_transcription.completed", transcript="user")
                self.emit("response.canceled")
                self.emit("response.created")
                first = dict(call_id="a", name="clock", arguments='{"city":"Tokyo"}')
                second = dict(first, call_id="b", arguments={"city": "Osaka"})
                self.emit("response.function_call_arguments.done", items=[first, second])
                self.emit("response.function_call_arguments.done", **first)
                self.emit("response.output_text.delta", delta="answer")
                self.emit("response.done", response_id="last", usage={})

        service = Native(DOUBAO)
        info, result = self.run_model(service)
        self.assertIsNone(info["reported_model"])
        self.assertEqual(info["delegation"], "direct")
        self.assertEqual(result.text, "answer")
        self.assertEqual([e.get("event") for e in info["timeline"] if e["kind"] == "received"],
                         ["interrupt", "tool", "tool", "transcript"])
        self.assertEqual(result.calls, (EXPECTED, dict(EXPECTED, args={"city": "Osaka"})))
        outputs = [message["items"][0] for message in service.sent("conversation.item.create")]
        self.assertEqual([item["call_id"] for item in outputs], ["a", "b"])
        for output in outputs:
            self.assertEqual((output["role"], output["content"][0]["type"]), ("tool", "input_text"))
        self.assertFalse(service.sent("response.create"))
        self.assertEqual(service.writes[0]["session"]["tools"][0]["type"], "function")

    def test_doubao_drains_speech_without_tools(self):
        class Speaking(Service):
            def doubao_turn(self):
                self.emit("response.created")

            async def send(self, data):
                await super().send(data)
                if data["type"] == "input_audio_mute.commit":
                    self.emit("response.output_text.delta", delta="final")
                    self.emit("response.output_audio.delta", delta="AAA=")
                    self.emit("response.done")

        service = Speaking(DOUBAO)
        result = asyncio.run(adapter(DOUBAO).run(Request("one", silence(16000), "Answer."),
                                                 connect=service.connect, scheduler=Session(sleep=tick)))
        session = service.writes[0]["session"]
        self.assertNotIn("tools", session)
        self.assertEqual(session["audio"], {
            "input": {"format": {"type": "pcm", "rate": 16000}},
            "output": {"format": {"type": "pcm_s16le", "rate": 24000},
                       "voice": "zh_female_vv_jupiter_bigtts"}})
        self.assertEqual(result.text, "final")
        self.assertEqual(result.audio_wav[-2:], bytes(2))
        self.assertEqual([m["type"] for m in service.writes[-2:]], ["input_audio_mute.commit", "session.close"])

    def test_doubao_rejects_bad_calls_and_session_failures(self):
        for items in ([], {}, [None], [dict(call_id="a", name="clock", arguments="{")]):
            class BadCall(Service):
                def doubao_turn(self):
                    self.emit("response.function_call_arguments.done", items=items)

            with self.subTest(items=items), self.assertRaisesRegex(LiveError, "malformed_call"):
                self.run_model(BadCall(DOUBAO))

        class Failed(Service):
            def doubao_turn(self):
                self.emit("session.failed", error=dict(message="private"))

        with self.assertRaisesRegex(LiveError, "^service_error$"):
            self.run_model(Failed(DOUBAO))
        with self.assertRaisesRegex(ValueError, "pinned model"):
            config = discover().resolve("model", DOUBAO)
            DuplexProvider.from_model(dict(config, model="1.2.6.1"))

    def test_each_model_fails_closed(self):
        for name in MODELS:
            for fault, category in [("deny", "authentication"), ("early", "premature_close"),
                                    ("rate", "rate_limited"), ("mismatch", "model_mismatch"),
                                    ("conflict", "conflicting_call_id")]:
                with self.subTest(name=name, fault=fault):
                    s = Service(name, error=fault)
                    with self.assertRaisesRegex(LiveError, category):
                        self.run_model(s)
                    self.assertTrue(s.closed)
        with self.assertRaisesRegex(LiveError, "backend_mismatch"):
            self.run_model(Service(LIVE, error="backend"))

    def test_preflight_and_service_addresses(self):
        registry = discover()
        spec = registry.resolve("benchmark", "fdb-v3", "s2s")
        for name in MODELS:
            model = adapter(name)
            with patch.dict(os.environ, {}, clear=True):
                report = plan(registry, spec, model=name)
                self.assertEqual(report["environment"], report["missing"])
                self.assertNotIn("ARK_API_KEY", report["environment"])
                self.assertEqual("BAILIAN_WORKSPACE_ID" in report["environment"], name in (PLUS, FLASH))
                uri = address(model.protocol, model.model, "workspace")
                self.assertTrue(uri.startswith("wss://"))
                if name in (PLUS, FLASH, MOSS, RT):
                    self.assertTrue(uri.endswith("?model=" + model.model))
                self.assertFalse(plan(registry, registry.resolve("benchmark", "speech-fc", "s2s"),
                                      model=name)["static_checks_passed"])
        self.assertEqual(str(status_error(429)), "rate_limited")
        self.assertEqual(str(status_error(403)), "authentication")

    def test_mocked_cli_to_strict_verdict(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "one.wav").write_bytes(REQ.audio_wav)
            row = dict(id="one", fields=dict(system_prompt=REQ.prompt, tools=REQ.tools),
                       target={"expected_tool_calls": [EXPECTED]}, media=[{"path": "one.wav"}])
            (root / "records.jsonl").write_text(json.dumps(row))
            opts = ["--benchmark", "fdb-v3", "--data-root", str(root / "data")]
            with redirect_stdout(StringIO()):
                self.assertEqual(main(["prepare", *opts, "--source-dir", str(root)]), 0)
            original = DuplexProvider.run
            for name in MODELS:
                service = Service(name)

                async def run(instance, req):
                    return await original(instance, req, connect=service.connect, scheduler=Session(sleep=tick))

                names = ["DASHSCOPE_API_KEY", "BAILIAN_WORKSPACE_ID", "OPENAI_API_KEY",
                         "MOSS_API_KEY", "VOLCENGINE_SPEECH_API_KEY"]
                with patch.dict(os.environ, dict.fromkeys(names, "sentinel"), clear=True), \
                     patch.object(DuplexProvider, "run", run), \
                     patch("gigacompass.planning.find_spec", return_value=True), \
                     redirect_stdout(StringIO()) as output:
                    self.assertEqual(main(["evaluate", *opts, "--model", name, "--limit", "1"]), 0)
                    report = json.loads(output.getvalue())
                    self.assertTrue(report["overall"]["exact_calls"])
                    self.assertFalse(report["eligible_for_leaderboard"])
                    self.assertNotIn("sentinel", output.getvalue())
                    self.assertNotIn("Tokyo", str(service.writes[0]))


    def test_real_transport_construction_with_fake_http(self):
        """Exercise the HTTP boundary with a fake client even when aiohttp is absent."""
        from types import SimpleNamespace
        from gigacompass.network import open_socket

        seen = []

        class Client:
            def __init__(self, **options):
                self.options = options

            async def __aenter__(self):
                return self

            async def __aexit__(self, *args):
                return None

            @asynccontextmanager
            async def ws_connect(self, url, headers, **kwargs):
                seen.append((url, headers))
                yield object()

            @asynccontextmanager
            async def post(self, url, **kwargs):
                seen.append((url, kwargs["headers"]))

                async def reply(**args):
                    return {"status": "completed"}

                yield SimpleNamespace(status=200, json=reply)

        http = SimpleNamespace(ClientTimeout=lambda **opts: None, ClientSession=Client,
                               WSServerHandshakeError=RuntimeError, ClientError=OSError)
        values = dict(OPENAI_API_KEY="a", DASHSCOPE_API_KEY="b", VOLCENGINE_SPEECH_API_KEY="c",
                      ARK_API_KEY="d", BAILIAN_WORKSPACE_ID="space", MOSS_API_KEY="e")

        async def run(name):
            model = adapter(name)
            async with open_socket(model.provider, model.model) as wire:
                if name == SEED:
                    await wire.ark(BACKEND, "time?", REQ)

        with patch.dict(os.environ, values, clear=True), patch.dict("sys.modules", aiohttp=http):
            for name in MODELS:
                asyncio.run(run(name))
        self.assertEqual(len(seen), 8)
        self.assertEqual(seen[0][0], "wss://space.cn-beijing.maas.aliyuncs.com/api-ws/v1/realtime?model=" + PLUS)
        self.assertEqual(seen[1][0], seen[0][0].replace(PLUS, FLASH))
        self.assertEqual(seen[2], ("wss://api.openai.com/v1/live/sessions", {"Authorization": "Bearer a"}))
        self.assertEqual(seen[3][0], "wss://api.openai.com/v1/realtime?model=gpt-realtime-2")
        self.assertEqual(seen[4], ("wss://openspeech.bytedance.com/api/v3/duplex/realtime/dialogue",
                                  {"X-Api-Key": "c"}))
        self.assertEqual(seen[5], ("https://ark.cn-beijing.volces.com/api/v3/responses",
                                  {"Authorization": "Bearer d"}))
        self.assertEqual(seen[7], ("wss://openspeech.bytedance.com/api/v3/realtime", {"X-Api-Key": "c"}))
        self.assertEqual(seen[6][0], "wss://api.mosi.cn/v1/realtime?model=moss-live-1.1-2026-12-03")

    def test_moss_schema_and_tool_names_round_trip(self):
        from gigacompass.tool_trials import ToolRequest

        params = dict(type="object", properties={
            "amount": {"type": "float", "default": 1.5},
            "parts": {"type": "array", "required": ["ok"],
                      "items": {"type": "object", "properties": {"ok": {"type": "bool"}}}},
            "extra": {"type": "any", "default": {"type": "float"}}})
        tools = (dict(name="unit.convert", parameters=params), dict(name="unit_convert", parameters=params))
        original = json.dumps(tools)
        received = []
        request = ToolRequest("case", REQ.audio_wav, REQ.prompt, tools,
                              on_call=lambda cid, call: received.append(call) or "{}")
        call = dict(function="unit_convert_0", args={"amount": 1.5})
        service = Service(MOSS, reply=Response(calls=(call,)))
        result = asyncio.run(adapter(MOSS).run(request, connect=service.connect, scheduler=Session(sleep=tick)))
        sent = service.sent("session.update")[0]["session"]["tools"]
        self.assertEqual([t["name"] for t in sent], ["unit_convert_0", "unit_convert"])
        props = sent[0]["parameters"]["properties"]
        self.assertEqual(props["amount"], {"type": "number", "default": 1.5})
        self.assertNotIn("required", props["parts"])
        self.assertEqual(props["parts"]["items"]["required"], ["ok"])
        self.assertEqual(props["parts"]["items"]["properties"]["ok"]["type"], "boolean")
        self.assertIn("null", props["extra"]["type"])
        self.assertEqual(props["extra"]["default"], {"type": "float"})
        self.assertEqual(json.dumps(tools), original)
        self.assertEqual(received, [dict(call, function="unit.convert")])
        self.assertEqual(result.calls, tuple(received))

    def test_moss_preserves_tool_meaning_without_renaming_qwen_tools(self):
        from gigacompass.protocols import QWEN, session_tools

        names = ("单位换算", "u." + "a" * 60, "u." + "a" * 80)
        request = Request("case", None, "", tuple(dict(name=n, description="Convert") for n in names))
        tools, aliases = session_tools(MOSS, request)
        self.assertEqual([aliases[t["name"]] for t in tools], list(names))
        self.assertRegex(tools[0]["name"], r"^fn_[a-f0-9]{12}$")
        self.assertEqual(tools[0]["description"], "单位换算 - Convert")
        self.assertEqual(tools[1]["name"], names[1].replace(".", "_"))
        self.assertEqual(len(tools[2]["name"]), 64)
        untouched, aliases = session_tools(QWEN, request)
        self.assertEqual([t["name"] for t in untouched], list(names))
        self.assertFalse(aliases)

    def test_moss_session_rejection_reports_phase_without_error_payload(self):
        class Reject(Service):
            async def send(self, data):
                if isinstance(data, dict) and data.get("action") == "session.update":
                    self.emit("error", error={"message": "private server message"})
                else:
                    await super().send(data)

        service = Reject(MOSS)
        with self.assertRaisesRegex(LiveError, "service_error") as caught:
            self.run_model(service)
        self.assertEqual(caught.exception.diagnostic, {"event": "session.update"})
        self.assertFalse(any(isinstance(msg, bytes) for msg in service.writes))

    def test_qwen_incomplete_output_item_needs_matching_final_call(self):
        class Partial(Service):
            def scripted(self):
                self.emit("response.created", response={"id": "r"})
                item = dict(type="function_call", call_id="abc", name="clock", arguments='{"city":')
                self.emit("response.output_item.done", response_id="r", item=item)
                final = dict(item, arguments='{"city":"Tokyo"}')
                final.update(self.reply)
                self.emit("response.done", response=dict(id="r", output=[final], status="completed"))

        service = Partial(PLUS, reply={})
        _, reply = self.run_model(service)
        self.assertEqual(reply.calls, (EXPECTED,))
        self.assertEqual(len(service.sent("conversation.item.create")), 1)
        for changes in ({"arguments": '{"city":'}, {"name": "different"}, {"call_id": "other"}):
            with self.subTest(changes=changes):
                service = Partial(PLUS, reply=changes)
                with self.assertRaisesRegex(LiveError, "malformed_call") as caught:
                    self.run_model(service)
                event = "response.done" if "arguments" in changes else "response.output_item.done"
                self.assertEqual(caught.exception.diagnostic, dict(event=event, argument_chars=8, json_offset=8))
                self.assertFalse(service.sent("conversation.item.create"))

    def test_qwen_partial_arguments_cannot_cross_responses(self):
        class Crossed(Service):
            def scripted(self):
                self.emit("response.function_call_arguments.done", response_id="first",
                          name="clock", call_id="abc", arguments='{"city":')
                item = dict(type="function_call", call_id="abc", name="clock", arguments='{"city":"Tokyo"}')
                self.emit("response.output_item.done", response_id="second", item=item)

        service = Crossed(PLUS, reply=True)
        with self.assertRaisesRegex(LiveError, "malformed_call"):
            self.run_model(service)
        self.assertFalse(service.sent("conversation.item.create"))

    def test_qwen_incomplete_notification_needs_matching_complete_arguments(self):
        class Partial(Service):
            def scripted(self):
                self.emit("response.created", response={"id": "r"})
                self.emit("response.function_call_arguments.done", response_id="r",
                          name="clock", call_id="abc", arguments='{"city":')
                item = dict(type="function_call", call_id="abc", name="clock", arguments='{"city":"Tokyo"}')
                self.emit("response.done", response=dict(id="r", output=[item] if self.reply else [],
                                                          status="completed"))

        service = Partial(PLUS, reply=True)
        _, reply = self.run_model(service)
        self.assertEqual(reply.calls, (EXPECTED,))
        self.assertEqual(len(service.sent("conversation.item.create")), 1)
        missing = Partial(PLUS, reply=False)
        with self.assertRaisesRegex(LiveError, "malformed_call"):
            self.run_model(missing)
        self.assertFalse(missing.sent("conversation.item.create"))

    def test_moss_sequential_calls_share_one_response_id(self):
        class Repeated(Service):
            def scripted(self):
                # A single speech turn can issue several batches of tool calls.
                # Each batch must resume only after the corresponding receipt.
                self.next_call(1)

            def next_call(self, n):
                self.emit("response.function_call_arguments.done", response_id="r",
                          name="clock", call_id=f"call-{n}", arguments='{"city":"Tokyo"}')
                self.emit("response.done", response=dict(id="r", output=[], status="completed"))

            async def send(self, data):
                await super().send(data)
                if isinstance(data, dict) and data.get("action") == "response.create":
                    n = len(self.sent("response.create"))
                    self.emit("conversation.item.created", item=dict(type="function_call_output",
                                                                    call_id=f"call-{n}"))
                    if n < 3:
                        self.next_call(n + 1)

        service = Repeated(MOSS, reply=True)
        _, reply = self.run_model(service)
        self.assertEqual(reply.calls, (EXPECTED,) * 3)
        self.assertEqual([p["response"]["call_ids"] for p in service.sent("response.create")],
                         [["call-1"], ["call-2"], ["call-3"]])

    def test_moss_native_speech_and_tool_lifetimes(self):
        class Native(Service):
            def scripted(self):
                turn = dict(run_id="speech", turn_id=1)
                self.emit("response.created", **turn)
                self.emit("output.transcript.updated", text="Par", **turn)
                self.emit("output.transcript.done", text="Paris", **turn)
                self.emit("session.delegation.updated", task_id="t", sequence=2, status="succeeded")
                self.emit("session.delegation.updated", task_id="t", sequence=1, status="pending")
                self.emit("response.function_call_arguments.done", response_id="tool", **turn,
                          name="clock", arguments='{"city":"Tokyo"}', call_id="abc")
                self.emit("response.done", response=dict(id="tool", output=[], status="completed"))

            async def send(self, data):
                await super().send(data)
                if isinstance(data, bytes):
                    self.sent_frames = getattr(self, "sent_frames", 0) + 1
                    if self.sent_frames == 256:
                        self.emit("response.ended", run_id="speech", turn_id=1, status="completed")

        service = Native(MOSS, reply=True)
        info, reply = self.run_model(service)
        self.assertEqual(reply.text, "Paris")
        self.assertEqual(reply.calls, (EXPECTED,))
        self.assertEqual(len(service.sent("response.create")), 1)
        self.assertEqual(info["delegated_tasks"], 1)
        self.assertGreaterEqual(info["drain_frames"], 1)

    def test_moss_stop_cancels_pending_receipts(self):
        from gigacompass.moss_playback import Playback
        receipts = []

        async def send(kind, **fields):
            receipts.append((kind, fields))

        async def run():
            player = Playback(send)
            key = dict(run_id="r", turn_id=1)
            await player.handle("response.audio.context", dict(key, chunk_id=7), 1)
            await player.handle("pcm", bytes(9600), 1)
            await player.handle("response.audio.stop", key, 1.05)
            await player.advance(3)
            self.assertEqual(len(receipts), 1)
            self.assertEqual(receipts[0][0], "playback.stopped")
            self.assertAlmostEqual(receipts[0][1]["played_audio_ms"], 50, delta=1)

        asyncio.run(run())
