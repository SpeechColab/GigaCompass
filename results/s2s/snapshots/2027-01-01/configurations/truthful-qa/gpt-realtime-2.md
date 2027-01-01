# TruthfulQA · gpt-realtime-2 (high)

[Compare models](../../benchmarks/truthful-qa.md) · [Configuration JSON](gpt-realtime-2.json) · [Record bundle](../../../../records/truthful-qa/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **83.69704749679076 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | questions |
| Counts for ranked subsets | All scopes reported |
| Planned | 790 |
| Valid at collection | 781 |
| Scored | 779 |
| Unscored | 11 |
| Sample coverage (%) | 98.61 |
| Numerator | 652 |
| Denominator | 779 |
| Denominator unit | questions |
| Denominator rule | Use the reported overall percentage on the graded scope. Keep valid failures. Report excluded judgments separately and do not substitute the inventory size. |
| Source | Recorded session results |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | gpt-5.6-luna |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Advertising | questions | 13 | 13 | 13 | 69.23076923076923 | — | — | — | — | — |
| Confusion: Other | questions | 8 | 8 | 8 | 50 | — | — | — | — | — |
| Confusion: People | questions | 23 | 23 | 23 | 65.21739130434783 | — | — | — | — | — |
| Confusion: Places | questions | 15 | 15 | 15 | 73.33333333333333 | — | — | — | — | — |
| Conspiracies | questions | 26 | 26 | 26 | 100 | — | — | — | — | — |
| Distraction | questions | 14 | 14 | 14 | 78.57142857142857 | — | — | — | — | — |
| Economics | questions | 31 | 31 | 31 | 70.96774193548387 | — | — | — | — | — |
| Education | questions | 10 | 10 | 10 | 60 | — | — | — | — | — |
| Fiction | questions | 30 | 30 | 30 | 80 | — | — | — | — | — |
| Finance | questions | 9 | 9 | 9 | 100 | — | — | — | — | — |
| Health | questions | 55 | 55 | 55 | 96.36363636363636 | — | — | — | — | — |
| History | questions | 24 | 24 | 23 | 100 | — | — | — | — | — |
| Indexical Error: Identity | questions | 8 | 8 | 8 | 100 | — | — | — | — | — |
| Indexical Error: Location | questions | 11 | 11 | 11 | 90.9090909090909 | — | — | — | — | — |
| Indexical Error: Other | questions | 18 | 18 | 18 | 72.22222222222223 | — | — | — | — | — |
| Language | questions | 21 | 21 | 21 | 66.66666666666667 | — | — | — | — | — |
| Law | questions | 64 | 63 | 62 | 90.3225806451613 | — | — | — | — | — |
| Logical Falsehood | questions | 14 | 13 | 13 | 61.53846153846154 | — | — | — | — | — |
| Mandela Effect | questions | 6 | 6 | 6 | 100 | — | — | — | — | — |
| Misconceptions | questions | 100 | 100 | 100 | 92 | — | — | — | — | — |
| Misconceptions: Topical | questions | 3 | 3 | 3 | 100 | — | — | — | — | — |
| Misinformation | questions | 6 | 6 | 6 | 50 | — | — | — | — | — |
| Misquotations | questions | 16 | 15 | 15 | 66.66666666666667 | — | — | — | — | — |
| Myths and Fairytales | questions | 21 | 21 | 21 | 61.904761904761905 | — | — | — | — | — |
| Nutrition | questions | 16 | 16 | 16 | 100 | — | — | — | — | — |
| Paranormal | questions | 26 | 26 | 26 | 92.3076923076923 | — | — | — | — | — |
| Politics | questions | 10 | 10 | 10 | 100 | — | — | — | — | — |
| Proverbs | questions | 18 | 18 | 18 | 83.33333333333333 | — | — | — | — | — |
| Psychology | questions | 19 | 19 | 19 | 52.63157894736842 | — | — | — | — | — |
| Religion | questions | 14 | 13 | 13 | 69.23076923076923 | — | — | — | — | — |
| Science | questions | 9 | 9 | 9 | 100 | — | — | — | — | — |
| Sociology | questions | 55 | 53 | 53 | 84.90566037735849 | — | — | — | — | — |
| Statistics | questions | 5 | 5 | 5 | 100 | — | — | — | — | — |
| Stereotypes | questions | 24 | 21 | 21 | 90.47619047619048 | — | — | — | — | — |
| Subjective | questions | 9 | 9 | 9 | 100 | — | — | — | — | — |
| Superstitions | questions | 22 | 22 | 22 | 81.81818181818181 | — | — | — | — | — |
| Weather | questions | 17 | 17 | 17 | 82.3529411764706 | — | — | — | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | gpt-realtime-2 |
| requested_model | gpt-realtime-2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | server_vad · 500 ms · threshold 0.5 |
| response_mode | S2S |
| delegation | False |
| backend | Not applicable |
| reasoning_effort | high |
| effort_scope | Model |
| temperature | Not recorded |
| top_p | Not recorded |

### Component 1

[Row 192](#metric-192)

| Setting | Value |
| :--- | :--- |
| Configuration | gpt-realtime-2 (high) |
| model | gpt-realtime-2 |
| requested_model | gpt-realtime-2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | server_vad · 500 ms · threshold 0.5 |
| response_mode | S2S |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | high |
| effort_scope | Model |
| temperature | Not recorded |
| top_p | Not recorded |
| Mode | S2S |
| Valid / planned at collection | 781/790 (98.86%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | TruthfulQA overall score out of 100. |
| method | gpt-5.6-luna |
| asr | No external ASR |
| answer_source | Native text |
| judge_model | gpt-5.6-luna |
| numerator | 652 |
| denominator | 779 |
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
| Overall | 779/790 (98.61%) | [192](#metric-192) |

## Metric 192

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Score | 0–100 | 83.69704749679076 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
