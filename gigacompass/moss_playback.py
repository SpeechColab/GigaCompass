"""Pace MOSS playback receipts from paired context events and 48 kHz PCM."""
from collections import deque
from .qwen_live import LiveError


class Playback:
    def __init__(self, send):
        self.send = send
        self.pending = None
        self.queue = deque()
        self.done = set()
        self.stopped = set()
        self.until = 0

    async def advance(self, now):
        while self.queue and self.queue[0][1] <= now:
            _, _, key, chunk = self.queue.popleft()
            await self.send("playback.chunk.completed", run_id=key[0], turn_id=key[1], chunk_id=chunk)
        for key in list(self.done):
            if all(q[2] != key for q in self.queue):
                await self.send("playback.completed", run_id=key[0], turn_id=key[1])
                self.done.remove(key)

    async def handle(self, kind, data, now):
        if kind == "pcm":
            if self.pending is None or not data or len(data) % 2:
                raise LiveError("unpaired_pcm")
            key, chunk = self.pending
            self.pending = None
            if key not in self.stopped:
                start = max(now, self.until)
                self.until = start + len(data) / 96000
                self.queue.append((start, self.until, key, chunk))
            return
        if kind not in ("response.audio.context", "response.audio.done", "response.audio.stop"):
            return
        key = (data["run_id"], data["turn_id"])
        if kind == "response.audio.context":
            if self.pending is not None:
                raise LiveError("missing_pcm")
            self.pending = key, data["chunk_id"]
        elif kind == "response.audio.done" and key not in self.stopped:
            self.done.add(key)
        elif kind == "response.audio.stop":
            await self.advance(now)
            self.stopped.add(key)
            self.done.discard(key)
            ms = 0
            if self.queue and self.queue[0][2] == key:
                ms = int(max(0, now - self.queue[0][0]) * 1000)
            self.queue = deque(row for row in self.queue if row[2] != key)
            self.until = self.queue[-1][1] if self.queue else now
            await self.send("playback.stopped", run_id=key[0], turn_id=key[1], played_audio_ms=ms)
        await self.advance(now)
