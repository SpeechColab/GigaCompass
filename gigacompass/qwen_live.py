"""Bailian Live front-end only. No background tasks or external tool execution."""
import asyncio
import base64
from collections import Counter
from io import BytesIO
import wave
import hashlib
import json
import os
import re
import time
import uuid

from .audio import convert_wav
from . import profiles
from .provider import Event, Response, wire_tools
from .sessions import Session

MODEL = "qwen-audio-3.1-live"
FRONTEND = profiles.DEFAULTS[profiles.QWEN_LIVE]["frontend"]
VOICE = profiles.DEFAULTS[profiles.QWEN_LIVE]["voice"]
TAIL_MS = 5000


class LiveError(Exception):
    """Expose only a controlled failure category to the report."""


def endpoint(workspace):
    if not re.fullmatch("[a-z0-9][a-z0-9-]{0,62}", workspace):
        raise ValueError("Invalid BAILIAN_WORKSPACE_ID")
    return f"wss://{workspace}.cn-beijing.maas.aliyuncs.com/api-ws/v1/live?model={MODEL}"


class LiveConnection:
    def __init__(self, ws, evidence, voice=VOICE, frontend=FRONTEND):
        self.frontend = frontend
        self.voice = voice
        self.ws = ws
        self.evidence = evidence
        self.started = time.monotonic()
        self.calls = {}
        self.aliases = {}
        self.frames = bytearray()
        self.transcript = []
        self.closing = False
        self.on_call = None

    async def write(self, kind, **body):
        await self.ws.send_json(dict(type=kind, event_id=uuid.uuid4().hex, **body))

    async def read(self):
        event = await self.ws.receive_json()
        kind = event["type"]
        if kind == "error":
            code = str(event.get("error", {}).get("code", ""))
            if re.fullmatch(r"[A-Za-z0-9_.-]{1,48}", code):
                self.evidence["service_code"] = code
            raise LiveError("service_error")
        if "delegation" in kind or kind == "response.event":
            raise LiveError("unexpected_delegation")
        if kind in ("session.usage.updated", "session.closed"):
            seconds = (event.get("usage") or {}).get("seconds")
            if isinstance(seconds, (int, float)):
                self.evidence["usage_seconds"] = seconds
        return event

    async def configure(self, request):
        self.on_call = getattr(request, "on_call", None)
        tools, self.aliases = wire_tools(request)
        settings = dict(model=self.frontend, voice=self.voice, modalities=["text", "audio"],
                        turn_detection={"type": "duplex"}, input_audio_format="pcm",
                        output_audio_format="pcm", instructions=request.prompt,
                        tools=tools)
        await self.write("session.update", session=settings)
        while True:
            event = await self.read()
            if event["type"] == "session.updated":
                reported = (event.get("session") or {}).get("model")
                self.evidence["updated"] = True
                self.evidence["frontend_confirmed"] = reported == self.frontend if reported else None
                if reported and reported != self.frontend:
                    raise LiveError("unexpected_frontend")
                return
            if event["type"] == "session.closed":
                raise LiveError("closed_before_update")

    async def send(self, index, pcm):
        await self.write("session.input_audio.append", audio=base64.b64encode(pcm).decode())
        self.evidence["sent_frames"] += 1

    async def finish_input(self):
        self.closing = True
        await self.write("session.close")

    async def close(self):
        await self.ws.close()

    async def events(self):
        while True:
            event = await self.read()
            kind = event["type"]
            elapsed = int(1000 * (time.monotonic() - self.started))
            if kind == "session.closed":
                self.evidence["closed"] = True
                if not self.closing:
                    raise LiveError("early_close")
                return
            if kind == "session.output_audio.delta":
                data = base64.b64decode(event["delta"], validate=True)
                self.frames.extend(data)
                self.evidence["output_bytes"] += len(data)
                yield Event(elapsed, "audio", data)
            elif kind == "session.output_transcript.delta":
                self.evidence["subtitle_events"] += 1
                self.transcript.append(event["delta"])
                yield Event(elapsed, "transcript", event["delta"])
            elif kind == "session.event":
                sub = event["event"]
                item = sub.get("item") or {}
                if sub.get("type") != "response.output_item.done" or item.get("type") != "function_call":
                    continue
                cid = item["call_id"]
                args = json.loads(item["arguments"])
                if not isinstance(cid, str) or not cid or not isinstance(args, dict):
                    raise LiveError("malformed_call")
                name = item["name"]
                call = dict(function=self.aliases.get(name, name), args=args)
                if cid in self.calls:
                    if self.calls[cid] != call:
                        raise LiveError("conflicting_call_id")
                    continue
                self.calls[cid] = call
                # This connectivity probe never dispatches a real action or a background model.
                await self.write("session.item.create", item=dict(
                    type="function_call_output", call_id=cid,
                    output=self.on_call(cid, call) if self.on_call else
                    json.dumps({"status": "simulated", "executed": False})))
                self.evidence.setdefault("callbacks", []).append(
                    dict(number=len(self.calls), elapsed_ms=elapsed, executed=False))
                self.evidence["mock_replies"] += 1
                yield Event(elapsed, "tool", call)


class QwenLive:
    @classmethod
    def from_model(cls, configuration):
        if (configuration["model"] != MODEL or configuration["revision"] != "frontend-probe-v1"
                or configuration.get("delegate")):
            raise ValueError("Unsupported Live route")
        return cls(**profiles.parameters(configuration))

    def __init__(self, voice=VOICE, frontend=FRONTEND):
        self.frontend = frontend
        self.voice = voice
        self.url = endpoint(os.environ["BAILIAN_WORKSPACE_ID"].strip())
        self.key = os.environ["DASHSCOPE_API_KEY"].strip()
        if self.key in ("", "****"):
            raise ValueError("Missing DASHSCOPE_API_KEY")
        self.evidence = {}

    def generate(self, request):
        return asyncio.run(self.run(request))

    def generate_session(self, request, scheduler):
        return asyncio.run(self.run(request, scheduler=scheduler))

    async def run(self, request, *, scheduler=None):
        import aiohttp
        audio = convert_wav(request.audio_wav, 16000)
        pcm = audio.pcm + bytes(32 * TAIL_MS)
        buffer = BytesIO()
        with wave.open(buffer, "wb") as writer:
            writer.setparams((1, 2, 16000, 0, "NONE", "PCM"))
            writer.writeframes(pcm)
        padded = convert_wav(buffer.getvalue())
        self.evidence = info = dict(requested=MODEL, frontend=self.frontend, voice=self.voice,
                                    updated=False, closed=False, tail_ms=TAIL_MS, usage_seconds=None,
                                    sent_frames=0, output_bytes=0, subtitle_events=0, mock_replies=0,
                                    sent_pcm_sha256=hashlib.sha256(pcm).hexdigest(),
                                    output_rate=24000, stage="connect")
        session = scheduler or Session()
        try:
            async with aiohttp.ClientSession(trust_env=False) as client:
                async with client.ws_connect(self.url, headers={"Authorization": "Bearer " + self.key},
                                             max_msg_size=4 * 1024 * 1024) as ws:
                    conn = LiveConnection(ws, info, self.voice, self.frontend)
                    info["stage"] = "configure"
                    await asyncio.wait_for(conn.configure(request), 12)
                    info["stage"] = "audio"

                    async def connected(offset):
                        return conn

                    await session.play(padded, connected, timeout=len(pcm) / 32000 + 15)
                    info["output_pcm_sha256"] = hashlib.sha256(conn.frames).hexdigest()
                    info["stage"] = "closed"
                    reply = BytesIO()
                    if conn.frames:
                        with wave.open(reply, "wb") as writer:
                            writer.setparams((1, 2, info["output_rate"], 0, "NONE", "PCM"))
                            writer.writeframes(conn.frames)
                    return Response(calls=tuple(conn.calls.values()), text="".join(conn.transcript),
                                    audio_wav=reply.getvalue() or None)
        except aiohttp.WSServerHandshakeError as exc:
            info["http_status"] = exc.status
            raise LiveError("websocket_handshake") from None
        except LiveError:
            raise
        except Exception as exc:
            raise LiveError(type(exc).__name__) from None
        finally:
            info["timeline"] = session.trace
            info["event_counts"] = dict(Counter(e.get("event", e["kind"]) for e in session.trace))
            info["timing_ms"] = {e["kind"]: e["elapsed_ms"] for e in session.trace
                                 if e["kind"] in ("first_packet", "input_end", "complete")}
