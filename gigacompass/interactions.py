"""Small offline tool environments for scripted audio. Never execute a model tool."""
from copy import deepcopy

from .benchmarks.conversations import Environment
from .datasets import encode, fingerprint

TASKS = ("tau-voice", "tau2-bench", "async-voice-bench")
VERSION = "local-tool-sandbox-v1"
OPERATIONS = {"retail": "reserve_item", "airline": "reserve_seat", "telecom": "set_plan",
              "async": "schedule_reminder"}


def tool(domain):
    return dict(name=OPERATIONS[domain], description="Record a simulated selection.",
                parameters=dict(type="object", additionalProperties=False,
                                properties=dict(ticket=dict(type="string"), value=dict(type="string")),
                                required=["ticket", "value"]))


def plan(name, row, prompt):
    fields = row["fields"]
    if name == "async-voice-bench":
        context = fields["agent_context"]
        allowed = {k: context[k] for k in ("now", "weekday", "user_city", "currency") if k in context}
        if not all(isinstance(v, str) for v in allowed.values()):
            raise ValueError("Expected simple agent context")
        prompt += "\n" + encode(allowed)
        domain = "async"
    else:
        domain = fields["domain"] if name == "tau-voice" else row["groups"]["domain"]
        if domain not in ("retail", "airline", "telecom"):
            raise ValueError("Unknown sandbox domain")
    # No reference dialogue, grading criteria or private environment state in this prompt.
    steps = [dict(kind=name, index=t["audio_index"], turn_id=t["turn_id"],
                  domain=domain, environment=VERSION) for t in fields["turns"]]
    ids = [s["turn_id"] for s in steps]
    if not all(isinstance(k, str) and k for k in ids) or len(ids) != len(set(ids)):
        raise ValueError("Expected unique user turn IDs")
    return prompt, steps


class Sandbox:
    """Process each ticket once, deferring async completion by one user turn."""
    def __init__(self, row):
        self.env = Environment(row.get("scenario", {}).get("initial", {}))
        self.pending = {}
        self.issued = {}
        self.events = []

    def advance(self, step, calls, ms):
        start = len(self.events)
        for key, action in self.pending.items():
            self.env.apply(action)
            self.events.append(dict(id=key, ms=ms, kind="callback"))
        self.pending.clear()
        op = OPERATIONS[step["domain"]]
        for call in calls:
            args = call["args"]
            if (call["function"] != op or not isinstance(args, dict) or set(args) != {"ticket", "value"}
                    or not all(isinstance(v, str) and v.strip() for v in args.values())):
                raise ValueError("Unknown operation or invalid sandbox arguments")
            key = args["ticket"]
            action = dict(call_id=key, updates={op: args["value"]})
            if key in self.issued:
                if self.issued[key] != action:
                    raise ValueError("Conflicting retry")
                continue
            self.issued[key] = action
            self.events.append(dict(id=key, ms=ms, kind="dispatch"))
            if step["domain"] == "async":
                self.pending[key] = action
            else:
                self.env.apply(action)
                self.events.append(dict(id=key, ms=ms, kind="callback"))
        return dict(events=self.events[start:], pending=list(self.pending),
                    state_sha256=fingerprint(self.env.state))


def replay(row, tracks):
    env = Sandbox(row)
    clock = 0
    for t in tracks:
        if t["start_ms"] != clock or t["end_ms"] < clock:
            raise ValueError("Invalid interaction clock")
        clock = t["end_ms"]
        if env.advance(t["step"], t["calls"], clock) != t["effects"]:
            raise ValueError("Inconsistent tool history")
    return dict(events=deepcopy(env.events), actions=list(env.env.seen.values()), state=env.env.state)
