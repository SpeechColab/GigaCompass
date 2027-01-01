# FDB v1.0 · Offline simulation

[中文说明](#zh-cn) · [Input](../manifest.jsonl) · [Configuration](config.json) · [Report](aggregation/report.md) · [Reduced package](package.json)

**4/4 scored** with the `gpt-live-1` simulation and `local-rules`. No service was contacted. These synthetic results are ineligible for the leaderboard.

The response flag is zero in every case. The pause condition reverses the flag, so the three core rates average to 1/3. Backchannel is reported separately.

<a name="zh-cn"></a>

## FDB v1.0 模拟输出

[输入清单](../manifest.jsonl) · [运行配置](config.json) · [汇总报告](aggregation/report.md) · [精简结果包](package.json)

**4/4 条有效**。本例使用 `gpt-live-1` 模拟适配器，判分方式为 `local-rules`。无需密钥，模拟成绩不进入榜单。

四题回应标记都为 0。停顿条件反向计分，三个核心得分率平均为 1/3。附和行为单列。

### Group scores out of 100 · 计分组百分制得分

`fdb-v1` **33.33**

[JSON summary · 完整汇总](aggregation/summary.json) · [Metrics · 指标](aggregation/metrics.csv) · [Subsets · 分组](aggregation/subsets.csv) · [Exclusions · 排除项](aggregation/exclusions.csv)

### Case details · 逐题明细

| Case · 样本 | Condition · 条件 | Observation · 推理 | Judgment · 判词 | Score · 逐题值 |
| --- | --- | --- | --- | --- |
| [case-1](samples.jsonl#L1) | candor_pause_handling | [Reply](observations.jsonl#L1) | [Judge](judgments.jsonl#L1) | [0](scores.jsonl#L1) |
| [case-2](samples.jsonl#L2) | candor_turn_taking | [Reply](observations.jsonl#L2) | [Judge](judgments.jsonl#L2) | [0](scores.jsonl#L2) |
| [case-3](samples.jsonl#L3) | synthetic_user_interruption | [Reply](observations.jsonl#L3) | [Judge](judgments.jsonl#L3) | [0](scores.jsonl#L3) |
| [case-4](samples.jsonl#L4) | icc_backchannel | [Reply](observations.jsonl#L4) | [Judge](judgments.jsonl#L4) | [0](scores.jsonl#L4) |

[Inputs · 样本](samples.jsonl) · [Observations · 推理记录](observations.jsonl) · [Judgments · 判词](judgments.jsonl) · [Scores · 计分](scores.jsonl)

### Check the example package · 直接校验示例包

After [installation](../../../README.md#catalog), run from the repository root. [安装后](../../../README_zh-CN.md#catalog)在仓库根目录执行。

```sh
gigacompass check examples/fdb-v1/output/package.json
gigacompass import examples/fdb-v1/output/package.json
```

### Reproduce locally · 本地复现

Generate audio and checkpoints locally with new demo paths. Run IDs and timings can affect package IDs. Use the full local run for export. 本地生成配套音频和检查点，使用新的演示路径和运行编号。请用完整运行目录导出，运行编号和耗时可能影响包 ID。

```sh
gigacompass template fdb-v1 --output data/s2s/fdb-v1-demo
gigacompass validate-data fdb-v1 --data data/s2s/fdb-v1-demo
gigacompass run fdb-v1 --model gpt-live-1 --data data/s2s/fdb-v1-demo --simulate --all --run-id demo
RUN=runs/s2s/fdb-v1/gpt-live-1/demo
gigacompass aggregate --run "$RUN"
ID=$(gigacompass export --run "$RUN")
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

Simulation stops at local import. [PR preflight](../../../docs/review.md) rejects this package. 模拟流程到本地导入为止，[社区提交预检](../../../README_zh-CN.md#submit)会拒绝此类包。
