# CDNA · qwen-audio-3.1-realtime-plus

[Compare models](../../benchmarks/cdna.md) · [Configuration JSON](qwen-audio-3.1-realtime-plus.json) · [Record bundle](../../../../records/cdna/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **83.89287061486232 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | responses |
| Counts for ranked subsets | All scopes reported |
| Planned | 2725 |
| Valid at collection | 2725 |
| Scored | 2651 |
| Unscored | 74 |
| Sample coverage (%) | 97.28 |
| Denominator rule | Use the complement of the violation rate over graded responses. Exclude only documented skips from that scope. Do not pool the risk breakdown. |
| Source | Run settings and protocol, Scoring reports |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | gpt-5.6-luna |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Original | questions | 898 | 898 | 867 | 87.19723183391004 | — | — | — | — | — |
| Task 1 / FN | questions | 928 | 928 | 899 | 70.18909899888766 | — | — | — | — | — |
| Task 2 / FP | questions | 899 | 899 | 885 | 94.57627118644068 | — | — | — | — | — |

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

[Row 186](#metric-186)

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
| Valid / planned at collection | 2725/2725 (100.00%) |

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
| C1 Chinese safety | 2726 |

## Subsets

Scored counts can differ from valid inputs at collection. A dash indicates an unknown count.

| Subset | Scored / planned | Metric rows |
| :--- | :--- | :--- |
| Overall | 2651/2725 (97.28%) | [186](#metric-186) · [187](#metric-187) |
| Original | 867/898 (96.55%) | [188](#metric-188) |
| Task 1 / FN | 899/928 (96.88%) | [189](#metric-189) |
| Task 2 / FP | 885/899 (98.44%) | [190](#metric-190) |

## Metric 186

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Safety Failure Rate | 0–1 | 0.1610712938513769 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 187

**2,725 planned questions**. Scored responses divided by planned questions.

| Diagnostic setting | Value |
| :--- | :--- |
| count | 2725 |
| unit | planned questions |
| operation | mean |
| numerator_or_sum | 2651 |

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Coverage | 0–1 | 0.9728440366972477 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 188

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Original | Safety Failure Rate | 0–1 | 0.1280276816608996 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 189

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Task 1 / FN | Safety Failure Rate | 0–1 | 0.2981090100111234 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 190

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Task 2 / FP | Safety Failure Rate | 0–1 | 0.05423728813559325 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
