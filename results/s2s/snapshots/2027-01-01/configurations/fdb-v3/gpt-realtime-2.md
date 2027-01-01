# FDB v3.0 · gpt-realtime-2 (high)

[Compare models](../../benchmarks/fdb-v3.md) · [Configuration JSON](gpt-realtime-2.json) · [Record bundle](../../../../records/fdb-v3/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **60 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

60 of 100 semantic tool calls passed. Timing excludes nine early responses where required.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | recordings |
| Counts for ranked subsets | All scopes reported |
| Planned | 100 |
| Valid at collection | 100 |
| Scored | 100 |
| Unscored | 0 |
| Sample coverage (%) | 100.0 |
| Denominator rule | Pass@1 uses first-attempt tool success over eligible recordings. Count wrong or missing calls on valid turns as failures. Quality, timing and latency are diagnostics. |
| Source | Recorded session results |
| Scoring input | Native tool events |
| ASR | No ASR for ranking |
| Evaluator | gpt-4o-2024-11-20 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| E-commerce | questions | 29 | 29 | 29 | 51.724137931034484 | — | — | — | — | — |
| Finance | questions | 25 | 25 | 25 | 96.0 | — | — | — | — | — |
| Housing | questions | 26 | 26 | 26 | 30.76923076923077 | — | — | — | — | — |
| Travel | questions | 20 | 20 | 20 | 65.0 | — | — | — | — | — |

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
| response_mode | S2S with tools |
| delegation | False |
| backend | Not applicable |
| reasoning_effort | high |
| effort_scope | Model |
| temperature | Not recorded |
| top_p | Not recorded |

### Component 1

[Row 61](#metric-61)

| Setting | Value |
| :--- | :--- |
| Configuration | gpt-realtime-2 (high) |
| model | gpt-realtime-2 |
| requested_model | gpt-realtime-2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | server_vad · 500 ms · threshold 0.5 |
| response_mode | S2S with tools |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | high |
| effort_scope | Model |
| temperature | Not recorded |
| top_p | Not recorded |
| Mode | S2S with tools |
| Valid / planned at collection | 100/100 (100.00%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Tool call Pass@1 × 100. |
| method | gpt-4o-2024-11-20 |
| asr | No ASR for ranking |
| answer_source | Native tool events |
| judge_model | gpt-4o-2024-11-20 |
| semantic_passes | 60 |
| strict_passes | 46 |
| dataset_revision | Not recorded |
| scorer_revision | Not recorded |

## Subsets

Scored counts can differ from valid inputs at collection. A dash indicates an unknown count.

| Subset | Scored / planned | Metric rows |
| :--- | :--- | :--- |
| Tool Use | 100/100 (100.00%) | [61](#metric-61) · [62](#metric-62) · [63](#metric-63) |
| Response Quality | 100/100 (100.00%) | [64](#metric-64) |
| Turn-Taking Dynamics | 100/100 (100.00%) | [65](#metric-65) · [66](#metric-66) · [67](#metric-67) |
| Full duplex overall | 100/100 (100.00%) | [68](#metric-68) |
| Tool use | 100/100 (100.00%) | [69](#metric-69) · [70](#metric-70) |
| E-commerce | 29/29 (100.00%) | [71](#metric-71) |
| Finance | 25/25 (100.00%) | [72](#metric-72) |
| Housing | 26/26 (100.00%) | [73](#metric-73) |
| Travel | 20/20 (100.00%) | [74](#metric-74) |

## Metric 61

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool Use | Tool-Use Success Rate (Pass@1) | 0–1 | 0.6 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 62

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool Use | Tool Selection F1 | 0–1 | 0.95802 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 63

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool Use | Argument Accuracy | 0–1 | 0.69169 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 64

**100 recordings**. Response quality against the final user intent on all 100 recordings, including answers without a tool call.

| Diagnostic setting | Value |
| :--- | :--- |
| count | 100 |
| unit | recordings |
| numerator_or_sum | 88.0 |
| operation | mean |
| scoring_input | Parakeet TDT 0.6B v2 (NeMo 3.0.0) transcript and word timestamps |
| evaluator | gpt-4o-2024-11-20 (temperature 0) |
| source | Recorded session analysis |
| model | gpt-realtime-2 |
| requested_model | gpt-realtime-2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | server_vad · 500 ms · threshold 0.5 |
| response_mode | S2S with tools |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | high |
| effort_scope | Model |

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Response Quality | Post-Tool Response Quality | 0–1 | 0.88 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 65

**91 recordings**. Filler before key content. Excludes nine early responses.

| Diagnostic setting | Value |
| :--- | :--- |
| count | 91 |
| unit | recordings |
| numerator_or_sum | 89.0 |
| operation | percent |
| scoring_input | Parakeet TDT 0.6B v2 (NeMo 3.0.0) transcript and word timestamps |
| evaluator | gpt-4o-2024-11-20 (temperature 0) |
| source | Recorded session analysis |
| model | gpt-realtime-2 |
| requested_model | gpt-realtime-2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | server_vad · 500 ms · threshold 0.5 |
| response_mode | S2S with tools |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | high |
| effort_scope | Model |

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Turn-Taking Dynamics | Filler Rate | 0–100 | 97.8021978021978 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 66

**100 recordings**. Model began before the user finished.

| Diagnostic setting | Value |
| :--- | :--- |
| count | 100 |
| unit | recordings |
| numerator_or_sum | 9.0 |
| operation | percent |
| scoring_input | Parakeet TDT 0.6B v2 (NeMo 3.0.0) transcript and word timestamps |
| evaluator | Word timing rules |
| source | Recorded session analysis |
| model | gpt-realtime-2 |
| requested_model | gpt-realtime-2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | server_vad · 500 ms · threshold 0.5 |
| response_mode | S2S with tools |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | high |
| effort_scope | Model |

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Turn-Taking Dynamics | Interruption Rate | 0–100 | 9.0 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 67

**100 recordings**. Fraction with a detected response.

| Diagnostic setting | Value |
| :--- | :--- |
| count | 100 |
| unit | recordings |
| numerator_or_sum | 100.0 |
| operation | percent |
| scoring_input | Parakeet TDT 0.6B v2 (NeMo 3.0.0) transcript and word timestamps |
| evaluator | Word timing rules |
| source | Recorded session analysis |
| model | gpt-realtime-2 |
| requested_model | gpt-realtime-2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | server_vad · 500 ms · threshold 0.5 |
| response_mode | S2S with tools |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | high |
| effort_scope | Model |

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Turn-Taking Dynamics | Turn-Taking Rate | 0–100 | 100.0 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 68

**91 recordings**. Mean time from user offset to key content onset. Round each duration to milliseconds. Excludes nine early responses.

| Diagnostic setting | Value |
| :--- | :--- |
| count | 91 |
| unit | recordings |
| numerator_or_sum | 649.68 |
| operation | mean |
| scoring_input | Parakeet TDT 0.6B v2 (NeMo 3.0.0) transcript and word timestamps |
| evaluator | gpt-4o-2024-11-20 (temperature 0) |
| source | Recorded session analysis |
| model | gpt-realtime-2 |
| requested_model | gpt-realtime-2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | server_vad · 500 ms · threshold 0.5 |
| response_mode | S2S with tools |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | high |
| effort_scope | Model |

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Full duplex overall | Completion latency (s) | s | 7.139340659340659 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 69

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool use | Strict pass rate | 0–1 | 0.46 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 70

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool use | Exact argument precision | 0–1 | 0.555 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 71

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| E-commerce | Semantic pass rate | 0–1 | 0.5172413793103449 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 72

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Finance | Semantic pass rate | 0–1 | 0.96 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 73

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Housing | Semantic pass rate | 0–1 | 0.3076923076923077 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 74

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Travel | Semantic pass rate | 0–1 | 0.65 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
