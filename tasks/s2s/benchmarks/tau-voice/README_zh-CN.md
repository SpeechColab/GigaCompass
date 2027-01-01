# τ-Voice 1.0 · 任务完成率

[六字段输入](#standard-input) · [JSONL](../../../../examples/tau-voice/manifest.jsonl) · [一键跑测与历史回放](../../../../docs/s2s-runner_zh-CN.md) · [模拟输出](../../../../examples/tau-voice/output/README.md#zh-cn) · [结果包](../../../../examples/tau-voice/output/package.json) · `bench=tau-voice`

[English](README.md) · [评测目录](../../README.md) · [2027-01-01 成绩](../../../../results/s2s/snapshots/2027-01-01/benchmarks/tau-voice.md) · [模型配置与协议](../../../../results/s2s/records/tau-voice/v4.json)

本基准检查语音智能体能否完成客服任务。任务是否成功与对话轮次衔接是否自然分开评价。

## 1. 数据来源

[τ-Voice 论文](https://arxiv.org/abs/2603.13686)介绍了英语全双工评测。按 [Sierra τ-Bench](https://github.com/sierra-research/tau2-bench) 的使用条件获取任务、政策、数据库和模拟器。录音评测还需经授权且已按轮次对齐的用户语音，公开任务描述无法代替这些录音。

## 2. 版本

使用[上游基准选择表](https://github.com/sierra-research/tau2-bench/blob/9daa383b5fe51615248e320759c86a9e100ba5fa/README.md)时显式选择 `voice-v1`。该提交中原生音频模式默认采用多语言 `voice-v2`。应固定上游提交号、模拟来电者配置、运行环境、语音条件和评分器。

[1 月 1 日配置](../../../../results/s2s/records/tau-voice/v4.json)包含 278 题候选清单的校验值和十组模型配置，但没有指定确切的数据和评分器版本。逐批核对实际运行清单。本地计分协议为 `tau-voice-local-replay-v1`，录音采集协议为 `recorded-user-tools-v1`。

## 3. 样本选择

英语 1.0 版本共 **278 题**，其中航空 50 题、零售 114 题、电信 114 题。保留原题编号、`fields.domain` 和非空的 `target.evaluation_criteria.reward_basis` 判分条件列表。每次尝试在 JSONL 中使用唯一 `id`。重复测试时需记录轮次及汇总规则。与 [Tau2Bench 的 450 次尝试](../tau2-bench/README_zh-CN.md)分开统计。

按[模型配置](../../../../results/s2s/snapshots/2027-01-01/benchmarks/tau-voice.md)，九组配置各有 278 条有效记录，seeduplex-1.2.6.1 有 276 条。未记录两条缺失样本的编号及原因。

## 4. 预处理

<a name="standard-input"></a>

### 一键跑测的标准输入

[JSONL · 1 条合成样例](../../../../examples/tau-voice/manifest.jsonl)

自备授权录音时，在 `data/s2s/tau-voice/manifest.jsonl` 中按 UTF-8 编码每行写一个对象，顶层仅含以下六项。音频路径相对清单目录或 `--audio-root`。更换音频后更新路径，并重新计算或省略音频哈希。

| 字段 | 填写说明 |
| --- | --- |
| `id` | 每条样本使用唯一非空字符串。配对条件也应分别编号。 |
| `media` | 每个用户轮次对应一段录音，`audio_index` 从 0 开始引用列表中的音频。 |
| `fields` | 填写任务 `domain`、可用的 `tools` 和有序 `turns`。示例演示零售场景中的商品预订。 |
| `target` | 在 `evaluation_criteria.reward_basis` 中列出奖励条件，示例检查数据库状态（`DB`）。 |
| `groups` | 无需分组时填写 `{}`。 |
| `metadata` | 在 `scenario` 中保存初始状态和工具状态转换，勿写入模型提示。示例标记为合成数据。 |

<details>
<summary>展开查看首条完整样例（已格式化）</summary>

```json
{
  "fields": {
    "domain": "retail",
    "system_prompt": "Listen and reply to the user.",
    "tools": [
      {
        "description": "Record a simulated selection.",
        "name": "reserve_item",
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
  "groups": {},
  "id": "trial-1",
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
          "function": "reserve_item",
          "output": {"status": "confirmed"},
          "updates": {"reserved": true}
        }
      ],
      "trial_id": "trial-1",
      "user_messages": ["Reserve item", "Confirm"],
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
gigacompass template tau-voice --output data/s2s/tau-voice-demo
gigacompass validate-data tau-voice --data data/s2s/tau-voice-demo
gigacompass run tau-voice --model gpt-live-1 --data data/s2s/tau-voice-demo --simulate --all --run-id demo
```

查看[逐题模拟输出](../../../../examples/tau-voice/output/README.md#zh-cn)和[计分汇总](../../../../examples/tau-voice/output/aggregation/summary.json)。对刚生成的本地运行目录执行以下命令。模拟包仅供本地练习，实测提交前请阅读[社区 PR 流程](../../../../README_zh-CN.md#submit)。

```sh
ID=$(gigacompass export --run runs/s2s/tau-voice/gpt-live-1/demo)
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

### 原始数据与其他流程

- **判分回放**需要[输入清单](../../../../docs/trials.md)和编号一致的预测记录。核对模拟状态时保留 `scenario.initial` 及原始动作和状态更新顺序。
- **录音采集**在 `media` 中按顺序保存相对路径和 SHA-256。`fields.turns` 中每轮有唯一 `turn_id` 与从零开始的 `audio_index`。每段录音用一次，保留时序信息并记录裁剪和格式转换。[WAV 转换](../../../../gigacompass/audio.py)将整型 PCM 转为 16 位单声道。传输采样率需另行记录。
- 同一批次只使用一个 `scenario.version`，各次尝试有唯一的 `scenario.trial_id` 和独立初始状态。[状态转换规则](../../../../docs/execution.md#recorded-user-and-tool-environments)指定 `function`、`args`、`output`、`updates` 和可选的状态前提。

## 5. 提示词（Prompt）

把实际领域指令放入 `fields.system_prompt`，将模型可见的工具定义写入 `fields.tools`。[录音请求](../../../../gigacompass/tool_trials.py)还附上已生成的历史回复、获准使用的前序用户文本和工具记录。判分目标与内部状态不进入这些请求。需回查原始运行的系统提示、来电模拟器提示版本、音色与噪声参数，现有快照无法证明这些设置。

另一条[本地试验插件路径](../../../../gigacompass/benchmarks/conversations.py)按 `scenario.user_messages` 中的文本逐轮交互。可信插件的 `respond` 接收当前模拟状态与领域，完成交互后由 `reward` 评分。插件应将内部状态保留在本地。

## 6. 推理配置

每轮用户录音启动一个语音会话，工具操作对本地状态即时生效。同一会话中重复提交相同调用编号和内容，只执行一次。冲突重试报错。每次尝试都重置环境，保留[模型和服务配置](../../../../configs/models/)、生成参数、会话时限、委派方式与错误日志。[服务采集](../../../../docs/collection.md)遇到失败会停止，不自动重试。

[配置矩阵](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv)列出了 QwenAudio 3.1 Live 的客户端模式、GPT-Realtime-2 的原生 high、SeedDuplex 的直连和 MOSS-Live 的服务端模式。比较成绩前需核对模拟器、工具和评分版本。

## 7. 评分方法

每条记录的 `rewards` 必须恰好覆盖声明的判分条件，各值均为布尔型，全部通过才算成功。只检查数据库时，判分示例为 `{"id":"trial-1","rewards":{"DB":true},"interaction":false}`。可选的 `actions` 含 `call_id` 和 `updates`。[本地评分器](../../../../gigacompass/benchmarks/conversations.py)对同一动作去重，重试内容冲突或提供的最终 `state` 与回放结果不一致时会报错。

- `metrics.task_success` 为全部领域的成功数除以有效尝试数，范围 0–1，越高越好。明确判为失败计零，预测缺失和技术错误降低覆盖率。无有效记录时为空。
- `metrics.interaction` 只对另行提供的交互布尔标注求平均，同时报告标注数 `rated`。该指标不改变任务得分。
- [本期榜单](../../../../results/s2s/snapshots/2027-01-01/scoring.json)把第 75 数据行乘以 100，计入“智能体与工具使用”，权重 1/5。SeedDuplex 计划 278 题，按 88/276 得 **31.88%**。各领域有效分母不同，不能直接取三域通过率的算术平均值。

## 8. 与官方评测协议的差异

[上游评分器](https://github.com/sierra-research/tau2-bench/blob/9daa383b5fe51615248e320759c86a9e100ba5fa/docs/evaluation.md)可根据最终环境和必须传达的信息计算各项奖励。本地判分回放读取已有布尔判断。脚本化对话和固定录音无法证明自适应来电者会如何打断或回应。原始用户模拟器、奖励评测程序及双工时序需另行验证。1.0 计分组只采用任务完成率。

## 9. 离线验证

在项目根目录用 `python -m pip install -e .` 安装项目。完整覆盖的试验应返回退出码 0。有效覆盖不完整时，`trial` 写出指定的报告并返回退出码 1。

使用 Python 3.10 或更高版本。示例和演练无需密钥。

```sh
gigacompass trial tau-voice --example
python -m gigacompass.collection fixture tau-voice runs/tau-voice-input
python -m gigacompass.collection run tau-voice --model qwen-audio-3.1-live --rehearse --data runs/tau-voice-input/manifest.jsonl --limit 1 --run runs/tau-voice-check
```

预期示例有一条有效记录，工具重试后仅一个动作生效，`task_success = 1`、`interaction = 0`、`rated = 1`。另两条命令用合成录音验证[录音采集路径](../../../../tests/test_tool_trials.py)。评分还需另行提供独立判定。

准备好自己的清单和已有判分后，使用新的输出路径运行。

```sh
gigacompass trial tau-voice --data data/tau-voice/records.jsonl --check-data
gigacompass trial tau-voice --data data/tau-voice/records.jsonl --predictions trials.jsonl --output tau-voice-report.json
```

采用[采集后判分](../../../../docs/collection.md#collect-and-regrade)时，将 `rewards` 与观测编号、摘要、裁判模型、版本和评分标准绑定。回放程序提供动作和状态证据。[模拟](../../../../docs/episodes.md#scripted-tools)和演练结果均不纳入榜单。真实调用需经授权，可能产生费用。

## 样本覆盖与异常处理

按 1.0 版本有效任务计算完成率，保留有效失败。其他版本或试次的汇总单列观测。

同一计划试次的重试只计一次。有效错答保留在分母中，拒答与静默按本基准规则判定。区分网络异常、服务过滤、裁判失败和已判分回答。仅按已记录的排除项解释本期分母。缺少计数时无法断定为零或全覆盖。

[配置矩阵](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) · [评分协议](../../../../results/s2s/snapshots/2027-01-01/protocols/README.md#sample-coverage-and-failure-handling)
