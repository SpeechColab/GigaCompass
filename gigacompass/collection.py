"""Explicit, bounded collection of prepared audio and text inputs, separate from offline grading."""
import argparse
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
from io import BytesIO
import wave

from . import episodes, interactions, meetings, timeline, tool_trials
from .audio import convert_wav
from .benchmarks import speech_fc
from .benchmarks.measurements import QA
from .catalog import DEFAULT_TASK
from .datasets import encode, fingerprint
from .demo import silence
from .manifests import discover, read
from .provider import Request
from .qwen_live import LiveError
from .runtime import adapter
from .simulation import simulate
from . import profiles
from .trials import index, media, replay, runners

# These modes play a prepared file in a fresh session. No implicit conversion of
# dialogue, interactive, source-separated or callback protocols into single turns.
TOOLS = ("speech-fc", "fdb-v3")
CONTINUOUS = ("fdb-v1", "fdb-v1-5", "hallu-fdb", "multi-talk-bench")
RECORDINGS = (*QA, *TOOLS, *CONTINUOUS)
SUPPORTED = (*RECORDINGS, *episodes.PROGRAMS)
VERSION = "wav-session-v1"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def fixture(name, dest):
    dest.mkdir(parents=True)
    wav = silence(16000)
    if name in RECORDINGS:
        (dest / "silent.wav").write_bytes(wav)
    rows, _ = runners()[name].example(name)
    with (dest / "manifest.jsonl").open("x", encoding="utf-8") as stream:
        for row in rows:
            row["synthetic"] = True
            if name in episodes.PROGRAMS:
                episodes.sample(name, row, dest)
                stream.write(encode(row) + "\n")
                continue
            row["media"] = [dict(path="silent.wav", sha256=sha256(wav).hexdigest())
                            for _ in range(2 if name == "fdb-v1-5" else 1)]
            prompt = "Listen to this synthetic recording."
            row.setdefault("fields", {}).setdefault("system_prompt", prompt)
            stream.write(encode(row) + "\n")


def request_fields(name, row):
    fields = row["fields"]
    if name == "speech-fc":
        case = speech_fc.read_case(row)
        return speech_fc.PROMPT, case.tools
    prompt = fields.get("system_prompt", fields.get("minimal_system_prompt"))
    require(isinstance(prompt, str), "Pin the system prompt explicitly, including an intended empty prompt")
    return prompt, tuple(fields["tools"]) if name == "fdb-v3" else ()


def audio_bytes(path, item):
    data = path.read_bytes()
    require(sha256(data).hexdigest() == item["sha256"], "Audio changed before playback")
    suffix = path.suffix.lower()
    if suffix == ".wav":
        try:
            return convert_wav(data).wav
        except ValueError as exc:
            if not isinstance(exc.__cause__, wave.Error) or "unknown format" not in str(exc.__cause__):
                raise
    if suffix in (".mp3", ".flac", ".wav"):
        try:
            import soundfile
        except ImportError as exc:
            raise ValueError("Install the codecs extra or supply a checksummed WAV") from exc
        with soundfile.SoundFile(BytesIO(data)) as source:
            expected = {".wav": ("WAV", "WAVEX"), ".mp3": ("MP3",), ".flac": ("FLAC",)}
            require(source.format in expected[suffix] and source.channels in (1, 2), "Unsupported recording")
            if suffix == ".wav":
                require(source.subtype in ("FLOAT", "DOUBLE"), "Unsupported WAV encoding")
            out = BytesIO()
            with wave.open(out, "wb") as writer:
                writer.setparams((source.channels, 2, source.samplerate, 0, "NONE", "PCM"))
                if suffix == ".wav":
                    import numpy as np
                    raw = source.read(dtype="float64", always_2d=True)
                    require(np.isfinite(raw).all(), "Non-finite audio")
                    pcm = np.rint(raw.clip(-1, 1) * 32768).clip(-32768, 32767)
                else:
                    pcm = source.read(dtype="int16", always_2d=True)
                writer.writeframes(pcm.astype("<i2", copy=False).tobytes())
            data = out.getvalue()
    return convert_wav(data).wav


def inputs(name, data, limit, root=None):
    require(name in SUPPORTED and type(limit) is int and limit > 0, "Select a supported protocol and limit")
    rows = list(speech_fc.lines(data))
    index(rows, "input")
    require(limit <= len(rows), "Limit exceeds manifest")
    selected = rows[:limit]
    paths = []
    for row in selected:
        runners()[name].validate(name, row)
        if name in episodes.PROGRAMS:
            if name in interactions.TASKS:
                require(row.get("media") and row["fields"].get("turns"), "Stage authorized user recordings and turns")
            episodes.program(name, row)
            items = episodes.media_items(name, row)
        else:
            request_fields(name, row)
            items = row["media"]
            require(len(items) == (2 if name == "fdb-v1-5" else 1), "Unexpected recording count")
        files = media(items, (root or data.parent).resolve())
        for path, item in zip(files, items, strict=True):
            data_bytes = audio_bytes(path, item)
            if name == "multi-talk-bench":
                fields = row["fields"]
                if "segment_ends_ms" in fields:
                    meetings.windows(fields, data_bytes)
                elif "carry_transcript" in fields:
                    raise ValueError("Transcript handoff requires segment boundaries")
        paths.append(files)
    if name == "multi-talk-bench":
        policies = {row["fields"].get("carry_transcript") for row in selected}
        require(len(policies) == 1, "Separate meeting policies into different collections")
    return selected, paths


def route(name):
    if name in interactions.TASKS:
        return tool_trials.PROTOCOL
    if name in timeline.PERSISTENT:
        return timeline.PROTOCOL
    if name in episodes.STREAMS:
        return timeline.TRACKS
    return VERSION if name in RECORDINGS else None


def preflight(name, rows):
    if route(name) in (timeline.PROTOCOL, timeline.TRACKS):
        for row in rows:
            timeline.validate(name, row)
    if name in interactions.TASKS:
        pins = [tool_trials.validate(name, row) for row in rows]
        require(len(set(pins)) == len(pins) and len({v for v, _ in pins}) == 1,
                "Use distinct trial IDs and a single environment revision")


def exchanges(config, name, row, files, client, simulated):
    if name in episodes.PROGRAMS:
        items = episodes.media_items(name, row)
        audio = [audio_bytes(path, item) for path, item in zip(files, items, strict=True)]
        if client is not None and name in interactions.TASKS:
            yield from tool_trials.drive(name, row, *episodes.program(name, row), audio, client)
            return
        if client is not None:
            yield from timeline.collect(name, row, audio, client)
            return
        yield from episodes.drive(config, name, row, audio)
        return
    prompt, tools = request_fields(name, row)
    if name == "multi-talk-bench" and "segment_ends_ms" in row["fields"]:
        def generate(request):
            if client is not None:
                return client.generate(request), client.evidence
            return simulate(config, request)
        data = audio_bytes(files[0], row["media"][0])
        yield from meetings.collect(row, prompt, data, generate)
        return
    for j, path in enumerate(files):
        request = Request(row["id"], audio_bytes(path, row["media"][j]), prompt, deepcopy(tools))
        if client is None:
            result, trace = simulate(config, request)
        else:
            result, trace = client.generate(request), client.evidence
        meta = dict(variant=("clean_output" if len(files) == 2 and not j else "output"),
                    input_wav_sha256=sha256(request.audio_wav).hexdigest())
        yield meta, result, trace


def record_tracks(config, name, row, files, client, simulated, tracks, output, stem):
    for j, (meta, result, trace) in enumerate(exchanges(config, name, row, files, client, simulated)):
        track = dict(meta, calls=list(result.calls), transcript=result.text, trace=deepcopy(trace))
        if result.audio_wav:
            file = output / f"{stem}-{j}.wav"
            file.write_bytes(result.audio_wav)
            track["audio"] = dict(path=file.relative_to(output).as_posix(), sha256=sha256(result.audio_wav).hexdigest())
        tracks.append(track)


def run(name, data, output, model, limit, *, simulated, delegate=False, root=None, rehearse=False):
    require(type(simulated) is bool, "Explicit transport required")
    from .preview import capabilities
    registry = discover(task=DEFAULT_TASK)
    require(model in profiles.service_ids(registry, capabilities(name)), "Expected a compatible audio profile")
    config = dict(registry.resolve("model", model), delegate=delegate)
    require(not delegate or (config["provider"] == profiles.SEED and name in TOOLS), "Unknown delegation policy")
    profile = profiles.resolve(config)
    require(not rehearse or (simulated and route(name) is not None), "Invalid rehearsal route")
    execution = rehearse or not simulated
    require(not execution or route(name), "This episode is offline only")
    selected, paths = inputs(name, data, limit, root)
    require(simulated or not any(row.get("synthetic") for row in selected), "Generated cases are offline only")
    if execution:
        preflight(name, selected)
    service = registry.resolve("provider", config["provider"])
    client = None if simulated else adapter(service["entrypoint"], config)
    if rehearse:
        from .simulation import Rehearsal
        client = Rehearsal(config)
    output.mkdir(mode=0o700, parents=True)
    settings = dict(benchmark=name, collector=episodes.PROTOCOL if name in episodes.PROGRAMS else VERSION,
                    model=model, revision=config["revision"],
                    provider=config["provider"], config_sha256=fingerprint(config), profile=profile,
                    manifest_sha256=fingerprint(selected), simulated=simulated,
                    delegate=delegate, limit=limit, eligible_for_leaderboard=False)
    if execution:
        settings.update(execution=route(name), rehearsal=rehearse)
    (output / "settings.json").write_text(encode(settings) + "\n", encoding="utf-8")
    observations = []
    with (output / "observations.jsonl").open("x", encoding="utf-8") as stream:
        for i, (row, files) in enumerate(zip(selected, paths, strict=True)):
            tracks = []
            obs = dict(id=row["id"], input_sha256=fingerprint(row), tracks=tracks,
                       settings_sha256=fingerprint(settings))
            try:
                record_tracks(config, name, row, files, client, simulated, tracks, output, f"reply-{i:06d}")
            except (LiveError, TimeoutError, OSError) as exc:
                obs["error"] = type(exc).__name__
            record = dict(obs, observation_sha256=fingerprint(obs))
            stream.write(encode(record) + "\n")
            stream.flush()
            observations.append(record)
            if obs.get("error"):
                # Stop after the first service failure. Never retry a billable request implicitly.
                break
    return observations


def observed_fields(name, row, tracks, execution, files, output):
    """Verify recorded media and rebuild the information available before a judgment."""
    prediction = {}
    if execution == tool_trials.PROTOCOL:
        prediction.update(tool_trials.replay(name, row, *episodes.program(name, row), tracks))
    elif name == "multi-talk-bench" and "segment_ends_ms" in row["fields"]:
        data_bytes = audio_bytes(files[0], row["media"][0])
        prediction["mode"] = meetings.verify(row, request_fields(name, row)[0], data_bytes, tracks)
    elif name in episodes.PROGRAMS:
        prediction.update(episodes.fields_for_grade(name, row, tracks))
    else:
        require(len(tracks) == len(row["media"]), "Missing track")
    for entry in tracks:
        if "audio" in entry:
            media([entry["audio"]], output.resolve())
    if name == "speech-fc":
        prediction["calls"] = [dict(name=c["function"], arguments=c["args"]) for c in tracks[0]["calls"]]
    elif name == "fdb-v3":
        prediction["calls"] = tracks[0]["calls"]
    elif name == "fdb-v1-5":
        prediction["tracks"] = [t["variant"] for t in tracks]
    elif name == "multi-talk-bench":
        prediction.setdefault("mode", "single")
    return prediction


def grade(data, output, grades=None, root=None):
    settings = read(output / "settings.json")
    name = settings["benchmark"]
    expected = episodes.PROTOCOL if name in episodes.PROGRAMS else VERSION
    require(name in SUPPORTED and settings["collector"] == expected, "Unknown collection")
    # Grade saved material even if the local profile has since changed.
    if "profile" in settings:
        profiles.verify_saved(settings["profile"], settings["provider"])
    else:
        require(settings["model"] in profiles.service_ids(), "Unknown legacy audio profile")
    require(type(settings["simulated"]) is bool, "Invalid transport")
    execution = settings.get("execution")
    if execution is not None:
        require(execution == route(name) and settings["rehearsal"] is settings["simulated"], "Invalid route")
    require(settings["simulated"] or name in RECORDINGS or execution, "Missing execution protocol")
    rows, paths = inputs(name, data, settings["limit"], root)
    if execution:
        preflight(name, rows)
    require(settings["simulated"] or not any(row.get("synthetic") for row in rows),
            "Synthetic examples require simulated collection")
    require(settings["manifest_sha256"] == fingerprint(rows), "Different input manifest")
    answers = index(speech_fc.lines(output / "observations.jsonl"), "input")
    labels = index(speech_fc.lines(grades), "judgment") if grades else {}
    require(not answers.keys() - {r["id"] for r in rows} and not labels.keys() - answers.keys(),
            "Unmatched collection IDs")
    predictions = []
    for row, files in zip(rows, paths, strict=True):
        uid = row["id"]
        if uid not in answers:
            continue
        item = answers[uid].copy()
        source = item.pop("observation_sha256")
        require(source == fingerprint(item) and item["input_sha256"] == fingerprint(row) and
                item["settings_sha256"] == fingerprint(settings), "Changed observation")
        prediction = dict(id=uid, input_sha256=item["input_sha256"], simulated=settings["simulated"],
                          observation_sha256=source)
        if item.get("error"):
            require(uid not in labels, "Cannot grade a failed collection")
            prediction["error"] = item["error"]
        else:
            tracks = item["tracks"]
            prediction.update(observed_fields(name, row, tracks, execution, files, output))
            if uid in labels:
                label = labels[uid].copy()
                require(label.pop("observation_sha256") == source, "Judgment bound to another reply")
                label.pop("id")
                require(label.get("judge") and isinstance(label["judge"], dict) and
                        all(isinstance(label["judge"].get(k), str) and label["judge"][k].strip()
                            for k in ("model", "version", "rubric")), "Pin judge and rubric")
                require(not (label.keys() & (prediction.keys() | {"error", "calls", "prediction"})),
                        "Judgment cannot overwrite collection fields")
                if name == "fdb-v3" and "semantic" in label:
                    judge, semantic = label["judge"], label["semantic"]
                    require(all(judge[k] == semantic[j] for k, j in
                                (("model", "judge"), ("version", "version"), ("rubric", "rubric"))),
                            "Inconsistent judge")
                prediction.update(label)
            elif name not in TOOLS:
                continue
        predictions.append(prediction)
    result = replay(name, rows, predictions)
    result.update(model=settings["model"], revision=settings["revision"], collection=settings,
                  observations_sha256=fingerprint(answers), simulated=settings["simulated"])
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    example = commands.add_parser("fixture")
    example.add_argument("benchmark", choices=SUPPORTED)
    example.add_argument("dest", type=Path)
    collect = commands.add_parser("run")
    collect.add_argument("benchmark", choices=SUPPORTED)
    collect.add_argument("--model", required=True, metavar="PROFILE", help="Audio profile")
    collect.add_argument("--limit", type=int, required=True)
    collect.add_argument("--delegate", action="store_true")
    transport = collect.add_mutually_exclusive_group(required=True)
    transport.add_argument("--simulate", action="store_true")
    transport.add_argument("--rehearse", action="store_true", help="Exercise the execution path with local replies")
    transport.add_argument("--live", action="store_true", help="Send selected inputs to the service. May incur costs.")
    scoring = commands.add_parser("grade")
    for command in (collect, scoring):
        command.add_argument("--data", type=Path, required=True)
        command.add_argument("--audio-root", type=Path)
        command.add_argument("--run", type=Path, required=True)
    scoring.add_argument("--judgments", type=Path)
    scoring.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        if args.action == "fixture":
            fixture(args.benchmark, args.dest)
        elif args.action == "run":
            records = run(args.benchmark, args.data, args.run, args.model, args.limit,
                          simulated=not args.live, rehearse=args.rehearse, delegate=args.delegate, root=args.audio_root)
            errors = sum(bool(r.get("error")) for r in records)
            print(encode(dict(selected=args.limit, attempted=len(records), errors=errors, simulated=not args.live)))
            return int(bool(errors))
        else:
            result = grade(args.data, args.run, args.judgments, args.audio_root)
            with args.output.open("x", encoding="utf-8") as file:
                file.write(encode(result) + "\n")
            print(encode(dict(coverage=result["coverage"], metrics=result["metrics"])))
            return int(result["coverage"]["valid"] != result["coverage"]["planned"])
    except (KeyError, LiveError, ValueError, OSError, TypeError, AttributeError, OverflowError) as exc:
        parser.error(str(exc))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
