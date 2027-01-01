# Collect prepared audio and grade saved replies

The `collection` entry point runs a fixed number of prepared recordings. It is
separate from the single-request `evaluate` diagnostics and from `trial` replay.
For single recordings each selected track opens a fresh session. No benchmark score is published.

See [service execution](execution.md) and [offline episodes](episodes.md) for multi-turn, multi-track and tool adapters.

## Try it offline

~~~sh
python -m gigacompass.collection fixture speech-fc runs/fixture
python -m gigacompass.collection run speech-fc --model qwen-audio-3.1-live \
  --data runs/fixture/manifest.jsonl --limit 1 --simulate --run runs/local
python -m gigacompass.collection grade --run runs/local \
  --data runs/fixture/manifest.jsonl --output runs/report.json
python -m gigacompass.submissions export runs/report.json --model qwen-audio-3.1-live \
  --config runs/local/settings.json --mode native --output runs/reduced.json
~~~

The fixture simulates a different tool from the reference. Expect one valid
observation, zero accuracy and `origin=simulation` in the reduced package. The
collector requires an explicit transport. Every example in this guide is offline.
Use a new private directory for each recording session. Keep private outputs outside Git.

To verify the full collection matrix from a trusted checkout run
`python scripts/check_collection.py runs/matrix.csv`. The script uses a temporary
directory, blocks outbound sockets, tests one fixture per supported combination,
and records gaps explicitly. An external grade in this check is a fixed synthetic
label. It conveys no evidence about a service's quality.

## Input contract

Use [local staging](staging.md) to assemble subsets with separate media roots.

Prepare JSONL as in [trial replay](trials.md). The [per-task guides](../tasks/s2s/benchmarks)
describe subsets and expected judgments. Keep a unique `id`, the scoring `target` and
`groups`, and one entry in `media` with a relative `path` and `sha256`. Use `--audio-root` for
a separate media root during both collection and grading. Symlinks are rejected.
The selected prefix and all its media are verified before opening a connection.

Pin `fields.system_prompt` as the exact string to send. Use an empty string if that
is the protocol. The collector does not read the question transcript as a prompt.
SpeechFC uses its fixed instruction and `fields.functions`. FDB v3 uses
`fields.tools` and its supplied system prompt. Tool return messages are simulated.
References never enter requests. For integer PCM WAV the default installation is sufficient.
For floating-point WAV, MP3 or FLAC install `.[codecs]`, record the decoder version and retain the
original file. The trace records the decoded WAV digest and the transport records
its sent PCM digest. Mixdown and sample-rate conversion can change results.

| Protocol | Supported input | Scoring boundary |
| --- | --- | --- |
| `speech-fc`, `fdb-v3` | One tool request per recording | Local arguments, multiplicity and strict calls. Semantic judgments require additional evidence |
| `voicebench`, `open-audio-bench`, `bba`, `dna`, `cdna`, `hallu-qa`, `truthful-qa` | One prepared question per session | Supply reviewed transcripts and grades separately |
| `fdb-v1`, `hallu-fdb` | One continuous prepared track per row | Requires external timing or content judgments |
| `fdb-v1-5` | Two prepared tracks in clean and interrupted order | Two sessions per row. Supply a paired label. Does not reproduce adaptive playback |
| `multi-talk-bench` | A single continuous meeting and `minimal_system_prompt` or `system_prompt` | Explicit [segment policy](execution.md#multitalkbench-session-policy). No automatic fallback |

These are local recording protocols. Published settings, live service behavior,
audio schedules and external judges require separate verification. For interactive
tasks and multi-turn sessions use [the execution guide](execution.md). See also
[offline episodes](episodes.md) and [trial replay](trials.md).

## Collect and regrade

The ten built-in audio profiles are `qwen-audio-3.1-live`,
`qwen-audio-3.1-realtime-plus`, `qwen-audio-3.1-realtime-flash`, `gpt-live-1`,
`gpt-live-astra-medium`, `gpt-live-1.2-astra-high`, `gpt-realtime-2`, `seeduplex`, `doubao-seed-realtime-1.0` and `moss-live`. Only use `--live` with approved audio,
credentials and budget. It sends the selected audio and prompt to the service
and may incur charges. Install `.[s2s]` for live transports. Consult the model and
provider manifests for required environment names. GPT Live uses its declared backend.
Seed supports optional `--delegate` for the tool protocols. Service errors stop the
batch and leave the remaining cases missing. No automatic retries are performed.
Generated fixtures are blocked in live mode.

The run directory holds settings, a JSONL observation log, per-track model replies,
timestamps and reply audio when available. Inspect the output and use the
appropriate judge on each reply. Keep its transcript, language, version, rubric
and raw verdict privately. For tasks needing grades add `--judgments grades.jsonl` to
the grade step. Each row must use the observation's ID and digest. For example a
BBA verdict has the following form.

~~~json
{"id":"case-1","observation_sha256":"replace-with-digest","judge":{"model":"reviewer","version":"1","rubric":"answer-v1"},"correct":true}
~~~

The benchmark guide lists the other grade fields. Collection sets the MultiTalk
mode, FDB paired track names and tool calls. A grade cannot replace those fields.
A changed waveform, wrong digest or mixed judge versions fail validation. Missing
grades reduce coverage and return a nonzero exit code after writing the report.
Do not infer a judgment from an empty response. `grade` never contacts a model.

## Regrade a private collection locally

For the seven single-turn QA tasks and FDB v3, `gigacompass.assessment.assess`
accepts trusted local Python callbacks. SpeechFC already grades tool structures
locally. No client is loaded from a file supplied by a contributor. The following
smoke test uses fixed outputs and makes no service requests.

~~~python
from pathlib import Path
from tempfile import TemporaryDirectory
from gigacompass.collection import fixture, run
from gigacompass.assessment import assess

with TemporaryDirectory() as tmp:
    root = Path(tmp)
    fixture("bba", root / "demo")
    data = root / "demo/manifest.jsonl"
    run("bba", data, root / "saved", "qwen-audio-3.1-live", 1, simulated=True)
    report = assess(
        data, root / "saved", root / "review",
        transcribe=lambda wav: "synthetic transcript",
        asr_spec={"model": "fixture-asr", "version": "1"},
        judge=lambda name, row, text, calls: {"correct": False},
        judge_spec={"model": "fixture-judge", "version": "1", "rubric": "demo"},
    )
    assert report["assessment"]["complete"] and report["simulated"]
~~~

The transcript adapter receives verified reply WAV bytes only. The judge receives
the benchmark, the private input row including the reference, the transcript
and parsed calls. For QA return one typed field from the [trial protocol](trials.md).
For FDB v3 return a boolean semantic decision. A transcript adapter is optional
for tool judgments. Use the rubric authorized for the trial. Strict tool matches
do not substitute for semantic decisions.

Each review creates `judgments.jsonl` and `report.json` under a fresh directory.
The report records assessment coverage, failures, versions and digests. An empty
transcript, exception or invalid verdict leaves the judgment missing. Check
`assessment.complete` before interpreting results. Keep both files private.
Use a fresh review directory to change a rubric. Replaying a collection report
with `trial --predictions` checks the selected prefix, retains the collection
metadata and preserves simulation provenance. A manual JSONL file cannot
establish the original run's provenance.
