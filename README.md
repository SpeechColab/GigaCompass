<div align="center">

# GigaCompass

[Framework v1.0.0](CHANGELOG.md) · [S2S snapshot](results/s2s/snapshots/2027-01-01/README.md)

**A Unified Evaluation Suite for Audio Intelligence**

### [🏆 Open the interactive S2S leaderboard ↗](https://speechcolab.github.io/GigaCompass/)

📊&nbsp;**[S2S Results](results/s2s/README.md)**　｜　📖&nbsp;**[Documentation](docs/README.md)**

🚀&nbsp;[Quickstart](#catalog) · 🗂️&nbsp;[S2S Benchmarks](tasks/s2s/README.md) · 🔌&nbsp;[Model&nbsp;Setup](#services) · 🧭&nbsp;[Repository&nbsp;Map](#layout) · 🤝&nbsp;[Contribute](CONTRIBUTING.md)

🌐 **English** | [简体中文](README_zh-CN.md)

</div>

GigaCompass is a community framework for evaluating models across audio tasks. **Our first open-source release includes the speech-to-speech (S2S) evaluation tools and leaderboard.**

We plan to publish separate leaderboards for speech recognition, speech synthesis, audio captioning, and audio understanding. Each task will have its own benchmarks, scoring rules, and rankings. [See task support](#task-status)

## GigaCompass S2S Leaderboard · 2027-01-01

**20 benchmarks · 10 model profiles · 22 scoring groups.** VoiceBench contributes three groups. Each profile has all 41 required inputs, for a total of 410.

| Model | Rank | Overall | Intelligence<br>(25%) | Instruction Following<br>(20%) | Agent / Tool Use<br>(25%) | Full Duplex<br>(20%) | Safety & Trustworthiness<br>(10%) | Core inputs |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| qwen-audio-3.1-realtime-plus | 1 | **72.79** | 85.68 | 55.61 | 71.50 | 73.57 | 76.64 | 41/41 |
| gpt-live-1.2 (astra, high) | 2 | **72.12** | 89.47 | 55.62 | 63.86 | 71.76 | 83.06 | 41/41 |
| gpt-realtime-2 (high) | 3 | **71.40** | 90.13 | 58.86 | 58.40 | 72.08 | 80.83 | 41/41 |
| gpt-live-1 (astra, medium) | 4 | **70.71** | 87.93 | 50.58 | 67.96 | 67.48 | 81.23 | 41/41 |
| qwen-audio-3.1-realtime-flash | 5 | **70.64** | 78.75 | 57.27 | 70.78 | 73.14 | 71.70 | 41/41 |
| gpt-live-1 (sol, low) | 6 | **68.77** | 86.61 | 48.56 | 65.64 | 64.62 | 80.67 | 41/41 |
| qwen-audio-3.1-live | 7 | **67.86** | 82.24 | 49.61 | 64.43 | 69.18 | 74.31 | 41/41 |
| moss-live-1.1-2026-12-03 | 8 | **67.36** | 86.16 | 44.64 | 62.24 | 69.32 | 74.62 | 41/41 |
| seeduplex-1.2.6.1 | 9 | **65.93** | 88.47 | 49.18 | 50.27 | 71.87 | 70.29 | 41/41 |
| doubao-seed-realtime-1.0 (1.3.0.0) | 10 | **63.76** | 85.86 | 45.29 | 45.20 | 72.55 | 74.21 | 41/41 |

**Profile names**　[Display names and Runner IDs](results/s2s/snapshots/2027-01-01/README.md#profile-names) distinguish the three GPT Live profiles by speech model, backend and effort. All 22 ranked groups for `gpt-realtime-2` use high reasoning effort.

**Reading the leaderboard**　Scores describe the data, model versions and protocols recorded for this release. All ten ranked profiles have runner configurations. Offline checks cover 20 benchmarks × 10 profiles (200 combinations). They do not establish live access or reproduce historical scores. The examples below illustrate how to use the framework.

The 2,030 metric cells contain 410 scoring inputs and 1,616 reported diagnostics. All 61 measured zeros are retained. Four missing timing values remain blank.

[Settings and coverage for all 220 scores](results/s2s/snapshots/2027-01-01/configuration-matrix.csv) · [All 22 benchmark scores and scoring rules](results/s2s/snapshots/2027-01-01/README.md) · [Preview](results/s2s/snapshots/2027-01-01/leaderboard.png) · [Original metrics](results/s2s/snapshots/2027-01-01/metrics.csv)

**Comparability**　[Scoring protocols](results/s2s/snapshots/2027-01-01/protocols/README.md) document AdvBench denominators and the FDB v1.0 startup rule. All ten [BBA](tasks/s2s/benchmarks/bba/README.md) configurations use S2S. Whisper large-v3 (ASR) transcribes each spoken answer before the judge compares it with the reference. Four GPT-Realtime-2 timing diagnostics on FDB v1.5 remain unavailable. See [collection and judgment differences](results/s2s/snapshots/2027-01-01/README.md#comparing-profiles) for MultiTalkBench and HalluFDB.

All 410 inputs are available for recalculation. The [configuration matrix](results/s2s/snapshots/2027-01-01/configuration-matrix.csv) has [33 columns](results/s2s/records/README.md#configuration-matrix) and 220 rows, one per scoring group and model profile. **Core inputs** count available metrics. **Sample coverage** divides scored samples by planned samples in the ranked scope. Diagnostic subsets are listed separately and can overlap. Compare [response modes, protocols and denominators](results/s2s/snapshots/2027-01-01/protocols/README.md#sample-coverage-and-failure-handling) before comparing models. Simulated examples do not contribute.

The [203 metric rows](results/s2s/snapshots/2027-01-01/metrics.csv) include 41 scoring inputs and 162 diagnostics per profile. [Counts, exclusions and estimates](results/s2s/snapshots/2027-01-01/protocols/README.md) are available by metric.

**Model settings**　Open a [scored group](results/s2s/README.md) and choose **View config** or a metric value to see subset counts, inference settings and scoring. Unknown settings stay unset. For example, [seeduplex-1.2.6.1 scored 64 on FDB v3.0](results/s2s/snapshots/2027-01-01/configurations/fdb-v3/seeduplex.md). The requested session version was `1.2.6.1`. The service did not echo its version. Strict matching gave 55/100. See the [configuration guide](results/s2s/records/README.md).

You can [add a benchmark](#new-benchmark), [connect a model](#new-model) or [submit results](#submit). Model and provider names identify the systems evaluated. Their inclusion does not imply endorsement.

## What can I run today?

**First visit**　[Install](#catalog) → [try two offline cases](#prepare) → [check live requirements](#run-fdb). To review the rankings, go straight to [current scoring rules](results/s2s/snapshots/2027-01-01/README.md#how-the-scores-were-calculated). If you already have results, [choose a verification method](docs/s2s-runner.md#verification).

| Goal | Entry point | Status |
| --- | --- | --- |
| Compare models | [Results and data](results/s2s/README.md) · [Scoring rules](results/s2s/snapshots/2027-01-01/README.md#how-the-scores-were-calculated) | 10 model profiles, 5 capabilities, 22 scored groups |
| Find benchmarks and models | [Install and inspect](#catalog) · [S2S catalog](tasks/s2s/README.md) | Browse tasks, sources, models and providers |
| Prepare data | [Prepare data](#prepare) · [JSONL examples by benchmark](tasks/s2s/README.md) | Supply local audio and a prepared manifest under `data/` |
| Run and score a model | [Run 20 benchmarks](docs/s2s-runner.md) · [FDB v3.0 walkthrough](#run-fdb) · [Provider interface](#services) | Simulate, replay and aggregate 20 S2S benchmarks. Live verification varies by model and protocol |
| Recompute results | [Saved predictions](docs/trials.md) · [Snapshot review](docs/review.md) | Recalculate ranks from saved metrics or replay your own per-case evidence |
| **Connect a new model** | [Register a model or provider](#new-model) | Add one profile file for a supported service or implement a new provider |
| **Add a benchmark** | [Create and test a template](#new-benchmark) | Registration enables discovery. One-command use also requires execution and scoring support |
| **Submit your own results** | [Export and check a package](#submit) · [Contributing](CONTRIBUTING.md) | Export any of the 20 S2S runs, check and import offline, then prepare a measured result PR |
| Verify a full reproduction | [Verification guide](docs/verification.md) · [Release checklist](docs/release.md) | Current scores are complete. Full live runs and independent reproductions still need verification |

## Explore the results

[Explore the leaderboard online](https://speechcolab.github.io/GigaCompass/) or download [the offline leaderboard](site/index.html) and open it in a browser. Explore **Overall Ranking → Capability Rankings → Leaderboard Details → Test Coverage**. Select a total or capability score to choose a scored group, or select a benchmark score or metric to open its model configuration directly. The page includes subset counts and judge settings where available. Filtering preserves published ranks. Export tables as CSV or JSON, or save an individual configuration as JSON. No server or API key is required.

Use `list models --task s2s --details` to match a profile to the service model and provider. The profile ID or its alias selects the current runner settings. For a published score, use the matrix and the linked configuration. See [profile IDs and aliases](docs/providers.md#profile-ids-and-aliases).

<a name="catalog"></a>

## Install and inspect

Run these commands from the repository root with Python 3.10+ and Bash. This walkthrough uses **FDB v3.0** (`fdb-v3`) throughout. The default path requires no model credentials or external evaluation framework.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
gigacompass list tasks
gigacompass list benchmarks --task s2s
gigacompass list providers --task s2s
gigacompass list models --task s2s --details
gigacompass inspect fdb-v3 --task s2s --model gpt-live-1
```

`runner` and `live_defaults` describe the current implementation. In `historical`, `unknown` marks an undocumented value and `unverified` indicates no independent reproduction on record. Use `--legacy` for the original catalog JSON. `list results` lists registry entries only. See the [published scores](results/s2s/README.md) for the leaderboard. Find local imports in `runs/pending/`.

<a name="prepare"></a>

## Prepare data

Use the [six-field JSONL example](examples/fdb-v3/manifest.jsonl) and [FDB v3 input contract](tasks/s2s/benchmarks/fdb-v3/README.md#standard-input). Obtain authorized recordings separately and supply one UTF-8 JSON object per case. The runner accepts prepared input directly. It requires no other evaluation framework and performs no dataset download or upstream format conversion.

Start with two silent fixtures. These commands stay offline and need no credentials. Use a new directory for the template.

```sh
gigacompass template fdb-v3 --output data/s2s/fdb-v3-demo
gigacompass validate-data fdb-v3 --data data/s2s/fdb-v3-demo
gigacompass run fdb-v3 --model gpt-live-1 --data data/s2s/fdb-v3-demo \
  --simulate --all --run-id demo
```

Expect full coverage, one match and one missing tool call. The simulation reports `simulated_pass_at_1=0.5` and `semantic_pass_at_1=null`. These are workflow checks only.

`run` includes aggregation. Open `runs/s2s/fdb-v3/gpt-live-1/demo/aggregation/report.md`. To recompute it, use `gigacompass aggregate --run runs/s2s/fdb-v3/gpt-live-1/demo`. Reuse the template and change `--run-id` for subsequent runs.

[See both cases and their scores](examples/fdb-v3/output/README.md) · [Example report](examples/fdb-v3/output/aggregation/report.md) · [Subset scores](examples/fdb-v3/output/aggregation/subsets.csv)

<a name="run-fdb"></a>

## Run and score FDB v3.0

1. Follow the [dataset and protocol guide](tasks/s2s/benchmarks/fdb-v3/README.md). Supply `data/s2s/fdb-v3/manifest.jsonl` and the audio referenced by its relative paths. Use `--data` for another file or directory.
2. Install `python -m pip install -e ".[s2s,codecs]"`. To configure once, run `(umask 077 && cp -n .env.example .env)` if needed and set `OPENAI_API_KEY` in that local file using an editor. Omit `--env-file .env` if the variable is already exported. Keep credentials private.
3. Check your own data offline first. `--dry-run` makes no requests, creates no run directory and cannot verify account credit. Templates are for simulation only.

```sh
gigacompass run fdb-v3 --model gpt-live-1 --limit 2 --live --dry-run \
  --env-file .env --judge-model gpt-4o-mini-2024-07-18 --run-id pilot
```

Check `ready`, `missing_env`, `sends` and the scoring settings. Remove `--dry-run` only after confirming authorization and budget. **The command below makes billable requests** and can send two recordings, instructions, tool definitions and reference and predicted arguments for judging.

```sh
gigacompass run fdb-v3 --model gpt-live-1 --limit 2 --live \
  --env-file .env --judge-model gpt-4o-mini-2024-07-18 --run-id pilot
```

The runner validates the full manifest, then handles inference, local tool callbacks, judging and aggregation. Missing, extra or repeated tools fail the multiplicity check. Each matched call gets an argument check. The default judge is `gpt-4o`. This example selects a smaller judge. Replace `--limit 2` with `--all` for the complete manifest. Pick a new run ID or omit it to generate one.

Open `runs/s2s/fdb-v3/gpt-live-1/pilot/aggregation/report.md`. A service failure stops the run. Replace `--run-id pilot` with `--resume pilot` in the same command to reuse completed requests. Remaining steps may incur charges. To recompute locally with no credentials or audio upload, run

```sh
gigacompass aggregate --run runs/s2s/fdb-v3/gpt-live-1/pilot
```

[Case artifacts, coverage and scoring](tasks/s2s/benchmarks/fdb-v3/README.md#run-output) · Local runs leave the published leaderboard unchanged.

<details>
<summary>Optional compatibility path for staged collection and grading</summary>

Generate a local fixture and stage one recording. Stay in the same shell for the remaining commands. Choose a new revision and new output paths when repeating a run.

```sh
python -m gigacompass.collection fixture fdb-v3 runs/fdb-input
python -m gigacompass.staging fdb-v3 --revision demo-v1 \
  --source demo runs/fdb-input/manifest.jsonl runs/fdb-input --per-source-limit 1
MANIFEST=data/fdb-v3/demo-v1/trial/manifest.jsonl
gigacompass trial fdb-v3 --check-data --data "$MANIFEST"
```

Expect `count=1` and `files=1`. Each `--source` takes a split name, a JSONL manifest and an audio root. Staging records the source, selection and file hashes. For real data, read the [upstream instructions](https://github.com/DanielLin94144/Full-Duplex-Bench/tree/main/v3) and download the [dataset](https://drive.google.com/file/d/1SO_4MTazWQ_jvCx0dtmpQ-t40bdd07yz/view?usp=sharing) separately. Follow the [record schema](tasks/s2s/benchmarks/fdb-v3/README.md#prepare-one-input) for audio paths, system prompts, tool definitions and reference calls.

`--rehearse` exercises the selected model's execution path with local replies. To rescore a saved run, repeat only `grade` with a new output path.

```sh
python -m gigacompass.collection run fdb-v3 --model qwen-audio-3.1-live \
  --rehearse --data "$MANIFEST" --limit 1 --run runs/fdb-demo
python -m gigacompass.collection grade --data "$MANIFEST" \
  --run runs/fdb-demo --output runs/fdb-report.json
```

| Artifact | What to check |
| --- | --- |
| `runs/fdb-demo/settings.json` | Model, revision, selection digest and `simulated=true` |
| `runs/fdb-demo/observations.jsonl` | Individual responses, tool calls and errors |
| `runs/fdb-report.json` | One valid case, zero errors. The reference requires two calls and the local reply makes one. Expect strict accuracy 0 and tool-selection F1 about 0.667 |

Strict matching checks function names, arguments and multiplicity. Without separate semantic judgments, `semantic_pass_at_1` is `null`. The fixture checks the workflow and cannot establish leaderboard Pass@1.

</details>

<a name="services"></a>

## Model service interface

`--model` selects a [model manifest](configs/models/) with a revision, capabilities and a [provider](configs/providers/). The provider handles transport, audio and tool-call normalization. Only the evaluator reads the references. See the [adapter guide](docs/providers.md), [rates and credentials](docs/duplex-providers.md) and [session protocols](docs/execution.md).

For [Doubao Seed Realtime 1.0](configs/models/doubao-seed-realtime-1.0.yaml), use `--model doubao-seed-realtime-1.0` in the [offline example](docs/s2s-runner.md). Live inference uses `VOLCENGINE_SPEECH_API_KEY`. FDB v3.0 also uses `OPENAI_API_KEY` for semantic judging. See [Doubao session settings](docs/duplex-providers.md#doubao-seed-realtime-10).

| Goal | Entry point | Data and cost |
| --- | --- | --- |
| [Preview a run](#run-fdb) | Add `--dry-run` to `gigacompass run` | Check the selected data, dependencies, credential names and potential transfers offline |
| Plan a diagnostic | `gigacompass plan` | Inspect the adapter and cache for the `prepare` and `evaluate` path |
| [End-to-end runs](docs/s2s-runner.md) | `gigacompass run <benchmark>` | `--simulate` and `--replay-from` work offline. Only `--live` can charge for inference, transcription or judging |
| Rehearse or collect | `python -m gigacompass.collection run` | `--rehearse` stays local. `--live` sends inputs and can incur charges |
| Run a custom model or replay | `gigacompass trial fdb-v3` | `--model` or `--provider` runs an adapter. `--predictions` reads saved predictions offline |
| Check a single connection | [`gigacompass evaluate`](tasks/s2s/benchmarks/fdb-v3/README.md#run-once-and-replay-locally) | Uses a separate `prepare` cache and `--limit 1`. Selecting a live service sends a request |

<details>
<summary><strong>Optional · Run one authorized recording with Bailian QwenAudio 3.1 Live (billable)</strong></summary>

The [FDB v3.0 evaluation set](tasks/s2s/benchmarks/fdb-v3/README.md#multi-record-offline-evaluation) contains 100 recordings with 12 shared tool definitions. Preserve the order, prompts, tools and all reference calls. Record the `sha256` for each audio file. The pilot selects one record.

Place your own `records.jsonl` and recordings under `data/raw/fdb-v3/` with relative audio paths. Set `DASHSCOPE_API_KEY` and `BAILIAN_WORKSPACE_ID` in the process environment for the same Beijing workspace. See [variable names](.env.example). The CLI does not load `.env` automatically. The following commands only prepare data and check configuration.

```sh
python -m pip install -e ".[s2s]"
python -m gigacompass.staging fdb-v3 --revision pilot-v1 \
  --source pilot data/raw/fdb-v3/records.jsonl data/raw/fdb-v3 --per-source-limit 1
LIVE_DATA=data/fdb-v3/pilot-v1/trial/manifest.jsonl
gigacompass trial fdb-v3 --check-data --data "$LIVE_DATA"
gigacompass plan --benchmark fdb-v3 --model qwen-audio-3.1-live --revision pilot-v1
```

Inspect `missing`, `errors` and `collection`. The top-level `cache_present` refers to the single-record diagnostic cache. Batch collection reads the verified `$LIVE_DATA`. The adapter requests `qwen-audio-3.1-live` with `qwen-audio-4.0-realtime-preview` as its session front end. Tool calls receive simulated acknowledgments without executing external actions.

**Check permissions and budget before running the next block.** Only the first command contacts the service. It sends the selected audio, instructions and tool definitions. Generated fixtures are blocked in live mode.

```sh
python -m gigacompass.collection run fdb-v3 --model qwen-audio-3.1-live \
  --live --data "$LIVE_DATA" --limit 1 --run runs/fdb-live
python -m gigacompass.collection grade --data "$LIVE_DATA" \
  --run runs/fdb-live --output runs/fdb-live-report.json
```

**Scale up**　After checking one recording, stage a new revision without `--per-source-limit 1` to import all records. Update `LIVE_DATA`, repeat `--check-data` and set `--limit` to the number to run, up to the validated count. Use the same manifest and a fresh run directory for collection and grading. Choose a new report path.

</details>

## Extend and contribute

Choose the section you need. The first two examples create files in your checkout, so try them on a separate branch. To share a measurement, skip to [result packaging](#submit).

<a name="new-model"></a>

### Connect a new model

[gpt-live-1.2 (astra, high)](configs/models/gpt-live-1.2-astra-high.yaml) uses the speech model `gpt-live-1.2` with Responses delegation to `gpt-6.3-astra`. Select it with `--model gpt-live-1.2-astra-high`.

**Try two profiles on the same speech model.** The `--model` argument selects a profile ID. [GPT Live](configs/models/gpt-live-1.yaml) and [GPT Live · Astra medium](configs/models/gpt-live-astra-medium.yaml) both use `gpt-live-1`. The former requests `gpt-6.1-sol` with low effort, the latter `gpt-6-astra` with medium effort. These are current runner settings. Historical settings remain in the corresponding snapshot.

Use a fresh data directory and run ID. This example is offline and needs no credentials.

```bash
gigacompass validate model gpt-live-astra-medium
gigacompass inspect fdb-v3 --model gpt-live-astra-medium
gigacompass template fdb-v3 --output data/s2s/profile-demo
for profile in gpt-live-1 gpt-live-astra-medium
do
  gigacompass run fdb-v3 --model "$profile" --data data/s2s/profile-demo \
    --simulate --all --run-id compare
  gigacompass aggregate --run "runs/s2s/fdb-v3/$profile/compare"
done
```

Inspect each directory's `config.json` and `aggregation/report.md` for the effective parameters and profile digest. Both simulations use the same scripted cases. Their scores measure the fixture.

**Add your own configuration.** Copy the [Astra file](configs/models/gpt-live-astra-medium.yaml) to `configs/models/<new-id>.yaml` in your project, change `id` to match the filename, and edit the display name and parameters. Repeat the commands with your ID. [Profile fields and compatibility](docs/model-plugins.md#s2s-profiles) explain what each provider accepts. You can do this with an installed wheel.

**Add a service protocol.** Create a provider template at the repository root.

```sh
gigacompass create provider my-audio
cp configs/providers/my-audio/model.example.yaml configs/models/my-audio.yaml
gigacompass validate provider my-audio
gigacompass validate model my-audio
python -m unittest discover -s configs/providers/my-audio/tests
```

The template returns fixed text to test discovery and imports. Follow the [FDB v3.0 adapter guide](docs/providers.md#custom-fdb) to implement `generate(request)` and update both manifests, capabilities and tests. A new transport also needs a compatible S2S adapter and offline tests. Additional profiles on a supported transport are discovered automatically.

<a name="new-benchmark"></a>

### Add a benchmark

```sh
gigacompass create benchmark my-bench --task s2s
gigacompass validate benchmark my-bench --task s2s
gigacompass list benchmarks --task s2s
python -m unittest discover -s tasks/s2s/benchmarks/my-bench/tests
```

The generated `tasks/s2s/benchmarks/my-bench/` directory contains a manifest, README, fixture, expected output and offline test. It starts with exact text matching. Document access and licensing, data revision, sampling, preprocessing, prompts, inference settings, denominators and deviations from the upstream protocol. Follow the [extension guide](docs/extensions.md) for new execution or scoring logic. Registration leaves published rankings unchanged.

Use `gigacompass run` for the 20 built-in S2S benchmarks. A [benchmark-local runner](docs/extensions.md#supply-a-task-specific-runner) uses `gigacompass evaluate` with `--trust-runner` after code review. Registration alone does not enable one-command execution or `export --run` for local runners.

<a name="submit"></a>

### Submit your own results

All **20 S2S benchmarks** use the same commands. Open **Simulated output** in the [catalog](tasks/s2s/README.md) to follow a case from model response to judgment, score, aggregation and reduced package. For instance, [VoiceBench](examples/voicebench/output/README.md) produces three group scores. [MultiTalkBench](examples/multi-talk-bench/output/README.md) retains a valid zero.

Continue from the [offline example](#catalog) or substitute your benchmark, model and run ID. Point `--run` at the complete local directory. Export reads the configuration, selected inputs and inference and judge checkpoints, recomputes each score, then checks the saved summary. A standalone `summary.json` or the display example lacks the required checkpoints.

```sh
ID=$(gigacompass export --run runs/s2s/fdb-v3/gpt-live-1/demo)
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

To try the package steps without generating audio, run `gigacompass check examples/voicebench/output/package.json` and `gigacompass import examples/voicebench/output/package.json`. The published demo folders omit audio and checkpoints. Use a complete local run for `export --run`.

Export writes `runs/exports/<ID>.json`. Import verifies it again and copies it to `runs/pending/<ID>.json`. Expect `simulated_pass_at_1=0.5` and `semantic_pass_at_1=null` for the two FDB v3.0 cases. The VoiceBench demo has seven cases and three group scores (92, 80 and 100 for QA, instruction following and refusal respectively). **Stop here for simulation.** Import stays local and leaves the leaderboard unchanged.

For an authorized measurement or replay of recorded measurements, repeat the commands with your directory to get its ID. On a clean contribution branch run `gigacompass check "runs/exports/$ID.json" --for-pr`, then `gigacompass prepare-pr "$ID"`. This writes only `submissions/s2s/<ID>.json` locally. [Review the disclosure and submit just that file](docs/review.md) using the [PR template](.github/PULL_REQUEST_TEMPLATE.md). The PR checks reject simulations.

<details>
<summary>Compatibility with staged reports</summary>

Existing pipelines can still use [staged collection and grading](docs/collection.md) or [a trial report from saved predictions](docs/providers.md#saved-predictions). This example uses the staged rehearsal above. For a measurement supply the matching report, settings, model ID and mode.

```sh
python -m gigacompass.submissions export runs/fdb-report.json \
  --model qwen-audio-3.1-live --config runs/fdb-demo/settings.json \
  --mode native --output runs/fdb-package.json
python -m gigacompass.submissions check runs/fdb-package.json
python -m gigacompass.submissions import runs/fdb-package.json
```

</details>

## Rebuild the leaderboard

To regenerate benchmark pages and restore the dashboard from the frozen January 1 snapshot, use Python 3.10 or later from the repository root. The builder uses only the standard library. Run the full test suite in a clean checkout without the tutorial scaffolds.

```sh
python3 scripts/build.py
python3 scripts/build.py --check
python3 -m unittest discover -s tests
```

The [VoiceBench guide](docs/voicebench.md) walks through QA-5 and the [SpeechFCEval guide](docs/speech-fc.md) reconstructs a reported accuracy. These checks work offline. Fresh inference requires the original data, a model endpoint or weights, and the appropriate scorer.

<a name="task-status"></a>

## Task support

| Task | Status | Scope |
| --- | --- | --- |
| [Speech-to-Speech (S2S)](tasks/s2s/README.md) | Leaderboard published | Intelligence, instruction following, agent and tool use, full duplex, safety and trustworthiness |
| [Automatic Speech Recognition](tasks/asr/README.md) | Offline fixture | Speech transcription |
| [Text only](tasks/text/task.yaml) | Offline fixture | Text input and scoring contract |
| [Text-to-Speech](tasks/tts/README.md) | Planned | Speech synthesis |
| [Audio Captioning](tasks/audio-captioning/README.md) | Planned | Natural-language descriptions of sounds |
| [Audio Understanding](tasks/audio-understanding/README.md) | Planned | Reasoning about speech and non-speech audio |

<a name="layout"></a>

## Repository map

| Path | Purpose |
| --- | --- |
| [pyproject.toml](pyproject.toml) · [.env.example](.env.example) · [.gitignore](.gitignore) | Install options, CLI entry point, environment variable names and local file exclusions |
| [tasks/](tasks/) · [tasks/s2s/benchmarks/](tasks/s2s/benchmarks/) | Task definitions, individual benchmark guides, data sources and protocols |
| [configs/models/](configs/models/) · [configs/providers/](configs/providers/) | Model IDs, revisions, provider entry points, capabilities and credential names |
| [gigacompass/](gigacompass/) · [benchmarks/](gigacompass/benchmarks/) | CLI, staging, model invocation, sessions, scoring and aggregation |
| `data/` · `runs/` | Local inputs, caches and run artifacts. Created on demand and ignored by Git |
| [examples/](examples/) · [tests/](tests/) | Fixtures, external plugin examples and automated tests |
| `submissions/s2s/` | Create for a result PR. Store reviewed reduced packages here, separate from local `runs/pending/` |
| [results/s2s/snapshots/2027-01-01/](results/s2s/snapshots/2027-01-01/) | Current five-capability release, full-precision CSVs, model configurations and checksums |
| [tasks/s2s/benchmarks.json](tasks/s2s/benchmarks.json) · [scoring.json](results/s2s/snapshots/2027-01-01/scoring.json) | Built-in catalog and scoring rules for 22 groups |
| [records/](results/s2s/records/README.md) · [selections.json](results/s2s/snapshots/2027-01-01/selections.json) | Public model settings, protocols, metric rows and configuration versions for each score |
| [results/s2s/](results/s2s/) | [Published results](results/s2s/README.md). Scores, sample coverage and evaluation protocols |
| [site/](site/) · [web/](web/) · [scripts/](scripts/) | Offline leaderboard, page templates, build and verification commands |
| [Pages](.github/workflows/pages.yml) · [CHANGELOG.md](CHANGELOG.md) · [LICENSE](LICENSE) | Leaderboard deployment, release history and code license. Each dataset has its own terms |
| [docs/](docs/) · [CONTRIBUTING.md](CONTRIBUTING.md) | User guides, protocols, independent verification and contribution workflow |

## Roadmap

1. **Audio evaluation suite.** Curate public benchmarks, document protocol differences, and release results by task. S2S is the first task.
2. **Shared evaluation framework.** Verify live adapters, session timing, scorer equivalence and independent reproduction across the catalog.
3. **Evaluation research.** Extend capability definitions, develop new benchmarks, and study evaluation methods.

The [release checklist](docs/release.md) tracks the evidence and decisions needed for publication.

## Credits and data access

[OpenCompass](https://github.com/open-compass/opencompass) inspired the separation of benchmark discovery, scoring configuration, and reporting. Its [academic leaderboard example](https://github.com/open-compass/opencompass/blob/main/examples/eval_academic_leaderboard_REALTIME.py) illustrates explicit metric selection.

Credit belongs to the original benchmark authors. Follow the [catalog](tasks/s2s/README.md) for upstream releases and access requirements. The repository provides evaluation code, test fixtures and aggregate results. Keep benchmark recordings, individual conversations, model weights and credentials local.
