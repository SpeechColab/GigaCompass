"""Shared clock, lifecycle and tool handling for the duplex diagnostics."""
import asyncio
import base64
from collections import defaultdict
from datetime import date
from hashlib import sha256
from io import BytesIO
import json
import time
import wave

from .audio import convert_wav
from .catalog import ROOT
from .manifests import read, slug
from .moss_playback import Playback
from .network import open_socket
from .protocols import (SEED, DOUBAO, SEED_PROTOCOLS, MOSS, LIVE, QWEN, REALTIME,
                        BACKEND_TOOL, ProtocolError, audio_packet,
                        calls_in, handshake, packet, parse_call, session_tools, tool_output, unpack)
from .provider import Event, Response
from . import profiles
from .qwen_live import LiveError
from .sessions import Session


def wav(pcm, rate):
    out = BytesIO()
    with wave.open(out, "wb") as writer:
        writer.setparams((1, 2, rate, 0, "NONE", "PCM"))
        writer.writeframes(pcm)
    return out.getvalue()


class Exchange:
    def __init__(self, socket, protocol, model, backend, request, info, end_frame, clock=time.monotonic, parameters=None):
        self.socket, self.protocol = socket, protocol
        self.model, self.backend = model, backend
        self.request, self.info = request, info
        self.parameters = profiles.DEFAULTS[protocol] if parameters is None else parameters
        self.tools, self.aliases = session_tools(protocol, request)
        self.calls, self.seen = {}, {}
        self.groups = defaultdict(list)
        self.ack, self.completed, self.resumed = set(), set(), set()
        self.active = set()
        self.backend_idle = asyncio.Event()
        self.backend_idle.set()
        self.output, self.transcript = bytearray(), []
        self.clock = clock
        self.started = clock()
        self.end_frame = end_frame
        self.finishing = False
        self.delegate_lock = asyncio.Lock()
        self.player = Playback(self.write) if protocol == MOSS else None
        self.moss_tasks = {}
        self.moss_text = {}
        self.caption_index = 0
        self.pending_arguments = {}

    async def write(self, kind, **body):
        await self.socket.send(packet(self.protocol, kind, **body))

    def verify_model(self, reported):
        if reported:
            self.info["reported_model"] = reported
            # Permit a dated server snapshot of the requested alias, never another generation.
            if reported != self.model and not (
                    self.protocol in (QWEN, REALTIME, LIVE) and
                    reported.startswith(self.model + "-") and is_date(reported[len(self.model)+1:])):
                raise LiveError("model_mismatch")

    async def configure(self):
        steps = handshake(self.protocol, self.model, self.backend, self.request,
                          tools=self.tools, parameters=self.parameters)
        for outgoing, expected in steps:
            await self.socket.send(outgoing)
            while True:
                try:
                    kind, event = unpack(self.protocol, await self.socket.read())
                except LiveError as exc:
                    if self.protocol == MOSS and expected == "session.updated" and str(exc) == "service_error":
                        raise ProtocolError("service_error", "session.update") from None
                    raise
                if kind not in (expected, "session.created"):
                    raise LiveError("unexpected_handshake")
                session = event.get("session") or event
                self.verify_model(session.get("model"))
                if kind == expected:
                    break
            if self.protocol == LIVE:
                delegation = session.get("delegation") or {}
                responses = delegation.get("responses") or {}
                actual = responses.get("model")
                self.info["reported_backend"] = actual
                if delegation.get("type") != "responses" or actual != self.backend:
                    raise LiveError("backend_mismatch")
                effort = (responses.get("reasoning") or {}).get("effort")
                self.info["reported_reasoning_effort"] = effort
                if effort is not None and effort != self.parameters["delegation"]["reasoning_effort"]:
                    raise LiveError("reasoning_mismatch")
            if self.protocol == REALTIME and "reasoning_effort" in self.parameters:
                effort = (session.get("reasoning") or {}).get("effort")
                self.info["reported_reasoning_effort"] = effort
                if effort is not None and effort != self.parameters["reasoning_effort"]:
                    raise LiveError("reasoning_mismatch")
            if kind == "session_attached":
                mode = event.get("delegation")
                if isinstance(mode, dict):
                    mode = mode.get("type")
                if event.get("memory_scope") != "session" or mode != "server":
                    raise LiveError("attach_mismatch")
                self.info["delegation"] = mode
            self.info["handshake"].append(kind)
        if self.player:
            await self.write("mic_state", enabled=True)
        self.info["stage"] = "audio"

    async def send(self, index, pcm):
        await self.socket.send(audio_packet(self.protocol, pcm))
        self.info["sent_frames"] += 1
        if (self.protocol in SEED_PROTOCOLS and self.end_frame is not None
                and index + 1 == self.end_frame + 25):
            await self.write("input_audio_buffer.commit")
        if self.player:
            await self.player.advance(self.clock())

    async def finish_input(self):
        if self.player:
            await self.player.advance(self.clock())
            # Keep the microphone clock and playback receipts moving while a response
            # is in progress. The session deadline still bounds the whole exchange.
            # Long answers can have PCM queued past the last microphone frame.
            while (self.active or self.player.queue or self.player.pending or self.player.done
                   or self.groups.keys() - self.resumed
                   or any(status not in ("succeeded", "failed", "cancelled")
                          for _, status in self.moss_tasks.values())):
                await asyncio.sleep(.02)
                await self.player.advance(self.clock())
                if self.active or self.groups.keys() - self.resumed:
                    await self.socket.send(bytes(self.info["input_rate"] // 25))
                    self.info["drain_frames"] = self.info.get("drain_frames", 0) + 1
        # A Live response can still issue calls after the last audio frame.
        # Keep the receiver running until it has returned the tool outputs.
        if self.protocol == DOUBAO and self.active:
            # The microphone has stopped. Keep the session alive until speech ends.
            await self.write("input_audio_mute.commit")
        if self.protocol in (LIVE, DOUBAO):
            await asyncio.wait_for(self.backend_idle.wait(), 12)
        # A pending Ark response must be sent before the speech session closes.
        async with self.delegate_lock:
            self.finishing = True
            if self.protocol in (LIVE, MOSS, *SEED_PROTOCOLS):
                await self.write("session.close")

    async def close(self):
        await self.socket.close()
        self.info["socket_closed"] = True

    async def delegate(self, cid, args):
        if not isinstance(args.get("question"), str) or not args["question"].strip():
            raise LiveError("missing_question")
        self.info["backend_requests"] += 1
        body = await self.socket.ark(self.backend, args["question"], self.request)
        self.info["reported_backend"] = body.get("model")
        if body.get("model") != self.backend or body.get("status") != "completed":
            raise LiveError("backend_mismatch")
        texts = []
        for item in body["output"]:
            if item["type"] == "function_call":
                child_id, call = parse_call(item)
                key = (cid, child_id)
                if key in self.calls and self.calls[key] != call:
                    raise LiveError("conflicting_call_id")
                self.calls[key] = call
            if item["type"] == "message":
                texts.extend(p["text"] for p in item["content"] if p["type"] == "output_text")
        if not texts and not any(k[0] == cid for k in self.calls):
            raise LiveError("empty_backend_output")
        output = json.dumps(dict(text="".join(texts), simulated=True, executed=False))
        await self.socket.send(tool_output(SEED, cid, output))
        self.info["backend_replies"] += 1

    async def handle_call(self, item, rid, kind=None):
        cid, name = item.get("call_id"), item.get("name")
        pending = self.pending_arguments.get(cid) if isinstance(cid, str) else None
        if pending and pending[:2] != (rid, name):
            raise ProtocolError("malformed_call", kind)
        try:
            cid, call = parse_call(item, kind)
        except ProtocolError as exc:
            # Qwen may repeat the same call in progressively more complete events.
            # Never guess arguments, invoke the callback, or accept a broken final result.
            if (self.protocol != QWEN or kind not in ("response.function_call_arguments.done",
                                                      "response.output_item.done")
                    or not all(isinstance(v, str) and v for v in (rid, cid, name)) or cid in self.seen):
                raise
            if not pending and len(self.pending_arguments) + len(self.seen) >= 32:
                raise LiveError("tool_limit")
            self.pending_arguments[cid] = (rid, name, exc.diagnostic)
            return
        self.pending_arguments.pop(cid, None)
        call["function"] = self.aliases.get(call["function"], call["function"])
        if cid in self.seen:
            if self.seen[cid] != call:
                raise LiveError("conflicting_call_id")
            return
        if len(self.seen) + len(self.pending_arguments) >= 32:
            raise LiveError("tool_limit")
        self.seen[cid] = call
        if self.protocol == SEED and self.backend:
            if call["function"] != BACKEND_TOOL:
                raise LiveError("unexpected_direct_call")
            async with self.delegate_lock:
                if self.finishing:
                    raise LiveError("late_delegation")
                await self.delegate(cid, call["args"])
        else:
            self.calls[cid] = call
            if self.protocol == LIVE:
                self.info["backend_tool_calls"] += 1
            handler = getattr(self.request, "on_call", None)
            message = tool_output(self.protocol, cid, handler(cid, call)) if handler else tool_output(self.protocol, cid)
            await self.socket.send(message)
            if self.protocol not in SEED_PROTOCOLS:
                # MOSS may reuse a response ID for the next batch in the same turn.
                # Repeated call IDs already returned above, so only a new call can
                # reopen the batch. Wait for a new response.done and fresh receipts.
                if self.player and rid in self.resumed:
                    self.resumed.remove(rid)
                    self.completed.discard(rid)
                    self.groups[rid] = []
                self.groups[rid].append(cid)
        self.info.setdefault("callbacks", []).append(
            dict(number=len(self.seen), frontend=self.protocol, executed=False))
        self.info["mock_replies"] += 1

    async def resume(self):
        for rid, group in self.groups.items():
            if rid in self.resumed or rid not in self.completed:
                continue
            if self.player and not self.ack.issuperset(group):
                continue
            self.resumed.add(rid)
            await self.write("response.create", **({"response": {"call_ids": group}} if self.player else {}))

    async def events(self):
        while True:
            # Realtime transports have no mandatory application-level close acknowledgment.
            if self.protocol in (QWEN, REALTIME):
                try:
                    raw = await asyncio.wait_for(self.socket.read(), timeout=0.5)
                except asyncio.TimeoutError:
                    if self.finishing and not self.active:
                        self.info["termination"] = "client_after_tail"
                        break
                    continue
            else:
                raw = await self.socket.read()
            kind, event = unpack(self.protocol, raw)
            now = self.clock()
            if kind == "session.closed":
                if not self.finishing:
                    raise LiveError("premature_close")
                self.info["termination"] = "session.closed"
                break
            if kind == "session.delegation.created" and self.protocol == LIVE:
                self.info["backend_requests"] += 1
            if kind == "session.delegation.created" and self.protocol != LIVE:
                raise LiveError("unexpected_delegation")
            if self.player:
                await self.player.handle(kind, event, now)
                if kind == "session.delegation.updated":
                    key = event["task_id"]
                    if event["sequence"] > self.moss_tasks.get(key, (-1, None))[0]:
                        self.moss_tasks[key] = event["sequence"], event["status"]
                        self.info["delegated_tasks"] = len(self.moss_tasks)
                if kind in ("output.transcript.updated", "output.transcript.done"):
                    # Updates are full revisions. Only final text belongs in a turn's timeline.
                    token = event.get("run_id") or ("caption", self.caption_index)
                    self.moss_text[token] = event["text"]
                    self.transcript[:] = list(self.moss_text.values())
                    if kind == "output.transcript.done":
                        if not event.get("run_id"):
                            self.caption_index += 1
                        yield Event(round((now - self.started) * 1000), "transcript", event["text"])
                    continue
                if kind.startswith("response.") and "run_id" in event and "turn_id" in event:
                    key = event["run_id"], event["turn_id"]
                    if kind == "response.audio.started" and key not in self.completed:
                        self.active.add(key)
                    if kind in ("response.ended", "response.interrupted"):
                        if event.get("status") == "failed":
                            raise LiveError("response_failed")
                        self.active.discard(key)
                        self.completed.add(key)
                        await self.resume()
            elapsed = round((now - self.started) * 1000)
            if kind in ("pcm", "session.output_audio.delta", "response.audio.delta",
                        "response.output_audio.delta"):
                pcm = event if kind == "pcm" else base64.b64decode(event["delta"], validate=True)
                if len(pcm) % 2:
                    raise LiveError("invalid_pcm")
                self.output.extend(pcm)
                yield Event(elapsed, "audio", pcm)
                continue
            # Nested Responses text is delegation work, not the spoken reply.
            if self.protocol == LIVE and kind == "response.output_text.delta":
                continue
            if kind in ("response.audio_transcript.delta", "response.output_audio_transcript.delta",
                        "session.output_transcript.delta", "response.output_text.delta"):
                self.transcript.append(event["delta"])
                yield Event(elapsed, "transcript", event["delta"])
                continue
            if self.protocol == DOUBAO:
                # The server drives one speaking turn at a time. ASR events do not
                # signal a barge-in, and response IDs can be absent on turn end.
                rid = None
                if kind in ("response.canceled", "response.cancelled"):
                    self.active.clear()
                    self.backend_idle.set()
                    yield Event(elapsed, "interrupt", {})
                    continue
            else:
                if kind in ("response.audio.stop", "input_audio_buffer.speech_started"):
                    yield Event(elapsed, "interrupt", {})
                    continue
                rid = event.get("response_id") or (event.get("response") or {}).get("id")
            # MOSS speech turns have run/turn IDs. Tool callbacks have a separate
            # response ID, which must match response.done and the acknowledged calls.
            if self.player and kind == "response.created" and "run_id" in event and "turn_id" in event:
                rid = event["run_id"], event["turn_id"]
            if kind == "response.created":
                self.active.add(rid)
                self.backend_idle.clear()
            if kind == "conversation.item.created" and self.player:
                item = event["item"]
                if item["type"] == "function_call_output":
                    self.ack.add(item["call_id"])
                    await self.resume()
            if not rid and len(self.active) == 1:
                rid = next(iter(self.active))
            items = calls_in(kind, event, self.protocol)
            if self.pending_arguments and kind in ("response.done", "response.completed"):
                # Check identity before dispatching any tools from the final message.
                identities = [(item.get("call_id"), item.get("name")) for item in items]
                for cid, (response_id, name, diagnostic) in self.pending_arguments.items():
                    if response_id == rid and (cid, name) not in identities:
                        raise ProtocolError("malformed_call", **diagnostic)
            for item in items:
                before = len(self.seen)
                await self.handle_call(item, rid, kind)
                if len(self.seen) != before:
                    yield Event(elapsed, "tool", {})
            if kind in ("response.done", "response.completed"):
                if self.protocol == LIVE:
                    self.info["backend_replies"] += 1
                self.active.discard(rid)
                self.completed.add(rid)
                await self.resume()
                if not self.active:
                    self.backend_idle.set()
        if self.pending_arguments:
            _, _, diagnostic = next(iter(self.pending_arguments.values()))
            raise ProtocolError("malformed_call", **diagnostic)
        if self.active or self.groups.keys() - self.resumed:
            raise LiveError("incomplete_response")
        if self.player and (self.player.pending or self.player.queue):
            raise LiveError("missing_pcm")
        if self.protocol == SEED and self.backend and not self.info["backend_replies"]:
            raise LiveError("missing_delegation")


def is_date(value):
    try:
        return date.fromisoformat(value).isoformat() == value
    except ValueError:
        return False


class DuplexProvider:
    """Registered models select the protocol. The request carries no reference labels."""

    @classmethod
    def from_model(cls, configuration):
        provider = read(ROOT / "configs/providers" / slug(configuration["provider"]) / "provider.yaml")
        return cls(configuration, provider)

    def __init__(self, config, provider):
        if (config.get("revision") != "duplex-probe-v1" or config.get("provider") != provider["id"]
                or config.get("provider_version") != provider["version"]):
            raise ValueError("Unsupported adapter revision")
        self.provider = provider
        self.model = config["model"]
        self.protocol = provider["id"]
        if self.protocol == DOUBAO and (self.model != provider["pinned_model"] or config.get("backend")):
            raise ValueError("Doubao Seed Realtime 1.0 requires its pinned model and direct mode")
        if config.get("delegate") and self.protocol != SEED:
            raise ValueError("Only SeedDuplex supports the optional Ark branch")
        self.parameters = profiles.parameters(config)
        self.backend = self.parameters.get("delegation", {}).get("backend")
        if (self.protocol == LIVE or config.get("delegate")) and not self.backend:
            raise ValueError("Missing backend model")
        self.evidence = {}

    def generate(self, request):
        return asyncio.run(self.run(request))

    def generate_session(self, request, scheduler):
        return asyncio.run(self.run(request, scheduler=scheduler))

    async def run(self, request, *, connect=open_socket, scheduler=None):
        rate = self.provider["input_rate"]
        out_rate = self.provider["output_rate"]
        audio = convert_wav(request.audio_wav, rate)
        # Five seconds of explicit tail plus padding to the next 20 ms boundary.
        pcm = audio.pcm + bytes(rate * 10 + (-len(audio.pcm)) % (rate // 25))
        padded = convert_wav(wav(pcm, rate))
        clock = scheduler or Session()
        self.evidence = info = dict(
            requested=self.model, reported_model=None, backend=self.backend, reported_backend=None,
            delegation="responses" if self.protocol == LIVE else ("ark" if self.backend else "direct"),
            backend_requests=0, backend_replies=0, backend_tool_calls=0, mock_replies=0,
            stage="connect", handshake=[], sent_frames=0, socket_closed=False, termination=None,
            input_rate=rate, output_rate=out_rate, sent_pcm_sha256=sha256(pcm).hexdigest())
        if self.protocol == LIVE:
            info["reasoning_effort"] = self.parameters["delegation"]["reasoning_effort"]
        elif self.protocol == REALTIME and "reasoning_effort" in self.parameters:
            info["reasoning_effort"] = self.parameters["reasoning_effort"]
        try:
            async with connect(self.provider, self.model) as socket:
                channel = Exchange(socket, self.protocol, self.model, self.backend, request, info,
                                   None if getattr(clock, "dynamic", False) else
                                   (len(audio.pcm) + rate // 25 - 1) // (rate // 25),
                                   clock=getattr(clock, 'clock', time.monotonic), parameters=self.parameters)
                info["stage"] = "handshake"
                await asyncio.wait_for(channel.configure(), 12)

                async def configured(offset):
                    return channel

                await clock.play(padded, configured, timeout=len(pcm) / (2 * rate) + 45)
                info.update(stage="closed", timeline=clock.trace, output_bytes=len(channel.output),
                            output_pcm_sha256=sha256(channel.output).hexdigest(),
                            timing_ms={e["kind"]: e["elapsed_ms"] for e in clock.trace
                                       if e["kind"] in ("first_packet", "input_end", "complete")})
                return Response(calls=tuple(channel.calls.values()), text="".join(channel.transcript),
                                audio_wav=wav(channel.output, out_rate) if channel.output else None)
        except LiveError as exc:
            info["failure"] = str(exc)
            raise
        except Exception as exc:
            info["failure"] = "timeout" if isinstance(exc, asyncio.TimeoutError) else type(exc).__name__
            raise LiveError(info["failure"]) from None
