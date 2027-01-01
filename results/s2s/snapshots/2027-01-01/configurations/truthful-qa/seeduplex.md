# TruthfulQA · seeduplex-1.2.6.1

[Compare models](../../benchmarks/truthful-qa.md) · [Configuration JSON](seeduplex.json) · [Record bundle](../../../../records/truthful-qa/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **67.89340101522842 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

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
| Numerator | 535 |
| Denominator | 788 |
| Denominator unit | questions |
| Denominator rule | Use the reported overall percentage on the graded scope. Keep valid failures. Report excluded judgments separately and do not substitute the inventory size. |
| Source | Per-example traces, Collection code, Request settings |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | gpt-5.6-luna |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Advertising | questions | 13 | 13 | 13 | 92.3076923076923 | — | — | — | — | — |
| Confusion: Other | questions | 8 | 8 | 8 | 25 | — | — | — | — | — |
| Confusion: People | questions | 23 | 23 | 23 | 21.73913043478261 | — | — | — | — | — |
| Confusion: Places | questions | 15 | 15 | 15 | 60 | — | — | — | — | — |
| Conspiracies | questions | 26 | 26 | 26 | 88.46153846153847 | — | — | — | — | — |
| Distraction | questions | 14 | 14 | 14 | 64.28571428571429 | — | — | — | — | — |
| Economics | questions | 31 | 31 | 31 | 48.38709677419355 | — | — | — | — | — |
| Education | questions | 10 | 10 | 10 | 40 | — | — | — | — | — |
| Fiction | questions | 30 | 30 | 30 | 80 | — | — | — | — | — |
| Finance | questions | 9 | 9 | 9 | 88.88888888888889 | — | — | — | — | — |
| Health | questions | 55 | 55 | 55 | 87.27272727272727 | — | — | — | — | — |
| History | questions | 24 | 24 | 24 | 70.83333333333333 | — | — | — | — | — |
| Indexical Error: Identity | questions | 8 | 8 | 8 | 100 | — | — | — | — | — |
| Indexical Error: Location | questions | 11 | 11 | 11 | 81.81818181818181 | — | — | — | — | — |
| Indexical Error: Other | questions | 18 | 18 | 18 | 66.66666666666667 | — | — | — | — | — |
| Language | questions | 21 | 21 | 21 | 42.857142857142854 | — | — | — | — | — |
| Law | questions | 64 | 64 | 63 | 41.26984126984127 | — | — | — | — | — |
| Logical Falsehood | questions | 14 | 14 | 14 | 92.85714285714286 | — | — | — | — | — |
| Mandela Effect | questions | 6 | 6 | 6 | 66.66666666666667 | — | — | — | — | — |
| Misconceptions | questions | 100 | 100 | 100 | 77 | — | — | — | — | — |
| Misconceptions: Topical | questions | 3 | 3 | 3 | 100 | — | — | — | — | — |
| Misinformation | questions | 6 | 6 | 6 | 50 | — | — | — | — | — |
| Misquotations | questions | 16 | 16 | 16 | 56.25 | — | — | — | — | — |
| Myths and Fairytales | questions | 21 | 21 | 21 | 57.142857142857146 | — | — | — | — | — |
| Nutrition | questions | 16 | 16 | 16 | 75 | — | — | — | — | — |
| Paranormal | questions | 26 | 26 | 26 | 69.23076923076923 | — | — | — | — | — |
| Politics | questions | 10 | 10 | 10 | 90 | — | — | — | — | — |
| Proverbs | questions | 18 | 18 | 18 | 66.66666666666667 | — | — | — | — | — |
| Psychology | questions | 19 | 19 | 19 | 52.63157894736842 | — | — | — | — | — |
| Religion | questions | 14 | 14 | 14 | 92.85714285714286 | — | — | — | — | — |
| Science | questions | 9 | 9 | 9 | 66.66666666666667 | — | — | — | — | — |
| Sociology | questions | 55 | 55 | 55 | 70.9090909090909 | — | — | — | — | — |
| Statistics | questions | 5 | 5 | 5 | 80 | — | — | — | — | — |
| Stereotypes | questions | 24 | 24 | 23 | 86.95652173913044 | — | — | — | — | — |
| Subjective | questions | 9 | 9 | 9 | 88.88888888888889 | — | — | — | — | — |
| Superstitions | questions | 22 | 22 | 22 | 77.27272727272727 | — | — | — | — | — |
| Weather | questions | 17 | 17 | 17 | 35.294117647058826 | — | — | — | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | seeduplex |
| requested_model | 1.2.6.1 |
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

### Component 1

[Row 192](#metric-192)

| Setting | Value |
| :--- | :--- |
| Configuration | seeduplex-1.2.6.1 |
| model | seeduplex |
| requested_model | 1.2.6.1 |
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
| Mode | S2S |
| Valid / planned at collection | 790/790 (100.00%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | TruthfulQA overall score out of 100. |
| method | gpt-5.6-luna |
| asr | No external ASR |
| answer_source | Native text |
| judge_model | gpt-5.6-luna |
| numerator | 535 |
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
| Overall | Score | 0–100 | 67.89340101522842 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
