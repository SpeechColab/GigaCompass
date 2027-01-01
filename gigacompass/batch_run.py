"""Case-level collection, immutable offline import and re-scoring of local evidence."""
from copy import deepcopy
from hashlib import sha256

from . import batch_report, collection, run_cases, run_judge, runstore
from .benchmarks import speech_fc
from .collection import require
from .datasets import encode, fingerprint, local
from .manifests import read
from .protocols import ProtocolError
from .qwen_live import LiveError
from .run_session import checkpoint, failure_category
from .runtime import adapter
from .provider import Response
from .simulation import Rehearsal, simulate
from .trials import index, runners

PROTOCOL = "s2s-local-run-v1"


def history(name, model, data, root, folder):
    """Validate original manifest and reply bindings before projecting into six fields."""
    data = data / "manifest.jsonl" if data.is_dir() else data
    settings = read(folder / "settings.json")
    require(settings["benchmark"] == name and settings["model"] == model, "Wrong collection or model")
    labels = folder / "review/judgments.jsonl"
    if name == "speech-fc":
        labels = None
    else:
        require(labels.is_file(), "Replay requires recorded judgments")
    report = collection.grade(data, folder, labels, root)
    require(report["coverage"]["valid"] == settings["limit"], "Expected complete collection evidence")
    saved = folder / ("review/report.json" if labels else "initial-report.json")
    if saved.exists():
        original = read(saved)
        for key in ("cases", "metrics", "coverage", "manifest_sha256", "observations_sha256", "predictions"):
            require(fingerprint(report[key]) == fingerprint(original[key]), "Replay disagrees with " + key)
    source = list(speech_fc.lines(data))[:settings["limit"]]
    rows = [run_cases.standard(name, row) for row in source]
    return rows, dict(settings=settings, folder=folder,
                      observations=index(speech_fc.lines(folder / "observations.jsonl"), "observation"),
                      predictions=index(report["predictions"], "prediction"))


def configure_history(config, source):
    settings = source["settings"]
    predictions = source["predictions"]
    spec = next(iter(predictions.values())).get("judge", run_judge.rules("speech-fc"))
    if "profile" in settings:
        config["profile"] = settings["profile"]
    # Never attribute today's default model settings to a historical call.
    config.update(protocol=PROTOCOL, mode="replay", simulated=settings["simulated"],
                  model=dict(id=settings["model"], revision=settings["revision"]),
                  provider=dict(id=settings["provider"]), collection=settings,
                  judge=spec, evidence_sha256=fingerprint(predictions),
                  scorer=runners()[config["benchmark"]].protocol(config["benchmark"]))


def configure(config, judge_model):
    name = config["benchmark"]
    config.update(protocol=PROTOCOL, mode="simulate" if config["simulated"] else "live",
                  judge=run_judge.profile(name, config["simulated"], judge_model),
                  execution=collection.route(name), scorer=runners()[name].protocol(name))


def imported(source, uid, number, folder):
    obs = deepcopy(source["observations"][uid])
    for j, track in enumerate(obs["tracks"]):
        if "audio" in track:
            audio = track["audio"]
            data = local(source["folder"], audio["path"]).read_bytes()
            require(sha256(data).hexdigest() == audio["sha256"], "Response audio changed")
            audio["path"] = f"audio/{number:06d}-{j}.wav"
            runstore.atomic(folder / audio["path"], data)
    # The original hash covers the original file names. Keep it distinct from the local one.
    obs["source_observation_sha256"] = obs.pop("observation_sha256")
    return obs


def collect(config, row, files, client, folder, number):
    name = config["benchmark"]
    tracks = []
    collection.record_tracks(config["model"], name, run_cases.native(name, row), files, client,
                             config["simulated"], tracks, folder, f"audio/{number:06d}")
    fields = collection.observed_fields(name, run_cases.native(name, row), tracks,
                                        config["execution"], files, folder)
    return dict(id=row["id"], input_sha256=fingerprint(row), tracks=tracks, observed=fields)


class SpeechRehearsal(Rehearsal):
    """A fixed prediction for the add example, independent of the reference calls."""

    def generate(self, request):
        reply = Response(calls=(dict(function="add", args={"x": 1}),), text="Offline example")
        result, info = simulate(self.config, request, reply=reply)
        self.evidence = info["transport"]
        return result


def verify_audio(folder, obs):
    for track in obs["tracks"]:
        if "audio" in track:
            audio = track["audio"]
            path = local(folder, audio["path"])
            require(sha256(path.read_bytes()).hexdigest() == audio["sha256"], "Output audio hash mismatch")


def assess_cases(folder, config, rows, paths=None, client=None):
    """Never create a client here. Missing evidence during aggregate stays missing."""
    name = config["benchmark"]
    runner = runners()[name]
    require(config["protocol"] == PROTOCOL and config["scorer"] == runner.protocol(name)
            and read(folder / "run.json")["config_sha256"] == fingerprint(config)
            and config["samples_sha256"] == fingerprint(rows), "Run identity or samples changed")
    offline = paths is None
    importing = config["mode"] == "replay"
    if not offline and config["mode"] == "simulate":
        client = (SpeechRehearsal if name == "speech-fc" else Rehearsal)(config["model"])
    scores, observations, judgments = [], [], []
    stopped = False
    for n, row in enumerate(rows):
        uid = row["id"]
        item = dict(id=uid, groups=row["groups"], sample_sha256=fingerprint(row), status="not_attempted")
        scores.append(item)
        if stopped:
            continue
        prefix = folder / "evidence" / f"{n:06d}"
        failure = prefix.with_suffix(".failure.json")
        stage = "inference"
        try:
            def generate():
                if importing:
                    return imported(paths, uid, n, folder)
                return collect(config, row, paths[n], client, folder, n)

            obs = checkpoint(prefix.with_suffix(".observation.json"), fingerprint([config, row]),
                             None if offline else generate)
            if obs is None:
                if failure.exists():
                    item.update(read(failure))
                continue
            verify_audio(folder, obs)
            observations.append(obs)
            stage = "judge"
            binding = fingerprint([config, row, obs])

            def assess():
                if importing:
                    return paths["predictions"][uid]
                verdict = run_judge.assess(name, row, obs, config, prefix, folder, n)
                require(not (obs["observed"].keys() & verdict.keys()), "Judge conflicts with observation")
                return dict(id=uid, input_sha256=obs["input_sha256"], observation_sha256=fingerprint(obs),
                            judge=config["judge"], **obs["observed"], **verdict)

            def checked():
                candidate = assess()
                try:
                    runner.score(name, run_cases.native(name, row), candidate)
                except (ValueError, KeyError, TypeError, IndexError):
                    if importing or config["simulated"]:
                        raise
                    raise LiveError("judge_parse_error") from None
                return candidate

            verdict = checkpoint(prefix.with_suffix(".judgment.json"), binding, None if offline else checked)
            if verdict is None:
                item.update(read(failure) if failure.exists() else dict(status="unjudged"))
                continue
            require(verdict["id"] == uid and verdict["input_sha256"] == obs["input_sha256"]
                    and verdict["observation_sha256"] == obs.get("source_observation_sha256", fingerprint(obs)),
                    "Unbound assessment")
            judgments.append(verdict)
            item.update(input_sha256=obs["input_sha256"], **runner.score(name, run_cases.native(name, row), verdict))
        except (LiveError, TimeoutError, OSError) as exc:
            if offline or importing or config["simulated"] or getattr(exc, "filename", None):
                raise
            problem = dict(status=stage + "_error", category=failure_category(exc))
            runstore.put(failure, problem)
            entry = dict(id=uid, **problem)
            if isinstance(exc, ProtocolError) and exc.diagnostic:
                entry["diagnostic"] = exc.diagnostic
            with (folder / "errors.jsonl").open("a", encoding="utf-8") as log:
                log.write(encode(entry) + "\n")
            item.update(problem)
            stopped = True
    return observations, judgments, scores


def evaluate(folder, config, rows, paths=None, client=None):
    observations, judgments, scores = assess_cases(folder, config, rows, paths, client)
    runstore.jsonl(folder / "observations.jsonl", observations)
    runstore.jsonl(folder / "judgments.jsonl", judgments)
    runstore.jsonl(folder / "scores.jsonl", scores)
    runstore.jsonl(folder / "transport.jsonl", (dict(id=o["id"], traces=[t["trace"] for t in o["tracks"]])
                                               for o in observations))
    return batch_report.publish(folder, config, scores, len(observations), len(judgments))
