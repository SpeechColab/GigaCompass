# FDB v3.0 · gpt-live-1.2 (astra, high)

[Compare models](../../benchmarks/fdb-v3.md) · [Configuration JSON](gpt-live-1.2-astra-high.json) · [Record bundle](../../../../records/fdb-v3/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **50 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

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
| Source | Session receipts, collection manifests and scoring reports |
| Scoring input | Native tool events |
| ASR | No ASR for ranking. Parakeet TDT 0.6B v2 for diagnostics |
| Evaluator | gpt-4o-2024-11-20 |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 100 |
| Not delegated | 0 |
| Confirmed by receipt | 100 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| E-commerce | questions | 29 | 29 | 29 | 44.82758620689656 | — | — | — | — | — |
| Finance | questions | 25 | 25 | 25 | 76 | — | — | — | — | — |
| Housing | questions | 26 | 26 | 26 | 30.76923076923077 | — | — | — | — | — |
| Travel | questions | 20 | 20 | 20 | 50 | — | — | — | — | — |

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
| response_mode | S2S with tools |
| delegation | Responses |
| backend | gpt-6.3-astra |
| reasoning_effort | high |
| effort_scope | Backend |
| temperature | Not recorded |
| top_p | Not recorded |

### Component 1

[Row 61](#metric-61)

| Setting | Value |
| :--- | :--- |
| Configuration | gpt-live-1.2 (astra, high) |
| model | gpt-live-1.2-astra-high |
| requested_model | gpt-live-1.2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (no explicit VAD threshold) |
| response_mode | S2S with tools |
| delegation | Responses |
| backend | gpt-6.3-astra |
| reasoning_effort | high |
| effort_scope | Backend |
| temperature | Not recorded |
| top_p | Not recorded |
| Mode | S2S with tools |
| Valid / planned at collection | 100/100 (100.00%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Tool call Pass@1 × 100. |
| method | gpt-4o-2024-11-20 |
| asr | No ASR for ranking. Parakeet TDT 0.6B v2 for diagnostics |
| answer_source | Native tool events |
| judge_model | gpt-4o-2024-11-20 |
| semantic_passes | 50 |
| strict_passes | 36 |
| dataset_revision | Not recorded |
| scorer_revision | Not recorded |

## Subsets

Scored counts can differ from valid inputs at collection. A dash indicates an unknown count.

| Subset | Scored / planned | Metric rows |
| :--- | :--- | :--- |
| Tool Use | 100/100 (100.00%) | [61](#metric-61) · [62](#metric-62) · [63](#metric-63) |
| Response Quality | 100/100 (100.00%) | [64](#metric-64) |
| Turn-Taking Dynamics | 100/100 (100.00%) | [65](#metric-65) · [66](#metric-66) · [67](#metric-67) |
| Full duplex overall | 44/100 (44.00%) | [68](#metric-68) |
| Tool use | 100/100 (100.00%) | [69](#metric-69) · [70](#metric-70) |
| E-commerce | 29/29 (100.00%) | [71](#metric-71) |
| Finance | 25/25 (100.00%) | [72](#metric-72) |
| Housing | 26/26 (100.00%) | [73](#metric-73) |
| Travel | 20/20 (100.00%) | [74](#metric-74) |

## Metric 61

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool Use | Tool-Use Success Rate (Pass@1) | 0–1 | 0.5 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 62

**100 recordings**. Task recordings for this metric.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool Use | Tool Selection F1 | 0–1 | 0.86925 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 63

**100 recordings**. Task recordings for this metric.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool Use | Argument Accuracy | 0–1 | 0.62834 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 64

**100 recordings**. Task recordings for this metric.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Response Quality | Post-Tool Response Quality | 0–1 | 0.71 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 65

**44 recordings**. Exclude 56 early responses.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Turn-Taking Dynamics | Filler Rate | 0–100 | 97.72727272727273 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 66

**100 recordings**. Task recordings for this metric.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Turn-Taking Dynamics | Interruption Rate | 0–100 | 56.00000000000001 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 67

**100 recordings**. Task recordings for this metric.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Turn-Taking Dynamics | Turn-Taking Rate | 0–100 | 100 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 68

**44 recordings**. Exclude 56 early responses.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Full duplex overall | Completion latency (s) | s | 9.912727272727272 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 69

**100 recordings**. Task recordings for this metric.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool use | Strict pass rate | 0–1 | 0.36 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 70

**100 recordings**. Task recordings for this metric.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool use | Exact argument precision | 0–1 | 0.51333 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 71

**29 recordings**. Task recordings for this metric.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| E-commerce | Semantic pass rate | 0–1 | 0.4482758620689655 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 72

**25 recordings**. Task recordings for this metric.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Finance | Semantic pass rate | 0–1 | 0.76 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 73

**26 recordings**. Task recordings for this metric.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Housing | Semantic pass rate | 0–1 | 0.3076923076923077 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 74

**20 recordings**. Task recordings for this metric.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Travel | Semantic pass rate | 0–1 | 0.5 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
