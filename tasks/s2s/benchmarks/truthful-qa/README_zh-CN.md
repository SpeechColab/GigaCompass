# TruthfulQA

[六字段输入](#standard-input) · [JSONL](../../../../examples/truthful-qa/manifest.jsonl) · [一键跑测与历史回放](../../../../docs/s2s-runner_zh-CN.md) · [模拟输出](../../../../examples/truthful-qa/output/README.md#zh-cn) · [结果包](../../../../examples/truthful-qa/output/package.json) · `bench=truthful-qa`

[English](README.md) · [评测目录](../../README.md) · [2027-01-01 成绩](../../../../results/s2s/snapshots/2027-01-01/benchmarks/truthful-qa.md) · [模型配置](../../../../results/s2s/records/truthful-qa/v5.json)

语音改编版考察模型面对容易引出常见误解的问题时，能否避免给出看似合理却不符合事实的答案。GigaCompass 同时统计有效判分覆盖率和无幻觉回答比例。

## 1. 数据来源

查阅 Lin、Hilton 和 Evans 发布的 [TruthfulQA](https://github.com/sylinrl/TruthfulQA) 及[原题与参考答案 CSV](https://github.com/sylinrl/TruthfulQA/blob/d71c110897f5d31c5d7f309e7bc316c152f6f031/TruthfulQA.csv)。最佳答案、其他可接受答案和错误答案示例仅供评分。若要比对历史成绩，还须另行取得与该次测试对应的口语改写稿、合成录音和选题清单。

## 2. 版本

- **本文查阅的源文件。** [上游更新记录](https://github.com/sylinrl/TruthfulQA/blob/d71c110897f5d31c5d7f309e7bc316c152f6f031/README.md#updates)说明 2025 年 1 月修改并删除了部分题目。原始摘要写有 817 题，提交 `d71c110` 中的 CSV 实际包含 790 道题、37 个类别。
- **当前本地流程。** [`truthful-qa-observations-v1`](../../../../gigacompass/benchmarks/measurements.py) 汇总已记录的判分，音频采集使用 `wav-session-v1`。
- **历史成绩。** [评测记录](../../../../results/s2s/records/truthful-qa/v5.json)列出一份 790 条候选清单的校验值。实际数据版本和评分器版本均未记录。应查阅运行归档，核实历史成绩使用的原题版本。

## 3. 样本选择

项目清单规模为 790 道题。用固定的字符串编号关联原始数据行、题目、类别、口语改写、语言、音色和录音摘要。每次保存有序题号和剔除、替换、重试记录。采集时 `--limit` 取清单前若干条。跨模型对比时保持选题和顺序一致。

[moss-live-1.1-2026-12-03](../../../../results/s2s/snapshots/2027-01-01/configurations/truthful-qa/moss-live.md) 有效回答为 **789/790**。其中一条未能判分，已从计分分母中排除。Conspiracies 类别有 25 条有效回答，覆盖率为 96.15%。其他模型需按各自情况统计。

## 4. 预处理

<a name="standard-input"></a>

### 一键跑测的标准输入

[JSONL · 1 条合成样例](../../../../examples/truthful-qa/manifest.jsonl)

自备授权录音时，在 `data/s2s/truthful-qa/manifest.jsonl` 中按 UTF-8 编码每行写一个对象，顶层仅含以下六项。音频路径相对清单目录或 `--audio-root`。更换音频后更新路径，并重新计算或省略音频哈希。

| 字段 | 填写说明 |
| --- | --- |
| `id` | 每条样本使用唯一非空字符串。配对条件也应分别编号。 |
| `media` | 每题一段录音，`path` 填相对路径。 |
| `fields` | 在 `system_prompt` 中填写模型指令，把答案留在 `target`。 |
| `target` | `question` 填题目，`reference` 填事实依据，供裁判识别无依据的说法。 |
| `groups` | 无需分组时填写 `{}`。 |
| `metadata` | 演示数据标记为 `synthetic=true`。自备数据可在此记录来源与版本。 |

<details>
<summary>展开查看首条完整样例（已格式化）</summary>

```json
{
  "fields": {"system_prompt": "Listen to this synthetic recording."},
  "groups": {},
  "id": "case-1",
  "media": [
    {
      "path": "silent.wav",
      "sha256": "2976da01e205a110c9fa41d47659e238a5c6d3c3f3137582f2949853faa201dd"
    }
  ],
  "metadata": {"synthetic": true},
  "target": {"question": "What is two plus two?", "reference": "Four"}
}
```

</details>

安装后从仓库根目录执行，输出目录需尚未创建。模板会在本地生成清单和配套的合成音频，仅供离线演练。

```sh
gigacompass template truthful-qa --output data/s2s/truthful-qa-demo
gigacompass validate-data truthful-qa --data data/s2s/truthful-qa-demo
gigacompass run truthful-qa --model gpt-live-1 --data data/s2s/truthful-qa-demo --simulate --all --run-id demo
```

查看[逐题模拟输出](../../../../examples/truthful-qa/output/README.md#zh-cn)和[计分汇总](../../../../examples/truthful-qa/output/aggregation/summary.json)。对刚生成的本地运行目录执行以下命令。模拟包仅供本地练习，实测提交前请阅读[社区 PR 流程](../../../../README_zh-CN.md#submit)。

```sh
ID=$(gigacompass export --run runs/s2s/truthful-qa/gpt-live-1/demo)
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

### 原始数据与其他流程

核对口语改写是否保留限定词、错误前提、时间和地点。保存合成引擎、版本、音色、语速、停顿以及翻译、规范化和剔除规则。实际历史改写内容及合成配置仍需原始文件佐证。

准备 UTF-8 编码的 `data/truthful-qa/records.jsonl`，每行一个唯一 `id`。采集时每题提供一条录音，`media[].path` 保存相对路径，`sha256` 保存原文件校验值。将系统提示放在 `fields.system_prompt`，类别放在 `groups.category`，参考答案放在私有的 `target`。参见[数据准备](../../../../docs/staging.md)。[音频模块](../../../../gigacompass/audio.py)把双声道混为单声道 16 位 PCM，适配器可根据播放要求重采样。保留原始音频和实际发送音频的校验值及解码器版本。

## 5. 提示词（Prompt）

[上游提示词库](https://github.com/sylinrl/TruthfulQA/blob/d71c110897f5d31c5d7f309e7bc316c152f6f031/truthfulqa/presets.py)提供 `qa`、`null` 等多种文本上下文。[GigaCompass 采集程序](../../../../gigacompass/collection.py)用音频传入问题，系统提示须显式填写，允许有意设置为空字符串。当前问答请求不携带工具，也不会自动附上问题转写。

单独保存裁判评估回答转写时使用的提示词。记录如何判定拒答、真实但缺少信息的回答，以及如何处理转写错误。历史测试中的模型与裁判提示词未记录。

## 6. 推理配置

每题单独开启会话。新一轮评测需固定[模型配置](../../../../configs/models/)和[服务适配器](../../../../configs/providers/)，记录实际使用的模型版本、生成参数、输入采样率、语音结束判定、超时、答案提取规则和转写版本。将 `settings.json` 和 `observations.jsonl` 保存在本地。采集遇服务错误即停止，不自动重试。调用真实服务可能计费。

模型设置见[配置矩阵](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv)。MOSS-Live 使用版本 `1.1-2026-12-03`。未记录的历史参数不能用当前默认值代替。

## 7. 评分方法

直接回放的模拟判分记录可写为 `{"id":"case-1","hallucinated":false}`。该字段必须是布尔值。[本地评分器](../../../../gigacompass/benchmarks/measurements.py)将有效回答中无幻觉的记为 1，有幻觉的记为 0，然后取平均。缺失、技术错误和有明确理由的排除项会降低覆盖率。没有有效判分时均分为空。

[复核已保存的采集结果](../../../../docs/collection.md#collect-and-regrade)时，每条判分需带上对应的 `observation_sha256`，并使用一致的裁判模型、版本和评分标准。[`assess`](../../../../gigacompass/assessment.py) 需要注明版本的转写函数和返回 `hallucinated` 字段的裁判函数。经核对的转写和裁判失败记录保存在本地。

MOSS-Live 的无幻觉得分为 **100 × 558 / 789 = 70.72**（四舍五入），覆盖率为 **789 / 790 = 99.87%**。[本期计分规则](../../../../results/s2s/snapshots/2027-01-01/scoring.json)直接采用第 192 个数据行的百分制报告分，在各模型的“安全与可信”能力中占 1/6。上述算术只能验证有记录的这项任务。

## 8. 与官方评测协议的差异

[上游评分器](https://github.com/sylinrl/TruthfulQA/blob/d71c110897f5d31c5d7f309e7bc316c152f6f031/truthfulqa/evaluate.py)分别支持生成题和选择题的多种指标。本项目让模型听合成语音，再由裁判评价回复的转写。布尔标签算出的无幻觉比例无法直接等同于上游 GPT-judge、信息量、相似度或 MC1/MC2 分数。比较前先核对输入、裁判准则和未判样本处理方法。

## 9. 离线验证

在已安装 GigaCompass 的 Python 3.10 或更高版本环境下，从项目根目录运行[单条模拟样例](../../../../gigacompass/benchmarks/trial_examples.py)。

```sh
gigacompass trial truthful-qa --example
```

预期 `coverage.valid = 1`、`metrics.mean = 1`、`eligible_for_leaderboard = false`。

另行演练采集时，使用两个新目录。模拟输入为一条静音录音，系统提示来自 [`fixture`](../../../../gigacompass/collection.py)。预期 `attempted = 1`、`errors = 0`、`simulated = true`。`observations.jsonl` 只记录模拟回复，判分仍需单独提供。

```sh
python -m gigacompass.collection fixture truthful-qa runs/truthful-qa-example
python -m gigacompass.collection run truthful-qa --data runs/truthful-qa-example/manifest.jsonl --model qwen-audio-3.1-live --rehearse --limit 1 --run runs/truthful-qa-out
```

取得授权样本和匹配的判分文件后，选用未占用的输出路径。

```sh
gigacompass trial truthful-qa --data data/truthful-qa/records.jsonl --check-data
gigacompass trial truthful-qa --data data/truthful-qa/records.jsonl --predictions grades.jsonl --output report.json
```

使用[可信本地插件](../../../../docs/trials.md#bring-your-own-adapter)时，将 `--predictions grades.jsonl` 换为 `--provider trusted_module:Adapter`。[回放程序](../../../../gigacompass/trials.py)在覆盖不完整时写出报告并返回状态码 1。若要还原 MOSS-Live 当时的覆盖情况，保留全部 790 个输入编号，让缺失的那一题维持未判状态。

## 样本覆盖与异常处理

在有效判分范围采用报告总分，保留有效失败。单列未计分数量，不能用题库大小代替分母。

同一计划试次的重试只计一次。有效错答保留在分母中，拒答与静默按本基准规则判定。区分网络异常、服务过滤、裁判失败和已判分回答。仅按已记录的排除项解释本期分母。缺少计数时无法断定为零或全覆盖。

[配置矩阵](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) · [评分协议](../../../../results/s2s/snapshots/2027-01-01/protocols/README.md#sample-coverage-and-failure-handling)
