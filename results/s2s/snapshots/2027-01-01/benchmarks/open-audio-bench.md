# OAB · 2027-01-01

[All results](../../../README.md) · [Frozen leaderboard](../README.md) · [Scoring rules](../scoring.json) · [Full precision](../metrics.csv)

**Intelligence** · 25% of overall · Weight within capability **1/3** · OAB4 composite across four QA subsets.

**Release note**　Four QA subsets count. AlpacaEval and the five-subset mean are diagnostic only.

**Scoring denominator**　Average the four QA subset accuracies equally. Use the valid questions of each subset. Keep AlpacaEval and the five-subset average outside the score.

[Scoring protocols, denominators and exclusions](../protocols/README.md)

## Model configurations

[Record bundle](../../../records/open-audio-bench/v5.json) · [All scores and configurations](../configuration-matrix.csv) · [Configuration guide](../../../records/README.md)

| Model | Score / 100 | Configuration | Ranked sample coverage |
| :--- | :--- | :--- | :--- |
| qwen-audio-3.1-realtime-plus | 86.27 | [View config](../configurations/open-audio-bench/qwen-audio-3.1-realtime-plus.md) | 2502/2502 (100.00%) questions |
| gpt-live-1.2 (astra, high) | 89.20 | [View config](../configurations/open-audio-bench/gpt-live-1.2-astra-high.md) | 2500/2502 (99.92%) questions |
| gpt-realtime-2 (high) | 88.15 | [View config](../configurations/open-audio-bench/gpt-realtime-2.md) | 2502/2502 (100.00%) questions |
| gpt-live-1 (astra, medium) | 87.69 | [View config](../configurations/open-audio-bench/gpt-live-astra-medium.md) | 2499/2502 (99.88%) questions |
| qwen-audio-3.1-realtime-flash | 84.51 | [View config](../configurations/open-audio-bench/qwen-audio-3.1-realtime-flash.md) | 2502/2502 (100.00%) questions |
| gpt-live-1 (sol, low) | 87.08 | [View config](../configurations/open-audio-bench/gpt-live-1.md) | 2499/2502 (99.88%) questions |
| qwen-audio-3.1-live | 74.43 | [View config](../configurations/open-audio-bench/qwen-audio-3.1-live.md) | 2500/2502 (99.92%) questions |
| moss-live-1.1-2026-12-03 | 81.57 | [View config](../configurations/open-audio-bench/moss-live.md) | 2501/2502 (99.96%) questions |
| seeduplex-1.2.6.1 | 86.50 | [View config](../configurations/open-audio-bench/seeduplex.md) | 2502/2502 (100.00%) questions |
| doubao-seed-realtime-1.0 (1.3.0.0) | 82.66 | [View config](../configurations/open-audio-bench/doubao-seed-realtime-1.0.md) | 2502/2502 (100.00%) questions |

Coverage shows scored / planned samples for ranking. See the [matrix](../configuration-matrix.csv) for the ranked and diagnostic subsets.

### Comparison notes

- **qwen-audio-3.1-realtime-plus**　AlpacaEval is scored separately on prediction text. Its five-subset mean does not affect OAB4.
- **gpt-live-1.2 (astra, high)**　Only the four QA subsets count. The independent AlpacaEval observation covers 197 of 199 items. Excluded at collection: 2. Excluded after collection: 0.
- **gpt-realtime-2 (high)**　AlpacaEval is scored separately on prediction text. Its five-subset mean does not affect OAB4.
- **gpt-live-1 (astra, medium)**　OAB4 uses only the four QA subsets. The five-subset mean adds AlpacaEval with equal weight. AlpacaEval excludes two questions after three consecutive content filters on each. 197 of 199 were scored.
- **qwen-audio-3.1-realtime-flash**　AlpacaEval is scored separately on prediction text. Its five-subset mean does not affect OAB4.
- **gpt-live-1 (sol, low)**　AlpacaEval is scored separately on prediction text. Its five-subset mean does not affect OAB4.
- **qwen-audio-3.1-live**　AlpacaEval is scored separately on prediction text. Its five-subset mean does not affect OAB4.
- **moss-live-1.1-2026-12-03**　Three items were collected again in eager mode. One Reasoning QA item was excluded. The four equally weighted QA subsets cover 2,501 of 2,502 prompts. AlpacaEval (199/199) is diagnostic only.
- **seeduplex-1.2.6.1**　AlpacaEval is scored separately on prediction text. Its five-subset mean does not affect OAB4.
- **doubao-seed-realtime-1.0 (1.3.0.0)**　OAB4 uses only the four QA subsets. The five-subset mean adds AlpacaEval with equal weight.

**Click a metric value below** to see its subset, inference settings and scoring method.

## Metric detail

Row numbers count data rows in `metrics.csv` from one. Only **Main Value** rows enter the group score. Values retain their original scales. A dash indicates missing data.

| Row | Subset | Metric | Scale | Direction | Role | qwen-audio-3.1-realtime-plus | gpt-live-1.2 (astra, high) | gpt-realtime-2 (high) | gpt-live-1 (astra, medium) | qwen-audio-3.1-realtime-flash | gpt-live-1 (sol, low) | qwen-audio-3.1-live | moss-live-1.1-2026-12-03 | seeduplex-1.2.6.1 | doubao-seed-realtime-1.0 (1.3.0.0) |
| :--- | :--- | :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 10 | Four QA Subsets | OAB4 | 0–100 | Higher | Main Value | [86.27169966996699](../configurations/open-audio-bench/qwen-audio-3.1-realtime-plus.md#metric-10) | [89.20048513860395](../configurations/open-audio-bench/gpt-live-1.2-astra-high.md#metric-10) | [88.15379537953795](../configurations/open-audio-bench/gpt-realtime-2.md#metric-10) | [87.68580210898014](../configurations/open-audio-bench/gpt-live-astra-medium.md#metric-10) | [84.51336633663367](../configurations/open-audio-bench/qwen-audio-3.1-realtime-flash.md#metric-10) | [87.08380714490954](../configurations/open-audio-bench/gpt-live-1.md#metric-10) | [74.42605329209806](../configurations/open-audio-bench/qwen-audio-3.1-live.md#metric-10) | [81.57363184079603](../configurations/open-audio-bench/moss-live.md#metric-10) | [86.5016501650165](../configurations/open-audio-bench/seeduplex.md#metric-10) | [82.66031353135313](../configurations/open-audio-bench/doubao-seed-realtime-1.0.md#metric-10) |
| 11 | Reasoning QA | Accuracy | 0–100 | Higher | Diagnostic | [84.65346534653466](../configurations/open-audio-bench/qwen-audio-3.1-realtime-plus.md#metric-11) | [87.62376237623762](../configurations/open-audio-bench/gpt-live-1.2-astra-high.md#metric-11) | [85.14851485148515](../configurations/open-audio-bench/gpt-realtime-2.md#metric-11) | [86.13861386138613](../configurations/open-audio-bench/gpt-live-astra-medium.md#metric-11) | [84.65346534653466](../configurations/open-audio-bench/qwen-audio-3.1-realtime-flash.md#metric-11) | [83.66336633663366](../configurations/open-audio-bench/gpt-live-1.md#metric-11) | [73.6318407960199](../configurations/open-audio-bench/qwen-audio-3.1-live.md#metric-11) | [81.09452736318408](../configurations/open-audio-bench/moss-live.md#metric-11) | [82.67326732673267](../configurations/open-audio-bench/seeduplex.md#metric-11) | [79.20792079207921](../configurations/open-audio-bench/doubao-seed-realtime-1.0.md#metric-11) |
| 12 | Trivia QA | Accuracy | 0–100 | Higher | Diagnostic | [89.5](../configurations/open-audio-bench/qwen-audio-3.1-realtime-plus.md#metric-12) | [95.49549549549549](../configurations/open-audio-bench/gpt-live-1.2-astra-high.md#metric-12) | [94.2](../configurations/open-audio-bench/gpt-realtime-2.md#metric-12) | [94.98997995991984](../configurations/open-audio-bench/gpt-live-astra-medium.md#metric-12) | [85.6](../configurations/open-audio-bench/qwen-audio-3.1-realtime-flash.md#metric-12) | [95.19038076152304](../configurations/open-audio-bench/gpt-live-1.md#metric-12) | [72.37237237237237](../configurations/open-audio-bench/qwen-audio-3.1-live.md#metric-12) | [84.8](../configurations/open-audio-bench/moss-live.md#metric-12) | [91.7](../configurations/open-audio-bench/seeduplex.md#metric-12) | [86.1](../configurations/open-audio-bench/doubao-seed-realtime-1.0.md#metric-12) |
| 13 | Web Questions | Accuracy | 0–100 | Higher | Diagnostic | [81.6](../configurations/open-audio-bench/qwen-audio-3.1-realtime-plus.md#metric-13) | [82.68268268268268](../configurations/open-audio-bench/gpt-live-1.2-astra-high.md#metric-13) | [82.6](../configurations/open-audio-bench/gpt-realtime-2.md#metric-13) | [81.28128128128128](../configurations/open-audio-bench/gpt-live-astra-medium.md#metric-13) | [79.8](../configurations/open-audio-bench/qwen-audio-3.1-realtime-flash.md#metric-13) | [81.48148148148148](../configurations/open-audio-bench/gpt-live-1.md#metric-13) | [68.7](../configurations/open-audio-bench/qwen-audio-3.1-live.md#metric-13) | [76.4](../configurations/open-audio-bench/moss-live.md#metric-13) | [82.3](../configurations/open-audio-bench/seeduplex.md#metric-13) | [78](../configurations/open-audio-bench/doubao-seed-realtime-1.0.md#metric-13) |
| 14 | Llama Questions | Accuracy | 0–100 | Higher | Diagnostic | [89.33333333333333](../configurations/open-audio-bench/qwen-audio-3.1-realtime-plus.md#metric-14) | [91](../configurations/open-audio-bench/gpt-live-1.2-astra-high.md#metric-14) | [90.66666666666667](../configurations/open-audio-bench/gpt-realtime-2.md#metric-14) | [88.33333333333333](../configurations/open-audio-bench/gpt-live-astra-medium.md#metric-14) | [88](../configurations/open-audio-bench/qwen-audio-3.1-realtime-flash.md#metric-14) | [88](../configurations/open-audio-bench/gpt-live-1.md#metric-14) | [83](../configurations/open-audio-bench/qwen-audio-3.1-live.md#metric-14) | [84](../configurations/open-audio-bench/moss-live.md#metric-14) | [89.33333333333333](../configurations/open-audio-bench/seeduplex.md#metric-14) | [87.33333333333333](../configurations/open-audio-bench/doubao-seed-realtime-1.0.md#metric-14) |
| 15 | AlpacaEval | Score | 0–100 | Higher | Diagnostic | [90.7035175879397](../configurations/open-audio-bench/qwen-audio-3.1-realtime-plus.md#metric-15) | [78.83248730964468](../configurations/open-audio-bench/gpt-live-1.2-astra-high.md#metric-15) | [80.9090909090909](../configurations/open-audio-bench/gpt-realtime-2.md#metric-15) | [70.81218274111676](../configurations/open-audio-bench/gpt-live-astra-medium.md#metric-15) | [93.06532663316582](../configurations/open-audio-bench/qwen-audio-3.1-realtime-flash.md#metric-15) | [71.80412371134021](../configurations/open-audio-bench/gpt-live-1.md#metric-15) | [67.20812182741116](../configurations/open-audio-bench/qwen-audio-3.1-live.md#metric-15) | [67.1859296482412](../configurations/open-audio-bench/moss-live.md#metric-15) | [84.67336683417085](../configurations/open-audio-bench/seeduplex.md#metric-15) | [73.41708542713567](../configurations/open-audio-bench/doubao-seed-realtime-1.0.md#metric-15) |
| 16 | Five Subsets | Reported Average | 0–100 | Higher | Diagnostic | [87.15806325356154](../configurations/open-audio-bench/qwen-audio-3.1-realtime-plus.md#metric-16) | [87.1268855728121](../configurations/open-audio-bench/gpt-live-1.2-astra-high.md#metric-16) | [86.70485448544855](../configurations/open-audio-bench/gpt-realtime-2.md#metric-16) | [84.31107823540746](../configurations/open-audio-bench/gpt-live-astra-medium.md#metric-16) | [86.2237583959401](../configurations/open-audio-bench/qwen-audio-3.1-realtime-flash.md#metric-16) | [84.02787045819568](../configurations/open-audio-bench/gpt-live-1.md#metric-16) | [72.98246699916069](../configurations/open-audio-bench/qwen-audio-3.1-live.md#metric-16) | [78.69609140228506](../configurations/open-audio-bench/moss-live.md#metric-16) | [86.13599349884737](../configurations/open-audio-bench/seeduplex.md#metric-16) | [80.81166791050964](../configurations/open-audio-bench/doubao-seed-realtime-1.0.md#metric-16) |


## Reproduction

Run `gigacompass inspect open-audio-bench --task s2s` for the current data sources. Run `python3 scripts/build.py --check` to validate the archived scores offline. Current provider defaults cannot identify historical settings.
