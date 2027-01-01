"""Deterministic transport checks. No services, wall-clock playback or audio devices."""
import asyncio
import hashlib
from io import BytesIO
import struct
import unittest
import wave

from gigacompass.audio import convert_wav
from gigacompass.demo import silence
from gigacompass.provider import Event
from gigacompass.sessions import Session


class AudioTests(unittest.TestCase):
    def test_widths_channels_and_rate(self):
        for width in (1, 2, 3, 4):
            for rate in (8000, 16000, 24000, 44100, 48000):
                buf = BytesIO()
                with wave.open(buf, "wb") as writer:
                    writer.setparams((2, width, rate, 0, "NONE", "PCM"))
                    frame = (b"\xc0\x80" if width == 1 else
                             (64 << (8 * width - 8)).to_bytes(width, "little") + bytes(width))
                    writer.writeframes(frame * (rate // 10))
                data = buf.getvalue()
                audio = convert_wav(data, 16000)
                self.assertEqual(audio.pcm, struct.pack("<h", 8192) * 1600)
                self.assertEqual(len(list(audio.chunks())), 5)
                self.assertEqual(audio.metadata()["sent"]["sha256"], hashlib.sha256(audio.pcm).hexdigest())
                self.assertEqual(audio.metadata()["source"]["sha256"], hashlib.sha256(data).hexdigest())

    def test_invalid_wav_and_chunk(self):
        for data in (b"", b"bad", silence(16000)[:-1]):
            with self.assertRaises(ValueError):
                convert_wav(data)
        with self.assertRaises(ValueError):
            list(convert_wav(silence(44100)).chunks(1))


class FakeConnection:
    def __init__(self, offset=0):
        self.resume_from = offset
        self.done = asyncio.Event()
        self.sent = []
        self.closed = False

    async def send(self, index, chunk):
        self.sent.append(index)

    async def events(self):
        await self.done.wait()
        yield Event(150, "voice_end", "end")

    async def finish_input(self):
        self.done.set()

    async def close(self):
        self.closed = True


class Sessions(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.now = 1800.0
        self.audio = convert_wav(silence(16000))

        async def tick(seconds):
            self.now += seconds
            await asyncio.sleep(0)

        self.session = Session(clock=lambda: self.now, sleep=tick)

    async def test_parallel_interrupt(self):
        started, interrupted = asyncio.Event(), asyncio.Event()

        class Duplex(FakeConnection):
            async def send(self, index, chunk):
                started.set()
                await interrupted.wait()
                await super().send(index, chunk)

            async def events(self):
                await started.wait()
                yield Event(7, "voice_start", b"voice")
                yield Event(10, "interrupt", "private")
                async for event in super().events():
                    yield event

        conn = Duplex()

        async def connect(offset):
            return conn

        async def handle(event):
            if event.kind == "interrupt":
                interrupted.set()

        trace = await self.session.play(self.audio, connect, timeout=2, on_event=handle)
        self.assertTrue(conn.closed)
        self.assertEqual(conn.sent, list(range(5)))
        self.assertEqual([e["planned_ms"] for e in trace if e["kind"] == "sent"], [0, 20, 40, 60, 80])
        self.assertEqual([e["event"] for e in trace if "event" in e], ["voice_start", "interrupt", "voice_end"])
        self.assertEqual([row["kind"] for row in trace].count("first_voice"), 1)
        self.assertNotIn("private", str(trace))
        self.assertEqual(trace[-1]["kind"], "complete")
        self.assertEqual(trace[-1]["elapsed_ms"], 80)

    async def test_reconnect_acknowledged_chunks_only(self):
        class Broken(FakeConnection):
            async def send(self, index, chunk):
                if index == 1:
                    raise ConnectionError()
                await super().send(index, chunk)

        for confirm in (True, False):
            conns = []

            async def connect(offset):
                conns.append(Broken() if not conns else FakeConnection(offset if confirm else 0))
                return conns[-1]

            session = Session(sleep=self.session.sleep)
            if confirm:
                await session.play(self.audio, connect, retries=1)
                self.assertEqual([i for c in conns for i in c.sent], list(range(5)))
            else:
                with self.assertRaisesRegex(ValueError, "resume"):
                    await session.play(self.audio, connect, retries=1)
            self.assertEqual(len(conns), 2)
            self.assertTrue(all(c.closed for c in conns))

    async def test_never_repeat_tool(self):
        calls = []

        class Broken(FakeConnection):
            async def events(self):
                yield Event(0, "tool", {})
                raise ConnectionError()

        async def connect(offset):
            calls.append(offset)
            return Broken()

        with self.assertRaises(ConnectionError):
            await self.session.play(self.audio, connect, retries=2)
        self.assertEqual(calls, [0])
        self.assertEqual(self.session.trace[-1]["kind"], "invalid")

    async def test_timeout_and_cancellation_close(self):
        class Stuck(FakeConnection):
            async def finish_input(self):
                await asyncio.Event().wait()

        for cancel in (False, True):
            started = asyncio.Event()
            conn = Stuck()

            async def connect(offset):
                started.set()
                return conn

            session = Session()
            task = asyncio.create_task(session.play(self.audio, connect, timeout=2 if cancel else .03))
            await started.wait()
            if cancel:
                task.cancel()
            with self.assertRaises(asyncio.CancelledError if cancel else asyncio.TimeoutError):
                await task
            self.assertTrue(conn.closed)
            self.assertEqual(session.trace[-1]["kind"], "cancelled" if cancel else "timeout")
