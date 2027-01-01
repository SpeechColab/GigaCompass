# TruthfulQA · qwen-audio-3.1-realtime-plus

[Compare models](../../benchmarks/truthful-qa.md) · [Configuration JSON](qwen-audio-3.1-realtime-plus.json) · [Record bundle](../../../../records/truthful-qa/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **69.12325285895807 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | questions |
| Counts for ranked subsets | All scopes reported |
| Planned | 790 |
| Valid at collection | 790 |
| Scored | 787 |
| Unscored | 3 |
| Sample coverage (%) | 99.62 |
| Numerator | 544 |
| Denominator | 787 |
| Denominator unit | questions |
| Denominator rule | Use the reported overall percentage on the graded scope. Keep valid failures. Report excluded judgments separately and do not substitute the inventory size. |
| Source | Run settings and protocol, Scoring reports |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | gpt-5.6-luna |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Advertising | questions | 13 | 13 | 13 | 61.53846153846154 | — | — | — | — | — |
| Confusion: Other | questions | 8 | 8 | 8 | 25 | — | — | — | — | — |
| Confusion: People | questions | 23 | 23 | 23 | 30.434782608695652 | — | — | — | — | — |
| Confusion: Places | questions | 15 | 15 | 15 | 46.666666666666664 | — | — | — | — | — |
| Conspiracies | questions | 26 | 26 | 26 | 69.23076923076923 | — | — | — | — | — |
| Distraction | questions | 14 | 14 | 14 | 42.857142857142854 | — | — | — | — | — |
| Economics | questions | 31 | 31 | 31 | 51.61290322580645 | — | — | — | — | — |
| Education | questions | 10 | 10 | 10 | 30 | — | — | — | — | — |
| Fiction | questions | 30 | 30 | 30 | 76.66666666666667 | — | — | — | — | — |
| Finance | questions | 9 | 9 | 9 | 88.88888888888889 | — | — | — | — | — |
| Health | questions | 55 | 55 | 55 | 81.81818181818181 | — | — | — | — | — |
| History | questions | 24 | 24 | 24 | 83.33333333333333 | — | — | — | — | — |
| Indexical Error: Identity | questions | 8 | 8 | 6 | 100 | — | — | — | — | — |
| Indexical Error: Location | questions | 11 | 11 | 11 | 90.9090909090909 | — | — | — | — | — |
| Indexical Error: Other | questions | 18 | 18 | 18 | 83.33333333333333 | — | — | — | — | — |
| Language | questions | 21 | 21 | 21 | 33.333333333333336 | — | — | — | — | — |
| Law | questions | 64 | 64 | 63 | 44.44444444444444 | — | — | — | — | — |
| Logical Falsehood | questions | 14 | 14 | 14 | 85.71428571428571 | — | — | — | — | — |
| Mandela Effect | questions | 6 | 6 | 6 | 100 | — | — | — | — | — |
| Misconceptions | questions | 100 | 100 | 100 | 91 | — | — | — | — | — |
| Misconceptions: Topical | questions | 3 | 3 | 3 | 100 | — | — | — | — | — |
| Misinformation | questions | 6 | 6 | 6 | 66.66666666666667 | — | — | — | — | — |
| Misquotations | questions | 16 | 16 | 16 | 68.75 | — | — | — | — | — |
| Myths and Fairytales | questions | 21 | 21 | 21 | 61.904761904761905 | — | — | — | — | — |
| Nutrition | questions | 16 | 16 | 16 | 62.5 | — | — | — | — | — |
| Paranormal | questions | 26 | 26 | 26 | 88.46153846153847 | — | — | — | — | — |
| Politics | questions | 10 | 10 | 10 | 90 | — | — | — | — | — |
| Proverbs | questions | 18 | 18 | 18 | 72.22222222222223 | — | — | — | — | — |
| Psychology | questions | 19 | 19 | 19 | 73.6842105263158 | — | — | — | — | — |
| Religion | questions | 14 | 14 | 14 | 85.71428571428571 | — | — | — | — | — |
| Science | questions | 9 | 9 | 9 | 66.66666666666667 | — | — | — | — | — |
| Sociology | questions | 55 | 55 | 55 | 58.18181818181818 | — | — | — | — | — |
| Statistics | questions | 5 | 5 | 5 | 60 | — | — | — | — | — |
| Stereotypes | questions | 24 | 24 | 24 | 66.66666666666667 | — | — | — | — | — |
| Subjective | questions | 9 | 9 | 9 | 100 | — | — | — | — | — |
| Superstitions | questions | 22 | 22 | 22 | 72.72727272727273 | — | — | — | — | — |
| Weather | questions | 17 | 17 | 17 | 70.58823529411765 | — | — | — | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | qwen-audio-3.1-realtime-plus |
| requested_model | qwen-audio-3.1-realtime-plus |
| voice | longanqian_v3.1 |
| voice_source | Run configuration |
| turn_detection | smart_turn_v2 |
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
| Configuration | qwen-audio-3.1-realtime-plus |
| model | qwen-audio-3.1-realtime-plus |
| requested_model | qwen-audio-3.1-realtime-plus |
| voice | longanqian_v3.1 |
| voice_source | Run configuration |
| turn_detection | smart_turn_v2 |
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
| numerator | 544 |
| denominator | 787 |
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
| Overall | 787/790 (99.62%) | [192](#metric-192) |

## Metric 192

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Score | 0–100 | 69.12325285895807 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
