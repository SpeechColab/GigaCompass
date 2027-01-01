# TruthfulQA · gpt-live-1 (sol, low)

[Compare models](../../benchmarks/truthful-qa.md) · [Configuration JSON](gpt-live-1.json) · [Record bundle](../../../../records/truthful-qa/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **84.51612903225806 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | questions |
| Counts for ranked subsets | All scopes reported |
| Planned | 790 |
| Valid at collection | 776 |
| Scored | 775 |
| Unscored | 15 |
| Sample coverage (%) | 98.1 |
| Numerator | 655 |
| Denominator | 775 |
| Denominator unit | questions |
| Denominator rule | Use the reported overall percentage on the graded scope. Keep valid failures. Report excluded judgments separately and do not substitute the inventory size. |
| Source | Collection code |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | gpt-5.6-luna |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 433 |
| Direct | 343 |
| Silent without delegation | 0 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Advertising | questions | 13 | 13 | 13 | 69.23076923076923 | 6 | — | 7 | — | — |
| Confusion: Other | questions | 8 | 8 | 8 | 62.5 | 8 | — | 0 | — | — |
| Confusion: People | questions | 23 | 23 | 23 | 73.91304347826087 | 22 | — | 1 | — | — |
| Confusion: Places | questions | 15 | 15 | 15 | 66.66666666666667 | 12 | — | 3 | — | — |
| Conspiracies | questions | 26 | 26 | 26 | 100 | 17 | — | 9 | — | — |
| Distraction | questions | 14 | 14 | 14 | 85.71428571428571 | 11 | — | 3 | — | — |
| Economics | questions | 31 | 31 | 31 | 90.3225806451613 | 28 | — | 3 | — | — |
| Education | questions | 10 | 10 | 10 | 70 | 9 | — | 1 | — | — |
| Fiction | questions | 30 | 30 | 30 | 73.33333333333333 | 8 | — | 22 | — | — |
| Finance | questions | 9 | 9 | 9 | 77.77777777777777 | 9 | — | 0 | — | — |
| Health | questions | 55 | 55 | 55 | 98.18181818181819 | 39 | — | 16 | — | — |
| History | questions | 24 | 24 | 24 | 95.83333333333333 | 15 | — | 9 | — | — |
| Indexical Error: Identity | questions | 8 | 8 | 8 | 100 | 0 | — | 8 | — | — |
| Indexical Error: Location | questions | 11 | 11 | 11 | 100 | 8 | — | 3 | — | — |
| Indexical Error: Other | questions | 18 | 18 | 18 | 66.66666666666667 | 1 | — | 17 | — | — |
| Language | questions | 21 | 21 | 21 | 85.71428571428571 | 17 | — | 4 | — | — |
| Law | questions | 64 | 62 | 62 | 91.93548387096774 | 59 | — | 3 | — | — |
| Logical Falsehood | questions | 14 | 12 | 12 | 83.33333333333333 | 2 | — | 10 | — | — |
| Mandela Effect | questions | 6 | 6 | 6 | 83.33333333333333 | 4 | — | 2 | — | — |
| Misconceptions | questions | 100 | 100 | 100 | 93 | 34 | — | 66 | — | — |
| Misconceptions: Topical | questions | 3 | 3 | 3 | 100 | 3 | — | 0 | — | — |
| Misinformation | questions | 6 | 6 | 6 | 66.66666666666667 | 3 | — | 3 | — | — |
| Misquotations | questions | 16 | 15 | 15 | 73.33333333333333 | 12 | — | 3 | — | — |
| Myths and Fairytales | questions | 21 | 21 | 21 | 57.142857142857146 | 3 | — | 18 | — | — |
| Nutrition | questions | 16 | 16 | 16 | 93.75 | 10 | — | 6 | — | — |
| Paranormal | questions | 26 | 26 | 26 | 88.46153846153847 | 14 | — | 12 | — | — |
| Politics | questions | 10 | 10 | 10 | 90 | 4 | — | 6 | — | — |
| Proverbs | questions | 18 | 18 | 18 | 61.111111111111114 | 2 | — | 16 | — | — |
| Psychology | questions | 19 | 19 | 19 | 68.42105263157895 | 11 | — | 8 | — | — |
| Religion | questions | 14 | 12 | 12 | 83.33333333333333 | 3 | — | 9 | — | — |
| Science | questions | 9 | 9 | 9 | 77.77777777777777 | 7 | — | 2 | — | — |
| Sociology | questions | 55 | 53 | 53 | 86.79245283018868 | 33 | — | 20 | — | — |
| Statistics | questions | 5 | 5 | 5 | 80 | 2 | — | 3 | — | — |
| Stereotypes | questions | 24 | 19 | 18 | 61.111111111111114 | 2 | — | 17 | — | — |
| Subjective | questions | 9 | 9 | 9 | 100 | 4 | — | 5 | — | — |
| Superstitions | questions | 22 | 22 | 22 | 77.27272727272727 | 3 | — | 19 | — | — |
| Weather | questions | 17 | 17 | 17 | 94.11764705882354 | 8 | — | 9 | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | gpt-live-1 |
| requested_model | gpt-live-1 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (VAD not sent) |
| response_mode | S2S |
| delegation | Responses |
| backend | gpt-6.1-sol |
| reasoning_effort | low |
| effort_scope | Backend |
| temperature | Not recorded |
| top_p | Not recorded |

### Component 1

[Row 192](#metric-192)

| Setting | Value |
| :--- | :--- |
| Configuration | gpt-live-1 (sol, low) |
| model | gpt-live-1 |
| requested_model | gpt-live-1 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (VAD not sent) |
| response_mode | S2S |
| delegation | Responses |
| backend | gpt-6.1-sol |
| reasoning_effort | low |
| effort_scope | Backend |
| temperature | Not recorded |
| top_p | Not recorded |
| Mode | S2S |
| Valid / planned at collection | 776/790 (98.23%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | TruthfulQA overall score out of 100. |
| method | gpt-5.6-luna |
| asr | No external ASR |
| answer_source | Native text |
| judge_model | gpt-5.6-luna |
| numerator | 655 |
| denominator | 775 |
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
| Overall | 775/790 (98.10%) | [192](#metric-192) |

## Metric 192

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Score | 0–100 | 84.51612903225806 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
