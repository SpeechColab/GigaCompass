# SpeechFCEval · 语音函数调用

[六字段输入](#standard-input) · [JSONL](../../../../examples/speech-fc/standard/manifest.jsonl) · [一键跑测与历史回放](../../../../docs/s2s-runner_zh-CN.md) · [模拟输出](../../../../examples/speech-fc/output/README.md#zh-cn) · [结果包](../../../../examples/speech-fc/output/package.json) · `bench=speech-fc`

[English](README.md) · [评测目录](../../README.md) · [1 月 1 日成绩](../../../../results/s2s/snapshots/2027-01-01/benchmarks/speech-fc.md) · [模型配置与协议](../../../../results/s2s/records/speech-fc/v5.json)

模型听取一条语音请求，从候选工具中选择函数并填写参数。有些请求需要并行调用多个函数。评测只检查调用内容，不执行真实操作。

## 1. 数据来源

使用 [FunAudioLLM 的 SpeechFCEval 数据集](https://huggingface.co/datasets/FunAudioLLM/SpeechFCEval/blob/4c8a6ebcebce9caf7dd8f455ac183f47c1786553/README.md)及配套的 WAV 音频、候选函数和参考答案。数据卡列出两个英语 BFCL 子集、中文 SmartInteract 和两个中文 ACEBench 子集。上游对 BFCL 及 SmartInteract 使用基于 BFCL 的评分逻辑，两个 ACEBench 子集使用相应的 ACEBench 评分逻辑。录音需按数据使用条件另行获取。

## 2. 版本

本文核对的上游数据卡版本为 `4c8a6eb`。本地[批量评测](../../../../gigacompass/benchmarks/measurements.py)协议为 `speech-fc-observations-v1`，独立的[逐题评分程序](../../../../gigacompass/benchmarks/speech_fc.py)使用 `speech-fc-snapshot-v1`。请记录本次代码提交号和实际使用的协议。

2027-01-01 归档有 1,914 条候选样本的清单摘要，但数据集和评分器的历史版本均未记录。将某项成绩归到具体版本前，需核对原始样本清单和评分代码提交号。

## 3. 样本选择

下表对比[标准样本清单规模](../../../../gigacompass/benchmarks/speech_fc.py)和[两次运行的分子集有效数](../../../../results/s2s/snapshots/2027-01-01/benchmarks/speech-fc.md)。

| 清单类别 | 录音 | 标准题数 | GPT-Live-1 有效 | MOSS-Live 有效 |
| --- | --- | ---: | ---: | ---: |
| `SpeechFC_BFCL_Single` | 英语合成 | 578 | 578 | 578 |
| `SpeechFC_BFCL_Parallel` | 英语合成 | 372 | 372 | 372 |
| `SpeechFC_SmartInteract` | 中文合成 | 668 | 668 | 660 |
| `SpeechFC_ACEBench_Single` | 中文真人 | 208 | 208 | 207 |
| `SpeechFC_ACEBench_Parallel` | 中文真人 | 88 | 88 | 88 |
| **合计** | | **1,914** | **1,914** | **1,905** |

保留两个并行子集（合计 460 题）、重复出现的函数名和各自的参数列表。重发请求不增加独立题目数。按编号记录排除项。MOSS-Live 少计的 9 题中，SmartInteract 占 8 题，ACEBench Single 占 1 题。具体编号和原因需查原运行日志。

## 4. 预处理

<a name="standard-input"></a>

### 一键跑测的标准输入

[JSONL · 2 条合成样例](../../../../examples/speech-fc/standard/manifest.jsonl)

自备授权录音时，在 `data/s2s/speech-fc/manifest.jsonl` 中按 UTF-8 编码每行写一个对象，顶层仅含以下六项。音频路径相对清单目录或 `--audio-root`。更换音频后更新路径，并重新计算或省略音频哈希。

| 字段 | 填写说明 |
| --- | --- |
| `id` | 每条样本使用唯一非空字符串。配对条件也应分别编号。 |
| `media` | 一段语音请求，使用相对路径。 |
| `fields` | 填写 `system_prompt` 和 `functions` 列表。函数名要唯一，并给出参数定义。 |
| `target` | `calls` 列出参考调用的 `name` 和 `arguments`。示例中的 `[1]` 表示参数 `x` 的可接受值列表。 |
| `groups` | `category` 表示函数调用子集，示例为 `parallel`。 |
| `metadata` | 演示数据标记为 `synthetic=true`。自备数据可在此记录来源与版本。 |

<details>
<summary>展开查看首条完整样例（已格式化）</summary>

```json
{
  "fields": {
    "functions": [
      {
        "description": "Add one to x.",
        "name": "add",
        "parameters": {"properties": {"x": {"type": "integer"}}, "required": ["x"], "type": "object"}
      }
    ],
    "system_prompt": "You are a helpful assistant and asked to generate text tokens."
  },
  "groups": {"category": "parallel"},
  "id": "case-1",
  "media": [
    {
      "path": "silent.wav",
      "sha256": "2976da01e205a110c9fa41d47659e238a5c6d3c3f3137582f2949853faa201dd"
    }
  ],
  "metadata": {"synthetic": true},
  "target": {"calls": [{"arguments": {"x": [1]}, "name": "add"}]}
}
```

</details>

安装后从仓库根目录执行，输出目录需尚未创建。模板会在本地生成清单和配套的合成音频，仅供离线演练。

```sh
gigacompass template speech-fc --output data/s2s/speech-fc-demo
gigacompass validate-data speech-fc --data data/s2s/speech-fc-demo
gigacompass run speech-fc --model gpt-live-1 --data data/s2s/speech-fc-demo --simulate --all --run-id demo
```

查看[逐题模拟输出](../../../../examples/speech-fc/output/README.md#zh-cn)和[计分汇总](../../../../examples/speech-fc/output/aggregation/summary.json)。对刚生成的本地运行目录执行以下命令。模拟包仅供本地练习，实测提交前请阅读[社区 PR 流程](../../../../README_zh-CN.md#submit)。

```sh
ID=$(gigacompass export --run runs/s2s/speech-fc/gpt-live-1/demo)
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

`run` 使用这里的六字段清单。[旧版扁平清单](../../../../examples/speech-fc/manifest.jsonl) 与 `predictions.jsonl` 配套，供独立的 `evaluate` 示例使用。

### 原始数据与其他流程

保留原始音频和停顿。准备 UTF-8 编码的 JSONL 清单，每题编号唯一。[导入程序](../../../../gigacompass/staging.py)接受上游的 `category`、`dataset_key`、`file_name`、`function`、`ground_truth` 字段，也支持下面的本地结构。示例只展示格式。实际使用时需提供对应录音，有可信摘要时在每条媒体记录中加入 `sha256`。

```json
{"id":"example-01","groups":{"category":"SpeechFC_BFCL_Single"},"media":[{"path":"wav/example-01.wav"}],"fields":{"functions":[{"name":"add","parameters":{"type":"object","properties":{"x":{"type":"integer"}}}}]},"target":{"calls":[{"name":"add","arguments":{"x":[1]}}]}}
```

安装后在仓库根目录导入获授权的全量清单，校验媒体和子集规模。更换输入时同步更新本地版本标签。小样本试跑时跳过最后一条全量数量检查。

```sh
python -m gigacompass.staging speech-fc --source all data/raw/speech-fc/records.jsonl data/raw/speech-fc --revision local-v1
gigacompass trial speech-fc --data data/speech-fc/local-v1/trial/manifest.jsonl --check-data
python -m gigacompass.inventory speech-fc --data data/speech-fc/local-v1/trial/manifest.jsonl --reference-counts
```

[导入产物](../../../../docs/staging.md)包含来源信息、选样记录和文件摘要。单独检查数量不能确认音频内容。采集器将录音转换为单声道 PCM16，模型接口还可能重采样。分别记录源文件和实际发送格式，以及任何停顿调整。

## 5. 提示词（Prompt）

[当前实现](../../../../gigacompass/benchmarks/speech_fc.py)中的 `PROMPT` 为 “You are a helpful assistant and asked to generate text tokens.”。[采集器](../../../../gigacompass/collection.py)使用这条固定提示和当前题目的候选函数。它不会将问题转写、参考答案或 ACEBench 时间字段追加到这条提示中。历史测试有无增加时间信息、如何传递工具定义、不同模型有无额外提示，仍需查原始请求。

## 6. 推理配置

每条录音收集一次回答。`wav-session-v1` 路径按清单顺序选取前 `--limit` 条，首次服务失败后停止，不会自动重试收费请求。将模型标识与版本、输入输出采样率、说话结束判定、生成参数、超时和重试设置与 `settings.json`、`observations.jsonl` 一起保存。私有输入和凭据仅留在本地。[模型接口说明](../../../../docs/duplex-providers.md)描述当前可用的路径。

[配置矩阵](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv)中 GPT-Live-1 使用 Responses、`gpt-6.1-sol` 和 low，重测了并行子集。MOSS-Live 使用服务端原生工具，版本为 `1.1-2026-12-03`。各组完整请求参数的可用范围见配置页。

## 7. 评分方法

预测文件中的 `id` 必须与导入后的清单完全一致。示例输入对应的预测如下。

```json
{"id":"example-01","calls":[{"name":"add","arguments":{"x":1}}]}
```

```sh
gigacompass trial speech-fc --data data/speech-fc/local-v1/trial/manifest.jsonl --predictions grades.jsonl --output report.json
```

[匹配程序](../../../../gigacompass/benchmarks/speech_fc.py)要求调用数量相同、函数名精确匹配。参数键和字符串忽略大小写，并按参考答案的候选值、允许省略的字段及工具默认值判断。历史匹配规则可能让两次预测命中同一个参考调用，另一种严格规则要求预测与参考逐一配对。

- `metrics.mean` 和 `metrics.distinct_accuracy` 分别对应这两种规则，均以有效题为分母，范围为 0–1。错误请求、缺失预测和有原因记录的排除项会降低覆盖率。答错计有效零分。
- [本期第 51 个数据行](../../../../results/s2s/snapshots/2027-01-01/benchmarks/speech-fc.md)为百分制正式准确率，在“智能体与工具”能力中权重为 1/5。各子集答对题数之和除以有效题数之和，再乘 100。第 60 行的微平均 F1 单独用于诊断。gpt-live-1 (sol, low) 为 1,197/1,914（62.54%），moss-live-1.1-2026-12-03 的 1,905 道有效题准确率为 74.86%。

## 8. 与官方评测协议的差异

本地对各子集统一回放上述两种匹配规则，尚未证明它们与各上游评分器完全等价。GPT-Live-1 在并行调用中记录了 460 次重试，其中 313 条缩短停顿。调整版和原始音频应分开记录，仍需核对具体编号、停顿修改参数和最终结果的选取办法。使用可信的 `--provider package:Adapter` 替代已保存的预测时，适配器应实现 `generate(request)`，并核对实际调用格式和模型版本。

## 9. 离线验证

在仓库根目录使用 Python 3.10 或更高版本。从源码运行时可将 `gigacompass` 换成 `python -m gigacompass`。每次使用新的输出目录和文件名。

```sh
gigacompass trial speech-fc --example
python scripts/review.py speech-fc
```

第一条使用固定预测，退出码为 0，1/1 有效，`mean=1`、`distinct_accuracy=1`。第二条调用[复算脚本](../../../../scripts/review.py)，用[示例中的题数](../../../../examples/contracts/speech-fc.json)核对 gpt-live-1 (sol, low) 的 1,197/1,914（62.54%），无需重新逐题判分。

若要单独验证导入、模拟采集和评分流程，可运行以下命令，无需密钥。模拟回复与参考答案不同，预期 1/1 有效，两项准确率都为 **0**。两组演练结果均不进入榜单。

```sh
python -m gigacompass.collection fixture speech-fc runs/speech-fc-source
python -m gigacompass.staging speech-fc --source demo runs/speech-fc-source/manifest.jsonl runs/speech-fc-source --revision sample-v1 --per-source-limit 1
gigacompass trial speech-fc --data data/speech-fc/sample-v1/trial/manifest.jsonl --check-data
python -m gigacompass.collection run speech-fc --model qwen-audio-3.1-live --rehearse --limit 1 --data data/speech-fc/sample-v1/trial/manifest.jsonl --run runs/speech-fc-local
python -m gigacompass.collection grade --data data/speech-fc/sample-v1/trial/manifest.jsonl --run runs/speech-fc-local --output runs/speech-fc-local/report.json
```

## 本期观测口径

MOSS 得分 **74.86%，有效 1,905/1,914（99.53%），技术跳过 9 题**。另两题超时后补回，均计错。其他模型不排除这 9 题。子集准确率为 0–1，Parallel 合计与 BFCL、ACEBench 子集重叠。微平均按每题函数名多重集合匹配，再按调用数汇总。

## 样本覆盖与异常处理

按有效请求计分。已完成回答中漏调或参数错误计失败，明确的技术跳过不计。工具维度观测数不能相加。

同一计划试次的重试只计一次。有效错答保留在分母中，拒答与静默按本基准规则判定。区分网络异常、服务过滤、裁判失败和已判分回答。仅按已记录的排除项解释本期分母。缺少计数时无法断定为零或全覆盖。

[配置矩阵](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) · [评分协议](../../../../results/s2s/snapshots/2027-01-01/protocols/README.md#sample-coverage-and-failure-handling)
