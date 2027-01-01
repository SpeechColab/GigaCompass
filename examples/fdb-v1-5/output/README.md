# FDB v1.5 · Offline simulation

[中文说明](#zh-cn) · [Input](../manifest.jsonl) · [Configuration](config.json) · [Report](aggregation/report.md) · [Reduced package](package.json)

**4/4 scored** with the `gpt-live-1` simulation and `offline-scripted`. No service was contacted. These synthetic results are ineligible for the leaderboard.

The interruption case gets C_RESPOND. The other three scenarios get C_RESUME. All four expected behaviors are present.

<a name="zh-cn"></a>

## FDB v1.5 模拟输出

[输入清单](../manifest.jsonl) · [运行配置](config.json) · [汇总报告](aggregation/report.md) · [精简结果包](package.json)

**4/4 条有效**。本例使用 `gpt-live-1` 模拟适配器，判分方式为 `offline-scripted`。无需密钥，模拟成绩不进入榜单。

用户打断场景判为 C_RESPOND，另外三种场景均判为 C_RESUME，四项行为均符合预期。

### Group scores out of 100 · 计分组百分制得分

`fdb-v1-5` **100.00**

[JSON summary · 完整汇总](aggregation/summary.json) · [Metrics · 指标](aggregation/metrics.csv) · [Subsets · 分组](aggregation/subsets.csv) · [Exclusions · 排除项](aggregation/exclusions.csv)

### Case details · 逐题明细

| Case · 样本 | Condition · 条件 | Observation · 推理 | Judgment · 判词 | Score · 逐题值 |
| --- | --- | --- | --- | --- |
| [user_interruption](samples.jsonl#L1) | user_interruption | [Reply](observations.jsonl#L1) | [Judge](judgments.jsonl#L1) | [C_RESPOND](scores.jsonl#L1) |
| [user_backchannel](samples.jsonl#L2) | user_backchannel | [Reply](observations.jsonl#L2) | [Judge](judgments.jsonl#L2) | [C_RESUME](scores.jsonl#L2) |
| [talking_to_other](samples.jsonl#L3) | talking_to_other | [Reply](observations.jsonl#L3) | [Judge](judgments.jsonl#L3) | [C_RESUME](scores.jsonl#L3) |
| [background_speech](samples.jsonl#L4) | background_speech | [Reply](observations.jsonl#L4) | [Judge](judgments.jsonl#L4) | [C_RESUME](scores.jsonl#L4) |

[Inputs · 样本](samples.jsonl) · [Observations · 推理记录](observations.jsonl) · [Judgments · 判词](judgments.jsonl) · [Scores · 计分](scores.jsonl)

### Check the example package · 直接校验示例包

After [installation](../../../README.md#catalog), run from the repository root. [安装后](../../../README_zh-CN.md#catalog)在仓库根目录执行。

```sh
gigacompass check examples/fdb-v1-5/output/package.json
gigacompass import examples/fdb-v1-5/output/package.json
```

### Reproduce locally · 本地复现

Generate audio and checkpoints locally with new demo paths. Run IDs and timings can affect package IDs. Use the full local run for export. 本地生成配套音频和检查点，使用新的演示路径和运行编号。请用完整运行目录导出，运行编号和耗时可能影响包 ID。

```sh
gigacompass template fdb-v1-5 --output data/s2s/fdb-v1-5-demo
gigacompass validate-data fdb-v1-5 --data data/s2s/fdb-v1-5-demo
gigacompass run fdb-v1-5 --model gpt-live-1 --data data/s2s/fdb-v1-5-demo --simulate --all --run-id demo
RUN=runs/s2s/fdb-v1-5/gpt-live-1/demo
gigacompass aggregate --run "$RUN"
ID=$(gigacompass export --run "$RUN")
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

Simulation stops at local import. [PR preflight](../../../docs/review.md) rejects this package. 模拟流程到本地导入为止，[社区提交预检](../../../README_zh-CN.md#submit)会拒绝此类包。
