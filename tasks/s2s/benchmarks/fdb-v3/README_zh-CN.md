# FDB v3.0 · 多步工具调用

[六字段输入](#standard-input) · [JSONL](../../../../examples/fdb-v3/manifest.jsonl) · [一键跑测与历史回放](../../../../docs/s2s-runner_zh-CN.md) · [模拟输出](../../../../examples/fdb-v3/output/README.md#zh-cn) · [结果包](../../../../examples/fdb-v3/output/package.json) · `bench=fdb-v3`

[English](README.md) · [评测目录](../../README.md) · [1 月 1 日成绩](../../../../results/s2s/snapshots/2027-01-01/benchmarks/fdb-v3.md) · [模型配置与协议](../../../../results/s2s/records/fdb-v3/v5.json)

用户用语音提出请求后，模型能否选全工具、填对参数？本期榜单采用首次尝试的工具调用成功率（Pass@1）。如果只想检查计分逻辑，可以直接看第 9 节的六题离线示例。

## 1. 数据来源

台湾大学团队在 [Full-Duplex-Bench v3 说明](https://github.com/DanielLin94144/Full-Duplex-Bench/tree/35c6a95dfb0070341b148498d590b589e0f0ce55/v3) 中提供了[录音与元数据入口](https://drive.google.com/file/d/1SO_4MTazWQ_jvCx0dtmpQ-t40bdd07yz/view?usp=sharing)。按数据使用条件获取文件。每条真人录音 `input.wav` 应与同一版本的场景、系统提示、工具定义及参考调用配对。录音和模型预测留在本地。

## 2. 版本

- 本文核对的上游代码为 [`35c6a95`](https://github.com/DanielLin94144/Full-Duplex-Bench/tree/35c6a95dfb0070341b148498d590b589e0f0ce55/v3)。下载的音频压缩包应另记版本或校验值。
- 本地[批量评测](../../../../gigacompass/benchmarks/fdb_batch.py)使用 `fdb-v3-batch-local-v1`，[单条诊断](../../../../gigacompass/benchmarks/fdb_probe.py)使用 `fdb-v3-local-tool-probe-v1`。两种报告不能混用。
- [2027-01-01 记录](../../../../results/s2s/records/fdb-v3/v5.json)中有 100 条候选录音的清单摘要，数据版本和评分器版本仍为空。复现历史成绩前，还需核对实际运行所选的样本编号和版本。

## 3. 样本选择

上游共 100 条录音、79 个场景、12 位说话人。同一场景由两人录制时按两条录音统计。本地评测集使用 12 个共用工具定义。保留录音顺序和重复调用，列出跳过和重试的编号及原因。单条试跑要另设版本，诊断程序只读取第一行。

## 4. 预处理

<a name="standard-input"></a>

### 一键跑测的标准输入

[根目录快速开始](../../../../README_zh-CN.md#run-fdb) · [两条完整样例](../../../../examples/fdb-v3/manifest.jsonl) · [模拟输出与逐题说明](../../../../examples/fdb-v3/output/README.md#zh-cn) · [输入校验代码](../../../../gigacompass/standard_input.py)

一键流程使用 `fdb-v3-run-v1`。自行获取授权数据，提供 `data/s2s/fdb-v3/manifest.jsonl` 或通过 `--data` 指定清单。UTF-8 编码，每行一个对象，顶层恰好包含下面六项。不要提交数据、录音或密钥。

| 字段 | FDB v3.0 要求 |
| --- | --- |
| `id` | 唯一非空字符串。同一场景的不同录音分别编号。 |
| `media` | 仅一个 WAV 的数组。每项的 `path` 相对清单目录或 `--audio-root`，不接受绝对路径、越界或符号链接。推荐 PCM16。 |
| `fields` | 非空 `system_prompt` 和 `tools` 数组，工具名唯一，`parameters` 为对象类型的参数定义。完整评测使用原提示和全部工具。 |
| `target` | `expected_tool_calls` 数组，每项包含 `function` 和 `args` 对象。保留重复调用及动态引用。参考答案只用于评分。 |
| `groups` | 对象。推荐提供字符串 `domain`、`difficulty` 和 `scenario_id` 供分组统计。 |
| `metadata` | 对象。可记录来源及版本。`synthetic=true` 的样例禁止真实调用。 |

清单中的 `sha256`、`sample_rate`、`channels`、`duration_ms`、`bytes` 可选。程序核对已填值并将缺省值写入本次运行的样本副本。校验涵盖全部行，`--limit N` 只决定实际采集的前 N 条。原始文件保持不变。

<details>
<summary>展开查看首条完整样例（已格式化）</summary>

```json
{
  "id": "demo-1",
  "media": [{"path": "audio/one.wav"}],
  "fields": {
    "system_prompt": "Use the tools to help the caller.",
    "tools": [
      {
        "name": "track_order",
        "parameters": {
          "type": "object",
          "properties": {"order_id": {"type": "string"}},
          "required": ["order_id"]
        }
      }
    ]
  },
  "target": {"expected_tool_calls": [{"function": "track_order", "args": {"order_id": "A1"}}]},
  "groups": {"domain": "shopping", "difficulty": "easy", "scenario_id": "order"},
  "metadata": {"synthetic": true, "version": "demo-v1"}
}
```

</details>

安装后从仓库根目录执行，输出目录需尚未创建。模板会在本地生成清单和配套的合成音频，仅供离线演练。

```sh
gigacompass template fdb-v3 --output data/s2s/fdb-v3-demo
gigacompass validate-data fdb-v3 --data data/s2s/fdb-v3-demo
gigacompass run fdb-v3 --model gpt-live-1 --data data/s2s/fdb-v3-demo --simulate --all --run-id demo
```

查看[逐题模拟输出](../../../../examples/fdb-v3/output/README.md#zh-cn)和[计分汇总](../../../../examples/fdb-v3/output/aggregation/summary.json)。对刚生成的本地运行目录执行以下命令。模拟包仅供本地练习，实测提交前请阅读[社区 PR 流程](../../../../README_zh-CN.md#submit)。

```sh
ID=$(gigacompass export --run runs/s2s/fdb-v3/gpt-live-1/demo)
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

<a name="run-output"></a>

### 逐题记录与汇总

每次运行单独写入 `runs/s2s/fdb-v3/<模型>/<运行编号>/`。终端打印实际目录。

| 文件 | 内容 |
| --- | --- |
| `run.json`、`config.json`、`samples.jsonl` | 启动时间、协议、模型及 Judge 配置、全量和选样摘要、实际样本清单 |
| `observations.jsonl`、`transport.jsonl`、`audio/` | 模型调用、工具回执、转写、传输记录、可用的回复音频 |
| `evidence/`、`judgments.jsonl`、`scores.jsonl` | 逐次请求检查点、参数判词和逐题得分。服务失败时另写 `errors.jsonl`。 |
| `aggregation/` | `report.md`、`summary.json`、`metrics.csv`、`subsets.csv`、`exclusions.csv` |

[工具模拟器](../../../../gigacompass/benchmarks/fdb_tools.py)为 12 种调用提供确定性回执，无真实交易。[判分器](../../../../gigacompass/benchmarks/fdb_judge.py)按工具名和次数匹配，同名按出现顺序配对。匹配失败是有效零分。匹配成功后，真实模式按每次调用请求 OpenAI Judge。轻量 Judge 与默认 `gpt-4o` 要分开报告。

本地规则 `fdb-pass-callback-v1` 与[上游评分器](https://github.com/DanielLin94144/Full-Duplex-Bench/blob/35c6a95dfb0070341b148498d590b589e0f0ce55/v3/evaluate_pass_rate.py)有差异。上游允许语义合理的动态值，本地按参考序号找到实际配对的前序工具，解析如 `$RESULT_0.products[0].product_id` 的值。缺失或不一致判错，代入后整组参数完全一致可判对，其余语义差异由 Judge 判定，并保留原判词。模拟工具的返回值与上游可能不同。判分服务失败会中止并保留缺项，避免混入其他评分方法。

覆盖率 = 已计分数 ÷ 选中数。全覆盖后，真实 `semantic_pass_at_1` = 通过数 ÷ 选中数。覆盖不足时此值为 `null`，命令退出码为 1。模拟运行只填 `simulated_pass_at_1`。分组按同样规则独立汇总。严格匹配和工具 F1 只统计已判样本。

`gigacompass aggregate --run <运行目录>` 从样本和检查点离线重建报告。保留原始证据及回复音频。续跑用原命令的 `--resume <运行编号>` 替换 `--run-id`，已保存的推理和 Judge 结果会复用。服务已收到请求而本地尚未保存结果时，中断后再次请求可能重复计费。

### 准备一条输入

为单条诊断建立 `one/records.jsonl`，按 UTF-8 编码每行写一个对象，在同一目录放入配套的授权 WAV 文件。下例只示范结构。

```json
{"id":"one","media":[{"path":"one.wav"}],"fields":{"system_prompt":"Use tools when needed.","tools":[{"name":"clock","parameters":{"type":"object","properties":{}}}]},"target":{"expected_tool_calls":[{"function":"clock","args":{}}]}}
```

将可信的文件校验值填入 `media[0].sha256`。旧版 trial 批量清单中每条记录都要带校验值、唯一编号和相对路径。保留录音原始采样率。遇到参考调用含有工具定义未列出的参数时，保留原值并检查警告。[采集器](../../../../gigacompass/collection.py)先校验文件，再转为单声道 16 位 PCM。[音频转换模块](../../../../gigacompass/audio.py)还可按模型接口要求重采样，应分别记下源文件和实际发送格式。

## 5. 提示词（Prompt）

传入每条样本原有的 `fields.system_prompt` 和 `fields.tools`。上面的示例文字仅用于说明格式。`target.expected_tool_calls` 只供评分端使用。记录提示模板、工具定义版本及可选参数。本期归档未包含每次会话的完整请求。

## 6. 推理配置

### 单条诊断和本地回放

在仓库根目录使用 Python 3.10 或更高版本。只有调用真实接口才需要安装相应服务依赖。将同一百炼北京工作空间的 `DASHSCOPE_API_KEY` 和 `BAILIAN_WORKSPACE_ID` 配置在本地环境中。`plan` 仅做本地预检，配置缺失时会提示，不会请求模型。

```sh
python -m pip install -e ".[s2s]"
gigacompass prepare --benchmark fdb-v3 --source-dir one --revision pilot --sample-rate 16000
gigacompass plan --benchmark fdb-v3 --model qwen-audio-3.1-live --revision pilot --sample-rate 16000
```

[当前 Qwen Live 接口](../../../../gigacompass/qwen_live.py)请求 `qwen-audio-3.1-live`，前端为 `qwen-audio-4.0-realtime-preview`，音色为 `yunshu`。输入按 16 kHz 单声道 PCM16、每帧 20 毫秒播放，末尾补 5 秒静音，按 24 kHz 接收音频。尾部等待时间固定，可能截断较晚的输出。不同调用编号各收到一次模拟回执，不执行工具，也不委派给其他模型。其他模型的速率和限制见[接口配置说明](../../../../docs/duplex-providers.md)。

**以下一步会请求真实服务，可能产生费用。** 仅在数据与接口均获授权后使用，每次选新运行名。

```sh
gigacompass evaluate --benchmark fdb-v3 --model qwen-audio-3.1-live --revision pilot --sample-rate 16000 --limit 1 --save pilot-one
```

已有成功完成通信的单条报告时，可在相同样本编号、录音和工具定义的缓存上离线回放，无需密钥。

```sh
gigacompass evaluate --benchmark fdb-v3 --predictions runs/pilot-one.json --revision pilot --sample-rate 16000 --limit 1 --offline
```

### 多条离线评测

[批量回放](../../../../docs/trials.md)时，用相同编号关联输入清单和 UTF-8 JSONL 预测。模型没有调用任何工具时写空数组 `calls: []`。与示例输入配套的预测如下。

```json
{"id":"one","calls":[{"function":"clock","args":{},"call_id":"t1","elapsed_ms":210}]}
```

```sh
gigacompass trial fdb-v3 --data data/fdb-v3/records.jsonl --check-data
gigacompass trial fdb-v3 --data data/fdb-v3/records.jsonl --predictions predictions.jsonl --output report.json
gigacompass trial fdb-v3 --data data/fdb-v3/records.jsonl --predictions report.json --output rescored.json
```

若已安装可信适配器，可用实现 `generate(request)` 的 `--provider package:Adapter` 替换预测文件参数。适配器负责会话状态并返回最终工具调用。模型配置、模拟采集及获授权后的服务调用见[完整流程](../../../../README_zh-CN.md#run-fdb)。分别记录各模型的版本、生成参数、超时、重试和回调时序，历史批次的设置可能不同。

## 7. 评分方法

| 本地字段 | 判分规则 |
| --- | --- |
| `strict_accuracy` | 在有效题中，函数名和参数全部严格匹配的题目占比。忽略调用顺序和 JSON 对象键的顺序，保留调用次数。日期字符串不同就判为不一致。 |
| `tool_selection_f1` | 每题分别按工具名称统计重复次数，用匹配数的两倍除以预测和参考调用总数，再对有效题取平均。两个列表都空时得 1。 |
| `first_call_ms` | 仅对有首个调用时间戳的样本取毫秒均值，同时报告其数量 `timed`。 |
| `semantic_pass_at_1` | run 自动生成判分，trial 汇总外部导入的布尔判分 `semantic.passed`。所有有效题都要有判分，且非空的裁判标识 `judge`、版本 `version`、评分细则 `rubric` 一致。缺判时留空，混用版本会报错。 |

同一调用编号的相同内容只计一次，内容冲突时校验失败。答错属于有效零分，缺失预测和服务错误降低覆盖率。单条诊断不计算语义通过率。

[本期成绩](../../../../results/s2s/snapshots/2027-01-01/benchmarks/fdb-v3.md)取第 61 个数据行乘 100，占“智能体与工具”能力的五分之一。[moss-live-1.1-2026-12-03](../../../../results/s2s/snapshots/2027-01-01/configurations/fdb-v3/moss-live.md) 语义匹配通过 57/100，严格匹配通过 47/100，榜单采用 57 分。[seeduplex-1.2.6.1](../../../../results/s2s/snapshots/2027-01-01/configurations/fdb-v3/seeduplex.md) 请求的会话版本为 `1.2.6.1`，服务未回显版本，语义匹配通过 64/100，严格匹配通过 55/100，榜单采用 64 分。

## 8. 与官方评测协议的差异

[上游流程](https://github.com/DanielLin94144/Full-Duplex-Bench/tree/35c6a95dfb0070341b148498d590b589e0f0ce55/v3)包含 LiveKit 实时播放、模拟工具后端、转写和延迟分析。[上游通过率评分器](https://github.com/DanielLin94144/Full-Duplex-Bench/blob/35c6a95dfb0070341b148498d590b589e0f0ce55/v3/evaluate_pass_rate.py)可以判断参数在语义上是否等价。本地回放根据已保存的调用还原回调顺序，并导入外部语义判分。它无法还原上游模拟器、裁判或真实延迟。请分开报告真实通信记录、严格匹配结果和语义得分。

## 9. 离线验证

在仓库根目录使用 Python 3.10 或更高版本。未安装命令行工具时，将 `gigacompass` 替换为 `python -m gigacompass`。每次使用未占用的输出路径。

```sh
gigacompass trial fdb-v3 --example --output demo.json
gigacompass trial fdb-v3 --example --predictions demo.json --output replay.json
```

请分开执行两行命令。两次都应写出报告并**返回退出码 1**。6 条样例中 4 条有效、1 条超时、1 条缺失预测。预期 `strict_accuracy=0.5`、`tool_selection_f1=0.75`、2 条计时样本的 `first_call_ms=120`、`semantic_pass_at_1=null`。示例结果不进入排行榜。单条诊断的离线测试可运行 `python -m unittest discover -s tests -p test_live.py`。

## 本期观测口径

**MOSS 的三项估算仅供参考。** 填充语率、打断率和任务完成时延使用音频启动事件与 Parakeet 词级时间戳重建。100 条录音中 99 条有接话，工具 Pass@1 为 57/100。每项观测的分母单独列出。

## 样本覆盖与异常处理

按有效录音中首次工具调用成功率计分。有效轮次中的错调与漏调计失败。质量与时延仅供观测。

同一计划试次的重试只计一次。有效错答保留在分母中，拒答与静默按本基准规则判定。区分网络异常、服务过滤、裁判失败和已判分回答。仅按已记录的排除项解释本期分母。缺少计数时无法断定为零或全覆盖。

[配置矩阵](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) · [评分协议](../../../../results/s2s/snapshots/2027-01-01/protocols/README.md#sample-coverage-and-failure-handling)
