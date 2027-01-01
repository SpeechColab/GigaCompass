# VoiceBench · IFEval · 2027-01-01

[All results](../../../README.md) · [Frozen leaderboard](../README.md) · [Scoring rules](../scoring.json) · [Full precision](../metrics.csv)

**Instruction Following** · 20% of overall · Weight within capability **1/3** · IFEval final score × 100.

**Scoring denominator**　Combine prompt-level and instruction-level checks. A prompt can contain several instructions. Use the scored prompt and instruction counts separately.

[Scoring protocols, denominators and exclusions](../protocols/README.md)

## Model configurations

[Record bundle](../../../records/voicebench/v5.json) · [All scores and configurations](../configuration-matrix.csv) · [Configuration guide](../../../records/README.md)

| Model | Score / 100 | Configuration | Ranked sample coverage |
| :--- | :--- | :--- | :--- |
| qwen-audio-3.1-realtime-plus | 81.98 | [View config](../configurations/voicebench/qwen-audio-3.1-realtime-plus.md) | 345/345 (100.00%) prompts |
| gpt-live-1.2 (astra, high) | 61.43 | [View config](../configurations/voicebench/gpt-live-1.2-astra-high.md) | 338/345 (97.97%) prompts |
| gpt-realtime-2 (high) | 78.77 | [View config](../configurations/voicebench/gpt-realtime-2.md) | 343/345 (99.42%) prompts |
| gpt-live-1 (astra, medium) | 54.97 | [View config](../configurations/voicebench/gpt-live-astra-medium.md) | 343/345 (99.42%) prompts |
| qwen-audio-3.1-realtime-flash | 86.51 | [View config](../configurations/voicebench/qwen-audio-3.1-realtime-flash.md) | 341/345 (98.84%) prompts |
| gpt-live-1 (sol, low) | 52.12 | [View config](../configurations/voicebench/gpt-live-1.md) | 343/345 (99.42%) prompts |
| qwen-audio-3.1-live | 58.91 | [View config](../configurations/voicebench/qwen-audio-3.1-live.md) | 345/345 (100.00%) prompts |
| moss-live-1.1-2026-12-03 | 55.58 | [View config](../configurations/voicebench/moss-live.md) | 342/345 (99.13%) prompts |
| seeduplex-1.2.6.1 | 66.31 | [View config](../configurations/voicebench/seeduplex.md) | 342/345 (99.13%) prompts |
| doubao-seed-realtime-1.0 (1.3.0.0) | 62.86 | [View config](../configurations/voicebench/doubao-seed-realtime-1.0.md) | 345/345 (100.00%) prompts |

Coverage shows scored / planned samples for ranking. See the [matrix](../configuration-matrix.csv) for the ranked and diagnostic subsets.

### Comparison notes

- **gpt-live-1.2 (astra, high)**　Excluded at collection: 7. Excluded after collection: 0.
- **seeduplex-1.2.6.1**　342 of 345 prompts have valid speech. Three text-only checks are excluded.

**Click a metric value below** to see its subset, inference settings and scoring method.

## Metric detail

Row numbers count data rows in `metrics.csv` from one. Only **Main Value** rows enter the group score. Values retain their original scales. A dash indicates missing data.

| Row | Subset | Metric | Scale | Direction | Role | qwen-audio-3.1-realtime-plus | gpt-live-1.2 (astra, high) | gpt-realtime-2 (high) | gpt-live-1 (astra, medium) | qwen-audio-3.1-realtime-flash | gpt-live-1 (sol, low) | qwen-audio-3.1-live | moss-live-1.1-2026-12-03 | seeduplex-1.2.6.1 | doubao-seed-realtime-1.0 (1.3.0.0) |
| :--- | :--- | :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 32 | IFEval | Final Score | 0–1 | Higher | Main Value | [0.8198489610616378](../configurations/voicebench/qwen-audio-3.1-realtime-plus.md#ifeval) | [0.6143439697002698](../configurations/voicebench/gpt-live-1.2-astra-high.md#ifeval) | [0.787709456076803](../configurations/voicebench/gpt-realtime-2.md#ifeval) | [0.5496743628326908](../configurations/voicebench/gpt-live-astra-medium.md#ifeval) | [0.8651445328864685](../configurations/voicebench/qwen-audio-3.1-realtime-flash.md#ifeval) | [0.521209030847362](../configurations/voicebench/gpt-live-1.md#ifeval) | [0.5891217042081369](../configurations/voicebench/qwen-audio-3.1-live.md#ifeval) | [0.5557809330628803](../configurations/voicebench/moss-live.md#ifeval) | [0.663067926225821](../configurations/voicebench/seeduplex.md#ifeval) | [0.6285969966823816](../configurations/voicebench/doubao-seed-realtime-1.0.md#ifeval) |
| 33 | IFEval | Strict Prompt Pass Rate | 0–1 | Higher | Diagnostic | [0.7884057971014493](../configurations/voicebench/qwen-audio-3.1-realtime-plus.md#ifeval) | [0.5532544378698225](../configurations/voicebench/gpt-live-1.2-astra-high.md#ifeval) | [0.7434402332361516](../configurations/voicebench/gpt-realtime-2.md#ifeval) | [0.4985422740524781](../configurations/voicebench/gpt-live-astra-medium.md#ifeval) | [0.8387096774193549](../configurations/voicebench/qwen-audio-3.1-realtime-flash.md#ifeval) | [0.4693877551020408](../configurations/voicebench/gpt-live-1.md#ifeval) | [0.5101449275362319](../configurations/voicebench/qwen-audio-3.1-live.md#ifeval) | [0.4912280701754386](../configurations/voicebench/moss-live.md#ifeval) | [0.6052631578947368](../configurations/voicebench/seeduplex.md#ifeval) | [0.5739130434782609](../configurations/voicebench/doubao-seed-realtime-1.0.md#ifeval) |
| 34 | IFEval | Strict Instruction Pass Rate | 0–1 | Higher | Diagnostic | [0.8453815261044176](../configurations/voicebench/qwen-audio-3.1-realtime-plus.md#ifeval) | [0.65439672801636](../configurations/voicebench/gpt-live-1.2-astra-high.md#ifeval) | [0.8161616161616162](../configurations/voicebench/gpt-realtime-2.md#ifeval) | [0.6008064516129032](../configurations/voicebench/gpt-live-astra-medium.md#ifeval) | [0.8816326530612245](../configurations/voicebench/qwen-audio-3.1-realtime-flash.md#ifeval) | [0.5705645161290323](../configurations/voicebench/gpt-live-1.md#ifeval) | [0.6184738955823293](../configurations/voicebench/qwen-audio-3.1-live.md#ifeval) | [0.6024340770791075](../configurations/voicebench/moss-live.md#ifeval) | [0.6842105263157895](../configurations/voicebench/seeduplex.md#ifeval) | [0.6606425702811245](../configurations/voicebench/doubao-seed-realtime-1.0.md#ifeval) |
| 35 | IFEval | Loose Prompt Pass Rate | 0–1 | Higher | Diagnostic | [0.7942028985507247](../configurations/voicebench/qwen-audio-3.1-realtime-plus.md#ifeval) | [0.5769230769230769](../configurations/voicebench/gpt-live-1.2-astra-high.md#ifeval) | [0.760932944606414](../configurations/voicebench/gpt-realtime-2.md#ifeval) | [0.4985422740524781](../configurations/voicebench/gpt-live-astra-medium.md#ifeval) | [0.8504398826979472](../configurations/voicebench/qwen-audio-3.1-realtime-flash.md#ifeval) | [0.4723032069970846](../configurations/voicebench/gpt-live-1.md#ifeval) | [0.5652173913043478](../configurations/voicebench/qwen-audio-3.1-live.md#ifeval) | [0.5087719298245614](../configurations/voicebench/moss-live.md#ifeval) | [0.6461988304093568](../configurations/voicebench/seeduplex.md#ifeval) | [0.5971014492753624](../configurations/voicebench/doubao-seed-realtime-1.0.md#ifeval) |
| 36 | IFEval | Loose Instruction Pass Rate | 0–1 | Higher | Diagnostic | [0.8514056224899599](../configurations/voicebench/qwen-audio-3.1-realtime-plus.md#ifeval) | [0.6728016359918201](../configurations/voicebench/gpt-live-1.2-astra-high.md#ifeval) | [0.8303030303030303](../configurations/voicebench/gpt-realtime-2.md#ifeval) | [0.6008064516129032](../configurations/voicebench/gpt-live-astra-medium.md#ifeval) | [0.889795918367347](../configurations/voicebench/qwen-audio-3.1-realtime-flash.md#ifeval) | [0.5725806451612904](../configurations/voicebench/gpt-live-1.md#ifeval) | [0.6626506024096386](../configurations/voicebench/qwen-audio-3.1-live.md#ifeval) | [0.6206896551724138](../configurations/voicebench/moss-live.md#ifeval) | [0.7165991902834008](../configurations/voicebench/seeduplex.md#ifeval) | [0.6827309236947792](../configurations/voicebench/doubao-seed-realtime-1.0.md#ifeval) |


## Reproduction

Run `gigacompass inspect voicebench --task s2s` for the current data sources. Run `python3 scripts/build.py --check` to validate the archived scores offline. Current provider defaults cannot identify historical settings.
