# τ-Voice 1.0 · Task completion

[Six-field input](#standard-input) · [JSONL](../../../../examples/tau-voice/manifest.jsonl) · [Run and replay](../../../../docs/s2s-runner.md) · [Simulation](../../../../examples/tau-voice/output/README.md) · [Package](../../../../examples/tau-voice/output/package.json) · `bench=tau-voice`

[简体中文](README_zh-CN.md) · [Catalog](../../README.md) · [2027-01-01 results](../../../../results/s2s/snapshots/2027-01-01/benchmarks/tau-voice.md) · [Settings and protocols](../../../../results/s2s/records/tau-voice/v4.json)

This benchmark checks whether a voice agent completes a customer-service task. Task reward and the quality of turn-taking are separate outcomes.

## 1. Data sources

The [τ-Voice paper](https://arxiv.org/abs/2603.13686) describes the English full-duplex evaluation. Obtain the tasks, policies, databases and simulator from [Sierra τ-Bench](https://github.com/sierra-research/tau2-bench) under its terms. Recorded-user evaluation also requires authorized, turn-aligned user audio. A public task description alone cannot supply the caller recordings.

## 2. Versions

Select `voice-v1` explicitly when using the [upstream benchmark menu](https://github.com/sierra-research/tau2-bench/blob/9daa383b5fe51615248e320759c86a9e100ba5fa/README.md). That revision defaults to multilingual `voice-v2` for native audio. Pin the upstream commit, caller profile, simulation environment, speech conditions and evaluator.

The [January 1 record](../../../../results/s2s/records/tau-voice/v4.json) contains a candidate 278-task inventory digest and ten model configurations. Its dataset and scorer revisions are unset. Verify each executed task list against the original run. Local scoring uses `tau-voice-local-replay-v1` and recorded-user collection uses `recorded-user-tools-v1`.

## 3. Sample selection

Use the English 1.0 set of **278 tasks** (50 airline, 114 retail, 114 telecom). Preserve source task IDs, `fields.domain` and the exact nonempty `target.evaluation_criteria.reward_basis`. Use a unique JSONL `id` per attempt. If repeating tasks, retain trial numbers and report the repetition policy. Keep the 450-attempt [Tau2Bench](../tau2-bench/README.md) variant separate.

The [model configuration](../../../../results/s2s/snapshots/2027-01-01/benchmarks/tau-voice.md) shows nine profiles with 278 valid tasks each and seeduplex-1.2.6.1 with 276. Retrieve the two missing IDs and reasons before comparing a rerun.

## 4. Preprocessing

<a name="standard-input"></a>

### Standard input for one-command runs

[JSONL · 1 synthetic case](../../../../examples/tau-voice/manifest.jsonl)

For your own authorized recordings, create `data/s2s/tau-voice/manifest.jsonl` in UTF-8. Write one object per line with exactly these six fields. Resolve audio paths relative to the manifest or `--audio-root`. Replace demo paths and omit or recompute the audio hashes.

| Field | How to fill it |
| --- | --- |
| `id` | Unique nonempty string per case. Use separate IDs for paired conditions. |
| `media` | Use one clip per user turn. Each `audio_index` is a zero-based index into this list. |
| `fields` | Give the task `domain`, available `tools` and ordered `turns`. The demo uses a retail reservation. |
| `target` | List the reward criteria under `evaluation_criteria.reward_basis`. The demo checks database state (`DB`). |
| `groups` | Use `{}` when no breakdown is needed. |
| `metadata` | Store initial state and tool transitions in `scenario`. Keep this state out of the model prompt. The demo is synthetic. |

<details>
<summary>First complete record, formatted for reading</summary>

```json
{
  "fields": {
    "domain": "retail",
    "system_prompt": "Listen and reply to the user.",
    "tools": [
      {
        "description": "Record a simulated selection.",
        "name": "reserve_item",
        "parameters": {
          "additionalProperties": false,
          "properties": {"ticket": {"type": "string"}, "value": {"type": "string"}},
          "required": ["ticket", "value"],
          "type": "object"
        }
      }
    ],
    "turns": [{"audio_index": 0, "turn_id": "u1"}, {"audio_index": 1, "turn_id": "u2"}]
  },
  "groups": {},
  "id": "trial-1",
  "media": [
    {
      "path": "tone-0.wav",
      "sha256": "dc59b27f6f1041a8e868032a0ea0fcc55fba33e7d70fc96f62196b7bd7e914ce"
    },
    {
      "path": "tone-1.wav",
      "sha256": "6dea2ddcf5f3504412bd5632d1d53ea72f19e9c846f0abb5f551023daf68fd65"
    }
  ],
  "metadata": {
    "scenario": {
      "initial": {},
      "transitions": [
        {
          "args": {"ticket": "demo-1", "value": "confirmed"},
          "delay_turns": 0,
          "function": "reserve_item",
          "output": {"status": "confirmed"},
          "updates": {"reserved": true}
        }
      ],
      "trial_id": "trial-1",
      "user_messages": ["Reserve item", "Confirm"],
      "version": "fixture-1"
    },
    "synthetic": true
  },
  "target": {"evaluation_criteria": {"reward_basis": ["DB"]}}
}
```

</details>

Run from the repository root after installation. Choose a new output directory. The template writes both the manifest and synthetic audio for offline use.

```sh
gigacompass template tau-voice --output data/s2s/tau-voice-demo
gigacompass validate-data tau-voice --data data/s2s/tau-voice-demo
gigacompass run tau-voice --model gpt-live-1 --data data/s2s/tau-voice-demo --simulate --all --run-id demo
```

Inspect the [simulated cases](../../../../examples/tau-voice/output/README.md) and [summary](../../../../examples/tau-voice/output/aggregation/summary.json). Run these commands on the newly generated local directory. Simulations stay local. See the [community PR steps](../../../../README.md#submit) for measured results.

```sh
ID=$(gigacompass export --run runs/s2s/tau-voice/gpt-live-1/demo)
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

### Source data and other workflows

- **Grade replay** needs a [trial manifest](../../../../docs/trials.md) and predictions with matching IDs. To check simulated state, retain `scenario.initial` and the original sequence of actions and updates.
- **Recorded-user collection** uses ordered `media` with relative paths and SHA-256 digests. Each `fields.turns` entry has a unique `turn_id` and one zero-based `audio_index`. Use every recording once, preserve timing metadata, and document any trimming or conversion. [WAV conversion](../../../../gigacompass/audio.py) mixes integer PCM to mono 16-bit audio. Pin the transport sample rate separately.
- Pin one `scenario.version` per run, unique `scenario.trial_id` values and per-trial initial state. [Reviewed transitions](../../../../docs/execution.md#recorded-user-and-tool-environments) specify `function`, `args`, `output`, `updates` and optional state requirements.

## 5. Prompts

Supply the actual domain instructions in `fields.system_prompt` and public schemas in `fields.tools`. [Recorded-user requests](../../../../gigacompass/tool_trials.py) add the previous generated replies, authorized prior user text and tool records. The scoring target and private environment state stay outside these requests. Record the system and simulator prompt versions, voice and noise settings from the originating run. This snapshot does not establish them.

The separate [trial plugin](../../../../gigacompass/benchmarks/conversations.py) processes scripted strings in `scenario.user_messages`. Its trusted `respond` method receives the current simulated state and domain, then `reward` evaluates the finished interaction. Keep internal state private to that plugin.

## 6. Inference settings

Each recorded user turn opens a new speech session. Tool calls operate on local state with immediate responses. Identical retries of the same call ID in a session have one effect. Conflicting retries fail. Reset the environment between trials. Preserve the [model and provider configuration](../../../../configs/models/), generation parameters, session limits, delegation mode and error log. [Service collection](../../../../docs/collection.md) stops after a failure with no automatic retry.

See the [configuration matrix](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) for QwenAudio 3.1 Live (client), GPT-Realtime-2 (native high), SeedDuplex (direct) and MOSS-Live (server). Compare simulator, tool and grading versions before comparing scores.

## 7. Scoring

For each attempt supply `rewards` with exactly the declared criteria as keys and boolean values. All must pass. For a DB-only case a minimal saved grade is `{"id":"trial-1","rewards":{"DB":true},"interaction":false}`. Optional `actions` contain `call_id` and `updates`. The [local scorer](../../../../gigacompass/benchmarks/conversations.py) applies identical actions once and rejects a conflicting retry or inconsistent supplied final `state`.

- `metrics.task_success` is successes divided by valid trials across all domains (0–1, higher is better). A failed criterion counts as zero. Missing or errored attempts reduce coverage. Zero valid trials gives null.
- `metrics.interaction` averages the separate boolean annotations when provided. Report `rated` alongside it. This measure never changes the task reward.
- The [snapshot](../../../../results/s2s/snapshots/2027-01-01/scoring.json) multiplies row 75 by 100 and gives it 1/5 of Agent / Tool Use. SeedDuplex scored 88/276 = **31.88%**, with 278 planned. The domain rates have different denominators, so their unweighted mean would answer a different question.

## 8. Differences from upstream

[Upstream evaluation](https://github.com/sierra-research/tau2-bench/blob/9daa383b5fe51615248e320759c86a9e100ba5fa/docs/evaluation.md) can derive reward components from the final environment and required communications. Local replay consumes the recorded booleans. Scripted or recorded turns cannot establish how an adaptive caller would interrupt or respond. Verify the original caller, reward evaluator and duplex timing separately. The 1.0 leaderboard group uses task completion alone.

## 9. Offline verification

Install from the checkout root with `python -m pip install -e .`. A fully covered trial exits with status 0. With incomplete coverage, `trial` writes the requested report and exits with status 1.

Use Python 3.10+. The example and rehearsal require no credentials.

```sh
gigacompass trial tau-voice --example
python -m gigacompass.collection fixture tau-voice runs/tau-voice-input
python -m gigacompass.collection run tau-voice --model qwen-audio-3.1-live --rehearse --data runs/tau-voice-input/manifest.jsonl --limit 1 --run runs/tau-voice-check
```

Expect one valid example, one effective action after a retry, `task_success = 1`, `interaction = 0` and `rated = 1`. The rehearsal exercises the [recorded-user path](../../../../tests/test_tool_trials.py) with generated audio. Fresh independent reward evidence is needed for grading.

For a separately prepared manifest and saved grades, use new output paths.

```sh
gigacompass trial tau-voice --data data/tau-voice/records.jsonl --check-data
gigacompass trial tau-voice --data data/tau-voice/records.jsonl --predictions trials.jsonl --output tau-voice-report.json
```

With [collection grading](../../../../docs/collection.md#collect-and-regrade), attach `rewards` to the observation ID and digest with judge model, version and rubric. The replay supplies action and state evidence. Keep [simulation](../../../../docs/episodes.md#scripted-tools) and rehearsal results out of the leaderboard. Live service calls may incur charges and require approved inputs.

## Sample coverage and failure handling

Use the version 1.0 task completion rate over scored tasks. Keep failed valid tasks. Other trial or version summaries are diagnostic.

Count a retry of the same item once per planned trial. A valid wrong answer stays in the denominator. Score refusals and silence under the benchmark rule. Distinguish transport errors, service filters and failed judgments from graded answers. Use documented exclusions only. A missing count does not establish zero or full coverage.

[Configuration matrix](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) · [Scoring protocols](../../../../results/s2s/snapshots/2027-01-01/protocols/README.md#sample-coverage-and-failure-handling)
