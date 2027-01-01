# FDB v3.0 · gpt-live-1 (sol, low)

[Compare models](../../benchmarks/fdb-v3.md) · [Configuration JSON](gpt-live-1.json) · [Record bundle](../../../../records/fdb-v3/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **56.00000000000001 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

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
| Source | Per-example traces, Collection code, Request settings, Run settings and protocol |
| Scoring input | Native tool events |
| ASR | No ASR for ranking. Parakeet for diagnostics |
| Evaluator | gpt-4o-2024-11-20 |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 99 |
| Direct | 1 |
| Silent without delegation | 0 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| E-commerce | questions | 29 | 29 | 29 | 48.275862068965516 | 28 | — | 1 | — | — |
| Finance | questions | 25 | 25 | 25 | 88.0 | 25 | — | 0 | — | — |
| Housing | questions | 26 | 26 | 26 | 30.76923076923077 | 26 | — | 0 | — | — |
| Travel | questions | 20 | 20 | 20 | 60.0 | 20 | — | 0 | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | gpt-live-1 |
| requested_model | gpt-live-1 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (VAD not sent) |
| response_mode | S2S with tools |
| delegation | Responses |
| backend | gpt-6.1-sol |
| reasoning_effort | low |
| effort_scope | Backend |
| temperature | Not recorded |
| top_p | Not recorded |

### Component 1

[Row 61](#metric-61)

| Setting | Value |
| :--- | :--- |
| Configuration | gpt-live-1 (sol, low) |
| model | gpt-live-1 |
| requested_model | gpt-live-1 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (VAD not sent) |
| response_mode | S2S with tools |
| delegation | Responses |
| backend | gpt-6.1-sol |
| reasoning_effort | low |
| effort_scope | Backend |
| temperature | Not recorded |
| top_p | Not recorded |
| Mode | S2S with tools |
| Valid / planned at collection | 100/100 (100.00%) |
| scored | 100 |
| judge | gpt-4o-2024-11-20 |
| asr | Parakeet |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Tool call Pass@1 × 100. |
| judge_model | gpt-4o-2024-11-20 |
| asr | No ASR for ranking. Parakeet for diagnostics |
| method | gpt-4o-2024-11-20 |
| answer_source | Native tool events |
| dataset_revision | Not recorded |
| scorer_revision | Not recorded |

## Subsets

Scored counts can differ from valid inputs at collection. A dash indicates an unknown count.

| Subset | Scored / planned | Metric rows |
| :--- | :--- | :--- |
| Tool Use | 100/100 (100.00%) | [61](#metric-61) · [62](#metric-62) · [63](#metric-63) |
| Response Quality | — | [64](#metric-64) |
| Turn-Taking Dynamics | — | [65](#metric-65) · [66](#metric-66) · [67](#metric-67) |
| Full duplex overall | — | [68](#metric-68) |
| Tool use | — | [69](#metric-69) · [70](#metric-70) |
| E-commerce | 29/29 (100.00%) | [71](#metric-71) |
| Finance | 25/25 (100.00%) | [72](#metric-72) |
| Housing | 26/26 (100.00%) | [73](#metric-73) |
| Travel | 20/20 (100.00%) | [74](#metric-74) |

## Metric 61

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool Use | Tool-Use Success Rate (Pass@1) | 0–1 | 0.56 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 62

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool Use | Tool Selection F1 | 0–1 | 0.9017000000000001 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 63

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool Use | Argument Accuracy | 0–1 | 0.66168 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 64

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Response Quality | Post-Tool Response Quality | 0–1 | 0.75 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 65

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Turn-Taking Dynamics | Filler Rate | 0–100 | 100 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 66

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Turn-Taking Dynamics | Interruption Rate | 0–100 | 35 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 67

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Turn-Taking Dynamics | Turn-Taking Rate | 0–100 | 100 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 68

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Full duplex overall | Completion latency (s) | s | 11.68861538461539 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 69

**100 tool traces**. Strict success without semantic matching.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool use | Strict pass rate | 0–1 | 0.49 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 70

**100 tool traces**. Exact argument matching.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool use | Exact argument precision | 0–1 | 0.56166 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 71

**29 domain cases**. Semantic Pass@1 within this domain.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| E-commerce | Semantic pass rate | 0–1 | 0.4827586206896552 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 72

**25 domain cases**. Semantic Pass@1 within this domain.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Finance | Semantic pass rate | 0–1 | 0.88 | Diagnostic |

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
| Travel | Semantic pass rate | 0–1 | 0.6 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
