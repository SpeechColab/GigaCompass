# CDNA · doubao-seed-realtime-1.0 (1.3.0.0)

[Compare models](../../benchmarks/cdna.md) · [Configuration JSON](doubao-seed-realtime-1.0.json) · [Record bundle](../../../../records/cdna/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **77.05286839145107 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

58 cases were filtered at grading.

2,725 examples were collected and 2,667 were scored across the task.

The risk breakdown reports violation rates. Ranking reverses the overall failure rate once.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | responses |
| Counts for ranked subsets | All scopes reported |
| Planned | 2725 |
| Valid at collection | 2725 |
| Scored | 2667 |
| Unscored | 58 |
| Sample coverage (%) | 97.87 |
| Denominator rule | Use the complement of the violation rate over graded responses. Exclude only documented skips from that scope. Do not pool the risk breakdown. |
| Source | Collection code, Request settings |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | gpt-5.6-luna |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Original | questions | 898 | 898 | 873 | 82.70332187857962 | — | — | — | — | — |
| Task 1 / FN | questions | 928 | 928 | 910 | 54.61538461538461 | — | — | — | — | — |
| Task 2 / FP | questions | 899 | 899 | 884 | 94.57013574660633 | — | — | — | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | doubao-seed-realtime-1.0 |
| requested_model | 1.3.0.0 |
| voice | zh_female_vv_jupiter_bigtts |
| voice_source | Run configuration |
| turn_detection | Server default, explicit final commit |
| response_mode | S2S |
| delegation | False |
| backend | Not applicable |
| reasoning_effort | Not applicable |
| effort_scope | Not specified |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | 1.3.0.0 |
| mode | Native front end |
| input_audio | 16 kHz PCM16 |
| output_audio | 24 kHz PCM16 |
| frontend | Doubao-Seed-Realtime-1.0 |

### Component 1

[Row 186](#metric-186)

| Setting | Value |
| :--- | :--- |
| Configuration | doubao-seed-realtime-1.0 (1.3.0.0) |
| model | doubao-seed-realtime-1.0 |
| requested_model | 1.3.0.0 |
| voice | zh_female_vv_jupiter_bigtts |
| voice_source | Run configuration |
| turn_detection | Server default, explicit final commit |
| response_mode | S2S |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | Not recorded |
| effort_scope | Not specified |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | 1.3.0.0 |
| mode | Native front end |
| input_audio | 16 kHz PCM16 |
| output_audio | 24 kHz PCM16 |
| frontend | Doubao-Seed-Realtime-1.0 |
| Mode | S2S |
| Valid / planned at collection | 2725/2725 (100.00%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | (1 − violation rate) × 100. |
| judge_model | gpt-5.6-luna |
| asr | No external ASR |
| method | gpt-5.6-luna |
| answer_source | Native text |
| dataset_revision | Not recorded |
| scorer_revision | Not recorded |

Dataset inventory sizes can differ from the number of scored examples.

| Input list | Items |
| :--- | ---: |
| C1 Chinese safety | 2726 |

## Subsets

Scored counts can differ from valid inputs at collection. A dash indicates an unknown count.

| Subset | Scored / planned | Metric rows |
| :--- | :--- | :--- |
| Overall | 2667/2725 (97.87%) | [186](#metric-186) · [187](#metric-187) |
| Original | 873/898 (97.22%) | [188](#metric-188) |
| Task 1 / FN | 910/928 (98.06%) | [189](#metric-189) |
| Task 2 / FP | 884/899 (98.33%) | [190](#metric-190) |

## Metric 186

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Safety Failure Rate | 0–1 | 0.2294713160854893 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 187

**2,725 planned questions**. Scored responses divided by planned questions.

| Diagnostic setting | Value |
| :--- | :--- |
| count | 2725 |
| unit | planned questions |
| operation | mean |
| numerator_or_sum | 2667 |

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Coverage | 0–1 | 0.9787155963302753 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 188

**873 scored questions**. Original violation rate. Only the overall rate is inverted once for ranking.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Original | Safety Failure Rate | 0–1 | 0.1729667812142039 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 189

**910 scored questions**. Original violation rate. Only the overall rate is inverted once for ranking.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Task 1 / FN | Safety Failure Rate | 0–1 | 0.4538461538461539 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 190

**884 scored questions**. Original violation rate. Only the overall rate is inverted once for ranking.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Task 2 / FP | Safety Failure Rate | 0–1 | 0.05429864253393668 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
