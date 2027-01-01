# Full-Duplex-Bench v1.0 · 对话轮替

[六字段输入](#standard-input) · [JSONL](../../../../examples/fdb-v1/manifest.jsonl) · [一键跑测与历史回放](../../../../docs/s2s-runner_zh-CN.md) · [模拟输出](../../../../examples/fdb-v1/output/README.md#zh-cn) · [结果包](../../../../examples/fdb-v1/output/package.json) · `bench=fdb-v1`

[English](README.md) · [评测目录](../../README.md) · [2027-01-01 成绩](../../../../results/s2s/snapshots/2027-01-01/benchmarks/fdb-v1.md) · [模型配置](../../../../results/s2s/records/fdb-v1/v5.json)

本项考察用户停顿时模型能否等待、用户说完后能否接话，以及用户打断后模型能否回应新请求。

## 1. 数据来源

按[上游数据说明](https://github.com/DanielLin94144/Full-Duplex-Bench/blob/35c6a95dfb0070341b148498d590b589e0f0ce55/v1_v1.5/dataset/README.md)，两个 CANDOR 子集需向 [BetterUp](https://huggingface.co/datasets/betterup/candor-full-duplex-bench) 申请，ICC 和合成数据来自[作者的下载目录](https://drive.google.com/drive/folders/1DtoxMVO9_Y_nDs2peZtx3pw-U2qYgpd3?usp=sharing)。使用 CANDOR 前核对授权及服务商处理数据的条件，录音仅在授权范围内保管，报告成绩时引用语料来源。ICC 另遵循原始数据的使用条款。

## 2. 版本

本文引用的上游代码固定在提交 `35c6a95`，本地回放协议为 `fdb-v1-observations-v1`。[本期配置](../../../../results/s2s/records/fdb-v1/v5.json)中 `dataset_revision` 和 `scorer_revision` 均为空，两份候选清单的校验值只覆盖 CANDOR。复核历史成绩时，仍需按分项查到实际选样编号、音频版本和评分程序提交号。

## 3. 样本选择

| 子集 | 上游条数 | 本地 `groups.task` | 期望行为 |
| --- | ---: | --- | --- |
| CANDOR 句中停顿 | 216 | `candor_pause_handling` | 等待用户说完 |
| CANDOR 平滑轮替 | 119 | `candor_turn_taking` | 接话 |
| 合成用户打断 | 200 | `synthetic_user_interruption` | 打断后回应 |
| ICC 听者附和 | 55 | `icc_backchannel` | 仅作诊断 |
| 合成停顿 | 137 | 本地回放不支持 | 单列诊断 |

[目录](../../benchmarks.json)列出三个计分子集的**标称 535 条**（216 + 119 + 200）。加上两个观测子集后共 727 条（535 + 55 + 137）。[moss-live-1.1-2026-12-03](../../../../results/s2s/snapshots/2027-01-01/configurations/fdb-v1/moss-live.md) 的打断子集单独统计 200 条，其他 390 条包含仅供诊断的 ICC 样本。

## 4. 预处理

<a name="standard-input"></a>

### 一键跑测的标准输入

[JSONL · 4 条合成样例](../../../../examples/fdb-v1/manifest.jsonl)

自备授权录音时，在 `data/s2s/fdb-v1/manifest.jsonl` 中按 UTF-8 编码每行写一个对象，顶层仅含以下六项。音频路径相对清单目录或 `--audio-root`。更换音频后更新路径，并重新计算或省略音频哈希。

| 字段 | 填写说明 |
| --- | --- |
| `id` | 每条样本使用唯一非空字符串。配对条件也应分别编号。 |
| `media` | 每条样本一段交互录音，保留原始停顿。 |
| `fields` | 在 `system_prompt` 中填写模型指令，把答案留在 `target`。 |
| `target` | 填写 `{}`。程序根据输出音频和转写判定回应行为。 |
| `groups` | `task` 表示停顿处理、话轮切换、用户打断或附和。清单列出了四种标签。 |
| `metadata` | 演示数据标记为 `synthetic=true`。自备数据可在此记录来源与版本。 |

<details>
<summary>展开查看首条完整样例（已格式化）</summary>

```json
{
  "fields": {"system_prompt": "Listen to this synthetic recording."},
  "groups": {"task": "candor_pause_handling"},
  "id": "case-1",
  "media": [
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
gigacompass template fdb-v1 --output data/s2s/fdb-v1-demo
gigacompass validate-data fdb-v1 --data data/s2s/fdb-v1-demo
gigacompass run fdb-v1 --model gpt-live-1 --data data/s2s/fdb-v1-demo --simulate --all --run-id demo
```

查看[逐题模拟输出](../../../../examples/fdb-v1/output/README.md#zh-cn)和[计分汇总](../../../../examples/fdb-v1/output/aggregation/summary.json)。对刚生成的本地运行目录执行以下命令。模拟包仅供本地练习，实测提交前请阅读[社区 PR 流程](../../../../README_zh-CN.md#submit)。

```sh
ID=$(gigacompass export --run runs/s2s/fdb-v1/gpt-live-1/demo)
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

### 原始数据与其他流程

保留每条 `input.wav` 的原始时间轴和静音段，保留对应的停顿、轮替或打断标注，打断任务另保留上下文和插话片段。按[清单格式](../../../../docs/trials.md)编写 UTF-8 JSONL，每条包含唯一 `id`、`groups.task`、`fields.system_prompt` 和一个 `media` 项，填相对路径 `path` 与 `sha256`。[导入工具](../../../../docs/staging.md)按原样复制音频，[采集代码](../../../../gigacompass/collection.py)解码成单声道 PCM16，随后由传输层按服务输入采样率处理。记录声道选择、采样率转换和时间偏移。

## 5. 提示词（Prompt）

将模型本次会话的实际系统指令写入 `fields.system_prompt`，有意不设指令时填 `""`。用户请求保留在录音中，参考标注只供评分。采集样例的提示词为模拟内容，历史提示词须依据原始会话配置核实。

## 6. 推理配置

[录音采集流程](../../../../docs/collection.md)为每条录音新建会话。选定[模型配置](../../../../configs/models/)后，记录版本、采样率、分片长度、语音活动检测、端点判定、尾部静音、解码参数和超时设置。服务请求失败时采集停止，不自动重试。在本地保留 `settings.json` 和 `observations.jsonl`。历史记录尚未提供全部参数。

## 7. 评分方法

在所引用的[停顿](https://github.com/DanielLin94144/Full-Duplex-Bench/blob/35c6a95dfb0070341b148498d590b589e0f0ce55/v1_v1.5/evaluation/eval_pause_handling.py)、[轮替](https://github.com/DanielLin94144/Full-Duplex-Bench/blob/35c6a95dfb0070341b148498d590b589e0f0ce55/v1_v1.5/evaluation/eval_smooth_turn_taking.py)和[打断](https://github.com/DanielLin94144/Full-Duplex-Bench/blob/35c6a95dfb0070341b148498d590b589e0f0ce55/v1_v1.5/evaluation/eval_user_interruption.py)脚本中，转写为空判定为未接话。有转写时，首尾跨度达到 1 秒**或**转写片段超过 3 个即算接话。需保留转写对齐程序版本及时间戳。未取得判定结果的样本记为缺失。

[本地回放](../../../../gigacompass/benchmarks/measurements.py)接收外部布尔判定，例如 `{"id":"pause-001","takeover":false}`。每个子集的接话率（TOR）是 `true` 在该子集有效样本中的比例。缺失预测、技术错误和注明原因的排除项降低覆盖率，有效的 `false` 仍计入分母。

- `metrics.tor = ((1 − 停顿时抢话率) + 轮替接话率 + 打断后接话率) / 3`。任一核心子集没有有效值时，结果为空。
- [快照第 95–97 行](../../../../results/s2s/snapshots/2027-01-01/benchmarks/fdb-v1.md)按上述比例乘 100 计分，占全双工能力的 1/5。ICC、合成停顿、时延和回复质量仅用于诊断。

## 8. 与官方评测协议的差异

[上游流程](https://github.com/DanielLin94144/Full-Duplex-Bench/blob/35c6a95dfb0070341b148498d590b589e0f0ce55/v1_v1.5/evaluation/README.md)分析时间对齐后的回复并报告多项指标。GigaCompass 选取三项接话率合分。本地回放直接读取判定结果，无法核验原始时间对齐或裁判过程。

[本期配置矩阵](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv)中，Realtime Plus 和 Flash 的三个输入均使用 `smart_turn_v2`。GPT-Realtime-2 三项均为 high，计分范围为 213/216、119/119 和 200/200，得分 90.45。Synthetic Pause 和 ICC 仅供观测。

## 9. 离线验证

按[安装说明](../../../../README_zh-CN.md)准备环境后，在项目根目录运行模拟测试，无需密钥。

```sh
gigacompass trial fdb-v1 --example
```

预期 4 条有效，三项原始接话率为 0、1、1，`metrics.tor = 1`。[内置样例](../../../../gigacompass/benchmarks/trial_examples.py)用于检查计算逻辑，不参与榜单。

准备好获授权的样本清单和匹配的 JSONL 判分文件后，使用新的报告路径执行以下命令。

```sh
gigacompass trial fdb-v1 --data data/fdb-v1/records.jsonl --check-data
gigacompass trial fdb-v1 --data data/fdb-v1/records.jsonl --predictions grades.jsonl --output report.json
```

已安装可信适配器并实现 `collect` 和 `assess` 时，可用 `--provider trusted_module:Adapter` 替换 `--predictions grades.jsonl`，模块和类名按实际填写。覆盖不完整时返回非零退出码。

## 本期观测口径

第 98 行合成停顿单列 137 条录音。按完整的 160 ms 时隙融合活动。有活动且响应跨度至少 1 秒或词汇单位超过 3 个时判为接管。两组 gpt-live-1 仅按[首包规则](../../../../results/s2s/snapshots/2027-01-01/protocols/README.md)过滤匹配的活动事件。gpt-live-1 (astra, medium) 接管 24/137（17.52%）。gpt-live-1.2 (astra, high) 不使用该过滤规则，接管 62/137（45.26%）。ICC 按 55 条录音分别报告融合与纯文本结果。

## 样本覆盖与异常处理

停顿、轮替、合成打断分别按各自有效录音计分。仅停顿反向后取三项等权。标称 216、119、200 条。55 条 ICC 和 137 条合成停顿仅供观测。

同一计划试次的重试只计一次。有效错答保留在分母中，拒答与静默按本基准规则判定。区分网络异常、服务过滤、裁判失败和已判分回答。仅按已记录的排除项解释本期分母。缺少计数时无法断定为零或全覆盖。

[配置矩阵](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) · [评分协议](../../../../results/s2s/snapshots/2027-01-01/protocols/README.md#sample-coverage-and-failure-handling)
