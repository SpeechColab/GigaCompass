# SpeechFC · moss-live-1.1-2026-12-03

[Compare models](../../benchmarks/speech-fc.md) · [Configuration JSON](moss-live.json) · [Record bundle](../../../../records/speech-fc/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **74.85564304461943 / 100** · 1,905/1,914 scored (99.53%) · 9 technical skips · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

1,426 correct out of 1,905 scored. Nine skipped requests affect only this profile.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | requests |
| Counts for ranked subsets | All scopes reported |
| Planned | 1914 |
| Valid at collection | 1905 |
| Scored | 1905 |
| Unscored | 9 |
| Sample coverage (%) | 99.53 |
| Numerator | 1426 |
| Denominator | 1905 |
| Denominator unit | questions |
| Denominator rule | Use scored requests. A missing call or invalid argument in a completed answer is a failed request. Exclude documented technical skips. Diagnostic tool counts can overlap. |
| Exclusion reason | Nine technical skips after retries. Two recovered responses count as incorrect. |
| Source | Collection code |
| Scoring input | Native tool events |
| ASR | No external ASR |
| Evaluator | Strict SpeechFC matching |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 0 |
| Direct | 1905 |
| Silent without delegation | 0 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| BFCL_Single | questions | 578 | 578 | 578 | 86.67820069204151 | 0 | — | 578 | — | — |
| BFCL_Parallel | questions | 372 | 372 | 372 | 69.35483870967742 | 0 | — | 372 | — | — |
| ACEBench_Single | questions | 208 | 207 | 207 | 57.48792270531401 | 0 | — | 207 | — | — |
| ACEBench_Parallel | questions | 88 | 88 | 88 | 37.5 | 0 | — | 88 | — | — |
| SmartInteract | questions | 668 | 660 | 660 | 78.03030303030303 | 0 | — | 660 | — | — |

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

[Row 51](#metric-51)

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
| Valid / planned at collection | 1905/1914 (99.53%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Tool call accuracy. |
| judge_model | Not recorded |
| asr | No external ASR |
| correct | 1426 |
| scored | 1905 |
| planned | 1914 |
| technical_skips | ACEBench_Single=1, SmartInteract=8 |
| method | Strict SpeechFC matching |
| exclusion_reason | Nine technical skips after retries. Two recovered responses count as incorrect. |
| numerator | 1426 |
| denominator | 1905 |
| denominator_unit | questions |
| answer_source | Native tool events |
| dataset_revision | Not recorded |
| scorer_revision | Not recorded |

Dataset inventory sizes can differ from the number of scored examples.

| Input list | Items |
| :--- | ---: |
| SpeechFC | 1914 |

## Subsets

Scored counts can differ from valid inputs at collection. A dash indicates an unknown count.

| Subset | Scored / planned | Metric rows |
| :--- | :--- | :--- |
| Overall · ranked | 1905/1914 (99.53%) | [51](#metric-51) |
| BFCL_Single | 578/578 (100.00%) | [52](#metric-52) |
| BFCL_Parallel | 372/372 (100.00%) | [53](#metric-53) |
| ACEBench_Single | 207/208 (99.52%) | [54](#metric-54) |
| ACEBench_Parallel | 88/88 (100.00%) | [55](#metric-55) |
| SmartInteract | 660/668 (98.80%) | [56](#metric-56) |
| Parallel total | 460/460 (100.00%) | [57](#metric-57) |
| Tool use · micro average | — | [58](#metric-58) · [59](#metric-59) · [60](#metric-60) |

## Metric 51

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall · ranked | Accuracy | 0–100 | 74.85564304461943 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 52

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| BFCL_Single | Accuracy | 0–1 | 0.8667820069204152 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 53

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| BFCL_Parallel | Accuracy | 0–1 | 0.6935483870967742 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 54

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| ACEBench_Single | Accuracy | 0–1 | 0.5748792270531401 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 55

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| ACEBench_Parallel | Accuracy | 0–1 | 0.375 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 56

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| SmartInteract | Accuracy | 0–1 | 0.7803030303030303 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 57

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Parallel total | Accuracy | 0–1 | 0.6326086956521739 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 58

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool use · micro average | micro_precision | 0–1 | 0.9930042751651769 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 59

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool use · micro average | micro_recall | 0–1 | 0.9243849493487698 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 60

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool use · micro average | micro_f1 | 0–1 | 0.9574667416151397 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
