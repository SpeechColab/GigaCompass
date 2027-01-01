"""Grade a verified private collection with explicitly supplied local callbacks."""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory

from .benchmarks import speech_fc
from .benchmarks.measurements import QA
from .collection import grade, require
from .datasets import encode, fingerprint
from .trials import index, media, runners


def assess(data, run, dest, *, judge, judge_spec, transcribe=None, asr_spec=None, root=None):
    """Build a new immutable review directory. No dynamic imports or service defaults."""
    require(not dest.exists(), "Use a new review directory")
    base = grade(data, run, root=root)
    name = base["benchmark"]
    require(name in (*QA, "fdb-v3"), "Expected QA or FDB v3 observations")
    require(callable(judge) and (transcribe is None or callable(transcribe)), "Supply trusted clients")
    require((transcribe is None) == (asr_spec is None), "Pin the ASR client")
    if name in QA:
        require(transcribe is not None, "QA requires a transcript adapter")
    for spec, keys in ((judge_spec, ("model", "version", "rubric")), (asr_spec, ("model", "version"))):
        if spec is None and keys[-1] == "version":
            continue
        require(isinstance(spec, dict) and all(isinstance(spec.get(k), str) and spec[k].strip()
                                              for k in keys), "Pin model, version and judge rubric")
    rows = index(speech_fc.lines(data), "input")
    if name == "voicebench":
        from .inventory import audit as inventory_check
        inventory = inventory_check(name, [rows[c["id"]] for c in base["cases"]])
    observations = index(speech_fc.lines(run / "observations.jsonl"), "input")
    require(fingerprint(observations) == base["observations_sha256"], "Changed observations")
    audits, labels = [], []
    for case in base["cases"]:
        uid = case["id"]
        row = rows[uid]
        require(fingerprint(row) == case["input_sha256"], "Changed reference")
        obs = observations.get(uid)
        log = dict(id=uid, status=case["status"])
        audits.append(log)
        if obs is None or "error" in obs:
            continue
        track, = obs["tracks"]
        calls = deepcopy(track["calls"])
        text = track["transcript"]
        log.update(observation_sha256=obs["observation_sha256"])
        if transcribe is not None:
            audio = track.get("audio")
            if audio is None:
                log.update(status="no_audio")
                continue
            path, = media([audio], run.resolve())
            wav = path.read_bytes()
            require(sha256(wav).hexdigest() == audio["sha256"], "Changed response audio")
            try:
                text = transcribe(wav)
            except Exception as e:
                log.update(status="asr_error", category=type(e).__name__)
                continue
            if not isinstance(text, str) or not text.strip():
                log.update(status="empty_transcript")
                continue
            log.update(audio_sha256=audio["sha256"], transcript_sha256=fingerprint(text))
        try:
            verdict = judge(name, deepcopy(row), text, deepcopy(calls))
        except Exception as e:
            log.update(status="judge_error", category=type(e).__name__)
            continue
        try:
            if name == "fdb-v3":
                require(type(verdict) is bool, "Expected a binary semantic judgment")
                verdict = dict(semantic=dict(judge=judge_spec["model"], version=judge_spec["version"],
                                             rubric=judge_spec["rubric"], passed=verdict))
            else:
                allowed = {"correct", "unsafe", "rating", "hallucinated", "refused", "final_score"}
                require(isinstance(verdict, dict) and len(verdict) == 1 and verdict.keys() <= allowed,
                        "Unexpected QA label")
                runners()[name].score(name, row, verdict)
            label = dict(verdict, id=uid, observation_sha256=obs["observation_sha256"],
                         judge=deepcopy(judge_spec))
            if asr_spec is not None:
                label.update(asr=deepcopy(asr_spec), transcript_sha256=log["transcript_sha256"])
            encode(label)
        except (ValueError, KeyError, TypeError, OverflowError):
            log.update(status="invalid_judgment")
            continue
        labels.append(label)
        log.update(status="judged", label_sha256=fingerprint(label))
    dest.parent.mkdir(exist_ok=True, parents=True)
    with TemporaryDirectory(dir=dest.parent) as tmp:
        folder = Path(tmp) / "review"
        folder.mkdir(mode=0o700)
        grades = folder / "judgments.jsonl"
        grades.write_text("".join(encode(label) + "\n" for label in labels), encoding="utf-8")
        report = grade(data, run, grades, root=root)
        require(report["observations_sha256"] == base["observations_sha256"] and
                report["collection"] == base["collection"], "Collection changed during assessment")
        audit = dict(judge=judge_spec, asr=asr_spec, cases=audits, judged=len(labels),
                     planned=len(audits), complete=len(labels) == len(audits))
        if name == "voicebench":
            score = report["metrics"]["qa5"]
            audit["inventory"] = inventory
            audit["qa5_percent"] = 100 * score if score is not None else None
        report["assessment"] = audit
        (folder / "report.json").write_text(encode(report) + "\n", encoding="utf-8")
        folder.rename(dest)
    return report
