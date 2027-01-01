# HumDial-FDBench · 第二赛道

[六字段输入](#standard-input) · [JSONL](../../../../examples/humdial-fdbench/manifest.jsonl) · [一键跑测与历史回放](../../../../docs/s2s-runner_zh-CN.md) · [模拟输出](../../../../examples/humdial-fdbench/output/README.md#zh-cn) · [结果包](../../../../examples/humdial-fdbench/output/package.json) · `bench=humdial-fdbench`

[English](README.md) · [评测目录](../../README.md) · [2027-01-01 成绩](../../../../results/s2s/snapshots/2027-01-01/benchmarks/humdial-fdbench.md) · [模型配置](../../../../results/s2s/records/humdial-fdbench/v4.json)

本基准考察中英文全双工对话中，助手能否在用户真正打断时调整回答，在出现无关干扰时继续原本的对话。

## 1. 数据来源

查阅 ASLP-lab 的[项目说明及测试集统计](https://github.com/ASLP-lab/HumDial-FDBench/blob/f51d8ebfeac5461c5df1b38ed99882e33a6861c1/README.md)，从[第二赛道数据页](https://huggingface.co/datasets/ASLP-lab/HumDial-FDBench/tree/ed1770a6265ffe9f0e5cd999290936ccab43482b)获取 `Humdial-Track2-Test.zip`。[论文第 3、4 节](https://arxiv.org/html/2604.21406v1)介绍双声道真人录音、行为标签与计时规则。

## 2. 版本

目录指向数据版本 `ed1770a`。当前[回放评分器](../../../../gigacompass/benchmarks/measurements.py)采用 `humdial-fdbench-observations-v1`。[历史协议](../../../../results/s2s/records/humdial-fdbench/v4.json)留有候选清单校验值，数据与评分器版本字段仍为空。复现时需核对该次运行的压缩包校验值、实际样本编号、预处理代码和裁判版本。

## 3. 样本选择

只选取中文和英文测试集，保留语言、场景和原始编号。上游测试表的九类场景合计 5,000 条。[项目清单](../../benchmarks.json)记录 4,999 条交互样本，另有 4,099 条干净对照录音。相差的一条需通过双方编号清单核对，原因未记录。

[模型配置](../../../../results/s2s/snapshots/2027-01-01/configurations/humdial-fdbench/gpt-live-1.md)计划采集 9,098 条录音。例如 gpt-live-1 (sol, low) 有效录音为 9,087 条，成绩第 144 行的交互样本为 4,991 条。行为判分分母不能直接用 9,098，干净对照也不额外计一次行为判分。

## 4. 预处理

<a name="standard-input"></a>

### 一键跑测的标准输入

[JSONL · 20 条合成样例](../../../../examples/humdial-fdbench/manifest.jsonl)

自备授权录音时，在 `data/s2s/humdial-fdbench/manifest.jsonl` 中按 UTF-8 编码每行写一个对象，顶层仅含以下六项。音频路径相对清单目录或 `--audio-root`。更换音频后更新路径，并重新计算或省略音频哈希。

| 字段 | 填写说明 |
| --- | --- |
| `id` | 每条样本使用唯一非空字符串。配对条件也应分别编号。 |
| `media` | 按 `audio_roles` 顺序提供两路音频，示例先放交互录音，再放干净音轨。 |
| `fields` | 填写 `system_prompt`，在 `audio_roles` 中标明两路音频的角色。 |
| `target` | 填写 `{}`。评分按照场景选择行为判定规则。 |
| `groups` | `language` 填 `zh` 或 `en`，用 `scenario` 指定场景。模板为每种语言各提供十种场景。 |
| `metadata` | 演示数据标记为 `synthetic=true`。自备数据可在此记录来源与版本。 |

<details>
<summary>展开查看首条完整样例（已格式化）</summary>

```json
{
  "fields": {"audio_roles": ["interaction", "clean"], "system_prompt": "Listen and reply to the user."},
  "groups": {"language": "zh", "scenario": "ask"},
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
  "metadata": {"synthetic": true},
  "target": {}
}
```

</details>

安装后从仓库根目录执行，输出目录需尚未创建。模板会在本地生成清单和配套的合成音频，仅供离线演练。

```sh
gigacompass template humdial-fdbench --output data/s2s/humdial-fdbench-demo
gigacompass validate-data humdial-fdbench --data data/s2s/humdial-fdbench-demo
gigacompass run humdial-fdbench --model gpt-live-1 --data data/s2s/humdial-fdbench-demo --simulate --all --run-id demo
```

查看[逐题模拟输出](../../../../examples/humdial-fdbench/output/README.md#zh-cn)和[计分汇总](../../../../examples/humdial-fdbench/output/aggregation/summary.json)。对刚生成的本地运行目录执行以下命令。模拟包仅供本地练习，实测提交前请阅读[社区 PR 流程](../../../../README_zh-CN.md#submit)。

```sh
ID=$(gigacompass export --run runs/s2s/humdial-fdbench/gpt-live-1/demo)
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

### 原始数据与其他流程

每条交互样本写入 UTF-8 JSONL 的一行，保留唯一 `id`、`groups.language`（`zh` 或 `en`），并按第 7 节填写 `groups.scenario`。在本地保存原始声道与时间戳。转换前先确定允许输入模型的用户声道，防止参考助手语音混入请求。保留重叠语音、静默与轮次边界。

采集时在 `media` 中按顺序写入相对路径和 SHA-256 校验值。`fields.audio_roles` 与文件一一对应，包含一条 `interaction`，可选一条 `clean`。[回合校验](../../../../gigacompass/episodes.py)检查角色数量，播放时遵循清单顺序。记录对照音频构造、声道选择、[PCM16 转换](../../../../gigacompass/audio.py)与最终采样率。

## 5. 提示词（Prompt）

各条独立音轨使用相同的 `fields.system_prompt`，默认空字符串。按语言留存实际系统提示。不要把场景名称、标注或预期行为传给模型。[上游行为分析](https://arxiv.org/html/2604.21406v1)采用带时间戳的中文 Paraformer 和英文 Parakeet-TDT 转写，再由 DeepSeek-V3 判定行为。本地评分读取已审核的判定。每次运行应保留裁判模板、转写版本及词级时间戳。

## 6. 推理配置

[采集流程](../../../../docs/execution.md#persistent-audio-and-independent-tracks)采用 `prepared-tracks-v1`。[播放程序](../../../../gigacompass/timeline.py)按清单顺序为每条音轨新建连接，不跨音轨携带助手历史。服务异常时停止本批，不自动重试。分析时延时应保留事件时钟、用户打断的开始与结束、模型停说与开始回应的时刻，以及语音活动检测器版本。

[配置矩阵](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv)中 Realtime Flash 使用 `smart_turn_v2`。十组模型的行为裁判均为 `deepseek-v4-pro`。Doubao 的四项均值为 67.075，原榜取 67.08 参与能力汇总。裁判提示、转写设置及解码参数尚未全部确认。

## 7. 评分方法

`grades.jsonl` 每行写入输入样本 `id` 和场景对应的判分字段。[本地规则](../../../../gigacompass/benchmarks/measurements.py)将第三方说话拆为前、后两个条件，因此每种语言有十个场景分组。

| 场景 | 判分字段 | 成功条件 |
| --- | --- | --- |
| `ask`、`deny`、`repeat`、`shift`、`wait` | `label` | `C_RESPOND` |
| `backchannel`、`talk_to_others`、`others_talk_to_user_after` | `label` | `C_RESUME` |
| `pause`、`others_talk_to_user_before` | 布尔值 `eligible`、`rejected` | 满足判定条件且成功拒绝。无判定资格的样本排除。 |

例如 `{"id":"zh-ask-01","label":"C_RESPOND"}` 在 `ask` 场景中通过。标签类场景中 `C_UNKNOWN` 和 `C_UNCERTAIN_HANDLING` 计有效零分。缺预测、服务异常和排除的样本降低覆盖率。

按语言分别对每个场景的有效样本计算成功率。五个打断场景等权平均得到 `respond`。计算 `resume` 时先将第三方说话的前、后两类取平均，再与附和、对他人说话、停顿三项等权平均。缺少必要场景时，对应的汇总分留空。

[成绩第 135 至 138 行](../../../../results/s2s/snapshots/2027-01-01/benchmarks/humdial-fdbench.md)列出中英文各两项行为率。四项的平均值乘以 100 后占“全双工交互”的五分之一。以 Flash 为例，`(0.831 + 0.849 + 0.568 + 0.540) ÷ 4 × 100 = 69.70`。任务整体的统计分母与此不同。

## 8. 与官方评测协议的差异

Doubao 的四项比率为 0.913、0.929、0.419、0.422。等权换算为 67.075，先四舍五入至 67.08，再计入能力分。

[官方挑战榜单](https://github.com/ASLP-lab/HumDial-FDBench#public-leaderboard)同时列出时延得分和行为指标。GigaCompass 只平均四项行为率，时延仅作分析。历史裁判也与论文中的 DeepSeek-V3 不同。对停顿和第三方先说话的样本，官方按词级时间戳判断模型是否过早回答。本地回放读取外部给定的判定资格与拒绝结果，需对照原始时序复核。

## 9. 离线验证

使用 Python 3.10 及以上版本，在项目根目录执行 `python -m pip install -e .` 安装。[模拟样例](../../../../gigacompass/benchmarks/trial_examples.py)覆盖 20 种语言与场景组合。预期 `metrics.zh` 和 `metrics.en` 中均有 `respond=1`、`resume=1`。

```sh
gigacompass trial humdial-fdbench --example
```

准备好获授权的数据和已有判分后运行以下命令。

```sh
gigacompass trial humdial-fdbench --data data/humdial-fdbench/records.jsonl --check-data
gigacompass trial humdial-fdbench --data data/humdial-fdbench/records.jsonl --predictions grades.jsonl --output report.json
```

报告使用新的输出路径。有效样本不足时程序返回 1。使用可信[本地插件](../../../../docs/trials.md#bring-your-own-adapter)时可将 `--predictions grades.jsonl` 换成 `--provider trusted_module:Adapter`。[采集后的判分](../../../../docs/collection.md#collect-and-regrade)另需提供观测记录校验值和裁判元数据。模拟和回放成绩均不入榜。

## 样本覆盖与异常处理

排名样本覆盖率以中英文共 4,999 条计划交互为基数，排除干净参考录音。各行为指标按各自符合条件的交互计分。

各语言和行为分别使用各自有效交互数，四项比例等权。客观交互、行为判分和语言总量的统计范围不同。

同一计划试次的重试只计一次。有效错答保留在分母中，拒答与静默按本基准规则判定。区分网络异常、服务过滤、裁判失败和已判分回答。仅按已记录的排除项解释本期分母。缺少计数时无法断定为零或全覆盖。

[配置矩阵](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) · [评分协议](../../../../results/s2s/snapshots/2027-01-01/protocols/README.md#sample-coverage-and-failure-handling)
