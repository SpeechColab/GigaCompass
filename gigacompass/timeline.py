"""Play consecutive clips and adaptive Ledger controls on the same connection."""
import asyncio
from hashlib import sha256

from .audio import convert_wav
from .datasets import fingerprint
from .duplex import wav
from .episodes import DIALOGUE, check, program, render
from .protocols import SEED_PROTOCOLS
from .provider import Request, Response
from .qwen_live import LiveError
from .sessions import Session

PERSISTENT = (*DIALOGUE, "duplex-ledger")
PROTOCOL = "persistent-pcm-v1"
TRACKS = "prepared-tracks-v1"
FRAME = 20


def validate(name, row):
    _, steps = program(name, row)
    if name == "duplex-ledger":
        for step in steps:
            for control in step["controls"]:
                kind = control["action"]
                if kind == "wait_for_assistant_state":
                    check(control["target_state"] == "speaking", "Unsupported assistant state")
                if kind.startswith("wait_for_"):
                    check(type(control["timeout_ms"]) is int and 0 < control["timeout_ms"] <= 120000,
                          "Specify a bounded wait")
                    active = control.get("min_active_speech_ms", 0)
                    check(type(active) is int and 0 <= active <= control["timeout_ms"], "Invalid voice trigger")
                if kind == "wait":
                    check(control["duration_ms"] <= 120000, "Excessive pause")
    pause = row.get("fields", {}).get("reply_timeout_ms", 10000)
    check(type(pause) is int and 500 <= pause <= 120000, "Invalid reply timeout")
    return pause


class Timeline(Session):
    """One reader owns output. The writer paces injected PCM and bounded silence."""
    dynamic = True

    def __init__(self, clips, steps, timeout_ms):
        super().__init__()
        self.clips, self.steps, self.timeout_ms = clips, steps, timeout_ms
        self.windows, self.outputs = [], []
        self.sent = sha256()
        self.ms = 0
        self.voice_at = self.voice_until = None
        self.last_event = None
        self.on_clip = None

    async def play(self, audio, connect, **options):
        prepared = [convert_wav(c, audio.rate) for c in self.clips]
        self.pcm = [item.pcm for item in prepared]
        controls = sum(e.get("duration_ms", 0) + e.get("timeout_ms", 0)
                       for step in self.steps for e in step.get("controls", []))
        duration = sum(len(c) for c in self.pcm) / (2 * audio.rate)
        options["timeout"] = 30 + duration + (controls + self.timeout_ms * len(prepared)) / 1000
        return await super().play(prepared[0], connect, **options)

    def speaking(self, active):
        return (self.voice_at is not None and self.ms - self.voice_at >= active
                and self.ms <= self.voice_until + FRAME)

    def quiet(self):
        return self.ms >= max(self.voice_until or 0, self.last_event or 0) + 500

    async def _exchange(self, conn, audio, chunk_ms, on_event):
        size = audio.rate * FRAME // 500
        silence = bytes(size)
        start = self.clock()
        closed = False
        rate = getattr(conn, "info", {}).get("output_rate", 24000)

        async def send(pcm):
            deadline = start + self.ms / 1000
            await self.sleep(max(0, deadline - self.clock()))
            await conn.send(self.next_chunk, pcm)
            self.sent.update(pcm)
            self.next_chunk += 1
            self.ms += FRAME

        async def wait(until, limit, label, required=True):
            offset = self.ms
            while not until() and self.ms - offset < limit:
                await send(silence)
            ok = until()
            self.record("wait", reason=label, start_ms=offset, end_ms=self.ms, satisfied=ok)
            if required and not ok:
                raise LiveError("episode_wait_timeout")

        async def writer():
            nonlocal closed
            for i, (clip, step) in enumerate(zip(self.pcm, self.steps, strict=True)):
                for event in step.get("controls", []):
                    kind = event["action"]
                    if kind == "wait":
                        end = self.ms + event["duration_ms"]
                        await wait(lambda: self.ms >= end, event["duration_ms"], kind)
                    elif kind == "wait_for_assistant_state":
                        minimum = event.get("min_active_speech_ms", 0)
                        await wait(lambda: self.speaking(minimum), event["timeout_ms"], kind)
                    elif kind == "wait_for_assistant_silence":
                        await wait(self.quiet, event["timeout_ms"], kind)
                    else:
                        self.record(kind, **{k: v for k, v in event.items() if k != "action"})
                if i:
                    self.windows[-1]["end_ms"] = self.ms
                self.windows.append(dict(start_ms=self.ms))
                self.outputs.append([[], bytearray()])
                self.last_event = self.voice_at = self.voice_until = None
                self.record("clip", index=i, at_ms=self.ms)
                if self.on_clip:
                    self.on_clip(i)
                for offset in range(0, len(clip), size):
                    await send(clip[offset:offset + size].ljust(size, b"\0"))
                self.windows[-1]["input_end_ms"] = self.ms
                if getattr(conn, "protocol", None) in SEED_PROTOCOLS:
                    for _ in range(25):
                        await send(silence)
                    await conn.write("input_audio_buffer.commit")
                if step["kind"] in ("dialogue", "memory_qa"):
                    await wait(lambda: self.last_event is not None and self.quiet(),
                               self.timeout_ms, "reply")
            for _ in range(25):
                await send(silence)
            if getattr(conn, "player", None):
                await wait(lambda: not conn.player.queue, self.timeout_ms, "playback_receipts")
            self.windows[-1]["end_ms"] = self.ms
            closed = True
            await conn.finish_input()
            self.record("input_end", at_ms=self.ms)

        async def reader():
            async for event in conn.events():
                self.received = True
                self.record("received", event=event.kind, at_ms=self.ms, provider_ms=event.elapsed_ms)
                if not self.outputs:
                    continue
                texts, pcm = self.outputs[-1]
                if event.kind == "transcript":
                    texts.append(event.payload)
                    if event.payload.strip():
                        self.last_event = self.ms
                elif event.kind == "audio":
                    pcm.extend(event.payload)
                    if any(event.payload):
                        if self.voice_until is None or self.ms > self.voice_until + FRAME:
                            self.voice_at = self.ms
                        self.voice_until = max(self.voice_until or 0, self.ms) + len(event.payload) * 500 / rate
                        self.last_event = self.ms
                elif event.kind == "interrupt":
                    self.voice_at = self.voice_until = None
                if on_event:
                    await on_event(event)
            if not closed:
                raise LiveError("early_episode_close")

        tasks = [asyncio.create_task(writer()), asyncio.create_task(reader())]
        try:
            await asyncio.gather(*tasks)
        finally:
            for task in tasks:
                task.cancel()
            await asyncio.gather(*tasks, return_exceptions=True)
        self.replies = [Response(text="".join(text), audio_wav=wav(pcm, rate) if pcm else None)
                        for text, pcm in self.outputs]


def collect(name, row, audio, provider):
    prompt, steps = program(name, row)
    if name not in PERSISTENT:
        for i, step in enumerate(steps):
            data, spans = render(step, audio)
            reply = provider.generate(Request(f"{row['id']}/{i}", data, prompt))
            meta = dict(variant=step["kind"], step=step, spans=spans,
                        input_wav_sha256=sha256(data).hexdigest(), prompt_sha256=fingerprint(prompt))
            yield meta, reply, provider.evidence
        return
    clips = [render(step, audio)[0] for step in steps]
    clock = Timeline(clips, steps, validate(name, row))
    request = Request(row["id"], clips[0], prompt)
    result = provider.generate_session(request, clock)
    if result.calls:
        raise LiveError("unexpected_episode_tool")
    for i, (step, clip, reply, window) in enumerate(zip(steps, clips, clock.replies, clock.windows, strict=True)):
        meta = dict(variant=step["kind"], step=step, input_wav_sha256=sha256(clip).hexdigest(),
                    prompt_sha256=fingerprint(prompt), **window)
        trace = dict(session=0, segment=i, sent_pcm_sha256=clock.sent.hexdigest())
        if i == 0:
            trace["events"] = clock.trace
            trace["frames"] = clock.next_chunk
            trace["transport"] = {k: v for k, v in provider.evidence.items()
                                  if k not in ("timeline", "sent_pcm_sha256")}
        yield meta, reply, trace
