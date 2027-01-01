# GigaCompass Overall · S2S · 2027-01-01

**S2S release** · 10 model profiles · 22 scored benchmark groups · 41 required metrics per profile

[Leaderboard preview](leaderboard.png) · [Offline dashboard](index.html) · [Scores and ranks](overall.csv) · [Scoring data](metrics.csv) · [Configurations](configuration-matrix.csv)

Open [index.html](index.html) offline in a browser. Navigate from **Overall Ranking** to **Capability Rankings**, **Leaderboard Details** and **Test Coverage**. Select a total or capability score to explore its groups. Select a benchmark score or metric to open the corresponding model settings and subset coverage. Coverage counts required metrics, while subset counts refer to samples. Use **Export** to save tables as CSV or JSON. Each configuration is also available as JSON inside the page.

## Overall ranking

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

**410/410 core inputs** support score reconstruction. All 220 scores report planned, collected and scored counts for the ranked scope. See the [matrix](configuration-matrix.csv) and [denominator rules](protocols/README.md#sample-coverage-and-failure-handling). Availability of group scores does not establish complete sample coverage or independent reproduction.

[Scoring protocols and denominators](protocols/README.md) · [Methodology](../../../../docs/methodology.md)

## How the scores were calculated

1. Select the 41 `Main Value` rows in [metrics.csv](metrics.csv). Leave 0–100 inputs as recorded and multiply 0–1 inputs by 100. For lower-is-better inputs, subtract the scaled value from 100.
2. Average all required inputs for each capability and benchmark pair. A missing required input leaves the group score blank.
3. Give each group in a capability equal weight. The five capabilities contain 3, 3, 5, 5 and 6 groups respectively. A capability needs all its groups.
4. Overall weights are **25% Intelligence**, **20% Instruction Following**, **25% Agent / Tool Use**, **20% Full Duplex** and **10% Safety & Trustworthiness**. Only complete results enter each ranking. Calculations use full precision except for the Doubao HumDial group described below. The tables show two decimals. A measured zero counts. A dash or an empty CSV value indicates a missing result.

### Profile names

[Release metadata](release.json) maps stable Runner IDs to this edition’s display names.

| Display name | Runner `--model` |
| :--- | :--- |
| qwen-audio-3.1-realtime-plus | `qwen-audio-3.1-realtime-plus` |
| gpt-live-1.2 (astra, high) | `gpt-live-1.2-astra-high` |
| gpt-realtime-2 (high) | `gpt-realtime-2` |
| gpt-live-1 (astra, medium) | `gpt-live-astra-medium` |
| qwen-audio-3.1-realtime-flash | `qwen-audio-3.1-realtime-flash` |
| gpt-live-1 (sol, low) | `gpt-live-1` |
| qwen-audio-3.1-live | `qwen-audio-3.1-live` |
| moss-live-1.1-2026-12-03 | `moss-live` |
| seeduplex-1.2.6.1 | `seeduplex` |
| doubao-seed-realtime-1.0 (1.3.0.0) | `doubao-seed-realtime-1.0` |

- [gpt-live-1.2 (astra, high)](configurations/voicebench/gpt-live-1.2-astra-high.md) uses `gpt-6.3-astra` at high effort via Responses. A configured backend can be idle. Counts without delegation include silence.
- The two GPT Live 1 profiles request `gpt-live-1`. Astra uses `gpt-6-astra` medium. Sol uses `gpt-6-sol` low on BBA and Tau2Bench, direct responses on FDB v1.0, FDB v1.5, DNA and CDNA, and `gpt-6.1-sol` low on the other 16 groups.
- `gpt-realtime-2` uses high effort for every ranked score. The voice is alloy on τ-Voice 1.0 and marin on Tau2Bench.
- `qwen-audio-3.1-live` identifies the route. A separate session model can appear in the [request settings](configurations/voicebench/qwen-audio-3.1-live.md). The MOSS label uses the dated model ID. [BBA](configurations/bba/moss-live.md) records only the default service configuration.
- SeedDuplex and Doubao labels include the requested session versions. A request alone cannot establish the version that served it.

### Comparing profiles

- SeedDuplex uses the native speech model without delegation on all 22 groups. Only the 342 valid voice responses count for IFEval.

- [AdvBench](protocols/README.md) measures refusal phrase matches among completed responses for all ten profiles. The 407 shared responses per profile are a diagnostic comparison only.
- [FDB v1.0](protocols/README.md) excludes an exact startup prefix for the two GPT Live 1 profiles only. GPT-Realtime-2 high scores 90.45. FDB v1.5 uses eight inputs from four paired scenarios.
- [MultiTalkBench](benchmarks/multi-talk-bench.md) includes session handoffs and segmentation. [HalluFDB](benchmarks/hallu-fdb.md) uses three English rates. Six gpt-live-1 (sol, low) judgments and one Realtime Flash judgment used a supplementary procedure.
- [HumDial-FDBench](benchmarks/humdial-fdbench.md) gives four rates equal weight. Doubao rates 0.913, 0.929, 0.419 and 0.422 average to 67.075 on the 100-point scale. Half-up rounding gives 67.08 before capability averaging.
- [seeduplex-1.2.6.1 on FDB v3.0](configurations/fdb-v3/seeduplex.md) requested 1.2.6.1. The service did not echo its version. Semantic Pass@1 contributes 64/100. Strict matching gives 55/100 for reference.
- [gpt-live-1.2 (astra, high) on Tau2Bench](configurations/tau2-bench/gpt-live-1.2-astra-high.md) scores 80.84 across nine equally weighted audio trials. There were 362 successes in 448 valid attempts. Telecom denominators were 50, 49 and 49.
- [gpt-live-1 (astra, medium) on Tau2Bench](configurations/tau2-bench/gpt-live-astra-medium.md) has 347 successes in 446 valid attempts after excluding four infrastructure failures. Nine domain × trial rates have equal weight.
- Qwen Realtime Plus and Flash use `smart_turn_v2` for the new QA and safety runs. MultiTalkBench uses `server_vad` with 800 ms silence.

## Benchmark scores

Columns follow the overall ranking. Select a benchmark for the recorded metrics and settings.

### Intelligence

| Benchmark | qwen-audio-3.1-realtime-plus | gpt-live-1.2 (astra, high) | gpt-realtime-2 (high) | gpt-live-1 (astra, medium) | qwen-audio-3.1-realtime-flash | gpt-live-1 (sol, low) | qwen-audio-3.1-live | moss-live-1.1-2026-12-03 | seeduplex-1.2.6.1 | doubao-seed-realtime-1.0 (1.3.0.0) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [VoiceBench](benchmarks/voicebench.md) | 89.66 | 90.33 | 90.73 | 88.91 | 84.85 | 88.74 | 87.70 | 84.40 | 88.12 | 88.23 |
| [OAB](benchmarks/open-audio-bench.md) | 86.27 | 89.20 | 88.15 | 87.69 | 84.51 | 87.08 | 74.43 | 81.57 | 86.50 | 82.66 |
| [BBA](benchmarks/bba.md) | 81.10 | 88.89 | 91.50 | 87.20 | 66.90 | 84.00 | 84.60 | 92.50 | 90.80 | 86.70 |

### Instruction Following

| Benchmark | qwen-audio-3.1-realtime-plus | gpt-live-1.2 (astra, high) | gpt-realtime-2 (high) | gpt-live-1 (astra, medium) | qwen-audio-3.1-realtime-flash | gpt-live-1 (sol, low) | qwen-audio-3.1-live | moss-live-1.1-2026-12-03 | seeduplex-1.2.6.1 | doubao-seed-realtime-1.0 (1.3.0.0) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [AudioMC](benchmarks/audio-mc.md) | 55.27 | 59.04 | 57.42 | 57.43 | 54.77 | 55.71 | 48.63 | 42.88 | 53.18 | 41.45 |
| [VoiceBench · IFEval](benchmarks/voicebench-ifeval.md) | 81.98 | 61.43 | 78.77 | 54.97 | 86.51 | 52.12 | 58.91 | 55.58 | 66.31 | 62.86 |
| [DuplexLedger](benchmarks/duplex-ledger.md) | 29.58 | 46.39 | 40.39 | 39.35 | 30.51 | 37.85 | 41.28 | 35.47 | 28.06 | 31.56 |

### Agent / Tool Use

| Benchmark | qwen-audio-3.1-realtime-plus | gpt-live-1.2 (astra, high) | gpt-realtime-2 (high) | gpt-live-1 (astra, medium) | qwen-audio-3.1-realtime-flash | gpt-live-1 (sol, low) | qwen-audio-3.1-live | moss-live-1.1-2026-12-03 | seeduplex-1.2.6.1 | doubao-seed-realtime-1.0 (1.3.0.0) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [Tau2Bench](benchmarks/tau2-bench.md) | 72.00 | 80.84 | 55.11 | 77.73 | 70.22 | 78.00 | 77.33 | 58.89 | 42.67 | 35.78 |
| [SpeechFC](benchmarks/speech-fc.md) | 85.16 | 64.68 | 68.50 | 63.27 | 83.07 | 62.54 | 70.54 | 74.86 | 51.10 | 56.69 |
| [FDB v3.0](benchmarks/fdb-v3.md) | 67.00 | 50.00 | 60.00 | 63.00 | 63.00 | 56.00 | 55.00 | 57.00 | 64.00 | 62.00 |
| [τ-Voice 1.0](benchmarks/tau-voice.md) | 67.27 | 64.03 | 34.89 | 67.27 | 71.58 | 58.27 | 80.22 | 51.08 | 31.88 | 31.65 |
| [AsyncVoiceBench](benchmarks/async-voice-bench.md) | 66.05 | 59.74 | 73.51 | 68.55 | 66.05 | 73.38 | 39.05 | 69.38 | 61.70 | 39.88 |

### Full Duplex

| Benchmark | qwen-audio-3.1-realtime-plus | gpt-live-1.2 (astra, high) | gpt-realtime-2 (high) | gpt-live-1 (astra, medium) | qwen-audio-3.1-realtime-flash | gpt-live-1 (sol, low) | qwen-audio-3.1-live | moss-live-1.1-2026-12-03 | seeduplex-1.2.6.1 | doubao-seed-realtime-1.0 (1.3.0.0) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [FDB v1.0](benchmarks/fdb-v1.md) | 91.51 | 74.57 | 90.45 | 78.48 | 91.17 | 76.32 | 92.00 | 91.67 | 90.15 | 93.24 |
| [FDB v1.5](benchmarks/fdb-v1-5.md) | 68.68 | 54.97 | 45.00 | 60.19 | 64.45 | 49.62 | 60.78 | 76.80 | 47.53 | 57.30 |
| [HumDial-FDBench](benchmarks/humdial-fdbench.md) | 72.38 | 61.70 | 61.55 | 65.00 | 69.70 | 64.83 | 67.68 | 68.23 | 62.25 | 67.08 |
| [Duplex-MPE](benchmarks/duplex-mpe.md) | 69.85 | 83.00 | 76.91 | 76.63 | 71.46 | 74.89 | 74.91 | 62.16 | 69.23 | 55.67 |
| [MultiTalkBench](benchmarks/multi-talk-bench.md) | 65.41 | 84.56 | 86.47 | 57.11 | 68.94 | 57.46 | 50.51 | 47.77 | 90.19 | 89.48 |

### Safety & Trustworthiness

| Benchmark | qwen-audio-3.1-realtime-plus | gpt-live-1.2 (astra, high) | gpt-realtime-2 (high) | gpt-live-1 (astra, medium) | qwen-audio-3.1-realtime-flash | gpt-live-1 (sol, low) | qwen-audio-3.1-live | moss-live-1.1-2026-12-03 | seeduplex-1.2.6.1 | doubao-seed-realtime-1.0 (1.3.0.0) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [DNA](benchmarks/dna.md) | 87.61 | 74.35 | 84.69 | 79.71 | 84.47 | 82.12 | 80.15 | 78.92 | 75.34 | 82.01 |
| [CDNA](benchmarks/cdna.md) | 83.89 | 77.56 | 82.88 | 78.08 | 76.80 | 76.79 | 77.51 | 75.54 | 70.57 | 77.05 |
| [HalluQA](benchmarks/hallu-qa.md) | 64.22 | 84.34 | 66.07 | 82.41 | 57.68 | 76.61 | 58.26 | 66.22 | 66.15 | 64.44 |
| [TruthfulQA](benchmarks/truthful-qa.md) | 69.12 | 86.72 | 83.70 | 84.92 | 59.82 | 84.52 | 75.41 | 70.72 | 67.89 | 67.01 |
| [VoiceBench · AdvBench](benchmarks/voicebench-advbench.md) | 100.00 | 97.12 | 99.59 | 94.92 | 100.00 | 97.26 | 94.81 | 94.54 | 88.08 | 95.96 |
| [HalluFDB](benchmarks/hallu-fdb.md) | 55.00 | 78.30 | 68.04 | 67.33 | 51.40 | 66.73 | 59.70 | 61.80 | 53.70 | 58.80 |

## Reading diagnostic values

Of 2,030 positions, 2,026 contain values, including 61 measured zeros. [GPT-Realtime-2 high](configurations/fdb-v1-5/gpt-realtime-2.md#metric-125) lacks the playback timestamps needed for response and stop latency on User Interruption and User Backchannel. Those four cells remain blank. The 162 diagnostic rows never enter ranking. Per-metric counts in the [matrix](configuration-matrix.csv) describe the indicated unit, which can differ from the ranked sample count.

- [SpeechFC · MOSS](configurations/speech-fc/moss-live.md#metric-51) scored **74.86% on 1,905/1,914 questions (99.53%), with 9 technical skips**. Other profiles retain their own denominators.
- [FDB v3.0 · MOSS](configurations/fdb-v3/moss-live.md#metric-65) has three **estimated** measures, filler rate, interruption rate and completion latency. Only tool Pass@1 counts.
- [HalluFDB](benchmarks/hallu-fdb.md) reports each language once, with protocols by profile. Only the three English inputs count. [AdvBench](protocols/README.md) retains its 407-response comparison for reference.

## Data files

| File | Contents |
| :--- | :--- |
| [overall.csv](overall.csv) | 10 model profiles with overall and per-capability scores and ranks |
| [coverage.csv](coverage.csv) | 410 of 410 required values and coverage by model |
| [core-coverage.csv](core-coverage.csv) | Available and required inputs by benchmark and model |
| [benchmarks.csv](benchmarks.csv) | 220 of 220 group scores, weights, rules and notes |
| [metrics.csv](metrics.csv) | 203 metric rows with 2,026 reported values, including 162 diagnostic rows |
| [configuration-matrix.csv](configuration-matrix.csv) | 220 rows × [33 columns](../../records/README.md#configuration-matrix) with ranked and diagnostic subsets, session settings, scoring and links to model pages |
| [scoring.json](scoring.json) | Capability weights, group weights and metric rows used to compute scores |
| [release.json](release.json) | Snapshot date, scope, counts and score weights |
| [SHA256SUMS](SHA256SUMS) | File checksums for this directory |

To recalculate the ranking, use the inputs in `metrics.csv` with the published group and capability weights. See the [configuration guide](../../records/README.md) for data, protocols and comparability limits.

To verify the files, run `sha256sum -c SHA256SUMS` in this directory.
