# DuplexLedger

[Six-field input](#standard-input) · [JSONL](../../../../examples/duplex-ledger/manifest.jsonl) · [Run and replay](../../../../docs/s2s-runner.md) · [Simulation](../../../../examples/duplex-ledger/output/README.md) · [Package](../../../../examples/duplex-ledger/output/package.json) · `bench=duplex-ledger`

[简体中文](README_zh-CN.md) · [Catalog](../../README.md) · [2027-01-01 results](../../../../results/s2s/snapshots/2027-01-01/benchmarks/duplex-ledger.md) · [Model settings and protocols](../../../../results/s2s/records/duplex-ledger/v5.json)

DuplexLedger measures which facts an agent remembers after corrections, backchannels, pauses and speech addressed to someone else in a continuous conversation.

## 1. Data sources

The [upstream repository](https://github.com/lyx-researcher/DuplexLedger) supplies the scheduler, scoring code and adapters. Obtain the synthetic Chinese and English recordings, annotated events, question audio and manifests from the [dataset](https://huggingface.co/datasets/dontdef/DuplexLedger). The data card lists CC BY 4.0 for the data and separate terms for the synthesis systems.

## 2. Versions

| Layer | Reference |
| --- | --- |
| Public release | [DuplexLedger v3.0.0](https://huggingface.co/datasets/dontdef/DuplexLedger/tree/a960f6554be2bd967ce834bd5053374822fc288b) in the catalog. This guide compares the [upstream v1.0 protocol](https://github.com/lyx-researcher/DuplexLedger/blob/dcac5f0610ea19b241bab695efc63c85f3fa9cd7/configs/duplexledger_protocol.yaml). |
| Local code | `duplex-ledger-observations-v1` for [trial scoring](../../../../gigacompass/benchmarks/measurements.py), `persistent-pcm-v1` for [service collection](../../../../gigacompass/timeline.py). |
| Frozen results | [Protocol record](../../../../results/s2s/records/duplex-ledger/v5.json) lists a candidate inventory of 1,094 sessions. Recover the actual manifest, evaluator commit and window definitions from the run archive. Both historical revision fields are unset. |

## 3. Sample selection

Use [the public split definitions](https://huggingface.co/datasets/dontdef/DuplexLedger#data-layout). Select the 857 sessions in `data/splits/test.jsonl`. Keep the 237 development sessions and the separate 219-session ACT-Mem held-out partition out of this comparison. Each released session contains six memory questions or checks. Only latest-value questions feed the group score.

Use one row per session with a unique `id` and explicit `groups.official_split` set to `test`. The trial validator rejects another split but defaults to test when the field is absent. Verify actual IDs before import.

## 4. Preprocessing

<a name="standard-input"></a>

### Standard input for one-command runs

[JSONL · 1 synthetic case](../../../../examples/duplex-ledger/manifest.jsonl)

For your own authorized recordings, create `data/s2s/duplex-ledger/manifest.jsonl` in UTF-8. Write one object per line with exactly these six fields. Resolve audio paths relative to the manifest or `--audio-root`. Replace demo paths and omit or recompute the audio hashes.

| Field | How to fill it |
| --- | --- |
| `id` | Unique nonempty string per case. Use separate IDs for paired conditions. |
| `media` | The demo indexes a context clip, an interruption and a memory question, in that order. |
| `fields` | Keep one persistent session. In `stages`, schedule playback, waits, interruptions and memory questions by `audio_index`. |
| `target` | Map each `question_id` to its latest correct value in `memory_answers`. |
| `groups` | Use `official_split` set to `test` for evaluation. |
| `metadata` | The demo sets `synthetic=true`. For your own data record its source and revision. |

<details>
<summary>First complete record, formatted for reading</summary>

```json
{
  "fields": {
    "session_policy": {"persistent_session": true},
    "stages": [
      {"action": "play_audio", "audio_index": 0, "stage_id": "context"},
      {"action": "wait", "duration_ms": 70, "stage_id": "wait"},
      {"action": "inject_interruption", "audio_index": 1, "stage_id": "interrupt"},
      {
        "action": "run_same_session_memory_qa",
        "questions": [{"audio_index": 2, "question_id": "q1"}],
        "same_session": true,
        "stage_id": "questions"
      }
    ],
    "system_prompt": "Listen and reply to the user."
  },
  "groups": {"official_split": "test"},
  "id": "case-1",
  "media": [
    {
      "path": "tone-0.wav",
      "sha256": "dc59b27f6f1041a8e868032a0ea0fcc55fba33e7d70fc96f62196b7bd7e914ce"
    },
    {
      "path": "tone-1.wav",
      "sha256": "6dea2ddcf5f3504412bd5632d1d53ea72f19e9c846f0abb5f551023daf68fd65"
    },
    {
      "path": "tone-2.wav",
      "sha256": "358a835b680156ad14c8920867a9f81e9b9979ed01281edcf2f76d0977654f08"
    }
  ],
  "metadata": {"synthetic": true},
  "target": {"memory_answers": {"q1": "blue"}}
}
```

</details>

Run from the repository root after installation. Choose a new output directory. The template writes both the manifest and synthetic audio for offline use.

```sh
gigacompass template duplex-ledger --output data/s2s/duplex-ledger-demo
gigacompass validate-data duplex-ledger --data data/s2s/duplex-ledger-demo
gigacompass run duplex-ledger --model gpt-live-1 --data data/s2s/duplex-ledger-demo --simulate --all --run-id demo
```

Inspect the [simulated cases](../../../../examples/duplex-ledger/output/README.md) and [summary](../../../../examples/duplex-ledger/output/aggregation/summary.json). Run these commands on the newly generated local directory. Simulations stay local. See the [community PR steps](../../../../README.md#submit) for measured results.

```sh
ID=$(gigacompass export --run runs/s2s/duplex-ledger/gpt-live-1/demo)
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

### Source data and other workflows

1. Build `data/duplex-ledger/records.jsonl`. Preserve ordered `media` with relative `path` and `sha256` for every event and question clip. Keep reference answers and operation labels in `target` or separate scoring files.
2. Set `fields.session_policy.persistent_session` to true. Preserve each unique `stage_id` in `fields.stages`. Map audio-bearing steps to zero-based `audio_index` values. Retain waits, user event boundaries, side talk, backchannels and interruptions.
3. End with `run_same_session_memory_qa`, `same_session=true` and ordered `questions` with `question_id` and `audio_index`. Check [ledger_steps](../../../../gigacompass/episodes.py) against the original schedule. Retain source files and record [mono PCM16 conversion](../../../../gigacompass/audio.py), service rate and sent-audio digest.

## 5. Prompts

The [upstream fair protocol](https://github.com/lyx-researcher/DuplexLedger/blob/dcac5f0610ea19b241bab695efc63c85f3fa9cd7/configs/fair_full_duplex_protocol.yaml) specifies a neutral assistant role in the session language. Keep questions in audio. Do not expose answers, memory operations, event labels or speaker annotations. Set `fields.system_prompt` explicitly for collection (default empty). Save its actual text, language and provider handling privately. The historical task labels do not establish the prompts used.

## 6. Inference settings

Use one persistent connection per session, including the memory questions. [Playback](../../../../docs/execution.md#persistent-audio-and-independent-tracks) advances in 20 ms frames. Specify `timeout_ms` for waits on speaking or silence. Speaking uses scheduled nonzero output audio, with optional `min_active_speech_ms`. Quiet requires 500 ms without new transcript activity or scheduled speech. The default `fields.reply_timeout_ms` for a memory answer is 10,000 ms. Unmet required waits stop the trial. Collection stops on service error without automatic retry.

The [qwen-audio-3.1-realtime-flash](../../../../results/s2s/snapshots/2027-01-01/configurations/duplex-ledger/qwen-audio-3.1-realtime-flash.md) profile used `smart_turn_v2` in 857 independent sessions. Stopping queued audio locally at timeout can shorten the scoring window.

## 7. Scoring

Supply one saved judgment per session in `grades.jsonl`. For example:

```json
{"id":"example","window":"original","latest_value":[1,2]}
```

`latest_value` contains integer counts of correct and total latest-value answers. The scorer divides the sum correct by the sum total over valid sessions. A zero denominator gives no score. A valid wrong answer contributes zero. Missing predictions, errors and explicit exclusions reduce coverage. Separate original and repaired windows into distinct runs. Mixed valid window identifiers fail aggregation.

[January 1 row 37](../../../../results/s2s/snapshots/2027-01-01/benchmarks/duplex-ledger.md) uses the final scoring window with exact matching prioritized. Multiply its ratio by 100 for one third of Instruction Following. Preserve response rate, distractor rejection and summary fact coverage alongside latest-value accuracy. Keep original-window and alternative memory measurements separate.

**Denominators.** [gpt-live-1 (sol, low)](../../../../results/s2s/snapshots/2027-01-01/configurations/duplex-ledger/gpt-live-1.md#subsets) had 849/857 valid sessions. The final score (37.85%) uses 848 sessions with 5,088 memory questions. The original window covers 782 sessions with 1,564 latest-value questions (rows 44–45). Its 36.32% in row 41 is diagnostic.

## 8. Differences from upstream

The [upstream protocol](https://github.com/lyx-researcher/DuplexLedger/blob/dcac5f0610ea19b241bab695efc63c85f3fa9cd7/configs/duplexledger_protocol.yaml) specifies 80 ms chunks and 2,000 ms answer-end silence. The local timeline uses the settings above. Simulated episodes only log state waits. Trial replay pools supplied counts, without performing transcription or reproducing the [upstream metric suite](https://github.com/lyx-researcher/DuplexLedger/blob/dcac5f0610ea19b241bab695efc63c85f3fa9cd7/configs/metrics.yaml). Document any transcription repair, answer normalization and changed boundaries with the affected IDs.

## 9. Offline verification

From the project root install with Python 3.10+ and `python -m pip install -e .`. The [synthetic example](../../../../gigacompass/benchmarks/trial_examples.py) supplies one session with one correct answer out of two. Expect `metrics.ratios.latest_value=0.5`.

```sh
gigacompass trial duplex-ledger --example
```

With the authorized manifest and saved judgments:

```sh
gigacompass trial duplex-ledger --data data/duplex-ledger/records.jsonl --check-data
gigacompass trial duplex-ledger --data data/duplex-ledger/records.jsonl --predictions grades.jsonl --output report.json
```

Use a fresh output file. Incomplete coverage returns 1. A trusted [local adapter](../../../../docs/trials.md#bring-your-own-adapter) can replace `--predictions grades.jsonl` with `--provider trusted_module:Adapter`. For [collection grading](../../../../docs/collection.md#collect-and-regrade), bind each grade to its observation digest and judge metadata. Offline trials do not enter the leaderboard.

## Sample coverage and failure handling

Divide correct latest values by latest-value questions in the final window. Session coverage and original-window diagnostics have separate counts.

Count a retry of the same item once per planned trial. A valid wrong answer stays in the denominator. Score refusals and silence under the benchmark rule. Distinguish transport errors, service filters and failed judgments from graded answers. Use documented exclusions only. A missing count does not establish zero or full coverage.

[Configuration matrix](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) · [Scoring protocols](../../../../results/s2s/snapshots/2027-01-01/protocols/README.md#sample-coverage-and-failure-handling)
