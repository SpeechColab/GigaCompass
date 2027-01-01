"""Offline example demonstrating audio requests and event iteration."""
import io
import wave

from gigacompass.provider import Event, Response


class EnergyGate:
    @classmethod
    def from_model(cls, config):
        if (config["model"], config["revision"]) != ("energy-gate", "1"):
            raise ValueError("Unsupported local model")
        return cls()

    def generate(self, request):
        with wave.open(io.BytesIO(request.audio_wav)) as source:
            if source.getsampwidth() != 2 or not source.getnframes():
                raise ValueError("Provide non-empty PCM16")
            samples = source.readframes(source.getnframes())
        return Response(text="sound" if any(samples) else "")

    def stream(self, events):
        previous = -1
        for event in events:
            if event.kind != "audio" or event.elapsed_ms < previous or not isinstance(event.payload, bytes):
                raise ValueError("Expected ordered PCM chunks")
            previous = event.elapsed_ms
            yield Event(previous, "text", "sound" if any(event.payload) else "")
