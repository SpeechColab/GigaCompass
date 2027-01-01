# GigaCompass 中文阅读指南

**语音到语音评测 · 2027 年 1 月 1 日**　[项目首页](README_zh-CN.md) · [评测文档](docs/README_zh-CN.md) · [本期榜单](results/s2s/snapshots/2027-01-01/README.md)

GigaCompass 面向音频模型评测，首期聚焦语音到语音对话（S2S）。本指南从三个问题展开，分别介绍[仓库里有什么](#route)、[一次评测怎样完成](#fdb)和[哪些功能已经过验证](#review)。

**10 分钟速读**　先看[总榜与计分规则](results/s2s/snapshots/2027-01-01/README.md)，再看 [FDB v3.0 结果页](results/s2s/snapshots/2027-01-01/benchmarks/fdb-v3.md)，最后看[框架功能与验证范围](#review)。全程无需安装或配置密钥。

> **本期支持离线复算，尚无完整独立复现记录。** 10 组模型配置均完成 5 项能力、22 个计分组的评测，共 220 个分组成绩、410 个核心指标值。目录收录 20 个基准，其中 VoiceBench 对应 3 个计分组。

[评分协议](results/s2s/snapshots/2027-01-01/protocols/README.md)列出拒答短语匹配规则、计分分母和首段音频处理方法。

[配置矩阵](results/s2s/snapshots/2027-01-01/configuration-matrix.csv)共 33 列。先按 `Group` 和 `Runner ID` 筛选，依次看 `Planned`、`Valid at collection`、`Scored` 和 `Sample coverage (%)`。`Ranked subset coverage` 列出参与排名的子集，`Diagnostic subset coverage` 单列辅助统计，两列不能相加。`Page` 和 `JSON` 给出相对快照目录的详情路径。

以 gpt-live-1.2 (astra, high) 为例，[HumDial](results/s2s/snapshots/2027-01-01/configurations/humdial-fdbench/gpt-live-1.2-astra-high.md) 的 9,083 条有效录音包含 4,092 条干净参考录音。4,991 条有效交互中有 4,986 条参与行为计分，按计划的 4,999 条交互计算覆盖率，得到 99.74%。[HalluFDB](results/s2s/snapshots/2027-01-01/configurations/hallu-fdb/gpt-live-1.2-astra-high.md) 的 1,000 条英文录音组成 500 对样本，中文录音仅用于诊断。

<a name="route"></a>

## 一、建议阅读顺序

完整阅读约 30 分钟。先看结果和计分依据，再看代码如何支持复现、扩展和结果审核。

| 顺序 | 阅读入口 | 重点关注 | 用时 |
| --- | --- | --- | ---: |
| 01 | [中文 README](README_zh-CN.md) | 项目定位、当前可执行的操作、任务支持情况与发展计划 | 3 分钟 |
| 02 | [1 月 1 日榜单](results/s2s/snapshots/2027-01-01/README.md) · [计分规则](results/s2s/snapshots/2027-01-01/README.md#how-the-scores-were-calculated) | 从原始指标到计分组、能力分和总分。总分权重为智能问答 **25%**、指令遵循 **20%**、智能体与工具 **25%**、全双工 **20%**、安全与可信 **10%**。排名使用完整精度的能力分和总分。Doubao 的 HumDial 组分在能力汇总前从 67.075 四舍五入到 67.08 | 3 分钟 |
| 03 | [仓库结构](README_zh-CN.md#layout) · [任务目录](tasks/) | Task 定义任务类型，Benchmark 定义评测方法，模型配置选择模型和版本，Provider 负责接入服务 | 3 分钟 |
| 04 | [评测基准目录](tasks/s2s/README.md) · [各基准说明](tasks/s2s/benchmarks/) | 核对数据来源、样本规模、访问条件和本期收录范围。以 VoiceBench 为例，综合分、IFEval、AdvBench 分别计分 | 3 分钟 |
| 05 | [FDB v3.0 快速开始](README_zh-CN.md#catalog) · [逐步导读](#fdb) | 从查询、准备数据到采集、评分和导出结果包，区分离线演练与真实服务调用 | 5 分钟 |
| 06 | [模型服务接口](README_zh-CN.md#services) · [模型配置](configs/models/) · [Provider 指南](docs/providers.md) | 查看十组模型配置的服务入口、认证变量、能力声明及自定义适配方式 | 3 分钟 |
| 07 | [结果与版本导航](results/s2s/README.md) · [配置矩阵](results/s2s/snapshots/2027-01-01/configuration-matrix.csv) · [配置说明](results/s2s/records/README.md) | 按模型查看推理参数、评分方法和子集覆盖，了解评分输入、分母差异与缺失项对比较的影响 | 5 分钟 |
| 08 | [贡献指南](CONTRIBUTING.md) · [结果复核](docs/review.md) | 新增基准、接入模型、提交自测结果分别需要哪些材料，审核如何保护已发布榜单 | 3 分钟 |
| 09 | [独立复现记录](docs/verification.md) · [发布检查清单](docs/release.md) | 区分离线测试、真实服务验证与第三方独立复现，了解各类验证能证明的范围 | 2 分钟 |

<a name="fdb"></a>

## 二、用 FDB v3.0 看懂一次评测

FDB v3.0 考察模型能否根据语音请求正确调用工具。本期选用工具调用成功率 Pass@1，乘以 100 后计入「智能体与工具」能力。阅读时可以沿着下表查看从输入到成绩的每一步。

| 环节 | 阅读入口 | 看什么 |
| --- | --- | --- |
| ① 定义基准 | [FDB v3.0 评测说明](tasks/s2s/benchmarks/fdb-v3/README.md) | 录音、系统提示、工具定义和参考调用如何组成一条样本，单条诊断与批量评测各自覆盖什么 |
| ② 准备数据 | [数据准备步骤](README_zh-CN.md#prepare) · [数据导入代码](gigacompass/staging.py) | 用户按需下载数据到本地，按版本导入、选样并校验。首次演练可以使用本地样例 |
| ③ 选择模型 | [QwenAudio 3.1 Live 配置](configs/models/qwen-audio-3.1-live.yaml) · [百炼 Provider 配置](configs/providers/qwen-live/provider.yaml) | 模型 ID、版本、服务适配器和能力声明如何关联 |
| ④ 接入服务 | [统一接口](gigacompass/provider.py) · [百炼适配器](gigacompass/qwen_live.py) | 框架如何传入音频、提示和工具定义，适配器如何处理会话和工具回执 |
| ⑤ 推理与采集 | [跑测命令](README_zh-CN.md#run-fdb) · [采集实现](gigacompass/collection.py) | 对照运行参数、逐条回复及错误记录。默认示例为离线演练，真实调用可能计费 |
| ⑥ 评分与汇总 | [FDB 评分代码](gigacompass/benchmarks/fdb_batch.py) · [预测回放](docs/providers.md#saved-predictions) | 如何比较工具名、参数和重复次数，如何分别统计有效零分、请求失败及缺失预测 |
| ⑦ 阅读成绩 | [十组配置结果页](results/s2s/snapshots/2027-01-01/benchmarks/fdb-v3.md) · [原始指标](results/s2s/snapshots/2027-01-01/metrics.csv) | 哪一项进入榜单，哪些指标只用于诊断，原始值如何换算为百分制 |
| ⑧ 查看配置 | [moss-live-1.1-2026-12-03 配置页](results/s2s/snapshots/2027-01-01/configurations/fdb-v3/moss-live.md) · [配置 JSON](results/s2s/snapshots/2027-01-01/configurations/fdb-v3/moss-live.json) · [协议记录](results/s2s/records/fdb-v3/v5.json) | 对照输入范围、推理参数、判分方法和有效样本数 |
| ⑨ 提交自测结果 | [打包与提交步骤](README_zh-CN.md#submit) · [结果包实现](gigacompass/submissions.py) | 如何导出、校验和导入脱敏结果包。本地导入仅进入待审目录，审核通过后才可能纳入后续榜单 |

**读表示例**　打开 [FDB v3.0 结果页](results/s2s/snapshots/2027-01-01/benchmarks/fdb-v3.md)，点击模型旁的 **View config**。以下两项说明了复现时需要注意的差异。

- [moss-live-1.1-2026-12-03](results/s2s/snapshots/2027-01-01/configurations/fdb-v3/moss-live.md) 语义匹配通过 57/100，严格匹配通过 47/100，本期采用 57 分。离线样例的严格匹配分不能直接复现语义判分结果。
- [seeduplex-1.2.6.1](results/s2s/snapshots/2027-01-01/configurations/fdb-v3/seeduplex.md) 的榜单成绩为 64 分，严格匹配为 55 分。请求的会话版本为 `1.2.6.1`，服务端未回传版本。

<a name="review"></a>

## 三、框架功能与验证范围

[选择验证方式](docs/s2s-runner_zh-CN.md#verification)时，先确认手上是榜单指标、逐题记录还是可重跑的授权数据。[一键预检](README_zh-CN.md#run-fdb)可在发送请求前检查本地条件。

| 想做什么 | 从哪里开始 | 如何判断结果 |
| --- | --- | --- |
| 查看评测范围 | [基准目录](tasks/s2s/benchmarks/README_zh-CN.md)和[任务扩展指南](docs/extensions.md#add-a-benchmark-or-task) | S2S 有公开成绩。ASR 和纯文本任务提供离线示例 |
| 了解一个基准 | [FDB v3.0 评测说明](tasks/s2s/benchmarks/fdb-v3/README_zh-CN.md) | 对照数据版本、输入格式、提示、评分方法及与上游协议的差异 |
| 试跑评测流程 | [一键运行](docs/s2s-runner_zh-CN.md)和[离线验证脚本](scripts/check_runners.py) | 可模拟 20 个基准与 10 组模型配置的 200 个组合。真实服务可用性和模型质量需要单独验证 |
| 核对已有分数 | [配置矩阵](results/s2s/snapshots/2027-01-01/configuration-matrix.csv)和[配置说明](results/s2s/records/README.md) | 按模型和计分组筛选，核对计分输入、样本分母和配置。覆盖率一栏的横线表示数量未知 |
| 独立复现 | [执行协议](docs/execution.md)和[复现记录模板](docs/verification.md) | 记录版本、抽样、交互方式、评分器及异常处理。分别报告模拟、历史回放和真实调用结果 |
| 参与贡献 | [新增基准](README_zh-CN.md#new-benchmark) · [接入模型](README_zh-CN.md#new-model) · [提交结果](README_zh-CN.md#submit) | 说明适用范围和可复核材料。提交前检查个人信息、密钥、私有路径和数据分发权限 |

发现分数或配置有疑问时，请提供快照日期、模型、计分组、相关指标行和可公开的复现材料，参见[贡献指南](CONTRIBUTING.md)。
