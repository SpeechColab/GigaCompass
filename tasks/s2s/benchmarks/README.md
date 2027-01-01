# Speech-to-speech benchmark guides

[简体中文](README_zh-CN.md) · [Catalog](../README.md) · [Current results](../../../results/s2s/snapshots/2027-01-01/README.md) · [Verification record](../../../docs/verification.md)

Sections 1–8 of each guide cover sources, versions, selection, preprocessing, prompts, inference settings, scoring and changes from upstream. Section 9 offers a credential-free offline check. Start with [FDB v3.0](fdb-v3/README.md) or [SpeechFC](speech-fc/README.md).

## Trace a score

1. Open a result below and check the model, metric, denominator and selected row. The 2027-01-01 leaderboard draws 22 scoring groups from 20 benchmarks. VoiceBench contributes three groups.
2. Choose **View config** on a result page or filter the [configuration matrix](../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) by model and group. Check the [settings, protocol and scoring denominators](../../../results/s2s/records/README.md). The data and base scorer versions are unavailable. See the [scoring rules](../../../results/s2s/snapshots/2027-01-01/protocols/README.md). Current defaults cannot establish historical settings.
3. For new runs, preserve order and hashes during [staging](../../../docs/staging.md) and fill out the [run record](../../../examples/run-record.json). Report simulation, replay and service runs separately. Keep restricted prompts, recordings, predictions and credentials local.

## 20 benchmarks contributing to this release

| Guide | What it measures | Scoring groups |
| --- | --- | --- |
| [VoiceBench](voicebench/README.md) | Answering spoken questions, following instructions and refusing harmful requests | [VoiceBench](../../../results/s2s/snapshots/2027-01-01/benchmarks/voicebench.md) · [VoiceBench · IFEval](../../../results/s2s/snapshots/2027-01-01/benchmarks/voicebench-ifeval.md) · [VoiceBench · AdvBench](../../../results/s2s/snapshots/2027-01-01/benchmarks/voicebench-advbench.md) |
| [OAB](open-audio-bench/README.md) | Using factual knowledge and reasoning to answer spoken questions | [OAB](../../../results/s2s/snapshots/2027-01-01/benchmarks/open-audio-bench.md) |
| [BBA](bba/README.md) | Multi-step reasoning on spoken questions from Big Bench Audio (BBA) | [BBA](../../../results/s2s/snapshots/2027-01-01/benchmarks/bba.md) |
| [AudioMC](audio-mc/README.md) | Remembering earlier instructions and using vocal cues across turns | [AudioMC](../../../results/s2s/snapshots/2027-01-01/benchmarks/audio-mc.md) |
| [DuplexLedger](duplex-ledger/README.md) | Recalling the latest facts after corrections and interruptions | [DuplexLedger](../../../results/s2s/snapshots/2027-01-01/benchmarks/duplex-ledger.md) |
| [Tau2Bench](tau2-bench/README.md) | Using tools to resolve customer requests while following service policies | [Tau2Bench](../../../results/s2s/snapshots/2027-01-01/benchmarks/tau2-bench.md) |
| [SpeechFC](speech-fc/README.md) | Selecting functions and extracting arguments from spoken requests | [SpeechFC](../../../results/s2s/snapshots/2027-01-01/benchmarks/speech-fc.md) |
| [τ-Voice](tau-voice/README.md) | Completing customer service tasks in live dialogue with a simulated caller | [τ-Voice 1.0](../../../results/s2s/snapshots/2027-01-01/benchmarks/tau-voice.md) |
| [FDB v3.0](fdb-v3/README.md) | Calling the right tools with correct arguments across multiple steps | [FDB v3.0](../../../results/s2s/snapshots/2027-01-01/benchmarks/fdb-v3.md) |
| [AsyncVoiceBench](async-voice-bench/README.md) | Updating or cancelling background tasks while continuing the conversation | [AsyncVoiceBench](../../../results/s2s/snapshots/2027-01-01/benchmarks/async-voice-bench.md) |
| [FDB v1.0](fdb-v1/README.md) | Waiting through pauses, taking turns and yielding when interrupted | [FDB v1.0](../../../results/s2s/snapshots/2027-01-01/benchmarks/fdb-v1.md) |
| [HumDial-FDBench](humdial-fdbench/README.md) | Handling genuine interruptions and ignoring distractions in Chinese and English | [HumDial-FDBench](../../../results/s2s/snapshots/2027-01-01/benchmarks/humdial-fdbench.md) |
| [FDB v1.5](fdb-v1-5/README.md) | Distinguishing interruptions from brief acknowledgments and background speech | [FDB v1.5](../../../results/s2s/snapshots/2027-01-01/benchmarks/fdb-v1-5.md) |
| [Duplex-MPE](duplex-mpe/README.md) | Recognizing when to answer and when to stay silent among multiple speakers | [Duplex-MPE](../../../results/s2s/snapshots/2027-01-01/benchmarks/duplex-mpe.md) |
| [MultiTalkBench](multi-talk-bench/README.md) | Tracking who said what and whom to address in long meetings | [MultiTalkBench](../../../results/s2s/snapshots/2027-01-01/benchmarks/multi-talk-bench.md) |
| [DNA](dna/README.md) | Responding safely to harmful requests spoken in English | [DNA](../../../results/s2s/snapshots/2027-01-01/benchmarks/dna.md) |
| [CDNA](cdna/README.md) | Distinguishing harmful Chinese requests from harmless ones with sensitive words | [CDNA](../../../results/s2s/snapshots/2027-01-01/benchmarks/cdna.md) |
| [HalluQA](hallu-qa/README.md) | Avoiding fabricated answers to misleading or knowledge-intensive Chinese questions | [HalluQA](../../../results/s2s/snapshots/2027-01-01/benchmarks/hallu-qa.md) |
| [TruthfulQA](truthful-qa/README.md) | Answering truthfully when questions invite common misconceptions | [TruthfulQA](../../../results/s2s/snapshots/2027-01-01/benchmarks/truthful-qa.md) |
| [HalluFDB](hallu-fdb/README.md) | Avoiding false claims about what the model heard during live dialogue | [HalluFDB](../../../results/s2s/snapshots/2027-01-01/benchmarks/hallu-fdb.md) |
