# FDB v3.0 · moss-live-1.1-2026-12-03

[Compare models](../../benchmarks/fdb-v3.md) · [Configuration JSON](moss-live.json) · [Record bundle](../../../../records/fdb-v3/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **56.99999999999999 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

Semantic Pass@1 is 57/100. Strict matching (47/100) is diagnostic.

99 of 100 recordings had a response. One had no output. Estimated only for filler rate, interruption rate and task completion latency, using audio start events and Parakeet word timestamps. These diagnostics do not affect Pass@1.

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
| Source | Collection code |
| Scoring input | Native tool events |
| ASR | No ASR for ranking. Parakeet for diagnostics |
| Evaluator | gpt-4o-2024-11-20 |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 0 |
| Direct | 100 |
| Silent without delegation | 0 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| E-commerce | questions | 29 | 29 | 29 | 55.172413793103445 | 0 | — | 29 | — | — |
| Finance | questions | 25 | 25 | 25 | 92.0 | 0 | — | 25 | — | — |
| Housing | questions | 26 | 26 | 26 | 19.23076923076923 | 0 | — | 26 | — | — |
| Travel | questions | 20 | 20 | 20 | 65.0 | 0 | — | 20 | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | moss-live |
| requested_model | 1.1-2026-12-03 |
| voice | Not recorded |
| voice_source | Not specified or echoed |
| turn_detection | Not specified or echoed |
| response_mode | S2S with tools |
| delegation | Server-managed |
| backend | Not recorded |
| reasoning_effort | Managed by service, not echoed |
| effort_scope | Managed by service, not echoed |
| temperature | Not recorded |
| top_p | Not recorded |

### Component 1

[Row 61](#metric-61)

| Setting | Value |
| :--- | :--- |
| Configuration | moss-live-1.1-2026-12-03 |
| model | moss-live |
| requested_model | 1.1-2026-12-03 |
| voice | Not recorded |
| voice_source | Not specified or echoed |
| turn_detection | Not specified or echoed |
| response_mode | S2S with tools |
| delegation | Server-managed |
| backend | Not recorded |
| reasoning_effort | Not recorded |
| effort_scope | Managed by service, not echoed |
| temperature | Not recorded |
| top_p | Not recorded |
| Mode | S2S with tools |
| Valid / planned at collection | 100/100 (100.00%) |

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
| Response Quality | 99/100 (99.00%) | [64](#metric-64) |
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
| Tool Use | Tool-Use Success Rate (Pass@1) | 0–1 | 0.57 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 62

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool Use | Tool Selection F1 | 0–1 | 0.89601 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 63

**99 responses**. Scored responses from the recorded tool trajectories.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool Use | Argument Accuracy | 0–1 | 0.6852020202020203 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 64

**99 responses**. Scored responses from the recorded tool trajectories.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Response Quality | Post-Tool Response Quality | 0–1 | 0.5757575757575758 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 65

**Estimated · 97 eligible recordings**. Reconstructed from audio start events and Parakeet word timestamps. Reference only.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Turn-Taking Dynamics | Filler Rate | 0–100 | 93.81443298969072 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 66

**Estimated · 99 eligible recordings**. Reconstructed from audio start events and Parakeet word timestamps. Reference only.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Turn-Taking Dynamics | Interruption Rate | 0–100 | 2.02020202020202 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 67

**100 recordings**. Response rate across all recordings, including missing responses.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Turn-Taking Dynamics | Turn-Taking Rate | 0–100 | 99 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 68

**Estimated · 73 eligible recordings**. Reconstructed from audio start events and Parakeet word timestamps. Reference only.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Full duplex overall | Completion latency (s) | s | 5.666452054794521 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 69

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool use | Strict pass rate | 0–1 | 0.47 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 70

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool use | Exact argument precision | 0–1 | 0.55666 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 71

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| E-commerce | Semantic pass rate | 0–1 | 0.5517241379310345 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 72

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Finance | Semantic pass rate | 0–1 | 0.92 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 73

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Housing | Semantic pass rate | 0–1 | 0.1923076923076923 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 74

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Travel | Semantic pass rate | 0–1 | 0.65 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
