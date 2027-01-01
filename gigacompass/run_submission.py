"""Verify a complete one-command S2S run locally and reduce it for review."""
import json

from . import batch_report, batch_run, collection, fdb_report, fdb_run, fdb_submission, run_judge
from .benchmarks import fdb_judge
from .collection import require
from . import profiles
from .datasets import encode, fingerprint, local
from .manifests import read, unique
from .run_session import checkpoint
from .runner import RUNNERS
from .submissions import digest, flag, project, summarize, validate
from .trials import runners

LEGACY = "s2s-run-1"
SCHEMA = "s2s-run-2"


def public_results(name, origin, metrics, coverage):
    if name == fdb_run.NAME:
        return fdb_submission.public_metrics(metrics, origin), {}
    return metrics, batch_report.group_results(name, metrics, coverage["valid"], coverage["planned"])


def batch_settings(name, simulated, judge):
    if name in run_judge.RULES:
        require(judge == "local-rules", "Expected the local rules scorer")
        profile = run_judge.rules(name)
    else:
        require(judge in (("offline-scripted",) if simulated else fdb_judge.MODELS), "Unexpected judge")
        profile = run_judge.profile(name, simulated, judge)
    return dict(execution=collection.route(name), execution_mode="simulate" if simulated else "live",
                delegate=False, judge=judge, judge_version=profile["version"],
                judge_temperature=profile.get("temperature"), judge_max_tokens=profile.get("max_tokens"),
                asr=profile.get("asr"), rubric_sha256=fingerprint(profile))


def check_settings(data, model, rows):
    name, settings = data["benchmark"], data["settings"]
    require(name in RUNNERS and profiles.supported(model), "Unsupported one-command benchmark or model")
    require(all(row["status"] == "valid" for row in rows), "Incomplete selection")
    available = settings["available"]
    require(type(available) is int and available >= len(rows), "Invalid selection counts")
    dataset = digest(settings["dataset_sha256"])
    if available == len(rows):
        require(dataset == data["manifest_sha256"], "Full selection differs from the dataset")
    expected = dict(available=available, dataset_sha256=dataset, provider=model["provider"])
    if data["schema"] == SCHEMA:
        profiles.verify_public(model, settings["profile"], replay=data["origin"] in ("replay", "simulation"))
        expected["profile"] = settings["profile"]
    else:
        require("schema_version" not in model, "A new profile requires a versioned result package")
    if name == fdb_run.NAME:
        fdb_submission.check_settings(data, rows, expected)
    else:
        require(data["protocol"] == batch_run.PROTOCOL, "Unexpected runner protocol")
        expected.update(scorer=runners()[name].protocol(name), simulated=data["origin"] == "simulation")
        if settings["execution_mode"] == "replay":
            require(data["origin"] in ("replay", "simulation"), "Replay cannot claim live inference")
            expected.update(execution_mode="replay", judge_sha256=digest(settings["judge_sha256"]))
        else:
            require(data["origin"] in ("provider", "simulation"), "Expected a provider or simulation run")
            expected.update(batch_settings(name, data["origin"] == "simulation", settings["judge"]))
    require(encode(settings) == encode(expected), "Unrecognized or inconsistent public settings")


def verify_config(config, registry):
    name, model = config["benchmark"], config["model"]
    require(name in RUNNERS and config["eligible_for_leaderboard"] is False, "Expected a local S2S run")
    spec = registry.resolve("model", model["id"])
    require(model["revision"] == spec["revision"] and config["provider"]["id"] == spec["provider"],
            "Registered model and saved revision or provider differ")
    simulated = flag(config["simulated"])
    replay = config.get("mode") == "replay"
    origin = "simulation" if simulated else "replay" if replay else "provider"
    settings = dict(available=config["available"], dataset_sha256=config["dataset_sha256"],
                    provider=spec["provider"])
    if "profile" in config:
        profiles.verify_public(spec, profiles.public(config["profile"]), replay=replay)
        if not replay:
            require(config["profile"] == profiles.resolve(spec), "Unexpected parameter sources")
        settings["profile"] = profiles.public(config["profile"])
    else:
        require("schema_version" not in spec, "Missing inference profile")
    if name != fdb_run.NAME:
        settings["simulated"] = simulated
    if replay:
        original = config["collection"]
        require(original.get("profile") == config.get("profile"), "Collection profile mismatch")
        require(config["protocol"] == batch_run.PROTOCOL and original["simulated"] is simulated
                and original["model"] == model["id"] and original["revision"] == model["revision"]
                and original["provider"] == spec["provider"] and original["benchmark"] == name,
                "Inconsistent replay settings")
        settings.update(scorer=config["scorer"])
        if name != fdb_run.NAME:
            settings.update(execution_mode="replay", judge_sha256=fingerprint(config["judge"]))
        return batch_run, settings, origin

    require(model == dict(spec, delegate=False) and config["provider"] == registry.resolve("provider", spec["provider"]),
            "Saved model or provider settings differ from the registered adapter")
    if name == fdb_run.NAME:
        settings.update(fdb_submission.verify_profile(config))
    else:
        judge = config["judge"]["model"]
        settings.update(batch_settings(name, simulated, judge), scorer=config["scorer"])
        expected = run_judge.profile(name, simulated, None if name in run_judge.RULES else judge)
        require(config["mode"] == settings["execution_mode"] and config["execution"] == settings["execution"]
                and encode(config["judge"]) == encode(expected), "Inconsistent execution or judge profile")
    return RUNNERS[name], settings, origin


def records(path):
    with path.open(encoding="utf-8") as stream:
        return [json.loads(line, object_pairs_hook=unique) for line in stream]


def export_run(directory, registry, mode="native", adjustments=None):
    folder = directory.resolve()
    require(folder.is_dir(), "Supply the complete S2S run directory, not a summary file")
    config = read(local(folder, "config.json"))
    engine, settings, origin = verify_config(config, registry)
    replay = config.get("mode") == "replay"

    samples = records(local(folder, "samples.jsonl"))
    require(samples and type(config["planned"]) is int and len(samples) == config["planned"],
            "Selected sample count changed")
    require(config["simulated"] or not any(r["metadata"].get("synthetic") for r in samples),
            "Template inputs require simulation")
    local(folder, "run.json")
    evidence = local(folder, "evidence")
    require(evidence.is_dir() and not any(p.is_symlink() for p in evidence.iterdir()),
            "Expected local checkpoint files")
    observations, judgments, scores = engine.assess_cases(folder, config, samples)
    require(len(samples) == len(observations) == len(judgments) and
            all(s["status"] == "valid" for s in scores),
            "Incomplete evidence. Restore missing files or resume the run before exporting.")
    for key, expected in (("observations", observations), ("judgments", judgments), ("scores", scores)):
        require(encode(records(local(folder, key + ".jsonl"))) == encode(expected),
                key + ".jsonl differs from saved checkpoints")
    if engine is batch_run:
        summary = batch_report.summary(config, scores, len(observations), len(judgments))
    else:
        summary, _ = fdb_report.summary(config, scores, len(observations))
    require(encode(read(local(folder, "aggregation/summary.json"))) == encode(summary),
            "Summary differs from the verified case scores")

    if replay and len(samples) == config["available"]:
        require(config["evidence_sha256"] == fingerprint({v["id"]: v for v in judgments}),
                "Replay differs from the recorded judgments")
    if engine is batch_run and not replay:
        for index, (obs, verdict) in enumerate(zip(observations, judgments, strict=True)):
            require(encode(verdict["judge"]) == encode(config["judge"]), "Unexpected case judge")
            if settings["asr"]:
                binding = fingerprint([obs["tracks"][0]["audio"]["sha256"], settings["asr"]])
                transcript = checkpoint(evidence / f"{index:06d}.asr.json", binding, None)
                require(isinstance(transcript, str) and transcript == verdict["transcript"],
                        "Missing or inconsistent transcription")
    return reduce_verified(config, registry, settings, origin, samples, observations,
                           judgments, scores, summary, mode, adjustments)


def reduce_verified(config, registry, settings, origin, samples, observations, judgments, scores,
                    summary, mode="native", adjustments=None):
    """Project verified observations onto the strict public schema."""
    name, model = config["benchmark"], config["model"]
    rows = []
    for sample, obs, score in zip(samples, observations, scores, strict=True):
        require(sample["id"] == obs["id"] == score["id"], "Observation ID mismatch")
        if config.get("mode") != "replay":
            require(fingerprint(sample) == obs["input_sha256"], "Observation input mismatch")
        case = dict(score, input_sha256=obs["input_sha256"])
        rows.append(project(name, case, importing=False))
    coverage, metrics = summarize(name, rows)
    metrics, groups = public_results(name, origin, metrics, coverage)
    # Free-form labels are pseudonymized before aggregation. The diagnostic scores must survive reduction.
    require(all(encode(summary[k]) == encode(v) for k, v in groups.items()), "Group scores changed during export")
    package = dict(schema=SCHEMA if "profile" in config else LEGACY, benchmark=name, protocol=config["protocol"],
                   model=model["id"], revision=model["revision"], mode=mode, origin=origin,
                   configuration=fingerprint(config), manifest_sha256=config["samples_sha256"],
                   source_sha256=fingerprint([summary, observations, judgments, scores]),
                   settings=settings, cases=rows, coverage=coverage, metrics=metrics, **groups,
                   adjustments={} if adjustments is None else adjustments,
                   review_status="pending", eligible_for_leaderboard=False)
    package["package_id"] = fingerprint(package)
    return validate(package, registry)
