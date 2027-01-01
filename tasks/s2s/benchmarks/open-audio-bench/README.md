# OpenAudioBench (OAB)

[Six-field input](#standard-input) · [JSONL](../../../../examples/open-audio-bench/manifest.jsonl) · [Run and replay](../../../../docs/s2s-runner.md) · [Simulation](../../../../examples/open-audio-bench/output/README.md) · [Package](../../../../examples/open-audio-bench/output/package.json) · `bench=open-audio-bench`

[简体中文](README_zh-CN.md) · [Catalog](../../README.md) · [January 1 results](../../../../results/s2s/snapshots/2027-01-01/benchmarks/open-audio-bench.md) · [Model settings and protocols](../../../../results/s2s/records/open-audio-bench/v5.json)

OpenAudioBench tests reasoning and factual knowledge from spoken questions. The GigaCompass leaderboard uses four question sets and reports open-ended AlpacaEval separately.

## 1. Data sources

Use the public [OpenAudioBench release](https://huggingface.co/datasets/baichuan-inc/OpenAudioBench) from Baichuan. It contains the annotations, question recordings and evaluation scripts. The [Baichuan-Audio project](https://github.com/baichuan-inc/Baichuan-Audio) provides model context. Check the applicable access and redistribution terms before obtaining recordings or sending them to a model.

## 2. Versions

The upstream reference reviewed here is [dataset and evaluator revision `98f8fa0`](https://huggingface.co/datasets/baichuan-inc/OpenAudioBench/commit/98f8fa0d5fa7e530ec8e6f097b55f10b003d111b). Local replay uses `open-audio-bench-observations-v1`.

The [2027-01-01 protocol record](../../../../results/s2s/records/open-audio-bench/v5.json) contains candidate hashes for the four core sets. Both historical dataset and scorer revisions are unknown. Confirm the actual source commit, selected IDs, audio hashes, scorer and any overrides against the run archive. A matching count alone cannot establish provenance.

## 3. Sample selection

Use the audio tasks under [upstream `tasks/`](https://huggingface.co/datasets/baichuan-inc/OpenAudioBench/tree/98f8fa0d5fa7e530ec8e6f097b55f10b003d111b/tasks). Keep text controls and generated-audio variants separate. The [dataset inventory](https://huggingface.co/datasets/baichuan-inc/OpenAudioBench) totals 2,701 questions. The first four rows account for 2,502.

| Local `groups.subset` | Items | Upstream audio evaluation | GigaCompass use |
| --- | ---: | --- | --- |
| `reasoning_qa` | 202 | [Graded reasoning, usable at ≥4](https://huggingface.co/datasets/baichuan-inc/OpenAudioBench/blob/main/tasks/reasoning_qa_audio.py) | OAB4 |
| `trivia_qa` | 1,000 | [Reference-based correctness](https://huggingface.co/datasets/baichuan-inc/OpenAudioBench/blob/main/tasks/trivia_qa_audio.py) | OAB4 |
| `web_questions` | 1,000 | [Reference-based correctness](https://huggingface.co/datasets/baichuan-inc/OpenAudioBench/blob/main/tasks/web_questions_audio.py) | OAB4 |
| `llama_questions` | 300 | [Answer equivalence](https://huggingface.co/datasets/baichuan-inc/OpenAudioBench/blob/main/tasks/llama_questions_audio.py) | OAB4 |
| `alpaca_eval` | 199 | [Response quality, 1–10](https://huggingface.co/datasets/baichuan-inc/OpenAudioBench/blob/main/tasks/alpaca_eval_audio.py) | Supplementary |

[moss-live-1.1-2026-12-03](../../../../results/s2s/snapshots/2027-01-01/configurations/open-audio-bench/moss-live.md) had 2,700 valid answers out of 2,701 planned, including three follow-up cases in eager mode. These counts span all five subsets. Reasoning QA contributed 201/202. The four equally weighted QA rates cover 2,501/2,502 prompts. AlpacaEval (199/199) is diagnostic.

## 4. Preprocessing

<a name="standard-input"></a>

### Standard input for one-command runs

[JSONL · 5 synthetic cases](../../../../examples/open-audio-bench/manifest.jsonl)

For your own authorized recordings, create `data/s2s/open-audio-bench/manifest.jsonl` in UTF-8. Write one object per line with exactly these six fields. Resolve audio paths relative to the manifest or `--audio-root`. Replace demo paths and omit or recompute the audio hashes.

| Field | How to fill it |
| --- | --- |
| `id` | Unique nonempty string per case. Use separate IDs for paired conditions. |
| `media` | One recording per question. Use a relative `path`. |
| `fields` | Use `system_prompt` for the model instructions. Keep answers in `target`. |
| `target` | The demo pairs `question` with `reference` for the judge. Supply the relevant answer or rubric for each subset. |
| `groups` | Use `subset` to distinguish `reasoning_qa`, `trivia_qa`, `web_questions` and `llama_questions` for OAB4. `alpaca_eval` is reported separately. |
| `metadata` | The demo sets `synthetic=true`. For your own data record its source and revision. |

<details>
<summary>First complete record, formatted for reading</summary>

```json
{
  "fields": {"system_prompt": "Listen to this synthetic recording."},
  "groups": {"subset": "reasoning_qa"},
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
gigacompass template open-audio-bench --output data/s2s/open-audio-bench-demo
gigacompass validate-data open-audio-bench --data data/s2s/open-audio-bench-demo
gigacompass run open-audio-bench --model gpt-live-1 --data data/s2s/open-audio-bench-demo --simulate --all --run-id demo
```

Inspect the [simulated cases](../../../../examples/open-audio-bench/output/README.md) and [summary](../../../../examples/open-audio-bench/output/aggregation/summary.json). Run these commands on the newly generated local directory. Simulations stay local. See the [community PR steps](../../../../README.md#submit) for measured results.

```sh
ID=$(gigacompass export --run runs/s2s/open-audio-bench/gpt-live-1/demo)
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

### Source data and other workflows

Match each annotation's `audio_filename` to the corresponding recording under `eval_datas/<subset>/audios/`. Prepare a UTF-8 [trial manifest](../../../../docs/trials.md) for each set with a string `id`, `groups.subset`, input-only `fields`, private references in `target` and one relative `media` path. Preserve question IDs, source order and any trusted SHA-256 values.

[Staging](../../../../docs/staging.md) validates each split, prefixes IDs with the subset and copies audio without conversion. Retain `source.json` and `selection.jsonl` with the imported `manifest.jsonl`. The optional `--per-source-limit` takes a prefix of each source. Local [playback](../../../../gigacompass/audio.py) uses mono PCM16. MP3, FLAC and floating-point WAV decoding requires the codecs extra. Record decoder version, source and transmitted rates, digests and any edits.

## 5. Prompts

Each linked audio evaluator builds a user message from the recording. Its `build_eval_messages` routine separately supplies the corresponding quality or correctness rubric to the judge. Preserve the exact rubric and output parser per subset.

For local [collection](../../../../gigacompass/collection.py), put the exact system instruction in `fields.system_prompt` or `fields.minimal_system_prompt`. If both are absent, supply `--prompt-file` during staging. An intentionally empty file means an empty instruction. Keep question transcripts and references out of the model input. Use a custom adapter if the protocol requires interleaved text. Historical system and judge templates need confirmation.

## 6. Inference settings

The upstream scripts in section 3 default to judge `gpt-4o-2024-08-06` with 5, 1, 1, 5 and 3 evaluation rounds respectively, in table order. These are judging rounds, distinct from retries of a model request.

GigaCompass opens a fresh session for each question and selects the first `--limit` rows of the combined manifest. A service error stops collection without automatic retries. Use [the collection guide](../../../../docs/collection.md) to record the model and provider revisions, request timing, decoding parameters, response channel, timeout and transcription settings. Use `--rehearse` for local events. A live request needs approved inputs, credentials and budget.
See the [configuration matrix](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) for request settings and per-subset judge differences.


## 7. Scoring

The [local scorer](../../../../gigacompass/benchmarks/measurements.py) takes Boolean `correct` per item. For each subset, divide the number of true labels by the valid count. A false label counts as zero. Errors, missing predictions and explicit exclusions reduce coverage and stay outside the denominator. Report valid and planned counts per subset.

- `oab4` is the unweighted mean of the first four subset rates. `oab5` adds the fifth rate with equal weight. A missing required subset leaves the corresponding mean unset. Partial subsets can still produce a score.
- OAB4 uses row 10. The four QA percentages contribute equally. Plus scores 86.27. AlpacaEval and the five-subset mean in rows 15–16 are diagnostics only.

## 8. Differences from upstream

The upstream [launcher](https://huggingface.co/datasets/baichuan-inc/OpenAudioBench/blob/main/run.sh) includes text controls and audio tasks. GigaCompass selects spoken inputs and uses OAB4 for ranking. The local replay accepts precomputed labels and never invokes the upstream judge.

Preserve raw ratings, judge rounds and the conversion to a binary label. In particular, document whether the upstream reasoning threshold was applied and how multiple rounds were combined. Local Boolean `alpaca_eval` labels cannot preserve a 1–10 quality score. The replay's `oab5` is therefore a diagnostic. Historical conversion rules need independent confirmation.

## 9. Offline verification

Use Python 3.10+ from the project root. If the CLI is not installed, replace `gigacompass` with `python -m gigacompass`.

```sh
gigacompass trial open-audio-bench --example
```

The [synthetic fixture](../../../../gigacompass/benchmarks/trial_examples.py) has one item per subset. Only the fifth answer is incorrect. Expect 5/5 valid, `oab4=1`, `oab5=0.8` and exit code 0. This verifies arithmetic only.

With your authorized manifest and private grades, run the following commands. Replace the manifest path with the actual imported file if using staging.

```sh
gigacompass trial open-audio-bench --data data/open-audio-bench/records.jsonl --check-data
python -m gigacompass.inventory open-audio-bench --data data/open-audio-bench/records.jsonl
gigacompass trial open-audio-bench --data data/open-audio-bench/records.jsonl --predictions grades.jsonl --output report.json
```

Compare inventory counts manually with section 3. A grade such as `{"id":"trivia_qa/42","correct":true}` must match the imported ID. Keep a consistent judge version and use a new private output path. Incomplete coverage returns 1 after writing the report. For trusted plugins implementing `collect` and `assess`, replace `--predictions grades.jsonl` with `--provider trusted_module:Adapter`. No replay automatically enters the leaderboard.

## Sample coverage and failure handling

Average the four QA subset accuracies equally. Use the valid questions of each subset. Keep AlpacaEval and the five-subset average outside the score.

Count a retry of the same item once per planned trial. A valid wrong answer stays in the denominator. Score refusals and silence under the benchmark rule. Distinguish transport errors, service filters and failed judgments from graded answers. Use documented exclusions only. A missing count does not establish zero or full coverage.

[Configuration matrix](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) · [Scoring protocols](../../../../results/s2s/snapshots/2027-01-01/protocols/README.md#sample-coverage-and-failure-handling)
