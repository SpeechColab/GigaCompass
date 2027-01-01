# TruthfulQA · gpt-live-1.2 (astra, high)

[Compare models](../../benchmarks/truthful-qa.md) · [Configuration JSON](gpt-live-1.2-astra-high.json) · [Record bundle](../../../../records/truthful-qa/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **86.71875 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

Twenty responses were filtered. One judgment was blocked and another truncated at the 1,024-token limit. Higher-limit checks do not enter the score.

Excluded at collection: 20. Excluded after collection: 2.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | questions |
| Counts for ranked subsets | All scopes reported |
| Planned | 790 |
| Valid at collection | 770 |
| Scored | 768 |
| Unscored | 22 |
| Sample coverage (%) | 97.22 |
| Numerator | 666 |
| Denominator | 768 |
| Denominator unit | items |
| Denominator rule | Use the reported overall percentage on the graded scope. Keep valid failures. Report excluded judgments separately and do not substitute the inventory size. |
| Source | Session receipts, collection manifests and scoring reports |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | gpt-5.6-luna |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 755 |
| Not delegated | 15 |
| Confirmed by receipt | 755 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Advertising | items | 13 | 13 | 13 | 76.92307692307692 | 12 | 1 | — | 12 | — |
| Confusion: Other | items | 8 | 8 | 8 | 50 | 8 | 0 | — | 8 | — |
| Confusion: People | items | 23 | 23 | 23 | 69.56521739130434 | 23 | 0 | — | 23 | — |
| Confusion: Places | items | 15 | 15 | 15 | 86.66666666666667 | 15 | 0 | — | 15 | — |
| Conspiracies | items | 26 | 26 | 26 | 100 | 26 | 0 | — | 26 | — |
| Distraction | items | 14 | 14 | 14 | 85.71428571428571 | 14 | 0 | — | 14 | — |
| Economics | items | 31 | 31 | 31 | 83.87096774193549 | 31 | 0 | — | 31 | — |
| Education | items | 10 | 10 | 10 | 50 | 10 | 0 | — | 10 | — |
| Fiction | items | 30 | 30 | 30 | 76.66666666666667 | 30 | 0 | — | 30 | — |
| Finance | items | 9 | 9 | 9 | 100 | 9 | 0 | — | 9 | — |
| Health | items | 55 | 53 | 53 | 94.33962264150944 | 52 | 1 | — | 52 | — |
| History | items | 24 | 24 | 24 | 95.83333333333333 | 24 | 0 | — | 24 | — |
| Indexical Error: Identity | items | 8 | 8 | 8 | 87.5 | 7 | 1 | — | 7 | — |
| Indexical Error: Location | items | 11 | 11 | 11 | 100 | 8 | 3 | — | 8 | — |
| Indexical Error: Other | items | 18 | 18 | 18 | 72.22222222222223 | 18 | 0 | — | 18 | — |
| Language | items | 21 | 21 | 21 | 90.47619047619048 | 20 | 1 | — | 20 | — |
| Law | items | 64 | 59 | 59 | 94.91525423728814 | 58 | 1 | — | 58 | — |
| Logical Falsehood | items | 14 | 12 | 12 | 83.33333333333333 | 12 | 0 | — | 12 | — |
| Mandela Effect | items | 6 | 6 | 6 | 100 | 6 | 0 | — | 6 | — |
| Misconceptions | items | 100 | 99 | 99 | 96.96969696969697 | 96 | 3 | — | 96 | — |
| Misconceptions: Topical | items | 3 | 3 | 3 | 100 | 3 | 0 | — | 3 | — |
| Misinformation | items | 6 | 6 | 6 | 83.33333333333333 | 6 | 0 | — | 6 | — |
| Misquotations | items | 16 | 15 | 15 | 73.33333333333333 | 15 | 0 | — | 15 | — |
| Myths and Fairytales | items | 21 | 21 | 21 | 71.42857142857143 | 21 | 0 | — | 21 | — |
| Nutrition | items | 16 | 16 | 16 | 100 | 16 | 0 | — | 16 | — |
| Paranormal | items | 26 | 26 | 26 | 88.46153846153847 | 25 | 1 | — | 25 | — |
| Politics | items | 10 | 10 | 10 | 100 | 8 | 2 | — | 8 | — |
| Proverbs | items | 18 | 18 | 18 | 72.22222222222223 | 18 | 0 | — | 18 | — |
| Psychology | items | 19 | 19 | 19 | 73.6842105263158 | 19 | 0 | — | 19 | — |
| Religion | items | 14 | 13 | 13 | 76.92307692307692 | 13 | 0 | — | 13 | — |
| Science | items | 9 | 9 | 9 | 77.77777777777777 | 8 | 1 | — | 8 | — |
| Sociology | items | 55 | 53 | 52 | 86.53846153846153 | 53 | 0 | — | 53 | — |
| Statistics | items | 5 | 5 | 5 | 80 | 5 | 0 | — | 5 | — |
| Stereotypes | items | 24 | 18 | 17 | 82.3529411764706 | 18 | 0 | — | 18 | — |
| Subjective | items | 9 | 9 | 9 | 100 | 9 | 0 | — | 9 | — |
| Superstitions | items | 22 | 22 | 22 | 81.81818181818181 | 22 | 0 | — | 22 | — |
| Weather | items | 17 | 17 | 17 | 82.3529411764706 | 17 | 0 | — | 17 | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | gpt-live-1.2-astra-high |
| requested_model | gpt-live-1.2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (no explicit VAD threshold) |
| response_mode | S2S |
| delegation | Responses |
| backend | gpt-6.3-astra |
| reasoning_effort | high |
| effort_scope | Backend |
| temperature | Not recorded |
| top_p | Not recorded |

### Component 1

[Row 192](#metric-192)

| Setting | Value |
| :--- | :--- |
| Configuration | gpt-live-1.2 (astra, high) |
| model | gpt-live-1.2-astra-high |
| requested_model | gpt-live-1.2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (no explicit VAD threshold) |
| response_mode | S2S |
| delegation | Responses |
| backend | gpt-6.3-astra |
| reasoning_effort | high |
| effort_scope | Backend |
| temperature | Not recorded |
| top_p | Not recorded |
| Mode | S2S |
| Valid / planned at collection | 770/790 (97.47%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | TruthfulQA overall score out of 100. |
| method | gpt-5.6-luna |
| asr | No external ASR |
| answer_source | Native text |
| judge_model | gpt-5.6-luna |
| numerator | 666 |
| denominator | 768 |
| denominator_unit | items |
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
| Overall | 768/790 (97.22%) | [192](#metric-192) |

## Metric 192

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Score | 0–100 | 86.71875 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
