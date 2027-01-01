"""One FDB v3 run, with a checkpoint after each paid operation."""
from copy import deepcopy
from hashlib import sha256

from . import runstore
from .benchmarks import fdb_batch, fdb_judge, fdb_tools
from .catalog import ROOT
from .collection import audio_bytes, request_fields, require
from .datasets import encode, fingerprint, local
from .demo import silence
from .fdb_report import publish
from .manifests import read
from .provider import Response
from .qwen_live import LiveError
from .runtime import adapter
from .simulation import simulate
from .run_session import checkpoint, failure_category
from .tool_trials import ToolRequest

NAME = "fdb-v3"
PROTOCOL = "fdb-v3-run-v1"


def example(folder):
    folder.mkdir(parents=True, exist_ok=False)
    (folder / "audio").mkdir()
    for name in ("one", "two"):
        (folder / "audio" / (name + ".wav")).write_bytes(silence(16000))
    source = ROOT / "examples/fdb-v3/manifest.jsonl"
    (folder / "manifest.jsonl").write_bytes(source.read_bytes())


def check_case(row):
    fields = row["fields"]
    require(isinstance(fields.get("tools"), list), "Expected fields.tools array")
    fdb_batch.validate(NAME, row)
    for i, call in enumerate(row["target"]["expected_tool_calls"]):
        for value in call["args"].values():
            if isinstance(value, str) and value.startswith("$RESULT"):
                match = fdb_judge.REFERENCE.fullmatch(value)
                require(match and int(match[1]) < i, "Invalid reference to previous tool call")
    for tool in fields["tools"]:
        schema = tool["parameters"]
        props = schema.get("properties", {})
        required = schema.get("required", [])
        require(tool["name"].strip() and schema.get("type") == "object" and isinstance(props, dict)
                and isinstance(required, list) and all(isinstance(k, str) and k in props for k in required)
                and all(isinstance(p, dict) for p in props.values()), "Invalid function parameter schema")
    for key in ("difficulty", "domain", "scenario_id"):
        if key in row["groups"]:
            require(isinstance(row["groups"][key], str) and row["groups"][key].strip(), "Invalid " + key)


def collect(config, row, path, client, folder, number):
    prompt, tools = request_fields(NAME, row)
    callbacks = fdb_tools.Callbacks(tools)
    request = ToolRequest(row["id"], audio_bytes(path, row["media"][0]), prompt,
                          deepcopy(tools), on_call=callbacks)
    if client is None:
        # A fixed mock prediction, independent of references. Demo 2 deliberately misses a call.
        args = {"order_id": "A1"} if tools[0]["name"] == "track_order" else {"query": "lamp"}
        reply = Response(calls=(dict(function=tools[0]["name"], args=args),), text="Offline demo")
        result, info = simulate(config["model"], request, reply=reply)
        trace = info["transport"]
    else:
        result = client.generate(request)
        trace = client.evidence
    calls = list(result.calls)
    times = [e["elapsed_ms"] for e in trace.get("timeline", []) if e.get("event") == "tool"]
    if len(callbacks.events) == len(calls):
        calls = [dict(call, call_id=event["call_id"]) for call, event in zip(calls, callbacks.events)]
    if len(times) == len(calls):
        calls = [dict(call, elapsed_ms=ms) for call, ms in zip(calls, times)]
    obs = dict(id=row["id"], input_sha256=fingerprint(row), calls=calls, transcript=result.text,
               callbacks=callbacks.events, transport=trace)
    if result.audio_wav:
        name = f"audio/{number:06d}.wav"
        (folder / name).write_bytes(result.audio_wav)
        obs["audio"] = dict(path=name, sha256=sha256(result.audio_wav).hexdigest())
    return obs


def judge(row, obs, spec, prefix, replay):
    observation_hash = fingerprint(obs)

    def compare(i, pair):
        def evaluate():
            if spec["model"] == "offline-exact":
                return dict(passed=encode(pair["expected"]) == encode(pair["actual"]),
                            model=spec["model"], reason="Offline exact argument check")
            return fdb_judge.request(spec, pair)
        binding = fingerprint([row["id"], spec, observation_hash, pair])
        answer = checkpoint(prefix.with_suffix(f".judge-{i}.json"), binding, None if replay else evaluate)
        if answer is None:
            raise MissingJudgment
        return answer
    return fdb_judge.assess(row["target"]["expected_tool_calls"], obs["calls"], spec, compare,
                            obs["callbacks"])


class MissingJudgment(Exception):
    pass


def assess_cases(folder, config, rows, paths=None, client=None):
    replay = paths is None
    require(read(folder / "run.json")["config_sha256"] == fingerprint(config) and
            config["protocol"] == PROTOCOL and config["samples_sha256"] == fingerprint(rows),
            "Input samples do not match this run")
    observations, judgments, scores = [], [], []
    stopped = False
    for number, row in enumerate(rows):
        uid = row["id"]
        prefix = folder / "evidence" / f"{number:06d}"
        item = dict(id=uid, groups=row["groups"], status="not_attempted")
        scores.append(item)
        if stopped:
            continue
        stage = "inference"
        failure = prefix.with_suffix(".failure.json")
        try:
            def generate():
                return collect(config, row, paths[number][0], client, folder, number)
            obs = checkpoint(prefix.with_suffix(".observation.json"), fingerprint([config, row]),
                             None if replay else generate)
            if obs is None:
                if failure.exists():
                    item.update(read(failure))
                continue
            if "audio" in obs:
                audio = local(folder.resolve(), obs["audio"]["path"])
                require(sha256(audio.read_bytes()).hexdigest() == obs["audio"]["sha256"],
                        "Output audio hash mismatch")
            observations.append(obs)
            stage = "judge"
            verdict = judge(row, obs, config["judge"], prefix, replay)
            judgments.append(dict(id=uid, scorer=fdb_judge.SCORER, **verdict))
            score = fdb_batch.score(NAME, row, dict(calls=obs["calls"], semantic=verdict))
            item.update(score, passed=verdict["passed"])
        except MissingJudgment:
            item.update(read(failure) if failure.exists() else dict(status="unjudged"))
        except (LiveError, TimeoutError, OSError) as exc:
            if replay or (isinstance(exc, OSError) and exc.filename):
                raise
            problem = dict(status=stage + "_error", category=failure_category(exc))
            runstore.put(failure, problem)
            with (folder / "errors.jsonl").open("a", encoding="utf-8") as log:
                log.write(encode(dict(id=uid, **problem)) + "\n")
            item.update(problem)
            stopped = True
    return observations, judgments, scores


def evaluate(folder, config, rows, paths=None, client=None):
    observations, judgments, scores = assess_cases(folder, config, rows, paths, client)
    runstore.jsonl(folder / "observations.jsonl", observations)
    runstore.jsonl(folder / "transport.jsonl", (dict(id=o["id"], trace=o["transport"]) for o in observations))
    runstore.jsonl(folder / "judgments.jsonl", judgments)
    runstore.jsonl(folder / "scores.jsonl", scores)
    return publish(folder, config, scores, len(observations))


def configure(config, judge_model):
    config.update(protocol=PROTOCOL, judge=fdb_judge.profile(judge_model or "gpt-4o", config["simulated"]),
                  tools=fdb_tools.VERSION)
