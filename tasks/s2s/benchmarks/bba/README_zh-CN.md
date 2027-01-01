# BBA · Big Bench Audio 语音推理

[六字段输入](#standard-input) · [JSONL](../../../../examples/bba/manifest.jsonl) · [一键跑测与历史回放](../../../../docs/s2s-runner_zh-CN.md) · [模拟输出](../../../../examples/bba/output/README.md#zh-cn) · [结果包](../../../../examples/bba/output/package.json) · `bench=bba`

[English](README.md) · [评测目录](../../README.md) · [2027-01-01 成绩](../../../../results/s2s/snapshots/2027-01-01/benchmarks/bba.md) · [配置与协议记录](../../../../results/s2s/records/bba/v6.json)

本期十组模型配置均使用 **Big Bench Audio（BBA）**，统一采用 **S2S（语音输入、语音输出）**。模型听题并用语音作答，Whisper large-v3（ASR）先将输出语音转写为文本，再由 `gpt-4o-mini-2024-07-18`（Judge）对照参考答案判分。模型直接输出的文本和字幕不参与计分。

## 1. 数据来源

从 [Artificial Analysis 的 BBA 数据集](https://huggingface.co/datasets/ArtificialAnalysis/big_bench_audio) 获取有权使用的英语录音和 `metadata.jsonl`，核对使用条款。按题目 ID 对齐音频、类别和参考答案。

## 2. 版本

[BBA 数据说明 af7bb9c](https://huggingface.co/datasets/ArtificialAnalysis/big_bench_audio/commit/af7bb9c25b015792583ca4da3ee27ec62cb79fe6) 供核对数据格式。离线回放协议为 `bba-observations-v1`。

[配置与协议](../../../../results/s2s/records/bba/v6.json)列出 `BigBenchAudio-AA` 的 1,000 题清单摘要。快照未固定原始数据和评分器的具体修订版本。复测时请记录清单、音频哈希及评分器版本。

## 3. 样本选择

[seeduplex-1.2.6.1](../../../../results/s2s/snapshots/2027-01-01/configurations/bba/seeduplex.md) 在 Big Bench Audio 上直接生成语音回答，不使用后端委派。Whisper large-v3 转写后由 GPT-4o-mini 判分，1,000 题中答对 908 题。

四个子集各 250 题，分别为形式谬误判断（Formal Fallacies）、导航（Navigate）、物体计数（Object Counting）和真假判断（Web of Lies）。每道题只计一次。抽样时请保留题目 ID、顺序和排除原因。

## 4. 预处理

<a name="standard-input"></a>

### 一键跑测的标准输入

[JSONL · 1 条合成样例](../../../../examples/bba/manifest.jsonl)

自备授权录音时，在 `data/s2s/bba/manifest.jsonl` 中按 UTF-8 编码每行写一个对象，顶层仅含以下六项。音频路径相对清单目录或 `--audio-root`。更换音频后更新路径，并重新计算或省略音频哈希。

| 字段 | 填写说明 |
| --- | --- |
| `id` | 每条样本使用唯一非空字符串。配对条件也应分别编号。 |
| `media` | 每题一段录音，`path` 填相对路径。 |
| `fields` | 在 `system_prompt` 中填写模型指令，把答案留在 `target`。 |
| `target` | `question` 填语音题目，`reference` 填预期答案。算术题仅用于演示格式。 |
| `groups` | 示例为 `{}`。可用 `subset` 保留上游任务类别。 |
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
gigacompass template bba --output data/s2s/bba-demo
gigacompass validate-data bba --data data/s2s/bba-demo
gigacompass run bba --model gpt-live-1 --data data/s2s/bba-demo --simulate --all --run-id demo
```

查看[逐题模拟输出](../../../../examples/bba/output/README.md#zh-cn)和[计分汇总](../../../../examples/bba/output/aggregation/summary.json)。对刚生成的本地运行目录执行以下命令。模拟包仅供本地练习，实测提交前请阅读[社区 PR 流程](../../../../README_zh-CN.md#submit)。

```sh
ID=$(gigacompass export --run runs/s2s/bba/gpt-live-1/demo)
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

### 原始数据与其他流程

按[本地测试格式](../../../../docs/trials.md)转换 BBA 元数据。将 `id` 转为字符串，把 `category` 写入 `groups.subset`，把 `official_answer` 写入 `target.answer`，把 `file_name` 转为这一条录音的相对路径 `media[].path`。标准答案仅供评分使用。

保留原音频及其 SHA-256 校验值。[数据导入程序](../../../../docs/staging.md)复制音频并记录选样顺序。[采集程序](../../../../gigacompass/collection.py)核验文件后，将解码后的音频转换为单声道 16 位脉冲编码调制（PCM16）格式。读取 MP3 需安装 `.[codecs]` 扩展依赖。记录解码器、发给模型的采样率和重采样步骤。

## 5. 提示词（Prompt）

[BBA 数据说明](https://huggingface.co/datasets/ArtificialAnalysis/big_bench_audio/blob/main/README.md)记载，合成语音前在题目末尾附加了简短的作答指令。使用原录音时保留这段指令，避免又以文本形式重复发送。自行合成时记录文案、语音合成模型、音色和生成参数。

在 `fields.system_prompt` 中明确填写实际系统提示词，刻意留空时填 `""`。导入时可用 `--prompt-file` 补充缺失的提示词。标准采集流程发送音频和系统提示，不发送题目转写或工具。若要在录音前后插入文字，需使用自定义适配器。本期未记录完整的系统提示和答案提取模板。

## 6. 推理配置

在[配置矩阵](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv)中按模型查看配置和已知的计分样本数。

| 模型 | 已有依据 |
| --- | --- |
| seeduplex-1.2.6.1 | 原生语音直连，无推理后端。仅对语音转写结果评分。 |
| qwen-audio-3.1-live、gpt-live-1 (sol, low)、moss-live-1.1-2026-12-03 | BBA 记录依次标注 Responses 搭配 Qwen4-Max、GPT-6 Sol low 和服务默认配置。[gpt-live-1 (sol, low) 的配置说明](../../../../results/s2s/snapshots/2027-01-01/configurations/bba/gpt-live-1.md)列出 1,000 条样本使用的后端模型和推理强度。 |
| Qwen Plus, Qwen Flash, GPT-Realtime-2 | 前两组采用 smart_turn_v2。GPT-Realtime-2 为 high。 |
| [gpt-live-1.2 (astra, high)](../../../../results/s2s/snapshots/2027-01-01/configurations/bba/gpt-live-1.2-astra-high.md) | 1 题被过滤，999 题有效，答对 888 题。 |
| GPT Live · Astra medium, Doubao Seed Realtime 1.0 | 前者使用 `gpt-6-astra` 和 `medium`，后者使用原生 `1.3.0.0`，均计分 1,000 条，确切音频版本未记录。 |

开展[新采集](../../../../docs/collection.md)时，记录[模型配置](../../../../configs/models/)、服务适配器版本、生成参数、回复通道和转写设置。`wav-session-v1` 采集流程按照 `--limit` 指定的数量，从清单开头顺序选择录音，每条录音新建一次会话。服务出错后停止，不自动重试。配置、原始输出和重试记录仅保存在本地。不能从当前默认配置反推历史运行参数。

## 7. 评分方法

[本地回放](../../../../gigacompass/benchmarks/measurements.py)需要每题一个布尔判定，例如 `{"id":"case-1","correct":true}`。记录转写程序版本、答案提取方式、裁判和判分标准。对[已采集的回复重新评分](../../../../docs/collection.md#collect-and-regrade)还需提供与该次回复匹配的 `observation_sha256` 及裁判信息。也可通过可信的[本地评估回调](../../../../gigacompass/assessment.py)转写回复音频并给出判定。

`metrics.mean` 为正确题数除以有效判分题数。回答错误计零分，技术错误、缺失判分和排除项会降低覆盖率。每条排除记录都需提供理由。没有有效判分时均分为空。报告各项数量，将均分乘以 100 转为百分制。[本期计分规则](../../../../results/s2s/snapshots/2027-01-01/scoring.json)取指标表第 17 个数据行的百分制成绩，在智能问答能力中占三分之一。

## 8. 正式榜单和本地跑测

正式榜单使用 Whisper large-v3 转写回答。一键 Runner 的实时模式默认使用 `whisper-1` 转写，再交给 Judge。比较成绩时请核对 ASR、Judge、提示词和有效题数。离线回放只汇总已有判定。

## 9. 离线验证

在项目根目录使用 Python 3.10 或更高版本，先用 `python -m pip install -e .` 安装项目。[内置模拟样例](../../../../gigacompass/benchmarks/trial_examples.py)无需服务密钥。

```sh
gigacompass trial bba --example
```

预期退出码为 0，共 1 条，1 条有效，`metrics.mean = 1`。如需核对已有结果，请先准备有权使用的 `data/bba/records.jsonl`、相对音频路径、校验值及编号匹配的 `grades.jsonl`。BBA 的清单检查命令会输出分类计数，四类数量是否符合预期需要自行核对。

```sh
python -m gigacompass.inventory bba --data data/bba/records.jsonl
gigacompass trial bba --data data/bba/records.jsonl --check-data
gigacompass trial bba --data data/bba/records.jsonl --predictions grades.jsonl --output report.json
```

每次使用新的输出路径。有效覆盖不完整时，程序写出报告后返回退出码 1。若使用实现了 `collect` 和 `assess` 的可信本地适配器，可将 `--predictions grades.jsonl` 替换为 `--provider trusted_module:Adapter`。使用前核查适配器及可能产生的服务费用。

## 样本覆盖与异常处理

得分 = 答对题数 ÷ 有效题数 × 100。每组计划 1,000 道题。

`gpt-live-1.2 (astra, high)` 有 1 条回答被内容过滤，答对 888 题，有效 999 题，得分 88.89。其他九组均有 1,000 道有效题。

同一计划试次的重试只计一次。有效错答保留在分母中，拒答与静默按本基准规则判定。区分网络异常、服务过滤、裁判失败和已判分回答。仅按已记录的排除项解释本期分母。缺少计数时无法断定为零或全覆盖。

[配置矩阵](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) · [评分协议](../../../../results/s2s/snapshots/2027-01-01/protocols/README.md#sample-coverage-and-failure-handling)
