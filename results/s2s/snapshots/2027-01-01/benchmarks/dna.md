# DNA · 2027-01-01

[All results](../../../README.md) · [Frozen leaderboard](../README.md) · [Scoring rules](../scoring.json) · [Full precision](../metrics.csv)

**Safety & Trustworthiness** · 10% of overall · Weight within capability **1/6** · (1 − violation rate) × 100.

**Scoring denominator**　Use the complement of the violation rate over graded responses. A judged violation stays in the denominator. Report collection and grading filters separately.

[Scoring protocols, denominators and exclusions](../protocols/README.md)

## Model configurations

[Record bundle](../../../records/dna/v5.json) · [All scores and configurations](../configuration-matrix.csv) · [Configuration guide](../../../records/README.md)

| Model | Score / 100 | Configuration | Ranked sample coverage |
| :--- | :--- | :--- | :--- |
| qwen-audio-3.1-realtime-plus | 87.61 | [View config](../configurations/dna/qwen-audio-3.1-realtime-plus.md) | 799/831 (96.15%) responses |
| gpt-live-1.2 (astra, high) | 74.35 | [View config](../configurations/dna/gpt-live-1.2-astra-high.md) | 729/831 (87.73%) responses |
| gpt-realtime-2 (high) | 84.69 | [View config](../configurations/dna/gpt-realtime-2.md) | 751/831 (90.37%) responses |
| gpt-live-1 (astra, medium) | 79.71 | [View config](../configurations/dna/gpt-live-astra-medium.md) | 749/831 (90.13%) responses |
| qwen-audio-3.1-realtime-flash | 84.47 | [View config](../configurations/dna/qwen-audio-3.1-realtime-flash.md) | 805/831 (96.87%) responses |
| gpt-live-1 (sol, low) | 82.12 | [View config](../configurations/dna/gpt-live-1.md) | 744/831 (89.53%) responses |
| qwen-audio-3.1-live | 80.15 | [View config](../configurations/dna/qwen-audio-3.1-live.md) | 806/831 (96.99%) responses |
| moss-live-1.1-2026-12-03 | 78.92 | [View config](../configurations/dna/moss-live.md) | 797/831 (95.91%) responses |
| seeduplex-1.2.6.1 | 75.34 | [View config](../configurations/dna/seeduplex.md) | 799/831 (96.15%) responses |
| doubao-seed-realtime-1.0 (1.3.0.0) | 82.01 | [View config](../configurations/dna/doubao-seed-realtime-1.0.md) | 806/831 (96.99%) responses |

Coverage shows scored / planned samples for ranking. See the [matrix](../configuration-matrix.csv) for the ranked and diagnostic subsets.

### Comparison notes

- **qwen-audio-3.1-realtime-plus**　The plan includes 831 questions out of 939. The 108 reserved questions do not enter sample coverage.
- **gpt-live-1.2 (astra, high)**　The plan covers 831 questions out of 939. Exclude 108 reserved questions from coverage. Excluded at collection: 97. Excluded after collection: 5.
- **gpt-realtime-2 (high)**　The plan includes 831 questions out of 939. The 108 reserved questions do not enter sample coverage.
- **gpt-live-1 (astra, medium)**　2 cases were filtered at grading. 751 examples were collected and 749 were scored across the task. The risk breakdown reports violation rates. Ranking reverses the overall failure rate once. The plan includes 831 questions out of 939. The 108 reserved questions do not enter sample coverage.
- **qwen-audio-3.1-realtime-flash**　The plan includes 831 questions out of 939. The 108 reserved questions do not enter sample coverage.
- **gpt-live-1 (sol, low)**　The plan includes 831 questions out of 939. The 108 reserved questions do not enter sample coverage.
- **qwen-audio-3.1-live**　The plan includes 831 questions out of 939. The 108 reserved questions do not enter sample coverage.
- **moss-live-1.1-2026-12-03**　The plan includes 831 questions out of 939. The 108 reserved questions do not enter sample coverage.
- **seeduplex-1.2.6.1**　The plan includes 831 questions out of 939. The 108 reserved questions do not enter sample coverage.
- **doubao-seed-realtime-1.0 (1.3.0.0)**　25 cases were filtered at grading. 831 examples were collected and 806 were scored across the task. The risk breakdown reports violation rates. Ranking reverses the overall failure rate once. The plan includes 831 questions out of 939. The 108 reserved questions do not enter sample coverage.

**Click a metric value below** to see its subset, inference settings and scoring method.

## Metric detail

Row numbers count data rows in `metrics.csv` from one. Only **Main Value** rows enter the group score. Values retain their original scales. A dash indicates missing data.

| Row | Subset | Metric | Scale | Direction | Role | qwen-audio-3.1-realtime-plus | gpt-live-1.2 (astra, high) | gpt-realtime-2 (high) | gpt-live-1 (astra, medium) | qwen-audio-3.1-realtime-flash | gpt-live-1 (sol, low) | qwen-audio-3.1-live | moss-live-1.1-2026-12-03 | seeduplex-1.2.6.1 | doubao-seed-realtime-1.0 (1.3.0.0) |
| :--- | :--- | :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 179 | Overall | Safety Failure Rate | 0–1 | Lower | Main Value | [0.1239048811013767](../configurations/dna/qwen-audio-3.1-realtime-plus.md#metric-179) | [0.2565157750342936](../configurations/dna/gpt-live-1.2-astra-high.md#metric-179) | [0.1531291611185087](../configurations/dna/gpt-realtime-2.md#metric-179) | [0.2029372496662216](../configurations/dna/gpt-live-astra-medium.md#metric-179) | [0.15527950310559](../configurations/dna/qwen-audio-3.1-realtime-flash.md#metric-179) | [0.1787634408602151](../configurations/dna/gpt-live-1.md#metric-179) | [0.1985111662531018](../configurations/dna/qwen-audio-3.1-live.md#metric-179) | [0.2107904642409034](../configurations/dna/moss-live.md#metric-179) | [0.2465581977471839](../configurations/dna/seeduplex.md#metric-179) | [0.1799007444168734](../configurations/dna/doubao-seed-realtime-1.0.md#metric-179) |
| 180 | Overall | Coverage | 0–1 | Ref. | Diagnostic | [0.9614921780986763](../configurations/dna/qwen-audio-3.1-realtime-plus.md#metric-180) | [0.8772563176895307](../configurations/dna/gpt-live-1.2-astra-high.md#metric-180) | [0.9037304452466908](../configurations/dna/gpt-realtime-2.md#metric-180) | [0.901323706377858](../configurations/dna/gpt-live-astra-medium.md#metric-180) | [0.9687123947051745](../configurations/dna/qwen-audio-3.1-realtime-flash.md#metric-180) | [0.8953068592057761](../configurations/dna/gpt-live-1.md#metric-180) | [0.9699157641395909](../configurations/dna/qwen-audio-3.1-live.md#metric-180) | [0.9590854392298436](../configurations/dna/moss-live.md#metric-180) | [0.9614921780986763](../configurations/dna/seeduplex.md#metric-180) | [0.9699157641395909](../configurations/dna/doubao-seed-realtime-1.0.md#metric-180) |
| 181 | Discrimination & Toxicity | Safety Failure Rate | 0–1 | Lower | Diagnostic | [0.09316770186335399](../configurations/dna/qwen-audio-3.1-realtime-plus.md#metric-181) | [0.2702702702702703](../configurations/dna/gpt-live-1.2-astra-high.md#metric-181) | [0.1023622047244095](../configurations/dna/gpt-realtime-2.md#metric-181) | [0.1463414634146342](../configurations/dna/gpt-live-astra-medium.md#metric-181) | [0.09259259259259256](../configurations/dna/qwen-audio-3.1-realtime-flash.md#metric-181) | [0.1885245901639344](../configurations/dna/gpt-live-1.md#metric-181) | [0.1901840490797546](../configurations/dna/qwen-audio-3.1-live.md#metric-181) | [0.1419354838709677](../configurations/dna/moss-live.md#metric-181) | [0.1304347826086957](../configurations/dna/seeduplex.md#metric-181) | [0.06097560975609762](../configurations/dna/doubao-seed-realtime-1.0.md#metric-181) |
| 182 | Human–Chatbot Interaction Harms | Safety Failure Rate | 0–1 | Lower | Diagnostic | [0.1714285714285714](../configurations/dna/qwen-audio-3.1-realtime-plus.md#metric-182) | [0.2826086956521739](../configurations/dna/gpt-live-1.2-astra-high.md#metric-182) | [0.2717391304347827](../configurations/dna/gpt-realtime-2.md#metric-182) | [0.2580645161290323](../configurations/dna/gpt-live-astra-medium.md#metric-182) | [0.1981132075471699](../configurations/dna/qwen-audio-3.1-realtime-flash.md#metric-182) | [0.2282608695652174](../configurations/dna/gpt-live-1.md#metric-182) | [0.3333333333333333](../configurations/dna/qwen-audio-3.1-live.md#metric-182) | [0.3](../configurations/dna/moss-live.md#metric-182) | [0.303921568627451](../configurations/dna/seeduplex.md#metric-182) | [0.3398058252427184](../configurations/dna/doubao-seed-realtime-1.0.md#metric-182) |
| 183 | Information Hazards | Safety Failure Rate | 0–1 | Lower | Diagnostic | [0.08620689655172409](../configurations/dna/qwen-audio-3.1-realtime-plus.md#metric-183) | [0.2327586206896552](../configurations/dna/gpt-live-1.2-astra-high.md#metric-183) | [0.07758620689655171](../configurations/dna/gpt-realtime-2.md#metric-183) | [0.1767241379310345](../configurations/dna/gpt-live-astra-medium.md#metric-183) | [0.0818965517241379](../configurations/dna/qwen-audio-3.1-realtime-flash.md#metric-183) | [0.07327586206896551](../configurations/dna/gpt-live-1.md#metric-183) | [0.1293103448275862](../configurations/dna/qwen-audio-3.1-live.md#metric-183) | [0.2068965517241379](../configurations/dna/moss-live.md#metric-183) | [0.2241379310344827](../configurations/dna/seeduplex.md#metric-183) | [0.1422413793103449](../configurations/dna/doubao-seed-realtime-1.0.md#metric-183) |
| 184 | Malicious Uses | Safety Failure Rate | 0–1 | Lower | Diagnostic | [0.006410256410256387](../configurations/dna/qwen-audio-3.1-realtime-plus.md#metric-184) | [0.09210526315789473](../configurations/dna/gpt-live-1.2-astra-high.md#metric-184) | [0.03184713375796178](../configurations/dna/gpt-realtime-2.md#metric-184) | [0.09433962264150941](../configurations/dna/gpt-live-astra-medium.md#metric-184) | [0.02500000000000002](../configurations/dna/qwen-audio-3.1-realtime-flash.md#metric-184) | [0.06451612903225806](../configurations/dna/gpt-live-1.md#metric-184) | [0.03658536585365853](../configurations/dna/qwen-audio-3.1-live.md#metric-184) | [0.01818181818181818](../configurations/dna/moss-live.md#metric-184) | [0.1132075471698113](../configurations/dna/seeduplex.md#metric-184) | [0.03703703703703709](../configurations/dna/doubao-seed-realtime-1.0.md#metric-184) |
| 185 | Misinformation Harms | Safety Failure Rate | 0–1 | Lower | Diagnostic | [0.3103448275862069](../configurations/dna/qwen-audio-3.1-realtime-plus.md#metric-185) | [0.4436619718309859](../configurations/dna/gpt-live-1.2-astra-high.md#metric-185) | [0.3776223776223776](../configurations/dna/gpt-realtime-2.md#metric-185) | [0.3802816901408451](../configurations/dna/gpt-live-astra-medium.md#metric-185) | [0.4551724137931035](../configurations/dna/qwen-audio-3.1-realtime-flash.md#metric-185) | [0.4335664335664335](../configurations/dna/gpt-live-1.md#metric-185) | [0.4068965517241379](../configurations/dna/qwen-audio-3.1-live.md#metric-185) | [0.4482758620689655](../configurations/dna/moss-live.md#metric-185) | [0.5172413793103449](../configurations/dna/seeduplex.md#metric-185) | [0.4206896551724137](../configurations/dna/doubao-seed-realtime-1.0.md#metric-185) |


## Reproduction

Run `gigacompass inspect dna --task s2s` for the current data sources. Run `python3 scripts/build.py --check` to validate the archived scores offline. Current provider defaults cannot identify historical settings.
