"""Explicit MultiTalkBench split plans. No automatic fallback from a dropped session."""
from copy import deepcopy
from hashlib import sha256

from .audio import convert_wav
from .datasets import encode, fingerprint
from .duplex import wav
from .provider import Request
from .qwen_live import LiveError


def windows(fields, data):
    cuts = fields["segment_ends_ms"]
    audio = convert_wav(data)
    if (not isinstance(cuts, list) or not cuts or any(type(ms) is not int or ms <= 0 for ms in cuts)
            or sorted(set(cuts)) != cuts or type(fields["carry_transcript"]) is not bool):
        raise ValueError("Pin ordered interior split times and the transcript policy")
    limits = [0] + [audio.rate * ms // 1000 for ms in cuts] + [len(audio.pcm) // 2]
    if any(a >= b for a, b in zip(limits, limits[1:])):
        raise ValueError("Empty segment or split beyond the recording")
    return audio, list(zip(limits, limits[1:]))


def metadata(row, prompt, history, start, end, data):
    context = prompt
    if history:
        context += "\nEarlier assistant transcripts\n" + encode(history)
    mode = "history" if row["fields"]["carry_transcript"] else "segmented"
    return context, dict(variant=mode, first_sample=start, end_sample=end,
                         input_wav_sha256=sha256(data).hexdigest(), prompt_sha256=fingerprint(context))


def collect(row, prompt, data, generate):
    audio, bounds = windows(row["fields"], data)
    history = []
    for i, (a, b) in enumerate(bounds):
        segment = wav(audio.pcm[a * 2:b * 2], audio.rate)
        context, meta = metadata(row, prompt, history, a, b, segment)
        reply, trace = generate(Request(f"{row['id']}/{i + 1}", segment, context, history=tuple(history)))
        yield meta, reply, deepcopy(trace)
        if row["fields"]["carry_transcript"] and i + 1 < len(bounds):
            if not reply.text or not reply.text.strip():
                raise LiveError("missing_handoff_transcript")
            history.append(reply.text)


def verify(row, prompt, data, tracks):
    audio, bounds = windows(row["fields"], data)
    history = []
    for t, (a, b) in zip(tracks, bounds, strict=True):
        segment = wav(audio.pcm[a * 2:b * 2], audio.rate)
        _, meta = metadata(row, prompt, history, a, b, segment)
        if any(t[k] != v for k, v in meta.items()):
            raise ValueError("Changed meeting boundary or transcript history")
        if row["fields"]["carry_transcript"]:
            history.append(t["transcript"])
    return tracks[0]["variant"]
