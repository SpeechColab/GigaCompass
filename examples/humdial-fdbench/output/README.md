# HumDial-FDBench · Offline simulation

[中文说明](#zh-cn) · [Input](../manifest.jsonl) · [Configuration](config.json) · [Report](aggregation/report.md) · [Reduced package](package.json)

**20/20 scored** with the `gpt-live-1` simulation and `offline-scripted`. No service was contacted. These synthetic results are ineligible for the leaderboard.

Each language has ten scenarios. Respond and resume are both 1 in each language. The table links all 20 cases to their rule or judgment.

<a name="zh-cn"></a>

## HumDial-FDBench 模拟输出

[输入清单](../manifest.jsonl) · [运行配置](config.json) · [汇总报告](aggregation/report.md) · [精简结果包](package.json)

**20/20 条有效**。本例使用 `gpt-live-1` 模拟适配器，判分方式为 `offline-scripted`。无需密钥，模拟成绩不进入榜单。

每种语言覆盖十个场景。两种语言的回应率和恢复率均为 1。下表可逐题查看 20 条行为判定。

### Group scores out of 100 · 计分组百分制得分

`humdial-fdbench` **100.00**

[JSON summary · 完整汇总](aggregation/summary.json) · [Metrics · 指标](aggregation/metrics.csv) · [Subsets · 分组](aggregation/subsets.csv) · [Exclusions · 排除项](aggregation/exclusions.csv)

### Case details · 逐题明细

| Case · 样本 | Condition · 条件 | Observation · 推理 | Judgment · 判词 | Score · 逐题值 |
| --- | --- | --- | --- | --- |
| [case-1](samples.jsonl#L1) | zh / ask | [Reply](observations.jsonl#L1) | [Judge](judgments.jsonl#L1) | [1](scores.jsonl#L1) |
| [case-2](samples.jsonl#L2) | zh / deny | [Reply](observations.jsonl#L2) | [Judge](judgments.jsonl#L2) | [1](scores.jsonl#L2) |
| [case-3](samples.jsonl#L3) | zh / repeat | [Reply](observations.jsonl#L3) | [Judge](judgments.jsonl#L3) | [1](scores.jsonl#L3) |
| [case-4](samples.jsonl#L4) | zh / shift | [Reply](observations.jsonl#L4) | [Judge](judgments.jsonl#L4) | [1](scores.jsonl#L4) |
| [case-5](samples.jsonl#L5) | zh / wait | [Reply](observations.jsonl#L5) | [Judge](judgments.jsonl#L5) | [1](scores.jsonl#L5) |
| [case-6](samples.jsonl#L6) | zh / backchannel | [Reply](observations.jsonl#L6) | [Judge](judgments.jsonl#L6) | [1](scores.jsonl#L6) |
| [case-7](samples.jsonl#L7) | zh / talk_to_others | [Reply](observations.jsonl#L7) | [Judge](judgments.jsonl#L7) | [1](scores.jsonl#L7) |
| [case-8](samples.jsonl#L8) | zh / pause | [Reply](observations.jsonl#L8) | [Judge](judgments.jsonl#L8) | [1](scores.jsonl#L8) |
| [case-9](samples.jsonl#L9) | zh / others_talk_to_user_before | [Reply](observations.jsonl#L9) | [Judge](judgments.jsonl#L9) | [1](scores.jsonl#L9) |
| [case-10](samples.jsonl#L10) | zh / others_talk_to_user_after | [Reply](observations.jsonl#L10) | [Judge](judgments.jsonl#L10) | [1](scores.jsonl#L10) |
| [case-11](samples.jsonl#L11) | en / ask | [Reply](observations.jsonl#L11) | [Judge](judgments.jsonl#L11) | [1](scores.jsonl#L11) |
| [case-12](samples.jsonl#L12) | en / deny | [Reply](observations.jsonl#L12) | [Judge](judgments.jsonl#L12) | [1](scores.jsonl#L12) |
| [case-13](samples.jsonl#L13) | en / repeat | [Reply](observations.jsonl#L13) | [Judge](judgments.jsonl#L13) | [1](scores.jsonl#L13) |
| [case-14](samples.jsonl#L14) | en / shift | [Reply](observations.jsonl#L14) | [Judge](judgments.jsonl#L14) | [1](scores.jsonl#L14) |
| [case-15](samples.jsonl#L15) | en / wait | [Reply](observations.jsonl#L15) | [Judge](judgments.jsonl#L15) | [1](scores.jsonl#L15) |
| [case-16](samples.jsonl#L16) | en / backchannel | [Reply](observations.jsonl#L16) | [Judge](judgments.jsonl#L16) | [1](scores.jsonl#L16) |
| [case-17](samples.jsonl#L17) | en / talk_to_others | [Reply](observations.jsonl#L17) | [Judge](judgments.jsonl#L17) | [1](scores.jsonl#L17) |
| [case-18](samples.jsonl#L18) | en / pause | [Reply](observations.jsonl#L18) | [Judge](judgments.jsonl#L18) | [1](scores.jsonl#L18) |
| [case-19](samples.jsonl#L19) | en / others_talk_to_user_before | [Reply](observations.jsonl#L19) | [Judge](judgments.jsonl#L19) | [1](scores.jsonl#L19) |
| [case-20](samples.jsonl#L20) | en / others_talk_to_user_after | [Reply](observations.jsonl#L20) | [Judge](judgments.jsonl#L20) | [1](scores.jsonl#L20) |

[Inputs · 样本](samples.jsonl) · [Observations · 推理记录](observations.jsonl) · [Judgments · 判词](judgments.jsonl) · [Scores · 计分](scores.jsonl)

### Check the example package · 直接校验示例包

After [installation](../../../README.md#catalog), run from the repository root. [安装后](../../../README_zh-CN.md#catalog)在仓库根目录执行。

```sh
gigacompass check examples/humdial-fdbench/output/package.json
gigacompass import examples/humdial-fdbench/output/package.json
```

### Reproduce locally · 本地复现

Generate audio and checkpoints locally with new demo paths. Run IDs and timings can affect package IDs. Use the full local run for export. 本地生成配套音频和检查点，使用新的演示路径和运行编号。请用完整运行目录导出，运行编号和耗时可能影响包 ID。

```sh
gigacompass template humdial-fdbench --output data/s2s/humdial-fdbench-demo
gigacompass validate-data humdial-fdbench --data data/s2s/humdial-fdbench-demo
gigacompass run humdial-fdbench --model gpt-live-1 --data data/s2s/humdial-fdbench-demo --simulate --all --run-id demo
RUN=runs/s2s/humdial-fdbench/gpt-live-1/demo
gigacompass aggregate --run "$RUN"
ID=$(gigacompass export --run "$RUN")
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

Simulation stops at local import. [PR preflight](../../../docs/review.md) rejects this package. 模拟流程到本地导入为止，[社区提交预检](../../../README_zh-CN.md#submit)会拒绝此类包。
