# τ-Voice 1.0 · moss-live-1.1-2026-12-03

[Compare models](../../benchmarks/tau-voice.md) · [Configuration JSON](moss-live.json) · [Record bundle](../../../../records/tau-voice/v4.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **51.07913669064749 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | tasks |
| Counts for ranked subsets | All scopes reported |
| Planned | 278 |
| Valid at collection | 278 |
| Scored | 278 |
| Unscored | 0 |
| Sample coverage (%) | 100.0 |
| Denominator rule | Use the version 1.0 task completion rate over scored tasks. Keep failed valid tasks. Other trial or version summaries are diagnostic. |
| Source | Collection code |
| Scoring input | Trajectory and environment state |
| ASR | No external ASR |
| Evaluator | Native task reward |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 0 |
| Direct | 278 |
| Silent without delegation | 0 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Airline | questions | 50 | 50 | 50 | 64.0 | 0 | — | 50 | — | — |
| Retail | questions | 114 | 114 | 114 | 51.75 | 0 | — | 114 | — | — |
| Telecom | questions | 114 | 114 | 114 | 44.74 | 0 | — | 114 | — | — |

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

[Row 75](#metric-75)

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
| Valid / planned at collection | 278/278 (100.00%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Version 1.0 task completion rate × 100. |
| judge_model | Not recorded |
| asr | No external ASR |
| method | Native task reward |
| answer_source | Trajectory and environment state |
| dataset_revision | Not recorded |
| scorer_revision | Not recorded |

Dataset inventory sizes can differ from the number of scored examples.

| Input list | Items |
| :--- | ---: |
| Tau2Bench · Base 278 | 278 |

## Subsets

Scored counts can differ from valid inputs at collection. A dash indicates an unknown count.

| Subset | Scored / planned | Metric rows |
| :--- | :--- | :--- |
| Completion · 1.0 | 278/278 (100.00%) | [75](#metric-75) |
| Airline | 50/50 (100.00%) | [76](#metric-76) |
| Retail | 114/114 (100.00%) | [77](#metric-77) |
| Telecom | 114/114 (100.00%) | [78](#metric-78) |
| Overall | 278/278 (100.00%) | [79](#metric-79) · [80](#metric-80) |

## Metric 75

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Completion · 1.0 | Task Success Rate | 0–1 | 0.5107913669064749 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 76

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Airline | Pass rate | 0–1 | 0.64 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 77

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Retail | Pass rate | 0–1 | 0.5175438596491229 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 78

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Telecom | Pass rate | 0–1 | 0.4473684210526316 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 79

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Passes | Count | 142 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 80

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Valid items | Count | 278 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
