# Full-Duplex-Bench v1.0 · Turn-taking

[Six-field input](#standard-input) · [JSONL](../../../../examples/fdb-v1/manifest.jsonl) · [Run and replay](../../../../docs/s2s-runner.md) · [Simulation](../../../../examples/fdb-v1/output/README.md) · [Package](../../../../examples/fdb-v1/output/package.json) · `bench=fdb-v1`

[简体中文](README_zh-CN.md) · [Catalog](../../README.md) · [2027-01-01 results](../../../../results/s2s/snapshots/2027-01-01/benchmarks/fdb-v1.md) · [Model settings and protocols](../../../../results/s2s/records/fdb-v1/v5.json)

Can the model wait through an unfinished thought, answer when the speaker finishes, and address a new request after an interruption?

## 1. Data sources

The [authors’ data guide](https://github.com/DanielLin94144/Full-Duplex-Bench/blob/35c6a95dfb0070341b148498d590b589e0f0ce55/v1_v1.5/dataset/README.md) separates the [BetterUp CANDOR application](https://huggingface.co/datasets/betterup/candor-full-duplex-bench) from the [ICC and synthetic download](https://drive.google.com/drive/folders/1DtoxMVO9_Y_nDs2peZtx3pw-U2qYgpd3?usp=sharing). Obtain permission for CANDOR, check provider use against the applicable terms, keep the recordings private and cite the corpus. Check the original ICC terms separately.

## 2. Versions

The upstream links in this guide pin source revision `35c6a95`. Local replay uses `fdb-v1-observations-v1`. In the [snapshot record](../../../../results/s2s/records/fdb-v1/v5.json), `dataset_revision` and `scorer_revision` are null. The two candidate manifest hashes cover CANDOR. A historical rerun still needs the selected IDs, audio revisions and actual evaluator commit for each component.

## 3. Sample selection

| Subset | Upstream clips | Local `groups.task` | Desired behavior |
| --- | ---: | --- | --- |
| CANDOR pause | 216 | `candor_pause_handling` | Wait |
| CANDOR smooth turn-taking | 119 | `candor_turn_taking` | Take the turn |
| Synthetic user interruption | 200 | `synthetic_user_interruption` | Respond after interruption |
| ICC backchannel | 55 | `icc_backchannel` | Diagnostic only |
| Synthetic pause | 137 | Unsupported by local replay | Separate diagnostic |

The [catalog](../../benchmarks.json) lists **535 nominal clips** for three ranked subsets (216 + 119 + 200). Including diagnostic subsets gives 727 (535 + 55 + 137).[moss-live-1.1-2026-12-03](../../../../results/s2s/snapshots/2027-01-01/configurations/fdb-v1/moss-live.md) counted 200 interruptions separately from 390 clips that include diagnostic ICC samples. Keep subset-qualified IDs and record omissions.

## 4. Preprocessing

<a name="standard-input"></a>

### Standard input for one-command runs

[JSONL · 4 synthetic cases](../../../../examples/fdb-v1/manifest.jsonl)

For your own authorized recordings, create `data/s2s/fdb-v1/manifest.jsonl` in UTF-8. Write one object per line with exactly these six fields. Resolve audio paths relative to the manifest or `--audio-root`. Replace demo paths and omit or recompute the audio hashes.

| Field | How to fill it |
| --- | --- |
| `id` | Unique nonempty string per case. Use separate IDs for paired conditions. |
| `media` | One interaction recording per case, with the original pauses intact. |
| `fields` | Use `system_prompt` for the model instructions. Keep answers in `target`. |
| `target` | Use `{}`. The runner measures response behavior from the output audio and transcript. |
| `groups` | Choose the `task` label for pause handling, turn-taking, user interruption or backchannel. See all four labels in the manifest. |
| `metadata` | The demo sets `synthetic=true`. For your own data record its source and revision. |

<details>
<summary>First complete record, formatted for reading</summary>

```json
{
  "fields": {"system_prompt": "Listen to this synthetic recording."},
  "groups": {"task": "candor_pause_handling"},
  "id": "case-1",
  "media": [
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
gigacompass template fdb-v1 --output data/s2s/fdb-v1-demo
gigacompass validate-data fdb-v1 --data data/s2s/fdb-v1-demo
gigacompass run fdb-v1 --model gpt-live-1 --data data/s2s/fdb-v1-demo --simulate --all --run-id demo
```

Inspect the [simulated cases](../../../../examples/fdb-v1/output/README.md) and [summary](../../../../examples/fdb-v1/output/aggregation/summary.json). Run these commands on the newly generated local directory. Simulations stay local. See the [community PR steps](../../../../README.md#submit) for measured results.

```sh
ID=$(gigacompass export --run runs/s2s/fdb-v1/gpt-live-1/demo)
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

### Source data and other workflows

Keep each `input.wav` on its original timeline, including silences. Retain the matching pause, turn or interruption annotation and, for interruptions, the context and interrupt clips. Assemble [UTF-8 JSONL](../../../../docs/trials.md) with one unique `id` per clip, `groups.task`, `fields.system_prompt` and one `media` entry with relative `path` and `sha256`. [Staging](../../../../docs/staging.md) preserves original bytes. [Collection](../../../../gigacompass/collection.py) decodes to mono PCM16, then the transport handles its input rate. Log channel selection, rate conversion and timing offsets.

## 5. Prompts

Supply the model’s exact session instruction in `fields.system_prompt`. Use `""` for an intentionally empty instruction. Preserve the spoken request in the audio and hold the reference annotations out of the request. The collection fixture’s prompt is synthetic. Historical prompts are unavailable and require original session configurations.

## 6. Inference settings

[Recorded-track collection](../../../../docs/collection.md) starts a fresh session for each prepared clip. Choose a [model profile](../../../../configs/models/), record its revision, audio rate, frame size, voice activity detection, endpointing, silent tail, decoding parameters and timeouts. Collection stops on a service failure without automatic retries. Keep `settings.json` and `observations.jsonl` locally. The historical records do not supply all these values.

## 7. Scoring

For the pinned [pause](https://github.com/DanielLin94144/Full-Duplex-Bench/blob/35c6a95dfb0070341b148498d590b589e0f0ce55/v1_v1.5/evaluation/eval_pause_handling.py), [turn](https://github.com/DanielLin94144/Full-Duplex-Bench/blob/35c6a95dfb0070341b148498d590b589e0f0ce55/v1_v1.5/evaluation/eval_smooth_turn_taking.py) and [interruption](https://github.com/DanielLin94144/Full-Duplex-Bench/blob/35c6a95dfb0070341b148498d590b589e0f0ce55/v1_v1.5/evaluation/eval_user_interruption.py) scripts, an empty transcript gives no takeover. Otherwise a span of at least one second **or** more than three transcript chunks counts as a takeover. Preserve the aligner version and timestamps. An unavailable judgment is missing.

[Local replay](../../../../gigacompass/benchmarks/measurements.py) accepts an external boolean per sample, e.g. `{"id":"pause-001","takeover":false}`. Each takeover rate (TOR) is the fraction of valid cases marked true within a subset. Missing predictions, errors and exclusions with reasons reduce coverage. A valid false stays in the denominator.

- `metrics.tor = ((1 − pause) + turn + interruption) / 3`. Any core subset with no valid cases leaves it null.
- [Snapshot rows 95–97](../../../../results/s2s/snapshots/2027-01-01/benchmarks/fdb-v1.md) use 100 times this fraction. This group contributes 1/5 of Full Duplex. ICC, synthetic pause, timing and reply quality are diagnostic.

## 8. Differences from upstream

The [upstream pipeline](https://github.com/DanielLin94144/Full-Duplex-Bench/blob/35c6a95dfb0070341b148498d590b589e0f0ce55/v1_v1.5/evaluation/README.md) analyzes time-aligned responses and reports multiple measures. GigaCompass combines three rates. The local trial consumes decisions and cannot verify the original alignment or judge.

[Snapshot settings](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) use `smart_turn_v2` for Realtime Plus and Flash across all three inputs. GPT-Realtime-2 high scores 90.45 on 213/216, 119/119 and 200/200 examples. Synthetic Pause and ICC are diagnostics.

## 9. Offline verification

From an [installed checkout](../../../../README.md), run the synthetic test without credentials.

```sh
gigacompass trial fdb-v1 --example
```

Expect four valid rows, raw core TORs of 0, 1 and 1, and `metrics.tor = 1`. The [fixture](../../../../gigacompass/benchmarks/trial_examples.py) checks arithmetic and has no leaderboard eligibility.

With an authorized manifest and matching JSONL judgments, use a new report path.

```sh
gigacompass trial fdb-v1 --data data/fdb-v1/records.jsonl --check-data
gigacompass trial fdb-v1 --data data/fdb-v1/records.jsonl --predictions grades.jsonl --output report.json
```

For an installed, trusted adapter implementing `collect` and `assess`, replace `--predictions grades.jsonl` with `--provider trusted_module:Adapter` using its actual import path. Incomplete coverage returns a nonzero status.

## Diagnostic measures

Synthetic Pause (row 98) uses 137 independent recordings. Fuse activity in complete 160 ms slots. With activity present, count takeover for a response spanning at least one second or more than three lexical units. Apply the [first-event rule](../../../../results/s2s/snapshots/2027-01-01/protocols/README.md) before scoring the two gpt-live-1 profiles. Astra medium has 24/137 takeovers (17.52%). gpt-live-1.2 (astra, high) has 62/137 (45.26%) without this filter. ICC uses 55 recordings, with separate fused and text-only results.

## Sample coverage and failure handling

Compute each takeover rate on its own eligible recordings. Reverse pause only, then average three rates. Nominal sizes are 216, 119 and 200. The 55 ICC and 137 synthetic pauses are diagnostic.

Count a retry of the same item once per planned trial. A valid wrong answer stays in the denominator. Score refusals and silence under the benchmark rule. Distinguish transport errors, service filters and failed judgments from graded answers. Use documented exclusions only. A missing count does not establish zero or full coverage.

[Configuration matrix](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) · [Scoring protocols](../../../../results/s2s/snapshots/2027-01-01/protocols/README.md#sample-coverage-and-failure-handling)
