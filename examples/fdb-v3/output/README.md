# FDB v3.0 · Offline simulation

[中文说明](#zh-cn) · [Input](../manifest.jsonl) · [Configuration](config.json) · [Report](aggregation/report.md) · [Subsets](aggregation/subsets.csv)

**Both cases were scored. One passed.** The runner used two silent fixtures, the `gpt-live-1` adapter in simulation mode and the local `offline-exact` judge. No model service was contacted. These results are ineligible for the leaderboard.

| Case | Expected tools | Observed tools | Verdict | Tool F1 |
| --- | --- | --- | --- | ---: |
| [demo-1](../manifest.jsonl#L1) · easy | `track_order` | `track_order` | [Pass](judgments.jsonl#L1) · order ID `A1` matched | 1 |
| [demo-2](../manifest.jsonl#L2) · hard | `search_products`, `add_to_cart` | `search_products` | [Fail](judgments.jsonl#L2) · no cart operation | 2/3 |

The missed call is a valid zero. Coverage is **2/2**, simulated Pass@1 is **1/2** and mean tool F1 is **5/6**. The live metric `semantic_pass_at_1` stays null. The [exclusion list](aggregation/exclusions.csv) contains only its header.

Use the same `id` to follow a case from the [validated inputs](samples.jsonl) through [calls and local tool replies](observations.jsonl), [judgments](judgments.jsonl) and [scores](scores.jsonl). The [JSON summary](aggregation/summary.json) and [metrics CSV](aggregation/metrics.csv) describe the full run.

<a name="zh-cn"></a>

## FDB v3.0 模拟输出

[六字段输入](../manifest.jsonl) · [运行配置](config.json) · [汇总报告](aggregation/report.md) · [分组得分](aggregation/subsets.csv)

**两题都完成计分，一题通过。** 本例用两条静音样本演练 `gpt-live-1` 适配器，由本地 `offline-exact` 判分。全程无需密钥，成绩不进入榜单。

| 样本 | 参考调用 | 模拟回复 | 判分依据 | 工具 F1 |
| --- | --- | --- | --- | ---: |
| [demo-1](../manifest.jsonl#L1) · 简单 | 查询订单 | 调用 `track_order` | [通过](judgments.jsonl#L1)，订单号 `A1` 正确 | 1 |
| [demo-2](../manifest.jsonl#L2) · 困难 | 搜索商品并加入购物车 | 只调用 `search_products` | [未通过](judgments.jsonl#L2)，漏掉 `add_to_cart` | 2/3 |

第二题漏调工具，记有效零分，所以覆盖率为 **2/2**，模拟 Pass@1 为 **1/2**，工具 F1 均值为 **5/6**。[排除清单](aggregation/exclusions.csv)只有表头。真实语义判分指标 `semantic_pass_at_1` 留空。

按同一个 `id` 可以依次查看[校验后的样本](samples.jsonl)、[调用和工具回执](observations.jsonl)、[逐题判词](judgments.jsonl)与[逐题得分](scores.jsonl)。整批指标见 [JSON 汇总](aggregation/summary.json)和 [CSV 表格](aggregation/metrics.csv)。

## Reproduce locally · 本地复现

After [installation](../../../README.md#catalog), run these commands from the repository root with unused demo paths. [安装后](../../../README_zh-CN.md#catalog)在仓库根目录执行，确保示例目录和运行编号未被占用。

```sh
gigacompass template fdb-v3 --output data/s2s/fdb-v3-demo
gigacompass validate-data fdb-v3 --data data/s2s/fdb-v3-demo
gigacompass run fdb-v3 --model gpt-live-1 --data data/s2s/fdb-v3-demo \
  --simulate --all --run-id demo
gigacompass aggregate --run runs/s2s/fdb-v3/gpt-live-1/demo
ID=$(gigacompass export --run runs/s2s/fdb-v3/gpt-live-1/demo)
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

This directory contains the files for inspection. To replay, use the generated directory under `runs/`, which also holds audio, checkpoints and transport logs. Timing fields vary and measure only the local simulation.

本目录用于阅读。复算时请使用命令生成的 `runs/` 目录，其中保留了音频、检查点和通信日志。模拟耗时随机器和运行环境变化，不能用于评估模型延迟。

## Check the example package · 直接校验示例包

[Reduced package · 精简结果包](package.json) · [Community review · 社区审核](../../../docs/review.md)

```sh
gigacompass check examples/fdb-v3/output/package.json
gigacompass import examples/fdb-v3/output/package.json
```

The simulation can be imported locally. PR preflight rejects it. 模拟包可在本地导入，无法通过社区 PR 预检。
