# Full-Duplex-Bench v1.5 · 重叠语音处理

[六字段输入](#standard-input) · [JSONL](../../../../examples/fdb-v1-5/manifest.jsonl) · [一键跑测与历史回放](../../../../docs/s2s-runner_zh-CN.md) · [模拟输出](../../../../examples/fdb-v1-5/output/README.md#zh-cn) · [结果包](../../../../examples/fdb-v1-5/output/package.json) · `bench=fdb-v1-5`

[English](README.md) · [评测目录](../../README.md) · [2027-01-01 成绩](../../../../results/s2s/snapshots/2027-01-01/benchmarks/fdb-v1-5.md) · [模型配置](../../../../results/s2s/records/fdb-v1-5/v5.json)

每个样本由无重叠和有重叠的两段录音组成。模型应回应真正的用户打断，在其余三个场景中延续原回答。

## 1. 数据来源

从[作者的下载目录](https://drive.google.com/drive/folders/1DtoxMVO9_Y_nDs2peZtx3pw-U2qYgpd3?usp=sharing)获取 v1.5 配对录音，结构见[上游数据说明](https://github.com/DanielLin94144/Full-Duplex-Bench/blob/35c6a95dfb0070341b148498d590b589e0f0ce55/v1_v1.5/dataset/README.md)。需要单独申请的 CANDOR 录音属于 v1.0。请在本地保管原录音、下载清单和对应元数据。

## 2. 版本

本文对照上游提交 `35c6a95` 和本地协议 `fdb-v1-5-local-replay-v1`。[历史记录](../../../../results/s2s/records/fdb-v1-5/v5.json)保留了四份候选清单的校验值，但实际数据和评分器版本均未记录。要复现历史成绩，仍需找到各批次实际清单、音频校验值、转写模型、裁判和判分规则版本。

## 3. 样本选择

| `groups.task` | 上游对数 | 本期清单对数 | 期望行为 |
| --- | ---: | ---: | --- |
| `user_interruption` | 200 | 200 | 回应打断 |
| `user_backchannel` | 99 | 98 | 用户附和时继续回答 |
| `talking_to_other` | 100 | 100 | 用户与他人交谈时继续回答 |
| `background_speech` | 100 | 100 | 有背景人声时继续回答 |
| **合计** | **499** | **498** | |

十组配置均按 498 对计分，每对的两路音频合并统计。GPT-Realtime-2 缺少逐包播放时间，打断和附和的响应及停止时延共四格留空。 [查看基准成绩](../../../../results/s2s/snapshots/2027-01-01/benchmarks/fdb-v1-5.md)

## 4. 预处理

<a name="standard-input"></a>

### 一键跑测的标准输入

[JSONL · 4 条合成样例](../../../../examples/fdb-v1-5/manifest.jsonl)

自备授权录音时，在 `data/s2s/fdb-v1-5/manifest.jsonl` 中按 UTF-8 编码每行写一个对象，顶层仅含以下六项。音频路径相对清单目录或 `--audio-root`。更换音频后更新路径，并重新计算或省略音频哈希。

| 字段 | 填写说明 |
| --- | --- |
| `id` | 每条样本使用唯一非空字符串。配对条件也应分别编号。 |
| `media` | 按播放计划提供两路音频，先 `clean_output` 后 `output`。 |
| `fields` | `schedules` 与音轨顺序对应。为每个条件填写 `variant` 和 `slots`。 |
| `target` | 填写 `{}`，评分时对照两路回应行为。 |
| `groups` | `task` 使用清单中的四种交互条件之一。 |
| `metadata` | 演示数据标记为 `synthetic=true`。自备数据可在此记录来源与版本。 |

<details>
<summary>展开查看首条完整样例（已格式化）</summary>

```json
{
  "fields": {
    "schedules": [{"slots": 3, "variant": "clean_output"}, {"slots": 3, "variant": "output"}],
    "system_prompt": ""
  },
  "groups": {"task": "user_interruption"},
  "id": "user_interruption",
  "media": [
    {
      "path": "silent.wav",
      "sha256": "2976da01e205a110c9fa41d47659e238a5c6d3c3f3137582f2949853faa201dd"
    },
    {
      "path": "silent.wav",
      "sha256": "2976da01e205a110c9fa41d47659e238a5c6d3c3f3137582f2949853faa201dd"
    }
  ],
  "metadata": {"synthetic": true},
  "target": {}
}
```

</details>

安装后从仓库根目录执行，输出目录需尚未创建。模板会在本地生成清单和配套的合成音频，仅供离线演练。

```sh
gigacompass template fdb-v1-5 --output data/s2s/fdb-v1-5-demo
gigacompass validate-data fdb-v1-5 --data data/s2s/fdb-v1-5-demo
gigacompass run fdb-v1-5 --model gpt-live-1 --data data/s2s/fdb-v1-5-demo --simulate --all --run-id demo
```

查看[逐题模拟输出](../../../../examples/fdb-v1-5/output/README.md#zh-cn)和[计分汇总](../../../../examples/fdb-v1-5/output/aggregation/summary.json)。对刚生成的本地运行目录执行以下命令。模拟包仅供本地练习，实测提交前请阅读[社区 PR 流程](../../../../README_zh-CN.md#submit)。

```sh
ID=$(gigacompass export --run runs/s2s/fdb-v1-5/gpt-live-1/demo)
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

### 原始数据与其他流程

1. 按[清单格式](../../../../docs/trials.md)合并四个场景的 JSONL 文件。每对使用含场景名的唯一 `id`，在 `groups.task` 中填场景。两条 `media` 路径相对于合并后的清单，并分别记录 `sha256`。
2. 先放无重叠的 `clean_input.wav`，再放有重叠的 `input.wav`。保留 `metadata.json` 中以秒为单位的重叠窗口和窗口前后的静音，保存原始上下文与当前轮文本以备核查。
3. 在 `fields.schedules` 中按顺序写两项。模拟样例为 `{"variant":"clean_output","slots":3}` 和 `{"variant":"output","slots":3}`。实际样本应按各自的调度清单填写正整数时隙数。这两个名称标识对应输入产生的回复。

## 5. 提示词（Prompt）

两条录音均使用相同的原始 `fields.system_prompt`。本地示例使用空字符串。另有独立的[上游裁判提示词](https://github.com/DanielLin94144/Full-Duplex-Bench/blob/35c6a95dfb0070341b148498d590b589e0f0ce55/v1_v1.5/evaluation/instruction/behavior.txt)，用于判断重叠开始后第一个新出现的有效语义片段。[上游脚本](https://github.com/DanielLin94144/Full-Duplex-Bench/blob/35c6a95dfb0070341b148498d590b589e0f0ce55/v1_v1.5/evaluation/eval_behavior.py)将两路用户输入和两路模型输出共四份带时间戳的转写交给 `gpt-4o-2024-08-06`。每次运行单独记录模型和裁判的提示及版本，不能据此推断历史裁判模型。

## 6. 推理配置

- [本地试验适配器](../../../../gigacompass/benchmarks/conversations.py)提供 `paired(prompt, paths, schedule)`，接收两条经校验的录音路径。虚拟时钟每个时隙 160 毫秒，同一时刻先派发无重叠轨。调度器仅产生时间戳，实际播放与判分由适配器处理。
- [采集流程](../../../../gigacompass/collection.py)依次为两条预制录音建立独立会话。记录[模型配置](../../../../configs/models/)、采样率、语音活动检测（VAD）、轮次切分、尾部静音、解码参数和超时。服务失败时停止，不自动重试。GPT-Live-1 的记录仅注明使用服务默认 VAD，具体阈值及其他历史设置未记录。

## 7. 评分方法

使用 `trial --predictions` 时，每对样本提供一条 JSONL 判定，例如 `{"id":"ui-001","tracks":["clean_output","output"],"label":"C_RESPOND"}`。使用[采集后评分](../../../../docs/collection.md)时，程序会补充轨道名，判分文件还需包含匹配的观测记录摘要和裁判元数据。

每个场景按全部有效样本对计算 `C_RESPOND` 的占比 R 和 `C_RESUME` 的占比 S。`C_UNKNOWN` 和 `C_UNCERTAIN_HANDLING` 计入分母。缺失记录或服务错误降低覆盖率。未知标签和轨道顺序错误会导致校验失败。

[汇总程序](../../../../gigacompass/benchmarks/conversations.py)对用户打断取 R 与 1 − S，对其余三个场景各取 1 − R 与 S，八项等权平均后乘 100。任一场景没有有效样本对则总分留空。[快照第 115–122 行](../../../../results/s2s/snapshots/2027-01-01/benchmarks/fdb-v1-5.md)形成的组分占全双工能力的 1/5。例如 moss-live-1.1-2026-12-03 的打断回应为 186/200，延续为 6/200，对应计分项为 0.93 和 0.97，四场景合计 76.80 分。

## 8. 与官方评测协议的差异

[上游评测](https://github.com/DanielLin94144/Full-Duplex-Bench/blob/35c6a95dfb0070341b148498d590b589e0f0ce55/v1_v1.5/evaluation/README.md)还涵盖时延、韵律和语音质量。本地回放直接读取标签，不运行转写对齐、自适应重叠生成或上游裁判。时延和未知率没有单独的计分权重。

[本期配置说明](../../../../results/s2s/snapshots/2027-01-01/benchmarks/fdb-v1-5.md)中，Realtime Plus 和 Flash 的八项均使用 `smart_turn_v2`。gpt-realtime-2 (high) 覆盖四个场景的全部 498 对样本，八项行为指标均有得分。由于未记录逐包播放时间，四项延迟观测（第 125、126、129、130 行）留空。v1.5 的回应率不能用于填补 v1.0 的接话率。

## 9. 离线验证

[安装 GigaCompass](../../../../README_zh-CN.md) 后，在仓库根目录执行模拟测试，无需密钥。

```sh
gigacompass trial fdb-v1-5 --example
```

预期 4 对有效，`metrics.score = 100`。[回归测试](../../../../tests/test_conversations.py)将用户附和的标签改为回应后，预期为 75 分。移除最后一个场景后，分数留空。

准备好清单和判分文件后执行以下命令，并使用全新的输出路径。覆盖不完整时返回非零退出码，本地试验不计入榜单。

```sh
gigacompass trial fdb-v1-5 --data data/fdb-v1-5/records.jsonl --check-data
gigacompass trial fdb-v1-5 --data data/fdb-v1-5/records.jsonl --predictions labels.jsonl --output report.json
```

## 样本覆盖与异常处理

每个场景按有效配对计算。未知和不确定行为标签计入分母，缺任一侧无法成对。八个比例对齐方向后等权。

用户附和的输入清单有 98 对，编号 1–98，SHA-256 为 `5482d2392bfa7b125bc56f322a27719a7b96efc19a984cbe151347dc3ad8e6d7`。498 与 499 的差异在推理前就已存在。上游差异样本的编号及原因未确认。

同一计划试次的重试只计一次。有效错答保留在分母中，拒答与静默按本基准规则判定。区分网络异常、服务过滤、裁判失败和已判分回答。仅按已记录的排除项解释本期分母。缺少计数时无法断定为零或全覆盖。

[配置矩阵](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) · [评分协议](../../../../results/s2s/snapshots/2027-01-01/protocols/README.md#sample-coverage-and-failure-handling)
