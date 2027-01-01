# AsyncVoiceBench · Background tasks and follow-up questions

[Six-field input](#standard-input) · [JSONL](../../../../examples/async-voice-bench/manifest.jsonl) · [Run and replay](../../../../docs/s2s-runner.md) · [Simulation](../../../../examples/async-voice-bench/output/README.md) · [Package](../../../../examples/async-voice-bench/output/package.json) · `bench=async-voice-bench`

[简体中文](README_zh-CN.md) · [Catalog](../../README.md) · [2027-01-01 results](../../../../results/s2s/snapshots/2027-01-01/benchmarks/async-voice-bench.md) · [Settings and protocols](../../../../results/s2s/records/async-voice-bench/v4.json)

Can a voice agent modify or cancel work in progress and still answer the caller while results are pending? Measure completion and responsiveness separately.

## 1. Data sources

The public [XLive benchmark](https://github.com/HengtaoWu/xlive/tree/main/benchmark) supplies the episode format, task sandbox, duplex runner and evaluation instructions. [AsyncVoiceBench on Hugging Face](https://huggingface.co/datasets/HengtaoWu/AsyncVoiceBench) describes the recordings. Use authorized episode definitions and their matching WAV files. Keep the transcripts, hidden materials and grading rubrics on the evaluator side.

## 2. Versions

- Reference sources for this guide are the [catalogued dataset revision](https://huggingface.co/datasets/HengtaoWu/AsyncVoiceBench/tree/ca4716d54186b63f75da15868c802b8a7eb8a499) and [XLive instructions at `704ebf5`](https://github.com/HengtaoWu/xlive/blob/704ebf5111eca17682b1c7312239f8a71cd72368/benchmark/README.md).
- The [January 1 protocol](../../../../results/s2s/records/async-voice-bench/v4.json) includes a candidate inventory digest for 100 English episodes. Dataset and scorer revisions remain null. Resolve the actual episode list, runner, transcription engine and judge from the run artifacts before attributing these references to a historical score.
- GigaCompass uses `async-voice-bench-observations-v1` for local grade replay and `recorded-user-tools-v1` for recorded-user rehearsal or service collection.

## 3. Sample selection

The [upstream inventory](https://github.com/HengtaoWu/xlive/blob/704ebf5111eca17682b1c7312239f8a71cd72368/benchmark/README.md#dataset) has 100 English episodes across 29 templates, with 456 utterances and 199 operations (144 starts, 38 changes, 10 cancellations and 7 retries). An episode is one trial. Retain the episode ID, all turns and operation references. Preserve the source order and list any selected prefix, exclusions and failed attempts. Avoid selecting a best retry.

## 4. Preprocessing

<a name="standard-input"></a>

### Standard input for one-command runs

[JSONL · 1 synthetic case](../../../../examples/async-voice-bench/manifest.jsonl)

For your own authorized recordings, create `data/s2s/async-voice-bench/manifest.jsonl` in UTF-8. Write one object per line with exactly these six fields. Resolve audio paths relative to the manifest or `--audio-root`. Replace demo paths and omit or recompute the audio hashes.

| Field | How to fill it |
| --- | --- |
| `id` | Unique nonempty string per case. Use separate IDs for paired conditions. |
| `media` | Use one clip per user turn. Each `audio_index` is a zero-based index into this list. |
| `fields` | Set up `agent_context`, `tools` and ordered `turns`. The demo spans three user turns and a delayed tool response. |
| `target` | List expected operations in `required_ops`. Each entry counts toward the expected number of completions. |
| `groups` | Use `{}` when no breakdown is needed. |
| `metadata` | Set `scenario.initial` and `scenario.transitions`. In the synthetic example, `delay_turns=1` defers the result by one turn. |

<details>
<summary>First complete record, formatted for reading</summary>

```json
{
  "fields": {
    "agent_context": {"currency": "USD", "weekday": "Monday"},
    "system_prompt": "Listen and reply to the user.",
    "tools": [
      {
        "description": "Record a simulated selection.",
        "name": "schedule_reminder",
        "parameters": {
          "additionalProperties": false,
          "properties": {"ticket": {"type": "string"}, "value": {"type": "string"}},
          "required": ["ticket", "value"],
          "type": "object"
        }
      }
    ],
    "turns": [
      {"audio_index": 0, "turn_id": "u1"},
      {"audio_index": 1, "turn_id": "u2"},
      {"audio_index": 2, "turn_id": "u3"}
    ]
  },
  "groups": {},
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
  "metadata": {
    "scenario": {
      "initial": {},
      "transitions": [
        {
          "args": {"ticket": "demo-1", "value": "confirmed"},
          "delay_turns": 1,
          "function": "schedule_reminder",
          "output": {"status": "confirmed"},
          "updates": {"reserved": true}
        }
      ],
      "trial_id": "case-1",
      "version": "fixture-1"
    },
    "synthetic": true
  },
  "target": {"required_ops": ["schedule_reminder"]}
}
```

</details>

Run from the repository root after installation. Choose a new output directory. The template writes both the manifest and synthetic audio for offline use.

```sh
gigacompass template async-voice-bench --output data/s2s/async-voice-bench-demo
gigacompass validate-data async-voice-bench --data data/s2s/async-voice-bench-demo
gigacompass run async-voice-bench --model gpt-live-1 --data data/s2s/async-voice-bench-demo --simulate --all --run-id demo
```

Inspect the [simulated cases](../../../../examples/async-voice-bench/output/README.md) and [summary](../../../../examples/async-voice-bench/output/aggregation/summary.json). Run these commands on the newly generated local directory. Simulations stay local. See the [community PR steps](../../../../README.md#submit) for measured results.

```sh
ID=$(gigacompass export --run runs/s2s/async-voice-bench/gpt-live-1/demo)
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

### Source data and other workflows

Match `data/episodes/<episode_id>.json` to the files in `data/audio/<episode_id>/`. Retain trigger rules, timing, timezone and original provenance. Upstream streams 16 kHz mono PCM16 in 20 ms frames including silence. Document any altered gaps, resampling or speech boundary detection.

For [local collection](../../../../docs/episodes.md#scripted-tools), store a unique `id` and ordered `media` entries with relative paths and SHA-256. Map each recording once using `fields.turns` with a unique `turn_id` and zero-based `audio_index`. Keep audio and event timestamps on the same clock. The [WAV converter](../../../../gigacompass/audio.py) preserves the source rate unless configured otherwise. Record the rate actually sent by the provider.

## 5. Prompts

Upstream supplies public context, a domain catalog and callable tools. The caller's goals and reference answers remain hidden. For local execution, pin `fields.system_prompt` and `fields.tools`. [interactions.plan](../../../../gigacompass/interactions.py) appends only the available string values of `now`, `weekday`, `user_city` and `currency` from `fields.agent_context`. Keep other required public context explicit in the approved instructions.

[request_context](../../../../gigacompass/tool_trials.py) adds previous user text when authorized, generated replies, tool records and completed callbacks. Retain prompt, schema and judge template revisions. The historical per-model prompt text was not recorded.

## 6. Inference settings

For each trial specify `scenario.version`, distinct `scenario.trial_id`, private `scenario.initial` and [reviewed transitions](../../../../docs/execution.md#recorded-user-and-tool-environments). Each rule matches `function`, exact `args` and optional `requires`, returns public `output` and applies private `updates`. With `delay_turns = 1` the model receives a pending ticket immediately and the result at the start of the next turn. Keep one environment revision per run.

Each user recording opens a session. Call IDs are scoped to that session. Inconsistent retries fail. Save the [profile](../../../../configs/models/), model revision, generation options, timers, speech recognition settings, tool policy and initial state. The [selected settings](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) include `smart_turn_v2` for QwenAudio 3.1 Realtime Flash and native high for GPT-Realtime-2. Other decoding and timing values require original logs. Service collection stops on failure without automatic retries.

## 7. Scoring

For direct [trial replay](../../../../docs/trials.md), each grade has a matching `id`, boolean `passed`, `follow_up` counts [answered, eligible] and `events`. A synthetic grade looks like this.

```json
{"id":"case-1","passed":true,"follow_up":[1,2],"events":[{"id":"a","kind":"dispatch","ms":10},{"id":"a","kind":"callback","ms":20}]}
```

[Local scoring](../../../../gigacompass/benchmarks/measurements.py) requires nondecreasing, nonnegative timestamps. Each dispatch ID is unique and permits one later callback. Unfinished work cannot receive a passing verdict. False counts as zero. Errors, missing predictions and documented exclusions reduce coverage.

- `metrics.mean` is the pass fraction among valid episodes. Upstream Pass@1 checks operations, arguments and resulting state in one attempt.
- `metrics.ratios.follow_up` divides summed answered counts by summed eligible counts over valid episodes. Zero eligible turns gives null. Time from dispatch to callback does not measure the onset of a substantive spoken response.
- The [snapshot](../../../../results/s2s/snapshots/2027-01-01/scoring.json) gives rows 81 and 82 equal weight, converts the mean to points and assigns it 1/5 of Agent / Tool Use. Latency remains diagnostic. gpt-realtime-2 has 94/100 valid at [collection](../../../../results/s2s/snapshots/2027-01-01/configurations/async-voice-bench/gpt-realtime-2.md), then one judge exclusion and [93 scored](../../../../results/s2s/snapshots/2027-01-01/configurations/async-voice-bench/gpt-realtime-2.md). The recorded 0.688 and 0.782142857… give 73.51 points. Use actual eligible follow-up counts rather than 93 as the follow-up denominator.

## 8. Differences from upstream

The [official runner and metrics](https://github.com/HengtaoWu/xlive/blob/704ebf5111eca17682b1c7312239f8a71cd72368/benchmark/README.md#metrics) use continuous duplex playback, asynchronous backend events, programmatic checks and separate judgments of heard speech. Upstream reports the metrics separately and requires missing or failed infrastructure runs to be resolved for a complete comparison. GigaCompass can replay supplied judgments on a partial set. Its turn-indexed local callbacks cannot establish real-time latency or official task success. Verify the runner, observation window, judge and exclusions before comparing scores.

## 9. Offline verification

Install from the checkout root with `python -m pip install -e .`. A fully covered trial exits with status 0. With incomplete coverage, `trial` writes the requested report and exits with status 1.

Use Python 3.10+ and fresh directories. Neither the synthetic trial nor the rehearsal contacts a service.

```sh
gigacompass trial async-voice-bench --example
python -m gigacompass.collection fixture async-voice-bench runs/async-input
python -m gigacompass.collection run async-voice-bench --model qwen-audio-3.1-live --rehearse --data runs/async-input/manifest.jsonl --limit 1 --run runs/async-check
```

Expect `mean = 1` and `ratios.follow_up = 0.5` in the [fixed example](../../../../gigacompass/benchmarks/trial_examples.py). In the [rehearsal](../../../../tests/test_tool_trials.py), check the first pending ticket and the next turn's completion in `observations.jsonl`. Rehearsal supplies no independent grade.

For a private manifest and saved grades matching the example schema, run:

```sh
gigacompass trial async-voice-bench --data data/async-voice-bench/records.jsonl --check-data
gigacompass trial async-voice-bench --data data/async-voice-bench/records.jsonl --predictions grades.jsonl --output report.json
```

A trusted trial plugin implementing `collect` and `assess` may replace saved grades. Substitute `--provider trusted_module:Adapter` for `--predictions grades.jsonl` using your actual module and class. For [collection grading](../../../../docs/collection.md#collect-and-regrade), supply `passed` and `follow_up` with the observation ID, digest and judge model, version and rubric. Replay supplies `events`. Local trial results are ineligible for ranking. Live calls require authorized recordings and may incur charges.

## Sample coverage and failure handling

Average episode Pass@1 and answered follow-ups divided by eligible follow-ups. A missing follow-up answer on an eligible question is a failure. Never use episodes as the question denominator.

Count a retry of the same item once per planned trial. A valid wrong answer stays in the denominator. Score refusals and silence under the benchmark rule. Distinguish transport errors, service filters and failed judgments from graded answers. Use documented exclusions only. A missing count does not establish zero or full coverage.

[Configuration matrix](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) · [Scoring protocols](../../../../results/s2s/snapshots/2027-01-01/protocols/README.md#sample-coverage-and-failure-handling)
