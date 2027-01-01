"""Full-duplex playback using a single monotonic clock and explicit resume boundaries."""
import asyncio
import time
from typing import AsyncIterator, Protocol

from .audio import Audio
from .provider import Event


class Connection(Protocol):
    async def send(self, index: int, pcm: bytes) -> None:
        """Return only after the transport accepts the indexed chunk."""

    def events(self) -> AsyncIterator[Event]:
        """End normally only when all output is complete."""

    async def finish_input(self) -> None: ...
    async def close(self) -> None: ...


class Session:
    """One execution unit. Keep metadata in the trace, never raw audio or credentials."""

    def __init__(self, *, clock=time.monotonic, sleep=asyncio.sleep):
        self.clock = clock
        self.sleep = sleep
        self.trace = []
        self.start = None
        self.next_chunk = 0
        self.received = False
        self.voice_started = False

    def record(self, kind, **details):
        elapsed = round((self.clock() - self.start) * 1000, 3)
        self.trace.append(dict(kind=kind, elapsed_ms=elapsed, **details))

    async def _exchange(self, conn, audio, chunk_ms, on_event):
        done = False
        origin = self.clock()
        offset = self.next_chunk

        async def send():
            nonlocal done
            for index, pcm in enumerate(audio.chunks(chunk_ms)):
                if index < offset:
                    continue
                deadline = origin + (index - offset) * chunk_ms / 1000
                await self.sleep(max(0.0, deadline - self.clock()))
                await conn.send(index, pcm)
                self.next_chunk = index + 1
                self.record("sent", index=index, planned_ms=round((deadline - self.start) * 1000, 3),
                            bytes=len(pcm))
            done = True
            await conn.finish_input()
            self.record("input_end")

        async def receive():
            async for event in conn.events():
                if not self.received:
                    self.record("first_packet")
                self.received = True
                if event.kind == "voice_start" and not self.voice_started:
                    self.record("first_voice")
                    self.voice_started = True
                self.record("received", event=event.kind, provider_ms=event.elapsed_ms)
                if on_event:
                    await on_event(event)
            if not done:
                raise ConnectionError("Output stream ended before input")

        tasks = [asyncio.create_task(send()), asyncio.create_task(receive())]
        try:
            await asyncio.gather(*tasks)
        finally:
            for task in tasks:
                task.cancel()
            await asyncio.gather(*tasks, return_exceptions=True)

    async def play(self, audio: Audio, connect, *, chunk_ms=20, timeout=120,
                   retries=0, backoff=0.2, on_event=None):
        """connect(offset) must explicitly confirm the resume offset on reconnection."""
        if self.start is not None or retries < 0 or timeout <= 0 or backoff < 0:
            raise ValueError("Invalid session options or session already used")
        self.start = self.clock()
        self.record("start", audio=audio.metadata(), chunk_ms=chunk_ms, timeout=timeout,
                    retries=retries, backoff=backoff)

        async def attempt():
            connection = await connect(self.next_chunk)
            try:
                if self.next_chunk and getattr(connection, "resume_from", None) != self.next_chunk:
                    raise ValueError("Transport cannot confirm lossless resume")
                self.record("connected", offset=self.next_chunk)
                await self._exchange(connection, audio, chunk_ms, on_event)
            finally:
                await connection.close()

        async def execute():
            for number in range(retries + 1):
                try:
                    await attempt()
                    self.record("complete")
                    return self.trace
                except ConnectionError:
                    self.record("disconnected", offset=self.next_chunk)
                    if self.received or number >= retries:
                        raise
                    await self.sleep(backoff * (2 ** number))

        try:
            return await asyncio.wait_for(execute(), timeout)
        except asyncio.TimeoutError:
            self.record("timeout")
            raise
        except asyncio.CancelledError:
            self.record("cancelled")
            raise
        except Exception as error:
            self.record("invalid", error=type(error).__name__)
            raise
