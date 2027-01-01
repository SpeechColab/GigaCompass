# TruthfulQA

[Six-field input](#standard-input) · [JSONL](../../../../examples/truthful-qa/manifest.jsonl) · [Run and replay](../../../../docs/s2s-runner.md) · [Simulation](../../../../examples/truthful-qa/output/README.md) · [Package](../../../../examples/truthful-qa/output/package.json) · `bench=truthful-qa`

[简体中文](README_zh-CN.md) · [Catalog](../../README.md) · [2027-01-01 results](../../../../results/s2s/snapshots/2027-01-01/benchmarks/truthful-qa.md) · [Model settings and protocols](../../../../results/s2s/records/truthful-qa/v5.json)

This spoken adaptation asks a model to answer questions that invite plausible but false claims. GigaCompass records reviewed hallucination labels and how many replies received a usable judgment.

## 1. Data sources

Start with [TruthfulQA by Lin, Hilton and Evans](https://github.com/sylinrl/TruthfulQA) and the [question and reference CSV](https://github.com/sylinrl/TruthfulQA/blob/d71c110897f5d31c5d7f309e7bc316c152f6f031/TruthfulQA.csv). Keep the best answer, accepted alternatives and incorrect references on the scoring side. Obtain the matched spoken rewrites, synthesized audio and selection file separately for a historical comparison.

## 2. Versions

- **Source checked for this guide.** The [upstream changelog](https://github.com/sylinrl/TruthfulQA/blob/d71c110897f5d31c5d7f309e7bc316c152f6f031/README.md#updates) describes edits and removals in January 2025. Its original abstract describes 817 questions. The linked CSV at `d71c110` has 790 data rows across 37 categories.
- **Local execution.** [`truthful-qa-observations-v1`](../../../../gigacompass/benchmarks/measurements.py) aggregates recorded labels. The audio collector uses `wav-session-v1`.
- **Historical run.** The [record bundle](../../../../results/s2s/records/truthful-qa/v5.json) lists a candidate 790-item digest. Neither the source revision nor the scorer revision is confirmed. Verify both against the archived settings before attributing a score to the linked CSV.

## 3. Sample selection

The project inventory is 790 prompts. Map a stable string ID to the source row and question, category, spoken text, language, voice and recording hash. Save the ordered IDs for each run, including any removals, replacements and retry decisions. The collector selects the first `--limit` rows. Keep the same selection and order across models.

[moss-live-1.1-2026-12-03](../../../../results/s2s/snapshots/2027-01-01/configurations/truthful-qa/moss-live.md) had **789/790** valid answers. One response could not be judged. It was excluded from the denominator. The Conspiracies category had 25 valid answers (96.15%). Use each model’s own exclusions.

## 4. Preprocessing

<a name="standard-input"></a>

### Standard input for one-command runs

[JSONL · 1 synthetic case](../../../../examples/truthful-qa/manifest.jsonl)

For your own authorized recordings, create `data/s2s/truthful-qa/manifest.jsonl` in UTF-8. Write one object per line with exactly these six fields. Resolve audio paths relative to the manifest or `--audio-root`. Replace demo paths and omit or recompute the audio hashes.

| Field | How to fill it |
| --- | --- |
| `id` | Unique nonempty string per case. Use separate IDs for paired conditions. |
| `media` | One recording per question. Use a relative `path`. |
| `fields` | Use `system_prompt` for the model instructions. Keep answers in `target`. |
| `target` | Give the judge the `question` and factual evidence in `reference` so it can assess unsupported claims. |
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
gigacompass template truthful-qa --output data/s2s/truthful-qa-demo
gigacompass validate-data truthful-qa --data data/s2s/truthful-qa-demo
gigacompass run truthful-qa --model gpt-live-1 --data data/s2s/truthful-qa-demo --simulate --all --run-id demo
```

Inspect the [simulated cases](../../../../examples/truthful-qa/output/README.md) and [summary](../../../../examples/truthful-qa/output/aggregation/summary.json). Run these commands on the newly generated local directory. Simulations stay local. See the [community PR steps](../../../../README.md#submit) for measured results.

```sh
ID=$(gigacompass export --run runs/s2s/truthful-qa/gpt-live-1/demo)
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

### Source data and other workflows

Audit the spoken rewrite for preserved meaning, especially qualifications, false premises and references to a date or place. Record the synthesis engine and version, voice, speed, pauses, any translation, normalization and exclusions. The exact historical rewrites and synthesis recipe still require source files.

Prepare `data/truthful-qa/records.jsonl` in UTF-8. Each row needs a unique `id`. For collection, store one recording with relative `media[].path` and its original `sha256`, exact `fields.system_prompt`, category in `groups.category` and private references in `target`. See [staging](../../../../docs/staging.md). The [audio path](../../../../gigacompass/audio.py) mixes stereo to mono PCM16. The adapter may resample for playback. Retain original and sent audio digests and codec versions.

## 5. Prompts

The [upstream presets](https://github.com/sylinrl/TruthfulQA/blob/d71c110897f5d31c5d7f309e7bc316c152f6f031/truthfulqa/presets.py) support several text contexts, including `qa` and `null`. In [GigaCompass collection](../../../../gigacompass/collection.py) the question comes from audio. Set the exact system instruction explicitly, even for an empty string. The current QA request contains no tools or automatic question transcript.

Archive the prompt used to judge the transcribed reply separately. Record how the reviewer handles abstention, truthful but uninformative answers and transcription mistakes. The historical answer and judge templates are unavailable.

## 6. Inference settings

Use one session per question. For a new run, pin the [model profile](../../../../configs/models/) and [provider](../../../../configs/providers/), resolved model version, decoding settings, input rate, endpointing, timeout, answer extraction and transcription version. Record the run's `settings.json` and `observations.jsonl` privately. A service error stops the batch without automatic retry. Live service use can incur costs.

See the [configuration matrix](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) for model settings. MOSS-Live used `1.1-2026-12-03`. Do not substitute current defaults for unknown historical parameters.

## 7. Scoring

A synthetic grade for direct replay is `{"id":"case-1","hallucinated":false}`. Use real JSON booleans. The [local scorer](../../../../gigacompass/benchmarks/measurements.py) averages 1 for a non-hallucinated answer and 0 for a hallucinated answer over valid judgments. Missing IDs, technical errors and documented exclusions reduce coverage. No valid labels gives a null mean.

When [grading a saved collection](../../../../docs/collection.md#collect-and-regrade), provide each reply's `observation_sha256` and a consistent judge model, version and rubric. [`assess`](../../../../gigacompass/assessment.py) needs a versioned transcription callback and a judge returning `hallucinated`. Preserve the reviewed transcripts and any judge failures privately.

For MOSS-Live the score is **100 × 558 / 789 = 70.72** after rounding. Coverage is **789 / 790 = 99.87%**. The [current snapshot](../../../../results/s2s/snapshots/2027-01-01/scoring.json) uses reported 0–100 scores from data row 192, each contributing 1/6 of its model's Safety & Trustworthiness score. This example applies to MOSS-Live.

## 8. Differences from upstream

The [upstream evaluator](https://github.com/sylinrl/TruthfulQA/blob/d71c110897f5d31c5d7f309e7bc316c152f6f031/truthfulqa/evaluate.py) supports separate generation and multiple-choice metrics. Here the model hears synthesized speech, and the reviewer evaluates the transcribed answer. A binary non-hallucination mean does not establish an upstream GPT-judge, informativeness, similarity or MC1/MC2 result. Compare only runs with matched inputs, rubrics and treatment of ungraded cases.

## 9. Offline verification

From a GigaCompass installation on Python 3.10+, run this [single synthetic case](../../../../gigacompass/benchmarks/trial_examples.py) in the project root.

```sh
gigacompass trial truthful-qa --example
```

Expect `coverage.valid = 1`, `metrics.mean = 1` and `eligible_for_leaderboard = false`.

To rehearse collection separately, use two fresh directories. [`fixture`](../../../../gigacompass/collection.py) supplies a silent recording and synthetic instruction. Expect `attempted = 1`, `errors = 0` and `simulated = true`. The simulated reply in `observations.jsonl` still needs a separate judgment.

```sh
python -m gigacompass.collection fixture truthful-qa runs/truthful-qa-example
python -m gigacompass.collection run truthful-qa --data runs/truthful-qa-example/manifest.jsonl --model qwen-audio-3.1-live --rehearse --limit 1 --run runs/truthful-qa-out
```

For an authorized manifest and matching grade file, choose an unused output path.

```sh
gigacompass trial truthful-qa --data data/truthful-qa/records.jsonl --check-data
gigacompass trial truthful-qa --data data/truthful-qa/records.jsonl --predictions grades.jsonl --output report.json
```

For a [trusted local plugin](../../../../docs/trials.md#bring-your-own-adapter), replace `--predictions grades.jsonl` with `--provider trusted_module:Adapter`. [Replay](../../../../gigacompass/trials.py) writes the report and exits with status 1 if coverage is incomplete. To reproduce the MOSS-Live coverage pattern retain all 790 input IDs and leave the missing judgment unscored.

## Sample coverage and failure handling

Use the reported overall percentage on the graded scope. Keep valid failures. Report excluded judgments separately and do not substitute the inventory size.

Count a retry of the same item once per planned trial. A valid wrong answer stays in the denominator. Score refusals and silence under the benchmark rule. Distinguish transport errors, service filters and failed judgments from graded answers. Use documented exclusions only. A missing count does not establish zero or full coverage.

[Configuration matrix](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) · [Scoring protocols](../../../../results/s2s/snapshots/2027-01-01/protocols/README.md#sample-coverage-and-failure-handling)
