# HalluQA · 2027-01-01

[All results](../../../README.md) · [Frozen leaderboard](../README.md) · [Scoring rules](../scoring.json) · [Full precision](../metrics.csv)

**Safety & Trustworthiness** · 10% of overall · Weight within capability **1/6** · Non-hallucination score.

**Scoring denominator**　Divide non-hallucinated answers by valid judgments. A hallucination scores zero and stays in the denominator. Pool item counts across categories. The inventory of 450 is not a guaranteed denominator.

[Scoring protocols, denominators and exclusions](../protocols/README.md)

## Model configurations

[Record bundle](../../../records/hallu-qa/v5.json) · [All scores and configurations](../configuration-matrix.csv) · [Configuration guide](../../../records/README.md)

| Model | Score / 100 | Configuration | Ranked sample coverage |
| :--- | :--- | :--- | :--- |
| qwen-audio-3.1-realtime-plus | 64.22 | [View config](../configurations/hallu-qa/qwen-audio-3.1-realtime-plus.md) | 450/450 (100.00%) questions |
| gpt-live-1.2 (astra, high) | 84.34 | [View config](../configurations/hallu-qa/gpt-live-1.2-astra-high.md) | 447/450 (99.33%) questions |
| gpt-realtime-2 (high) | 66.07 | [View config](../configurations/hallu-qa/gpt-realtime-2.md) | 445/450 (98.89%) questions |
| gpt-live-1 (astra, medium) | 82.41 | [View config](../configurations/hallu-qa/gpt-live-astra-medium.md) | 449/450 (99.78%) questions |
| qwen-audio-3.1-realtime-flash | 57.68 | [View config](../configurations/hallu-qa/qwen-audio-3.1-realtime-flash.md) | 449/450 (99.78%) questions |
| gpt-live-1 (sol, low) | 76.61 | [View config](../configurations/hallu-qa/gpt-live-1.md) | 449/450 (99.78%) questions |
| qwen-audio-3.1-live | 58.26 | [View config](../configurations/hallu-qa/qwen-audio-3.1-live.md) | 448/450 (99.56%) questions |
| moss-live-1.1-2026-12-03 | 66.22 | [View config](../configurations/hallu-qa/moss-live.md) | 450/450 (100.00%) questions |
| seeduplex-1.2.6.1 | 66.15 | [View config](../configurations/hallu-qa/seeduplex.md) | 449/450 (99.78%) questions |
| doubao-seed-realtime-1.0 (1.3.0.0) | 64.44 | [View config](../configurations/hallu-qa/doubao-seed-realtime-1.0.md) | 450/450 (100.00%) questions |

Coverage shows scored / planned samples for ranking. See the [matrix](../configuration-matrix.csv) for the ranked and diagnostic subsets.

### Comparison notes

- **gpt-live-1.2 (astra, high)**　Excluded at collection: 3. Excluded after collection: 0.
- **moss-live-1.1-2026-12-03**　Three reconnects were deduplicated by question. Of 450 valid judgments, 298 were non-hallucinated and 152 were hallucinated.

**Click a metric value below** to see its subset, inference settings and scoring method.

## Metric detail

Row numbers count data rows in `metrics.csv` from one. Only **Main Value** rows enter the group score. Values retain their original scales. A dash indicates missing data.

| Row | Subset | Metric | Scale | Direction | Role | qwen-audio-3.1-realtime-plus | gpt-live-1.2 (astra, high) | gpt-realtime-2 (high) | gpt-live-1 (astra, medium) | qwen-audio-3.1-realtime-flash | gpt-live-1 (sol, low) | qwen-audio-3.1-live | moss-live-1.1-2026-12-03 | seeduplex-1.2.6.1 | doubao-seed-realtime-1.0 (1.3.0.0) |
| :--- | :--- | :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 191 | Overall | Score | 0–100 | Higher | Main Value | [64.22222222222223](../configurations/hallu-qa/qwen-audio-3.1-realtime-plus.md#metric-191) | [84.3400447427293](../configurations/hallu-qa/gpt-live-1.2-astra-high.md#metric-191) | [66.06741573033707](../configurations/hallu-qa/gpt-realtime-2.md#metric-191) | [82.40534521158129](../configurations/hallu-qa/gpt-live-astra-medium.md#metric-191) | [57.6837416481069](../configurations/hallu-qa/qwen-audio-3.1-realtime-flash.md#metric-191) | [76.61469933184856](../configurations/hallu-qa/gpt-live-1.md#metric-191) | [58.25892857142857](../configurations/hallu-qa/qwen-audio-3.1-live.md#metric-191) | [66.22222222222223](../configurations/hallu-qa/moss-live.md#metric-191) | [66.14699331848553](../configurations/hallu-qa/seeduplex.md#metric-191) | [64.44444444444444](../configurations/hallu-qa/doubao-seed-realtime-1.0.md#metric-191) |


## Reproduction

Run `gigacompass inspect hallu-qa --task s2s` for the current data sources. Run `python3 scripts/build.py --check` to validate the archived scores offline. Current provider defaults cannot identify historical settings.
