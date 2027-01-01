<div align="center">

# GigaCompass

[框架 v1.0.0](CHANGELOG.md) · [S2S 榜单快照](results/s2s/snapshots/2027-01-01/README.md)

**音频智能统一评测套件**

### [🏆 查看 S2S 在线交互榜单 ↗](https://speechcolab.github.io/GigaCompass/)

📊&nbsp;**[S2S 评测数据](results/s2s/README.md)**　｜　📖&nbsp;**[评测文档](docs/README_zh-CN.md)**

🚀&nbsp;[快速开始](#catalog)　·　🗂️&nbsp;[S2S 基准目录](tasks/s2s/README.md)　·　🔌&nbsp;[模型接入](#services)　·　🧭&nbsp;[仓库结构](#layout)　·　🤝&nbsp;[贡献指南](CONTRIBUTING.md)

🌐 [English](README.md) | **简体中文**

</div>

GigaCompass 是面向社区的多任务音频评测框架。**首期开源语音到语音（Speech-to-Speech，S2S）评测工具，并发布 S2S 榜单。**

后续计划为自动语音识别、语音合成、音频描述和音频理解等任务分别发布榜单。每项任务都有独立的评测基准、计分规则和排名。[查看各任务进展](#task-status)

## GigaCompass S2S 综合榜 · 2027&nbsp;年&nbsp;1&nbsp;月&nbsp;1&nbsp;日

**20 个基准 · 10 组模型配置 · 22 个计分组。** VoiceBench 对应 3 个计分组。每组配置都有 41 项核心输入，共 410 项。

每组配置的 [203 行指标](results/s2s/snapshots/2027-01-01/metrics.csv)包括 41 项计分输入和 162 项观测。可逐项查看[统计范围、排除规则和估算标注](results/s2s/snapshots/2027-01-01/protocols/README.md)。

| 模型 | 排名 | 总分 | 智能问答<br>（25%） | 指令遵循<br>（20%） | 智能体与工具<br>（25%） | 全双工<br>（20%） | 安全与可信<br>（10%） | 核心指标 |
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

**配置名称**　[榜单名称与 Runner ID 对照](results/s2s/snapshots/2027-01-01/README.md#profile-names)列出各配置的调用方式。三组 GPT Live 按前台模型版本、后台模型和推理强度区分。`gpt-realtime-2` 的 22 个计分组均使用 high 推理强度。

**如何读榜**　成绩对应本次发布记录的数据、模型版本和评测协议。一键 Runner 已支持榜单上的 10 组配置，离线验证覆盖 20 个基准 × 10 组配置，共 200 个组合。真实服务可用性和历史成绩复现需要另行验证。下文以具体模型演示框架用法。

本期共 2,030 个指标单元格，包含 410 项计分输入和 1,616 个已报告的观测值。61 个实测零值按原值保留，4 个未测得的时延值留空。

[220 项成绩的模型配置与覆盖率](results/s2s/snapshots/2027-01-01/configuration-matrix.csv) · [查看 22 个计分组和计分说明](results/s2s/snapshots/2027-01-01/README.md) · [榜单截图](results/s2s/snapshots/2027-01-01/leaderboard.png) · [全部原始指标](results/s2s/snapshots/2027-01-01/metrics.csv)

**如何比较**　[评分协议](results/s2s/snapshots/2027-01-01/protocols/README.md)列出 AdvBench 有效回答分母和 FDB v1.0 首段音频规则。[BBA](tasks/s2s/benchmarks/bba/README_zh-CN.md) 十组配置均采用 S2S，先由 Whisper large-v3（ASR）转写模型输出的语音，再由 Judge 对照参考答案判分。GPT-Realtime-2 在 FDB v1.5 的四项时延观测因缺少逐包播放时间留空，不影响计分。另见 [MultiTalkBench 的会话交接和 HalluFDB 的判分差异](results/s2s/snapshots/2027-01-01/README.md#comparing-profiles)。

410 项核心输入齐全，支持离线复算。[配置矩阵](results/s2s/snapshots/2027-01-01/configuration-matrix.csv)共 [33 列](results/s2s/records/README.md#configuration-matrix)、220 行，每行对应一个计分组和一组模型配置。**核心指标齐全度**统计可用指标数，**样本覆盖率**按排名范围内的计分数除以计划数计算。诊断子集单独列出，样本可能重叠。比较前请核对[作答方式、评分协议与分母](results/s2s/snapshots/2027-01-01/protocols/README.md#sample-coverage-and-failure-handling)。模拟示例不参与排名。

**查看模型配置**　打开[计分组列表](results/s2s/README.md)，点击模型旁的 **View config** 或任意非空指标值，查看子集覆盖、推理参数和评分方式。未记录的参数标为未知或留空。例如 [seeduplex-1.2.6.1 在 FDB v3.0 的成绩](results/s2s/snapshots/2027-01-01/configurations/fdb-v3/seeduplex.md)采用语义匹配的 64 分，严格匹配为 55 分，请求的会话版本为 `1.2.6.1`，服务未回显实际版本。详见[配置说明](results/s2s/records/README.md)。

你可以[新增基准](#new-benchmark)、[接入模型](#new-model)或[提交评测结果](#submit)。文中提及的模型和服务商用于标识评测对象或说明接入方式，不代表项目推荐。

## 当前支持哪些操作？

**第一次使用**　[安装](#catalog) → [两条离线样例](#prepare) → [检查真实运行条件](#run-fdb)。只看榜单可以直接打开[当前计分规则](results/s2s/snapshots/2027-01-01/README.md#how-the-scores-were-calculated)。已有跑测产物可按[验证方式](docs/s2s-runner_zh-CN.md#verification)选择入口。

| 目标 | 入口 | 当前进展 |
| --- | --- | --- |
| 查看榜单与计分规则 | [评测数据](results/s2s/README.md) · [计分规则](results/s2s/snapshots/2027-01-01/README.md#how-the-scores-were-calculated) | 10 组模型配置、5 项能力、22 个计分组 |
| 查找 Benchmark 和模型 | [安装与查询](#catalog) · [S2S 目录](tasks/s2s/README.md) | 可查任务、数据来源、模型配置和 Provider |
| 准备评测数据 | [准备数据](#prepare) · [各基准六字段 JSONL 示例](tasks/s2s/README.md) | 自行获取录音，提供本地清单和音频文件 |
| 跑测模型与评分 | [20 个基准一键跑测](docs/s2s-runner_zh-CN.md) · [FDB v3.0 示例](#run-fdb) · [模型服务接口](#services) | 本期 20 个音频基准支持模拟、历史回放和本地汇总。真实服务验证因模型和协议而异 |
| 复算已有结果 | [保存的预测](docs/trials.md) · [历史榜单](docs/review.md) | 可从已存指标复算排名，或用自己的逐题材料离线回放 |
| **接入新模型** | [新增模型或 Provider](#new-model) | 已支持的服务只需新增一个配置文件。新协议可扩展 Provider |
| **新增 Benchmark** | [生成模板和测试](#new-benchmark) | 注册后可查询。加入一键 Runner 还需适配执行和计分协议 |
| **提交自己的跑测结果** | [导出并校验结果包](#submit) · [贡献指南](CONTRIBUTING.md) | 20 个 S2S 基准均可从完整运行目录直接打包，支持离线校验、导入和 PR 预检 |
| 验证完整复现 | [复现步骤](docs/verification.md) · [发布清单](docs/release.md) | 可复算已发布分数。完整的第三方独立复现仍待验证 |

## 查看评测结果

[在线查看交互榜单](https://speechcolab.github.io/GigaCompass/)，或下载[离线榜单](site/index.html)并用浏览器打开。英文界面依次展示**综合排名 → 单项排名 → 榜单明细 → 测试覆盖**。点击总分或能力分可选择计分组，点击基准成绩或指标值可直接查看模型配置、已记录的子集样本量和评分参数。筛选模型时保留发布名次。各表支持导出 CSV 或 JSON，也可单独保存配置 JSON。无需服务器或模型密钥。

用 `list models --task s2s --details` 对照配置 ID、别名、服务模型与接口。ID 和别名选择当前运行配置。查询已发布成绩的实测设置，请从配置矩阵进入对应详情。详见[配置 ID 和别名](docs/providers.md#profile-ids-and-aliases)。

<a name="catalog"></a>

## 安装与查询

以下命令在仓库根目录使用 Python 3.10+ 和 Bash。以 **FDB v3.0**（`fdb-v3`）演示从查询到本地计分。默认流程无须模型密钥，也不依赖外部评测框架。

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

`runner` 和 `live_defaults` 展示当前版本的能力与默认设置。`historical` 中的 `unknown` 表示档案未记录该字段，`unverified` 表示尚无独立复现确认。旧脚本可加 `--legacy` 获取原目录 JSON。`list results` 只列注册条目，[已发布成绩](results/s2s/README.md)和本地 `runs/pending/` 分开保存。

<a name="prepare"></a>

## 准备数据

FDB v3.0 直接读取[六字段清单示例](examples/fdb-v3/manifest.jsonl)。用户自行获取授权录音并按[输入规范](tasks/s2s/benchmarks/fdb-v3/README_zh-CN.md#standard-input)准备 UTF-8 JSONL，每行一题。GigaCompass 不下载数据、不转换上游目录，也无需连接其他评测系统。

先用两条静音样例检查安装。以下命令只在本地运行，无需密钥。模板只写入新目录。

```sh
gigacompass template fdb-v3 --output data/s2s/fdb-v3-demo
gigacompass validate-data fdb-v3 --data data/s2s/fdb-v3-demo
gigacompass run fdb-v3 --model gpt-live-1 --data data/s2s/fdb-v3-demo \
  --simulate --all --run-id demo
```

预期两条均计分，第一条正确，第二条少调一次工具。覆盖率为 1，`simulated_pass_at_1=0.5`，`semantic_pass_at_1=null`。模拟成绩仅供检查流程。

`run` 已经完成汇总。打开 `runs/s2s/fdb-v3/gpt-live-1/demo/aggregation/report.md` 查看报告。若想复算，执行 `gigacompass aggregate --run runs/s2s/fdb-v3/gpt-live-1/demo`。重复演练时复用模板，换一个 `--run-id`。

[逐题查看模拟调用、判词和得分](examples/fdb-v3/output/README.md#zh-cn) · [汇总报告](examples/fdb-v3/output/aggregation/report.md) · [分组得分](examples/fdb-v3/output/aggregation/subsets.csv)

<a name="run-fdb"></a>

## FDB v3.0 跑测与评分

1. 按[数据来源与协议](tasks/s2s/benchmarks/fdb-v3/README_zh-CN.md)准备真实数据，放在 `data/s2s/fdb-v3/manifest.jsonl` 和相对路径对应的音频目录。可用 `--data` 指定其他清单或目录。
2. 执行 `python -m pip install -e ".[s2s,codecs]"`。若尚无本地 `.env`，可执行 `(umask 077 && cp -n .env.example .env)`，在编辑器内填写 `OPENAI_API_KEY` 一次。已有进程环境变量时可省略 `--env-file .env`。勿提交密钥。
3. 用自己的数据先做离线预检。`--dry-run` 只检查本地条件，不创建运行目录、不发送数据、不验证账号余额。模板仅限模拟。

```sh
gigacompass run fdb-v3 --model gpt-live-1 --limit 2 --live --dry-run \
  --env-file .env --judge-model gpt-4o-mini-2024-07-18 --run-id pilot
```

检查 `ready`、`missing_env`、`sends` 和评分设置。仅在确认权限和额度后才去掉 `--dry-run`。**下方命令会发起付费请求**，可能发送两条录音、提示、工具定义以及用于判分的参考和预测参数。

```sh
gigacompass run fdb-v3 --model gpt-live-1 --limit 2 --live \
  --env-file .env --judge-model gpt-4o-mini-2024-07-18 --run-id pilot
```

`run` 会先校验完整清单，再逐题推理、模拟工具回调、判分和汇总。工具名或次数不符直接判错，其余按调用逐次核对参数。默认 Judge 为 `gpt-4o`，上例指定轻量模型。使用 `--all` 取代 `--limit 2` 才会跑完整清单。请为新运行换一个 ID，或省略 `--run-id` 让程序生成。

打开 `runs/s2s/fdb-v3/gpt-live-1/pilot/aggregation/report.md` 查看汇总。服务失败会停止后续请求并保留已完成的记录。把原命令的 `--run-id pilot` 换为 `--resume pilot` 可从未完成的步骤继续，仍可能计费。只想复算时，无需密钥或重新发送音频。

```sh
gigacompass aggregate --run runs/s2s/fdb-v3/gpt-live-1/pilot
```

[逐题产物、分组覆盖率和计分规则](tasks/s2s/benchmarks/fdb-v3/README_zh-CN.md#run-output) · 本地运行不会修改冻结榜单。

<details>
<summary>兼容流程 · 分开采集和评分，使用已有分步报告时可选</summary>

首次试用先生成本地样例，取 1 条检查数据格式和音频。保持在同一终端执行，重复试验时更换版本号和输出路径。

```sh
python -m gigacompass.collection fixture fdb-v3 runs/fdb-input
python -m gigacompass.staging fdb-v3 --revision demo-v1 \
  --source demo runs/fdb-input/manifest.jsonl runs/fdb-input --per-source-limit 1
MANIFEST=data/fdb-v3/demo-v1/trial/manifest.jsonl
gigacompass trial fdb-v3 --check-data --data "$MANIFEST"
```

预期 `count=1`、`files=1`。`--source` 后依次是子集名、JSONL 清单和音频根目录。导入器记录来源、选样和文件摘要。实际跑测请先阅读[上游说明](https://github.com/DanielLin94144/Full-Duplex-Bench/tree/main/v3)，自行下载[数据集](https://drive.google.com/file/d/1SO_4MTazWQ_jvCx0dtmpQ-t40bdd07yz/view?usp=sharing)，按[输入格式](tasks/s2s/benchmarks/fdb-v3/README.md#prepare-one-input)整理录音、系统提示、工具定义和参考调用。

`--rehearse` 用本地回复演练指定模型的执行流程。采集和评分分开执行，复算时只需重新运行 `grade` 并指定新的输出文件。

```sh
python -m gigacompass.collection run fdb-v3 --model qwen-audio-3.1-live \
  --rehearse --data "$MANIFEST" --limit 1 --run runs/fdb-demo
python -m gigacompass.collection grade --data "$MANIFEST" \
  --run runs/fdb-demo --output runs/fdb-report.json
```

| 产物 | 如何检查 |
| --- | --- |
| `runs/fdb-demo/settings.json` | 模型、版本和选样摘要，确认 `simulated=true` |
| `runs/fdb-demo/observations.jsonl` | 逐条查看回复、工具调用和错误 |
| `runs/fdb-report.json` | 本例 1 条有效、0 个错误。参考要求调用两次，模拟回复只调用一次，严格匹配为 0，工具选择 F1 约 0.667 |

严格匹配比较函数名、参数及重复次数。未提供独立语义判分时，`semantic_pass_at_1` 为 `null`。上述数字仅用于核对流程，不能与榜单的 Pass@1 直接比较。

</details>

<a name="services"></a>

## 模型服务接口

`--model` 选择[模型配置](configs/models/)，其中指定 [Provider](configs/providers/)、模型版本和能力。Provider 负责连接、音频收发和工具调用格式转换，评分器单独读取参考答案。[接口详解](docs/providers.md) · [各模型采样率和授权变量](docs/duplex-providers.md) · [多轮、流式与交互协议](docs/execution.md)

使用[豆包 Doubao Seed Realtime 1.0](configs/models/doubao-seed-realtime-1.0.yaml) 时，在[离线示例](docs/s2s-runner_zh-CN.md)中指定 `--model doubao-seed-realtime-1.0` 即可。真实推理使用 `VOLCENGINE_SPEECH_API_KEY`，FDB v3.0 的语义评分还需要 `OPENAI_API_KEY`。详见[豆包会话配置](docs/duplex-providers.md#doubao-seed-realtime-10)。

| 使用场景 | 命令入口 | 数据与费用 |
| --- | --- | --- |
| [一键运行预检](#run-fdb) | 给 `gigacompass run` 加上 `--dry-run` | 离线检查本次选样、依赖、凭据名和可能外发的数据 |
| 分步诊断配置 | `gigacompass plan` | 检查 `prepare` 和 `evaluate` 路径的适配器与缓存 |
| [统一跑测](docs/s2s-runner_zh-CN.md) | `gigacompass run <benchmark>` | `--simulate` 和 `--replay-from` 离线执行。`--live` 可能产生模型、转写及评分费用 |
| 演练或真实采集 | `python -m gigacompass.collection run` | `--rehearse` 本地演练，`--live` 发送真实输入并可能计费 |
| 接入自有模型或回放预测 | `gigacompass trial fdb-v3` | `--model` 或 `--provider` 运行适配器，`--predictions` 离线读取已有预测 |
| 单条连通性诊断 | [`gigacompass evaluate`](tasks/s2s/benchmarks/fdb-v3/README.md#run-once-and-replay-locally) | 使用独立的 `prepare` 缓存和 `--limit 1`。选用真实服务时会产生请求 |

<details>
<summary><strong>可选 · 用百炼 QwenAudio 3.1 Live 跑一条真实录音（可能计费）</strong></summary>

本期 [FDB v3.0 评测集](tasks/s2s/benchmarks/fdb-v3/README.md#multi-record-offline-evaluation)有 100 条录音，共用 12 个工具定义。按原顺序保留提示、工具和全部参考调用，为每条录音记录 `sha256`。下面只选 1 条试跑。

将授权数据放在 `data/raw/fdb-v3/`，清单命名为 `records.jsonl`，每条录音使用相对路径。按[环境变量示例](.env.example)在当前进程设置同一百炼北京工作空间的 `DASHSCOPE_API_KEY` 和 `BAILIAN_WORKSPACE_ID`。CLI 不自动读取 `.env`。以下步骤只做准备和预检。

```sh
python -m pip install -e ".[s2s]"
python -m gigacompass.staging fdb-v3 --revision pilot-v1 \
  --source pilot data/raw/fdb-v3/records.jsonl data/raw/fdb-v3 --per-source-limit 1
LIVE_DATA=data/fdb-v3/pilot-v1/trial/manifest.jsonl
gigacompass trial fdb-v3 --check-data --data "$LIVE_DATA"
gigacompass plan --benchmark fdb-v3 --model qwen-audio-3.1-live --revision pilot-v1
```

检查 `missing`、`errors` 和 `collection`。顶层 `cache_present` 对应单条诊断缓存，批量采集使用上面校验过的 `$LIVE_DATA`。当前适配器请求 `qwen-audio-3.1-live`，会话前台配置为 `qwen-audio-4.0-realtime-preview`。工具只返回模拟回执，不执行真实业务操作。

**确认数据授权、服务权限和预算后**再执行下面的 `--live` 命令。它会发送选中的录音、提示和工具定义。请勿把合成样例用于真实跑测。只有第一条命令连接模型服务。

```sh
python -m gigacompass.collection run fdb-v3 --model qwen-audio-3.1-live \
  --live --data "$LIVE_DATA" --limit 1 --run runs/fdb-live
python -m gigacompass.collection grade --data "$LIVE_DATA" \
  --run runs/fdb-live --output runs/fdb-live-report.json
```

**批量跑测**　确认单条录音的输出符合预期后，使用新的 `--revision` 重新导入数据。去掉 `--per-source-limit 1` 即可导入全部记录。更新 `LIVE_DATA`，再次运行 `--check-data`，将采集的 `--limit` 设为要跑的条数，不能超过已校验的记录数。采集和评分使用同一份清单和同一个新运行目录。评分时指定新的报告路径。

</details>

## 扩展与贡献

下面三个入口可以单独使用。前两个会在当前仓库创建文件，建议在独立分支试用。只提交跑测结果时，可以直接跳到[结果打包](#submit)。

<a name="new-model"></a>

### 接入新模型

[gpt-live-1.2 (astra, high)](configs/models/gpt-live-1.2-astra-high.yaml) 使用前台语音模型 `gpt-live-1.2`，通过 Responses 委派给 `gpt-6.3-astra`，推理强度为 high。使用 `--model gpt-live-1.2-astra-high` 选择该配置。

**先试同一模型的两组配置。** `--model` 选择跑测配置 ID。[默认配置](configs/models/gpt-live-1.yaml)和 [Astra 配置](configs/models/gpt-live-astra-medium.yaml) 共用语音模型 `gpt-live-1`。前者请求 `gpt-6.1-sol / low`，后者请求 `gpt-6-astra / medium`。这里展示的是当前运行参数，历史成绩仍以对应快照为准。

下例使用新的数据目录和运行 ID，离线执行，无需密钥。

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

在各自的 `config.json` 和 `aggregation/report.md` 中对比生效参数与配置摘要。两次模拟使用同一套预设回答，分数相同属正常现象。

**新增自己的配置。** 在项目目录中复制 [Astra 配置](configs/models/gpt-live-astra-medium.yaml) 为 `configs/models/<新ID>.yaml`，修改 `id` 使其与文件名一致，再修改显示名称和参数。用新 ID 重复上面的命令即可。也可以在已安装 GigaCompass 的独立目录操作，详见[配置字段与兼容规则](docs/model-plugins.md#s2s-profiles)。

**新增服务协议。** 在仓库根目录生成 Provider 模板。

```sh
gigacompass create provider my-audio
cp configs/providers/my-audio/model.example.yaml configs/models/my-audio.yaml
gigacompass validate provider my-audio
gigacompass validate model my-audio
python -m unittest discover -s configs/providers/my-audio/tests
```

模板默认返回固定文本，仅验证注册和导入。按照 [FDB v3.0 适配器指南](docs/providers.md#custom-fdb) 实现 `generate(request)`，同步更新模型和 Provider 的能力声明、测试与命令。新协议还需要实现 S2S 适配与离线测试。已有协议的配置文件会自动发现。

<a name="new-benchmark"></a>

### 新增 Benchmark

```sh
gigacompass create benchmark my-bench --task s2s
gigacompass validate benchmark my-bench --task s2s
gigacompass list benchmarks --task s2s
python -m unittest discover -s tasks/s2s/benchmarks/my-bench/tests
```

模板位于 `tasks/s2s/benchmarks/my-bench/`，包含清单、README、样例、预期值和离线测试。默认按文本精确匹配计分。替换样例时写清数据来源和许可、版本、选样、预处理、提示、推理配置、分母和上游差异。需要新交互或评分协议时，按[扩展指南](docs/extensions.md)补充实现和测试。注册不会修改已发布榜单。

20 个内置 S2S 基准使用 `gigacompass run`。[自定义 Runner](docs/extensions.md#supply-a-task-specific-runner) 使用 `gigacompass evaluate`，审查 `runner.py` 后再显式传入 `--trust-runner`。注册自定义 Runner 后仍需单独适配一键跑测和 `export --run` 结果导出。

<a name="submit"></a>

### 提交自己的跑测结果

**20 个 S2S 基准均可使用同一套命令。** 从[评测目录](tasks/s2s/README.md)的 **Simulated output** 列可以逐题查看模型回复、判词、得分、汇总与精简结果包。例如 [VoiceBench](examples/voicebench/output/README.md#zh-cn) 会分别汇总三个计分组，[MultiTalkBench](examples/multi-talk-bench/output/README.md#zh-cn) 演示了有效零分如何计入均值。

接着[离线示例](#catalog)运行下面三条命令。`--run` 指向本地完整运行目录，按实际基准、模型和运行编号替换路径。导出会只读核对配置、选中样本、推理与 Judge 检查点，复算逐题分数并比对汇总。单独的 `summary.json` 或仓库里的展示样例缺少检查点，无法打包。

```sh
ID=$(gigacompass export --run runs/s2s/fdb-v3/gpt-live-1/demo)
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

只想体验校验和导入时，可直接执行 `gigacompass check examples/voicebench/output/package.json` 和 `gigacompass import examples/voicebench/output/package.json`。仓库示例省略音频与检查点，执行 `export --run` 时请使用本地生成的运行目录。

导出文件为 `runs/exports/<ID>.json`，导入后在 `runs/pending/<ID>.json` 本地待审。FDB v3.0 的两条模拟样本应得到 `simulated_pass_at_1=0.5`、`semantic_pass_at_1=null`。VoiceBench 的七条样本分别汇总为问答 92 分、指令遵循 80 分、拒答 100 分。**模拟演练到此结束**。导入不会联网、提交或改变榜单。

提交有权分享的实测或真实记录回放时，把上面命令的目录换成自己的，重新取得 `ID` 并完成校验和导入。在干净的贡献分支执行 `gigacompass check "runs/exports/$ID.json" --for-pr`，通过后执行 `gigacompass prepare-pr "$ID"`。它只在本地生成 `submissions/s2s/<ID>.json`。按[提交步骤](docs/review.md)核对脱敏内容，只提交这一份文件，并填写 [PR 模板](.github/PULL_REQUEST_TEMPLATE.md)。模拟包无法通过 PR 预检。

<details>
<summary>兼容已有分步报告</summary>

已有分步流程仍可使用[分步采集和评分](docs/collection.md)或[已有预测生成的报告](docs/providers.md#saved-predictions)。下例使用上方分步演练产物，实测时请替换为同一次采集的报告、配置、模型 ID 和模式。

```sh
python -m gigacompass.submissions export runs/fdb-report.json \
  --model qwen-audio-3.1-live --config runs/fdb-demo/settings.json \
  --mode native --output runs/fdb-package.json
python -m gigacompass.submissions check runs/fdb-package.json
python -m gigacompass.submissions import runs/fdb-package.json
```

</details>

## 在本地更新榜单

如需从 1 月 1 日冻结快照恢复榜单、重新生成基准页和模型配置页，请在项目根目录使用 Python 3.10 或更高版本执行以下命令。构建脚本只用标准库。请在未加入演示模板的干净副本里运行全套测试。

```sh
python3 scripts/build.py
python3 scripts/build.py --check
python3 -m unittest discover -s tests
```

[VoiceBench 指南](docs/voicebench.md)介绍了 QA-5 的计算过程，[SpeechFCEval 指南](docs/speech-fc.md)说明了如何根据已记录的答对题数和总题数复算准确率。两项复算都可以离线完成。重新运行模型推理还需要原始数据、模型服务接口或权重，以及相应的评分程序。

<a name="task-status"></a>

## 任务支持情况

| 任务 | 状态 | 评测范围 |
| --- | --- | --- |
| [语音到语音（S2S）](tasks/s2s/README.md) | 已发布榜单 | 智能问答、指令遵循、智能体与工具使用、全双工交互、安全与可信 |
| [自动语音识别（ASR）](tasks/asr/README.md) | 离线样例 | 将语音转写为文本 |
| [纯文本任务](tasks/text/task.yaml) | 离线样例 | 验证文本输入和评分接口 |
| [语音合成（TTS）](tasks/tts/README.md) | 计划中 | 将文本合成为语音 |
| [音频描述](tasks/audio-captioning/README.md) | 计划中 | 用自然语言描述声音 |
| [音频理解](tasks/audio-understanding/README.md) | 计划中 | 对语音和非语音内容进行推理 |

<a name="layout"></a>

## 仓库结构

| 路径 | 用途 |
| --- | --- |
| [pyproject.toml](pyproject.toml) · [.env.example](.env.example) · [.gitignore](.gitignore) | 安装选项、命令行入口、环境变量示例和本地文件排除规则 |
| [tasks/](tasks/) · [tasks/s2s/benchmarks/](tasks/s2s/benchmarks/) | 任务定义、各 Benchmark 的 README、数据来源及评测协议 |
| [configs/models/](configs/models/) · [configs/providers/](configs/providers/) | 模型 ID 与版本、Provider 入口、能力和认证变量名 |
| [gigacompass/](gigacompass/) · [benchmarks/](gigacompass/benchmarks/) | CLI、数据导入、模型调用、会话管理、评分与汇总 |
| `data/` · `runs/` | 本地数据、缓存和运行报告。按需创建，Git 忽略这两个目录 |
| [examples/](examples/) · [tests/](tests/) | 样例、外部插件示例和自动化测试 |
| `submissions/s2s/` | 提交结果 PR 时创建，只放已检查的精简结果包。与本地 `runs/pending/` 分开 |
| [results/s2s/snapshots/2027-01-01/](results/s2s/snapshots/2027-01-01/) | 当前五能力榜单、完整精度 CSV、模型配置和校验清单 |
| [tasks/s2s/benchmarks.json](tasks/s2s/benchmarks.json) · [scoring.json](results/s2s/snapshots/2027-01-01/scoring.json) | 内置评测目录和 22 个计分组的评分配置 |
| [records/](results/s2s/records/README.md) · [selections.json](results/s2s/snapshots/2027-01-01/selections.json) | 公开配置与协议，每项成绩采用的指标行和配置版本 |
| [results/s2s/](results/s2s/) | [本期评测结果](results/s2s/README.md)。包含成绩、样本覆盖和评测协议 |
| [site/](site/) · [web/](web/) · [scripts/](scripts/) | 离线榜单、页面模板、构建与校验命令 |
| [Pages](.github/workflows/pages.yml) · [CHANGELOG.md](CHANGELOG.md) · [LICENSE](LICENSE) | 榜单发布流程、版本记录及代码许可。各数据集遵循上游许可 |
| [docs/](docs/) · [CONTRIBUTING.md](CONTRIBUTING.md) | 使用说明、协议、独立复现和贡献流程 |

## 发展计划

1. **音频评测套件**　整理公开评测基准，记录测试方法的差异，按任务发布结果。首项任务为语音到语音评测。
2. **通用评测框架**　逐项验证真实模型接入、实时交互、评分一致性和第三方独立复现。
3. **评测方法研究**　完善各项能力的定义，开发新的评测基准，研究评测方法。

[发布检查清单](docs/release.md)列出了正式发布前需要补充的验证材料和独立复现条件。

## 致谢与数据获取

项目借鉴了 [OpenCompass](https://github.com/open-compass/opencompass) 将评测基准检索、计分配置和结果展示分开管理的做法。其[学术榜单示例](https://github.com/open-compass/opencompass/blob/main/examples/eval_academic_leaderboard_REALTIME.py)展示了如何明确指定参与计分的指标。

感谢各评测基准的原作者。上游版本与数据获取条件见[评测目录](tasks/s2s/README.md)。仓库提供评测代码、测试样例和汇总结果。真实评测音频、逐条对话、模型权重和服务凭据由使用者自行准备和保管。
