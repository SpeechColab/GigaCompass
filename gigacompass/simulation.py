"""Deterministic service events for exercising registered adapters without network I/O."""
import asyncio
import base64
import json
from contextlib import asynccontextmanager

from .audio import convert_wav
from .duplex import DuplexProvider, wav
from .provider import Response
from .qwen_live import TAIL_MS, LiveConnection
from .profiles import QWEN_LIVE, parameters, supported
from .protocols import LIVE, REALTIME, MOSS, DOUBAO
from .sessions import Session

CALL = dict(type="function_call", call_id="abc", name="clock", arguments='{"city":"Tokyo"}')


class Service:
    """Serve independent handshake, media, duplicate tool signals and terminal events."""
    def __init__(self, config, error=None, reply=None):
        self.reply = reply
        self.protocol = config["provider"]
        self.model = config["model"]
        self.delegate = config.get("delegate", False)
        self.error = error
        self.writes = []
        self.closed = False
        self.inbox = asyncio.Queue()
        self.ark_requests = []

    @asynccontextmanager
    async def connect(self, provider, model):
        try:
            yield self
        finally:
            self.closed = True

    async def ark(self, model, question, request):
        self.ark_requests.append((model, question))
        return dict(model=model, status="completed", output=[CALL])

    def audio_chunk(self):
        if hasattr(self, "clip_index"):
            rate = 48000 if self.protocol == MOSS else 24000
            return b"\x10\x01" * rate
        return bytes(96)

    def doubao_turn(self):
        self.emit("response.created", response_id="r")
        self.emit("response.output_audio.delta", delta=base64.b64encode(self.audio_chunk()).decode())
        items = [dict(CALL)]
        if self.reply is not None:
            if self.reply.text:
                self.emit("response.output_text.delta", delta=self.reply.text)
            items = [dict(type="function_call", call_id=f"tool-{i}", name=call["function"],
                          arguments=json.dumps(call["args"], allow_nan=False))
                     for i, call in enumerate(self.reply.calls)]
        if items:
            self.emit("response.function_call_arguments.done", items=items)
            if self.error == "conflict":
                self.emit("response.function_call_arguments.done", items=[dict(items[0], name="other")])
        self.emit("response.done", usage={})

    def scripted(self):
        if self.reply.text:
            kind = {QWEN_LIVE: "session.output_transcript.delta", LIVE: "session.output_transcript.delta",
                    REALTIME: "response.output_text.delta"}.get(self.protocol, "response.audio_transcript.delta")
            self.emit(kind, delta=self.reply.text)
        for i, call in enumerate(self.reply.calls):
            item = dict(type="function_call", call_id=f"tool-{i}", name=call["function"],
                        arguments=json.dumps(call["args"], allow_nan=False))
            event = dict(type="response.output_item.done", response_id="r", item=item)
            if self.protocol == QWEN_LIVE:
                self.emit("session.event", event=event)
            else:
                self.emit("response.output_item.done", response_id="r", item=item)
        if self.protocol != QWEN_LIVE:
            self.emit("response.completed" if self.protocol == LIVE else "response.done",
                      response=dict(id="r", output=[], status="completed"))

    def emit(self, kind, **body):
        if self.protocol == MOSS:
            event = dict(action=kind, data=body)
        elif self.protocol == LIVE and kind.startswith("response."):
            event = dict(type="response.event", delegation_id="task", event=dict(type=kind, **body))
        else:
            event = dict(type=kind, **body)
        self.inbox.put_nowait(event)

    async def read(self):
        return await self.inbox.get()

    async def close(self):
        self.closed = True

    async def send(self, data):
        self.writes.append(data)
        protocol = self.protocol
        kind = "pcm" if isinstance(data, bytes) else data.get("type", data.get("action"))
        if len(self.writes) == 1:
            if self.error == "deny":
                self.emit("error", error=dict(code="invalid_api_key", message="never print me"))
                return
            if self.error == "drop":
                self.emit("session.closed")
                return
        model = self.model
        if self.error == "mismatch":
            model = "another-version"
        if kind == "attach_session":
            self.emit("session_attached", session_id="id", memory_scope="session", delegation="server")
        elif kind == "session.start":
            responses = data["session"]["delegation"]["responses"]
            backend = "wrong" if self.error == "backend" else responses["model"]
            effort = "wrong" if self.error == "effort" else responses["reasoning"]["effort"]
            self.emit("session.started", session=dict(model=model, delegation=dict(
                type="responses", responses=dict(model=backend, reasoning=dict(effort=effort)))))
        elif kind == "session.update":
            if protocol != MOSS:
                self.emit("session.created", session=dict(model=model))
            session = dict(model=model)
            if protocol == REALTIME and "reasoning" in data["session"]:
                effort = data["session"]["reasoning"]["effort"]
                session["reasoning"] = dict(effort="wrong" if self.error == "effort" else effort)
            self.emit("session.updated", session=session)
        elif kind == "session.create":
            self.emit("session.created", session=dict(model=model))
        elif kind in ("pcm", "input_audio_buffer.append", "session.input_audio.append"):
            if getattr(self, "answered", False):
                return
            self.answered = True
            if self.error == "early":
                self.emit("session.closed")
                return
            if self.error == "rate":
                self.emit("error", error={"code": "rate_limit_exceeded"})
                return
            if protocol == DOUBAO:
                self.doubao_turn()
                return
            if protocol == MOSS:
                self.emit("response.audio.context", run_id="r", turn_id=1, chunk_id=0)
                self.inbox.put_nowait(self.audio_chunk())
                self.emit("response.audio.done", run_id="r", turn_id=1)
            else:
                delta = {LIVE: "session.output_audio.delta", REALTIME: "response.output_audio.delta"}
                self.emit(delta.get(protocol, "response.audio.delta"), delta=base64.b64encode(self.audio_chunk()).decode())
            if self.reply is not None:
                self.scripted()
                return
            call = dict(CALL)
            if self.delegate:
                call.update(name="ask_reasoning_backend", arguments='{"question":"time?"}')
            if protocol == LIVE:
                self.emit("session.delegation.created", delegation_id="task")
            self.emit("response.created", response={"id": "r"})
            if protocol != LIVE:
                self.emit("response.function_call_arguments.done", response_id="r",
                          **{k: v for k, v in call.items() if k != "type"})
            self.emit("response.output_item.done", response_id="r", item=call)
            if self.error == "conflict":
                self.emit("response.output_item.done", response_id="r", item=dict(call, name="other"))
            self.emit("response.completed" if protocol == LIVE else "response.done",
                      response=dict(id="r", output=[call], status="completed"))
        elif kind == "conversation.item.create" and protocol == MOSS:
            self.emit("conversation.item.created", item=data["item"])
        elif kind == "session.close":
            self.emit("session.closed")

    def sent(self, kind):
        return [p for p in self.writes if isinstance(p, dict) and p.get("type", p.get("action")) == kind]


async def tick(delay):
    await asyncio.sleep(0)


class LiveService(Service):
    """The original Live diagnostic uses the JSON socket interface directly."""
    async def receive_json(self):
        return await self.read()

    async def send_json(self, event):
        self.writes.append(event)
        kind = event["type"]
        if kind == "session.update":
            self.emit("session.updated", session={"model": event["session"]["model"]})
        elif kind == "session.input_audio.append" and not getattr(self, "answered", False):
            self.answered = True
            self.emit("session.output_audio.delta", delta=base64.b64encode(self.audio_chunk()).decode())
            if self.reply is not None:
                self.scripted()
            else:
                self.emit("session.event", event=dict(type="response.output_item.done", item=dict(CALL)))
        elif kind == "session.close":
            self.emit("session.closed")


def simulate(config, request, *, reply=None, scheduler=None):
    """Return a response and a clock trace. No credentials or answer key are accepted."""
    clock = scheduler or Session(sleep=tick)

    def attach(wire):
        if scheduler is not None:
            clock.sleep = tick
            clock.clock = lambda: clock.ms / 1000
            def advance(index):
                wire.answered = False
                wire.reply = Response(text=f"Recording {index + 1}")
                wire.clip_index = index
            clock.on_clip = advance
        return wire
    if config["provider"] == QWEN_LIVE:
        info = dict(sent_frames=0, output_bytes=0, mock_replies=0, subtitle_events=0)
        conn = LiveConnection(attach(LiveService(config, reply=reply)), info, **parameters(config))
        audio = convert_wav(request.audio_wav, 16000)
        padded = convert_wav(wav(audio.pcm + bytes(32 * TAIL_MS), 16000))

        async def connect(offset):
            await conn.configure(request)
            return conn

        asyncio.run(clock.play(padded, connect))
        result = Response(calls=tuple(conn.calls.values()), text="".join(conn.transcript) or None,
                          audio_wav=wav(conn.frames, 24000))
    elif supported(config):
        instance = DuplexProvider.from_model(config)
        wire = attach(Service(config, reply=reply))
        result = asyncio.run(instance.run(request, connect=wire.connect, scheduler=clock))
        info = instance.evidence
    else:
        raise ValueError("No synthetic service for this model")
    return result, dict(transport=info, events=clock.trace)


class Rehearsal:
    """Use the model's parser and local tools without constructing a network client."""
    def __init__(self, config):
        self.config = config
        self.evidence = {}

    def generate_session(self, request, scheduler):
        result, trace = simulate(self.config, request, scheduler=scheduler)
        self.evidence = trace["transport"]
        return result

    def generate(self, request):
        calls = ()
        if request.tools and not request.history:
            op = request.tools[0]["name"]
            calls = (dict(function=op, args=dict(ticket="demo-1", value="confirmed")),)
        reply = Response(text="Local rehearsal", calls=calls)
        result, self.evidence = simulate(self.config, request, reply=reply)
        return result
