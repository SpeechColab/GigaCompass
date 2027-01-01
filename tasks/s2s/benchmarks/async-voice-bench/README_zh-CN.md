# AsyncVoiceBench · 后台任务与追问

[六字段输入](#standard-input) · [JSONL](../../../../examples/async-voice-bench/manifest.jsonl) · [一键跑测与历史回放](../../../../docs/s2s-runner_zh-CN.md) · [模拟输出](../../../../examples/async-voice-bench/output/README.md#zh-cn) · [结果包](../../../../examples/async-voice-bench/output/package.json) · `bench=async-voice-bench`

[English](README.md) · [评测目录](../../README.md) · [2027-01-01 成绩](../../../../results/s2s/snapshots/2027-01-01/benchmarks/async-voice-bench.md) · [模型配置与协议](../../../../results/s2s/records/async-voice-bench/v4.json)

当后台任务尚未完成时，语音智能体能否修改或取消任务，并继续回答用户的追问？评测分别检查任务执行和对话响应。

## 1. 数据来源

[XLive 官方评测目录](https://github.com/HengtaoWu/xlive/tree/main/benchmark)提供会话格式、任务模拟环境、全双工运行器和评分说明。[Hugging Face 上的 AsyncVoiceBench](https://huggingface.co/datasets/HengtaoWu/AsyncVoiceBench)介绍了录音数据。使用获准访问的会话定义和对应 WAV 文件。参考转写、隐藏材料和评分细则保留在评测端。

## 2. 版本

- 本文参照[目录指定的数据版本](https://huggingface.co/datasets/HengtaoWu/AsyncVoiceBench/tree/ca4716d54186b63f75da15868c802b8a7eb8a499)和 [XLive 说明文档 `704ebf5`](https://github.com/HengtaoWu/xlive/blob/704ebf5111eca17682b1c7312239f8a71cd72368/benchmark/README.md)。
- [1 月 1 日协议记录](../../../../results/s2s/records/async-voice-bench/v4.json)含 100 段英语会话的候选清单校验值，数据和评分器版本均为空。需从原始运行资料确认实际会话清单、运行器、转写引擎和裁判版本，不能仅凭来源链接推断历史设置。
- 本地判分回放协议为 `async-voice-bench-observations-v1`，录音演练和服务采集用 `recorded-user-tools-v1`。

## 3. 样本选择

[官方数据说明](https://github.com/HengtaoWu/xlive/blob/704ebf5111eca17682b1c7312239f8a71cd72368/benchmark/README.md#dataset)列出 29 类模板下的 100 段英语会话，含 456 条语音和 199 次操作，其中启动 144 次、修改 38 次、取消 10 次、重试 7 次。以整段会话为一次尝试，保留会话编号、全部轮次和操作参考。维持原顺序，记录实际截取的范围、排除项和失败尝试，避免在重试中挑选最高成绩。

## 4. 预处理

<a name="standard-input"></a>

### 一键跑测的标准输入

[JSONL · 1 条合成样例](../../../../examples/async-voice-bench/manifest.jsonl)

自备授权录音时，在 `data/s2s/async-voice-bench/manifest.jsonl` 中按 UTF-8 编码每行写一个对象，顶层仅含以下六项。音频路径相对清单目录或 `--audio-root`。更换音频后更新路径，并重新计算或省略音频哈希。

| 字段 | 填写说明 |
| --- | --- |
| `id` | 每条样本使用唯一非空字符串。配对条件也应分别编号。 |
| `media` | 每个用户轮次对应一段录音，`audio_index` 从 0 开始引用列表中的音频。 |
| `fields` | 提供 `agent_context`、`tools` 和有序的 `turns`。示例含三个用户轮次和一次延迟返回的工具调用。 |
| `target` | 在 `required_ops` 中列出预期操作，每一项代表一次应完成的操作。 |
| `groups` | 无需分组时填写 `{}`。 |
| `metadata` | 用 `scenario.initial` 和 `scenario.transitions` 指定环境与状态转换。合成示例中 `delay_turns=1` 表示工具结果延后一轮返回。 |

<details>
<summary>展开查看首条完整样例（已格式化）</summary>

```json
{
  "fields": {
    "agent_context": {"currency": "USD", "weekday": "Monday"},
    "system_prompt": "Listen and reply to the user.",
    "tools": [
      {
        "description": "Record a simulated selection.",
        "name": "schedule_reminder",
        "parameters": {
          "additionalProperties": false,
          "properties": {"ticket": {"type": "string"}, "value": {"type": "string"}},
          "required": ["ticket", "value"],
          "type": "object"
        }
      }
    ],
    "turns": [
      {"audio_index": 0, "turn_id": "u1"},
      {"audio_index": 1, "turn_id": "u2"},
      {"audio_index": 2, "turn_id": "u3"}
    ]
  },
  "groups": {},
  "id": "case-1",
  "media": [
    {
      "path": "tone-0.wav",
      "sha256": "dc59b27f6f1041a8e868032a0ea0fcc55fba33e7d70fc96f62196b7bd7e914ce"
    },
    {
      "path": "tone-1.wav",
      "sha256": "6dea2ddcf5f3504412bd5632d1d53ea72f19e9c846f0abb5f551023daf68fd65"
    },
    {
      "path": "tone-2.wav",
      "sha256": "358a835b680156ad14c8920867a9f81e9b9979ed01281edcf2f76d0977654f08"
    }
  ],
  "metadata": {
    "scenario": {
      "initial": {},
      "transitions": [
        {
          "args": {"ticket": "demo-1", "value": "confirmed"},
          "delay_turns": 1,
          "function": "schedule_reminder",
          "output": {"status": "confirmed"},
          "updates": {"reserved": true}
        }
      ],
      "trial_id": "case-1",
      "version": "fixture-1"
    },
    "synthetic": true
  },
  "target": {"required_ops": ["schedule_reminder"]}
}
```

</details>

安装后从仓库根目录执行，输出目录需尚未创建。模板会在本地生成清单和配套的合成音频，仅供离线演练。

```sh
gigacompass template async-voice-bench --output data/s2s/async-voice-bench-demo
gigacompass validate-data async-voice-bench --data data/s2s/async-voice-bench-demo
gigacompass run async-voice-bench --model gpt-live-1 --data data/s2s/async-voice-bench-demo --simulate --all --run-id demo
```

查看[逐题模拟输出](../../../../examples/async-voice-bench/output/README.md#zh-cn)和[计分汇总](../../../../examples/async-voice-bench/output/aggregation/summary.json)。对刚生成的本地运行目录执行以下命令。模拟包仅供本地练习，实测提交前请阅读[社区 PR 流程](../../../../README_zh-CN.md#submit)。

```sh
ID=$(gigacompass export --run runs/s2s/async-voice-bench/gpt-live-1/demo)
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

### 原始数据与其他流程

将 `data/episodes/<episode_id>.json` 与 `data/audio/<episode_id>/` 下的文件配对，保留触发规则、时间、时区及来源。上游连续发送 16 kHz 单声道 PCM16，每帧 20 毫秒，包含静音。记录对停顿、重采样或语音边界判定所做的调整。

按[本地采集规范](../../../../docs/episodes.md#scripted-tools)为每条记录提供唯一 `id` 和有序的 `media`，内含相对路径与 SHA-256。用 `fields.turns` 的唯一 `turn_id` 和从零开始的 `audio_index` 将每段录音恰好映射一次。音频和事件共用同一计时起点。[WAV 转换器](../../../../gigacompass/audio.py)未指定目标采样率时保留原采样率，需另记服务端实际接收的采样率。

## 5. 提示词（Prompt）

上游向智能体提供公开上下文、领域目录和可调用工具，保留隐藏的用户目标和答案。本地固定 `fields.system_prompt` 和 `fields.tools`。[interactions.plan](../../../../gigacompass/interactions.py)仅从 `fields.agent_context` 选取已提供的 `now`、`weekday`、`user_city` 和 `currency` 字符串并追加到提示中。其他必需的公开背景应在经审核的指令中明确提供。

[request_context](../../../../gigacompass/tool_trials.py)追加已获授权的前序用户文本、生成回复、工具记录和完成的回调。保存提示词、工具定义和裁判模板的版本。各模型历史运行的完整提示词未记录。

## 6. 推理配置

每次尝试设置 `scenario.version`、唯一的 `scenario.trial_id`、内部初始状态 `scenario.initial` 及[状态转换规则](../../../../docs/execution.md#recorded-user-and-tool-environments)。各条规则匹配 `function`、完整 `args` 和可选的 `requires`，返回公开 `output` 并应用内部 `updates`。设置 `delay_turns = 1` 时，模型先收到待处理编号，下一轮开始时收到结果。每批运行只使用一个环境版本。

每段用户录音启动一个会话，调用编号只在该会话内生效，重试内容冲突会报错。保留[模型配置](../../../../configs/models/)、模型版本、生成参数、计时规则、转写设置、工具策略和初始状态。[历史配置表](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv)为 QwenAudio 3.1 Realtime Flash 记录了 `smart_turn_v2`，为 GPT-Realtime-2 记录了原生 high。其他解码与时序参数需查原始日志。服务采集遇失败即停止，不自动重试。

## 7. 评分方法

直接[回放判分](../../../../docs/trials.md)时，每条记录需提供匹配的 `id`、布尔值 `passed`、`follow_up` 计数对 [已回答数, 符合条件的追问数] 及事件列表 `events`。下例为合成数据。

```json
{"id":"case-1","passed":true,"follow_up":[1,2],"events":[{"id":"a","kind":"dispatch","ms":10},{"id":"a","kind":"callback","ms":20}]}
```

[本地评分器](../../../../gigacompass/benchmarks/measurements.py)要求时间戳非负且不倒退。同一编号只能派发一次，之后至多回调一次。存在未完成任务时不能判为通过。明确失败计零，技术错误、缺失预测和有理由的排除项降低覆盖率。

- `metrics.mean` 为有效会话的通过比例。上游 Pass@1 检查一次尝试中的操作、参数和最终任务状态。
- `metrics.ratios.follow_up` 先分别累加有效会话中已回答和符合条件的追问数，再相除。分母为零时为空。派发到回调之间的时间无法代表模型开始实质性作答的延迟。
- [本期计分规则](../../../../results/s2s/snapshots/2027-01-01/scoring.json)将第 81、82 数据行等权平均后转换为百分制，在“智能体与工具使用”中占 1/5，延迟仅供诊断。gpt-realtime-2 的[采集数量](../../../../results/s2s/snapshots/2027-01-01/configurations/async-voice-bench/gpt-realtime-2.md)为 94/100，裁判再排除一条，[实际计分 93 条](../../../../results/s2s/snapshots/2027-01-01/configurations/async-voice-bench/gpt-realtime-2.md)。记录值 0.688 和 0.782142857… 对应 73.51 分。追问回答率的分母应取符合条件的追问总数，不能直接用 93 代替。

## 8. 与官方评测协议的差异

[官方运行与计分方法](https://github.com/HengtaoWu/xlive/blob/704ebf5111eca17682b1c7312239f8a71cd72368/benchmark/README.md#metrics)使用连续双工播放、异步后台事件、程序判定和针对实际听到的语音所做的独立评判。官方分别报告各项指标，完整比较前需处理缺失记录和基础设施故障。GigaCompass 可对已有的部分判分进行回放。按轮次触发的本地回调无法验证真实延迟或官方任务成功率。比较成绩前需查运行器、观察时长、裁判和排除规则。

## 9. 离线验证

在项目根目录用 `python -m pip install -e .` 安装项目。完整覆盖的试验应返回退出码 0。有效覆盖不完整时，`trial` 写出指定的报告并返回退出码 1。

使用 Python 3.10 或更高版本，每次使用新目录。合成示例和演练都不会连接外部服务。

```sh
gigacompass trial async-voice-bench --example
python -m gigacompass.collection fixture async-voice-bench runs/async-input
python -m gigacompass.collection run async-voice-bench --model qwen-audio-3.1-live --rehearse --data runs/async-input/manifest.jsonl --limit 1 --run runs/async-check
```

[固定示例](../../../../gigacompass/benchmarks/trial_examples.py)应返回 `mean = 1` 和 `ratios.follow_up = 0.5`。[演练](../../../../tests/test_tool_trials.py)可在 `observations.jsonl` 中核对首轮待处理编号和下一轮完成的回调。演练不提供独立评分。

有私有清单和符合上文格式的历史判分后运行以下命令。

```sh
gigacompass trial async-voice-bench --data data/async-voice-bench/records.jsonl --check-data
gigacompass trial async-voice-bench --data data/async-voice-bench/records.jsonl --predictions grades.jsonl --output report.json
```

可使用实现 `collect` 和 `assess` 的可信试验插件替代历史判分。用 `--provider trusted_module:Adapter` 替换 `--predictions grades.jsonl`，并按实际模块和类名修改。采用[采集后判分](../../../../docs/collection.md#collect-and-regrade)时，提交 `passed`、`follow_up` 以及观测编号、摘要、裁判模型、版本与评分标准。`events` 由回放程序提供。本地试验不产生榜单资格。真实调用需使用授权录音，可能产生费用。

## 样本覆盖与异常处理

整例通过率与追问回答率等权。有效追问未获回答计失败。追问率按追问题数计算，不能用整例数代替。

同一计划试次的重试只计一次。有效错答保留在分母中，拒答与静默按本基准规则判定。区分网络异常、服务过滤、裁判失败和已判分回答。仅按已记录的排除项解释本期分母。缺少计数时无法断定为零或全覆盖。

[配置矩阵](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) · [评分协议](../../../../results/s2s/snapshots/2027-01-01/protocols/README.md#sample-coverage-and-failure-handling)
