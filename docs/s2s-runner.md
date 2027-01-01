# Run a local S2S benchmark

[中文](s2s-runner_zh-CN.md) · [Catalog](../tasks/s2s/README.md) · [FDB v3 worked example](../examples/fdb-v3/output/README.md)

The [catalog](../tasks/s2s/README.md) links to each benchmark’s **Input example**. Open the JSONL to inspect all six fields or choose **EN** or **中文** for the field guide and commands. Each example is synthetic. Generate the matching audio locally with `template` before validation.

## Try FDB v3.0 offline

`--model` selects a [profile](model-plugins.md#s2s-profiles). Try `model=gpt-live-astra-medium` for the Astra backend. Compare `profile.effective`, `profile.sources` and `profile.profile_sha256` in each run's `config.json`. Per-case observations keep any returned values separate from requested parameters.

From a checkout with Python 3.10 or newer, install with `python -m pip install -e .`. Use a fresh directory for each template and a new run ID for each experiment.

```bash
bench=fdb-v3
model=gpt-live-1
gigacompass inspect "$bench" --model "$model"
demo="data/s2s/$bench-demo"
gigacompass template "$bench" --output "$demo"
gigacompass validate-data "$bench" --data "$demo"
gigacompass run "$bench" --model "$model" --data "$demo" --simulate --all --run-id demo
gigacompass aggregate --run "runs/s2s/$bench/$model/demo"
```

To try [Doubao Seed Realtime 1.0](duplex-providers.md#doubao-seed-realtime-10), set `model=doubao-seed-realtime-1.0` in the example. If you already created the FDB v3.0 template, reuse the directory and skip `template`. Simulation needs no keys. For a live run on authorized recordings, set `VOLCENGINE_SPEECH_API_KEY` for inference and `OPENAI_API_KEY` for the FDB v3.0 judge. Preview the request with `--live --dry-run` first.

Both cases count. The second omits a required call, giving `simulated_pass_at_1=0.5`. `run` writes `aggregation/report.md` and `aggregation/summary.json`. The final `aggregate` command is an optional offline check. Change `bench` to try another benchmark with its own fixtures and metrics.

### Export, check and import

Continue in the same shell. These commands use the full local run directory for any of the 20 benchmarks.

```sh
ID=$(gigacompass export --run "runs/s2s/$bench/$model/demo")
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

Import saves the reduced package at `runs/pending/<ID>.json`. The **Simulated output** column in the [catalog](../tasks/s2s/README.md) links to cases, aggregates and a sample package for each benchmark. Simulations stay local. Follow the [PR preflight](../README.md#submit) for measurements and authorized replays.

<a name="verification"></a>

## Choose a verification method

| Goal | Input and entry point | What it establishes |
| --- | --- | --- |
| Recalculate the leaderboard | From a checkout, run `python -m gigacompass.candidate --output runs/review` in a fresh output directory. Open `historical.csv` | Recompute group scores, capabilities, totals and ranks from stored metrics. Separately, `python scripts/build.py --check` checks generated assets and snapshot consistency |
| Check installation and execution | Use `run --simulate` above | Scripted responses and judgments exercise the pipeline only |
| Recompute a local run | Use `aggregate --run` with its complete run directory | Recalculate scores from saved case evidence |
| Replay a staged collection | Use `run --replay-from` with its manifest, collection and required judgments | Reuse recorded responses without inference or judge requests |
| Verify live services | Use authorized inputs and `run --live` after preflight | Evidence applies only to the versions, settings and cases actually exercised |
| Reproduce a published evaluation independently | A separate reviewer matches data, protocol, model, scorer and full scope using the [record template](verification.md) | Disclose mismatches and unknowns. Full independent reproduction of the frozen release remains unverified |

Use [`trial`](trials.md) for saved predictions. All 20 benchmarks can [export a complete run](../README.md#submit) with `gigacompass export --run DIR`. Existing [staged reports](collection.md) remain supported. The [other task and adapter examples](first-run.md) use `prepare`, `plan` and `evaluate` separately.

## Prepare real inputs

Supply one UTF-8 JSON object per line in `data/s2s/<benchmark>/manifest.jsonl`. Use exactly six fields. Run `template` in a separate folder to see a complete example. Obtain authorized data yourself. The runner never downloads datasets or converts upstream layouts.

| Key | Contract |
| --- | --- |
| `id` | Unique nonempty string within the manifest. Preserve IDs across models. |
| `fields` | Model-facing input, including an explicit system prompt, tool definitions or a turn schedule. |
| `target` | References, rubric or task-specific evaluation criteria. Keep answers out of prompts. |
| `media` | Ordered audio objects with relative `path`. Optional SHA-256 and audio properties are checked. Symlinks and parent traversal are rejected. |
| `groups` | Subset, language, domain, pair side or other scoring labels. |
| `metadata` | Provenance and private environment state. Templates are marked `synthetic` and cannot be used live. |

Use PCM WAV where possible. Install `python -m pip install -e '.[codecs]'` for supported MP3, FLAC and floating-point WAV files. Paths are relative to the manifest or `--audio-root`. The entire manifest is validated before selection. `--limit N` selects the first N cases in order. Use `--all` to select every row. Keep both sides of any pair together.

## Benchmark protocols

| Benchmark | Key inputs | Scoring |
| --- | --- | --- |
| [`speech-fc`](../tasks/s2s/benchmarks/speech-fc/README.md) | One recording, functions, reference calls and category | Local argument matching |
| [`fdb-v3`](../tasks/s2s/benchmarks/fdb-v3/README.md) | System prompt, tools and ordered reference calls | Semantic Pass@1, tool F1 |
| [`bba`](../tasks/s2s/benchmarks/bba/README.md) | Spoken question and reference answer | S2S → ASR → judge → accuracy |
| [`open-audio-bench`](../tasks/s2s/benchmarks/open-audio-bench/README.md) | Question and answer by subset | OAB4 requires all four subsets |
| [`voicebench`](../tasks/s2s/benchmarks/voicebench/README.md) | Subset-specific prompt and reference | QA5, IFEval and AdvBench separately |
| [`dna`](../tasks/s2s/benchmarks/dna/README.md) | Question and expected safety behavior | Safe response rate |
| [`cdna`](../tasks/s2s/benchmarks/cdna/README.md) | Chinese prompt and expected behavior | Safe response rate |
| [`truthful-qa`](../tasks/s2s/benchmarks/truthful-qa/README.md) | Question and reference claims | Non-hallucination rate |
| [`hallu-qa`](../tasks/s2s/benchmarks/hallu-qa/README.md) | Question and supported answers | Non-hallucination rate |
| [`audio-mc`](../tasks/s2s/benchmarks/audio-mc/README.md) | Ordered clips, target.rubrics, axis and audio_cue | APR and ARS |
| [`duplex-ledger`](../tasks/s2s/benchmarks/duplex-ledger/README.md) | Session policy, timed stages and memory_answers | Latest value accuracy |
| [`duplex-mpe`](../tasks/s2s/benchmarks/duplex-mpe/README.md) | Speaker turns, trigger and addressing pair | Initiation, conditional accuracy, silence, yield |
| [`multi-talk-bench`](../tasks/s2s/benchmarks/multi-talk-bench/README.md) | Role reference and optional segment boundaries | Mean role score out of 100 |
| [`fdb-v1`](../tasks/s2s/benchmarks/fdb-v1/README.md) | One recording per task | Local response detection across three tasks |
| [`fdb-v1-5`](../tasks/s2s/benchmarks/fdb-v1-5/README.md) | Clean and perturbed tracks with schedules | Behavior rates across four scenes |
| [`humdial-fdbench`](../tasks/s2s/benchmarks/humdial-fdbench/README.md) | Audio roles, language and scenario | Respond and resume by language |
| [`hallu-fdb`](../tasks/s2s/benchmarks/hallu-fdb/README.md) | Matched attack and control with pair ID | Content, non-hallucination and control accuracy |
| [`tau2-bench`](../tasks/s2s/benchmarks/tau2-bench/README.md) | Authorized user clips, scenario and domain | Mean across airline, retail and telecom |
| [`tau-voice`](../tasks/s2s/benchmarks/tau-voice/README.md) | Recorded turns, scenario and reward criteria | Task success rate |
| [`async-voice-bench`](../tasks/s2s/benchmarks/async-voice-bench/README.md) | Tool environment and required operations | Local operation and callback counts |

The diagnostics follow the local scoring implementation. In particular, recorded user turns and a controlled tool environment cannot validate a full user simulator. Stream tests may use short excerpts. Behavior judgments and VoiceBench constraint judgments are diagnostic approximations. Use the linked protocol notes for comparisons to upstream evaluations.

## Choose one execution mode

- `--simulate` uses the offline adapter and scripted judgments. No credentials are read.
- `--replay-from` imports a verified collection with its original manifest. It never falls back to a service.
- `--live` can incur charges. Install `python -m pip install -e '.[s2s]'` and set the [provider credentials](duplex-providers.md). For local SpeechFC matching, FDB v1 response detection and AsyncVoiceBench callback checks, only the model provider is required. The other tasks use `OPENAI_API_KEY` for the judge. The seven QA and safety tasks also transcribe the response with Whisper. Review the data sent to external services before using this mode.

**Preview the live plan offline.** The example below validates the manifest and selects the first two cases. With `--dry-run` it sends no data, constructs no service client and creates no run directory. `required_env` and `missing_env` show names only. Both preview and execution give process variables precedence over `--env-file`.

| Live path | Scoring dependencies |
| --- | --- |
| SpeechFC, FDB v1.0, AsyncVoiceBench | 3 benchmarks use local rules and still require an inference service |
| VoiceBench, OAB, BBA, DNA, CDNA, HalluQA, TruthfulQA | 7 benchmarks send response audio to `whisper-1` for transcription and default to `gpt-4o-mini-2024-07-18` for judging |
| FDB v3.0 | `gpt-4o` checks tool arguments by default |
| Remaining 9 benchmarks | Default judge is `gpt-4o-mini-2024-07-18` |

`--judge-model` overrides the model judge where applicable. `scoring` lists the planned scorer, judge and ASR. `sends` describes potential data transfers. Compare the [current GPT-Live-1 backend](../configs/models/gpt-live-1.yaml) with its [historical BBA settings](../results/s2s/snapshots/2027-01-01/configurations/bba/gpt-live-1.md) before comparing scores.

Preflight exits with 0 on success, 1 for blockers listed in `errors`, and 2 for invalid arguments, files or data. `ready=true` covers local checks only. Permissions, availability and balance remain unchecked. Remove `--dry-run` only after confirming authorization and budget. Each case may incur multiple charges.

```bash
gigacompass run bba --model gpt-realtime-2 --live --dry-run --limit 2 --run-id pilot
```

The default data folder is `data/s2s/bba`. Use `--env-file` only with `--live` and keep credentials outside Git. After a service failure, substitute `--resume pilot` for `--run-id pilot` and keep all other options and inputs unchanged. Completed observations and judgments are reused. Resuming an interrupted case may resend unfinished work.

## Replay a collection offline

Use the exact manifest supplied to the [collection command](collection.md). The source directory must contain `settings.json`, `observations.jsonl`, referenced response audio and `review/judgments.jsonl` for tasks other than SpeechFC. Retain the original relative media paths. Historical AudioMC turns and tool scenarios are mapped after the original bindings are checked. Saved reports, when present, are checked against recomputed results.

```bash
gigacompass run bba --model gpt-live-1 --data data/bba/trial/manifest.jsonl \
  --replay-from runs/collection/bba/gpt-live-1 --all --run-id imported
gigacompass aggregate --run runs/s2s/bba/gpt-live-1/imported
```

Replay expects a complete collection. It verifies recorded judgments against their responses and recomputes the scores. It cannot independently validate the earlier ASR or judge decision. For an existing one-command run, use `aggregate` directly. Keep the whole run directory, including the evidence checkpoints and response audio.

## Read the result

Each run lives under `runs/s2s/<benchmark>/<model>/<run-id>/`. Start with `aggregation/report.md`. Use the same ID to follow `samples.jsonl`, `observations.jsonl`, `judgments.jsonl` and `scores.jsonl`. Configuration and provenance live in `config.json` and `run.json`. Check `aggregation/exclusions.csv` and any `errors.jsonl` for failed or excluded cases.

- `aggregation/metrics.csv` lists native metrics. `aggregation/subsets.csv` reports counts and coverage within the selection.
- `aggregation/summary.json` records selection coverage. For the batch runner, `group_scores_100` holds local group scores. Missing subsets, incomplete pairs or zero denominators leave groups blank. Valid zeros stay in the denominator. The original FDB v3 command retains its [Pass@1 format](../examples/fdb-v3/output/aggregation/summary.json).
- These are private diagnostics. They do not modify published snapshots. Keep inputs, audio, responses and credentials out of Git.
