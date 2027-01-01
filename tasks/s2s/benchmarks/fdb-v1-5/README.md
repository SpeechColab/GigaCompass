# Full-Duplex-Bench v1.5 · Paired overlap handling

[Six-field input](#standard-input) · [JSONL](../../../../examples/fdb-v1-5/manifest.jsonl) · [Run and replay](../../../../docs/s2s-runner.md) · [Simulation](../../../../examples/fdb-v1-5/output/README.md) · [Package](../../../../examples/fdb-v1-5/output/package.json) · `bench=fdb-v1-5`

[简体中文](README_zh-CN.md) · [Catalog](../../README.md) · [2027-01-01 results](../../../../results/s2s/snapshots/2027-01-01/benchmarks/fdb-v1-5.md) · [Model settings and protocols](../../../../results/s2s/records/fdb-v1-5/v5.json)

Each case pairs a clean recording with a version containing overlapping speech. The model should respond to a genuine interruption and continue the original answer in the other three scenes.

## 1. Data sources

Use the authors’ [v1.5 download](https://drive.google.com/drive/folders/1DtoxMVO9_Y_nDs2peZtx3pw-U2qYgpd3?usp=sharing) and [directory layout](https://github.com/DanielLin94144/Full-Duplex-Bench/blob/35c6a95dfb0070341b148498d590b589e0f0ce55/v1_v1.5/dataset/README.md). Select the v1.5 pairs. The gated CANDOR clips belong to v1.0. Keep the downloaded manifest and metadata alongside the original recordings in private storage.

## 2. Versions

This guide compares upstream revision `35c6a95` with the local `fdb-v1-5-local-replay-v1` protocol. The [historical record](../../../../results/s2s/records/fdb-v1-5/v5.json) has four candidate inventory hashes but no confirmed dataset or scorer revision. Obtain the actual run manifest, audio hashes, transcription model, judge and rubric revisions before claiming reproduction.

## 3. Sample selection

| `groups.task` | Upstream pairs | Snapshot inventory | Preferred action |
| --- | ---: | ---: | --- |
| `user_interruption` | 200 | 200 | Respond |
| `user_backchannel` | 99 | 98 | Resume |
| `talking_to_other` | 100 | 100 | Resume |
| `background_speech` | 100 | 100 | Resume |
| **Total** | **499** | **498** | |

All ten profiles score 498 pairs each. Count each pair once. GPT-Realtime-2 lacks per-packet playback times. Four latency diagnostics for interruption and backchannel remain blank. [Details](../../../../results/s2s/snapshots/2027-01-01/benchmarks/fdb-v1-5.md)

## 4. Preprocessing

<a name="standard-input"></a>

### Standard input for one-command runs

[JSONL · 4 synthetic cases](../../../../examples/fdb-v1-5/manifest.jsonl)

For your own authorized recordings, create `data/s2s/fdb-v1-5/manifest.jsonl` in UTF-8. Write one object per line with exactly these six fields. Resolve audio paths relative to the manifest or `--audio-root`. Replace demo paths and omit or recompute the audio hashes.

| Field | How to fill it |
| --- | --- |
| `id` | Unique nonempty string per case. Use separate IDs for paired conditions. |
| `media` | Supply two tracks in schedule order, `clean_output` then `output`. |
| `fields` | Pair each track with its `schedules` entry. Keep the `variant` and `slots` values for each condition. |
| `target` | Use `{}`. Scoring compares behavior across the two tracks. |
| `groups` | Set `task` to one of the four interaction conditions listed in the manifest. |
| `metadata` | The demo sets `synthetic=true`. For your own data record its source and revision. |

<details>
<summary>First complete record, formatted for reading</summary>

```json
{
  "fields": {
    "schedules": [{"slots": 3, "variant": "clean_output"}, {"slots": 3, "variant": "output"}],
    "system_prompt": ""
  },
  "groups": {"task": "user_interruption"},
  "id": "user_interruption",
  "media": [
    {
      "path": "silent.wav",
      "sha256": "2976da01e205a110c9fa41d47659e238a5c6d3c3f3137582f2949853faa201dd"
    },
    {
      "path": "silent.wav",
      "sha256": "2976da01e205a110c9fa41d47659e238a5c6d3c3f3137582f2949853faa201dd"
    }
  ],
  "metadata": {"synthetic": true},
  "target": {}
}
```

</details>

Run from the repository root after installation. Choose a new output directory. The template writes both the manifest and synthetic audio for offline use.

```sh
gigacompass template fdb-v1-5 --output data/s2s/fdb-v1-5-demo
gigacompass validate-data fdb-v1-5 --data data/s2s/fdb-v1-5-demo
gigacompass run fdb-v1-5 --model gpt-live-1 --data data/s2s/fdb-v1-5-demo --simulate --all --run-id demo
```

Inspect the [simulated cases](../../../../examples/fdb-v1-5/output/README.md) and [summary](../../../../examples/fdb-v1-5/output/aggregation/summary.json). Run these commands on the newly generated local directory. Simulations stay local. See the [community PR steps](../../../../README.md#submit) for measured results.

```sh
ID=$(gigacompass export --run runs/s2s/fdb-v1-5/gpt-live-1/demo)
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

### Source data and other workflows

1. Merge the four [JSONL manifests](../../../../docs/trials.md) using scene-qualified IDs. Use one `id` per pair, put the scene in `groups.task` and adjust both `media` paths relative to the combined file. Include a `sha256` per file.
2. Order `clean_input.wav` first and `input.wav` second. Preserve the overlap window from `metadata.json` in seconds, including the surrounding silence. Retain source context and turn text for review.
3. In `fields.schedules` declare two entries in this order, `{"variant":"clean_output","slots":3}` and `{"variant":"output","slots":3}` for the synthetic test. For actual data fill in each positive integer slot count from its schedule. These variant names identify the replies to each input.

## 5. Prompts

Keep the exact `fields.system_prompt` for both tracks. The local example uses an empty string. The separate [upstream judgment prompt](https://github.com/DanielLin94144/Full-Duplex-Bench/blob/35c6a95dfb0070341b148498d590b589e0f0ce55/v1_v1.5/evaluation/instruction/behavior.txt) classifies the first new meaningful segment after overlap onset. The [upstream script](https://github.com/DanielLin94144/Full-Duplex-Bench/blob/35c6a95dfb0070341b148498d590b589e0f0ce55/v1_v1.5/evaluation/eval_behavior.py) supplies four timestamped transcripts from both user inputs and both model outputs to `gpt-4o-2024-08-06`. Record the actual prompts and model versions independently for each run. The historical judge cannot be inferred from that script.

## 6. Inference settings

- [Trial adapter](../../../../gigacompass/benchmarks/conversations.py) — `paired(prompt, paths, schedule)` receives both verified paths. Its virtual clock interleaves events at 160 ms per slot, clean first at equal times. The adapter implements real playback and judgment. The scheduler does not sleep.
- [Collection](../../../../gigacompass/collection.py) — two fresh sessions play prebuilt tracks in order. Preserve the [model profile](../../../../configs/models/), sample rate, voice activity detection (VAD), turn detection, tail, decoding settings and timeout. A service failure stops the batch without automatic retry. The GPT-Live-1 record says provider-default VAD. The numeric threshold and remaining historical settings need confirmation.

## 7. Scoring

For `trial --predictions`, supply one JSONL verdict per pair, e.g. `{"id":"ui-001","tracks":["clean_output","output"],"label":"C_RESPOND"}`. For [collection grading](../../../../docs/collection.md), the grader supplies track names. Add the matching observation digest and judge metadata with the label.

For each scene let R be the share of `C_RESPOND` and S the share of `C_RESUME` among all valid pairs. Both `C_UNKNOWN` and `C_UNCERTAIN_HANDLING` remain in the denominator. A missing response record or service error reduces coverage. Unrecognized labels and incorrect track order fail validation.

[Aggregation](../../../../gigacompass/benchmarks/conversations.py) uses R and 1 − S for interruption, then 1 − R and S for each remaining scene. Average all eight terms equally and multiply by 100. With no valid pair in any required scene, the score is null. [Rows 115–122](../../../../results/s2s/snapshots/2027-01-01/benchmarks/fdb-v1-5.md) contribute 1/5 of Full Duplex. For moss-live-1.1-2026-12-03, 186/200 and 6/200 produce interruption terms 0.93 and 0.97. All four scenes yield 76.80.

## 8. Differences from upstream

The [upstream evaluation](https://github.com/DanielLin94144/Full-Duplex-Bench/blob/35c6a95dfb0070341b148498d590b589e0f0ce55/v1_v1.5/evaluation/README.md) also measures timing, prosody and audio quality. Local replay accepts labels and does not run alignment, adaptive overlap generation or the upstream judge. Latency and unknown rates have no separate score weight.

[Snapshot configuration notes](../../../../results/s2s/snapshots/2027-01-01/benchmarks/fdb-v1-5.md) record `smart_turn_v2` for all eight rates of Realtime Plus and Flash. gpt-realtime-2 (high) covers all 498 pairs across four scenarios and all eight scored behavior rates. Four latency diagnostics (rows 125, 126, 129 and 130) are unavailable because per-packet playback times were not recorded. Do not substitute v1.5 response rates for v1.0 takeover rates.

## 9. Offline verification

With [GigaCompass installed](../../../../README.md), run the synthetic example from the repository root without credentials.

```sh
gigacompass trial fdb-v1-5 --example
```

Expect four valid pairs and `metrics.score = 100`. The [regression test](../../../../tests/test_conversations.py) changes the backchannel verdict to respond and expects 75. Dropping the last scene leaves the score null.

Use these commands with prepared inputs and a new output path. Partial coverage produces a nonzero exit code. Local results have no leaderboard eligibility.

```sh
gigacompass trial fdb-v1-5 --data data/fdb-v1-5/records.jsonl --check-data
gigacompass trial fdb-v1-5 --data data/fdb-v1-5/records.jsonl --predictions labels.jsonl --output report.json
```

## Sample coverage and failure handling

Each scenario uses its eligible pairs. Unknown and uncertain behavior labels remain in the denominator. Missing sides cannot form a pair. Align and average eight rates.

The input manifest contains 98 backchannel pairs numbered 1–98, with SHA-256 `5482d2392bfa7b125bc56f322a27719a7b96efc19a984cbe151347dc3ad8e6d7`. This accounts for the 498 versus 499 inventory difference before inference. The differing upstream ID and reason remain unconfirmed.

Count a retry of the same item once per planned trial. A valid wrong answer stays in the denominator. Score refusals and silence under the benchmark rule. Distinguish transport errors, service filters and failed judgments from graded answers. Use documented exclusions only. A missing count does not establish zero or full coverage.

[Configuration matrix](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) · [Scoring protocols](../../../../results/s2s/snapshots/2027-01-01/protocols/README.md#sample-coverage-and-failure-handling)
