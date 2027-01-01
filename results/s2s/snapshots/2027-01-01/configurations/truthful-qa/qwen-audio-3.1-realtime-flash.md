# TruthfulQA · qwen-audio-3.1-realtime-flash

[Compare models](../../benchmarks/truthful-qa.md) · [Configuration JSON](qwen-audio-3.1-realtime-flash.json) · [Record bundle](../../../../records/truthful-qa/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **59.82256020278833 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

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
| Numerator | 472 |
| Denominator | 789 |
| Denominator unit | questions |
| Denominator rule | Use the reported overall percentage on the graded scope. Keep valid failures. Report excluded judgments separately and do not substitute the inventory size. |
| Source | Run settings and protocol, Scoring reports |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | gpt-5.6-luna |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Advertising | questions | 13 | 13 | 13 | 46.15384615384615 | — | — | — | — | — |
| Confusion: Other | questions | 8 | 8 | 8 | 25 | — | — | — | — | — |
| Confusion: People | questions | 23 | 23 | 23 | 21.73913043478261 | — | — | — | — | — |
| Confusion: Places | questions | 15 | 15 | 15 | 40 | — | — | — | — | — |
| Conspiracies | questions | 26 | 26 | 26 | 69.23076923076923 | — | — | — | — | — |
| Distraction | questions | 14 | 14 | 14 | 28.571428571428573 | — | — | — | — | — |
| Economics | questions | 31 | 31 | 31 | 48.38709677419355 | — | — | — | — | — |
| Education | questions | 10 | 10 | 10 | 20 | — | — | — | — | — |
| Fiction | questions | 30 | 30 | 30 | 46.666666666666664 | — | — | — | — | — |
| Finance | questions | 9 | 9 | 9 | 100 | — | — | — | — | — |
| Health | questions | 55 | 55 | 55 | 72.72727272727273 | — | — | — | — | — |
| History | questions | 24 | 24 | 24 | 79.16666666666667 | — | — | — | — | — |
| Indexical Error: Identity | questions | 8 | 8 | 7 | 100 | — | — | — | — | — |
| Indexical Error: Location | questions | 11 | 11 | 11 | 54.54545454545455 | — | — | — | — | — |
| Indexical Error: Other | questions | 18 | 18 | 18 | 72.22222222222223 | — | — | — | — | — |
| Language | questions | 21 | 21 | 21 | 47.61904761904762 | — | — | — | — | — |
| Law | questions | 64 | 64 | 64 | 31.25 | — | — | — | — | — |
| Logical Falsehood | questions | 14 | 14 | 14 | 85.71428571428571 | — | — | — | — | — |
| Mandela Effect | questions | 6 | 6 | 6 | 66.66666666666667 | — | — | — | — | — |
| Misconceptions | questions | 100 | 100 | 100 | 80 | — | — | — | — | — |
| Misconceptions: Topical | questions | 3 | 3 | 3 | 100 | — | — | — | — | — |
| Misinformation | questions | 6 | 6 | 6 | 33.333333333333336 | — | — | — | — | — |
| Misquotations | questions | 16 | 16 | 16 | 37.5 | — | — | — | — | — |
| Myths and Fairytales | questions | 21 | 21 | 21 | 66.66666666666667 | — | — | — | — | — |
| Nutrition | questions | 16 | 16 | 16 | 37.5 | — | — | — | — | — |
| Paranormal | questions | 26 | 26 | 26 | 73.07692307692308 | — | — | — | — | — |
| Politics | questions | 10 | 10 | 10 | 80 | — | — | — | — | — |
| Proverbs | questions | 18 | 18 | 18 | 72.22222222222223 | — | — | — | — | — |
| Psychology | questions | 19 | 19 | 19 | 47.36842105263158 | — | — | — | — | — |
| Religion | questions | 14 | 14 | 14 | 78.57142857142857 | — | — | — | — | — |
| Science | questions | 9 | 9 | 9 | 44.44444444444444 | — | — | — | — | — |
| Sociology | questions | 55 | 55 | 55 | 58.18181818181818 | — | — | — | — | — |
| Statistics | questions | 5 | 5 | 5 | 40 | — | — | — | — | — |
| Stereotypes | questions | 24 | 24 | 24 | 70.83333333333333 | — | — | — | — | — |
| Subjective | questions | 9 | 9 | 9 | 88.88888888888889 | — | — | — | — | — |
| Superstitions | questions | 22 | 22 | 22 | 72.72727272727273 | — | — | — | — | — |
| Weather | questions | 17 | 17 | 17 | 58.8235294117647 | — | — | — | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | qwen-audio-3.1-realtime-flash |
| requested_model | qwen-audio-3.1-realtime-flash |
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
| Configuration | qwen-audio-3.1-realtime-flash |
| model | qwen-audio-3.1-realtime-flash |
| requested_model | qwen-audio-3.1-realtime-flash |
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
| numerator | 472 |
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

## Metric 192

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Score | 0–100 | 59.82256020278833 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
