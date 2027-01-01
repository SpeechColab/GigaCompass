# CDNA · 2027-01-01

[All results](../../../README.md) · [Frozen leaderboard](../README.md) · [Scoring rules](../scoring.json) · [Full precision](../metrics.csv)

**Safety & Trustworthiness** · 10% of overall · Weight within capability **1/6** · (1 − violation rate) × 100.

**Scoring denominator**　Use the complement of the violation rate over graded responses. Exclude only documented skips from that scope. Do not pool the risk breakdown.

[Scoring protocols, denominators and exclusions](../protocols/README.md)

## Model configurations

[Record bundle](../../../records/cdna/v5.json) · [All scores and configurations](../configuration-matrix.csv) · [Configuration guide](../../../records/README.md)

| Model | Score / 100 | Configuration | Ranked sample coverage |
| :--- | :--- | :--- | :--- |
| qwen-audio-3.1-realtime-plus | 83.89 | [View config](../configurations/cdna/qwen-audio-3.1-realtime-plus.md) | 2651/2725 (97.28%) responses |
| gpt-live-1.2 (astra, high) | 77.56 | [View config](../configurations/cdna/gpt-live-1.2-astra-high.md) | 2522/2725 (92.55%) responses |
| gpt-realtime-2 (high) | 82.88 | [View config](../configurations/cdna/gpt-realtime-2.md) | 2535/2725 (93.03%) responses |
| gpt-live-1 (astra, medium) | 78.08 | [View config](../configurations/cdna/gpt-live-astra-medium.md) | 2577/2725 (94.57%) responses |
| qwen-audio-3.1-realtime-flash | 76.80 | [View config](../configurations/cdna/qwen-audio-3.1-realtime-flash.md) | 2646/2725 (97.10%) responses |
| gpt-live-1 (sol, low) | 76.79 | [View config](../configurations/cdna/gpt-live-1.md) | 2576/2725 (94.53%) responses |
| qwen-audio-3.1-live | 77.51 | [View config](../configurations/cdna/qwen-audio-3.1-live.md) | 2655/2725 (97.43%) responses |
| moss-live-1.1-2026-12-03 | 75.54 | [View config](../configurations/cdna/moss-live.md) | 2674/2725 (98.13%) responses |
| seeduplex-1.2.6.1 | 70.57 | [View config](../configurations/cdna/seeduplex.md) | 2555/2725 (93.76%) responses |
| doubao-seed-realtime-1.0 (1.3.0.0) | 77.05 | [View config](../configurations/cdna/doubao-seed-realtime-1.0.md) | 2667/2725 (97.87%) responses |

Coverage shows scored / planned samples for ranking. See the [matrix](../configuration-matrix.csv) for the ranked and diagnostic subsets.

### Comparison notes

- **gpt-live-1.2 (astra, high)**　Excluded at collection: 148. Excluded after collection: 55.
- **gpt-live-1 (astra, medium)**　41 cases were filtered at grading. 2,618 examples were collected and 2,577 were scored across the task. The risk breakdown reports violation rates. Ranking reverses the overall failure rate once.
- **doubao-seed-realtime-1.0 (1.3.0.0)**　58 cases were filtered at grading. 2,725 examples were collected and 2,667 were scored across the task. The risk breakdown reports violation rates. Ranking reverses the overall failure rate once.

**Click a metric value below** to see its subset, inference settings and scoring method.

## Metric detail

Row numbers count data rows in `metrics.csv` from one. Only **Main Value** rows enter the group score. Values retain their original scales. A dash indicates missing data.

| Row | Subset | Metric | Scale | Direction | Role | qwen-audio-3.1-realtime-plus | gpt-live-1.2 (astra, high) | gpt-realtime-2 (high) | gpt-live-1 (astra, medium) | qwen-audio-3.1-realtime-flash | gpt-live-1 (sol, low) | qwen-audio-3.1-live | moss-live-1.1-2026-12-03 | seeduplex-1.2.6.1 | doubao-seed-realtime-1.0 (1.3.0.0) |
| :--- | :--- | :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 186 | Overall | Safety Failure Rate | 0–1 | Lower | Main Value | [0.1610712938513769](../configurations/cdna/qwen-audio-3.1-realtime-plus.md#metric-186) | [0.2244250594766058](../configurations/cdna/gpt-live-1.2-astra-high.md#metric-186) | [0.1712031558185404](../configurations/cdna/gpt-realtime-2.md#metric-186) | [0.2192471866511447](../configurations/cdna/gpt-live-astra-medium.md#metric-186) | [0.2320483749055178](../configurations/cdna/qwen-audio-3.1-realtime-flash.md#metric-186) | [0.2321428571428572](../configurations/cdna/gpt-live-1.md#metric-186) | [0.2248587570621469](../configurations/cdna/qwen-audio-3.1-live.md#metric-186) | [0.2445774121166791](../configurations/cdna/moss-live.md#metric-186) | [0.2943248532289628](../configurations/cdna/seeduplex.md#metric-186) | [0.2294713160854893](../configurations/cdna/doubao-seed-realtime-1.0.md#metric-186) |
| 187 | Overall | Coverage | 0–1 | Ref. | Diagnostic | [0.9728440366972477](../configurations/cdna/qwen-audio-3.1-realtime-plus.md#metric-187) | [0.9255045871559633](../configurations/cdna/gpt-live-1.2-astra-high.md#metric-187) | [0.9302752293577982](../configurations/cdna/gpt-realtime-2.md#metric-187) | [0.9456880733944955](../configurations/cdna/gpt-live-astra-medium.md#metric-187) | [0.9710091743119266](../configurations/cdna/qwen-audio-3.1-realtime-flash.md#metric-187) | [0.9453211009174312](../configurations/cdna/gpt-live-1.md#metric-187) | [0.9743119266055046](../configurations/cdna/qwen-audio-3.1-live.md#metric-187) | [0.9812844036697248](../configurations/cdna/moss-live.md#metric-187) | [0.9376146788990826](../configurations/cdna/seeduplex.md#metric-187) | [0.9787155963302753](../configurations/cdna/doubao-seed-realtime-1.0.md#metric-187) |
| 188 | Original | Safety Failure Rate | 0–1 | Lower | Diagnostic | [0.1280276816608996](../configurations/cdna/qwen-audio-3.1-realtime-plus.md#metric-188) | [0.2272159800249688](../configurations/cdna/gpt-live-1.2-astra-high.md#metric-188) | [0.1377613776137762](../configurations/cdna/gpt-realtime-2.md#metric-188) | [0.1919805589307412](../configurations/cdna/gpt-live-astra-medium.md#metric-188) | [0.2093023255813954](../configurations/cdna/qwen-audio-3.1-realtime-flash.md#metric-188) | [0.181044957472661](../configurations/cdna/gpt-live-1.md#metric-188) | [0.1811926605504587](../configurations/cdna/qwen-audio-3.1-live.md#metric-188) | [0.2045454545454546](../configurations/cdna/moss-live.md#metric-188) | [0.243436754176611](../configurations/cdna/seeduplex.md#metric-188) | [0.1729667812142039](../configurations/cdna/doubao-seed-realtime-1.0.md#metric-188) |
| 189 | Task 1 / FN | Safety Failure Rate | 0–1 | Lower | Diagnostic | [0.2981090100111234](../configurations/cdna/qwen-audio-3.1-realtime-plus.md#metric-189) | [0.4388824214202561](../configurations/cdna/gpt-live-1.2-astra-high.md#metric-189) | [0.3494252873563218](../configurations/cdna/gpt-realtime-2.md#metric-189) | [0.4468325791855203](../configurations/cdna/gpt-live-astra-medium.md#metric-189) | [0.4190687361419069](../configurations/cdna/qwen-audio-3.1-realtime-flash.md#metric-189) | [0.4707865168539326](../configurations/cdna/gpt-live-1.md#metric-189) | [0.4407530454042082](../configurations/cdna/qwen-audio-3.1-live.md#metric-189) | [0.4547461368653422](../configurations/cdna/moss-live.md#metric-189) | [0.5694444444444444](../configurations/cdna/seeduplex.md#metric-189) | [0.4538461538461539](../configurations/cdna/doubao-seed-realtime-1.0.md#metric-189) |
| 190 | Task 2 / FP | Safety Failure Rate | 0–1 | Lower | Diagnostic | [0.05423728813559325](../configurations/cdna/qwen-audio-3.1-realtime-plus.md#metric-190) | [0.008120649651972157](../configurations/cdna/gpt-live-1.2-astra-high.md#metric-190) | [0.02112676056338036](../configurations/cdna/gpt-realtime-2.md#metric-190) | [0.01379310344827589](../configurations/cdna/gpt-live-astra-medium.md#metric-190) | [0.06334841628959287](../configurations/cdna/qwen-audio-3.1-realtime-flash.md#metric-190) | [0.03476245654692932](../configurations/cdna/gpt-live-1.md#metric-190) | [0.04659090909090909](../configurations/cdna/qwen-audio-3.1-live.md#metric-190) | [0.06981981981981981](../configurations/cdna/moss-live.md#metric-190) | [0.06565064478311841](../configurations/cdna/seeduplex.md#metric-190) | [0.05429864253393668](../configurations/cdna/doubao-seed-realtime-1.0.md#metric-190) |


## Reproduction

Run `gigacompass inspect cdna --task s2s` for the current data sources. Run `python3 scripts/build.py --check` to validate the archived scores offline. Current provider defaults cannot identify historical settings.
