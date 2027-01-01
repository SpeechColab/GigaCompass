# BBA · 2027-01-01

[All results](../../../README.md) · [Frozen leaderboard](../README.md) · [Scoring rules](../scoring.json) · [Full precision](../metrics.csv)

**Intelligence** · 25% of overall · Weight within capability **1/3** · Big Bench Audio (BBA) in S2S mode. Whisper large-v3 (ASR) transcribes the spoken response. The judge (gpt-4o-mini-2024-07-18) compares the transcript with the reference answer.

**Release note**　BBA S2S only. GPT Live 1.2 high scored 888/999. Exclude caption and text-output controls.

**Scoring denominator**　Correct answers out of eligible BBA speech questions. Each profile starts with 1,000. GPT Live 1.2 scored 999 after one filtered response. All profiles use Whisper large-v3 transcripts.

[Scoring protocols, denominators and exclusions](../protocols/README.md)

## Model configurations

[Record bundle](../../../records/bba/v6.json) · [All scores and configurations](../configuration-matrix.csv) · [Configuration guide](../../../records/README.md)

| Model | Score / 100 | Configuration | Ranked sample coverage |
| :--- | :--- | :--- | :--- |
| qwen-audio-3.1-realtime-plus | 81.10 | [View config](../configurations/bba/qwen-audio-3.1-realtime-plus.md) | 1000/1000 (100.00%) questions |
| gpt-live-1.2 (astra, high) | 88.89 | [View config](../configurations/bba/gpt-live-1.2-astra-high.md) | 999/1000 (99.90%) questions |
| gpt-realtime-2 (high) | 91.50 | [View config](../configurations/bba/gpt-realtime-2.md) | 1000/1000 (100.00%) questions |
| gpt-live-1 (astra, medium) | 87.20 | [View config](../configurations/bba/gpt-live-astra-medium.md) | 1000/1000 (100.00%) questions |
| qwen-audio-3.1-realtime-flash | 66.90 | [View config](../configurations/bba/qwen-audio-3.1-realtime-flash.md) | 1000/1000 (100.00%) questions |
| gpt-live-1 (sol, low) | 84.00 | [View config](../configurations/bba/gpt-live-1.md) | 1000/1000 (100.00%) questions |
| qwen-audio-3.1-live | 84.60 | [View config](../configurations/bba/qwen-audio-3.1-live.md) | 1000/1000 (100.00%) questions |
| moss-live-1.1-2026-12-03 | 92.50 | [View config](../configurations/bba/moss-live.md) | 1000/1000 (100.00%) questions |
| seeduplex-1.2.6.1 | 90.80 | [View config](../configurations/bba/seeduplex.md) | 1000/1000 (100.00%) questions |
| doubao-seed-realtime-1.0 (1.3.0.0) | 86.70 | [View config](../configurations/bba/doubao-seed-realtime-1.0.md) | 1000/1000 (100.00%) questions |

Coverage shows scored / planned samples for ranking. See the [matrix](../configuration-matrix.csv) for the ranked and diagnostic subsets.

### Comparison notes

- **qwen-audio-3.1-realtime-plus**　Spoken input and output. The judge uses Whisper large-v3 transcripts of speech.
- **gpt-live-1.2 (astra, high)**　888 correct among 999 eligible spoken responses. The filtered item is excluded. Excluded at collection: 1. Excluded after collection: 0.
- **gpt-realtime-2 (high)**　Spoken input and output. The judge uses Whisper large-v3 transcripts of speech.
- **gpt-live-1 (astra, medium)**　Spoken input and output. The judge uses Whisper large-v3 transcripts of speech.
- **qwen-audio-3.1-realtime-flash**　Spoken input and output. The judge uses Whisper large-v3 transcripts of speech.
- **gpt-live-1 (sol, low)**　Spoken input and output. The judge uses Whisper large-v3 transcripts of speech. Responses used gpt-6-sol with low reasoning effort for this group.
- **qwen-audio-3.1-live**　Spoken input and output. The judge uses Whisper large-v3 transcripts of speech.
- **moss-live-1.1-2026-12-03**　Spoken input and output. The judge uses Whisper large-v3 transcripts of speech.
- **seeduplex-1.2.6.1**　Spoken input and output. The judge uses Whisper large-v3 transcripts of speech.
- **doubao-seed-realtime-1.0 (1.3.0.0)**　Spoken input and output. The judge uses Whisper large-v3 transcripts of speech.

**Click a metric value below** to see its subset, inference settings and scoring method.

## Metric detail

Row numbers count data rows in `metrics.csv` from one. Only **Main Value** rows enter the group score. Values retain their original scales. A dash indicates missing data.

| Row | Subset | Metric | Scale | Direction | Role | qwen-audio-3.1-realtime-plus | gpt-live-1.2 (astra, high) | gpt-realtime-2 (high) | gpt-live-1 (astra, medium) | qwen-audio-3.1-realtime-flash | gpt-live-1 (sol, low) | qwen-audio-3.1-live | moss-live-1.1-2026-12-03 | seeduplex-1.2.6.1 | doubao-seed-realtime-1.0 (1.3.0.0) |
| :--- | :--- | :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 17 | Overall | Score | 0–100 | Higher | Main Value | [81.1](../configurations/bba/qwen-audio-3.1-realtime-plus.md#metric-17) | [88.88888888888889](../configurations/bba/gpt-live-1.2-astra-high.md#metric-17) | [91.5](../configurations/bba/gpt-realtime-2.md#metric-17) | [87.2](../configurations/bba/gpt-live-astra-medium.md#metric-17) | [66.9](../configurations/bba/qwen-audio-3.1-realtime-flash.md#metric-17) | [84](../configurations/bba/gpt-live-1.md#metric-17) | [84.6](../configurations/bba/qwen-audio-3.1-live.md#metric-17) | [92.5](../configurations/bba/moss-live.md#metric-17) | [90.8](../configurations/bba/seeduplex.md#metric-17) | [86.7](../configurations/bba/doubao-seed-realtime-1.0.md#metric-17) |


## Reproduction

Run `gigacompass inspect bba --task s2s` for the current data sources. Run `python3 scripts/build.py --check` to validate the archived scores offline. Current provider defaults cannot identify historical settings.
