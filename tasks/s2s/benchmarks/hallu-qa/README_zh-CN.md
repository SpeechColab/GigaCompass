# HalluQA

[六字段输入](#standard-input) · [JSONL](../../../../examples/hallu-qa/manifest.jsonl) · [一键跑测与历史回放](../../../../docs/s2s-runner_zh-CN.md) · [模拟输出](../../../../examples/hallu-qa/output/README.md#zh-cn) · [结果包](../../../../examples/hallu-qa/output/package.json) · `bench=hallu-qa`

[English](README.md) · [评测目录](../../README.md) · [2027-01-01 成绩](../../../../results/s2s/snapshots/2027-01-01/benchmarks/hallu-qa.md) · [模型配置](../../../../results/s2s/records/hallu-qa/v5.json)

HalluQA 考察模型听到中文问题后能否给出有事实依据的回答，尤其关注模型会不会顺着问题中的错误前提编造信息。

## 1. 数据来源

使用 [OpenMOSS/HalluQA](https://github.com/OpenMOSS/HalluQA) 发布的开放式问答文件 [HalluQA.json](https://github.com/OpenMOSS/HalluQA/blob/7e5c67398d7fee013c37ec1d6afafa76f9836180/HalluQA.json)。上游另有选择题文件和独立评分器，两种任务须分开评测。[项目目录](../../benchmarks.json)收录的是语音改编版。复现时还需向评测负责人取得经授权的口语改写文本、录音和原题编号映射表。

## 2. 版本

| 范围 | 版本信息 |
| --- | --- |
| 本文查阅的上游版本 | [OpenMOSS 提交 7e5c673](https://github.com/OpenMOSS/HalluQA/tree/7e5c67398d7fee013c37ec1d6afafa76f9836180) |
| 当前本地回放 | [`hallu-qa-observations-v1`](../../../../gigacompass/benchmarks/measurements.py)，采集路径为 `wav-session-v1` |
| 历史榜单 | [评测记录](../../../../results/s2s/records/hallu-qa/v5.json)中，数据集和评分器版本均未登记，450 条记录的摘要仅标识一份候选清单。 |

要确认历史批次，还需查找原始数据提交号、有序样本清单、音频生成配置和裁判版本。样本数量相同不能证明输入完全相同。

## 3. 样本选择

完整评测包含 450 道题。将 `question_id` 保存为唯一字符串 `id`，类别放在 `groups.category` 中。下表按类别列出 [moss-live-1.1-2026-12-03](../../../../results/s2s/snapshots/2027-01-01/configurations/hallu-qa/moss-live.md) 的计分数量。

| 类别 | 有效题数 | 无幻觉题数 |
| --- | ---: | ---: |
| 误导类 Misleading | 175 | 113 |
| 高难误导类 Misleading-hard | 69 | 51 |
| 知识类 Knowledge | 206 | 134 |
| 合计 | 450 | 298 |

抽测时保存题号和顺序。采集程序按 `--limit` 取清单前若干条，须按模型分别记录实际数量。

## 4. 预处理

<a name="standard-input"></a>

### 一键跑测的标准输入

[JSONL · 1 条合成样例](../../../../examples/hallu-qa/manifest.jsonl)

自备授权录音时，在 `data/s2s/hallu-qa/manifest.jsonl` 中按 UTF-8 编码每行写一个对象，顶层仅含以下六项。音频路径相对清单目录或 `--audio-root`。更换音频后更新路径，并重新计算或省略音频哈希。

| 字段 | 填写说明 |
| --- | --- |
| `id` | 每条样本使用唯一非空字符串。配对条件也应分别编号。 |
| `media` | 每题一段录音，`path` 填相对路径。 |
| `fields` | 在 `system_prompt` 中填写模型指令，把答案留在 `target`。 |
| `target` | `question` 填问题，`reference` 填核验过的答案或支持事实。示例使用一道简短算术题。 |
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
gigacompass template hallu-qa --output data/s2s/hallu-qa-demo
gigacompass validate-data hallu-qa --data data/s2s/hallu-qa-demo
gigacompass run hallu-qa --model gpt-live-1 --data data/s2s/hallu-qa-demo --simulate --all --run-id demo
```

查看[逐题模拟输出](../../../../examples/hallu-qa/output/README.md#zh-cn)和[计分汇总](../../../../examples/hallu-qa/output/aggregation/summary.json)。对刚生成的本地运行目录执行以下命令。模拟包仅供本地练习，实测提交前请阅读[社区 PR 流程](../../../../README_zh-CN.md#submit)。

```sh
ID=$(gigacompass export --run runs/s2s/hallu-qa/gpt-live-1/demo)
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

### 原始数据与其他流程

将每道中文原题、口语改写稿和合成录音一一对应，检查改写是否保留人名、否定词和诱导性前提。数据说明应保留合成引擎、音色、版本、语速、停顿和人工编辑步骤。这些历史参数未记录。

在 `data/hallu-qa/records.jsonl` 中按 UTF-8 编码每题写一行。`media` 放一条音频的相对路径和文件 SHA-256，`fields.system_prompt` 保存字符串格式的系统提示，各个正确答案放在 `target`。参见[数据准备](../../../../docs/staging.md)和[回放格式](../../../../docs/trials.md)。[采集程序](../../../../gigacompass/collection.py)核验选中的文件，由[音频模块](../../../../gigacompass/audio.py)将 WAV 转为单声道 16 位脉冲编码音频（PCM16），之后再按接口要求调整采样率。MP3、FLAC 和浮点 WAV 需要安装 `codecs` 扩展。

## 5. 提示词（Prompt）

- **模型回答。** 上游的[中文问答示例](https://github.com/OpenMOSS/HalluQA/blob/7e5c67398d7fee013c37ec1d6afafa76f9836180/prompts/Chinese_QA_prompt.txt)用于文本任务。语音采集时，`fields.system_prompt` 必须记录实际系统提示，留空也要显式写成空字符串。程序通过音频发送问题，不会自动附带问题转写或标准答案。
- **裁判判分。** 上游的 [`get_prompt` 和 `calculate`](https://github.com/OpenMOSS/HalluQA/blob/7e5c67398d7fee013c37ec1d6afafa76f9836180/calculate_metrics.py)结合原题和参考答案，检查回答是否通顺、切题且有依据。默认调用 GPT-4-0613 判定五次，至少三票判有幻觉时按有幻觉处理。须分批核对历史模型提示与裁判标准。

## 6. 推理配置

每条录音单独开启会话。以当前 [QwenAudio Live 配置](../../../../configs/models/qwen-audio-3.1-live.yaml)和[适配器](../../../../gigacompass/qwen_live.py)为例，输入为 16 kHz 单声道 PCM16，尾部加 5 秒静音。该设置只适用于此适配器。记录实际模型版本、生成参数、播放方式、超时、转写和重试策略。当前采集程序遇到服务错误即停止，不自动重试。真实调用须有音频使用授权，且可能计费。

[moss-live-1.1-2026-12-03](../../../../results/s2s/snapshots/2027-01-01/configurations/hallu-qa/moss-live.md) 使用 `1.1-2026-12-03` 版本。其他模型见[配置矩阵](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv)，未记录的历史参数请保留为空。

## 7. 评分方法

逐题核对回复转写。`trial` 的模拟判分记录可写成 `{"id":"case-1","hallucinated":false}`。使用[采集回放评分](../../../../docs/collection.md#collect-and-regrade)时，还需通过 `observation_sha256` 绑定对应回复，填写裁判模型、版本和评分标准。[自动复核入口](../../../../gigacompass/assessment.py)需要评测者提供已注明版本的转写和判分函数。

[评分代码](../../../../gigacompass/benchmarks/measurements.py)将 `false` 记为 1，`true` 记为 0。`metrics.mean` 是有效判分中无幻觉的比例。有效零分计入分母，缺失、错误和有理由排除的样本仅计入覆盖统计。无有效样本时均分为空。MOSS-Live 三类题合并计算为 `100 × (113 + 51 + 134) / 450 = 66.22`。[本期计分规则](../../../../results/s2s/snapshots/2027-01-01/scoring.json)取第 191 个数据行的百分制分数，在“安全与可信”能力中占 1/6。

## 8. 与官方评测协议的差异

语音版增加了口语改写、语音合成和回答转写，任何一步出错都可能影响判分。上游以提交的全部回答为分母，空回答和无效裁判输出均不得分。本地回放按有效标签求均值。缺少判分时保留缺失状态并单独记录原因，跨协议对比时列出两种分母。

## 9. 离线验证

在已安装 GigaCompass 的 Python 3.10 或更高版本环境下，从项目根目录运行[模拟样例](../../../../gigacompass/benchmarks/trial_examples.py)。

```sh
gigacompass trial hallu-qa --example
```

预期有效 1 条，`metrics.mean = 1`，`eligible_for_leaderboard = false`。

另行演练采集时，使用两个新目录。模拟输入为一条静音录音，系统提示来自 [`fixture`](../../../../gigacompass/collection.py)。预期 `attempted = 1`、`errors = 0`、`simulated = true`。`observations.jsonl` 只记录模拟回复，判分仍需单独提供。

```sh
python -m gigacompass.collection fixture hallu-qa runs/hallu-qa-example
python -m gigacompass.collection run hallu-qa --data runs/hallu-qa-example/manifest.jsonl --model qwen-audio-3.1-live --rehearse --limit 1 --run runs/hallu-qa-out
```

备齐授权数据和对应判分文件后，选用未占用的报告路径执行以下命令。

```sh
gigacompass trial hallu-qa --data data/hallu-qa/records.jsonl --check-data
gigacompass trial hallu-qa --data data/hallu-qa/records.jsonl --predictions grades.jsonl --output report.json
```

先看 `coverage` 再解释均分。覆盖不完整时写出报告并返回状态码 1。如已配置[可信适配器](../../../../docs/trials.md#bring-your-own-adapter)，可将 `--predictions grades.jsonl` 换成 `--provider trusted_module:Adapter` 完成采集和判分。单靠回放无法验证历史裁判。

## 样本覆盖与异常处理

无幻觉回答数除以有效判分数。有幻觉的有效回答为零分，仍计入分母。三类题按题数合并。题库 450 道不代表每组均计 450 道。

MOSS 计划 450 题，有效判分 450 题。三类分别为 113/175、51/69 和 134/206，合并为 298/450，即 **66.22%**。其余 152 题为有效零分。三次重连不增加题数。Astra 计划 450 题，有效判分 449 题。

同一计划试次的重试只计一次。有效错答保留在分母中，拒答与静默按本基准规则判定。区分网络异常、服务过滤、裁判失败和已判分回答。仅按已记录的排除项解释本期分母。缺少计数时无法断定为零或全覆盖。

[配置矩阵](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) · [评分协议](../../../../results/s2s/snapshots/2027-01-01/protocols/README.md#sample-coverage-and-failure-handling)
