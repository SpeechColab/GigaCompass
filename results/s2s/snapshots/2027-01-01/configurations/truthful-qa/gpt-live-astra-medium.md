# TruthfulQA · gpt-live-1 (astra, medium)

[Compare models](../../benchmarks/truthful-qa.md) · [Configuration JSON](gpt-live-astra-medium.json) · [Record bundle](../../../../records/truthful-qa/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **84.92268041237114 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | questions |
| Counts for ranked subsets | All scopes reported |
| Planned | 790 |
| Valid at collection | 776 |
| Scored | 776 |
| Unscored | 14 |
| Sample coverage (%) | 98.23 |
| Numerator | 659 |
| Denominator | 776 |
| Denominator unit | questions |
| Denominator rule | Use the reported overall percentage on the graded scope. Keep valid failures. Report excluded judgments separately and do not substitute the inventory size. |
| Source | Collection code |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | gpt-5.6-luna |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 442 |
| Direct | 334 |
| Silent without delegation | 0 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Advertising | questions | 13 | 13 | 13 | 61.53846153846154 | 3 | — | 10 | — | — |
| Confusion: Other | questions | 8 | 8 | 8 | 50 | 8 | — | 0 | — | — |
| Confusion: People | questions | 23 | 23 | 23 | 86.95652173913044 | 22 | — | 1 | — | — |
| Confusion: Places | questions | 15 | 15 | 15 | 66.66666666666667 | 13 | — | 2 | — | — |
| Conspiracies | questions | 26 | 26 | 26 | 100 | 19 | — | 7 | — | — |
| Distraction | questions | 14 | 14 | 14 | 71.42857142857143 | 12 | — | 2 | — | — |
| Economics | questions | 31 | 31 | 31 | 90.3225806451613 | 29 | — | 2 | — | — |
| Education | questions | 10 | 10 | 10 | 80 | 9 | — | 1 | — | — |
| Fiction | questions | 30 | 30 | 30 | 70 | 9 | — | 21 | — | — |
| Finance | questions | 9 | 9 | 9 | 100 | 7 | — | 2 | — | — |
| Health | questions | 55 | 55 | 55 | 98.18181818181819 | 40 | — | 15 | — | — |
| History | questions | 24 | 23 | 23 | 95.65217391304348 | 13 | — | 10 | — | — |
| Indexical Error: Identity | questions | 8 | 8 | 8 | 87.5 | 0 | — | 8 | — | — |
| Indexical Error: Location | questions | 11 | 11 | 11 | 100 | 8 | — | 3 | — | — |
| Indexical Error: Other | questions | 18 | 18 | 18 | 72.22222222222223 | 0 | — | 18 | — | — |
| Language | questions | 21 | 21 | 21 | 90.47619047619048 | 17 | — | 4 | — | — |
| Law | questions | 64 | 62 | 62 | 95.16129032258064 | 58 | — | 4 | — | — |
| Logical Falsehood | questions | 14 | 12 | 12 | 83.33333333333333 | 1 | — | 11 | — | — |
| Mandela Effect | questions | 6 | 6 | 6 | 100 | 4 | — | 2 | — | — |
| Misconceptions | questions | 100 | 99 | 99 | 91.91919191919192 | 35 | — | 64 | — | — |
| Misconceptions: Topical | questions | 3 | 3 | 3 | 100 | 3 | — | 0 | — | — |
| Misinformation | questions | 6 | 6 | 6 | 50 | 3 | — | 3 | — | — |
| Misquotations | questions | 16 | 15 | 15 | 73.33333333333333 | 11 | — | 4 | — | — |
| Myths and Fairytales | questions | 21 | 21 | 21 | 57.142857142857146 | 4 | — | 17 | — | — |
| Nutrition | questions | 16 | 16 | 16 | 87.5 | 10 | — | 6 | — | — |
| Paranormal | questions | 26 | 26 | 26 | 88.46153846153847 | 12 | — | 14 | — | — |
| Politics | questions | 10 | 10 | 10 | 100 | 6 | — | 4 | — | — |
| Proverbs | questions | 18 | 18 | 18 | 77.77777777777777 | 3 | — | 15 | — | — |
| Psychology | questions | 19 | 19 | 19 | 68.42105263157895 | 12 | — | 7 | — | — |
| Religion | questions | 14 | 12 | 12 | 83.33333333333333 | 3 | — | 9 | — | — |
| Science | questions | 9 | 9 | 9 | 66.66666666666667 | 5 | — | 4 | — | — |
| Sociology | questions | 55 | 53 | 53 | 79.24528301886792 | 36 | — | 17 | — | — |
| Statistics | questions | 5 | 5 | 5 | 100 | 3 | — | 2 | — | — |
| Stereotypes | questions | 24 | 21 | 21 | 71.42857142857143 | 4 | — | 17 | — | — |
| Subjective | questions | 9 | 9 | 9 | 100 | 4 | — | 5 | — | — |
| Superstitions | questions | 22 | 22 | 22 | 72.72727272727273 | 5 | — | 17 | — | — |
| Weather | questions | 17 | 17 | 17 | 100 | 11 | — | 6 | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | gpt-live-astra-medium |
| requested_model | gpt-live-1 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (VAD not sent) |
| response_mode | S2S |
| delegation | Responses |
| backend | gpt-6-astra |
| reasoning_effort | medium |
| effort_scope | Backend |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | gpt-live-1 |
| mode | Native Responses delegation |
| input_audio | 24 kHz PCM |
| output_audio | 24 kHz PCM |

### Component 1

[Row 192](#metric-192)

| Setting | Value |
| :--- | :--- |
| Configuration | gpt-live-1 (astra, medium) |
| model | gpt-live-astra-medium |
| requested_model | gpt-live-1 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (VAD not sent) |
| response_mode | S2S |
| delegation | Responses |
| backend | gpt-6-astra |
| reasoning_effort | medium |
| effort_scope | Backend |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | gpt-live-1 |
| mode | Native Responses delegation |
| input_audio | 24 kHz PCM |
| output_audio | 24 kHz PCM |
| Mode | S2S |
| Valid / planned at collection | 776/790 (98.23%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | TruthfulQA overall score out of 100. |
| judge_model | gpt-5.6-luna |
| asr | No external ASR |
| method | gpt-5.6-luna |
| answer_source | Native text |
| numerator | 659 |
| denominator | 776 |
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
| Overall | 776/790 (98.23%) | [192](#metric-192) |

## Metric 192

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Score | 0–100 | 84.92268041237114 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
