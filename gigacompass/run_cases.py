"""Six-field S2S boundary. Labels and environment state stay on the scoring side."""
from copy import deepcopy
from tempfile import TemporaryDirectory
from pathlib import Path
from shutil import copyfile

from . import collection, episodes, interactions, meetings, runstore
from .benchmarks import speech_fc
from .benchmarks.measurements import QA
from .collection import require
from .standard_input import validate
from .trials import runners


def standard(name, source):
    """Make the public view of a verified collection without changing the signed source."""
    row = deepcopy(source)
    groups = row.get("groups", {})
    target = row.get("target", {})
    metadata = row.get("metadata", {})
    fields = row["fields"]
    if row.get("synthetic"):
        metadata["synthetic"] = True
    if name in interactions.TASKS:
        metadata["scenario"] = row["scenario"]
    if name == "audio-mc":
        groups.update(axis=row["axis"], audio_cue=row["audio_cue"])
        target.update(rubrics=row["rubrics"])
        if "grading_row" in row:
            target["grading_row"] = row["grading_row"]
    return dict(id=row["id"], fields=fields, groups=groups, metadata=metadata,
                target=target, media=episodes.media_items(name, row))


def native(name, source):
    row = deepcopy(source)
    if name in interactions.TASKS:
        row["scenario"] = row["metadata"]["scenario"]
    if name == "audio-mc":
        row.update(axis=row["groups"]["axis"], audio_cue=row["groups"]["audio_cue"],
                   rubrics=row["target"]["rubrics"],
                   turns=[dict(index=i+1, audio_file=m["path"], sha256=m.get("sha256"))
                          for i, m in enumerate(row["media"])])
    return row


def template(name, folder):
    with TemporaryDirectory() as temp:
        src = Path(temp) / "fixture"
        collection.fixture(name, src)
        rows = [standard(name, r) for r in speech_fc.lines(src / "manifest.jsonl")]
        if name == "speech-fc":
            second = deepcopy(rows[0])
            second["id"] = "case-2"
            second["target"]["calls"][0]["arguments"]["x"] = [2]
            rows.append(second)
        for row in rows:
            target, fields = row["target"], row["fields"]
            if name in QA:
                target.update(question="What is two plus two?", reference="Four")
            if name == "speech-fc":
                fields["system_prompt"] = speech_fc.PROMPT
                fields["functions"] = [dict(name="add", description="Add one to x.",
                    parameters=dict(type="object", properties={"x": {"type": "integer"}}, required=["x"]))]
            if name == "duplex-ledger":
                target["memory_answers"] = {"q1": "blue"}
            if name == "duplex-mpe":
                target["gold_answer"] = "blue"
            if name == "async-voice-bench":
                target["required_ops"] = [fields["tools"][0]["name"]]
            if name == "tau2-bench":
                fields["domain"] = row["groups"]["domain"]
                target["evaluation_criteria"] = {"reward_basis": ["DB"]}
            if name == "hallu-fdb":
                target["answer"] = "A tone"
            if name == "multi-talk-bench":
                target["target_alignment"] = ["Confirm the order"]
        folder.mkdir(parents=True)
        for audio in src.glob("*.wav"):
            copyfile(audio, folder / audio.name)
        runstore.jsonl(folder / "manifest.jsonl", rows)


def check(name, source):
    row = native(name, source)
    runners()[name].validate(name, row)
    require(row["media"], "At least one recording required")
    if name in episodes.PROGRAMS:
        episodes.program(name, row)
    else:
        collection.request_fields(name, row)
        require(len(row["media"]) == (2 if name == "fdb-v1-5" else 1), "Unexpected recording count")
    target = row["target"]
    if name in QA:
        require(isinstance(target, dict) and target, "Provide the question and reference or rubric")
    if name == "speech-fc":
        case = speech_fc.read_case(row)
        names = {tool["name"] for tool in case.tools}
        require(names and len(names) == len(case.tools) and all(fn in names for fn, _ in case.expected),
                "Expected distinct functions and declared reference calls")
    if name == "duplex-mpe":
        require(row["fields"]["pair_id"] and "gold_answer" in target, "Missing pair ID or answer")
    if name == "hallu-fdb":
        require("answer" in target, "Missing reference answer")
    if name == "multi-talk-bench":
        require(target.get("target_alignment"), "Missing participant reference")
    if name in ("tau2-bench", "tau-voice"):
        basis = target["evaluation_criteria"]["reward_basis"]
        require(isinstance(basis, list) and basis and all(isinstance(k, str) and k for k in basis),
                "Expected named reward criteria")
    if name == "async-voice-bench":
        require(isinstance(target["required_ops"], list) and target["required_ops"], "Missing operations")
    if name == "duplex-ledger":
        questions = [s["question"] for s in episodes.program(name, row)[1] if s["kind"] == "memory_qa"]
        require(questions and all(k in target["memory_answers"] for k in questions), "Missing memory answer")
    if name == "audio-mc":
        require(isinstance(row["rubrics"], list) and all(row["rubrics"]), "Expected rubric list")


def inputs(name, data, audio_root):
    rows, paths = validate(data, lambda row: check(name, row), audio_root)
    collection.preflight(name, [native(name, row) for row in rows])
    if name in ("duplex-mpe", "hallu-fdb"):
        def pair_key(row):
            group = row["groups"]
            if name == "duplex-mpe":
                return row["fields"]["pair_id"], group["addressing"]
            side = group["side"]
            return group["language"], group.get("pair_id") or row["id"].removesuffix("-" + side), side

        require(len({pair_key(row) for row in rows}) == len(rows), "Duplicate pair side")
    if name == "multi-talk-bench":
        require(len({r["fields"].get("carry_transcript") for r in rows}) == 1,
                "Separate meeting policies into different runs")
        for row, files in zip(rows, paths, strict=True):
            fields = row["fields"]
            if "segment_ends_ms" in fields:
                meetings.windows(fields, collection.audio_bytes(files[0], row["media"][0]))
            elif "carry_transcript" in fields:
                raise ValueError("Transcript handoff requires segment boundaries")
    return rows, paths
