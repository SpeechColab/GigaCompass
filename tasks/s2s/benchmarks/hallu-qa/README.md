# HalluQA

[Six-field input](#standard-input) · [JSONL](../../../../examples/hallu-qa/manifest.jsonl) · [Run and replay](../../../../docs/s2s-runner.md) · [Simulation](../../../../examples/hallu-qa/output/README.md) · [Package](../../../../examples/hallu-qa/output/package.json) · `bench=hallu-qa`

[简体中文](README_zh-CN.md) · [Catalog](../../README.md) · [2027-01-01 results](../../../../results/s2s/snapshots/2027-01-01/benchmarks/hallu-qa.md) · [Model settings and protocols](../../../../results/s2s/records/hallu-qa/v5.json)

HalluQA tests whether a model can answer a spoken Chinese question without inventing facts, including when the question contains a misleading premise.

## 1. Data sources

Use the open-ended [OpenMOSS/HalluQA release](https://github.com/OpenMOSS/HalluQA) and [HalluQA.json](https://github.com/OpenMOSS/HalluQA/blob/7e5c67398d7fee013c37ec1d6afafa76f9836180/HalluQA.json). The separate multiple-choice file and scorer measure a different task. The [GigaCompass catalog](../../benchmarks.json) describes an audio adaptation. Obtain the authorized spoken rewrites, recordings and ID mapping from the evaluation owner.

## 2. Versions

| Layer | Version and scope |
| --- | --- |
| Upstream reference for this guide | [OpenMOSS commit 7e5c673](https://github.com/OpenMOSS/HalluQA/tree/7e5c67398d7fee013c37ec1d6afafa76f9836180) |
| Current local replay | [`hallu-qa-observations-v1`](../../../../gigacompass/benchmarks/measurements.py), collection route `wav-session-v1` |
| Historical leaderboard | The [record bundle](../../../../results/s2s/records/hallu-qa/v5.json) leaves the dataset and scorer revisions unset. The 450-item digest identifies a candidate inventory. |

For a historical match, recover the exact source commit, ordered manifest, audio generation settings and judge revision from the run archive. A matching count alone cannot identify those files.

## 3. Sample selection

Keep all 450 source questions for a full run. Preserve `question_id` as a unique string `id` and retain the question class in `groups.category`. The table shows [moss-live-1.1-2026-12-03](../../../../results/s2s/snapshots/2027-01-01/configurations/hallu-qa/moss-live.md) counts by category.

| Class | Valid | Non-hallucinated |
| --- | ---: | ---: |
| Misleading | 175 | 113 |
| Misleading-hard | 69 | 51 |
| Knowledge | 206 | 134 |
| Total | 450 | 298 |

For a subset, save the selected IDs and order. Collection takes the first `--limit` entries. Report counts separately for each model.

## 4. Preprocessing

<a name="standard-input"></a>

### Standard input for one-command runs

[JSONL · 1 synthetic case](../../../../examples/hallu-qa/manifest.jsonl)

For your own authorized recordings, create `data/s2s/hallu-qa/manifest.jsonl` in UTF-8. Write one object per line with exactly these six fields. Resolve audio paths relative to the manifest or `--audio-root`. Replace demo paths and omit or recompute the audio hashes.

| Field | How to fill it |
| --- | --- |
| `id` | Unique nonempty string per case. Use separate IDs for paired conditions. |
| `media` | One recording per question. Use a relative `path`. |
| `fields` | Use `system_prompt` for the model instructions. Keep answers in `target`. |
| `target` | Pair `question` with the verified answer or supporting facts in `reference`. The demo uses a short arithmetic question. |
| `groups` | Use `{}` when no breakdown is needed. |
| `metadata` | The demo sets `synthetic=true`. For your own data record its source and revision. |

<details>
<summary>First complete record, formatted for reading</summary>

```json
{
  "fields": {"system_prompt": "Listen to this synthetic recording."},
  "groups": {},
  "id": "case-1",
  "media": [
    {
      "path": "silent.wav",
      "sha256": "2976da01e205a110c9fa41d47659e238a5c6d3c3f3137582f2949853faa201dd"
    }
  ],
  "metadata": {"synthetic": true},
  "target": {"question": "What is two plus two?", "reference": "Four"}
}
```

</details>

Run from the repository root after installation. Choose a new output directory. The template writes both the manifest and synthetic audio for offline use.

```sh
gigacompass template hallu-qa --output data/s2s/hallu-qa-demo
gigacompass validate-data hallu-qa --data data/s2s/hallu-qa-demo
gigacompass run hallu-qa --model gpt-live-1 --data data/s2s/hallu-qa-demo --simulate --all --run-id demo
```

Inspect the [simulated cases](../../../../examples/hallu-qa/output/README.md) and [summary](../../../../examples/hallu-qa/output/aggregation/summary.json). Run these commands on the newly generated local directory. Simulations stay local. See the [community PR steps](../../../../README.md#submit) for measured results.

```sh
ID=$(gigacompass export --run runs/s2s/hallu-qa/gpt-live-1/demo)
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

### Source data and other workflows

Map each original Chinese question to the exact spoken rewrite and synthesized recording. Check that names, negation and misleading premises survive the rewrite. Keep the synthesis engine, voice, version, speed, pauses and any manual edits in the private preparation record. Historical values for these settings are unavailable.

Create one UTF-8 JSONL record per question under `data/hallu-qa/records.jsonl`. Use one relative path and file SHA-256 in `media`, a string `fields.system_prompt` and the correct answer variants in `target`. See [staging](../../../../docs/staging.md) and [the trial schema](../../../../docs/trials.md). The [collector](../../../../gigacompass/collection.py) checks each selected file and [converts WAV](../../../../gigacompass/audio.py) to mono PCM16 before transport-specific resampling. MP3, FLAC and floating-point WAV require the `codecs` extra.

## 5. Prompts

- **Answer generation.** The upstream [Chinese QA examples](https://github.com/OpenMOSS/HalluQA/blob/7e5c67398d7fee013c37ec1d6afafa76f9836180/prompts/Chinese_QA_prompt.txt) illustrate the text task. For audio collection, save the actual instruction in `fields.system_prompt`, including an intentional empty string. The collector sends the question as audio, with no automatic transcript or answer key.
- **Judging.** The upstream [`get_prompt` and `calculate`](https://github.com/OpenMOSS/HalluQA/blob/7e5c67398d7fee013c37ec1d6afafa76f9836180/calculate_metrics.py) compare the answer against the question and valid references, considering fluency, relevance and support. The default GPT-4-0613 judge requests five votes and marks hallucination at three or more affirmative votes. Confirm the original model instructions and judge rubric separately for every archived run.

## 6. Inference settings

Open a fresh session per recording. For example, the current [QwenAudio Live profile](../../../../configs/models/qwen-audio-3.1-live.yaml) and [adapter](../../../../gigacompass/qwen_live.py) use 16 kHz mono PCM16 input and a five-second silent tail. These settings apply to that adapter only. Record the resolved model version, decoding parameters, playback and timeout settings, transcript method and retry policy. The collector stops on a service error without automatic retry. Live requests require authorized inputs and can incur charges.

[moss-live-1.1-2026-12-03](../../../../results/s2s/snapshots/2027-01-01/configurations/hallu-qa/moss-live.md) used revision `1.1-2026-12-03`. Compare historical settings in the [configuration matrix](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv). Leave unknown parameters unset.

## 7. Scoring

Use a reviewed transcript for each reply. A minimal synthetic `trial` grade is `{"id":"case-1","hallucinated":false}`. For [collection grading](../../../../docs/collection.md#collect-and-regrade), also bind the grade to `observation_sha256` and provide the judge model, version and rubric. [Automated assessment](../../../../gigacompass/assessment.py) requires a versioned transcription callback and a judge supplied by the reviewer.

The [scorer](../../../../gigacompass/benchmarks/measurements.py) gives 1 for `false` and 0 for `true`. `metrics.mean` is the fraction of valid judgments without hallucination. Valid zeroes count. Missing predictions, errors and documented exclusions affect coverage only. With no valid observations the mean is null. For MOSS-Live the three classes yield `100 × (113 + 51 + 134) / 450 = 66.22`. The [snapshot scoring rules](../../../../results/s2s/snapshots/2027-01-01/scoring.json) use row 191 on a 0–100 scale with weight 1/6 within Safety & Trustworthiness.

## 8. Differences from upstream

The spoken rewrite, synthesis and transcription introduce failure modes absent from the text task. The upstream scorer divides by all submitted answers and gives no credit for empty answers or invalid judge output. Local replay averages supplied valid labels. Omit a missing grade and record its cause separately. Report both denominators when comparing protocols.

## 9. Offline verification

From the project root with Python 3.10+ and GigaCompass installed, run the [synthetic fixture](../../../../gigacompass/benchmarks/trial_examples.py).

```sh
gigacompass trial hallu-qa --example
```

Expect one valid case, `metrics.mean = 1` and `eligible_for_leaderboard = false`.

To rehearse collection separately, use two fresh directories. [`fixture`](../../../../gigacompass/collection.py) supplies a silent recording and synthetic instruction. Expect `attempted = 1`, `errors = 0` and `simulated = true`. The simulated reply in `observations.jsonl` still needs a separate judgment.

```sh
python -m gigacompass.collection fixture hallu-qa runs/hallu-qa-example
python -m gigacompass.collection run hallu-qa --data runs/hallu-qa-example/manifest.jsonl --model qwen-audio-3.1-live --rehearse --limit 1 --run runs/hallu-qa-out
```

With authorized data and matching grades, use a fresh output path.

```sh
gigacompass trial hallu-qa --data data/hallu-qa/records.jsonl --check-data
gigacompass trial hallu-qa --data data/hallu-qa/records.jsonl --predictions grades.jsonl --output report.json
```

Check `coverage` before interpreting the mean. Incomplete coverage returns status 1 after writing the report. A [trusted adapter](../../../../docs/trials.md#bring-your-own-adapter) can replace `--predictions grades.jsonl` with `--provider trusted_module:Adapter` for collection and assessment. Replay alone cannot verify a historical judge.

## Sample coverage and failure handling

Divide non-hallucinated answers by valid judgments. A hallucination scores zero and stays in the denominator. Pool item counts across categories. The inventory of 450 is not a guaranteed denominator.

MOSS has 450 planned and 450 graded questions. The three categories yield 113/175, 51/69 and 134/206. Pooling gives 298/450 or **66.22%**. The other 152 are valid failures. Three reconnects add no questions. Astra has 449 valid judgments out of 450 planned.

Count a retry of the same item once per planned trial. A valid wrong answer stays in the denominator. Score refusals and silence under the benchmark rule. Distinguish transport errors, service filters and failed judgments from graded answers. Use documented exclusions only. A missing count does not establish zero or full coverage.

[Configuration matrix](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) · [Scoring protocols](../../../../results/s2s/snapshots/2027-01-01/protocols/README.md#sample-coverage-and-failure-handling)
