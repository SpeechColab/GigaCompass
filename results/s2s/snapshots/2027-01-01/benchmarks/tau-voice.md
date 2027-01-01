# τ-Voice 1.0 · 2027-01-01

[All results](../../../README.md) · [Frozen leaderboard](../README.md) · [Scoring rules](../scoring.json) · [Full precision](../metrics.csv)

**Agent / Tool Use** · 25% of overall · Weight within capability **1/5** · Version 1.0 task completion rate × 100.

**Scoring denominator**　Use the version 1.0 task completion rate over scored tasks. Keep failed valid tasks. Other trial or version summaries are diagnostic.

[Scoring protocols, denominators and exclusions](../protocols/README.md)

## Model configurations

[Record bundle](../../../records/tau-voice/v4.json) · [All scores and configurations](../configuration-matrix.csv) · [Configuration guide](../../../records/README.md)

| Model | Score / 100 | Configuration | Ranked sample coverage |
| :--- | :--- | :--- | :--- |
| qwen-audio-3.1-realtime-plus | 67.27 | [View config](../configurations/tau-voice/qwen-audio-3.1-realtime-plus.md) | 278/278 (100.00%) tasks |
| gpt-live-1.2 (astra, high) | 64.03 | [View config](../configurations/tau-voice/gpt-live-1.2-astra-high.md) | 278/278 (100.00%) tasks |
| gpt-realtime-2 (high) | 34.89 | [View config](../configurations/tau-voice/gpt-realtime-2.md) | 278/278 (100.00%) tasks |
| gpt-live-1 (astra, medium) | 67.27 | [View config](../configurations/tau-voice/gpt-live-astra-medium.md) | 278/278 (100.00%) tasks |
| qwen-audio-3.1-realtime-flash | 71.58 | [View config](../configurations/tau-voice/qwen-audio-3.1-realtime-flash.md) | 278/278 (100.00%) tasks |
| gpt-live-1 (sol, low) | 58.27 | [View config](../configurations/tau-voice/gpt-live-1.md) | 278/278 (100.00%) tasks |
| qwen-audio-3.1-live | 80.22 | [View config](../configurations/tau-voice/qwen-audio-3.1-live.md) | 278/278 (100.00%) tasks |
| moss-live-1.1-2026-12-03 | 51.08 | [View config](../configurations/tau-voice/moss-live.md) | 278/278 (100.00%) tasks |
| seeduplex-1.2.6.1 | 31.88 | [View config](../configurations/tau-voice/seeduplex.md) | 276/278 (99.28%) tasks |
| doubao-seed-realtime-1.0 (1.3.0.0) | 31.65 | [View config](../configurations/tau-voice/doubao-seed-realtime-1.0.md) | 278/278 (100.00%) tasks |

Coverage shows scored / planned samples for ranking. See the [matrix](../configuration-matrix.csv) for the ranked and diagnostic subsets.

### Comparison notes

- **gpt-live-1 (astra, medium)**　Native tool configuration. 187 of 278 tasks passed across airline (50), retail (114) and telecom (114).
- **doubao-seed-realtime-1.0 (1.3.0.0)**　Native tool configuration. 88 of 278 tasks passed across airline (50), retail (114) and telecom (114).

**Click a metric value below** to see its subset, inference settings and scoring method.

## Metric detail

Row numbers count data rows in `metrics.csv` from one. Only **Main Value** rows enter the group score. Values retain their original scales. A dash indicates missing data.

| Row | Subset | Metric | Scale | Direction | Role | qwen-audio-3.1-realtime-plus | gpt-live-1.2 (astra, high) | gpt-realtime-2 (high) | gpt-live-1 (astra, medium) | qwen-audio-3.1-realtime-flash | gpt-live-1 (sol, low) | qwen-audio-3.1-live | moss-live-1.1-2026-12-03 | seeduplex-1.2.6.1 | doubao-seed-realtime-1.0 (1.3.0.0) |
| :--- | :--- | :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 75 | Completion · 1.0 | Task Success Rate | 0–1 | Higher | Main Value | [0.6726618705035972](../configurations/tau-voice/qwen-audio-3.1-realtime-plus.md#metric-75) | [0.6402877697841727](../configurations/tau-voice/gpt-live-1.2-astra-high.md#metric-75) | [0.3489208633093525](../configurations/tau-voice/gpt-realtime-2.md#metric-75) | [0.6726618705035972](../configurations/tau-voice/gpt-live-astra-medium.md#metric-75) | [0.7158273381294964](../configurations/tau-voice/qwen-audio-3.1-realtime-flash.md#metric-75) | [0.5827338129496403](../configurations/tau-voice/gpt-live-1.md#metric-75) | [0.802158273381295](../configurations/tau-voice/qwen-audio-3.1-live.md#metric-75) | [0.5107913669064749](../configurations/tau-voice/moss-live.md#metric-75) | [0.3188405797101449](../configurations/tau-voice/seeduplex.md#metric-75) | [0.316546762589928](../configurations/tau-voice/doubao-seed-realtime-1.0.md#metric-75) |
| 76 | Airline | Pass rate | 0–1 | Higher | Diagnostic | [0.46](../configurations/tau-voice/qwen-audio-3.1-realtime-plus.md#metric-76) | [0.7](../configurations/tau-voice/gpt-live-1.2-astra-high.md#metric-76) | [0.58](../configurations/tau-voice/gpt-realtime-2.md#metric-76) | [0.7](../configurations/tau-voice/gpt-live-astra-medium.md#metric-76) | [0.48](../configurations/tau-voice/qwen-audio-3.1-realtime-flash.md#metric-76) | [0.72](../configurations/tau-voice/gpt-live-1.md#metric-76) | [0.86](../configurations/tau-voice/qwen-audio-3.1-live.md#metric-76) | [0.64](../configurations/tau-voice/moss-live.md#metric-76) | [0.54](../configurations/tau-voice/seeduplex.md#metric-76) | [0.34](../configurations/tau-voice/doubao-seed-realtime-1.0.md#metric-76) |
| 77 | Retail | Pass rate | 0–1 | Higher | Diagnostic | [0.6140350877192983](../configurations/tau-voice/qwen-audio-3.1-realtime-plus.md#metric-77) | [0.5789473684210527](../configurations/tau-voice/gpt-live-1.2-astra-high.md#metric-77) | [0.3245614035087719](../configurations/tau-voice/gpt-realtime-2.md#metric-77) | [0.6666666666666666](../configurations/tau-voice/gpt-live-astra-medium.md#metric-77) | [0.7105263157894737](../configurations/tau-voice/qwen-audio-3.1-realtime-flash.md#metric-77) | [0.6403508771929824](../configurations/tau-voice/gpt-live-1.md#metric-77) | [0.7982456140350878](../configurations/tau-voice/qwen-audio-3.1-live.md#metric-77) | [0.5175438596491229](../configurations/tau-voice/moss-live.md#metric-77) | [0.07017543859649122](../configurations/tau-voice/seeduplex.md#metric-77) | [0.05263157894736842](../configurations/tau-voice/doubao-seed-realtime-1.0.md#metric-77) |
| 78 | Telecom | Pass rate | 0–1 | Higher | Diagnostic | [0.8245614035087719](../configurations/tau-voice/qwen-audio-3.1-realtime-plus.md#metric-78) | [0.6754385964912281](../configurations/tau-voice/gpt-live-1.2-astra-high.md#metric-78) | [0.2719298245614035](../configurations/tau-voice/gpt-realtime-2.md#metric-78) | [0.6666666666666666](../configurations/tau-voice/gpt-live-astra-medium.md#metric-78) | [0.8245614035087719](../configurations/tau-voice/qwen-audio-3.1-realtime-flash.md#metric-78) | [0.4649122807017544](../configurations/tau-voice/gpt-live-1.md#metric-78) | [0.7807017543859649](../configurations/tau-voice/qwen-audio-3.1-live.md#metric-78) | [0.4473684210526316](../configurations/tau-voice/moss-live.md#metric-78) | [0.4732142857142857](../configurations/tau-voice/seeduplex.md#metric-78) | [0.5701754385964912](../configurations/tau-voice/doubao-seed-realtime-1.0.md#metric-78) |
| 79 | Overall | Passes | Count | Ref. | Diagnostic | [187](../configurations/tau-voice/qwen-audio-3.1-realtime-plus.md#metric-79) | [178](../configurations/tau-voice/gpt-live-1.2-astra-high.md#metric-79) | [97](../configurations/tau-voice/gpt-realtime-2.md#metric-79) | [187](../configurations/tau-voice/gpt-live-astra-medium.md#metric-79) | [199](../configurations/tau-voice/qwen-audio-3.1-realtime-flash.md#metric-79) | [162](../configurations/tau-voice/gpt-live-1.md#metric-79) | [223](../configurations/tau-voice/qwen-audio-3.1-live.md#metric-79) | [142](../configurations/tau-voice/moss-live.md#metric-79) | [88](../configurations/tau-voice/seeduplex.md#metric-79) | [88](../configurations/tau-voice/doubao-seed-realtime-1.0.md#metric-79) |
| 80 | Overall | Valid items | Count | Ref. | Diagnostic | [278](../configurations/tau-voice/qwen-audio-3.1-realtime-plus.md#metric-80) | [278](../configurations/tau-voice/gpt-live-1.2-astra-high.md#metric-80) | [278](../configurations/tau-voice/gpt-realtime-2.md#metric-80) | [278](../configurations/tau-voice/gpt-live-astra-medium.md#metric-80) | [278](../configurations/tau-voice/qwen-audio-3.1-realtime-flash.md#metric-80) | [278](../configurations/tau-voice/gpt-live-1.md#metric-80) | [278](../configurations/tau-voice/qwen-audio-3.1-live.md#metric-80) | [278](../configurations/tau-voice/moss-live.md#metric-80) | [276](../configurations/tau-voice/seeduplex.md#metric-80) | [278](../configurations/tau-voice/doubao-seed-realtime-1.0.md#metric-80) |


## Reproduction

Run `gigacompass inspect tau-voice --task s2s` for the current data sources. Run `python3 scripts/build.py --check` to validate the archived scores offline. Current provider defaults cannot identify historical settings.
