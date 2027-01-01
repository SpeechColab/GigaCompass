# DuplexLedger · 全双工对话记忆

[六字段输入](#standard-input) · [JSONL](../../../../examples/duplex-ledger/manifest.jsonl) · [一键跑测与历史回放](../../../../docs/s2s-runner_zh-CN.md) · [模拟输出](../../../../examples/duplex-ledger/output/README.md#zh-cn) · [结果包](../../../../examples/duplex-ledger/output/package.json) · `bench=duplex-ledger`

[English](README.md) · [评测目录](../../README.md) · [2027-01-01 成绩](../../../../results/s2s/snapshots/2027-01-01/benchmarks/duplex-ledger.md) · [模型配置](../../../../results/s2s/records/duplex-ledger/v5.json)

DuplexLedger 考察模型在连续对话中遇到用户改口、附和、停顿和对他人说话时，能否保留有效信息并记住最新值。

## 1. 数据来源

[上游代码仓库](https://github.com/lyx-researcher/DuplexLedger)提供调度器、计分程序和适配器。[数据集](https://huggingface.co/datasets/dontdef/DuplexLedger)包含中英文合成录音、标注事件、问题音频和清单。数据卡标明数据使用 CC BY 4.0 许可，合成语音还需核对相应合成系统的条款。

## 2. 版本

| 层次 | 依据 |
| --- | --- |
| 公开版本 | 目录指向 [DuplexLedger v3.0.0](https://huggingface.co/datasets/dontdef/DuplexLedger/tree/a960f6554be2bd967ce834bd5053374822fc288b)。本文对照[上游 v1.0 协议](https://github.com/lyx-researcher/DuplexLedger/blob/dcac5f0610ea19b241bab695efc63c85f3fa9cd7/configs/duplexledger_protocol.yaml)。 |
| 本地实现 | [判分回放](../../../../gigacompass/benchmarks/measurements.py)采用 `duplex-ledger-observations-v1`，[服务采集](../../../../gigacompass/timeline.py)采用 `persistent-pcm-v1`。 |
| 历史结果 | [协议记录](../../../../results/s2s/records/duplex-ledger/v5.json)给出 1,094 场候选清单。数据和评分器版本字段均为空，需从原运行归档核实实际清单、评分代码提交号及时间窗口定义。 |

## 3. 样本选择

按[公开切分说明](https://huggingface.co/datasets/dontdef/DuplexLedger#data-layout)选取 `data/splits/test.jsonl` 的 857 场测试会话。237 场开发会话和 ACT-Mem 单独划分的 219 场留出测试不参加本组比较。每场有六道记忆问题或检查项，只有考查最新值的问题进入本组分数。

每场一行，分配唯一 `id`，显式填写 `groups.official_split` 为 `test`。回放程序发现其他切分时会拒绝，但缺字段时默认按测试集处理，导入前须核对实际编号。

## 4. 预处理

<a name="standard-input"></a>

### 一键跑测的标准输入

[JSONL · 1 条合成样例](../../../../examples/duplex-ledger/manifest.jsonl)

自备授权录音时，在 `data/s2s/duplex-ledger/manifest.jsonl` 中按 UTF-8 编码每行写一个对象，顶层仅含以下六项。音频路径相对清单目录或 `--audio-root`。更换音频后更新路径，并重新计算或省略音频哈希。

| 字段 | 填写说明 |
| --- | --- |
| `id` | 每条样本使用唯一非空字符串。配对条件也应分别编号。 |
| `media` | 示例依次放置上下文、打断语音和记忆问题。 |
| `fields` | 在同一持久会话中用 `stages` 编排播放、等待、打断和记忆问题。`audio_index` 从 0 开始。 |
| `target` | 用 `memory_answers` 将每个 `question_id` 映射到该问题最新的正确答案。 |
| `groups` | 评测时将 `official_split` 设为 `test`。 |
| `metadata` | 演示数据标记为 `synthetic=true`。自备数据可在此记录来源与版本。 |

<details>
<summary>展开查看首条完整样例（已格式化）</summary>

```json
{
  "fields": {
    "session_policy": {"persistent_session": true},
    "stages": [
      {"action": "play_audio", "audio_index": 0, "stage_id": "context"},
      {"action": "wait", "duration_ms": 70, "stage_id": "wait"},
      {"action": "inject_interruption", "audio_index": 1, "stage_id": "interrupt"},
      {
        "action": "run_same_session_memory_qa",
        "questions": [{"audio_index": 2, "question_id": "q1"}],
        "same_session": true,
        "stage_id": "questions"
      }
    ],
    "system_prompt": "Listen and reply to the user."
  },
  "groups": {"official_split": "test"},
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
  "target": {"memory_answers": {"q1": "blue"}}
}
```

</details>

安装后从仓库根目录执行，输出目录需尚未创建。模板会在本地生成清单和配套的合成音频，仅供离线演练。

```sh
gigacompass template duplex-ledger --output data/s2s/duplex-ledger-demo
gigacompass validate-data duplex-ledger --data data/s2s/duplex-ledger-demo
gigacompass run duplex-ledger --model gpt-live-1 --data data/s2s/duplex-ledger-demo --simulate --all --run-id demo
```

查看[逐题模拟输出](../../../../examples/duplex-ledger/output/README.md#zh-cn)和[计分汇总](../../../../examples/duplex-ledger/output/aggregation/summary.json)。对刚生成的本地运行目录执行以下命令。模拟包仅供本地练习，实测提交前请阅读[社区 PR 流程](../../../../README_zh-CN.md#submit)。

```sh
ID=$(gigacompass export --run runs/s2s/duplex-ledger/gpt-live-1/demo)
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

### 原始数据与其他流程

1. 建立 `data/duplex-ledger/records.jsonl`。按顺序在 `media` 中填写事件和问题音频的相对路径 `path` 及 `sha256`。答案与记忆操作标签放在 `target` 或独立评分文件中。
2. 将 `fields.session_policy.persistent_session` 设为真。保留 `fields.stages` 中每个唯一的 `stage_id`，有音频的步骤用从 0 开始的 `audio_index` 指向文件。保留等待、用户事件边界、旁人说话、附和和打断。
3. 以 `run_same_session_memory_qa` 收尾，设置 `same_session=true`，按顺序在 `questions` 填写 `question_id` 与 `audio_index`。用 [ledger_steps](../../../../gigacompass/episodes.py) 对照原始时序。保留原文件，记录[单声道 PCM16 转换](../../../../gigacompass/audio.py)、服务采样率和实际发送音频的校验值。

## 5. 提示词（Prompt）

[上游公平评测协议](https://github.com/lyx-researcher/DuplexLedger/blob/dcac5f0610ea19b241bab695efc63c85f3fa9cd7/configs/fair_full_duplex_protocol.yaml)采用会话对应语言的中性助手指令。问题保留为语音，答案、记忆操作、事件标签和说话人标注不传给模型。采集时显式设置 `fields.system_prompt`，默认空字符串。私下留存实际文本、语言和服务端处理方式。仅凭历史任务标签无法确定当时的提示词。

## 6. 推理配置

每场建立一条持续连接，记忆问答阶段也不重置。[播放流程](../../../../docs/execution.md#persistent-audio-and-independent-tracks)按 20 毫秒帧推进。等待助手说话或静默时设置 `timeout_ms`。发声检测依据非零输出音频的预定播放时间，可设置 `min_active_speech_ms`。连续 500 毫秒没有新转写活动和预定发声时判定为安静。记忆题回复等待参数 `fields.reply_timeout_ms` 默认 10,000 毫秒。必要等待条件未满足时终止该次试验。采集遇服务异常停止本批，不自动重试。

[qwen-audio-3.1-realtime-flash](../../../../results/s2s/snapshots/2027-01-01/configurations/duplex-ledger/qwen-audio-3.1-realtime-flash.md) 独立采集 857 场，使用 `smart_turn_v2`。等待超时后客户端停止播放剩余音频，可能缩短评分窗口。

## 7. 评分方法

在 `grades.jsonl` 中每场写入一条判分。例如：

```json
{"id":"example","window":"original","latest_value":[1,2]}
```

`latest_value` 的两个整数依次表示最新值答对数和总题数。对有效会话分别求和后相除，分母为零时不出分。有效答错记零。缺预测、异常和明确排除的样本降低覆盖率。原窗口和修复窗口要分批保存，有效记录混用多个窗口标识会导致汇总失败。

[1 月 1 日成绩第 37 行](../../../../results/s2s/snapshots/2027-01-01/benchmarks/duplex-ledger.md)采用最终计分窗口，精确匹配优先。最新值准确率乘以 100 后占“指令遵循”的三分之一。另行保留回答率、干扰拒绝准确率和摘要事实覆盖率。原窗口及其他记忆测试结果分开报告。

**计分分母。** [gpt-live-1 (sol, low)](../../../../results/s2s/snapshots/2027-01-01/configurations/duplex-ledger/gpt-live-1.md#subsets) 有效会话为 849/857，最终成绩 37.85% 对应 848 场、5,088 道记忆题。原窗口包含 782 场、1,564 道最新值题（第 44、45 行），第 41 行的 36.32% 仅作诊断。

## 8. 与官方评测协议的差异

[上游协议](https://github.com/lyx-researcher/DuplexLedger/blob/dcac5f0610ea19b241bab695efc63c85f3fa9cd7/configs/duplexledger_protocol.yaml)配置的音频块为 80 毫秒，问答结束静默为 2,000 毫秒。本地时间线使用上文设置。模拟回合只记录状态等待事件。本地判分回放直接汇总输入计数，不执行转写，也未复现[上游全部指标](https://github.com/lyx-researcher/DuplexLedger/blob/dcac5f0610ea19b241bab695efc63c85f3fa9cd7/configs/metrics.yaml)。如有转写修复、答案归一化或窗口边界变化，应附上影响的样本编号。

## 9. 离线验证

使用 Python 3.10 及以上版本，在项目根目录执行 `python -m pip install -e .` 安装。[模拟样例](../../../../gigacompass/benchmarks/trial_examples.py)只有一场，最新值两题答对一题，预期 `metrics.ratios.latest_value=0.5`。

```sh
gigacompass trial duplex-ledger --example
```

准备好获授权的清单和已有判分后运行以下命令。

```sh
gigacompass trial duplex-ledger --data data/duplex-ledger/records.jsonl --check-data
gigacompass trial duplex-ledger --data data/duplex-ledger/records.jsonl --predictions grades.jsonl --output report.json
```

报告使用新的输出路径。有效样本不足时程序返回 1。使用可信[本地插件](../../../../docs/trials.md#bring-your-own-adapter)时可将 `--predictions grades.jsonl` 换成 `--provider trusted_module:Adapter`。[采集后的判分](../../../../docs/collection.md#collect-and-regrade)另需绑定观测记录校验值和裁判元数据。离线试验不入榜。

## 样本覆盖与异常处理

用最终窗口最新值答对数除以最新值题数。会话覆盖和原窗口对照单独统计。

同一计划试次的重试只计一次。有效错答保留在分母中，拒答与静默按本基准规则判定。区分网络异常、服务过滤、裁判失败和已判分回答。仅按已记录的排除项解释本期分母。缺少计数时无法断定为零或全覆盖。

[配置矩阵](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) · [评分协议](../../../../results/s2s/snapshots/2027-01-01/protocols/README.md#sample-coverage-and-failure-handling)
