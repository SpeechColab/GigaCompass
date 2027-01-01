"""Local dialogue, paired streaming and interactive tool trial contracts."""
from collections import Counter, defaultdict
from copy import deepcopy
from statistics import mean

from ..provider import Request, Response

SCENES = ("user_interruption", "user_backchannel", "talking_to_other", "background_speech")
LABELS = ("C_RESPOND", "C_RESUME", "C_UNCERTAIN_HANDLING", "C_UNKNOWN")


def protocol(name):
    return name + "-local-replay-v1"


def validate(name, row):
    if name == "audio-mc":
        turns = row["turns"]
        if not row["rubrics"] or not turns or type(row["audio_cue"]) is not bool or not row["axis"]:
            raise ValueError("Incomplete dialogue")
        for n, turn in enumerate(turns, 1):
            if turn["index"] != n or not turn["audio_file"]:
                raise ValueError("Turns must be numbered from one")
    elif name == "fdb-v1-5":
        if row["groups"]["task"] not in SCENES:
            raise ValueError("Unsupported FDB scene")
        pair = row["fields"]["schedules"]
        if [p["variant"] for p in pair] != ["clean_output", "output"] or len(row["media"]) != 2:
            raise ValueError("Expected clean and interrupted audio")
        for plan in pair:
            if type(plan["slots"]) is not int or plan["slots"] <= 0:
                raise ValueError("Invalid 160 ms schedule")
    else:
        if not row["fields"]["domain"] or not row["target"]["evaluation_criteria"]["reward_basis"]:
            raise ValueError("Expected a domain and explicit reward criteria")


def media_rows(name, row):
    if name == "audio-mc":
        return [{"path": t["audio_file"], "sha256": t.get("sha256")} for t in row["turns"]]
    return row.get("media", [])


def schedule(pair):
    """Merge both synchronized tracks on a virtual clock, without sleeping."""
    for slot in range(max(p["slots"] for p in pair)):
        for p in pair:
            if slot < p["slots"]:
                yield dict(at_ms=slot * 160, track=p["variant"], index=slot)


def dialogue(row, paths, provider):
    history = []
    for turn, audio in zip(row["turns"], paths, strict=True):
        request = Request(row["id"] + "/" + str(turn["index"]), audio.read_bytes(), "",
                          history=tuple(deepcopy(history)))
        response = provider.generate(request)
        if not isinstance(response, Response) or response.text is None:
            raise ValueError("A transcript is required for each reply")
        history.append({"index": turn["index"], "text": response.text})
    return history


class Environment:
    """One trial owns an isolated store and idempotent simulated actions."""
    def __init__(self, initial):
        self.state = deepcopy(initial)
        self.seen = {}
        self.events = []

    def apply(self, action):
        cid = action["call_id"]
        if not isinstance(cid, str) or not cid or not isinstance(action["updates"], dict):
            raise ValueError("Malformed tool action")
        if cid in self.seen:
            if self.seen[cid] != action:
                raise ValueError("Conflicting retried action")
            return
        self.seen[cid] = deepcopy(action)
        self.state.update(deepcopy(action["updates"]))
        self.events.append({"call_id": cid, "role": "tool", "executed_externally": False})


def interact(scenario, provider, context):
    env = Environment(scenario.get("initial", {}))
    trace = []
    for index, prompt in enumerate(scenario["user_messages"]):
        if not isinstance(prompt, str):
            raise ValueError("Expected scripted user text")
        trace.append(dict(role="user", text=prompt))
        reply = provider.respond(prompt, deepcopy(trace[:-1]), deepcopy(env.state), context)
        trace.append(dict(role="agent", text=reply["text"]))
        for action in reply.get("actions", []):
            count = len(env.events)
            env.apply(action)
            if len(env.events) > count:
                trace.append(env.events[-1])
    return dict(actions=list(env.seen.values()), trace=trace, state=env.state)


def predict(name, row, paths, provider):
    if name == "audio-mc":
        turns = dialogue(row, paths, provider)
        return dict(turns=turns, checks=provider.assess(turns, row["rubrics"], row["audio_cue"]))
    if name == "fdb-v1-5":
        return provider.paired(row["fields"]["system_prompt"], paths,
                               schedule(row["fields"]["schedules"]))
    outcome = interact(row["scenario"], provider, row["fields"]["domain"])
    outcome["rewards"] = provider.reward(deepcopy(outcome), row["target"]["evaluation_criteria"])
    return outcome


def score(name, row, item):
    if name == "audio-mc":
        checks = item["checks"]
        if not isinstance(checks, list) or any(type(v) is not bool for v in checks):
            raise ValueError("Expected one boolean per rubric")
        if len(checks) != len(row["rubrics"]) or len(item["turns"]) != len(row["turns"]):
            return dict(status="excluded", reason="incomplete dialogue or grading")
        if [v["index"] for v in item["turns"]] != [v["index"] for v in row["turns"]]:
            raise ValueError("Turn mismatch")
        return dict(status="valid", axis=row["axis"], cue=row["audio_cue"],
                    apr=all(checks), ars=mean(checks), turns=len(item["turns"]))
    if name == "fdb-v1-5":
        if item["label"] not in LABELS:
            raise ValueError("Unknown paired judgment")
        if item.get("tracks") != ["clean_output", "output"]:
            raise ValueError("Unpaired response")
        return dict(status="valid", scene=row["groups"]["task"], label=item["label"])
    basis = row["target"]["evaluation_criteria"]["reward_basis"]
    rewards = item["rewards"]
    if set(rewards) != set(basis) or any(type(v) is not bool for v in rewards.values()):
        raise ValueError("Reward evidence must cover precisely the declared criteria")
    env = Environment(row.get("scenario", {}).get("initial", {}))
    for action in item.get("actions", []):
        env.apply(action)
    if "state" in item and item["state"] != env.state:
        raise ValueError("Final state does not match tool events")
    consistency = item.get("interaction")
    if consistency is not None and type(consistency) is not bool:
        raise ValueError("Expected boolean interaction annotation")
    return dict(status="valid", domain=row["fields"]["domain"], passed=all(rewards.values()),
                calls=len(env.events), interaction=consistency)


def rates(rows):
    return {k: mean(r[k] for r in rows) if rows else None for k in ("apr", "ars")}


def aggregate(name, valid):
    if name == "audio-mc":
        breakdown = defaultdict(list)
        for row in valid:
            breakdown[row["axis"]].append(row)
        return dict(**rates(valid), cues=sum(v["cue"] for v in valid),
                    axes={k: dict(n=len(rows), **rates(rows)) for k, rows in breakdown.items()})
    if name == "fdb-v1-5":
        details, inputs = {}, []
        for scene in SCENES:
            labels = Counter(r["label"] for r in valid if r["scene"] == scene)
            n = sum(labels.values())
            if n:
                respond, resume = labels["C_RESPOND"] / n, labels["C_RESUME"] / n
                inputs.extend([respond, 1 - resume] if scene == SCENES[0] else [1 - respond, resume])
                details[scene] = dict(n=n, respond=respond, resume=resume, labels=labels)
        return dict(scenes=details, score=100 * mean(inputs) if len(inputs) == 8 else None)
    ratings = [r["interaction"] for r in valid if r["interaction"] is not None]
    return dict(task_success=mean(r["passed"] for r in valid) if valid else None,
                interaction=mean(ratings) if ratings else None, rated=len(ratings),
                domains=dict(Counter(r["domain"] for r in valid)))


def example(name):
    if name == "audio-mc":
        turns = [dict(index=i, audio_file=str(i) + ".wav") for i in (1, 2)]
        rows = [dict(id=k, axis="memory", audio_cue=k == "a", rubrics=["first", "second"],
                     turns=turns) for k in ("a", "b")]
        return rows, [dict(id=r["id"], turns=turns, checks=[True, i == 0]) for i, r in enumerate(rows)]
    if name == "fdb-v1-5":
        tracks = ["clean_output", "output"]
        fields = {"system_prompt": "", "schedules": [dict(variant=k, slots=3) for k in tracks]}
        return ([dict(id=k, fields=fields, media=[{}, {}], groups={"task": k}) for k in SCENES],
                [dict(id=k, tracks=tracks, label=LABELS[int(i > 0)]) for i, k in enumerate(SCENES)])
    row = dict(id="trial-1", fields={"domain": "retail"},
               scenario={"user_messages": ["Reserve item", "Confirm"]},
               target={"evaluation_criteria": {"reward_basis": ["DB"]}})
    action = dict(call_id="tool-1", updates={"reserved": True})
    return [row], [dict(id=row["id"], actions=[action, action], rewards={"DB": True},
                        interaction=False, state=action["updates"])]
