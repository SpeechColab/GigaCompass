# SpeechFCEval · Spoken function calling

[Six-field input](#standard-input) · [JSONL](../../../../examples/speech-fc/standard/manifest.jsonl) · [Run and replay](../../../../docs/s2s-runner.md) · [Simulation](../../../../examples/speech-fc/output/README.md) · [Package](../../../../examples/speech-fc/output/package.json) · `bench=speech-fc`

[简体中文](README_zh-CN.md) · [Catalog](../../README.md) · [January 1 results](../../../../results/s2s/snapshots/2027-01-01/benchmarks/speech-fc.md) · [Settings and protocols](../../../../results/s2s/records/speech-fc/v5.json)

Given one spoken request and a set of tools, predict the required function names and arguments, including parallel calls. Evaluation never executes the requested actions.

## 1. Data sources

Use the [FunAudioLLM dataset](https://huggingface.co/datasets/FunAudioLLM/SpeechFCEval/blob/4c8a6ebcebce9caf7dd8f455ac183f47c1786553/README.md) with its corresponding WAV files, candidate functions and answer mappings. The data card describes two English BFCL subsets, Chinese SmartInteract and two Chinese ACEBench subsets. BFCL and SmartInteract use BFCL-based evaluation upstream. The two ACEBench subsets have their own evaluator lineage. Obtain media separately under the source terms.

## 2. Versions

The linked data card is pinned to `4c8a6eb` for documentation. The [local trial](../../../../gigacompass/benchmarks/measurements.py) uses `speech-fc-observations-v1`. The separate [case evaluator](../../../../gigacompass/benchmarks/speech_fc.py) reports `speech-fc-snapshot-v1`. Record the checkout commit and the protocol you actually used.

The 2027-01-01 record contains a candidate inventory digest for 1,914 items. Its data and scorer revisions are unknown. Check the original manifest and scorer commit for each run before attributing a historical score to a particular release.

## 3. Sample selection

Compare the [reference inventory](../../../../gigacompass/benchmarks/speech_fc.py) with [per-subset scored counts](../../../../results/s2s/snapshots/2027-01-01/benchmarks/speech-fc.md). TTS denotes synthesized speech.

| Manifest category | Audio | Inventory | GPT-Live-1 valid | MOSS-Live valid |
| --- | --- | ---: | ---: | ---: |
| `SpeechFC_BFCL_Single` | English · TTS | 578 | 578 | 578 |
| `SpeechFC_BFCL_Parallel` | English · TTS | 372 | 372 | 372 |
| `SpeechFC_SmartInteract` | Chinese · TTS | 668 | 668 | 660 |
| `SpeechFC_ACEBench_Single` | Chinese · human | 208 | 208 | 207 |
| `SpeechFC_ACEBench_Parallel` | Chinese · human | 88 | 88 | 88 |
| **Total** | | **1,914** | **1,914** | **1,905** |

Preserve both parallel subsets (460 cases total), repeated function names and separate argument lists. A repeated request does not add a new independent item. Record exclusions by ID. The 9-item MOSS-Live difference is localized to SmartInteract (8) and ACEBench Single (1). Confirm the exact IDs and reasons from the run log.

## 4. Preprocessing

<a name="standard-input"></a>

### Standard input for one-command runs

[JSONL · 2 synthetic cases](../../../../examples/speech-fc/standard/manifest.jsonl)

For your own authorized recordings, create `data/s2s/speech-fc/manifest.jsonl` in UTF-8. Write one object per line with exactly these six fields. Resolve audio paths relative to the manifest or `--audio-root`. Replace demo paths and omit or recompute the audio hashes.

| Field | How to fill it |
| --- | --- |
| `id` | Unique nonempty string per case. Use separate IDs for paired conditions. |
| `media` | One relative path to the spoken request. |
| `fields` | Provide `system_prompt` and a `functions` list. Give each function a distinct name and a parameter schema. |
| `target` | List reference `calls` with `name` and `arguments`. In the demo, `[1]` is the list of accepted values for `x`. |
| `groups` | Use `category` for the function-calling subset. The demo uses `parallel`. |
| `metadata` | The demo sets `synthetic=true`. For your own data record its source and revision. |

<details>
<summary>First complete record, formatted for reading</summary>

```json
{
  "fields": {
    "functions": [
      {
        "description": "Add one to x.",
        "name": "add",
        "parameters": {"properties": {"x": {"type": "integer"}}, "required": ["x"], "type": "object"}
      }
    ],
    "system_prompt": "You are a helpful assistant and asked to generate text tokens."
  },
  "groups": {"category": "parallel"},
  "id": "case-1",
  "media": [
    {
      "path": "silent.wav",
      "sha256": "2976da01e205a110c9fa41d47659e238a5c6d3c3f3137582f2949853faa201dd"
    }
  ],
  "metadata": {"synthetic": true},
  "target": {"calls": [{"arguments": {"x": [1]}, "name": "add"}]}
}
```

</details>

Run from the repository root after installation. Choose a new output directory. The template writes both the manifest and synthetic audio for offline use.

```sh
gigacompass template speech-fc --output data/s2s/speech-fc-demo
gigacompass validate-data speech-fc --data data/s2s/speech-fc-demo
gigacompass run speech-fc --model gpt-live-1 --data data/s2s/speech-fc-demo --simulate --all --run-id demo
```

Inspect the [simulated cases](../../../../examples/speech-fc/output/README.md) and [summary](../../../../examples/speech-fc/output/aggregation/summary.json). Run these commands on the newly generated local directory. Simulations stay local. See the [community PR steps](../../../../README.md#submit) for measured results.

```sh
ID=$(gigacompass export --run runs/s2s/speech-fc/gpt-live-1/demo)
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

Use this six-field file for `run`. The [flat manifest](../../../../examples/speech-fc/manifest.jsonl) pairs with `predictions.jsonl` for the separate `evaluate` example.

### Source data and other workflows

Keep pauses and source bytes intact. Supply a UTF-8 JSONL manifest with unique IDs. The [importer](../../../../gigacompass/staging.py) accepts upstream fields `category`, `dataset_key`, `file_name`, `function` and `ground_truth`, or the local format below. This is an illustrative record. Supply real media and a trusted `sha256` on each media entry when available.

```json
{"id":"example-01","groups":{"category":"SpeechFC_BFCL_Single"},"media":[{"path":"wav/example-01.wav"}],"fields":{"functions":[{"name":"add","parameters":{"type":"object","properties":{"x":{"type":"integer"}}}}]},"target":{"calls":[{"name":"add","arguments":{"x":[1]}}]}}
```

From the repository root after installation, stage the full authorized inventory and check the media and subset counts. Replace the local revision label when inputs change. Skip the last command for a pilot.

```sh
python -m gigacompass.staging speech-fc --source all data/raw/speech-fc/records.jsonl data/raw/speech-fc --revision local-v1
gigacompass trial speech-fc --data data/speech-fc/local-v1/trial/manifest.jsonl --check-data
python -m gigacompass.inventory speech-fc --data data/speech-fc/local-v1/trial/manifest.jsonl --reference-counts
```

The [staging outputs](../../../../docs/staging.md) include source metadata, sample selection and media hashes. The inventory check alone cannot verify the recordings. The collector converts recordings to mono PCM16 and the provider can resample. Record both formats and any retiming.

## 5. Prompts

[The current implementation](../../../../gigacompass/benchmarks/speech_fc.py) uses `PROMPT`: “You are a helpful assistant and asked to generate text tokens.” The [collector](../../../../gigacompass/collection.py) supplies this fixed instruction and the functions read from the case. It does not append the question transcript, answer key or ACEBench time field to that instruction. Confirm any historical time context, tool serialization and provider-specific prompts from saved requests.

## 6. Inference settings

Collect one response per recording. The `wav-session-v1` route takes the first `--limit` items and stops at the first service failure without automatically retrying a billable call. Save the model ID, revision, input and output rates, endpointing, decoding limits, timeouts and retries with `settings.json` and `observations.jsonl`. Keep private inputs and credentials local. [Provider settings](../../../../docs/duplex-providers.md) describe current routes.

The [configuration matrix](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) lists GPT-Live-1 (Responses, `gpt-6.1-sol`, low, parallel rerun) and MOSS-Live (server, native tools, `1.1-2026-12-03`). Full request parameters were not recorded for some profiles.

## 7. Scoring

Use the exact manifest `id` for each trial prediction. For example:

```json
{"id":"example-01","calls":[{"name":"add","arguments":{"x":1}}]}
```

```sh
gigacompass trial speech-fc --data data/speech-fc/local-v1/trial/manifest.jsonl --predictions grades.jsonl --output report.json
```

The [matcher](../../../../gigacompass/benchmarks/speech_fc.py) requires equal call counts and exact function names. It folds argument key and string case, accepts specified alternatives and accounts for permitted omissions and schema defaults. The historical membership check can match two predictions to the same reference. The distinct check requires a one-to-one assignment.

- `metrics.mean` and `metrics.distinct_accuracy` are fractions over valid examples. Errors, missing predictions and reasoned exclusions reduce coverage. Incorrect calls count as zeros.
- [Release row 51](../../../../results/s2s/snapshots/2027-01-01/benchmarks/speech-fc.md) is accuracy in percent, weighted 1/5 within Agent / Tool Use. Divide correct examples by valid examples across subsets before multiplying by 100. Row 60 is a separate micro F1 diagnostic. gpt-live-1 (sol, low) reports 1,197/1,914 (62.54%). moss-live-1.1-2026-12-03 reports 74.86% over 1,905 scored cases.

## 8. Differences from upstream

Local replay uses the two matching rules above across all subsets. Equivalence to each upstream evaluator has not been established. GPT-Live-1 repeated 460 parallel items, shortening pauses on 313. Keep adjusted and original audio separate. The affected IDs, pause-editing parameters and final retry selection still need the original records. A trusted `--provider package:Adapter` implementing `generate(request)` can replace saved predictions. Verify the actual provider call format and model revision when doing so.

## 9. Offline verification

Use Python 3.10+ from the repository root. Substitute `python -m gigacompass` for `gigacompass` when running from source. Use new paths for each run.

```sh
gigacompass trial speech-fc --example
python scripts/review.py speech-fc
```

The fixed example returns exit code 0, 1/1 valid, `mean=1` and `distinct_accuracy=1`. The [second command](../../../../scripts/review.py) checks the published gpt-live-1 (sol, low) score using the [example counts](../../../../examples/contracts/speech-fc.json) of 1,197/1,914 (62.54%). It does not grade individual answers.

For a separate one-item rehearsal, use the following commands without credentials. The simulated reply intentionally differs from the reference. Expect 1/1 valid and both accuracy fractions equal to **0**. Neither exercise enters the leaderboard.

```sh
python -m gigacompass.collection fixture speech-fc runs/speech-fc-source
python -m gigacompass.staging speech-fc --source demo runs/speech-fc-source/manifest.jsonl runs/speech-fc-source --revision sample-v1 --per-source-limit 1
gigacompass trial speech-fc --data data/speech-fc/sample-v1/trial/manifest.jsonl --check-data
python -m gigacompass.collection run speech-fc --model qwen-audio-3.1-live --rehearse --limit 1 --data data/speech-fc/sample-v1/trial/manifest.jsonl --run runs/speech-fc-local
python -m gigacompass.collection grade --data data/speech-fc/sample-v1/trial/manifest.jsonl --run runs/speech-fc-local --output runs/speech-fc-local/report.json
```

## Diagnostic measures

MOSS scored **74.86% on 1,905/1,914 questions (99.53% coverage), with 9 technical skips**. Two recovered timeouts counted as errors. These exclusions apply to MOSS alone. Subset accuracies are fractions. Parallel totals overlap the BFCL and ACEBench subsets. Micro scores compare function-name multisets per question and aggregate over calls.

## Sample coverage and failure handling

Use scored requests. A missing call or invalid argument in a completed answer is a failed request. Exclude documented technical skips. Diagnostic tool counts can overlap.

Count a retry of the same item once per planned trial. A valid wrong answer stays in the denominator. Score refusals and silence under the benchmark rule. Distinguish transport errors, service filters and failed judgments from graded answers. Use documented exclusions only. A missing count does not establish zero or full coverage.

[Configuration matrix](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) · [Scoring protocols](../../../../results/s2s/snapshots/2027-01-01/protocols/README.md#sample-coverage-and-failure-handling)
