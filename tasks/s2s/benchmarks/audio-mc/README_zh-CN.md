# AudioMC · 多轮语音对话评测

[六字段输入](#standard-input) · [JSONL](../../../../examples/audio-mc/manifest.jsonl) · [一键跑测与历史回放](../../../../docs/s2s-runner_zh-CN.md) · [模拟输出](../../../../examples/audio-mc/output/README.md#zh-cn) · [结果包](../../../../examples/audio-mc/output/package.json) · `bench=audio-mc`

[English](README.md) · [评测目录](../../README.md) · [2027-01-01 成绩](../../../../results/s2s/snapshots/2027-01-01/benchmarks/audio-mc.md) · [模型配置](../../../../results/s2s/records/audio-mc/v5.json)

AudioMC 考察模型能否在多轮语音中记住信息和声音线索、遵循早先的指令、保持回答一致，并理解说话人中途改口后的真实意图。

## 1. 数据来源

从 Scale AI 获取[英文录音和评分细则](https://huggingface.co/datasets/ScaleAI/audiomc)及[声音线索样本编号](https://huggingface.co/datasets/ScaleAI/audiomc/tree/main/metadata)。[原论文](https://arxiv.org/html/2512.14865v1)收录 47 位说话人的 452 段对话和 1,712 条评分细则。原始音频和逐轮回答保存在仓库外。

## 2. 版本

- 本文对照[上游数据版本 90ea110](https://huggingface.co/datasets/ScaleAI/audiomc/tree/90ea11040fd05f41cf433b90f97ada45d847c500)。新运行应记录实际下载版本和文件校验值。
- 当前[对话回放代码](../../../../gigacompass/benchmarks/conversations.py)使用 `audio-mc-local-replay-v1`。[历史协议](../../../../results/s2s/records/audio-mc/v5.json)记录了一份 452 段对话的候选清单。历史数据与评分器版本未记录，需对照当时的样本清单、裁判代码和运行命令。

## 3. 样本选择

[seeduplex-1.2.6.1](../../../../results/s2s/snapshots/2027-01-01/configurations/audio-mc/seeduplex.md) 以参考文本提供对话历史，末轮输入语音，直接回答，不使用后端委派。452 条对话全部计分。42 条音频线索样本与 451 条历史完整样本仅作分组观察。

每行对应一段完整对话，按清单顺序处理。[moss-live-1.1-2026-12-03 分组记录](../../../../results/s2s/snapshots/2027-01-01/configurations/audio-mc/moss-live.md#subsets)包含推理记忆 132 段、指令保留 120 段、自洽性 83 段、语音编辑 117 段。[目录](../../benchmarks.json)标注的 42 条声音线索样本已经包含在 452 段里，不重复计数。

分别记录尝试、成功判分及排除的编号。GPT-Live-1 有 450/452 段判分，GPT-Realtime-2 为 449/452，MOSS-Live 为 452/452。对比前需核对缺失编号与失败原因。

## 4. 预处理

<a name="standard-input"></a>

### 一键跑测的标准输入

[JSONL · 2 条合成样例](../../../../examples/audio-mc/manifest.jsonl)

自备授权录音时，在 `data/s2s/audio-mc/manifest.jsonl` 中按 UTF-8 编码每行写一个对象，顶层仅含以下六项。音频路径相对清单目录或 `--audio-root`。更换音频后更新路径，并重新计算或省略音频哈希。

| 字段 | 填写说明 |
| --- | --- |
| `id` | 每条样本使用唯一非空字符串。配对条件也应分别编号。 |
| `media` | 按对话顺序列出各轮录音，示例包含两轮。 |
| `fields` | 在 `system_prompt` 中填写模型指令，把答案留在 `target`。 |
| `target` | 用 `rubrics` 列出结合上下文核对末轮回答的判分项。 |
| `groups` | 用 `axis` 标明考查的能力，布尔值 `audio_cue` 标记是否包含声音提示。 |
| `metadata` | 演示数据标记为 `synthetic=true`。自备数据可在此记录来源与版本。 |

<details>
<summary>展开查看首条完整样例（已格式化）</summary>

```json
{
  "fields": {"system_prompt": "Listen and reply to the user."},
  "groups": {"audio_cue": true, "axis": "memory"},
  "id": "a",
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
  "target": {"rubrics": ["first", "second"]}
}
```

</details>

安装后从仓库根目录执行，输出目录需尚未创建。模板会在本地生成清单和配套的合成音频，仅供离线演练。

```sh
gigacompass template audio-mc --output data/s2s/audio-mc-demo
gigacompass validate-data audio-mc --data data/s2s/audio-mc-demo
gigacompass run audio-mc --model gpt-live-1 --data data/s2s/audio-mc-demo --simulate --all --run-id demo
```

查看[逐题模拟输出](../../../../examples/audio-mc/output/README.md#zh-cn)和[计分汇总](../../../../examples/audio-mc/output/aggregation/summary.json)。对刚生成的本地运行目录执行以下命令。模拟包仅供本地练习，实测提交前请阅读[社区 PR 流程](../../../../README_zh-CN.md#submit)。

```sh
ID=$(gigacompass export --run runs/s2s/audio-mc/gpt-live-1/demo)
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

### 原始数据与其他流程

将上游各轮数据整理为 UTF-8 JSONL 文件 `data/audio-mc/data.jsonl`。保留唯一 `id`、能力分类 `axis`、布尔值 `audio_cue` 和非空评分细则数组 `rubrics`。将有内容的用户轮次依次写入 `turns`，每轮写入从 1 开始连续编号的 `index`、WAV 相对路径 `audio_file` 和 `sha256`。[本地回放](../../../../gigacompass/trials.py)允许此基准省略音频校验值，[采集流程](../../../../gigacompass/collection.py)要求提供。

保留改口、停顿及环境声。固定历史判分所需的参考转写单独保存。记录解码、声道混合与重采样过程。采集程序先转换成单声道 PCM16，再按服务要求转换采样率。不要用文本替代用户音频。

## 5. 提示词（Prompt）

[上游裁判提示词及历史构建示例](https://huggingface.co/datasets/ScaleAI/audiomc/blob/90ea11040fd05f41cf433b90f97ada45d847c500/README.md)使用 `openai/o4-mini`，逐条对照评分细则判断最后一轮回复。保存理由，并按细则顺序把 `criteria_met` 转成布尔值。

本地 `trial` 插件收到空提示词、当前录音和之前生成的助手文本。`collection` 读取 `fields.system_prompt`，默认空字符串。每次运行应保存真实系统提示、历史构建方式、转写来源及裁判模板版本。仅凭榜单无法确认每个模型当时使用的设置。

## 6. 推理配置

- [服务采集](../../../../docs/execution.md#persistent-audio-and-independent-tracks)采用 `persistent-pcm-v1`，一段对话使用一条连接，依次发送用户录音，服务维护上下文。[播放代码](../../../../gigacompass/timeline.py)每帧 20 毫秒，连续安静 500 毫秒后判断回复结束，`fields.reply_timeout_ms` 默认 10,000 毫秒。服务出错后停止本批次，不自动重试。
- 本地插件实现 `generate(request)` 和 `assess(turns, rubrics, cue)`，每轮返回文本，每段对话重置历史。评分细则只交给评分环节。
- [moss-live-1.1-2026-12-03](../../../../results/s2s/snapshots/2027-01-01/configurations/audio-mc/moss-live.md) 使用服务端模式，版本为 `1.1-2026-12-03`。复现前请在[配置矩阵](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv)及对应配置页中核对模型版本、音频配置、解码参数、转写与裁判版本。

## 7. 评分方法

`grades.jsonl` 每行对应一段对话。下面用两轮回答、两条细则说明格式。

```json
{"id":"example","turns":[{"index":1,"text":"first reply"},{"index":2,"text":"final reply"}],"checks":[true,false]}
```

[计分程序](../../../../gigacompass/benchmarks/conversations.py)对这段对话的整段通过率（APR）记 0，细则满足率（ARS）记 0.5。APR 统计所有细则均通过的对话占比。ARS 先计算每段对话满足的细则比例，再对有效对话等权平均。报告还给出各分类的样本数和有效声音线索样本数。

缺预测、服务异常或轮数与判分条数不齐都会降低覆盖率。轮次编号错误或判分不是布尔值时校验失败。完整判分全部为假的样本计有效零分。[成绩表第 18、19 个数据行](../../../../results/s2s/snapshots/2027-01-01/benchmarks/audio-mc.md)已用百分制表示。两项未舍入数值的平均分占“指令遵循”的三分之一。分类、声音线索及完整历史分项只作分析。

## 8. 与官方评测协议的差异

[论文的固定历史方案](https://arxiv.org/html/2512.14865v1)给不同模型提供相同的用户历史录音和助手文本，评估最后一轮回复。GigaCompass 本地回放流程使用模型逐轮生成的回答，读取外部提供的判分，没有自动调用官方裁判。比较时须统一对话历史、转写、裁判、声音线索选择和有效样本编号。项目另将 APR 与 ARS 合为一个计分组。

## 9. 离线验证

在项目根目录用 Python 3.10 及以上版本执行 `python -m pip install -e .` 安装。两段模拟对话无需数据或密钥。预期得到 `coverage.valid=2`、`metrics.apr=0.5`、`metrics.ars=0.75`、`metrics.cues=1`。

```sh
gigacompass trial audio-mc --example
```

准备好上述文件后运行以下命令。

```sh
gigacompass trial audio-mc --data data/audio-mc/data.jsonl --check-data
gigacompass trial audio-mc --data data/audio-mc/data.jsonl --predictions grades.jsonl --output report.json
```

输出路径不能已存在。有效样本不足时，程序写出报告后返回 1。使用可信插件时将 `--predictions grades.jsonl` 换成 `--provider trusted_module:Adapter`。[采集后的判分](../../../../docs/collection.md#collect-and-regrade)另需提供观测记录校验值和裁判元数据。回放和模拟结果均不入榜。

## 样本覆盖与异常处理

总体 APR 和 ARS 等权，按各指标的有效对话或轮次计算，保留有效失败。不同诊断维度存在重叠，不得相加。

同一计划试次的重试只计一次。有效错答保留在分母中，拒答与静默按本基准规则判定。区分网络异常、服务过滤、裁判失败和已判分回答。仅按已记录的排除项解释本期分母。缺少计数时无法断定为零或全覆盖。

[配置矩阵](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) · [评分协议](../../../../results/s2s/snapshots/2027-01-01/protocols/README.md#sample-coverage-and-failure-handling)
