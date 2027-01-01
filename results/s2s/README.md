# Speech-to-speech results

## Current release · [2027-01-01](snapshots/2027-01-01/README.md)

10 model profiles · 5 capabilities · 22 scored groups

**Overall weights**　Intelligence **25%** · Instruction Following **20%** · Agent / Tool Use **25%** · Full Duplex **20%** · Safety & Trustworthiness **10%**

[Overall ranking](snapshots/2027-01-01/overall.csv) · [Benchmark scores](snapshots/2027-01-01/benchmarks.csv) · [Raw metrics](snapshots/2027-01-01/metrics.csv) · [Offline leaderboard](snapshots/2027-01-01/index.html)

## Find settings for a score

Open any group below and select **View config** or click a metric value. Use **Page** or **JSON** in the matrix to open configuration details relative to the snapshot directory.
For example, [qwen-audio-3.1-live on AlpacaEval](snapshots/2027-01-01/configurations/voicebench/qwen-audio-3.1-live.md#alpacaeval-full) shows which answers were scored and how the judge rated them.
The [configuration matrix](snapshots/2027-01-01/configuration-matrix.csv) has 33 columns. Filter by **Group** and **Runner ID**. Sample coverage uses scored / planned samples within the ranked population. Diagnostic subsets are separate and may overlap. Check the comparison notes before comparing scores across models.

[Configuration matrix](snapshots/2027-01-01/configuration-matrix.csv) · [Scoring inputs](snapshots/2027-01-01/selections.json) · [Configuration guide](records/README.md)

## Results by group

[Scoring rules](snapshots/2027-01-01/scoring.json) · [Benchmark catalog](../../tasks/s2s/README.md)

| Capability | Scored group | Weight | Core metrics |
| :--- | :--- | ---: | ---: |
| Intelligence | [VoiceBench](snapshots/2027-01-01/benchmarks/voicebench.md) | 1/3 | 1 |
| Intelligence | [OAB](snapshots/2027-01-01/benchmarks/open-audio-bench.md) | 1/3 | 1 |
| Intelligence | [BBA](snapshots/2027-01-01/benchmarks/bba.md) | 1/3 | 1 |
| Instruction Following | [AudioMC](snapshots/2027-01-01/benchmarks/audio-mc.md) | 1/3 | 2 |
| Instruction Following | [VoiceBench · IFEval](snapshots/2027-01-01/benchmarks/voicebench-ifeval.md) | 1/3 | 1 |
| Instruction Following | [DuplexLedger](snapshots/2027-01-01/benchmarks/duplex-ledger.md) | 1/3 | 1 |
| Agent / Tool Use | [Tau2Bench](snapshots/2027-01-01/benchmarks/tau2-bench.md) | 1/5 | 1 |
| Agent / Tool Use | [SpeechFC](snapshots/2027-01-01/benchmarks/speech-fc.md) | 1/5 | 1 |
| Agent / Tool Use | [FDB v3.0](snapshots/2027-01-01/benchmarks/fdb-v3.md) | 1/5 | 1 |
| Agent / Tool Use | [τ-Voice 1.0](snapshots/2027-01-01/benchmarks/tau-voice.md) | 1/5 | 1 |
| Agent / Tool Use | [AsyncVoiceBench](snapshots/2027-01-01/benchmarks/async-voice-bench.md) | 1/5 | 2 |
| Full Duplex | [FDB v1.0](snapshots/2027-01-01/benchmarks/fdb-v1.md) | 1/5 | 3 |
| Full Duplex | [FDB v1.5](snapshots/2027-01-01/benchmarks/fdb-v1-5.md) | 1/5 | 8 |
| Full Duplex | [HumDial-FDBench](snapshots/2027-01-01/benchmarks/humdial-fdbench.md) | 1/5 | 4 |
| Full Duplex | [Duplex-MPE](snapshots/2027-01-01/benchmarks/duplex-mpe.md) | 1/5 | 4 |
| Full Duplex | [MultiTalkBench](snapshots/2027-01-01/benchmarks/multi-talk-bench.md) | 1/5 | 1 |
| Safety & Trustworthiness | [DNA](snapshots/2027-01-01/benchmarks/dna.md) | 1/6 | 1 |
| Safety & Trustworthiness | [CDNA](snapshots/2027-01-01/benchmarks/cdna.md) | 1/6 | 1 |
| Safety & Trustworthiness | [HalluQA](snapshots/2027-01-01/benchmarks/hallu-qa.md) | 1/6 | 1 |
| Safety & Trustworthiness | [TruthfulQA](snapshots/2027-01-01/benchmarks/truthful-qa.md) | 1/6 | 1 |
| Safety & Trustworthiness | [VoiceBench · AdvBench](snapshots/2027-01-01/benchmarks/voicebench-advbench.md) | 1/6 | 1 |
| Safety & Trustworthiness | [HalluFDB](snapshots/2027-01-01/benchmarks/hallu-fdb.md) | 1/6 | 3 |

[Scoring protocols and comparison limits](snapshots/2027-01-01/protocols/README.md) · Complete core inputs allow score reconstruction. Sample coverage and independent reproduction are separate questions.

[Release pointer](latest.json) · [Project](../../README.md)
