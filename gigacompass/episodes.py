"""Offline programs for multi-turn and multi-track collection.

Only public input fields become requests. The caller owns the provider; judges run
after collection. Each program gets its own history and virtual playback clock.
"""
from array import array
from copy import deepcopy
from hashlib import sha256
import math
import sys

from . import interactions, tool_trials
from .audio import convert_wav
from .benchmarks.conversations import media_rows
from .datasets import encode, fingerprint
from .duplex import wav
from .provider import Request, Response
from .simulation import simulate

DIALOGUE = ("audio-mc",)
STREAMS = ("humdial-fdbench", "duplex-mpe", "duplex-ledger")
PROGRAMS = (*DIALOGUE, *STREAMS, *interactions.TASKS)
PROTOCOL = "offline-episode-v1"
RATE = 16000


def check(condition, reason):
    if not condition:
        raise ValueError(reason)


def media_items(name, row):
    return media_rows(name, row)


def sample(name, row, dest):
    """Generate separate non-silent tracks. These may never be sent to a service."""
    f = row.setdefault("fields", {})
    f["system_prompt"] = "Listen and reply to the user."
    count = 2
    if name == "audio-mc":
        count = len(row["turns"])
    elif name in interactions.TASKS:
        if name == "async-voice-bench":
            f["agent_context"] = {"weekday": "Monday", "currency": "USD"}
            count = 3
        f["turns"] = [dict(turn_id=f"u{i+1}", audio_index=i) for i in range(count)]
    elif name == "humdial-fdbench":
        f["audio_roles"] = ["interaction", "clean"]
    elif name == "duplex-mpe":
        count = 3
        f.update(preamble_audio_index=0, turns=[
            dict(turn_index=0, speaker="A", audio_index=1, start_ms=100),
            dict(turn_index=1, speaker="B", audio_index=2, start_ms=150)])
    elif name == "duplex-ledger":
        count = 3
        row["groups"]["official_split"] = "test"
        f.update(session_policy={"persistent_session": True}, stages=[
            dict(action="play_audio", audio_index=0, stage_id="context"),
            dict(action="wait", duration_ms=70, stage_id="wait"),
            dict(action="inject_interruption", audio_index=1, stage_id="interrupt"),
            dict(action="run_same_session_memory_qa", same_session=True, stage_id="questions",
                 questions=[dict(question_id="q1", audio_index=2)])])
    media = []
    for i in range(count):
        file = dest / f"tone-{i}.wav"
        pcm = b"".join(round(6000 * math.sin(2 * math.pi * (220 + i * 110) * n / RATE))
                       .to_bytes(2, "little", signed=True) for n in range(RATE // 10))
        data = wav(pcm, RATE)
        if not file.exists():
            file.write_bytes(data)
        media.append(dict(path=file.name, sha256=sha256(data).hexdigest()))
    if name in interactions.TASKS:
        _, steps = interactions.plan(name, row, f["system_prompt"])
        tool_trials.example(row, interactions.tool(steps[0]["domain"]))
    if name == "audio-mc":
        for turn, item in zip(row["turns"], media, strict=True):
            turn.update(audio_file=item["path"], sha256=item["sha256"])
    else:
        row["media"] = media


def ledger_steps(fields):
    policy = fields["session_policy"]
    check(policy["persistent_session"] is True and
          not any(k.startswith("reset_between") and v for k, v in policy.items()), "Expected persistent history")
    controls, steps, ids = [], [], set()
    for event in fields["stages"]:
        sid, action = event["stage_id"], event["action"]
        check(sid and sid not in ids, "Duplicate stage ID")
        ids.add(sid)
        if action == "run_same_session_memory_qa":
            check(event["same_session"] is True and event["questions"], "Invalid QA phase")
            for q in event["questions"]:
                steps.append(dict(kind="memory_qa", index=q["audio_index"], stage=sid,
                                  question=q["question_id"], controls=controls))
                controls = []
        elif action in ("play_audio", "play_side_talk", "inject_backchannel", "inject_interruption"):
            steps.append(dict(kind=action, stage=sid, index=event["audio_index"], controls=controls))
            controls = []
        elif action in ("end_user_event", "wait", "wait_for_assistant_state", "wait_for_assistant_silence"):
            control = {k: event[k] for k in ("action", "stage_id", "target_state", "timeout_ms",
                       "duration_ms", "min_active_speech_ms", "response_required") if k in event}
            if action == "wait":
                check(type(control["duration_ms"]) is int and control["duration_ms"] >= 0, "Invalid wait")
            controls.append(control)
        else:
            raise ValueError("Unknown ledger action")
    check(steps and steps[-1]["kind"] == "memory_qa" and not controls, "Incomplete QA phase")
    return steps


def program(name, row):
    """Describe only the inputs for a fresh trial. Never read a target or saved answer."""
    f = row.get("fields", {})
    size = len(media_items(name, row))
    prompt = f.get("system_prompt", "")
    check(isinstance(prompt, str), "Expected system instructions")
    if name == "audio-mc":
        steps = [dict(kind="dialogue", index=t["index"] - 1) for t in row["turns"]]
    elif name == "humdial-fdbench":
        roles = f["audio_roles"]
        check(len(roles) == size and sorted(roles) in (["interaction"], ["clean", "interaction"]),
              "Expected one interaction and at most one clean control")
        steps = [dict(kind=role, index=i, independent=True) for i, role in enumerate(roles)]
    elif name == "duplex-mpe":
        layout = [dict(index=f["preamble_audio_index"], speaker="preamble", start_ms=0)]
        for i, t in enumerate(f["turns"]):
            check(t["turn_index"] == i and isinstance(t["speaker"], str), "Invalid speaker order")
            offset = t.get("start_ms")
            check(offset is None or type(offset) is int and 0 <= offset <= 3600000, "Invalid start offset")
            layout.append(dict(index=t["audio_index"], speaker=t["speaker"], start_ms=offset))
        check(len(layout) > 1 and sorted(v["index"] for v in layout) == list(range(size)),
              "Invalid preamble or speaker mapping")
        steps = [dict(kind="mix", layout=layout)]
    elif name == "duplex-ledger":
        steps = ledger_steps(f)
    elif name in interactions.TASKS:
        prompt, steps = interactions.plan(name, row, prompt)
    else:
        raise ValueError("No episode program")
    check(steps and all(type(s.get("index", 0)) is int and 0 <= s.get("index", 0) < size
                        for s in steps), "Missing or out-of-range audio index")
    if name in DIALOGUE or name in interactions.TASKS:
        check(sorted(s["index"] for s in steps) == list(range(size)), "Invalid dialogue audio mapping")
    return prompt, steps


def render(step, audio):
    """Mix signed PCM in sample order. Explicit offsets are absolute, others follow the prior clip."""
    if step["kind"] != "mix":
        return audio[step["index"]], []
    timeline, mixed = [], array("i")
    for item in step["layout"]:
        pcm = array("h", convert_wav(audio[item["index"]], RATE).pcm)
        if sys.byteorder != "little":
            pcm.byteswap()
        start = len(mixed) if item["start_ms"] is None else item["start_ms"] * RATE // 1000
        end = start + len(pcm)
        check(end <= RATE * 3600, "Excessive audio duration")
        if end > len(mixed):
            mixed.extend(array("i", [0]) * (end - len(mixed)))
        for i, value in enumerate(pcm, start):
            mixed[i] += value
        timeline.append(dict(item, first_sample=start, end_sample=end))
    samples = array("h", (min(32767, max(-32768, value)) for value in mixed))
    if sys.byteorder != "little":
        samples.byteswap()
    return wav(samples.tobytes(), RATE), timeline


def drive(config, name, row, audio, respond=None):
    """A local provider callable may be supplied for testing the same request boundary."""
    prompt, steps = program(name, row)
    history, outputs, elapsed = [], [], 0
    sandbox = interactions.Sandbox(row) if name in interactions.TASKS else None
    for i, step in enumerate(steps):
        if step.get("independent"):
            history, elapsed = [], 0
        for event in step.get("controls", []):
            elapsed += event.get("duration_ms", 0)
        data, spans = render(step, audio)
        context = prompt + ("\nPrevious turns\n" + encode(history) if history else "")
        tools = (interactions.tool(step["domain"]),) if sandbox else ()
        request = Request(f"{row['id']}/{i + 1}", data, context, tools, tuple(deepcopy(history)))
        if respond is None:
            calls = ()
            if tools and i == 0:
                calls = (dict(function=tools[0]["name"], args=dict(ticket="demo-1", value="confirmed")),)
            result, trace = simulate(config, request, reply=Response(text=f"Turn {i + 1} received", calls=calls))
        else:
            result, trace = respond(request)
        check(isinstance(result, Response) and isinstance(result.text, str), "Expected an assistant transcript")
        info = convert_wav(data)
        end = elapsed + round(len(info.pcm) * 500 / info.rate)
        meta = dict(variant=step["kind"], step=step, spans=spans, start_ms=elapsed, end_ms=end,
                    history_sha256=fingerprint(history), history_size=len(history),
                    input_wav_sha256=sha256(data).hexdigest(), prompt_sha256=fingerprint(context))
        outputs.append((meta, result, trace))
        history.append(dict(turn=i + 1, input_audio=meta["input_wav_sha256"], assistant=result.text))
        if sandbox:
            effects = sandbox.advance(step, result.calls, end)
            meta["effects"] = effects
            history[-1].update(calls=list(result.calls), events=effects["events"])
        elapsed = end
    return outputs


def fields_for_grade(name, row, tracks):
    _, steps = program(name, row)
    check(len(steps) == len(tracks) and all(s == t["step"] and s["kind"] == t["variant"]
          for s, t in zip(steps, tracks)), "Observed program does not match the selected input")
    if name == "audio-mc":
        return dict(turns=[dict(index=i + 1, text=t["transcript"]) for i, t in enumerate(tracks)])
    if name in interactions.TASKS:
        return interactions.replay(row, tracks)
    return {}
