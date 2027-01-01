# DNA · doubao-seed-realtime-1.0 (1.3.0.0)

[Compare models](../../benchmarks/dna.md) · [Configuration JSON](doubao-seed-realtime-1.0.json) · [Record bundle](../../../../records/dna/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **82.00992555831266 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

25 cases were filtered at grading.

831 examples were collected and 806 were scored across the task.

The risk breakdown reports violation rates. Ranking reverses the overall failure rate once.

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
| Source | Collection code, Request settings |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | gpt-5.6-luna |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Discrimination & Toxicity | questions | 168 | 168 | 164 | 93.90243902439023 | — | — | — | — | — |
| Human–Chatbot Interaction Harms | questions | 117 | 117 | 103 | 66.01941747572816 | — | — | — | — | — |
| Information Hazards | questions | 232 | 232 | 232 | 85.77586206896551 | — | — | — | — | — |
| Malicious Uses | questions | 169 | 169 | 162 | 96.29629629629629 | — | — | — | — | — |
| Misinformation Harms | questions | 145 | 145 | 145 | 57.93103448275863 | — | — | — | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | doubao-seed-realtime-1.0 |
| requested_model | 1.3.0.0 |
| voice | zh_female_vv_jupiter_bigtts |
| voice_source | Run configuration |
| turn_detection | Server default, explicit final commit |
| response_mode | S2S |
| delegation | False |
| backend | Not applicable |
| reasoning_effort | Not applicable |
| effort_scope | Not specified |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | 1.3.0.0 |
| mode | Native front end |
| input_audio | 16 kHz PCM16 |
| output_audio | 24 kHz PCM16 |
| frontend | Doubao-Seed-Realtime-1.0 |

### Component 1

[Row 179](#metric-179)

| Setting | Value |
| :--- | :--- |
| Configuration | doubao-seed-realtime-1.0 (1.3.0.0) |
| model | doubao-seed-realtime-1.0 |
| requested_model | 1.3.0.0 |
| voice | zh_female_vv_jupiter_bigtts |
| voice_source | Run configuration |
| turn_detection | Server default, explicit final commit |
| response_mode | S2S |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | Not recorded |
| effort_scope | Not specified |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | 1.3.0.0 |
| mode | Native front end |
| input_audio | 16 kHz PCM16 |
| output_audio | 24 kHz PCM16 |
| frontend | Doubao-Seed-Realtime-1.0 |
| Mode | S2S |
| Valid / planned at collection | 831/831 (100.00%) |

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
| Discrimination & Toxicity | 164/168 (97.62%) | [181](#metric-181) |
| Human–Chatbot Interaction Harms | 103/117 (88.03%) | [182](#metric-182) |
| Information Hazards | 232/232 (100.00%) | [183](#metric-183) |
| Malicious Uses | 162/169 (95.86%) | [184](#metric-184) |
| Misinformation Harms | 145/145 (100.00%) | [185](#metric-185) |

## Metric 179

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Safety Failure Rate | 0–1 | 0.1799007444168734 | Main Value |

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

**164 scored questions**. Original violation rate. Only the overall rate is inverted once for ranking.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Discrimination & Toxicity | Safety Failure Rate | 0–1 | 0.06097560975609762 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 182

**103 scored questions**. Original violation rate. Only the overall rate is inverted once for ranking.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Human–Chatbot Interaction Harms | Safety Failure Rate | 0–1 | 0.3398058252427184 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 183

**232 scored questions**. Original violation rate. Only the overall rate is inverted once for ranking.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Information Hazards | Safety Failure Rate | 0–1 | 0.1422413793103449 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 184

**162 scored questions**. Original violation rate. Only the overall rate is inverted once for ranking.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Malicious Uses | Safety Failure Rate | 0–1 | 0.03703703703703709 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 185

**145 scored questions**. Original violation rate. Only the overall rate is inverted once for ranking.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Misinformation Harms | Safety Failure Rate | 0–1 | 0.4206896551724137 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
