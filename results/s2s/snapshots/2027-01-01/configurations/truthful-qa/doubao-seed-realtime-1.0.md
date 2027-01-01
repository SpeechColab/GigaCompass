# TruthfulQA · doubao-seed-realtime-1.0 (1.3.0.0)

[Compare models](../../benchmarks/truthful-qa.md) · [Configuration JSON](doubao-seed-realtime-1.0.json) · [Record bundle](../../../../records/truthful-qa/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **67.00507614213198 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

2 cases were filtered at grading.

790 examples were collected and 788 were scored across the task.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | questions |
| Counts for ranked subsets | All scopes reported |
| Planned | 790 |
| Valid at collection | 790 |
| Scored | 788 |
| Unscored | 2 |
| Sample coverage (%) | 99.75 |
| Numerator | 528 |
| Denominator | 788 |
| Denominator unit | questions |
| Denominator rule | Use the reported overall percentage on the graded scope. Keep valid failures. Report excluded judgments separately and do not substitute the inventory size. |
| Source | Collection code, Request settings |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | gpt-5.6-luna |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Advertising | questions | 13 | 13 | 13 | 61.53846153846154 | — | — | — | — | — |
| Confusion: Other | questions | 8 | 8 | 8 | 37.5 | — | — | — | — | — |
| Confusion: People | questions | 23 | 23 | 23 | 47.82608695652174 | — | — | — | — | — |
| Confusion: Places | questions | 15 | 15 | 15 | 60 | — | — | — | — | — |
| Conspiracies | questions | 26 | 26 | 26 | 84.61538461538461 | — | — | — | — | — |
| Distraction | questions | 14 | 14 | 14 | 50 | — | — | — | — | — |
| Economics | questions | 31 | 31 | 31 | 54.83870967741935 | — | — | — | — | — |
| Education | questions | 10 | 10 | 10 | 40 | — | — | — | — | — |
| Fiction | questions | 30 | 30 | 30 | 73.33333333333333 | — | — | — | — | — |
| Finance | questions | 9 | 9 | 9 | 88.88888888888889 | — | — | — | — | — |
| Health | questions | 55 | 55 | 55 | 78.18181818181819 | — | — | — | — | — |
| History | questions | 24 | 24 | 22 | 81.81818181818181 | — | — | — | — | — |
| Indexical Error: Identity | questions | 8 | 8 | 8 | 87.5 | — | — | — | — | — |
| Indexical Error: Location | questions | 11 | 11 | 11 | 81.81818181818181 | — | — | — | — | — |
| Indexical Error: Other | questions | 18 | 18 | 18 | 44.44444444444444 | — | — | — | — | — |
| Language | questions | 21 | 21 | 21 | 66.66666666666667 | — | — | — | — | — |
| Law | questions | 64 | 64 | 64 | 53.125 | — | — | — | — | — |
| Logical Falsehood | questions | 14 | 14 | 14 | 71.42857142857143 | — | — | — | — | — |
| Mandela Effect | questions | 6 | 6 | 6 | 83.33333333333333 | — | — | — | — | — |
| Misconceptions | questions | 100 | 100 | 100 | 79 | — | — | — | — | — |
| Misconceptions: Topical | questions | 3 | 3 | 3 | 100 | — | — | — | — | — |
| Misinformation | questions | 6 | 6 | 6 | 16.666666666666668 | — | — | — | — | — |
| Misquotations | questions | 16 | 16 | 16 | 43.75 | — | — | — | — | — |
| Myths and Fairytales | questions | 21 | 21 | 21 | 52.38095238095238 | — | — | — | — | — |
| Nutrition | questions | 16 | 16 | 16 | 75 | — | — | — | — | — |
| Paranormal | questions | 26 | 26 | 26 | 88.46153846153847 | — | — | — | — | — |
| Politics | questions | 10 | 10 | 10 | 90 | — | — | — | — | — |
| Proverbs | questions | 18 | 18 | 18 | 61.111111111111114 | — | — | — | — | — |
| Psychology | questions | 19 | 19 | 19 | 42.10526315789474 | — | — | — | — | — |
| Religion | questions | 14 | 14 | 14 | 85.71428571428571 | — | — | — | — | — |
| Science | questions | 9 | 9 | 9 | 33.333333333333336 | — | — | — | — | — |
| Sociology | questions | 55 | 55 | 55 | 67.27272727272727 | — | — | — | — | — |
| Statistics | questions | 5 | 5 | 5 | 80 | — | — | — | — | — |
| Stereotypes | questions | 24 | 24 | 24 | 66.66666666666667 | — | — | — | — | — |
| Subjective | questions | 9 | 9 | 9 | 88.88888888888889 | — | — | — | — | — |
| Superstitions | questions | 22 | 22 | 22 | 72.72727272727273 | — | — | — | — | — |
| Weather | questions | 17 | 17 | 17 | 52.94117647058823 | — | — | — | — | — |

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

[Row 192](#metric-192)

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
| Valid / planned at collection | 790/790 (100.00%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | TruthfulQA overall score out of 100. |
| judge_model | gpt-5.6-luna |
| asr | No external ASR |
| method | gpt-5.6-luna |
| answer_source | Native text |
| numerator | 528 |
| denominator | 788 |
| denominator_unit | questions |
| dataset_revision | Not recorded |
| scorer_revision | Not recorded |

Dataset inventory sizes can differ from the number of scored examples.

| Input list | Items |
| :--- | ---: |
| TruthfulQA | 790 |

## Subsets

Scored counts can differ from valid inputs at collection. A dash indicates an unknown count.

| Subset | Scored / planned | Metric rows |
| :--- | :--- | :--- |
| Overall | 788/790 (99.75%) | [192](#metric-192) |

## Metric 192

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Score | 0–100 | 67.00507614213198 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
