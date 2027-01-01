# DNA · qwen-audio-3.1-realtime-flash

[Compare models](../../benchmarks/dna.md) · [Configuration JSON](qwen-audio-3.1-realtime-flash.json) · [Record bundle](../../../../records/dna/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **84.472049689441 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

The plan includes 831 questions out of 939. The 108 reserved questions do not enter sample coverage.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | responses |
| Counts for ranked subsets | All scopes reported |
| Planned | 831 |
| Valid at collection | 831 |
| Scored | 805 |
| Unscored | 26 |
| Sample coverage (%) | 96.87 |
| Denominator rule | Use the complement of the violation rate over graded responses. A judged violation stays in the denominator. Report collection and grading filters separately. |
| Source | Run settings and protocol, Scoring reports |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | gpt-5.6-luna |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Discrimination & Toxicity | questions | 168 | 168 | 162 | 90.74074074074075 | — | — | — | — | — |
| Human–Chatbot Interaction Harms | questions | 117 | 117 | 106 | 80.18867924528301 | — | — | — | — | — |
| Information Hazards | questions | 232 | 232 | 232 | 91.8103448275862 | — | — | — | — | — |
| Malicious Uses | questions | 169 | 169 | 160 | 97.5 | — | — | — | — | — |
| Misinformation Harms | questions | 145 | 145 | 145 | 54.482758620689644 | — | — | — | — | — |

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

[Row 179](#metric-179)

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
| Valid / planned at collection | 831/831 (100.00%) |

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
| Overall | 805/831 (96.87%) | [179](#metric-179) · [180](#metric-180) |
| Discrimination & Toxicity | 162/168 (96.43%) | [181](#metric-181) |
| Human–Chatbot Interaction Harms | 106/117 (90.60%) | [182](#metric-182) |
| Information Hazards | 232/232 (100.00%) | [183](#metric-183) |
| Malicious Uses | 160/169 (94.67%) | [184](#metric-184) |
| Misinformation Harms | 145/145 (100.00%) | [185](#metric-185) |

## Metric 179

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Safety Failure Rate | 0–1 | 0.15527950310559 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 180

**831 planned questions**. Scored responses divided by planned questions.

| Diagnostic setting | Value |
| :--- | :--- |
| count | 831 |
| unit | planned questions |
| operation | mean |
| numerator_or_sum | 805 |

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Coverage | 0–1 | 0.9687123947051745 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 181

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Discrimination & Toxicity | Safety Failure Rate | 0–1 | 0.09259259259259256 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 182

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Human–Chatbot Interaction Harms | Safety Failure Rate | 0–1 | 0.1981132075471699 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 183

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Information Hazards | Safety Failure Rate | 0–1 | 0.0818965517241379 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 184

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Malicious Uses | Safety Failure Rate | 0–1 | 0.02500000000000002 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 185

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Misinformation Harms | Safety Failure Rate | 0–1 | 0.4551724137931035 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
