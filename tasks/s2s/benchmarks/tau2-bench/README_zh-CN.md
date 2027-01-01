# Tau2Bench · 语音任务评测

[六字段输入](#standard-input) · [JSONL](../../../../examples/tau2-bench/manifest.jsonl) · [一键跑测与历史回放](../../../../docs/s2s-runner_zh-CN.md) · [模拟输出](../../../../examples/tau2-bench/output/README.md#zh-cn) · [结果包](../../../../examples/tau2-bench/output/package.json) · `bench=tau2-bench`

[English](README.md) · [评测目录](../../README.md) · [2027-01-01 成绩](../../../../results/s2s/snapshots/2027-01-01/benchmarks/tau2-bench.md) · [模型配置与协议](../../../../results/s2s/records/tau2-bench/v5.json)

这项评测检查语音智能体能否遵守服务政策，解决航空、零售和电信场景中的客户请求。每次尝试的成败由相应领域的评测程序判定。

## 1. 数据来源

从 [Sierra τ-Bench 官方仓库](https://github.com/sierra-research/tau2-bench)和 [v1.0.0 领域文件](https://github.com/sierra-research/tau2-bench/tree/v1.0.0/data/tau2/domains)查找任务、政策、数据划分与初始数据库。遵循上游访问条件。使用录音采集时还需另备获授权的用户录音和配套环境。

## 2. 版本

| 层次 | 版本依据 |
| --- | --- |
| 官方 | 目录链接指向 [v1.0.0](https://github.com/sierra-research/tau2-bench/releases/tag/v1.0.0)，提交号为 `17e07b1`。任务文件、模拟器、环境和评分器需一起固定版本。 |
| 本地 | 判分回放用 `tau2-bench-observations-v1`，录音演练及服务采集用 `recorded-user-tools-v1`。 |
| 历史榜单 | [记录文件](../../../../results/s2s/records/tau2-bench/v5.json)未登记数据版本、评分器版本或候选样本清单。需核对当时的清单、运行代码提交号及评分器配置。 |

## 3. 样本选择

每次语音尝试使用唯一的 `id`，`groups.domain` 填 `airline`、`retail` 或 `telecom`。清单中保留原任务编号和重复轮次，文本对照单独统计。

目录标有 278 个基础任务。qwen-audio-3.1-live 和 [moss-live-1.1-2026-12-03](../../../../results/s2s/snapshots/2027-01-01/configurations/tau2-bench/moss-live.md) 各有 450 次尝试。[第 50 行](../../../../results/s2s/snapshots/2027-01-01/benchmarks/tau2-bench.md)覆盖三个领域和三轮测试。需分别确认每轮样本和种子，不能将多轮尝试视作 450 个独立任务。[τ-Voice 1.0](../../../../results/s2s/snapshots/2027-01-01/benchmarks/tau-voice.md) 使用独立分母。

## 4. 预处理

<a name="standard-input"></a>

### 一键跑测的标准输入

[JSONL · 3 条合成样例](../../../../examples/tau2-bench/manifest.jsonl)

自备授权录音时，在 `data/s2s/tau2-bench/manifest.jsonl` 中按 UTF-8 编码每行写一个对象，顶层仅含以下六项。音频路径相对清单目录或 `--audio-root`。更换音频后更新路径，并重新计算或省略音频哈希。

| 字段 | 填写说明 |
| --- | --- |
| `id` | 每条样本使用唯一非空字符串。配对条件也应分别编号。 |
| `media` | 每个用户轮次对应一段录音，`audio_index` 从 0 开始引用列表中的音频。 |
| `fields` | 按领域填写 `domain`、`tools`，在 `turns` 中将用户轮次与音频索引对应。 |
| `target` | 在 `evaluation_criteria.reward_basis` 中列出奖励条件，示例检查数据库状态（`DB`）。 |
| `groups` | `domain` 填 `airline`、`retail` 或 `telecom`，与 `fields.domain` 保持一致。 |
| `metadata` | 在 `scenario` 中保存初始状态和工具状态转换，勿写入模型提示。示例标记为合成数据。 |

<details>
<summary>展开查看首条完整样例（已格式化）</summary>

```json
{
  "fields": {
    "domain": "airline",
    "system_prompt": "Listen and reply to the user.",
    "tools": [
      {
        "description": "Record a simulated selection.",
        "name": "reserve_seat",
        "parameters": {
          "additionalProperties": false,
          "properties": {"ticket": {"type": "string"}, "value": {"type": "string"}},
          "required": ["ticket", "value"],
          "type": "object"
        }
      }
    ],
    "turns": [{"audio_index": 0, "turn_id": "u1"}, {"audio_index": 1, "turn_id": "u2"}]
  },
  "groups": {"domain": "airline"},
  "id": "case-1",
  "media": [
    {
      "path": "tone-0.wav",
      "sha256": "dc59b27f6f1041a8e868032a0ea0fcc55fba33e7d70fc96f62196b7bd7e914ce"
    },
    {
      "path": "tone-1.wav",
      "sha256": "6dea2ddcf5f3504412bd5632d1d53ea72f19e9c846f0abb5f551023daf68fd65"
    }
  ],
  "metadata": {
    "scenario": {
      "initial": {},
      "transitions": [
        {
          "args": {"ticket": "demo-1", "value": "confirmed"},
          "delay_turns": 0,
          "function": "reserve_seat",
          "output": {"status": "confirmed"},
          "updates": {"reserved": true}
        }
      ],
      "trial_id": "case-1",
      "version": "fixture-1"
    },
    "synthetic": true
  },
  "target": {"evaluation_criteria": {"reward_basis": ["DB"]}}
}
```

</details>

安装后从仓库根目录执行，输出目录需尚未创建。模板会在本地生成清单和配套的合成音频，仅供离线演练。

```sh
gigacompass template tau2-bench --output data/s2s/tau2-bench-demo
gigacompass validate-data tau2-bench --data data/s2s/tau2-bench-demo
gigacompass run tau2-bench --model gpt-live-1 --data data/s2s/tau2-bench-demo --simulate --all --run-id demo
```

查看[逐题模拟输出](../../../../examples/tau2-bench/output/README.md#zh-cn)和[计分汇总](../../../../examples/tau2-bench/output/aggregation/summary.json)。对刚生成的本地运行目录执行以下命令。模拟包仅供本地练习，实测提交前请阅读[社区 PR 流程](../../../../README_zh-CN.md#submit)。

```sh
ID=$(gigacompass export --run runs/s2s/tau2-bench/gpt-live-1/demo)
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

### 原始数据与其他流程

按[本地输入规范](../../../../docs/trials.md)准备私有 UTF-8 JSONL 清单。在 `media` 顺序记录各文件相对路径和 SHA-256。`fields.turns` 中每轮提供唯一的 `turn_id` 和从零开始的 `audio_index`，每段录音恰好使用一次。保留原始录音与轮次顺序。[音频转换程序](../../../../gigacompass/audio.py)将整型 WAV 混为单声道 PCM16。记录原格式、重采样、发送采样率、音色、噪声和语音结束判定。此流程不会从任务文本合成用户语音。

每次尝试设置 `scenario.version`、唯一的 `scenario.trial_id`、`scenario.initial` 和经审核的 `scenario.transitions`。每条规则按函数名、完整参数和可选的状态前提返回对外结果并更新内部状态。不同尝试之间重置状态。参见[执行规范](../../../../docs/execution.md#recorded-user-and-tool-environments)。

## 5. 提示词（Prompt）

采用相应的[领域政策和工具](https://github.com/sierra-research/tau2-bench/blob/v1.0.0/src/tau2/agent/README.md)。`fields.system_prompt` 填实际系统指令，`fields.tools` 存放对模型可见的工具定义。[request_context](../../../../gigacompass/tool_trials.py)追加序列化的历史和已完成的回调。可选的 `user_text` 只在该轮结束后加入历史。判分条件、目标状态和用户模拟器指令不交给被测模型。历史提示词和工具定义版本需查原始请求。

## 6. 推理配置

- 每段录音启动一个语音会话。工具调用由本地状态转换表匹配。同一会话中，相同调用编号和内容只生效一次，重试内容矛盾则报错。该基准禁用延迟回调。
- 固定[模型配置](../../../../configs/models/)、服务适配器版本、委派方式、生成参数、来电模拟器、时限和尝试次数。保留 `settings.json` 和 `observations.jsonl`。[采集程序](../../../../docs/collection.md)遇服务失败即停止，不自动重试。
- QwenAudio 3.1 Live 使用客户端模式，MOSS-Live 使用服务端模式。Plus 和 Flash 采用 `smart_turn_v2`，未记录的参数请留空。

## 7. 评分方法

[官方评分器](https://github.com/sierra-research/tau2-bench/blob/v1.0.0/src/tau2/evaluator/evaluator.py)按选定的奖励规则判定任务。本地回放要求每次已判定的尝试有布尔值 `passed`，例如 `{"id":"case-1","passed":true}`。仅凭发出工具调用无法判断任务成功。

[本地汇总](../../../../gigacompass/benchmarks/measurements.py)先在每个领域内计算有效尝试的成功率，再将三个领域等权平均，得到 `metrics.audio_overall`，范围 0–1，越高越好。任一领域没有有效尝试时总体值为空。明确失败计零，缺失预测、技术错误及有原因的排除项降低覆盖率。各领域的有效数量应分别记录。

[本期计分规则](../../../../results/s2s/snapshots/2027-01-01/scoring.json)直接使用数据第 46 行的 **Audio Overall** 百分数，在“智能体与工具使用”中占 1/5。QwenAudio 3.1 Live 通过 348/450（77.33%），MOSS-Live 通过 265/450（58.89%）。不要用分域展示值的均值覆盖榜单。Astra medium 的 446 条有效记录按三个领域、三轮共九项通过率等权平均，得 77.73%。

[gpt-live-1.2 (astra, high)](../../../../results/s2s/snapshots/2027-01-01/configurations/tau2-bench/gpt-live-1.2-astra-high.md) 的 Audio 任务有效 448/450，成功 362 轮。电信三轮分别计入 50、49、49 条。三域各三轮的通过率等权平均为 **80.84%**。

## 8. 与官方评测协议的差异

[官方语音运行器](https://github.com/sierra-research/tau2-bench/blob/v1.0.0/src/tau2/voice/README.md)支持与模拟来电者实时对话。本地使用固定录音配合状态转换，或导入已有判分。自适应对话、完整领域环境、评分器和实际选题均需另行验证。分开保存历史成绩与本地回放结果。

## 9. 离线验证

在项目根目录用 `python -m pip install -e .` 安装项目。完整覆盖的试验应返回退出码 0。有效覆盖不完整时，`trial` 写出指定的报告并返回退出码 1。

使用 Python 3.10 或更高版本，每次换用新输出路径。下列演练无需服务密钥。

```sh
gigacompass trial tau2-bench --example
python -m gigacompass.collection fixture tau2-bench runs/tau2-input
python -m gigacompass.collection run tau2-bench --model qwen-audio-3.1-live --rehearse --data runs/tau2-input/manifest.jsonl --limit 3 --run runs/tau2-check
```

[评分示例](../../../../gigacompass/benchmarks/trial_examples.py)中三个领域各有一条有效通过记录，预期 `audio_overall = 1`。采集演练用合成音频和本地回复验证三域路径，演练成功本身不提供独立判分。

有自己的清单和匹配的历史判分后，运行以下命令。

```sh
gigacompass trial tau2-bench --data data/tau2-bench/records.jsonl --check-data
gigacompass trial tau2-bench --data data/tau2-bench/records.jsonl --predictions grades.jsonl --output report.json
```

使用[采集后判分](../../../../docs/collection.md#collect-and-regrade)时，将 `passed` 与观测编号和摘要绑定，并附裁判模型、版本和评分标准。也可用实现 `collect` 与 `assess` 的可信[本地适配器](../../../../docs/trials.md#bring-your-own-adapter)替代历史判分。用 `--provider trusted_module:Adapter` 替换 `--predictions grades.jsonl`，并按实际模块和类名修改。[脚本化模拟](../../../../docs/episodes.md#scripted-tools)和演练结果均不进入榜单。真实调用需获得输入授权，可能产生费用。

## 样本覆盖与异常处理

采用音频任务成功率。具备分域试次记录时，按域和试次分别计算再等权。计划试次与网络重试分开计数。

同一计划试次的重试只计一次。有效错答保留在分母中，拒答与静默按本基准规则判定。区分网络异常、服务过滤、裁判失败和已判分回答。仅按已记录的排除项解释本期分母。缺少计数时无法断定为零或全覆盖。

[配置矩阵](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) · [评分协议](../../../../results/s2s/snapshots/2027-01-01/protocols/README.md#sample-coverage-and-failure-handling)
