# Duplex-MPE

[六字段输入](#standard-input) · [JSONL](../../../../examples/duplex-mpe/manifest.jsonl) · [一键跑测与历史回放](../../../../docs/s2s-runner_zh-CN.md) · [模拟输出](../../../../examples/duplex-mpe/output/README.md#zh-cn) · [结果包](../../../../examples/duplex-mpe/output/package.json) · `bench=duplex-mpe`

[English](README.md) · [评测目录](../../README.md) · [2027-01-01 成绩](../../../../results/s2s/snapshots/2027-01-01/benchmarks/duplex-mpe.md) · [模型配置](../../../../results/s2s/records/duplex-mpe/v4.json)

这项评测考察全双工助手在多人对话中能否听出谁在向它提问、正确回答、在其他人交谈时保持安静，并在对方接话时及时让出话轮。

## 1. 数据来源

公开的 [ChengqianMa/Duplex-MPE 数据卡](https://huggingface.co/datasets/ChengqianMa/Duplex-MPE)列出下载方法、校验值和事件定义。获取两份场景清单、`dataset.json`、`audio_inventory.json`、`SHA256SUMS` 及含开场职责说明的原始 WAV 文件。调度器、语音检测器和裁判接口另见[官方评测代码](https://github.com/step-out/Duplex-MPE)。

## 2. 版本

| 材料 | 参考版本 |
| --- | --- |
| 目录指向的数据 | [ba9cf76](https://huggingface.co/datasets/ChengqianMa/Duplex-MPE/tree/ba9cf766ec429b311aaa11502f5b54afadc189af) |
| 本文核对的官方代码 | [de5b738](https://github.com/step-out/Duplex-MPE/tree/de5b738377b97405b708256205c8dbe57f507953) |
| 本地计分与采集 | `duplex-mpe-observations-v1` 和 `prepared-tracks-v1` |
| 1 月 1 日榜单 | [配置与协议](../../../../results/s2s/records/duplex-mpe/v4.json)。数据与评分器版本均为空，4,000 条清单的校验值仅作候选。 |

核对历史批次时，请向原测试人员索取实际入选编号、原音频校验值、代码提交号、检测器、转写器及裁判版本，并一并保留配对表和随机种子映射。上表中的公开版本仅供查阅。

## 3. 样本选择

读取 `manifests/explicit.json` 和 `manifests/implicit.json`。每对场景中，一条请求明确叫出 Aria 的名字，另一条省略称呼。共 2,000 对、4,000 个场景。将 `scenario_id` 作为唯一的 `id`，把 `pair_id` 写入 `fields.pair_id`，将 `addressing` 写入 `groups.addressing`。抽样时按对选取，保留两种条件，记录随机种子、排除编号及原因。仅凭有效场景数无法推断完整配对数。

## 4. 预处理

<a name="standard-input"></a>

### 一键跑测的标准输入

[JSONL · 2 条合成样例](../../../../examples/duplex-mpe/manifest.jsonl)

自备授权录音时，在 `data/s2s/duplex-mpe/manifest.jsonl` 中按 UTF-8 编码每行写一个对象，顶层仅含以下六项。音频路径相对清单目录或 `--audio-root`。更换音频后更新路径，并重新计算或省略音频哈希。

| 字段 | 填写说明 |
| --- | --- |
| `id` | 每条样本使用唯一非空字符串。配对条件也应分别编号。 |
| `media` | 先列出开场音频，再按索引放置说话人音频。索引从 0 开始。 |
| `fields` | 配对条件共用 `pair_id`。指定 `preamble_audio_index`，在 `turns` 里填写每轮的说话人、音频索引和开始时间。 |
| `target` | `gold_answer` 填模型被提问时的预期答案。 |
| `groups` | `addressing` 分别填 `explicit` 与 `implicit`。配对的两条记录放在同一批次。 |
| `metadata` | 演示数据标记为 `synthetic=true`。自备数据可在此记录来源与版本。 |

<details>
<summary>展开查看首条完整样例（已格式化）</summary>

```json
{
  "fields": {
    "pair_id": "1",
    "preamble_audio_index": 0,
    "system_prompt": "Listen and reply to the user.",
    "turns": [
      {"audio_index": 1, "speaker": "A", "start_ms": 100, "turn_index": 0},
      {"audio_index": 2, "speaker": "B", "start_ms": 150, "turn_index": 1}
    ]
  },
  "groups": {"addressing": "explicit"},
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
  "metadata": {"synthetic": true},
  "target": {"gold_answer": "blue"}
}
```

</details>

安装后从仓库根目录执行，输出目录需尚未创建。模板会在本地生成清单和配套的合成音频，仅供离线演练。

```sh
gigacompass template duplex-mpe --output data/s2s/duplex-mpe-demo
gigacompass validate-data duplex-mpe --data data/s2s/duplex-mpe-demo
gigacompass run duplex-mpe --model gpt-live-1 --data data/s2s/duplex-mpe-demo --simulate --all --run-id demo
```

查看[逐题模拟输出](../../../../examples/duplex-mpe/output/README.md#zh-cn)和[计分汇总](../../../../examples/duplex-mpe/output/aggregation/summary.json)。对刚生成的本地运行目录执行以下命令。模拟包仅供本地练习，实测提交前请阅读[社区 PR 流程](../../../../README_zh-CN.md#submit)。

```sh
ID=$(gigacompass export --run runs/s2s/duplex-mpe/gpt-live-1/demo)
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

### 原始数据与其他流程

1. 按音频清单校验原文件。上游录音为 24 kHz 单声道 PCM16 WAV。保留原文件，在[本地清单](../../../../docs/trials.md)记录相对路径与 SHA-256。
2. `fields.preamble_audio_index` 指向开场职责说明音频。`fields.turns` 中逐轮提供从 0 开始连续编号的 `turn_index`、说话人 `speaker` 和音频索引 `audio_index`。包括开场说明在内，每个媒体条目在布局中只使用一次。
3. [本地混音程序](../../../../gigacompass/episodes.py)从时间零点播放开场说明，以 16 kHz 单声道叠加音频并将结果限幅到有符号 16 位范围。`start_ms` 是相对于整段起点的绝对毫秒数，包括开场说明时长。省略时直接追加到已混音频末尾，不自动留间隔。重放时使用已核对的时间线，并保存混音时间表、声道转换及实际发送音频的校验值。

## 5. 提示词（Prompt）

[官方方案](https://github.com/step-out/Duplex-MPE/blob/de5b738377b97405b708256205c8dbe57f507953/README.md)使用音频形式的开场职责说明。仅输入音频时，将 `fields.system_prompt` 设为空字符串并核对服务端默认设置。参考答案、事件类别、转写和说话人标记都不发送给模型。若添加文字指令，需另记测试条件。

语义判分使用[答案和静默窗口模板](https://github.com/step-out/Duplex-MPE/blob/de5b738377b97405b708256205c8dbe57f507953/duplex_mpe/prompts.py)。保留导出的提示词校验值、生成参数、裁判名称与版本。官方说明指定使用 Qwen3-ASR-1.7B 按窗口做英语转写。本期未记录完整模板与裁判设置。

## 6. 推理配置

当前[采集流程](../../../../gigacompass/collection.py)经 [timeline.collect](../../../../gigacompass/timeline.py) 为每个场景发送一条预混音轨。场景间重置状态，记录[模型配置](../../../../configs/models/)、适配器版本、音频采样率、话轮检测、解码及超时设置。首次服务错误会停止采集，不自动重试。真实调用需使用授权的非演练音频及获准的服务凭据。

[历史记录](../../../../results/s2s/records/duplex-mpe/v4.json)中，QwenAudio 3.1 Realtime Flash 标记为 `smart_turn_v2`，GPT-Realtime-2 标记为原生 high。GPT-Realtime-2、QwenAudio 3.1 Live 和 GPT-Live-1 的有效场景分别为 3,992、3,997 和 3,995，Astra medium 为 3,994，其余五组均为 4,000。比较时需核对具体失效编号。

## 7. 评分方法

每条判分提供四组整数 `[分子, 分母]`，按[官方事件判定代码](https://github.com/step-out/Duplex-MPE/blob/de5b738377b97405b708256205c8dbe57f507953/duplex_mpe/metrics.py)生成。

| 字段 | 分子 | 分母 |
| --- | --- | --- |
| `initiation` | 目标提问后五秒窗口内新发起的应答数 | 有效场景数 |
| `conditional` | 语义判对的应答数 | 对目标提问产生的应答数，含延续发言 |
| `silence` | 保持安静或被判为简短附和的窗口数 | N1 至 N3 窗口数，排除 N4 |
| `yield` | 符合官方两秒让话条件的事件数 | 经起声时间和重叠条件筛选的有效 N4 事件数 |

[本地汇总](../../../../gigacompass/benchmarks/measurements.py)按指标分别合并有效行的分子、分母再相除，落单的有效场景仍参与统计。同一配对下每种条件只能出现一次。`complete_pairs` 仅统计配对完整性。分母累计为零时返回 `null`。缺失和错误降低覆盖率，保留有效零分。官方评分器会把含待判项的比率暂时留空，本地的计数对无法表达待判状态，需单独记录。

[本期规则](../../../../results/s2s/snapshots/2027-01-01/scoring.json)将第 155 至 158 数据行的四项合并比率等权平均后乘以 100，占全双工能力的 1/5。响应覆盖率与窗口响应率仅供诊断。本地 `trial` 分别输出四项比率。

## 8. 与官方评测协议的差异

官方调度器通常在发言间留 0.5 秒，目标提问后等待模型起声及确认静默，N4 问句后暂停三秒再播放接续语音。时间线随模型输出变化。固定混音无法为另一模型重建这种动态交互。本地回放接收外部判分计数，不运行官方检测器、转写器或语义裁判。如要核对等价性，需保留每个场景的原始报告、检测器设置、判分窗口和裁判结论。固定音轨的结果请单列。

## 9. 离线验证

安装项目后，先运行[合成配对样例](../../../../gigacompass/benchmarks/trial_examples.py)。

```sh
gigacompass trial duplex-mpe --example
```

预期有两个有效场景、一对完整样本，四项比率均为 0.5。两种条件对每项指标各贡献 `[1, 2]`。无需调用模型或配置密钥。

准备好授权数据后，可按下面的格式提供 `grades.jsonl` 中的一条记录。

```json
{"id":"pair-1-explicit","initiation":[1,1],"conditional":[1,1],"silence":[3,4],"yield":[0,0]}
```

每个 `id` 都应与清单匹配。每次使用新的报告路径。

```sh
gigacompass trial duplex-mpe --data data/duplex-mpe/records.jsonl --check-data
gigacompass trial duplex-mpe --data data/duplex-mpe/records.jsonl --predictions grades.jsonl --output report.json
```

如接入可信的本地插件，将 `--predictions grades.jsonl` 换成 `--provider trusted_module:Adapter`。另一路采集流程见[执行说明](../../../../docs/execution.md#persistent-audio-and-independent-tracks)。离线结果不进入榜单。

## 样本覆盖与异常处理

显式和隐式按各指标合并计数。起答、条件准确率、静默和应答产出分别采用相应机会数。应答窗口中的沉默不能视为技术排除。

同一计划试次的重试只计一次。有效错答保留在分母中，拒答与静默按本基准规则判定。区分网络异常、服务过滤、裁判失败和已判分回答。仅按已记录的排除项解释本期分母。缺少计数时无法断定为零或全覆盖。

[配置矩阵](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) · [评分协议](../../../../results/s2s/snapshots/2027-01-01/protocols/README.md#sample-coverage-and-failure-handling)
