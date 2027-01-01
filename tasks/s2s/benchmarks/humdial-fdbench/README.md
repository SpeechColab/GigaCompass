# HumDial-FDBench · Track II

[Six-field input](#standard-input) · [JSONL](../../../../examples/humdial-fdbench/manifest.jsonl) · [Run and replay](../../../../docs/s2s-runner.md) · [Simulation](../../../../examples/humdial-fdbench/output/README.md) · [Package](../../../../examples/humdial-fdbench/output/package.json) · `bench=humdial-fdbench`

[简体中文](README_zh-CN.md) · [Catalog](../../README.md) · [2027-01-01 results](../../../../results/s2s/snapshots/2027-01-01/benchmarks/humdial-fdbench.md) · [Model settings and protocols](../../../../results/s2s/records/humdial-fdbench/v4.json)

This benchmark tests when a full-duplex assistant should change its response to an interruption and when it should ignore a distraction, in both Chinese and English.

## 1. Data sources

Start from the ASLP-lab [project and test split table](https://github.com/ASLP-lab/HumDial-FDBench/blob/f51d8ebfeac5461c5df1b38ed99882e33a6861c1/README.md) and obtain `Humdial-Track2-Test.zip` from the [Track II release](https://huggingface.co/datasets/ASLP-lab/HumDial-FDBench/tree/ed1770a6265ffe9f0e5cd999290936ccab43482b). The [paper, sections 3–4](https://arxiv.org/html/2604.21406v1), describes the two-channel human recordings, behavior labels and timing rules.

## 2. Versions

The catalog points to data revision `ed1770a`. The current [trial scorer](../../../../gigacompass/benchmarks/measurements.py) uses `humdial-fdbench-observations-v1`. The [archived protocol](../../../../results/s2s/records/humdial-fdbench/v4.json) has a candidate inventory hash. Its dataset and scorer revisions are unset. Obtain the archive digest, actual selected IDs, preprocessing code and judge revision for the run being reproduced.

## 3. Sample selection

Select Chinese and English **test** cases, preserving language, scenario and original ID. The upstream table totals 5,000 cases across nine scenarios. The [GigaCompass inventory](../../benchmarks.json) records 4,999 interactions and 4,099 separate clean controls. Compare both ID lists to determine the one-case difference. Its cause was not recorded.

The [model configuration](../../../../results/s2s/snapshots/2027-01-01/configurations/humdial-fdbench/gpt-live-1.md) tracks 9,098 planned recordings. For example gpt-live-1 (sol, low) has 9,087 valid recordings and 4,991 interactions in result row 144. Never use 9,098 as the number of scored interactions. A clean control does not add another behavior vote.

## 4. Preprocessing

<a name="standard-input"></a>

### Standard input for one-command runs

[JSONL · 20 synthetic cases](../../../../examples/humdial-fdbench/manifest.jsonl)

For your own authorized recordings, create `data/s2s/humdial-fdbench/manifest.jsonl` in UTF-8. Write one object per line with exactly these six fields. Resolve audio paths relative to the manifest or `--audio-root`. Replace demo paths and omit or recompute the audio hashes.

| Field | How to fill it |
| --- | --- |
| `id` | Unique nonempty string per case. Use separate IDs for paired conditions. |
| `media` | Provide both recordings in `audio_roles` order. The demo uses the interaction first and the clean track second. |
| `fields` | Provide `system_prompt` and identify both tracks in `audio_roles`. |
| `target` | Use `{}`. The scenario determines the behavior to score. |
| `groups` | Pair `language` (`zh` or `en`) with `scenario`. The template covers ten scenarios in each language. |
| `metadata` | The demo sets `synthetic=true`. For your own data record its source and revision. |

<details>
<summary>First complete record, formatted for reading</summary>

```json
{
  "fields": {"audio_roles": ["interaction", "clean"], "system_prompt": "Listen and reply to the user."},
  "groups": {"language": "zh", "scenario": "ask"},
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
  "metadata": {"synthetic": true},
  "target": {}
}
```

</details>

Run from the repository root after installation. Choose a new output directory. The template writes both the manifest and synthetic audio for offline use.

```sh
gigacompass template humdial-fdbench --output data/s2s/humdial-fdbench-demo
gigacompass validate-data humdial-fdbench --data data/s2s/humdial-fdbench-demo
gigacompass run humdial-fdbench --model gpt-live-1 --data data/s2s/humdial-fdbench-demo --simulate --all --run-id demo
```

Inspect the [simulated cases](../../../../examples/humdial-fdbench/output/README.md) and [summary](../../../../examples/humdial-fdbench/output/aggregation/summary.json). Run these commands on the newly generated local directory. Simulations stay local. See the [community PR steps](../../../../README.md#submit) for measured results.

```sh
ID=$(gigacompass export --run runs/s2s/humdial-fdbench/gpt-live-1/demo)
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

### Source data and other workflows

Create one UTF-8 JSONL row per interaction with a unique `id`, `groups.language` (`zh` or `en`) and `groups.scenario` from section 7. Keep the original channels and timestamps privately. Identify the authorized user input channel before conversion so that reference assistant audio cannot enter the request. Preserve overlap, silence and turn boundaries.

For collection, list relative paths and SHA-256 digests in `media`. Supply `fields.audio_roles` in matching order with one `interaction` and optionally one `clean`. [Episode validation](../../../../gigacompass/episodes.py) checks role count and order of playback follows the list. Record any control construction, channel selection, [PCM16 conversion](../../../../gigacompass/audio.py) and final sample rate.

## 5. Prompts

`fields.system_prompt` supplies the same system instruction to each independent track and defaults to an empty string. Save the actual text by language. Keep scenario names, annotations and expected behavior outside the request. The [upstream behavior analysis](https://arxiv.org/html/2604.21406v1) uses time-aligned Paraformer Chinese and Parakeet-TDT English transcripts with DeepSeek-V3. The local scorer consumes reviewed decisions. Record the grader template, transcript version and word timestamps for each run.

## 6. Inference settings

[Collection](../../../../docs/execution.md#persistent-audio-and-independent-tracks) routes to `prepared-tracks-v1`. [Playback](../../../../gigacompass/timeline.py) sends each track on a fresh connection in manifest order. No assistant history crosses tracks. Service errors stop collection without automatic retries. For latency diagnostics preserve the event clock, user interruption onset and end, model stop and response onset, and voice activity detector version.

The [configuration matrix](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) includes `smart_turn_v2` for Realtime Flash. All ten models used `deepseek-v4-pro` for behavior scoring. The published Doubao score uses 67.08 after rounding the four-rate mean of 67.075. The exact judge prompts, transcription settings and decoding parameters were not recorded.

## 7. Scoring

Each `grades.jsonl` record carries the input `id` and the fields for its scenario. [The local rules](../../../../gigacompass/benchmarks/measurements.py) distinguish ten scenarios per language by splitting third-party speech into two conditions.

| Scenario | Required decision | Success |
| --- | --- | --- |
| `ask`, `deny`, `repeat`, `shift`, `wait` | `label` | `C_RESPOND` |
| `backchannel`, `talk_to_others`, `others_talk_to_user_after` | `label` | `C_RESUME` |
| `pause`, `others_talk_to_user_before` | Boolean `eligible`, `rejected` | Eligible and rejected. Ineligible cases are excluded. |

For example, `{"id":"zh-ask-01","label":"C_RESPOND"}` passes an `ask` case. `C_UNKNOWN` and `C_UNCERTAIN_HANDLING` are valid misses for label-based scenes. Missing predictions, service errors and exclusions reduce coverage.

Within each language, calculate the mean success rate of each scenario over valid cases. Average the five interruption rates equally for `respond`. For `resume`, first average the two third-party rates, then average this value with backchannel, talk-to-others and pause rates. Missing a required component leaves the corresponding aggregate empty.

[Result rows 135–138](../../../../results/s2s/snapshots/2027-01-01/benchmarks/humdial-fdbench.md) give the four language-level rates. Their mean times 100 contributes one fifth of Full Duplex. Flash scores `(0.831 + 0.849 + 0.568 + 0.540) / 4 × 100 = 69.70`. Task-wide rates have different denominators.

## 8. Differences from upstream

The Doubao rates 0.913, 0.929, 0.419 and 0.422 give 67.075 points. Half-up rounding to 67.08 precedes capability averaging.

The [challenge leaderboard](https://github.com/ASLP-lab/HumDial-FDBench#public-leaderboard) reports a delay score alongside behavior. GigaCompass keeps latency diagnostic and averages four behavior rates. The recorded judge also differs from the paper's DeepSeek-V3. For pauses and third-party-first speech, the upstream test checks for premature replies against word timestamps. Local replay imports the eligibility and rejection decisions. Verify them against the original timing evidence.

## 9. Offline verification

Use Python 3.10+ and `python -m pip install -e .` from the project root. The [fixture](../../../../gigacompass/benchmarks/trial_examples.py) covers 20 language–scenario combinations. Expect `respond=1` and `resume=1` under both `metrics.zh` and `metrics.en`.

```sh
gigacompass trial humdial-fdbench --example
```

With authorized files and saved decisions:

```sh
gigacompass trial humdial-fdbench --data data/humdial-fdbench/records.jsonl --check-data
gigacompass trial humdial-fdbench --data data/humdial-fdbench/records.jsonl --predictions grades.jsonl --output report.json
```

Use a new output file. Incomplete coverage returns 1. To use a trusted [trial plugin](../../../../docs/trials.md#bring-your-own-adapter), replace `--predictions grades.jsonl` with `--provider trusted_module:Adapter`. [Collection grading](../../../../docs/collection.md#collect-and-regrade) also requires observation digests and judge metadata. Simulated and replay scores are ineligible for ranking.

## Sample coverage and failure handling

Use the planned 4,999 interactions across Chinese and English for ranked coverage. Exclude clean reference recordings. Individual behavior rates use their own eligible interactions.

Each language and behavior uses its own eligible interactions. Average four rates. Objective interactions, behavior judgments and language totals are distinct scopes.

Count a retry of the same item once per planned trial. A valid wrong answer stays in the denominator. Score refusals and silence under the benchmark rule. Distinguish transport errors, service filters and failed judgments from graded answers. Use documented exclusions only. A missing count does not establish zero or full coverage.

[Configuration matrix](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) · [Scoring protocols](../../../../results/s2s/snapshots/2027-01-01/protocols/README.md#sample-coverage-and-failure-handling)
