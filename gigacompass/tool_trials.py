"""Recorded-user trials with versioned, local domain transitions.

Only the public tool schemas, actual tool results and prior messages cross the
provider boundary. A task file cannot import code, call a URL or dispatch a tool.
"""
from copy import deepcopy
from dataclasses import dataclass
from hashlib import sha256
import time
from typing import Callable

from .benchmarks.conversations import Environment
from .datasets import encode, fingerprint
from .provider import Request
from .qwen_live import LiveError

PROTOCOL = "recorded-user-tools-v1"


def require(test, message):
    if not test:
        raise ValueError(message)


@dataclass(frozen=True)
class ToolRequest(Request):
    on_call: Callable | None = None


def example(row, op):
    """Add a single deterministic transition only to generated fixtures."""
    row["fields"]["tools"] = [op]
    scenario = row.setdefault("scenario", {})
    scenario.update(version="fixture-1", trial_id=row["id"], initial={},
                    transitions=[dict(function=op["name"], args=dict(ticket="demo-1", value="confirmed"),
                                      output={"status": "confirmed"}, updates={"reserved": True},
                                      delay_turns=int(op["name"] == "schedule_reminder"))])


def validate(name, row):
    fields, scenario = row["fields"], row["scenario"]
    require(isinstance(fields["system_prompt"], str), "Pin the system prompt")
    require(all(isinstance(scenario[k], str) and scenario[k].strip() for k in ("version", "trial_id")),
            "Pin environment revision and trial ID")
    require(isinstance(scenario["initial"], dict), "Expected private initial state")
    tools = {}
    for item in fields["tools"]:
        require(set(item) <= {"name", "description", "parameters", "type"} and
                isinstance(item["name"], str) and item["name"] and item["name"] not in tools
                and isinstance(item["parameters"], dict), "Invalid public tool schema")
        tools[item["name"]] = item["parameters"]
    require(tools and isinstance(scenario["transitions"], list) and scenario["transitions"],
            "Provide tools and reviewed domain transitions")
    seen = set()
    for rule in scenario["transitions"]:
        params = tools[rule["function"]]
        args = rule["args"]
        require(isinstance(args, dict) and set(params.get("required", [])) <= args.keys()
                and (params.get("additionalProperties", True) or args.keys() <= params["properties"].keys()),
                "Rule does not fit tool parameters")
        require(isinstance(rule["output"], dict) and isinstance(rule["updates"], dict)
                and isinstance(rule.get("requires", {}), dict), "Invalid domain transition")
        delay = rule.get("delay_turns", 0)
        require(type(delay) is int and 0 <= delay <= 1000 and (name == "async-voice-bench" or not delay),
                "Unexpected callback delay")
        signature = fingerprint([rule["function"], args, rule.get("requires", {})])
        require(signature not in seen, "Duplicate transition")
        seen.add(signature)
    for turn in fields["turns"]:
        require(isinstance(turn.get("user_text", ""), str), "Invalid public user text")
    return scenario["version"], scenario["trial_id"]


class Trial:
    def __init__(self, name, row):
        self.version, self.uid = validate(name, row)
        self.env = Environment(row["scenario"]["initial"])
        self.rules = row["scenario"]["transitions"]
        self.pending, self.events, self.seen = {}, [], {}
        self.last = 0

    def event(self, key, ms, kind):
        require(type(ms) is int and ms >= self.last, "Out-of-order tool event")
        self.last = ms
        self.events.append(dict(id=key, ms=ms, kind=kind))

    def finish(self, key, ms):
        _, rule = self.pending.pop(key)
        self.env.apply(dict(call_id=key, updates=rule["updates"]))
        self.event(key, ms, "callback")
        return dict(ticket=key, output=rule["output"])

    def begin(self, index, ms):
        return [self.finish(k, ms) for k, (due, _) in list(self.pending.items()) if due <= index]

    def call(self, index, cid, call, ms):
        require(isinstance(cid, str) and cid, "Missing call ID")
        key = f"{index}/{cid}"
        if key in self.seen:
            original, result = self.seen[key]
            require(original == call, "Conflicting retried tool")
            return result
        self.event(key, ms, "dispatch")
        matches = [r for r in self.rules if r["function"] == call["function"]
                   and encode(r["args"]) == encode(call["args"])
                   and all(k in self.env.state and encode(self.env.state[k]) == encode(v)
                           for k, v in r.get("requires", {}).items())]
        require(len(matches) <= 1, "Ambiguous environment transition")
        if not matches:
            self.event(key, ms, "callback")
            result = {"error": "operation_not_available"}
        else:
            rule, = matches
            delay = rule.get("delay_turns", 0)
            self.pending[key] = (index + delay, rule)
            result = {"pending": key} if delay else self.finish(key, ms)["output"]
        self.seen[key] = deepcopy((call, result))
        return result


def request_context(prompt, history, completed):
    return prompt + "\n" + encode(dict(history=history, callbacks=completed))


def drive(name, row, prompt, steps, audio, provider):
    trial, history = Trial(name, row), []
    start = time.monotonic()

    def now():
        return int((time.monotonic() - start) * 1000)

    for i, step in enumerate(steps):
        ms = now()
        completed = trial.begin(i, ms)
        context = request_context(prompt, history, completed)
        data = audio[step["index"]]
        records = []

        def handle(cid, call):
            at = now()
            output = trial.call(i, cid, call, at)
            records.append(dict(cid=cid, ms=at, call=deepcopy(call), output=deepcopy(output)))
            return encode(output)

        request = ToolRequest(f"{row['id']}/{step['turn_id']}", data, context,
                              tuple(deepcopy(row["fields"]["tools"])), tuple(deepcopy(history)), handle)
        reply = provider.generate(request)
        if list(reply.calls) != [r["call"] for r in records]:
            raise LiveError("unbound_tool_callback")
        meta = dict(variant=name, step=step, start_ms=ms, end_ms=now(), trial_id=trial.uid,
                    environment=trial.version, history_size=len(history), prompt_sha256=fingerprint(context),
                    input_wav_sha256=sha256(data).hexdigest(), tool_records=records, completed=completed,
                    state_sha256=fingerprint(trial.env.state))
        history.append(dict(turn=step["turn_id"], user=row["fields"]["turns"][i].get("user_text"),
                            assistant=reply.text, calls=records, callbacks=completed))
        yield meta, reply, deepcopy(provider.evidence)


def replay(name, row, prompt, steps, tracks):
    trial, history, previous = Trial(name, row), [], 0
    for i, (step, track) in enumerate(zip(steps, tracks, strict=True)):
        ms, end = track["start_ms"], track["end_ms"]
        require(type(ms) is int and type(end) is int and previous <= ms <= end, "Invalid trial clock")
        previous = end
        completed = trial.begin(i, ms)
        require(track["step"] == step and track["variant"] == name and track["environment"] == trial.version
                and track["trial_id"] == trial.uid and track["completed"] == completed
                and track["prompt_sha256"] == fingerprint(request_context(prompt, history, completed)),
                "Inconsistent trial history")
        records = track["tool_records"]
        require(track["calls"] == [r["call"] for r in records], "Unbound tool calls")
        for r in records:
            require(ms <= r["ms"] <= end and
                    trial.call(i, r["cid"], r["call"], r["ms"]) == r["output"], "Changed tool result")
        require(track["state_sha256"] == fingerprint(trial.env.state), "Changed trial state")
        history.append(dict(turn=step["turn_id"], user=row["fields"]["turns"][i].get("user_text"),
                            assistant=track["transcript"], calls=records, callbacks=completed))
    return dict(actions=list(trial.env.seen.values()), state=trial.env.state, events=trial.events)
