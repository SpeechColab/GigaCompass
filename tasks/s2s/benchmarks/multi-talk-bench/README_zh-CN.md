# MultiTalkBench

[六字段输入](#standard-input) · [JSONL](../../../../examples/multi-talk-bench/manifest.jsonl) · [一键跑测与历史回放](../../../../docs/s2s-runner_zh-CN.md) · [模拟输出](../../../../examples/multi-talk-bench/output/README.md#zh-cn) · [结果包](../../../../examples/multi-talk-bench/output/package.json) · `bench=multi-talk-bench`

[English](README.md) · [评测目录](../../README.md) · [2027-01-01 成绩](../../../../results/s2s/snapshots/2027-01-01/benchmarks/multi-talk-bench.md) · [模型配置](../../../../results/s2s/records/multi-talk-bench/v5.json)

模型在长会议中扮演一位参与者。评测考察它能否判断该回应谁、利用前文信息，并保持话题连贯。

## 1. 数据来源

使用公开的 [MultiTalkBench 测试集](https://huggingface.co/datasets/MultiTalk/MultiTalkBench)和 [MultiTalk 评测目录](https://github.com/multitalk-ai/MultiTalk/tree/3979639b5a2b89fe2a85c323e286928cbfea5acb/MultiTalkBench)。上游说明标注数据采用 CC BY-SA 4.0，代码采用 Apache-2.0。下载时一起获取评测元数据、音频、对齐文件、角色设定和会议信息。训练数据生成程序另行提供。

## 2. 版本

- **本文参考版本**　[数据 d7188c1](https://huggingface.co/datasets/MultiTalk/MultiTalkBench/tree/d7188c179603db8566c50b6e43af5c8a1e7678ba) 和[评测代码 3979639](https://github.com/multitalk-ai/MultiTalk/tree/3979639b5a2b89fe2a85c323e286928cbfea5acb)。
- **本地实现**　计分协议为 `multi-talk-bench-observations-v1`，采集协议为 `wav-session-v1`。
- **历史记录**　[配置与协议](../../../../results/s2s/records/multi-talk-bench/v5.json) 登记了 104 个角色的候选清单校验值，数据与评分器版本未记录。请先取得每个模型的实测清单、角色设定选择、裁判版本及汇总代码，再判断是否与上述参考版本一致。

## 3. 样本选择

[测试集元数据](https://huggingface.co/datasets/MultiTalk/MultiTalkBench/blob/main/README.md)包含 60 个英语目标角色和 44 个中文目标角色。项目目录将这些角色归入 27 场会议。每个“会议 × 目标说话人”占一条记录，使用 `sample_id` 作为唯一的 `id`，保存语言、会议编号和目标说话人。每个入选角色使用完整会议，记录跳过或重试的编号。即使音频分段，每个角色也只计一个最终分数。

## 4. 预处理

<a name="standard-input"></a>

### 一键跑测的标准输入

[JSONL · 2 条合成样例](../../../../examples/multi-talk-bench/manifest.jsonl)

自备授权录音时，在 `data/s2s/multi-talk-bench/manifest.jsonl` 中按 UTF-8 编码每行写一个对象，顶层仅含以下六项。音频路径相对清单目录或 `--audio-root`。更换音频后更新路径，并重新计算或省略音频哈希。

| 字段 | 填写说明 |
| --- | --- |
| `id` | 每条样本使用唯一非空字符串。配对条件也应分别编号。 |
| `media` | 每条样本对应一段会议录音，保留说话重叠和时间关系。 |
| `fields` | 用 `system_prompt` 描述角色。分段播放时填写 `segment_ends_ms`，同一批次使用一致的 `carry_transcript` 策略。 |
| `target` | 在 `target_alignment` 中列出目标参与者的参考发言。 |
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
  "target": {"target_alignment": ["Confirm the order"]}
}
```

</details>

安装后从仓库根目录执行，输出目录需尚未创建。模板会在本地生成清单和配套的合成音频，仅供离线演练。

```sh
gigacompass template multi-talk-bench --output data/s2s/multi-talk-bench-demo
gigacompass validate-data multi-talk-bench --data data/s2s/multi-talk-bench-demo
gigacompass run multi-talk-bench --model gpt-live-1 --data data/s2s/multi-talk-bench-demo --simulate --all --run-id demo
```

查看[逐题模拟输出](../../../../examples/multi-talk-bench/output/README.md#zh-cn)和[计分汇总](../../../../examples/multi-talk-bench/output/aggregation/summary.json)。对刚生成的本地运行目录执行以下命令。模拟包仅供本地练习，实测提交前请阅读[社区 PR 流程](../../../../README_zh-CN.md#submit)。

```sh
ID=$(gigacompass export --run runs/s2s/multi-talk-bench/gpt-live-1/demo)
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

### 原始数据与其他流程

按[本地清单格式](../../../../docs/trials.md)写入 UTF-8 文件。每个角色的 `media` 下只有一条完整用户音轨，提供相对路径和原始 SHA-256。另存说话人对齐文件与角色元数据供裁判使用。保留原始时间关系、重叠语音和静音段。[采集程序](../../../../gigacompass/collection.py)会核验文件校验值。如使用 FLAC，在项目根目录运行 `python -m pip install -e ".[codecs]"`。记录解码器版本以及[单声道 PCM16 转换和重采样](../../../../gigacompass/audio.py)过程。

评分时，[官方程序](https://github.com/multitalk-ai/MultiTalk/blob/3979639b5a2b89fe2a85c323e286928cbfea5acb/MultiTalkBench/benchmark.py)把模型扮演目标角色时的带时间戳发言，与同场其他说话人的对齐记录按时间交织排列。目标角色的真实参考转写不能发送给被测模型。

## 5. 提示词（Prompt）

上游 [data.py](https://github.com/multitalk-ai/MultiTalk/blob/3979639b5a2b89fe2a85c323e286928cbfea5acb/MultiTalkBench/data.py)可在详细角色设定与简短会议指令之间选择。将选中的实际文本写入 `fields.system_prompt`，或使用 `fields.minimal_system_prompt` 提供基线指令。两者同时存在时优先使用 `system_prompt`，即使其值为空字符串。记录实际提示词的校验值、角色和语言的对应关系。使用历史交接时保留每段实际指令。另记[裁判提示词版本](https://github.com/multitalk-ai/MultiTalk/blob/3979639b5a2b89fe2a85c323e286928cbfea5acb/MultiTalkBench/prompt_builder.py)。

## 6. 推理配置

一次运行只用一种[采集策略](../../../../docs/execution.md#multitalkbench-session-policy)。[会议适配器](../../../../gigacompass/meetings.py)要求切分点为严格递增的整数毫秒数，位于录音起点与终点之间。最后一段延伸到最后一个采样点。

| 模式 | 清单设置与行为 |
| --- | --- |
| `single` | 省略两个切分字段，以单连接播放整场会议。 |
| `segmented` | 提供 `fields.segment_ends_ms` 并设 `fields.carry_transcript=false`。每段开启新会话。 |
| `history` | 提供同样的切分点并设 `fields.carry_transcript=true`。仅追加先前助手的转写，缺少交接文本时停止采集。 |
| `filtered` | 本地回放接受这一标签，需提供外部筛选规则与编号。采集器没有对应开关。 |

记录[模型配置](../../../../configs/models/)、版本、话轮检测、音频采样率、解码和分段策略。断开后不自动切换分段模式或重试。重新评分时校验分段边界、提示词和音频片段的校验值。

[1 月 1 日成绩页](../../../../results/s2s/snapshots/2027-01-01/benchmarks/multi-talk-bench.md)显示，gpt-live-1 (sol, low) 混用了 20 次单连接和 84 次历史交接，gpt-realtime-2 包含 28 次原方式和 72 次分段采集，计分 100/104。[模型配置](../../../../results/s2s/snapshots/2027-01-01/configurations/multi-talk-bench/gpt-realtime-2.md)另注明 gpt-realtime-2 有 2 场涉及过滤。qwen-audio-3.1-live 计分 101/104，有 6 个角色因格式重新判定。[配置记录](../../../../results/s2s/records/multi-talk-bench/v5.json)显示 qwen-audio-3.1-realtime-plus 和 Flash 使用服务端语音活动检测、800 毫秒静音阈值和同连接保活。其余设置需查原始运行日志。

Astra medium 和 Doubao 各计分 104 场，均含 20 场单连接和 84 场交接。Astra 以文本历史开启新会话，Doubao 使用原生会话历史。

## 7. 评分方法

[官方裁判流程](https://github.com/multitalk-ai/MultiTalk/blob/3979639b5a2b89fe2a85c323e286928cbfea5acb/MultiTalkBench/README.md)说明每个样本调用六次 Gemma 裁判。[ScoreCalculator](https://github.com/multitalk-ai/MultiTalk/blob/3979639b5a2b89fe2a85c323e286928cbfea5acb/MultiTalkBench/prompt_builder.py)把 1–5 分换算为百分制，未提供的单个维度按零处理。通用表现、多人互动质量和角色表现三组等权，每个角色先取三组均分，再乘参与系数，四舍五入至一位小数。有真人参考参与度时，系数为 `max(0, 1 − abs(模型参与度 − 真人参与度))`。无参考参与度时使用模型参与度。参与度取首次发言开始至最后发言结束的跨度占会议总跨度的比例。

[本地回放](../../../../gigacompass/benchmarks/measurements.py)要求每个有效角色提供 0–100 的最终 `score`，以及两个布尔值 `silent` 和 `role_retry`。直接回放时还要提供 `mode`。使用 `collection grade` 时，采集器已确定模式，外部判分需省略 `mode` 并补齐[观测校验值和裁判字段](../../../../docs/collection.md#collect-and-regrade)。有效零分计入均分。缺失预测、技术错误、明确排除的样本会降低覆盖率。静默与格式重评单独统计，不额外计入组分。

## 8. 与官方评测协议的差异

本地评分器导入角色最终成绩，不调用 Gemma，也不从音频重建参与度。分段及历史交接可能改变可见上下文，需与整场播放分开报告。[本期榜单](../../../../results/s2s/snapshots/2027-01-01/benchmarks/multi-talk-bench.md)采用有效角色会话的均分，对应第 171 数据行，占全双工能力的 1/5。第 172–174 行展示三组诊断成绩，直接对这三列求均值无法还原每个角色的计算过程。

## 9. 离线验证

安装 GigaCompass 后先运行[本地样例](../../../../gigacompass/benchmarks/trial_examples.py)。

```sh
gigacompass trial multi-talk-bench --example
```

两个角色得分为 0 和 80。预期 `mean=40`、`zeros=1`、`silent=1`、`role_retries=1`。无需调用模型。

直接回放时，`grades.jsonl` 中的一条示意记录如下。

```json
{"id":"meeting-a-role-b","score":80,"mode":"history","silent":false,"role_retry":false}
```

记录编号须与清单完全一致。每次运行使用新的输出路径。

```sh
gigacompass trial multi-talk-bench --data data/multi-talk-bench/records.jsonl --check-data
gigacompass trial multi-talk-bench --data data/multi-talk-bench/records.jsonl --predictions grades.jsonl --output report.json
```

使用实现了 `collect` 和 `assess` 的可信本地插件时，可将 `--predictions grades.jsonl` 换成 `--provider trusted_module:Adapter`。原始观测数据请保存在本地。离线回放结果不参与榜单。

## 样本覆盖与异常处理

按会议与目标角色组成的有效会话求均值。保留有效静默和零分会话。切换连接或替换判词不新增会话。

同一计划试次的重试只计一次。有效错答保留在分母中，拒答与静默按本基准规则判定。区分网络异常、服务过滤、裁判失败和已判分回答。仅按已记录的排除项解释本期分母。缺少计数时无法断定为零或全覆盖。

[配置矩阵](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) · [评分协议](../../../../results/s2s/snapshots/2027-01-01/protocols/README.md#sample-coverage-and-failure-handling)
