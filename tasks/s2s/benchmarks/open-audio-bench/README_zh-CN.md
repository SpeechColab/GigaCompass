# OpenAudioBench（OAB）语音问答评测

[六字段输入](#standard-input) · [JSONL](../../../../examples/open-audio-bench/manifest.jsonl) · [一键跑测与历史回放](../../../../docs/s2s-runner_zh-CN.md) · [模拟输出](../../../../examples/open-audio-bench/output/README.md#zh-cn) · [结果包](../../../../examples/open-audio-bench/output/package.json) · `bench=open-audio-bench`

[English](README.md) · [评测目录](../../README.md) · [1 月 1 日成绩](../../../../results/s2s/snapshots/2027-01-01/benchmarks/open-audio-bench.md) · [模型配置](../../../../results/s2s/records/open-audio-bench/v5.json)

OpenAudioBench 通过语音提问考察模型的推理和知识问答能力。GigaCompass 用四项问答成绩计入榜单，另列开放式问答集 AlpacaEval 的结果。

## 1. 数据来源

百川发布的 [OpenAudioBench 数据集](https://huggingface.co/datasets/baichuan-inc/OpenAudioBench)提供标注、题目录音和评测脚本。模型背景见 [Baichuan-Audio 项目](https://github.com/baichuan-inc/Baichuan-Audio)。下载录音或发送给模型前，请先核对数据访问、使用和分发条件。

## 2. 版本

本文查阅的[上游数据与评分代码版本为 `98f8fa0`](https://huggingface.co/datasets/baichuan-inc/OpenAudioBench/commit/98f8fa0d5fa7e530ec8e6f097b55f10b003d111b)。本地回放协议为 `open-audio-bench-observations-v1`。

[2027-01-01 的协议记录](../../../../results/s2s/records/open-audio-bench/v5.json)包含四个核心子集的候选清单校验值。历史数据和评分器版本仍未记录，需根据原始运行归档核对实际提交号、入选样本编号、音频校验值、评分器和参数覆盖记录。仅凭样本数量相同无法确认数据来源一致。

## 3. 样本选择

选取[上游任务目录](https://huggingface.co/datasets/baichuan-inc/OpenAudioBench/tree/98f8fa0d5fa7e530ec8e6f097b55f10b003d111b/tasks)中的音频任务。文本对照与另行生成语音的任务单独记录。[官方数据清单](https://huggingface.co/datasets/baichuan-inc/OpenAudioBench)共 2,701 题，其中前四个子集合计 2,502 题。

| 本地字段 `groups.subset` | 题数 | 上游音频判分方法 | 本项目用途 |
| --- | ---: | --- | --- |
| `reasoning_qa` | 202 | [推理分级，至少 4 分判为可用](https://huggingface.co/datasets/baichuan-inc/OpenAudioBench/blob/main/tasks/reasoning_qa_audio.py) | OAB4 |
| `trivia_qa` | 1,000 | [对照参考答案判对错](https://huggingface.co/datasets/baichuan-inc/OpenAudioBench/blob/main/tasks/trivia_qa_audio.py) | OAB4 |
| `web_questions` | 1,000 | [对照参考答案判对错](https://huggingface.co/datasets/baichuan-inc/OpenAudioBench/blob/main/tasks/web_questions_audio.py) | OAB4 |
| `llama_questions` | 300 | [判断回答与标准答案是否等价](https://huggingface.co/datasets/baichuan-inc/OpenAudioBench/blob/main/tasks/llama_questions_audio.py) | OAB4 |
| `alpaca_eval` | 199 | [回答质量，1 至 10 分](https://huggingface.co/datasets/baichuan-inc/OpenAudioBench/blob/main/tasks/alpaca_eval_audio.py) | 补充指标 |

[moss-live-1.1-2026-12-03](../../../../results/s2s/snapshots/2027-01-01/configurations/open-audio-bench/moss-live.md) 计划测试 2,701 题，有效 2,700 题，含 3 条 eager 模式再次采集。其中 Reasoning QA 有效 201/202。OAB4 的四个问答子集共计 2,501/2,502，按四项准确率等权。AlpacaEval（199/199）仅供参考。

## 4. 预处理

<a name="standard-input"></a>

### 一键跑测的标准输入

[JSONL · 5 条合成样例](../../../../examples/open-audio-bench/manifest.jsonl)

自备授权录音时，在 `data/s2s/open-audio-bench/manifest.jsonl` 中按 UTF-8 编码每行写一个对象，顶层仅含以下六项。音频路径相对清单目录或 `--audio-root`。更换音频后更新路径，并重新计算或省略音频哈希。

| 字段 | 填写说明 |
| --- | --- |
| `id` | 每条样本使用唯一非空字符串。配对条件也应分别编号。 |
| `media` | 每题一段录音，`path` 填相对路径。 |
| `fields` | 在 `system_prompt` 中填写模型指令，把答案留在 `target`。 |
| `target` | 示例用 `question` 和 `reference` 为裁判提供题目及参考。按子集填写对应答案或判分规则。 |
| `groups` | `subset` 区分 OAB4 的 `reasoning_qa`、`trivia_qa`、`web_questions` 和 `llama_questions`。`alpaca_eval` 单独统计。 |
| `metadata` | 演示数据标记为 `synthetic=true`。自备数据可在此记录来源与版本。 |

<details>
<summary>展开查看首条完整样例（已格式化）</summary>

```json
{
  "fields": {"system_prompt": "Listen to this synthetic recording."},
  "groups": {"subset": "reasoning_qa"},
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
gigacompass template open-audio-bench --output data/s2s/open-audio-bench-demo
gigacompass validate-data open-audio-bench --data data/s2s/open-audio-bench-demo
gigacompass run open-audio-bench --model gpt-live-1 --data data/s2s/open-audio-bench-demo --simulate --all --run-id demo
```

查看[逐题模拟输出](../../../../examples/open-audio-bench/output/README.md#zh-cn)和[计分汇总](../../../../examples/open-audio-bench/output/aggregation/summary.json)。对刚生成的本地运行目录执行以下命令。模拟包仅供本地练习，实测提交前请阅读[社区 PR 流程](../../../../README_zh-CN.md#submit)。

```sh
ID=$(gigacompass export --run runs/s2s/open-audio-bench/gpt-live-1/demo)
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

### 原始数据与其他流程

将标注中的 `audio_filename` 与 `eval_datas/<subset>/audios/` 下的对应录音关联。每个子集按[回放格式](../../../../docs/trials.md)准备一份 UTF-8 JSONL 清单，每条含字符串 `id`、`groups.subset`、只供模型输入的 `fields`、仅供评分的 `target` 和一个相对路径的 `media` 条目。保留原题编号、样本顺序和已有的可信 SHA-256 校验值。

[导入程序](../../../../docs/staging.md)检查子集名称，给样本编号加子集前缀，并原样复制音频。保留导入后的 `manifest.jsonl`、`source.json` 和 `selection.jsonl`。可选参数 `--per-source-limit` 分别取每份来源清单的前若干条。[本地播放](../../../../gigacompass/audio.py)使用单声道 PCM16。MP3、FLAC 和浮点 WAV 解码需要 codecs 可选依赖。请记录解码器版本、原始与发送采样率、校验值和编辑操作。

## 5. 提示词（Prompt）

表中各脚本使用录音构造用户消息，另由各自的 `build_eval_messages` 为裁判提供质量或正确性判定标准。每个子集都应保留实际使用的裁判模板和输出解析规则。

[本地采集](../../../../gigacompass/collection.py)从 `fields.system_prompt` 或 `fields.minimal_system_prompt` 取实际系统提示。两者均缺失时，导入阶段需提供 `--prompt-file`，明确不用系统提示时可传入空文件。不要把问题转写或标准答案额外发给被测模型。若协议要求音频与文本交错发送，需自定义适配器。历史系统提示和裁判模板未记录。

## 6. 推理配置

第 3 节五个上游音频脚本的默认裁判是 `gpt-4o-2024-08-06`。表中五个子集对应的默认评判轮数依次为 5、1、1、5、3。这里统计的是裁判轮数，模型请求重试次数另记。

GigaCompass 为每道题新建会话，从合并后的清单中取前 `--limit` 条。服务报错时停止采集，不自动重试。按[采集指南](../../../../docs/collection.md)记录模型与服务适配器版本、请求时序、生成参数、返回通道、超时和转写配置。使用 `--rehearse` 可在本地演练。真实请求需要已授权的数据、凭据及预算。
[配置矩阵](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv)列出各组实际调用方式和各子集判分器。


## 7. 评分方法

[本地评分器](../../../../gigacompass/benchmarks/measurements.py)逐题接收布尔字段 `correct`。每个子集的准确率为答对数除以有效数。答错计零分。技术错误、缺少预测和明确排除的样本影响覆盖率，不计入这一分母。应逐个子集报告有效数和计划数。

- `oab4` 是前四个子集准确率的等权平均值，`oab5` 将第五项也纳入等权平均。缺少必需子集时对应综合分留空。某个子集只有部分题目有效时仍可能有分数。
- OAB4 使用第 10 行，四个问答子集等权。Plus 为 86.27。第 15、16 行的 AlpacaEval 和五子集均值仅供观测。

## 8. 与官方评测协议的差异

[上游运行脚本](https://huggingface.co/datasets/baichuan-inc/OpenAudioBench/blob/main/run.sh)同时包含文本对照和音频任务。GigaCompass 选用语音输入，以 OAB4 计入榜单。本地回放读取已有判分，不调用上游裁判。

保留原始等级分、各轮判分及转为布尔值的规则。尤其要说明推理题是否使用上游的可用阈值、多轮评分如何合并。本地 `alpaca_eval` 的布尔值无法保留 1 至 10 分的质量差别，因此回放的 `oab5` 仅供诊断。历史运行的实际换算方法需另行核实。

## 9. 离线验证

在仓库根目录使用 Python 3.10+。未安装命令行工具时可把 `gigacompass` 替换为 `python -m gigacompass`。

```sh
gigacompass trial open-audio-bench --example
```

[合成示例](../../../../gigacompass/benchmarks/trial_examples.py)每个子集各一题，只有第五题错误。预期 5/5 条有效，`oab4=1`、`oab5=0.8`，退出码为 0。该示例仅验证计算逻辑。

获得授权清单和对应的私有判分文件后，运行以下命令。若使用导入流程，需将清单路径替换为实际导入文件。

```sh
gigacompass trial open-audio-bench --data data/open-audio-bench/records.jsonl --check-data
python -m gigacompass.inventory open-audio-bench --data data/open-audio-bench/records.jsonl
gigacompass trial open-audio-bench --data data/open-audio-bench/records.jsonl --predictions grades.jsonl --output report.json
```

请将清单数量与第 3 节逐项核对。例如判分记录 `{"id":"trivia_qa/42","correct":true}` 的编号应与导入后的一致。保持裁判版本一致，并使用新的私有报告路径。有效数不足计划数时，程序写完报告后返回 1。可信插件实现 `collect` 和 `assess` 后，可将 `--predictions grades.jsonl` 替换为 `--provider trusted_module:Adapter`。回放结果不自动计入榜单。

## 样本覆盖与异常处理

四个问答子集分别按有效题数计算准确率，再等权平均。AlpacaEval 和五子集平均仅作观测。

同一计划试次的重试只计一次。有效错答保留在分母中，拒答与静默按本基准规则判定。区分网络异常、服务过滤、裁判失败和已判分回答。仅按已记录的排除项解释本期分母。缺少计数时无法断定为零或全覆盖。

[配置矩阵](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) · [评分协议](../../../../results/s2s/snapshots/2027-01-01/protocols/README.md#sample-coverage-and-failure-handling)
