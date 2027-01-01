# τ-Voice 1.0 · gpt-live-1 (astra, medium)

[Compare models](../../benchmarks/tau-voice.md) · [Configuration JSON](gpt-live-astra-medium.json) · [Record bundle](../../../../records/tau-voice/v4.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **67.26618705035972 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

Native tool configuration. 187 of 278 tasks passed across airline (50), retail (114) and telecom (114).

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
| Delegated | 278 |
| Direct | 0 |
| Silent without delegation | 0 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Airline | questions | 50 | 50 | 50 | 70.0 | 50 | — | 0 | — | — |
| Retail | questions | 114 | 114 | 114 | 66.67 | 114 | — | 0 | — | — |
| Telecom | questions | 114 | 114 | 114 | 66.67 | 114 | — | 0 | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | gpt-live-astra-medium |
| requested_model | gpt-live-1 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (VAD not sent) |
| response_mode | S2S with tools |
| delegation | Responses |
| backend | gpt-6-astra |
| reasoning_effort | medium |
| effort_scope | Backend |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | gpt-live-1 |
| mode | Native Responses delegation |
| input_audio | 24 kHz PCM |
| output_audio | 24 kHz PCM |

### Component 1

[Row 75](#metric-75)

| Setting | Value |
| :--- | :--- |
| Configuration | gpt-live-1 (astra, medium) |
| model | gpt-live-astra-medium |
| requested_model | gpt-live-1 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (VAD not sent) |
| response_mode | S2S with tools |
| delegation | Responses |
| backend | gpt-6-astra |
| reasoning_effort | medium |
| effort_scope | Backend |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | gpt-live-1 |
| mode | Native Responses delegation |
| input_audio | 24 kHz PCM |
| output_audio | 24 kHz PCM |
| Mode | S2S with tools |
| Valid / planned at collection | 278/278 (100.00%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Version 1.0 task completion rate × 100. |
| judge_model | Not recorded |
| asr | No external ASR |
| method | Native task reward |
| trials | 1 |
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
| Completion · 1.0 | Task Success Rate | 0–1 | 0.6726618705035972 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 76

**50 tasks**. Native tool settings. The three domains partition the full set of tasks.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Airline | Pass rate | 0–1 | 0.7 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 77

**114 tasks**. Native tool settings. The three domains partition the full set of tasks.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Retail | Pass rate | 0–1 | 0.6666666666666666 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 78

**114 tasks**. Native tool settings. The three domains partition the full set of tasks.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Telecom | Pass rate | 0–1 | 0.6666666666666666 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 79

**278 tasks**. Native tool settings. The three domains partition the full set of tasks.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Passes | Count | 187 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 80

**278 tasks**. Native tool settings. The three domains partition the full set of tasks.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Valid items | Count | 278 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
