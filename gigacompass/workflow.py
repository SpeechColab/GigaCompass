"""Checkpointed diagnostic runs. No client in the CLI can initiate network traffic here."""
from collections import Counter, defaultdict
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory

from . import runstore as store
from .auxiliary import Pipeline, recipe
from .audio import convert_wav
from .benchmarks.fdb_probe import canonical
from .benchmarks.speech_fc import lines
from .datasets import fingerprint, local, prepare, read
from .demo import silence
from .manifests import slug
from .provider import Request, Response
from . import profiles
from .simulation import simulate

PROTOCOL = "offline-tool-diagnostic-v1"


def example(folder):
    (folder / "input.wav").write_bytes(silence(16000))
    tools = [{"name": "clock", "parameters": {"type": "object"}}]
    store.jsonl(folder / "records.jsonl", [
        dict(id=city.lower(), media=[{"path": "input.wav"}], groups={"subset": "synthetic"},
             fields=dict(system_prompt=f"Check the time in {city}", tools=tools),
             target={"expected_tool_calls": [{"function": "clock", "args": {"city": city}}]})
        for city in ("Tokyo", "Paris")])


def start(registry, args, *, pipeline=None, generate=simulate):
    if (args.model not in profiles.service_ids(registry, ("audio_input", "tool_calling", "mock_tool_reply", "duplex")) or args.task != "s2s"
            or (args.benchmark or args.named_benchmark) != "fdb-v3"
            or (args.benchmark and args.named_benchmark)):
        raise ValueError("Select one registered diagnostic model and fdb-v3")
    if args.delegate and registry.resolve("model", args.model)["provider"] != profiles.SEED:
        raise ValueError("Only SeedDuplex supports optional delegation")
    if not args.run or args.url or args.sha256 or args.predictions or args.save or args.provider:
        raise ValueError("Simulation requires --run and local data only")
    if (args.limit is not None and args.limit < 1) or args.retries not in range(4):
        raise ValueError("Choose a positive limit and zero to three retries")
    slug(args.run)
    spec = registry.resolve("benchmark", "fdb-v3", "s2s")
    model = dict(registry.resolve("model", args.model), delegate=args.delegate)
    provider = registry.resolve("provider", model["provider"])
    stages = recipe(slug(args.judge_version), args.rubric, args.delegate)
    if pipeline is not None:
        stages = pipeline.specs
    config = dict(run_id=args.run, model=model, provider=provider, profile=profiles.resolve(model), protocol=PROTOCOL,
                  custom_pipeline=pipeline is not None,
                  stages=stages, retries=args.retries, score=args.command == "evaluate",
                  simulated=True, limit=args.limit, parent=None)
    with TemporaryDirectory() as tmp:
        if args.example:
            if args.audio_root:
                raise ValueError("Cannot override the example audio")
            args.source_dir = Path(tmp)
            example(args.source_dir)
        cached = prepare(spec, root=args.data_root, source_dir=args.source_dir, data=args.data,
                         audio_root=args.audio_root, revision=args.revision, split=args.split,
                         sample_rate=args.sample_rate, offline=args.offline and not (
                             args.example or args.source_dir or args.data))
    data = Path(cached["records"])
    selected = list(lines(data))[:args.limit]
    inputs = (local(data.parent, s["media"][0]["path"]).read_bytes() for s in selected)
    manifest = read(data.parent / "manifest.json")
    manifest.update(revision=args.revision, split=args.split, selected=len(selected))
    folder = store.create(args.runs_root, config, manifest, selected, inputs)
    return resume(folder, generate, pipeline=pipeline)


def collect(folder, sample, index, number, config, generate):
    fields = sample["fields"]
    audio = local(folder, f"inputs/{index}.wav").read_bytes()
    request = Request(sample["id"], audio, fields["system_prompt"], tuple(deepcopy(fields["tools"])))
    key = f"{index:08}-{number:04}"
    attempt = dict(id=sample["id"], index=index, sample_sha256=fingerprint(sample), number=number)
    store.checkpoint(folder, key + "-begin", dict(attempt, phase="begin", at=store.now()))
    # Catch client failures only. Filesystem or process failures leave an open attempt.
    try:
        reply, trace = generate(deepcopy(config["model"]), request)
        if not isinstance(reply, Response):
            raise TypeError("Expected a Response")
        canonical(reply.calls)
        silent = not (reply.text or reply.calls or (reply.audio_wav and any(convert_wav(reply.audio_wav).pcm)))
        response_kind = "refusal" if reply.refused else "silence" if silent else "answer"
    except Exception as exc:
        retryable = isinstance(exc, (TimeoutError, ConnectionError))
        attempt.update(status="failed", reason=type(exc).__name__, retryable=retryable)
    else:
        event_file = "events/" + key + ".json"
        store.put(local(folder, event_file), trace)
        files = [event_file]
        output = None
        if reply.audio_wav:
            output = "audio/" + key + ".wav"
            store.atomic(local(folder, output), reply.audio_wav)
            files.append(output)
        hashes = store.seal(folder, files)
        prediction = dict(id=sample["id"], number=number, calls=list(reply.calls), text=reply.text,
                          response_kind=response_kind,
                          audio=output, audio_sha256=hashes.get(output), trace=event_file)
        attempt.update(status="collected", prediction=prediction, files=hashes)
    attempt.update(phase="end", at=store.now())
    store.checkpoint(folder, key + "-end", attempt)
    return attempt


def attempts_by_unit(folder, samples):
    pending, done = {}, defaultdict(list)
    for event in store.history(folder, samples):
        i = event["index"]
        if event["phase"] == "begin":
            if i in pending or event["number"] != len(done[i]) + 1:
                raise ValueError("Invalid attempt sequence")
            pending[i] = event
        else:
            if i not in pending or pending.pop(i)["number"] != event["number"]:
                raise ValueError("Missing attempt start")
            done[i].append(event)
    return done, pending


def resume(folder, generate=simulate, *, pipeline=None):
    with store.writer(folder):
        config = store.check(folder, include_outputs=False)
        if config["protocol"] != PROTOCOL or not config["simulated"]:
            raise ValueError("Unsupported run protocol")
        if (folder / "run.json").exists():
            store.check(folder)
            return read(folder / "summary.json")
        if config["custom_pipeline"] != (pipeline is not None) or (
                pipeline is not None and pipeline.specs != config["stages"]):
            raise ValueError("Resume with the original scoring pipeline")
        if read(folder / "environment.json") != store.environment():
            raise ValueError("Runtime changed. Start a new run")
        samples = list(lines(folder / "samples.jsonl"))
        done, pending = attempts_by_unit(folder, samples)
        for i, sample in enumerate(samples):
            records = done[i]
            if i in pending:
                last = dict(pending[i], at=store.now(), phase="end", status="failed",
                            reason="interrupted", retryable=True)
                store.checkpoint(folder, f'{i:08}-{last["number"]:04}-end', last)
                records.append(last)
            if config["parent"]:
                if not records:
                    raise ValueError("Missing parent prediction history")
                continue
            while not records or (records[-1].get("retryable") and len(records) <= config["retries"]):
                records.append(collect(folder, sample, i, len(records)+1, config, generate))
        return finalize(folder, config, samples, done, pipeline or Pipeline(config["stages"]))


def score(folder, run_id, version=None, rubric=None, *, pipeline=None):
    config = store.check(folder)
    parent = read(folder / "run.json")
    judge = config["stages"][-1]
    if pipeline is not None:
        stages = pipeline.specs
    elif config["custom_pipeline"]:
        raise ValueError("Supply an explicit pipeline to rescore a custom run")
    else:
        stages = recipe(slug(version or judge["version"]), rubric or judge["model"][6:],
                        config["model"]["delegate"])
    config["custom_pipeline"] = pipeline is not None
    config.update(parent=dict(id=config["run_id"], identity=parent["identity"],
                              predictions=parent["artifacts"]["predictions.jsonl"]),
                  stages=stages, score=True, run_id=slug(run_id))
    samples = list(lines(folder / "samples.jsonl"))
    inputs = ((folder / f"inputs/{i}.wav").read_bytes() for i in range(len(samples)))
    child = store.create(folder.parents[3], config, read(folder / "data_manifest.json"),
                         samples, inputs, parent=folder)
    return resume(child, pipeline=pipeline)


def finalize(folder, config, samples, done, pipeline):
    cache = store.StepCache(folder)
    if config["parent"]:
        for entry in lines(folder / "prior.jsonl"):
            if entry["status"] == "ok":
                cache.setdefault(entry["cache_key"], entry["result"])
    attempts, predictions, failures, judgments, verdicts = [], [], [], [], []
    for i, sample in enumerate(samples):
        uid = sample["id"]
        records = done[i]
        for r in records:
            adopted = r is records[-1] and r["status"] == "collected"
            attempts.append({**{k: v for k, v in r.items() if k != "prediction"}, "adopted": adopted})
            if r["status"] == "failed":
                failures.append(dict(id=uid, stage="inference", number=r["number"],
                                     reason=r["reason"], final=r is records[-1]))
        pred = records[-1].get("prediction")
        verdict = dict(id=uid, groups=sample["groups"], score=None, status="inference_error")
        verdicts.append(verdict)
        if pred is None:
            continue
        predictions.append(pred)
        verdict["response_kind"] = pred["response_kind"]
        if not config["score"]:
            verdict["status"] = "unscored"
            continue
        audio = local(folder, pred["audio"]).read_bytes() if pred["audio"] else None
        entries = pipeline.assess(pred, sample["target"]["expected_tool_calls"], cache, audio)
        judgments.extend(dict(e, id=uid) for e in entries)
        final = entries[-1]
        if final["status"] != "ok":
            verdict["status"] = final["status"]
            failures.append(dict(id=uid, stage=final["stage"]["name"], reason=final["status"], final=True))
        else:
            verdict.update(status="valid", **final["result"])
    files = []
    for name, rows in [("attempts", attempts), ("predictions", predictions), ("failures", failures),
                       ("judgments", judgments), ("adjustments", []),
                       ("transcripts", [e for e in judgments if e["stage"]["name"] == "asr"])]:
        files.append(name + ".jsonl")
        store.jsonl(local(folder, files[-1]), rows)
    if config["parent"] and store.digest(folder / "predictions.jsonl") != config["parent"]["predictions"]:
        raise ValueError("Rescore altered predictions")
    summary = summarize(config, verdicts, len(attempts), len(predictions))
    groups = defaultdict(list)
    for v in verdicts:
        groups[v["groups"].get("subset", "all")].append(v)
    store.put(local(folder, "scores.json"), dict(cases=verdicts, higher_is_better=True,
              groups={k: totals(v) for k, v in groups.items()}, overall=summary["overall"]))
    store.put(local(folder, "summary.json"), summary)
    store.atomic(local(folder, "report.md"), markdown(summary).encode())
    files += ["summary.json", "scores.json", "report.md"]
    identity = read(folder / "identity.json")
    store.put(local(folder, "run.json"), dict(summary, identity=identity["identity"],
              created=identity["created"], finished=store.now(), artifacts=store.seal(folder, files),
              checkpoints=store.seal(folder, store.checkpoint_names(folder))))
    return summary


def totals(verdicts):
    valid = [v["score"] for v in verdicts if v["status"] == "valid"]
    return dict(total=len(verdicts), valid=len(valid), correct=sum(valid), zero=valid.count(0),
                accuracy=sum(valid)/len(valid) if len(valid) == len(verdicts) and valid else None)


def summarize(config, verdicts, attempts, collected):
    overall = totals(verdicts)
    errors = sum(v["status"] not in ("valid", "unscored") for v in verdicts)
    overall.update(attempts=attempts, collected=collected, errors=errors,
                   breakdown=dict(Counter(v["status"] for v in verdicts)),
                   responses=dict(Counter(v["response_kind"] for v in verdicts if "response_kind" in v)))
    status = "incomplete" if errors else "scored" if config["score"] else "inferred"
    return dict(run_id=config["run_id"], model=config["model"]["id"], protocol=PROTOCOL,
                parent=config["parent"], simulated=True, eligible_for_leaderboard=False,
                status=status, judge=config["stages"][-1], overall=overall)


def markdown(report):
    counts = report["overall"]
    value = counts["accuracy"]
    return (f'# Offline diagnostic · {report["run_id"]}\n\n'
            f'Model `{report["model"]}` · {report["status"]} · synthetic service only\n\n'
            f'Judge `{report["judge"]["model"]}` version `{report["judge"]["version"]}`\n\n'
            '| Units | Attempts | Collected | Valid | Correct | Zero | Errors | Accuracy |\n'
            '| --- | --- | --- | --- | --- | --- | --- | --- |\n'
            f'| {counts["total"]} | {counts["attempts"]} | {counts["collected"]} | '
            f'{counts["valid"]} | {counts["correct"]} | {counts["zero"]} | {counts["errors"]} | '
            f'{value if value is not None else "unavailable"} |\n\n'
            'No leaderboard eligibility. No semantic or full-corpus score.\n')


def find_run(root, run_id):
    base = local(root.resolve(), "s2s/fdb-v3")
    matches = list(base.glob("*/" + slug(run_id)))
    if len(matches) != 1:
        raise ValueError("Expected one run ID in the selected runs root")
    return local(base, str(matches[0].relative_to(base)))
