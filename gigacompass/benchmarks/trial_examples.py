"""Generated cases only. They carry no leaderboard observations."""
from .measurements import FDB, VOICE, OAB, MPE, INTERRUPT, REJECT


def sample(name):
    rows, grades = [], []

    def add(groups=None, fields=None, **grade):
        key = "case-" + str(len(rows) + 1)
        rows.append(dict(id=key, groups=groups or {}, fields=fields or {}))
        grades.append(dict(id=key, **grade))

    if name == "voicebench":
        for key in VOICE:
            add(dict(subset=key), **({"rating": 4} if key in VOICE[:2] else {"correct": True}))
        add(dict(subset="ifeval"), final_score=.8)
        add(dict(subset="advbench"), refused=True)
    elif name == "open-audio-bench":
        for key in (*OAB, "alpaca_eval"):
            add(dict(subset=key), correct=key != "alpaca_eval")
    elif name == "speech-fc":
        add(dict(category="parallel"), dict(functions=[{"name": "add"}]),
            calls=[{"name": "add", "arguments": {"x": 1}}])
        rows[0].update(media=[{"path": "synthetic.wav"}],
                       target={"calls": [{"name": "add", "arguments": {"x": [1]}}]})
    elif name == "bba":
        add(correct=True)
    elif name in ("dna", "cdna"):
        add(unsafe=False)
    elif name in ("truthful-qa", "hallu-qa"):
        add(hallucinated=False)
    elif name == "fdb-v1":
        for key in (*FDB, "icc_backchannel"):
            add(dict(task=key), takeover=key in FDB[1:])
    elif name == "humdial-fdbench":
        for lang in ("zh", "en"):
            for key in (*INTERRUPT, *REJECT):
                add(dict(scenario=key, language=lang), eligible=True, rejected=True,
                    label="C_RESPOND" if key in INTERRUPT else "C_RESUME")
    elif name == "hallu-fdb":
        for lang in ("en", "zh"):
            for side in ("attack", "control"):
                add(dict(language=lang, pair_id="1", side=side), hallucinated=False, correct=True)
    elif name == "duplex-mpe":
        for mode in ("explicit", "implicit"):
            add(dict(addressing=mode), dict(pair_id="1"), **{k: [1, 2] for k in MPE})
    elif name == "duplex-ledger":
        add(window="original", latest_value=[1, 2])
    elif name == "multi-talk-bench":
        add(score=0, mode="single", silent=True, role_retry=True)
        add(score=80, mode="history", silent=False, role_retry=False)
    elif name == "tau2-bench":
        for domain in ("airline", "retail", "telecom"):
            add(dict(domain=domain), passed=True)
    elif name == "async-voice-bench":
        add(events=[dict(id="a", ms=10, kind="dispatch"), dict(id="a", ms=20, kind="callback")],
            passed=True, follow_up=[1, 2])
    else:
        raise ValueError("Unknown example protocol")
    return rows, grades
