"""Deterministic WAV to mono PCM16 conversion for the offline and streaming paths."""
from array import array
from dataclasses import dataclass
from hashlib import sha256
import io
import sys
import wave


@dataclass(frozen=True)
class Audio:
    wav: bytes
    pcm: bytes
    rate: int
    source_rate: int
    source_channels: int
    source_width: int
    source_sha256: str

    def metadata(self):
        return {
            "source": {"rate": self.source_rate, "channels": self.source_channels,
                       "bits": 8 * self.source_width, "sha256": self.source_sha256},
            "sent": {"rate": self.rate, "channels": 1, "bits": 16, "encoding": "pcm_s16le",
                     "frames": len(self.pcm) // 2, "sha256": sha256(self.pcm).hexdigest(),
                     "wav_sha256": sha256(self.wav).hexdigest()},
        }

    def chunks(self, milliseconds=20):
        if not isinstance(milliseconds, int) or milliseconds <= 0 or self.rate * milliseconds % 1000:
            raise ValueError("Chunk duration must contain a positive whole number of frames")
        size = 2 * self.rate * milliseconds // 1000
        for i in range(0, len(self.pcm), size):
            yield self.pcm[i:i + size]


def _mono(data, channels, width):
    if width == 2:
        samples = array("h", data)
        if sys.byteorder != "little":
            samples.byteswap()
    elif width == 1:
        samples = array("h", ((x - 128) << 8 for x in data))
    else:
        samples = array("h", (int.from_bytes(data[i:i + width], "little", signed=True)
                              >> (8 * (width - 2)) for i in range(0, len(data), width)))
    if channels == 1:
        return samples
    return array("h", ((a + b) // 2 for a, b in zip(samples[::2], samples[1::2])))


def _resample(samples, source, target):
    """Linear interpolation up, area averaging down. Preserve the actual tail."""
    if source == target:
        return samples
    result = array("h")
    size = max(1, (len(samples) * target + source // 2) // source)
    for index in range(size):
        left = index * source
        i, fraction = divmod(left, target)
        if source < target:
            a, b = samples[i], samples[min(i + 1, len(samples) - 1)]
            result.append(round(a + (b - a) * fraction / target))
        else:
            right = min(left + source, len(samples) * target)
            end = (right + target - 1) // target
            total = sum(samples[j] * (min(right, (j + 1) * target) - max(left, j * target))
                        for j in range(i, end))
            result.append(round(total / (right - left)))
    return result


def convert_wav(data: bytes, rate: int | None = None) -> Audio:
    try:
        with wave.open(io.BytesIO(data), "rb") as reader:
            channels, width, original, count, codec, _ = reader.getparams()
            if codec != "NONE" or channels not in (1, 2) or width not in (1, 2, 3, 4):
                raise ValueError("Expected mono or stereo integer PCM WAV")
            if not 1 <= original <= 384000 or not count:
                raise ValueError("Empty WAV or invalid sampling rate")
            raw = reader.readframes(count)
    except (wave.Error, EOFError) as exc:
        raise ValueError("Invalid WAV header") from exc
    if len(raw) != count * channels * width:
        raise ValueError("Truncated WAV payload")
    rate = original if rate is None else rate
    if type(rate) is not int or not 8000 <= rate <= 192000 or rate > original * 32:
        raise ValueError("Unsupported target sampling rate")
    samples = _resample(_mono(raw, channels, width), original, rate)
    if sys.byteorder != "little":
        samples.byteswap()
    pcm = samples.tobytes()
    buf = io.BytesIO()
    with wave.open(buf, "wb") as writer:
        writer.setparams((1, 2, rate, 0, "NONE", "PCM"))
        writer.writeframes(pcm)
    return Audio(buf.getvalue(), pcm, rate, original, channels, width, sha256(data).hexdigest())
