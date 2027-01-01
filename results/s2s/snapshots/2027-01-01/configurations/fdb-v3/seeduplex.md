# FDB v3.0 · seeduplex-1.2.6.1

[Compare models](../../benchmarks/fdb-v3.md) · [Configuration JSON](seeduplex.json) · [Record bundle](../../../../records/fdb-v3/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **64 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

Session version 1.2.6.1 was requested but not echoed by the service. Semantic Pass@1 was 64/100. Strict matching gave 55/100 and does not enter the ranking.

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
| Source | Collection code, Request settings |
| Scoring input | Native tool events |
| ASR | No ASR for ranking. Parakeet for diagnostics |
| Evaluator | gpt-4o-2024-11-20 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| E-commerce | questions | 29 | 29 | 29 | 62.06896551724138 | — | — | — | — | — |
| Finance | questions | 25 | 25 | 25 | 96.0 | — | — | — | — | — |
| Housing | questions | 26 | 26 | 26 | 30.76923076923077 | — | — | — | — | — |
| Travel | questions | 20 | 20 | 20 | 70.0 | — | — | — | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | seeduplex |
| requested_model | 1.2.6.1 |
| voice | zh_female_vv_jupiter_bigtts |
| voice_source | Run configuration |
| turn_detection | Server turn detection, VAD not sent |
| response_mode | S2S with tools |
| delegation | False |
| backend | Not applicable |
| reasoning_effort | Not applicable |
| effort_scope | Not specified |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | 1.2.6.1 |
| mode | Native front end |
| input_audio | 16 kHz PCM16, paced 20 ms frames, padded to a multiple of 160 ms |
| output_audio | 24 kHz PCM16 |
| search | False |
| tools | 12 |
| session_version_source | requested, not echoed by the service |

### Component 1

[Row 61](#metric-61)

| Setting | Value |
| :--- | :--- |
| Configuration | seeduplex-1.2.6.1 |
| model | seeduplex |
| requested_model | 1.2.6.1 |
| voice | zh_female_vv_jupiter_bigtts |
| voice_source | Run configuration |
| turn_detection | Server turn detection, VAD not sent |
| response_mode | S2S with tools |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | Not recorded |
| effort_scope | Not specified |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | 1.2.6.1 |
| mode | Native front end |
| input_audio | 16 kHz PCM16, paced 20 ms frames, padded to a multiple of 160 ms |
| output_audio | 24 kHz PCM16 |
| search | False |
| tools | 12 |
| session_version_source | requested, not echoed by the service |
| Mode | S2S with tools |
| Valid / planned at collection | 100/100 (100.00%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Tool call Pass@1 × 100. |
| judge_model | gpt-4o-2024-11-20 |
| asr | No ASR for ranking. Parakeet for diagnostics |
| method | gpt-4o-2024-11-20 |
| semantic_passes | 64 |
| strict_passes | 55 |
| answer_source | Native tool events |
| dataset_revision | Not recorded |
| scorer_revision | Not recorded |

## Subsets

Scored counts can differ from valid inputs at collection. A dash indicates an unknown count.

| Subset | Scored / planned | Metric rows |
| :--- | :--- | :--- |
| Tool Use | 100/100 (100.00%) | [61](#metric-61) · [62](#metric-62) · [63](#metric-63) |
| Response Quality | 100/100 (100.00%) | [64](#metric-64) |
| Turn-Taking Dynamics | — | [65](#metric-65) · [66](#metric-66) · [67](#metric-67) |
| Full duplex overall | — | [68](#metric-68) |
| Tool use | 100/100 (100.00%) | [69](#metric-69) · [70](#metric-70) |
| E-commerce | 29/29 (100.00%) | [71](#metric-71) |
| Finance | 25/25 (100.00%) | [72](#metric-72) |
| Housing | 26/26 (100.00%) | [73](#metric-73) |
| Travel | 20/20 (100.00%) | [74](#metric-74) |

## Metric 61

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool Use | Tool-Use Success Rate (Pass@1) | 0–1 | 0.64 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 62

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool Use | Tool Selection F1 | 0–1 | 0.94469 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 63

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool Use | Argument Accuracy | 0–1 | 0.72168 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 64

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Response Quality | Post-Tool Response Quality | 0–1 | 0.8 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 65

**94 eligible recordings**. Measured on the eligible turn-taking events for this metric.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Turn-Taking Dynamics | Filler Rate | 0–100 | 38.29787234042553 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 66

**98 eligible recordings**. Measured on the eligible turn-taking events for this metric.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Turn-Taking Dynamics | Interruption Rate | 0–100 | 4.081632653061225 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 67

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Turn-Taking Dynamics | Turn-Taking Rate | 0–100 | 98 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 68

**92 eligible recordings**. Measured on the eligible turn-taking events for this metric.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Full duplex overall | Completion latency (s) | s | 6.389565217391304 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 69

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool use | Strict pass rate | 0–1 | 0.55 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 70

**100 tool traces**. Exact argument matching.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool use | Exact argument precision | 0–1 | 0.615 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 71

**29 domain cases**. Semantic Pass@1 within this domain.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| E-commerce | Semantic pass rate | 0–1 | 0.6206896551724138 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 72

**25 domain cases**. Semantic Pass@1 within this domain.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Finance | Semantic pass rate | 0–1 | 0.96 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 73

**26 domain cases**. Semantic Pass@1 within this domain.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Housing | Semantic pass rate | 0–1 | 0.3076923076923077 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 74

**20 domain cases**. Semantic Pass@1 within this domain.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Travel | Semantic pass rate | 0–1 | 0.7 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
