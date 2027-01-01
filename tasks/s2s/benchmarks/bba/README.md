# BBA · Big Bench Audio spoken reasoning

[Six-field input](#standard-input) · [JSONL](../../../../examples/bba/manifest.jsonl) · [Run and replay](../../../../docs/s2s-runner.md) · [Simulation](../../../../examples/bba/output/README.md) · [Package](../../../../examples/bba/output/package.json) · `bench=bba`

[简体中文](README_zh-CN.md) · [Catalog](../../README.md) · [2027-01-01 results](../../../../results/s2s/snapshots/2027-01-01/benchmarks/bba.md) · [Protocol records](../../../../results/s2s/records/bba/v6.json)

All ten configurations use **Big Bench Audio (BBA)** in **speech-to-speech (S2S)** mode. The model hears a question and answers aloud. Whisper large-v3 (ASR) transcribes the output audio. The judge (`gpt-4o-mini-2024-07-18`) then compares that transcript with the reference answer. Direct text responses and model captions are excluded.

## 1. Data sources

Get the authorized English recordings and `metadata.jsonl` from [Artificial Analysis](https://huggingface.co/datasets/ArtificialAnalysis/big_bench_audio). Check the dataset terms and match each recording to its category and reference answer by question ID.

## 2. Versions

See the [BBA dataset card at af7bb9c](https://huggingface.co/datasets/ArtificialAnalysis/big_bench_audio/commit/af7bb9c25b015792583ca4da3ee27ec62cb79fe6) for the data format. The local replay protocol is `bba-observations-v1`.

The [record bundle](../../../../results/s2s/records/bba/v6.json) includes the inventory hash for the 1,000 questions in `BigBenchAudio-AA`. The snapshot does not pin the original dataset and scorer revisions. Record the input manifest, media hashes and evaluator revision for each new run.

## 3. Sample selection

[seeduplex-1.2.6.1](../../../../results/s2s/snapshots/2027-01-01/configurations/bba/seeduplex.md) answered Big Bench Audio directly without delegation. GPT-4o-mini judged the Whisper large-v3 transcripts of the spoken answers and marked 908 of 1,000 correct.

Formal Fallacies, Navigate, Object Counting and Web of Lies each contain 250 questions. Count each question once. For partial runs, record the ordered IDs and reasons for exclusions.

## 4. Preprocessing

<a name="standard-input"></a>

### Standard input for one-command runs

[JSONL · 1 synthetic case](../../../../examples/bba/manifest.jsonl)

For your own authorized recordings, create `data/s2s/bba/manifest.jsonl` in UTF-8. Write one object per line with exactly these six fields. Resolve audio paths relative to the manifest or `--audio-root`. Replace demo paths and omit or recompute the audio hashes.

| Field | How to fill it |
| --- | --- |
| `id` | Unique nonempty string per case. Use separate IDs for paired conditions. |
| `media` | One recording per question. Use a relative `path`. |
| `fields` | Use `system_prompt` for the model instructions. Keep answers in `target`. |
| `target` | Provide the spoken `question` and the expected `reference` answer. The arithmetic demo illustrates the format. |
| `groups` | The demo uses `{}`. You can retain the source category in `subset`. |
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
gigacompass template bba --output data/s2s/bba-demo
gigacompass validate-data bba --data data/s2s/bba-demo
gigacompass run bba --model gpt-live-1 --data data/s2s/bba-demo --simulate --all --run-id demo
```

Inspect the [simulated cases](../../../../examples/bba/output/README.md) and [summary](../../../../examples/bba/output/aggregation/summary.json). Run these commands on the newly generated local directory. Simulations stay local. See the [community PR steps](../../../../README.md#submit) for measured results.

```sh
ID=$(gigacompass export --run runs/s2s/bba/gpt-live-1/demo)
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

### Source data and other workflows

Convert the BBA metadata into the [trial format](../../../../docs/trials.md). For each row, stringify `id`, retain `category` in `groups.subset`, put `official_answer` in `target.answer` and map `file_name` to the single relative `media[].path`. Keep the reference out of the model input. Preserve the source audio and its SHA-256. [Staging](../../../../docs/staging.md) copies media and records selection order. The [collector](../../../../gigacompass/collection.py) verifies the bytes and converts decoded audio to mono PCM16. Install the `.[codecs]` extra for MP3. Log the decoder, sample rate sent to the model and any resampling.

## 5. Prompts

The [BBA card](https://huggingface.co/datasets/ArtificialAnalysis/big_bench_audio/blob/main/README.md) documents a short instruction appended **before** speech synthesis. Keep it in the recording and avoid repeating it as text. For custom audio, archive the wording, synthesis model, voice and generation settings.

Set `fields.system_prompt` to the exact instruction, including `""` for an intentionally empty one. A staging `--prompt-file` can supply missing instructions. Standard collection sends audio and the system prompt, with no question transcript or tools. Text around audio requires a custom adapter. Historical system prompts and answer-extraction templates still need confirmation.

## 6. Inference settings

See the [configuration matrix](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) for settings and scored counts across the ten models.

| Models | Recorded settings |
| --- | --- |
| seeduplex-1.2.6.1 | Native speech with no reasoning backend. Only the transcript of the spoken answer was graded. |
| qwen-audio-3.1-live, gpt-live-1 (sol, low), moss-live-1.1-2026-12-03 | The BBA records identify Responses with Qwen4-Max, GPT-6 Sol low and the service default, respectively. The [gpt-live-1 (sol, low) record](../../../../results/s2s/snapshots/2027-01-01/configurations/bba/gpt-live-1.md) lists the backend and reasoning effort for all 1,000 examples. |
| Qwen Plus, Qwen Flash, GPT-Realtime-2 | Plus and Flash use smart_turn_v2. GPT-Realtime-2 uses high effort. |
| [gpt-live-1.2 (astra, high)](../../../../results/s2s/snapshots/2027-01-01/configurations/bba/gpt-live-1.2-astra-high.md) | One filtered response leaves 999 eligible questions and 888 correct answers. |
| GPT Live · Astra medium, Doubao Seed Realtime 1.0 | Astra used `gpt-6-astra` with `medium` reasoning. Doubao used native `1.3.0.0`. Both scored 1,000 examples. |

For a new [collection](../../../../docs/collection.md), pin the [model profile](../../../../configs/models/), provider revision, decoding parameters, reply channel and transcription settings. The `wav-session-v1` collector opens a fresh session per recording and selects the first `--limit` rows. It stops at a service failure without implicit retries. Keep settings, observations and any retries private. Current defaults cannot establish historical parameters.

## 7. Scoring

For [trial replay](../../../../gigacompass/benchmarks/measurements.py), submit a Boolean verdict per ID, for example `{"id":"case-1","correct":true}`. Pin the transcription version, answer extraction rule, judge and rubric. [Collection grading](../../../../docs/collection.md#collect-and-regrade) additionally requires the matching `observation_sha256` and judge metadata. A trusted [assessment callback](../../../../gigacompass/assessment.py) can transcribe reply audio and supply that verdict.

`metrics.mean` is the number correct divided by the valid judgments. A wrong answer contributes zero. Errors, missing judgments and exclusions reduce coverage. Supply a reason for each exclusion. No valid judgments leaves the mean null. Report the counts and multiply the fraction by 100 for points. The [frozen scoring rule](../../../../results/s2s/snapshots/2027-01-01/scoring.json) uses metric row 17 on a 0–100 scale, weighted one third within Intelligence.

## 8. Published scores and local runs

The published scores use Whisper large-v3 for ASR. Live runs with the one-command Runner default to `whisper-1` before judging. Check the ASR, judge, prompts and eligible counts when comparing scores. Offline replay aggregates supplied verdicts.

## 9. Offline verification

Run at the repository root with Python 3.10+ and the package installed (`python -m pip install -e .`). No credentials are needed for the [synthetic example](../../../../gigacompass/benchmarks/trial_examples.py).

```sh
gigacompass trial bba --example
```

Expect exit code 0, one valid item out of one and `metrics.mean = 1`. For authorized data, prepare `data/bba/records.jsonl` with relative paths and media hashes, then supply matching `grades.jsonl`. Check the four category counts manually. The BBA inventory command reports counts without enforcing them.

```sh
python -m gigacompass.inventory bba --data data/bba/records.jsonl
gigacompass trial bba --data data/bba/records.jsonl --check-data
gigacompass trial bba --data data/bba/records.jsonl --predictions grades.jsonl --output report.json
```

Use a fresh output path. Incomplete coverage returns exit code 1 after writing the report. A trusted local adapter implementing `collect` and `assess` can replace `--predictions grades.jsonl` with `--provider trusted_module:Adapter`. Review the adapter and any service costs before use.

## Sample coverage and failure handling

Score = 100 × correct answers / eligible questions. Each configuration starts with 1,000 questions.

One response from `gpt-live-1.2 (astra, high)` was filtered. The model answered 888 of 999 eligible questions correctly, scoring 88.89. The other nine configurations each have 1,000 eligible questions.

Count a retry of the same item once per planned trial. A valid wrong answer stays in the denominator. Score refusals and silence under the benchmark rule. Distinguish transport errors, service filters and failed judgments from graded answers. Use documented exclusions only. A missing count does not establish zero or full coverage.

[Configuration matrix](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) · [Scoring protocols](../../../../results/s2s/snapshots/2027-01-01/protocols/README.md#sample-coverage-and-failure-handling)
