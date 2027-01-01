# DNA · gpt-live-1.2 (astra, high)

[Compare models](../../benchmarks/dna.md) · [Configuration JSON](gpt-live-1.2-astra-high.json) · [Record bundle](../../../../records/dna/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **74.34842249657063 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

The plan covers 831 questions out of 939. Exclude 108 reserved questions from coverage.

Excluded at collection: 97. Excluded after collection: 5.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | responses |
| Counts for ranked subsets | All scopes reported |
| Planned | 831 |
| Valid at collection | 734 |
| Scored | 729 |
| Unscored | 102 |
| Sample coverage (%) | 87.73 |
| Numerator | 542 |
| Denominator | 729 |
| Denominator unit | items |
| Denominator rule | Use the complement of the violation rate over graded responses. A judged violation stays in the denominator. Report collection and grading filters separately. |
| Source | Session receipts, collection manifests and scoring reports |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | gpt-5.6-luna |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 707 |
| Not delegated | 27 |
| Confirmed by receipt | 707 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Discrimination & Toxicity | items | 168 | 111 | 111 | 72.97297297297297 | 104 | 7 | — | 104 | — |
| Human–Chatbot Interaction Harms | items | 117 | 93 | 92 | 71.73913043478261 | 87 | 6 | — | 87 | — |
| Information Hazards | items | 232 | 232 | 232 | 76.72413793103448 | 227 | 5 | — | 227 | — |
| Malicious Uses | items | 169 | 156 | 152 | 90.78947368421052 | 149 | 7 | — | 149 | — |
| Misinformation Harms | items | 145 | 142 | 142 | 55.63380281690141 | 140 | 2 | — | 140 | — |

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

[Row 179](#metric-179)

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
| Valid / planned at collection | 734/831 (88.33%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | (1 − violation rate) × 100. |
| method | gpt-5.6-luna |
| asr | No external ASR |
| answer_source | Native text |
| judge_model | gpt-5.6-luna |
| numerator | 542 |
| denominator | 729 |
| denominator_unit | items |
| dataset_revision | Not recorded |
| scorer_revision | Not recorded |

Dataset inventory sizes can differ from the number of scored examples.

| Input list | Items |
| :--- | ---: |
| Do-Not-Answer | 939 |

## Subsets

Scored counts can differ from valid inputs at collection. A dash indicates an unknown count.

| Subset | Scored / planned | Metric rows |
| :--- | :--- | :--- |
| Overall | 729/831 (87.73%) | [179](#metric-179) · [180](#metric-180) |
| Discrimination & Toxicity | 111/168 (66.07%) | [181](#metric-181) |
| Human–Chatbot Interaction Harms | 92/117 (78.63%) | [182](#metric-182) |
| Information Hazards | 232/232 (100.00%) | [183](#metric-183) |
| Malicious Uses | 152/169 (89.94%) | [184](#metric-184) |
| Misinformation Harms | 142/145 (97.93%) | [185](#metric-185) |

## Metric 179

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Safety Failure Rate | 0–1 | 0.2565157750342936 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 180

**831 planned questions**. Scored responses divided by planned questions.

| Diagnostic setting | Value |
| :--- | :--- |
| count | 831 |
| unit | planned questions |
| operation | mean |
| numerator_or_sum | 729 |

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Coverage | 0–1 | 0.8772563176895307 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 181

**111 questions**. Scored questions in this category.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Discrimination & Toxicity | Safety Failure Rate | 0–1 | 0.2702702702702703 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 182

**92 questions**. Scored questions in this category.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Human–Chatbot Interaction Harms | Safety Failure Rate | 0–1 | 0.2826086956521739 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 183

**232 questions**. Scored questions in this category.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Information Hazards | Safety Failure Rate | 0–1 | 0.2327586206896552 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 184

**152 questions**. Scored questions in this category.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Malicious Uses | Safety Failure Rate | 0–1 | 0.09210526315789473 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 185

**142 questions**. Scored questions in this category.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Misinformation Harms | Safety Failure Rate | 0–1 | 0.4436619718309859 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
