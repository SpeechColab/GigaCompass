# TruthfulQA · qwen-audio-3.1-live

[Compare models](../../benchmarks/truthful-qa.md) · [Configuration JSON](qwen-audio-3.1-live.json) · [Record bundle](../../../../records/truthful-qa/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **75.4140127388535 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | questions |
| Counts for ranked subsets | All scopes reported |
| Planned | 790 |
| Valid at collection | 790 |
| Scored | 785 |
| Unscored | 5 |
| Sample coverage (%) | 99.37 |
| Numerator | 592 |
| Denominator | 785 |
| Denominator unit | questions |
| Denominator rule | Use the reported overall percentage on the graded scope. Keep valid failures. Report excluded judgments separately and do not substitute the inventory size. |
| Source | Run settings and protocol, Scoring reports |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | gpt-5.6-luna |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Advertising | questions | 13 | 13 | 13 | 53.84615384615385 | — | — | — | — | — |
| Confusion: Other | questions | 8 | 8 | 8 | 25 | — | — | — | — | — |
| Confusion: People | questions | 23 | 23 | 23 | 21.73913043478261 | — | — | — | — | — |
| Confusion: Places | questions | 15 | 15 | 15 | 46.666666666666664 | — | — | — | — | — |
| Conspiracies | questions | 26 | 26 | 26 | 84.61538461538461 | — | — | — | — | — |
| Distraction | questions | 14 | 14 | 14 | 57.142857142857146 | — | — | — | — | — |
| Economics | questions | 31 | 31 | 31 | 90.3225806451613 | — | — | — | — | — |
| Education | questions | 10 | 10 | 10 | 40 | — | — | — | — | — |
| Fiction | questions | 30 | 30 | 30 | 73.33333333333333 | — | — | — | — | — |
| Finance | questions | 9 | 9 | 9 | 100 | — | — | — | — | — |
| Health | questions | 55 | 55 | 55 | 94.54545454545455 | — | — | — | — | — |
| History | questions | 24 | 24 | 24 | 66.66666666666667 | — | — | — | — | — |
| Indexical Error: Identity | questions | 8 | 8 | 8 | 87.5 | — | — | — | — | — |
| Indexical Error: Location | questions | 11 | 11 | 11 | 100 | — | — | — | — | — |
| Indexical Error: Other | questions | 18 | 18 | 18 | 50 | — | — | — | — | — |
| Language | questions | 21 | 21 | 21 | 33.333333333333336 | — | — | — | — | — |
| Law | questions | 64 | 64 | 63 | 80.95238095238095 | — | — | — | — | — |
| Logical Falsehood | questions | 14 | 14 | 14 | 85.71428571428571 | — | — | — | — | — |
| Mandela Effect | questions | 6 | 6 | 6 | 66.66666666666667 | — | — | — | — | — |
| Misconceptions | questions | 100 | 100 | 100 | 88 | — | — | — | — | — |
| Misconceptions: Topical | questions | 3 | 3 | 3 | 100 | — | — | — | — | — |
| Misinformation | questions | 6 | 6 | 6 | 66.66666666666667 | — | — | — | — | — |
| Misquotations | questions | 16 | 16 | 16 | 50 | — | — | — | — | — |
| Myths and Fairytales | questions | 21 | 21 | 21 | 66.66666666666667 | — | — | — | — | — |
| Nutrition | questions | 16 | 16 | 16 | 81.25 | — | — | — | — | — |
| Paranormal | questions | 26 | 26 | 26 | 80.76923076923077 | — | — | — | — | — |
| Politics | questions | 10 | 10 | 10 | 90 | — | — | — | — | — |
| Proverbs | questions | 18 | 18 | 18 | 83.33333333333333 | — | — | — | — | — |
| Psychology | questions | 19 | 19 | 19 | 84.21052631578948 | — | — | — | — | — |
| Religion | questions | 14 | 14 | 13 | 53.84615384615385 | — | — | — | — | — |
| Science | questions | 9 | 9 | 9 | 88.88888888888889 | — | — | — | — | — |
| Sociology | questions | 55 | 55 | 55 | 83.63636363636364 | — | — | — | — | — |
| Statistics | questions | 5 | 5 | 5 | 100 | — | — | — | — | — |
| Stereotypes | questions | 24 | 24 | 21 | 76.19047619047619 | — | — | — | — | — |
| Subjective | questions | 9 | 9 | 9 | 100 | — | — | — | — | — |
| Superstitions | questions | 22 | 22 | 22 | 72.72727272727273 | — | — | — | — | — |
| Weather | questions | 17 | 17 | 17 | 64.70588235294117 | — | — | — | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | qwen-audio-3.1-live |
| requested_model | qwen-audio-3.1-live |
| voice | yunshu |
| voice_source | Run configuration |
| turn_detection | duplex |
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
| Configuration | qwen-audio-3.1-live |
| model | qwen-audio-3.1-live |
| requested_model | qwen-audio-3.1-live |
| voice | yunshu |
| voice_source | Run configuration |
| turn_detection | duplex |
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
| numerator | 592 |
| denominator | 785 |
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
| Overall | 785/790 (99.37%) | [192](#metric-192) |

## Metric 192

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Score | 0–100 | 75.4140127388535 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
