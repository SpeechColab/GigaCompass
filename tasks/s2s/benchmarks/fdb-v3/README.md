# FDB v3.0 · Multi-step tool calling

[Six-field input](#standard-input) · [JSONL](../../../../examples/fdb-v3/manifest.jsonl) · [Run and replay](../../../../docs/s2s-runner.md) · [Simulation](../../../../examples/fdb-v3/output/README.md) · [Package](../../../../examples/fdb-v3/output/package.json) · `bench=fdb-v3`

[简体中文](README_zh-CN.md) · [Catalog](../../README.md) · [January 1 scores](../../../../results/s2s/snapshots/2027-01-01/benchmarks/fdb-v3.md) · [Settings and protocols](../../../../results/s2s/records/fdb-v3/v5.json)

Given a spoken request, can the model choose every required tool and supply the right arguments? The release uses the tool-call pass rate on the first attempt (Pass@1). For a quick check without credentials, start with [the six-case replay](#9-offline-verification).

## 1. Data sources

The [NTU Full-Duplex-Bench v3 release](https://github.com/DanielLin94144/Full-Duplex-Bench/tree/35c6a95dfb0070341b148498d590b589e0f0ce55/v3) links to the [recordings and metadata](https://drive.google.com/file/d/1SO_4MTazWQ_jvCx0dtmpQ-t40bdd07yz/view?usp=sharing). Obtain the data under its access terms. Pair each human recording (`input.wav`) with the matching scenario, prompt, tool schemas and expected calls from the release. Keep recordings and predictions out of Git.

## 2. Versions

- Upstream code inspected for this guide: [`35c6a95`](https://github.com/DanielLin94144/Full-Duplex-Bench/tree/35c6a95dfb0070341b148498d590b589e0f0ce55/v3). Record the archive revision or digest separately.
- The local [batch protocol](../../../../gigacompass/benchmarks/fdb_batch.py) is `fdb-v3-batch-local-v1`. The [single-record probe](../../../../gigacompass/benchmarks/fdb_probe.py) uses `fdb-v3-local-tool-probe-v1`. Their reports are incompatible.
- In the [2027-01-01 record](../../../../results/s2s/records/fdb-v3/v5.json), the candidate inventory has 100 recordings. Both `dataset_revision` and `scorer_revision` are unset. Confirm them and the executed sample IDs from the original run before claiming reproduction.

## 3. Sample selection

The inventory covers 100 recordings, 79 scenarios and 12 speakers. Count recordings, even when two speakers share a scenario. The local selection uses 12 shared tool definitions. Preserve file order and repeated calls. Keep a list of skipped IDs, reasons and retries. Use a separate revision for a one-record pilot. The probe reads only the first row.

## 4. Preprocessing

<a name="standard-input"></a>

### Standard input for one-command runs

[Quick start](../../../../README.md#run-fdb) · [Two complete examples](../../../../examples/fdb-v3/manifest.jsonl) · [Simulation output](../../../../examples/fdb-v3/output/README.md) · [Validation](../../../../gigacompass/standard_input.py)

The `fdb-v3-run-v1` workflow reads `data/s2s/fdb-v3/manifest.jsonl` or a path supplied through `--data`. Prepare authorized data yourself. Each UTF-8 line must contain one JSON object with these six keys. Keep recordings, credentials and local runs outside version control.

| Key | FDB v3 requirement |
| --- | --- |
| `id` | Unique nonempty string per recording, even for a repeated scenario. |
| `media` | An array with one WAV object. Its `path` is relative to the manifest directory or `--audio-root`. Absolute paths, traversal and symlinks are rejected. PCM16 is recommended. |
| `fields` | Nonempty `system_prompt` and `tools` array with unique names and object parameter schemas. Keep the original instructions and full tool list for evaluation. |
| `target` | An `expected_tool_calls` array with `function` and an `args` object for each call. Preserve multiplicity and dynamic references. Only the evaluator uses this field. |
| `groups` | Object with optional strings `domain`, `difficulty` and `scenario_id` for breakdowns. |
| `metadata` | Object for source details and version. Cases marked `synthetic=true` cannot be sent live. |

The validator checks supplied `sha256`, `sample_rate`, `channels`, `duration_ms` and `bytes` in each media entry. It fills omissions in the run copy and leaves the original intact. It checks every row before selecting the first N for `--limit N`.

<details>
<summary>First complete record, formatted for reading</summary>

```json
{
  "id": "demo-1",
  "media": [{"path": "audio/one.wav"}],
  "fields": {
    "system_prompt": "Use the tools to help the caller.",
    "tools": [
      {
        "name": "track_order",
        "parameters": {
          "type": "object",
          "properties": {"order_id": {"type": "string"}},
          "required": ["order_id"]
        }
      }
    ]
  },
  "target": {"expected_tool_calls": [{"function": "track_order", "args": {"order_id": "A1"}}]},
  "groups": {"domain": "shopping", "difficulty": "easy", "scenario_id": "order"},
  "metadata": {"synthetic": true, "version": "demo-v1"}
}
```

</details>

Run from the repository root after installation. Choose a new output directory. The template writes both the manifest and synthetic audio for offline use.

```sh
gigacompass template fdb-v3 --output data/s2s/fdb-v3-demo
gigacompass validate-data fdb-v3 --data data/s2s/fdb-v3-demo
gigacompass run fdb-v3 --model gpt-live-1 --data data/s2s/fdb-v3-demo --simulate --all --run-id demo
```

Inspect the [simulated cases](../../../../examples/fdb-v3/output/README.md) and [summary](../../../../examples/fdb-v3/output/aggregation/summary.json). Run these commands on the newly generated local directory. Simulations stay local. See the [community PR steps](../../../../README.md#submit) for measured results.

```sh
ID=$(gigacompass export --run runs/s2s/fdb-v3/gpt-live-1/demo)
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

<a name="run-output"></a>

### Case records and aggregation

Each run prints its directory under `runs/s2s/fdb-v3/<model>/<run-id>/`.

| Files | Contents |
| --- | --- |
| `run.json`, `config.json`, `samples.jsonl` | Start time, protocol, model and judge settings, full and selected input digests and selected rows |
| `observations.jsonl`, `transport.jsonl`, `audio/` | Calls, callbacks, transcripts, transport evidence and available response audio |
| `evidence/`, `judgments.jsonl`, `scores.jsonl` | Per-request checkpoints, argument judgments and case scores. Service failures also produce `errors.jsonl`. |
| `aggregation/` | `report.md`, `summary.json`, `metrics.csv`, `subsets.csv`, `exclusions.csv` |

[Local tools](../../../../gigacompass/benchmarks/fdb_tools.py) simulate 12 functions without executing transactions. The [judge](../../../../gigacompass/benchmarks/fdb_judge.py) compares tool names and counts first, pairing repeated names in occurrence order. A mismatch is a valid zero. Otherwise the live workflow requests one OpenAI judgment per call. Report the default `gpt-4o` and lower-cost judges separately.

The local scorer `fdb-pass-callback-v1` differs from the [upstream evaluator](https://github.com/DanielLin94144/Full-Duplex-Bench/blob/35c6a95dfb0070341b148498d590b589e0f0ce55/v3/evaluate_pass_rate.py). Upstream permits plausible dynamic values. Here each reference such as `$RESULT_0.products[0].product_id` identifies a previous matched tool response. A missing or inconsistent value fails. An exact match of all arguments after substitution passes. Other semantic differences use the judge verdict. The original verdict is retained. Local fixture values can differ from upstream. A judge failure stops collection and leaves the case ungraded.

Coverage is judged cases divided by selected cases. At full coverage, live `semantic_pass_at_1` equals passes divided by selected cases. Incomplete runs return exit code 1 and a null Pass@1. Simulations report `simulated_pass_at_1` only. Each subset uses its own denominator. Strict accuracy and tool F1 cover judged cases only.

Use `gigacompass aggregate --run <run-directory>` to rebuild the report offline from samples and checkpoints. Retain evidence and response audio. Replace `--run-id` with `--resume <run-id>` in the original invocation to reuse saved inference and judge results. A request interrupted after service acceptance but before checkpointing may incur a second charge on resume.

### Prepare one input

For the probe, put one UTF-8 JSON line in `one/records.jsonl` and supply the matching authorized WAV under that directory. This synthetic example illustrates the schema only.

```json
{"id":"one","media":[{"path":"one.wav"}],"fields":{"system_prompt":"Use tools when needed.","tools":[{"name":"clock","parameters":{"type":"object","properties":{}}}]},"target":{"expected_tool_calls":[{"function":"clock","args":{}}]}}
```

Add the trusted SHA-256 digest as `media[0].sha256` for verification. For the older trial command, include it on every record. Use unique IDs, relative paths and the original sample rates. Keep unusual reference arguments and review schema warnings. The [collector](../../../../gigacompass/collection.py) verifies the media and converts to mono PCM16. The [audio converter](../../../../gigacompass/audio.py) can resample for the selected provider. Log both original and sent formats.

## 5. Prompts

Pass each record's exact `fields.system_prompt` and `fields.tools`. The text in the example is illustrative. Keep `target.expected_tool_calls` on the evaluator side. Record prompt and schema revisions, including optional parameters. The release does not contain the complete per-session requests.

## 6. Inference settings

### Run once and replay locally

From the repository root with Python 3.10+, install the service dependencies only for a live probe. Set `DASHSCOPE_API_KEY` and `BAILIAN_WORKSPACE_ID` for the same Beijing workspace outside Git. The plan checks local readiness, including missing settings, without contacting the model.

```sh
python -m pip install -e ".[s2s]"
gigacompass prepare --benchmark fdb-v3 --source-dir one --revision pilot --sample-rate 16000
gigacompass plan --benchmark fdb-v3 --model qwen-audio-3.1-live --revision pilot --sample-rate 16000
```

[Qwen Live](../../../../gigacompass/qwen_live.py) requests `qwen-audio-3.1-live` with front end `qwen-audio-4.0-realtime-preview` and voice `yunshu`. The session streams 16 kHz mono PCM16 in 20 ms frames, appends 5 s of silence and receives 24 kHz PCM. The fixed tail can cut off late output. Distinct call IDs receive simulated acknowledgments. No tool is executed and the probe does not delegate. See [other profiles](../../../../docs/duplex-providers.md) for rate and service differences.

**Optional paid call.** Only run with authorized data and approved service access. Pick a new run name each time.

```sh
gigacompass evaluate --benchmark fdb-v3 --model qwen-audio-3.1-live --revision pilot --sample-rate 16000 --limit 1 --save pilot-one
```

An existing successful transport report can be replayed without credentials against the same cached ID, recording and schema.

```sh
gigacompass evaluate --benchmark fdb-v3 --predictions runs/pilot-one.json --revision pilot --sample-rate 16000 --limit 1 --offline
```

### Multi-record offline evaluation

For [batch replay](../../../../docs/trials.md), pair the manifest with UTF-8 JSONL predictions keyed by the identical ID. A no-call reply uses an empty `calls` array. Example for the schema above:

```json
{"id":"one","calls":[{"function":"clock","args":{},"call_id":"t1","elapsed_ms":210}]}
```

```sh
gigacompass trial fdb-v3 --data data/fdb-v3/records.jsonl --check-data
gigacompass trial fdb-v3 --data data/fdb-v3/records.jsonl --predictions predictions.jsonl --output report.json
gigacompass trial fdb-v3 --data data/fdb-v3/records.jsonl --predictions report.json --output rescored.json
```

For a trusted installed adapter, replace the prediction option with `--provider package:Adapter` implementing `generate(request)`. The adapter owns session state and returns final calls. The [collection walkthrough](../../../../README.md#run-fdb) handles model profiles, rehearsal and authorized service collection. Save model revision, decoding parameters, timeout, retry policy and callback timing with each run. Historical settings vary by model.

## 7. Scoring

| Output | Local rule |
| --- | --- |
| `strict_accuracy` | Fraction of valid cases whose unordered function-and-argument lists match exactly, counting repetitions. JSON key order is ignored. Different date strings remain different. |
| `tool_selection_f1` | Per case, twice the overlap of tool-name counts divided by the total predicted and expected calls. Average across valid cases. Two empty lists score 1. |
| `first_call_ms` | Mean of available first-call timestamps in milliseconds. Report `timed` alongside it. |
| `semantic_pass_at_1` | The run command produces judgments automatically. Trial replay takes the mean of imported boolean `semantic.passed` values. Every valid case needs a judgment with the same nonempty `judge`, `version` and `rubric`. Incomplete judgments leave the result blank. Mixed versions fail validation. |

An identical repeated call ID counts once. Reusing the same ID with a different payload is invalid. A wrong answer is a valid zero. Missing predictions and transport errors reduce coverage. The single-record probe never computes semantic Pass@1.

The [snapshot](../../../../results/s2s/snapshots/2027-01-01/benchmarks/fdb-v3.md) uses row 61 × 100, one of five equal groups in Agent / Tool Use. For [moss-live-1.1-2026-12-03](../../../../results/s2s/snapshots/2027-01-01/configurations/fdb-v3/moss-live.md), semantic matching passed 57/100 and strict matching passed 47/100. Only 57 enters the leaderboard. [seeduplex-1.2.6.1](../../../../results/s2s/snapshots/2027-01-01/configurations/fdb-v3/seeduplex.md) scored 64/100 for semantic matching and 55/100 for strict matching. The requested session version was `1.2.6.1`. The service did not echo its version.

## 8. Differences from upstream

The [upstream pipeline](https://github.com/DanielLin94144/Full-Duplex-Bench/tree/35c6a95dfb0070341b148498d590b589e0f0ce55/v3) includes LiveKit playback, mock backends, transcripts and latency analysis. Its [pass-rate evaluator](https://github.com/DanielLin94144/Full-Duplex-Bench/blob/35c6a95dfb0070341b148498d590b589e0f0ce55/v3/evaluate_pass_rate.py) can judge argument semantics. Local replay reconstructs callbacks from saved calls and imports external semantic judgments. It cannot recreate the upstream simulator, judge or real timing. Report live traces, strict replay and semantic scores separately.

## 9. Offline verification

Use Python 3.10+ at the repository root. Replace `gigacompass` with `python -m gigacompass` for a source checkout. Use fresh output paths.

```sh
gigacompass trial fdb-v3 --example --output demo.json
gigacompass trial fdb-v3 --example --predictions demo.json --output replay.json
```

Each command writes its report and returns **exit code 1 by design**. Run the two commands separately. The fixture contains 6 cases, 4 valid, 1 timeout and 1 missing prediction. Expect `strict_accuracy=0.5`, `tool_selection_f1=0.75`, `first_call_ms=120` on two timed cases and `semantic_pass_at_1=null`. These checks never enter the leaderboard. For offline probe tests run `python -m unittest discover -s tests -p test_live.py`.

## Diagnostic measures

**Estimated diagnostics for MOSS only.** Filler rate, interruption rate and completion latency use a timeline reconstructed from audio start events and Parakeet word timestamps. Of 100 recordings, 99 have a response. The ranked tool Pass@1 remains 57/100. Each diagnostic has its own denominator.

## Sample coverage and failure handling

Pass@1 uses first-attempt tool success over eligible recordings. Count wrong or missing calls on valid turns as failures. Quality, timing and latency are diagnostics.

Count a retry of the same item once per planned trial. A valid wrong answer stays in the denominator. Score refusals and silence under the benchmark rule. Distinguish transport errors, service filters and failed judgments from graded answers. Use documented exclusions only. A missing count does not establish zero or full coverage.

[Configuration matrix](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) · [Scoring protocols](../../../../results/s2s/snapshots/2027-01-01/protocols/README.md#sample-coverage-and-failure-handling)
