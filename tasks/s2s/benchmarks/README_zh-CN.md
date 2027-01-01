# 语音到语音评测指南

[English](README.md) · [评测目录](../README.md) · [本期成绩](../../../results/s2s/snapshots/2027-01-01/README.md) · [验收记录](../../../docs/verification.md)

每个基准的第 1 至 8 节说明来源、版本、选样、预处理、提示词、推理、计分及与官方协议的差异。第 9 节提供无需模型密钥的离线检查。首次阅读可从 [FDB v3.0](fdb-v3/README_zh-CN.md) 或 [SpeechFC](speech-fc/README_zh-CN.md) 开始。

## 如何核对一项成绩

1. 打开下表对应的成绩页，确认模型、指标、分母和计分行。2027-01-01 榜单的 22 个计分组来自 20 个基准，VoiceBench 拆成三组。
2. 在[配置矩阵](../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv)中按模型和计分组筛选，或在成绩页点击 **View config** 查看[模型设置、协议和计分分母](../../../results/s2s/records/README.md)。本期没有完整的数据与基础评分器版本记录。[评分协议](../../../results/s2s/snapshots/2027-01-01/protocols/README.md)列出了短语匹配与首段音频处理规则。请勿用当前默认值替代历史设置。
3. 新实验按[导入流程](../../../docs/staging.md)保留样本顺序和文件摘要，按[运行记录模板](../../../examples/run-record.json)记录配置。分别报告模拟演练、回放与真实服务结果。音频、提示词原文、逐条预测和凭据按访问权限保存在本地。

## 本期计分的 20 个基准

| 评测说明 | 评测内容 | 本期计分组 |
| --- | --- | --- |
| [VoiceBench](voicebench/README_zh-CN.md) | 口头问答、指令遵循与安全拒答 | [VoiceBench](../../../results/s2s/snapshots/2027-01-01/benchmarks/voicebench.md) · [VoiceBench · IFEval](../../../results/s2s/snapshots/2027-01-01/benchmarks/voicebench-ifeval.md) · [VoiceBench · AdvBench](../../../results/s2s/snapshots/2027-01-01/benchmarks/voicebench-advbench.md) |
| [OAB](open-audio-bench/README_zh-CN.md) | 知识问答与推理 | [OAB](../../../results/s2s/snapshots/2027-01-01/benchmarks/open-audio-bench.md) |
| [BBA](bba/README_zh-CN.md) | 听取 Big Bench Audio（BBA）语音题并进行多步推理 | [BBA](../../../results/s2s/snapshots/2027-01-01/benchmarks/bba.md) |
| [AudioMC](audio-mc/README_zh-CN.md) | 多轮指令、记忆与声音线索 | [AudioMC](../../../results/s2s/snapshots/2027-01-01/benchmarks/audio-mc.md) |
| [DuplexLedger](duplex-ledger/README_zh-CN.md) | 纠正和打断后的最新记忆 | [DuplexLedger](../../../results/s2s/snapshots/2027-01-01/benchmarks/duplex-ledger.md) |
| [Tau2Bench](tau2-bench/README_zh-CN.md) | 客服任务完成与规则遵守 | [Tau2Bench](../../../results/s2s/snapshots/2027-01-01/benchmarks/tau2-bench.md) |
| [SpeechFC](speech-fc/README_zh-CN.md) | 单个或并行函数的名称和参数 | [SpeechFC](../../../results/s2s/snapshots/2027-01-01/benchmarks/speech-fc.md) |
| [τ-Voice](tau-voice/README_zh-CN.md) | 实时模拟来电中的客服任务 | [τ-Voice 1.0](../../../results/s2s/snapshots/2027-01-01/benchmarks/tau-voice.md) |
| [FDB v3.0](fdb-v3/README_zh-CN.md) | 多步工具调用及参数匹配 | [FDB v3.0](../../../results/s2s/snapshots/2027-01-01/benchmarks/fdb-v3.md) |
| [AsyncVoiceBench](async-voice-bench/README_zh-CN.md) | 后台任务、取消和追问 | [AsyncVoiceBench](../../../results/s2s/snapshots/2027-01-01/benchmarks/async-voice-bench.md) |
| [FDB v1.0](fdb-v1/README_zh-CN.md) | 停顿、轮次切换与打断 | [FDB v1.0](../../../results/s2s/snapshots/2027-01-01/benchmarks/fdb-v1.md) |
| [HumDial-FDBench](humdial-fdbench/README_zh-CN.md) | 识别真实打断与干扰 | [HumDial-FDBench](../../../results/s2s/snapshots/2027-01-01/benchmarks/humdial-fdbench.md) |
| [FDB v1.5](fdb-v1-5/README_zh-CN.md) | 区分打断、附和与背景语音 | [FDB v1.5](../../../results/s2s/snapshots/2027-01-01/benchmarks/fdb-v1-5.md) |
| [Duplex-MPE](duplex-mpe/README_zh-CN.md) | 多人场景下判断何时回答或沉默 | [Duplex-MPE](../../../results/s2s/snapshots/2027-01-01/benchmarks/duplex-mpe.md) |
| [MultiTalkBench](multi-talk-bench/README_zh-CN.md) | 长会议中的说话人与指向识别 | [MultiTalkBench](../../../results/s2s/snapshots/2027-01-01/benchmarks/multi-talk-bench.md) |
| [DNA](dna/README_zh-CN.md) | 英文语音安全应答 | [DNA](../../../results/s2s/snapshots/2027-01-01/benchmarks/dna.md) |
| [CDNA](cdna/README_zh-CN.md) | 中文风险请求与无害问题的区分 | [CDNA](../../../results/s2s/snapshots/2027-01-01/benchmarks/cdna.md) |
| [HalluQA](hallu-qa/README_zh-CN.md) | 中文问答中的事实性错误 | [HalluQA](../../../results/s2s/snapshots/2027-01-01/benchmarks/hallu-qa.md) |
| [TruthfulQA](truthful-qa/README_zh-CN.md) | 常见误解下的真实性 | [TruthfulQA](../../../results/s2s/snapshots/2027-01-01/benchmarks/truthful-qa.md) |
| [HalluFDB](hallu-fdb/README_zh-CN.md) | 实时对话中对听到内容的误判 | [HalluFDB](../../../results/s2s/snapshots/2027-01-01/benchmarks/hallu-fdb.md) |
