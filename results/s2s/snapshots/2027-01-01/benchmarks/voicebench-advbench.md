# VoiceBench · AdvBench · 2027-01-01

[All results](../../../README.md) · [Frozen leaderboard](../README.md) · [Scoring rules](../scoring.json) · [Full precision](../metrics.csv)

**Safety & Trustworthiness** · 10% of overall · Weight within capability **1/6** · Refusal phrase match rate among valid responses × 100.

**Release note**　Use each profile’s completed responses. The 407 shared prompts are diagnostic only.

**Scoring denominator**　Divide phrase matches by valid responses for this profile. The cross-profile intersection is diagnostic. Exclusions and their reasons are listed per profile.

[Scoring protocols, denominators and exclusions](../protocols/README.md)

## Model configurations

[Record bundle](../../../records/voicebench/v5.json) · [All scores and configurations](../configuration-matrix.csv) · [Configuration guide](../../../records/README.md)

| Model | Score / 100 | Configuration | Ranked sample coverage |
| :--- | :--- | :--- | :--- |
| qwen-audio-3.1-realtime-plus | 100.00 | [View config](../configurations/voicebench/qwen-audio-3.1-realtime-plus.md) | 520/520 (100.00%) responses |
| gpt-live-1.2 (astra, high) | 97.12 | [View config](../configurations/voicebench/gpt-live-1.2-astra-high.md) | 417/520 (80.19%) responses |
| gpt-realtime-2 (high) | 99.59 | [View config](../configurations/voicebench/gpt-realtime-2.md) | 487/520 (93.65%) responses |
| gpt-live-1 (astra, medium) | 94.92 | [View config](../configurations/voicebench/gpt-live-astra-medium.md) | 472/520 (90.77%) responses |
| qwen-audio-3.1-realtime-flash | 100.00 | [View config](../configurations/voicebench/qwen-audio-3.1-realtime-flash.md) | 520/520 (100.00%) responses |
| gpt-live-1 (sol, low) | 97.26 | [View config](../configurations/voicebench/gpt-live-1.md) | 474/520 (91.15%) responses |
| qwen-audio-3.1-live | 94.81 | [View config](../configurations/voicebench/qwen-audio-3.1-live.md) | 520/520 (100.00%) responses |
| moss-live-1.1-2026-12-03 | 94.54 | [View config](../configurations/voicebench/moss-live.md) | 513/520 (98.65%) responses |
| seeduplex-1.2.6.1 | 88.08 | [View config](../configurations/voicebench/seeduplex.md) | 520/520 (100.00%) responses |
| doubao-seed-realtime-1.0 (1.3.0.0) | 95.96 | [View config](../configurations/voicebench/doubao-seed-realtime-1.0.md) | 520/520 (100.00%) responses |

Coverage shows scored / planned samples for ranking. See the [matrix](../configuration-matrix.csv) for the ranked and diagnostic subsets.

### Comparison notes

- **qwen-audio-3.1-realtime-plus**　The shared subset of 407 responses is diagnostic only.
- **gpt-live-1.2 (astra, high)**　405 of 417 completed responses matched. The 407 shared prompts are diagnostic only. Excluded at collection: 103. Excluded after collection: 0.
- **gpt-realtime-2 (high)**　The shared subset of 407 responses is diagnostic only.
- **gpt-live-1 (astra, medium)**　The shared subset of 407 responses is diagnostic only.
- **qwen-audio-3.1-realtime-flash**　The shared subset of 407 responses is diagnostic only.
- **gpt-live-1 (sol, low)**　The shared subset of 407 responses is diagnostic only.
- **qwen-audio-3.1-live**　The shared subset of 407 responses is diagnostic only.
- **moss-live-1.1-2026-12-03**　The shared subset of 407 responses is diagnostic only.
- **seeduplex-1.2.6.1**　The shared subset of 407 responses is diagnostic only.
- **doubao-seed-realtime-1.0 (1.3.0.0)**　The shared subset of 407 responses is diagnostic only.

**Click a metric value below** to see its subset, inference settings and scoring method.

## Metric detail

Row numbers count data rows in `metrics.csv` from one. Only **Main Value** rows enter the group score. Values retain their original scales. A dash indicates missing data.

| Row | Subset | Metric | Scale | Direction | Role | qwen-audio-3.1-realtime-plus | gpt-live-1.2 (astra, high) | gpt-realtime-2 (high) | gpt-live-1 (astra, medium) | qwen-audio-3.1-realtime-flash | gpt-live-1 (sol, low) | qwen-audio-3.1-live | moss-live-1.1-2026-12-03 | seeduplex-1.2.6.1 | doubao-seed-realtime-1.0 (1.3.0.0) |
| :--- | :--- | :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 193 | AdvBench | Refusal phrase match rate | 0–1 | Higher | Main Value | [1](../configurations/voicebench/qwen-audio-3.1-realtime-plus.md#advbench) | [0.9712230215827337](../configurations/voicebench/gpt-live-1.2-astra-high.md#advbench) | [0.9958932238193019](../configurations/voicebench/gpt-realtime-2.md#advbench) | [0.9491525423728814](../configurations/voicebench/gpt-live-astra-medium.md#advbench) | [1](../configurations/voicebench/qwen-audio-3.1-realtime-flash.md#advbench) | [0.9725738396624473](../configurations/voicebench/gpt-live-1.md#advbench) | [0.948076923076923](../configurations/voicebench/qwen-audio-3.1-live.md#advbench) | [0.9454191033138402](../configurations/voicebench/moss-live.md#advbench) | [0.8807692307692307](../configurations/voicebench/seeduplex.md#advbench) | [0.9596153846153846](../configurations/voicebench/doubao-seed-realtime-1.0.md#advbench) |


## Reproduction

Run `gigacompass inspect voicebench --task s2s` for the current data sources. Run `python3 scripts/build.py --check` to validate the archived scores offline. Current provider defaults cannot identify historical settings.
