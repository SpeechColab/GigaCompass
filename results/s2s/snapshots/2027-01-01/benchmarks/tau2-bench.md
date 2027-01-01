# Tau2Bench · 2027-01-01

[All results](../../../README.md) · [Frozen leaderboard](../README.md) · [Scoring rules](../scoring.json) · [Full precision](../metrics.csv)

**Agent / Tool Use** · 25% of overall · Weight within capability **1/5** · Audio overall task success rate.

**Release note**　Use nine equal trial-by-domain rates. GPT Live 1.2 high has 448 valid attempts. GPT Live 1 medium has 446.

**Scoring denominator**　Use the reported audio success rate. When trial counts are available, average domain-by-trial rates equally. A planned trial is distinct from a transport retry.

[Scoring protocols, denominators and exclusions](../protocols/README.md)

## Model configurations

[Record bundle](../../../records/tau2-bench/v5.json) · [All scores and configurations](../configuration-matrix.csv) · [Configuration guide](../../../records/README.md)

| Model | Score / 100 | Configuration | Ranked sample coverage |
| :--- | :--- | :--- | :--- |
| qwen-audio-3.1-realtime-plus | 72.00 | [View config](../configurations/tau2-bench/qwen-audio-3.1-realtime-plus.md) | 450/450 (100.00%) task attempts |
| gpt-live-1.2 (astra, high) | 80.84 | [View config](../configurations/tau2-bench/gpt-live-1.2-astra-high.md) | 448/450 (99.56%) task attempts |
| gpt-realtime-2 (high) | 55.11 | [View config](../configurations/tau2-bench/gpt-realtime-2.md) | 450/450 (100.00%) task attempts |
| gpt-live-1 (astra, medium) | 77.73 | [View config](../configurations/tau2-bench/gpt-live-astra-medium.md) | 446/450 (99.11%) task attempts |
| qwen-audio-3.1-realtime-flash | 70.22 | [View config](../configurations/tau2-bench/qwen-audio-3.1-realtime-flash.md) | 450/450 (100.00%) task attempts |
| gpt-live-1 (sol, low) | 78.00 | [View config](../configurations/tau2-bench/gpt-live-1.md) | 450/450 (100.00%) task attempts |
| qwen-audio-3.1-live | 77.33 | [View config](../configurations/tau2-bench/qwen-audio-3.1-live.md) | 450/450 (100.00%) task attempts |
| moss-live-1.1-2026-12-03 | 58.89 | [View config](../configurations/tau2-bench/moss-live.md) | 450/450 (100.00%) task attempts |
| seeduplex-1.2.6.1 | 42.67 | [View config](../configurations/tau2-bench/seeduplex.md) | 450/450 (100.00%) task attempts |
| doubao-seed-realtime-1.0 (1.3.0.0) | 35.78 | [View config](../configurations/tau2-bench/doubao-seed-realtime-1.0.md) | 450/450 (100.00%) task attempts |

Coverage shows scored / planned samples for ranking. See the [matrix](../configuration-matrix.csv) for the ranked and diagnostic subsets.

### Comparison notes

- **gpt-live-1.2 (astra, high)**　362 successes in 448 valid audio attempts. Weight the nine domain and trial rates equally. Telecom trials include 50, 49 and 49 attempts. Excluded at collection: 2. Excluded after collection: 0.
- **gpt-live-1 (astra, medium)**　Four attempts with infrastructure failures are excluded. There were 347 successes in 446 scored attempts out of 450. Each of the nine domain × trial rates has equal weight.
- **gpt-live-1 (sol, low)**　The audio sessions use gpt-6-sol low. Native task rewards determine the score.
- **seeduplex-1.2.6.1**　The recorded summary gives 192/450. The ranked input uses 2 decimal places.

**Click a metric value below** to see its subset, inference settings and scoring method.

## Metric detail

Row numbers count data rows in `metrics.csv` from one. Only **Main Value** rows enter the group score. Values retain their original scales. A dash indicates missing data.

| Row | Subset | Metric | Scale | Direction | Role | qwen-audio-3.1-realtime-plus | gpt-live-1.2 (astra, high) | gpt-realtime-2 (high) | gpt-live-1 (astra, medium) | qwen-audio-3.1-realtime-flash | gpt-live-1 (sol, low) | qwen-audio-3.1-live | moss-live-1.1-2026-12-03 | seeduplex-1.2.6.1 | doubao-seed-realtime-1.0 (1.3.0.0) |
| :--- | :--- | :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 46 | Audio Overall | Task Success Rate | 0–100 | Higher | Main Value | [72](../configurations/tau2-bench/qwen-audio-3.1-realtime-plus.md#metric-46) | [80.84353741496598](../configurations/tau2-bench/gpt-live-1.2-astra-high.md#metric-46) | [55.11111111111111](../configurations/tau2-bench/gpt-realtime-2.md#metric-46) | [77.72940287226001](../configurations/tau2-bench/gpt-live-astra-medium.md#metric-46) | [70.22222222222221](../configurations/tau2-bench/qwen-audio-3.1-realtime-flash.md#metric-46) | [78](../configurations/tau2-bench/gpt-live-1.md#metric-46) | [77.33333333333333](../configurations/tau2-bench/qwen-audio-3.1-live.md#metric-46) | [58.88888888888889](../configurations/tau2-bench/moss-live.md#metric-46) | [42.67](../configurations/tau2-bench/seeduplex.md#metric-46) | [35.77777777777777](../configurations/tau2-bench/doubao-seed-realtime-1.0.md#metric-46) |
| 47 | Audio / Airline | Task Success Rate | 0–100 | Higher | Diagnostic | [58.66666666666666](../configurations/tau2-bench/qwen-audio-3.1-realtime-plus.md#metric-47) | [80.66666666666666](../configurations/tau2-bench/gpt-live-1.2-astra-high.md#metric-47) | [68](../configurations/tau2-bench/gpt-realtime-2.md#metric-47) | [82.53061224489797](../configurations/tau2-bench/gpt-live-astra-medium.md#metric-47) | [54](../configurations/tau2-bench/qwen-audio-3.1-realtime-flash.md#metric-47) | [77.33333333333333](../configurations/tau2-bench/gpt-live-1.md#metric-47) | [84.66666666666667](../configurations/tau2-bench/qwen-audio-3.1-live.md#metric-47) | [71.33333333333333](../configurations/tau2-bench/moss-live.md#metric-47) | [47.33](../configurations/tau2-bench/seeduplex.md#metric-47) | [38.66666666666666](../configurations/tau2-bench/doubao-seed-realtime-1.0.md#metric-47) |
| 48 | Audio / Retail | Task Success Rate | 0–100 | Higher | Diagnostic | [66](../configurations/tau2-bench/qwen-audio-3.1-realtime-plus.md#metric-48) | [73.33333333333333](../configurations/tau2-bench/gpt-live-1.2-astra-high.md#metric-48) | [54](../configurations/tau2-bench/gpt-realtime-2.md#metric-48) | [63.32426303854874](../configurations/tau2-bench/gpt-live-astra-medium.md#metric-48) | [72](../configurations/tau2-bench/qwen-audio-3.1-realtime-flash.md#metric-48) | [66.66666666666667](../configurations/tau2-bench/gpt-live-1.md#metric-48) | [76](../configurations/tau2-bench/qwen-audio-3.1-live.md#metric-48) | [55.33333333333334](../configurations/tau2-bench/moss-live.md#metric-48) | [12](../configurations/tau2-bench/seeduplex.md#metric-48) | [8](../configurations/tau2-bench/doubao-seed-realtime-1.0.md#metric-48) |
| 49 | Audio / Telecom | Task Success Rate | 0–100 | Higher | Diagnostic | [91.33333333333333](../configurations/tau2-bench/qwen-audio-3.1-realtime-plus.md#metric-49) | [88.53061224489795](../configurations/tau2-bench/gpt-live-1.2-astra-high.md#metric-49) | [43.33333333333334](../configurations/tau2-bench/gpt-realtime-2.md#metric-49) | [87.33333333333333](../configurations/tau2-bench/gpt-live-astra-medium.md#metric-49) | [84.66666666666667](../configurations/tau2-bench/qwen-audio-3.1-realtime-flash.md#metric-49) | [90](../configurations/tau2-bench/gpt-live-1.md#metric-49) | [71.33333333333333](../configurations/tau2-bench/qwen-audio-3.1-live.md#metric-49) | [50](../configurations/tau2-bench/moss-live.md#metric-49) | [68.67](../configurations/tau2-bench/seeduplex.md#metric-49) | [60.66666666666667](../configurations/tau2-bench/doubao-seed-realtime-1.0.md#metric-49) |
| 50 | τ-Voice 2.0 · 3 domains × 3 trials | Passes | Count | Ref. | Diagnostic | [324](../configurations/tau2-bench/qwen-audio-3.1-realtime-plus.md#metric-50) | [362](../configurations/tau2-bench/gpt-live-1.2-astra-high.md#metric-50) | [248](../configurations/tau2-bench/gpt-realtime-2.md#metric-50) | [347](../configurations/tau2-bench/gpt-live-astra-medium.md#metric-50) | [316](../configurations/tau2-bench/qwen-audio-3.1-realtime-flash.md#metric-50) | [351](../configurations/tau2-bench/gpt-live-1.md#metric-50) | [348](../configurations/tau2-bench/qwen-audio-3.1-live.md#metric-50) | [265](../configurations/tau2-bench/moss-live.md#metric-50) | [192](../configurations/tau2-bench/seeduplex.md#metric-50) | [161](../configurations/tau2-bench/doubao-seed-realtime-1.0.md#metric-50) |


## Reproduction

Run `gigacompass inspect tau2-bench --task s2s` for the current data sources. Run `python3 scripts/build.py --check` to validate the archived scores offline. Current provider defaults cannot identify historical settings.
