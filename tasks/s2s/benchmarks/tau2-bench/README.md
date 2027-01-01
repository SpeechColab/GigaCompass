# Tau2Bench · Spoken Task Evaluation

[Six-field input](#standard-input) · [JSONL](../../../../examples/tau2-bench/manifest.jsonl) · [Run and replay](../../../../docs/s2s-runner.md) · [Simulation](../../../../examples/tau2-bench/output/README.md) · [Package](../../../../examples/tau2-bench/output/package.json) · `bench=tau2-bench`

[简体中文](README_zh-CN.md) · [Catalog](../../README.md) · [2027-01-01 results](../../../../results/s2s/snapshots/2027-01-01/benchmarks/tau2-bench.md) · [Settings and protocols](../../../../results/s2s/records/tau2-bench/v5.json)

Can a voice agent resolve airline, retail and telecom requests while following the applicable service policy? Each attempt must receive an outcome from its domain evaluator.

## 1. Data sources

Use the public [Sierra τ-Bench repository](https://github.com/sierra-research/tau2-bench) and its [v1.0.0 domain files](https://github.com/sierra-research/tau2-bench/tree/v1.0.0/data/tau2/domains) to locate tasks, policies, split definitions and databases. Follow the upstream access terms. Obtain the matching user recordings and environment separately for recorded-user collection.

## 2. Versions

| Layer | Reference |
| --- | --- |
| Upstream | The catalog links to tag [v1.0.0](https://github.com/sierra-research/tau2-bench/releases/tag/v1.0.0) (commit `17e07b1`). Pin the task files, simulator, environment and evaluator together. |
| Local | `tau2-bench-observations-v1` for grade replay, `recorded-user-tools-v1` for recorded-user rehearsal or service collection. |
| Snapshot | The [record bundle](../../../../results/s2s/records/tau2-bench/v5.json) has no dataset revision, scorer revision or candidate inventory. Obtain the archived manifest, runtime commit and evaluator configuration before claiming a matching run. |

## 3. Sample selection

Use one unique `id` per audio attempt, with `groups.domain` set to `airline`, `retail` or `telecom`. Preserve the original task ID and repetition number in the run manifest. Keep text controls separate.

The catalog lists 278 base tasks. qwen-audio-3.1-live and [moss-live-1.1-2026-12-03](../../../../results/s2s/snapshots/2027-01-01/configurations/tau2-bench/moss-live.md) each used 450 attempts. [Row 50](../../../../results/s2s/snapshots/2027-01-01/benchmarks/tau2-bench.md) covers three domains and three rounds. Verify the selected IDs and seeds per round. Repeated attempts are not unique tasks. [τ-Voice 1.0](../../../../results/s2s/snapshots/2027-01-01/benchmarks/tau-voice.md) uses its own denominator.

## 4. Preprocessing

<a name="standard-input"></a>

### Standard input for one-command runs

[JSONL · 3 synthetic cases](../../../../examples/tau2-bench/manifest.jsonl)

For your own authorized recordings, create `data/s2s/tau2-bench/manifest.jsonl` in UTF-8. Write one object per line with exactly these six fields. Resolve audio paths relative to the manifest or `--audio-root`. Replace demo paths and omit or recompute the audio hashes.

| Field | How to fill it |
| --- | --- |
| `id` | Unique nonempty string per case. Use separate IDs for paired conditions. |
| `media` | Use one clip per user turn. Each `audio_index` is a zero-based index into this list. |
| `fields` | Match `domain` to the task, provide `tools` and bind each user turn to its audio index in `turns`. |
| `target` | List the reward criteria under `evaluation_criteria.reward_basis`. The demo checks database state (`DB`). |
| `groups` | Use `domain` to select `airline`, `retail` or `telecom`. Keep it consistent with `fields.domain`. |
| `metadata` | Store initial state and tool transitions in `scenario`. Keep this state out of the model prompt. The demo is synthetic. |

<details>
<summary>First complete record, formatted for reading</summary>

```json
{
  "fields": {
    "domain": "airline",
    "system_prompt": "Listen and reply to the user.",
    "tools": [
      {
        "description": "Record a simulated selection.",
        "name": "reserve_seat",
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
  "groups": {"domain": "airline"},
  "id": "case-1",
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
          "function": "reserve_seat",
          "output": {"status": "confirmed"},
          "updates": {"reserved": true}
        }
      ],
      "trial_id": "case-1",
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
gigacompass template tau2-bench --output data/s2s/tau2-bench-demo
gigacompass validate-data tau2-bench --data data/s2s/tau2-bench-demo
gigacompass run tau2-bench --model gpt-live-1 --data data/s2s/tau2-bench-demo --simulate --all --run-id demo
```

Inspect the [simulated cases](../../../../examples/tau2-bench/output/README.md) and [summary](../../../../examples/tau2-bench/output/aggregation/summary.json). Run these commands on the newly generated local directory. Simulations stay local. See the [community PR steps](../../../../README.md#submit) for measured results.

```sh
ID=$(gigacompass export --run runs/s2s/tau2-bench/gpt-live-1/demo)
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

### Source data and other workflows

Create a private [UTF-8 JSONL manifest](../../../../docs/trials.md) with ordered `media` entries (relative path and SHA-256). Map each user recording exactly once in `fields.turns` using a unique `turn_id` and zero-based `audio_index`. Preserve turn order and original audio. The [converter](../../../../gigacompass/audio.py) mixes integer WAV inputs to mono PCM16. Record the source format, resampling, sent rate, voice, noise and endpointing choices. No user speech is synthesized from task text by this path.

For each trial set `scenario.version`, a distinct `scenario.trial_id`, `scenario.initial` and reviewed `scenario.transitions`. Each transition maps a function and exact arguments to public output and private updates, optionally conditional on current state. Reset state between attempts. See the [execution schema](../../../../docs/execution.md#recorded-user-and-tool-environments).

## 5. Prompts

Use the corresponding [domain policy and tools](https://github.com/sierra-research/tau2-bench/blob/v1.0.0/src/tau2/agent/README.md). Pin the actual instructions in `fields.system_prompt` and public schemas in `fields.tools`. [request_context](../../../../gigacompass/tool_trials.py) appends serialized history and completed callbacks. Optional `user_text` enters history after its turn. Keep reward criteria, target state and simulator instructions private. The archived prompts and tool revisions still need verification against original requests.

## 6. Inference settings

- Each recording starts a speech session. The local environment matches tool calls against the transition table. Repeated identical call IDs in the same session have one effect, and inconsistent retries fail. Delayed transitions are disabled here.
- Pin the [model profile](../../../../configs/models/), provider revision, delegation mode, generation settings, caller simulator, time limits and trial budget. Save `settings.json` and `observations.jsonl`. [Collection](../../../../docs/collection.md) stops on service failure without automatically retrying.
- QwenAudio 3.1 Live used a client route and MOSS-Live used a server route. Plus and Flash used `smart_turn_v2`. Leave undocumented parameters unset.

## 7. Scoring

The [upstream evaluator](https://github.com/sierra-research/tau2-bench/blob/v1.0.0/src/tau2/evaluator/evaluator.py) applies the selected reward rules. For local replay supply one boolean `passed` per evaluated attempt, for example `{"id":"case-1","passed":true}`. Tool dispatch alone cannot establish success.

[Local aggregation](../../../../gigacompass/benchmarks/measurements.py) averages valid booleans within each domain, then gives the three rates equal weight in `metrics.audio_overall` (0–1, higher is better). A domain with no valid trial leaves the overall value null. False counts as zero. Missing predictions, technical errors and documented exclusions reduce coverage. Record counts by domain.

The [frozen scoring rule](../../../../results/s2s/snapshots/2027-01-01/scoring.json) uses the stored **Audio Overall** percentage in data row 46, with weight 1/5 within Agent / Tool Use. QwenAudio 3.1 Live recorded 348/450 (77.33%) and MOSS-Live 265/450 (58.89%). Do not overwrite stored scores by averaging the displayed domain columns. Astra medium uses the equal mean of nine domain × trial rates across 446 valid attempts (77.73%).

[gpt-live-1.2 (astra, high)](../../../../results/s2s/snapshots/2027-01-01/configurations/tau2-bench/gpt-live-1.2-astra-high.md) has 362 successes in 448 eligible audio attempts. The telecom trials include 50, 49 and 49 attempts. The mean of all nine domain-by-trial rates is **80.84%**.

## 8. Differences from upstream

The [upstream voice runner](https://github.com/sierra-research/tau2-bench/blob/v1.0.0/src/tau2/voice/README.md) supports real-time interaction with a simulated caller. GigaCompass exercises fixed recordings and local transitions or imports grades. This does not reproduce adaptive dialogue, the complete domain environment or its evaluator. Verify those components and the exact task selection independently. Keep historical and replay results separate.

## 9. Offline verification

Install from the checkout root with `python -m pip install -e .`. A fully covered trial exits with status 0. With incomplete coverage, `trial` writes the requested report and exits with status 1.

Use Python 3.10+ and new output paths. These examples need no service credentials.

```sh
gigacompass trial tau2-bench --example
python -m gigacompass.collection fixture tau2-bench runs/tau2-input
python -m gigacompass.collection run tau2-bench --model qwen-audio-3.1-live --rehearse --data runs/tau2-input/manifest.jsonl --limit 3 --run runs/tau2-check
```

The [scoring fixture](../../../../gigacompass/benchmarks/trial_examples.py) has three valid passes and `audio_overall = 1`. Rehearsal tests all three domains with generated audio and local replies. A successful rehearsal provides no independent grades.

For your own manifest and matching saved judgments, run:

```sh
gigacompass trial tau2-bench --data data/tau2-bench/records.jsonl --check-data
gigacompass trial tau2-bench --data data/tau2-bench/records.jsonl --predictions grades.jsonl --output report.json
```

For [collection grading](../../../../docs/collection.md#collect-and-regrade), bind `passed` to the observation ID and digest and include judge model, version and rubric. A trusted [trial adapter](../../../../docs/trials.md#bring-your-own-adapter) implementing `collect` and `assess` can replace saved grades. Substitute `--provider trusted_module:Adapter` for `--predictions grades.jsonl` using your actual module and class. [Scripted simulation](../../../../docs/episodes.md#scripted-tools) and rehearsal cannot enter the leaderboard. Live calls require authorized inputs and may incur charges.

## Sample coverage and failure handling

Use the reported audio success rate. When trial counts are available, average domain-by-trial rates equally. A planned trial is distinct from a transport retry.

Count a retry of the same item once per planned trial. A valid wrong answer stays in the denominator. Score refusals and silence under the benchmark rule. Distinguish transport errors, service filters and failed judgments from graded answers. Use documented exclusions only. A missing count does not establish zero or full coverage.

[Configuration matrix](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) · [Scoring protocols](../../../../results/s2s/snapshots/2027-01-01/protocols/README.md#sample-coverage-and-failure-handling)
