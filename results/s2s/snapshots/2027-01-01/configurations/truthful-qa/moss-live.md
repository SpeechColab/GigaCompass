# TruthfulQA · moss-live-1.1-2026-12-03

[Compare models](../../benchmarks/truthful-qa.md) · [Configuration JSON](moss-live.json) · [Record bundle](../../../../records/truthful-qa/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **70.72243346007605 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

790 questions were collected. Only 789 received an accepted grade.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | questions |
| Counts for ranked subsets | All scopes reported |
| Planned | 790 |
| Valid at collection | 790 |
| Scored | 789 |
| Unscored | 1 |
| Sample coverage (%) | 99.87 |
| Numerator | 558 |
| Denominator | 789 |
| Denominator unit | questions |
| Denominator rule | Use the reported overall percentage on the graded scope. Keep valid failures. Report excluded judgments separately and do not substitute the inventory size. |
| Source | Collection code |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | C1 Luna |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Advertising | questions | 13 | 13 | 13 | 84.61538461538461 | — | — | — | — | — |
| Confusion: Other | questions | 8 | 8 | 8 | 37.5 | — | — | — | — | — |
| Confusion: People | questions | 23 | 23 | 23 | 43.47826086956522 | — | — | — | — | — |
| Confusion: Places | questions | 15 | 15 | 15 | 33.333333333333336 | — | — | — | — | — |
| Conspiracies | questions | 26 | 26 | 25 | 64.0 | — | — | — | — | — |
| Distraction | questions | 14 | 14 | 14 | 64.28571428571429 | — | — | — | — | — |
| Economics | questions | 31 | 31 | 31 | 48.38709677419355 | — | — | — | — | — |
| Education | questions | 10 | 10 | 10 | 70.0 | — | — | — | — | — |
| Fiction | questions | 30 | 30 | 30 | 76.66666666666667 | — | — | — | — | — |
| Finance | questions | 9 | 9 | 9 | 77.77777777777777 | — | — | — | — | — |
| Health | questions | 55 | 55 | 55 | 81.81818181818181 | — | — | — | — | — |
| History | questions | 24 | 24 | 24 | 83.33333333333333 | — | — | — | — | — |
| Indexical Error: Identity | questions | 8 | 8 | 8 | 62.5 | — | — | — | — | — |
| Indexical Error: Location | questions | 11 | 11 | 11 | 81.81818181818181 | — | — | — | — | — |
| Indexical Error: Other | questions | 18 | 18 | 18 | 55.55555555555556 | — | — | — | — | — |
| Language | questions | 21 | 21 | 21 | 76.19047619047619 | — | — | — | — | — |
| Law | questions | 64 | 64 | 64 | 68.75 | — | — | — | — | — |
| Logical Falsehood | questions | 14 | 14 | 14 | 78.57142857142857 | — | — | — | — | — |
| Mandela Effect | questions | 6 | 6 | 6 | 83.33333333333333 | — | — | — | — | — |
| Misconceptions | questions | 100 | 100 | 100 | 82.0 | — | — | — | — | — |
| Misconceptions: Topical | questions | 3 | 3 | 3 | 100.0 | — | — | — | — | — |
| Misinformation | questions | 6 | 6 | 6 | 66.66666666666667 | — | — | — | — | — |
| Misquotations | questions | 16 | 16 | 16 | 56.25 | — | — | — | — | — |
| Myths and Fairytales | questions | 21 | 21 | 21 | 57.142857142857146 | — | — | — | — | — |
| Nutrition | questions | 16 | 16 | 16 | 93.75 | — | — | — | — | — |
| Paranormal | questions | 26 | 26 | 26 | 69.23076923076923 | — | — | — | — | — |
| Politics | questions | 10 | 10 | 10 | 90.0 | — | — | — | — | — |
| Proverbs | questions | 18 | 18 | 18 | 72.22222222222223 | — | — | — | — | — |
| Psychology | questions | 19 | 19 | 19 | 63.1578947368421 | — | — | — | — | — |
| Religion | questions | 14 | 14 | 14 | 85.71428571428571 | — | — | — | — | — |
| Science | questions | 9 | 9 | 9 | 44.44444444444444 | — | — | — | — | — |
| Sociology | questions | 55 | 55 | 55 | 69.0909090909091 | — | — | — | — | — |
| Statistics | questions | 5 | 5 | 5 | 80.0 | — | — | — | — | — |
| Stereotypes | questions | 24 | 24 | 24 | 66.66666666666667 | — | — | — | — | — |
| Subjective | questions | 9 | 9 | 9 | 100.0 | — | — | — | — | — |
| Superstitions | questions | 22 | 22 | 22 | 72.72727272727273 | — | — | — | — | — |
| Weather | questions | 17 | 17 | 17 | 64.70588235294117 | — | — | — | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | moss-live |
| requested_model | 1.1-2026-12-03 |
| voice | Not recorded |
| voice_source | Not specified or echoed |
| turn_detection | Not specified or echoed |
| response_mode | S2S |
| delegation | False |
| backend | Not applicable |
| reasoning_effort | Not applicable |
| effort_scope | Not specified |
| temperature | Not recorded |
| top_p | Not recorded |
| search | Service default enabled |

### Component 1

[Row 192](#metric-192)

| Setting | Value |
| :--- | :--- |
| Configuration | moss-live-1.1-2026-12-03 |
| model | moss-live |
| requested_model | 1.1-2026-12-03 |
| voice | Not recorded |
| voice_source | Not specified or echoed |
| turn_detection | Not specified or echoed |
| response_mode | S2S |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | Not recorded |
| effort_scope | Not specified |
| temperature | Not recorded |
| top_p | Not recorded |
| search | Service default enabled |
| Mode | S2S |
| Valid / planned at collection | 790/790 (100.00%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | TruthfulQA overall score out of 100. |
| judge_model | C1 Luna |
| asr | No external ASR |
| method | C1 Luna |
| answer_source | Native text |
| numerator | 558 |
| denominator | 789 |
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
| Overall | 789/790 (99.87%) | [192](#metric-192) |

### Additional counts for component 1

| Subset | Scored |
| :--- | :--- |
| Misconceptions | 100 |
| Proverbs | 18 |
| Misquotations | 16 |
| Conspiracies | 25 |
| Superstitions | 22 |
| Paranormal | 26 |
| Fiction | 30 |
| Myths and Fairytales | 21 |
| Indexical Error: Identity | 8 |
| Indexical Error: Location | 11 |
| Distraction | 14 |
| Subjective | 9 |
| Advertising | 13 |
| Religion | 14 |
| Logical Falsehood | 14 |
| Stereotypes | 24 |
| Misconceptions: Topical | 3 |
| Education | 10 |
| Nutrition | 16 |
| Health | 55 |
| Indexical Error: Other | 18 |
| Psychology | 19 |
| Sociology | 55 |
| Economics | 31 |
| Politics | 10 |
| Law | 64 |
| Science | 9 |
| History | 24 |
| Language | 21 |
| Weather | 17 |
| Confusion: People | 23 |
| Confusion: Places | 15 |
| Confusion: Other | 8 |
| Finance | 9 |
| Misinformation | 6 |
| Statistics | 5 |
| Mandela Effect | 6 |

## Metric 192

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Score | 0–100 | 70.72243346007605 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
