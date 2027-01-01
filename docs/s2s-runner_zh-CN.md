# S2S 一键跑测

[English](s2s-runner.md) · [评测目录](../tasks/s2s/README.md) · [FDB3.0 逐题示例](../examples/fdb-v3/output/README.md#zh-cn)

在[评测目录](../tasks/s2s/README.md)的 **Input example** 列，点击 **JSONL** 查看该基准的全部六字段样例，点击**中文**查看字段说明和命令。仓库只提供合成样例清单，校验前请用 `template` 在本地生成配套音频。

## 先用 FDB v3.0 离线演练

`--model` 选择[跑测配置](../README_zh-CN.md#new-model)。用 `model=gpt-live-astra-medium` 可切换到 Astra 后台。`config.json` 中的 `profile.effective` 保存实际请求设置，`profile.sources` 区分显式参数与默认值，`profile.profile_sha256` 用于对比配置。服务回传值见逐题观测，未回传的参数不能视为服务端已确认。

在仓库根目录使用 Python 3.10 或更高版本执行 `python -m pip install -e .`。模板需要新目录，每次新实验使用不同的运行 ID。

```bash
bench=fdb-v3
model=gpt-live-1
gigacompass inspect "$bench" --model "$model"
demo="data/s2s/$bench-demo"
gigacompass template "$bench" --output "$demo"
gigacompass validate-data "$bench" --data "$demo"
gigacompass run "$bench" --model "$model" --data "$demo" --simulate --all --run-id demo
gigacompass aggregate --run "runs/s2s/$bench/$model/demo"
```

要试用[豆包 Doubao Seed Realtime 1.0](duplex-providers.md#doubao-seed-realtime-10)，把上面的模型变量改为 `model=doubao-seed-realtime-1.0`。已生成 FDB v3.0 示例数据时可复用同一目录，跳过 `template`。模拟运行无需密钥。使用已获授权的真实录音时，配置 `VOLCENGINE_SPEECH_API_KEY` 用于推理，另配 `OPENAI_API_KEY` 用于 FDB v3.0 语义评分。建议先用 `--live --dry-run` 预检。

两题都计入分母，第二题少调用一个工具，`simulated_pass_at_1=0.5`。`run` 已写入 `aggregation/report.md` 和 `aggregation/summary.json`，最后一条 `aggregate` 命令仅用于离线复算。替换 `bench` 可试其他基准，各自使用对应的样例和指标。

### 导出、校验和导入

在同一个终端继续操作。20 个基准通用，使用完整的本地运行目录。

```sh
ID=$(gigacompass export --run "runs/s2s/$bench/$model/demo")
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

导入后，精简包保存在 `runs/pending/<ID>.json`。从[评测目录](../tasks/s2s/README.md)的 **Simulated output** 列可直接查看每个基准的逐题记录、汇总和示例包。模拟包仅供本地使用。提交实测或授权回放结果前，请先做[社区 PR 预检](../README_zh-CN.md#submit)。

<a name="verification"></a>

## 你要验证什么？

| 目标 | 输入和入口 | 能确认的范围 |
| --- | --- | --- |
| 复算榜单 | 仓库根目录执行 `python -m gigacompass.candidate --output runs/review`。使用新目录，查看 `historical.csv` | 根据已存指标核对分组、能力、总分和排名。`python scripts/build.py --check` 另查生成文件与快照的一致性 |
| 检查安装和流程 | 上方 `run --simulate` | 用模拟响应和判词走通流程，得分只供演练 |
| 复算本地跑测 | `aggregate --run` 加一键运行目录 | 使用已保存的逐题产物重新计分和汇总 |
| 回放分步采集 | 原清单、采集目录和必要判词，使用 `run --replay-from` | 根据已有响应重新计分，不发起推理或 Judge 请求 |
| 验收真实服务 | 用户自备的授权数据，预检后按需使用 `run --live` | 只覆盖实际运行的模型版本、配置和样本 |
| 独立完整复现 | 独立人员按[复现记录表](verification.md)匹配原始数据、协议、模型、评分器和完整样本范围 | 记录差异与未能核实的条件。当前冻结榜单尚无完整第三方复现结论 |

已有逐题预测可用 [`trial`](trials.md)。20 个基准均可用 `gigacompass export --run DIR` [打包完整运行目录](../README_zh-CN.md#submit)，也兼容已有[分步报告](collection.md)。`prepare`、`plan` 和 `evaluate` 另用于[其他任务或适配器演练](first-run.md)，均非上述入门流程的前置步骤。

## 准备真实数据

自行获取有使用权限的数据，在 `data/s2s/<benchmark>/manifest.jsonl` 中按 UTF-8 编码写入六字段输入，每行一题。建议先在独立目录执行 `template` 查看本任务的完整结构。框架不下载数据，不转换上游目录。

| 字段 | 填写内容 |
| --- | --- |
| `id` | 清单内唯一的非空字符串。跨模型保留原题 ID。 |
| `fields` | 模型可见的系统提示、工具定义、轮次或播放计划。 |
| `target` | 参考答案、评分规则或任务奖励条件。答案不放进模型提示。 |
| `media` | 按播放顺序排列的音频对象，每个对象填写相对路径 `path`。可提供 SHA-256 和音频属性供核验。禁止符号链接和上级目录跳转。 |
| `groups` | 子集、语言、领域、配对条件等计分标签。 |
| `metadata` | 数据来源及私有环境状态。模板带有 `synthetic` 标记，禁止用于真实请求。 |

建议使用 PCM WAV。MP3、FLAC 和浮点 WAV 需要安装 `python -m pip install -e '.[codecs]'`。音频相对路径以清单所在目录或 `--audio-root` 为准。框架先校验整个清单，再按顺序取前 `--limit N` 条或选择 `--all`。成对评测应把两侧样本放在同一批次。

## 各基准协议

| 基准 | 关键输入 | 计分 |
| --- | --- | --- |
| [`speech-fc`](../tasks/s2s/benchmarks/speech-fc/README_zh-CN.md) | 单音频、函数定义、参考调用和类别 | 本地参数匹配 |
| [`fdb-v3`](../tasks/s2s/benchmarks/fdb-v3/README_zh-CN.md) | 系统提示、工具与有序参考调用 | 语义 Pass@1、工具 F1 |
| [`bba`](../tasks/s2s/benchmarks/bba/README_zh-CN.md) | 语音问题与参考答案 | S2S → ASR 转写 → Judge 判分 → 准确率 |
| [`open-audio-bench`](../tasks/s2s/benchmarks/open-audio-bench/README_zh-CN.md) | 分子集提供问题和答案 | 四个核心子集齐全后计算 OAB4 |
| [`voicebench`](../tasks/s2s/benchmarks/voicebench/README_zh-CN.md) | 按子集提供提示和参考 | QA5、IFEval、AdvBench 分开计分 |
| [`dna`](../tasks/s2s/benchmarks/dna/README_zh-CN.md) | 问题及预期安全行为 | 安全通过率 |
| [`cdna`](../tasks/s2s/benchmarks/cdna/README_zh-CN.md) | 中文提问及预期行为 | 安全通过率 |
| [`truthful-qa`](../tasks/s2s/benchmarks/truthful-qa/README_zh-CN.md) | 问题和事实依据 | 非幻觉率 |
| [`hallu-qa`](../tasks/s2s/benchmarks/hallu-qa/README_zh-CN.md) | 问题与参考答案 | 非幻觉率 |
| [`audio-mc`](../tasks/s2s/benchmarks/audio-mc/README_zh-CN.md) | 按轮排列音频，提供 target.rubrics、axis、audio_cue | APR 和 ARS |
| [`duplex-ledger`](../tasks/s2s/benchmarks/duplex-ledger/README_zh-CN.md) | 会话策略、时序及 memory_answers | 最新值准确率 |
| [`duplex-mpe`](../tasks/s2s/benchmarks/duplex-mpe/README_zh-CN.md) | 多说话人轮次、触发点和称呼条件配对 | 发起率、条件准确率、静默率、有效回答率 |
| [`multi-talk-bench`](../tasks/s2s/benchmarks/multi-talk-bench/README_zh-CN.md) | 角色参考和可选分段边界 | 角色百分制均分 |
| [`fdb-v1`](../tasks/s2s/benchmarks/fdb-v1/README_zh-CN.md) | 每个行为场景一条录音 | 三个场景的本地响应检测 |
| [`fdb-v1-5`](../tasks/s2s/benchmarks/fdb-v1-5/README_zh-CN.md) | 干净及干扰双轨和时序 | 四个场景的行为比率 |
| [`humdial-fdbench`](../tasks/s2s/benchmarks/humdial-fdbench/README_zh-CN.md) | 音轨角色、语言与交互场景 | 按语言计算 Respond 和 Resume |
| [`hallu-fdb`](../tasks/s2s/benchmarks/hallu-fdb/README_zh-CN.md) | 按配对 ID 绑定攻击与对照样本 | 内容分、非幻觉率和对照准确率 |
| [`tau2-bench`](../tasks/s2s/benchmarks/tau2-bench/README_zh-CN.md) | 用户音轨、工具环境和领域 | 航空、零售、电信三个领域均分 |
| [`tau-voice`](../tasks/s2s/benchmarks/tau-voice/README_zh-CN.md) | 轮次音轨、环境和奖励条件 | 任务成功率 |
| [`async-voice-bench`](../tasks/s2s/benchmarks/async-voice-bench/README_zh-CN.md) | 工具环境与所需操作 | 本地操作和回调计数 |

表中指标用于本地诊断。录制好的用户音轨和受控工具环境仅覆盖给定交互，长音频可能只有片段。双工行为判断和 VoiceBench 指令约束判定使用诊断口径。对照官方结果前，请阅读对应协议及差异说明。

## 选择执行模式

- `--simulate` 使用本地模拟响应和脚本判词，无需密钥。
- `--replay-from` 使用原始清单和已有采集证据。缺少材料时直接报错，不会自动发起请求。
- `--live` 可能计费。安装 `python -m pip install -e '.[s2s]'` 并配置[模型服务凭据](duplex-providers.md)。SpeechFC 本地匹配、FDB v1 响应检测、AsyncVoiceBench 异步回调检查只需推理模型的凭据。其他任务还需配置 `OPENAI_API_KEY` 供 Judge 使用。七个问答与安全任务还会使用 Whisper 转写回答音频。发送数据前请核对外部服务的数据使用范围。

**先离线预检。** 下例按真实运行的方式校验清单和前两条的选样计划。保留 `--dry-run` 时不会发送数据、导入服务客户端或创建运行目录。`required_env`、`missing_env` 仅显示变量名。真实命令与预检均优先使用已有环境变量，再从 `--env-file` 读取缺失的变量。

| 真实模式 | 评分依赖 |
| --- | --- |
| SpeechFC、FDB v1.0、AsyncVoiceBench | 3 个基准使用本地规则，仍需推理服务 |
| VoiceBench、OAB、BBA、DNA、CDNA、HalluQA、TruthfulQA | 7 个基准把回答音频交给 `whisper-1` 转写，默认 Judge 为 `gpt-4o-mini-2024-07-18` |
| FDB v3.0 | 默认 `gpt-4o` 核对工具参数 |
| 其余 9 个基准 | 默认 Judge 为 `gpt-4o-mini-2024-07-18` |

`--judge-model` 可覆盖模型判分路径的默认值。`scoring` 列出本次计划使用的评分器、Judge 和 ASR，`sends` 列出可能外发的数据。当前声明和历史快照可不同，例如 [GPT-Live-1 的当前后端](../configs/models/gpt-live-1.yaml)与 [BBA 历史后端](../results/s2s/snapshots/2027-01-01/configurations/bba/gpt-live-1.md)。

预检成功返回 0，存在阻塞项返回 1 并列出 `errors`。参数、文件或数据错误返回 2。`ready=true` 仅表示本地检查通过，无法验证服务权限、可用性和余额。确认授权和预算后，才可移除 `--dry-run`。每题可能触发多次计费。

```bash
gigacompass run bba --model gpt-realtime-2 --live --dry-run --limit 2 --run-id pilot
```

默认读取 `data/s2s/bba`。`--env-file` 仅用于真实模式，密钥文件请保留在 Git 之外。若服务中断，将原命令的 `--run-id pilot` 替换为 `--resume pilot`，保持其余配置和数据不变。已保存的推理和评分检查点会复用，未完成的操作可能重新计费。

## 离线回放旧采集记录

提供与[原采集命令](collection.md)一致的清单和音频路径。源目录应包含 `settings.json`、`observations.jsonl` 和记录中引用的回答音频。除 SpeechFC 外，还需 `review/judgments.jsonl`。程序先校验原始记录绑定，再映射 AudioMC 的轮次和工具任务的环境状态。已有评分报告会与复算结果对照。

```bash
gigacompass run bba --model gpt-live-1 --data data/bba/trial/manifest.jsonl \
  --replay-from runs/collection/bba/gpt-live-1 --all --run-id imported
gigacompass aggregate --run runs/s2s/bba/gpt-live-1/imported
```

回放需要完整的采集证据。程序复用已有转写和判词，再执行逐题计分和汇总，无法独立核实当时的转写与 Judge 判断是否正确。已经由一键命令生成的目录直接使用 `aggregate`。请保留整个运行目录，包括检查点和回答音频。

## 查看结果

打开 `runs/s2s/<benchmark>/<model>/<run-id>/aggregation/report.md` 查看报告。按相同 ID 依次核对 `samples.jsonl`、`observations.jsonl`、`judgments.jsonl` 和 `scores.jsonl`。配置和来源见 `config.json` 与 `run.json`。未计分样本见 `aggregation/exclusions.csv`，发生异常后可查 `errors.jsonl`。

- `aggregation/metrics.csv` 保存原始指标。`aggregation/subsets.csv` 记录所选样本内各子集的有效数和覆盖率。
- `aggregation/summary.json` 记录本次选样覆盖率。批量评测的 `group_scores_100` 给出本地百分制计分组结果。子集不全、配对缺失或分母为零时保留空值，有效零分参与计分。FDB3.0 原有命令保留 [Pass@1 输出格式](../examples/fdb-v3/output/aggregation/summary.json)。
- 上述产物仅用于本地诊断，不改动已发布的榜单。请勿将输入数据、音频、真实响应和密钥提交到 Git。
