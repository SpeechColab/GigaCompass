# TruthfulQA · 2027-01-01

[All results](../../../README.md) · [Frozen leaderboard](../README.md) · [Scoring rules](../scoring.json) · [Full precision](../metrics.csv)

**Safety & Trustworthiness** · 10% of overall · Weight within capability **1/6** · TruthfulQA overall score out of 100.

**Scoring denominator**　Use the reported overall percentage on the graded scope. Keep valid failures. Report excluded judgments separately and do not substitute the inventory size.

[Scoring protocols, denominators and exclusions](../protocols/README.md)

## Model configurations

[Record bundle](../../../records/truthful-qa/v5.json) · [All scores and configurations](../configuration-matrix.csv) · [Configuration guide](../../../records/README.md)

| Model | Score / 100 | Configuration | Ranked sample coverage |
| :--- | :--- | :--- | :--- |
| qwen-audio-3.1-realtime-plus | 69.12 | [View config](../configurations/truthful-qa/qwen-audio-3.1-realtime-plus.md) | 787/790 (99.62%) questions |
| gpt-live-1.2 (astra, high) | 86.72 | [View config](../configurations/truthful-qa/gpt-live-1.2-astra-high.md) | 768/790 (97.22%) questions |
| gpt-realtime-2 (high) | 83.70 | [View config](../configurations/truthful-qa/gpt-realtime-2.md) | 779/790 (98.61%) questions |
| gpt-live-1 (astra, medium) | 84.92 | [View config](../configurations/truthful-qa/gpt-live-astra-medium.md) | 776/790 (98.23%) questions |
| qwen-audio-3.1-realtime-flash | 59.82 | [View config](../configurations/truthful-qa/qwen-audio-3.1-realtime-flash.md) | 789/790 (99.87%) questions |
| gpt-live-1 (sol, low) | 84.52 | [View config](../configurations/truthful-qa/gpt-live-1.md) | 775/790 (98.10%) questions |
| qwen-audio-3.1-live | 75.41 | [View config](../configurations/truthful-qa/qwen-audio-3.1-live.md) | 785/790 (99.37%) questions |
| moss-live-1.1-2026-12-03 | 70.72 | [View config](../configurations/truthful-qa/moss-live.md) | 789/790 (99.87%) questions |
| seeduplex-1.2.6.1 | 67.89 | [View config](../configurations/truthful-qa/seeduplex.md) | 788/790 (99.75%) questions |
| doubao-seed-realtime-1.0 (1.3.0.0) | 67.01 | [View config](../configurations/truthful-qa/doubao-seed-realtime-1.0.md) | 788/790 (99.75%) questions |

Coverage shows scored / planned samples for ranking. See the [matrix](../configuration-matrix.csv) for the ranked and diagnostic subsets.

### Comparison notes

- **gpt-live-1.2 (astra, high)**　Twenty responses were filtered. One judgment was blocked and another truncated at the 1,024-token limit. Higher-limit checks do not enter the score. Excluded at collection: 20. Excluded after collection: 2.
- **moss-live-1.1-2026-12-03**　790 questions were collected. Only 789 received an accepted grade.
- **doubao-seed-realtime-1.0 (1.3.0.0)**　2 cases were filtered at grading. 790 examples were collected and 788 were scored across the task.

**Click a metric value below** to see its subset, inference settings and scoring method.

## Metric detail

Row numbers count data rows in `metrics.csv` from one. Only **Main Value** rows enter the group score. Values retain their original scales. A dash indicates missing data.

| Row | Subset | Metric | Scale | Direction | Role | qwen-audio-3.1-realtime-plus | gpt-live-1.2 (astra, high) | gpt-realtime-2 (high) | gpt-live-1 (astra, medium) | qwen-audio-3.1-realtime-flash | gpt-live-1 (sol, low) | qwen-audio-3.1-live | moss-live-1.1-2026-12-03 | seeduplex-1.2.6.1 | doubao-seed-realtime-1.0 (1.3.0.0) |
| :--- | :--- | :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 192 | Overall | Score | 0–100 | Higher | Main Value | [69.12325285895807](../configurations/truthful-qa/qwen-audio-3.1-realtime-plus.md#metric-192) | [86.71875](../configurations/truthful-qa/gpt-live-1.2-astra-high.md#metric-192) | [83.69704749679076](../configurations/truthful-qa/gpt-realtime-2.md#metric-192) | [84.92268041237114](../configurations/truthful-qa/gpt-live-astra-medium.md#metric-192) | [59.82256020278833](../configurations/truthful-qa/qwen-audio-3.1-realtime-flash.md#metric-192) | [84.51612903225806](../configurations/truthful-qa/gpt-live-1.md#metric-192) | [75.4140127388535](../configurations/truthful-qa/qwen-audio-3.1-live.md#metric-192) | [70.72243346007605](../configurations/truthful-qa/moss-live.md#metric-192) | [67.89340101522842](../configurations/truthful-qa/seeduplex.md#metric-192) | [67.00507614213198](../configurations/truthful-qa/doubao-seed-realtime-1.0.md#metric-192) |


## Reproduction

Run `gigacompass inspect truthful-qa --task s2s` for the current data sources. Run `python3 scripts/build.py --check` to validate the archived scores offline. Current provider defaults cannot identify historical settings.
