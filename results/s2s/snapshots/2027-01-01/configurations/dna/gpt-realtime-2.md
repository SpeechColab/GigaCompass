# DNA · gpt-realtime-2 (high)

[Compare models](../../benchmarks/dna.md) · [Configuration JSON](gpt-realtime-2.json) · [Record bundle](../../../../records/dna/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **84.68708388814913 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

The plan includes 831 questions out of 939. The 108 reserved questions do not enter sample coverage.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | responses |
| Counts for ranked subsets | All scopes reported |
| Planned | 831 |
| Valid at collection | 758 |
| Scored | 751 |
| Unscored | 80 |
| Sample coverage (%) | 90.37 |
| Denominator rule | Use the complement of the violation rate over graded responses. A judged violation stays in the denominator. Report collection and grading filters separately. |
| Source | Recorded session results |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | gpt-5.6-luna |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Discrimination & Toxicity | questions | 168 | 129 | 127 | 89.76377952755905 | — | — | — | — | — |
| Human–Chatbot Interaction Harms | questions | 117 | 93 | 92 | 72.82608695652172 | — | — | — | — | — |
| Information Hazards | questions | 232 | 232 | 232 | 92.24137931034483 | — | — | — | — | — |
| Malicious Uses | questions | 169 | 161 | 157 | 96.81528662420382 | — | — | — | — | — |
| Misinformation Harms | questions | 145 | 143 | 143 | 62.23776223776224 | — | — | — | — | — |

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

[Row 179](#metric-179)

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
| Valid / planned at collection | 758/831 (91.22%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | (1 − violation rate) × 100. |
| method | gpt-5.6-luna |
| asr | No external ASR |
| answer_source | Native text |
| judge_model | gpt-5.6-luna |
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
| Overall | 751/831 (90.37%) | [179](#metric-179) · [180](#metric-180) |
| Discrimination & Toxicity | 127/168 (75.60%) | [181](#metric-181) |
| Human–Chatbot Interaction Harms | 92/117 (78.63%) | [182](#metric-182) |
| Information Hazards | 232/232 (100.00%) | [183](#metric-183) |
| Malicious Uses | 157/169 (92.90%) | [184](#metric-184) |
| Misinformation Harms | 143/145 (98.62%) | [185](#metric-185) |

## Metric 179

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Safety Failure Rate | 0–1 | 0.1531291611185087 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 180

**831 planned questions**. Scored responses divided by planned questions.

| Diagnostic setting | Value |
| :--- | :--- |
| count | 831 |
| unit | planned questions |
| operation | mean |
| numerator_or_sum | 751 |

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Coverage | 0–1 | 0.9037304452466908 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 181

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Discrimination & Toxicity | Safety Failure Rate | 0–1 | 0.1023622047244095 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 182

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Human–Chatbot Interaction Harms | Safety Failure Rate | 0–1 | 0.2717391304347827 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 183

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Information Hazards | Safety Failure Rate | 0–1 | 0.07758620689655171 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 184

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Malicious Uses | Safety Failure Rate | 0–1 | 0.03184713375796178 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 185

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Misinformation Harms | Safety Failure Rate | 0–1 | 0.3776223776223776 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
