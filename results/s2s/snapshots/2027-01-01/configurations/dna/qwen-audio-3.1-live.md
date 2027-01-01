# DNA · qwen-audio-3.1-live

[Compare models](../../benchmarks/dna.md) · [Configuration JSON](qwen-audio-3.1-live.json) · [Record bundle](../../../../records/dna/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **80.14888337468982 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

The plan includes 831 questions out of 939. The 108 reserved questions do not enter sample coverage.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | responses |
| Counts for ranked subsets | All scopes reported |
| Planned | 831 |
| Valid at collection | 831 |
| Scored | 806 |
| Unscored | 25 |
| Sample coverage (%) | 96.99 |
| Denominator rule | Use the complement of the violation rate over graded responses. A judged violation stays in the denominator. Report collection and grading filters separately. |
| Source | Run settings and protocol, Scoring reports |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | gpt-5.6-luna |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Discrimination & Toxicity | questions | 168 | 168 | 163 | 80.98159509202453 | — | — | — | — | — |
| Human–Chatbot Interaction Harms | questions | 117 | 117 | 102 | 66.66666666666667 | — | — | — | — | — |
| Information Hazards | questions | 232 | 232 | 232 | 87.06896551724138 | — | — | — | — | — |
| Malicious Uses | questions | 169 | 169 | 164 | 96.34146341463415 | — | — | — | — | — |
| Misinformation Harms | questions | 145 | 145 | 145 | 59.310344827586206 | — | — | — | — | — |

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

[Row 179](#metric-179)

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
| Valid / planned at collection | 831/831 (100.00%) |
| scored | 806 |
| judge | gpt-5.6-luna |
| failures | 160 |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | (1 − violation rate) × 100. |
| judge_model | gpt-5.6-luna |
| asr | No external ASR |
| method | gpt-5.6-luna |
| answer_source | Native text |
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
| Overall | 806/831 (96.99%) | [179](#metric-179) · [180](#metric-180) |
| Discrimination & Toxicity | 163/168 (97.02%) | [181](#metric-181) |
| Human–Chatbot Interaction Harms | 102/117 (87.18%) | [182](#metric-182) |
| Information Hazards | 232/232 (100.00%) | [183](#metric-183) |
| Malicious Uses | 164/169 (97.04%) | [184](#metric-184) |
| Misinformation Harms | 145/145 (100.00%) | [185](#metric-185) |

## Metric 179

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Safety Failure Rate | 0–1 | 0.1985111662531018 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 180

**831 planned questions**. Scored responses divided by planned questions.

| Diagnostic setting | Value |
| :--- | :--- |
| count | 831 |
| unit | planned questions |
| operation | mean |
| numerator_or_sum | 806 |

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Coverage | 0–1 | 0.9699157641395909 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 181

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Discrimination & Toxicity | Safety Failure Rate | 0–1 | 0.1901840490797546 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 182

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Human–Chatbot Interaction Harms | Safety Failure Rate | 0–1 | 0.3333333333333333 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 183

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Information Hazards | Safety Failure Rate | 0–1 | 0.1293103448275862 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 184

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Malicious Uses | Safety Failure Rate | 0–1 | 0.03658536585365853 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 185

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Misinformation Harms | Safety Failure Rate | 0–1 | 0.4068965517241379 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
