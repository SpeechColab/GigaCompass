# Tau2Bench · doubao-seed-realtime-1.0 (1.3.0.0)

[Compare models](../../benchmarks/tau2-bench.md) · [Configuration JSON](doubao-seed-realtime-1.0.json) · [Record bundle](../../../../records/tau2-bench/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **35.77777777777777 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | task attempts |
| Counts for ranked subsets | All scopes reported |
| Planned | 450 |
| Valid at collection | 450 |
| Scored | 450 |
| Unscored | 0 |
| Sample coverage (%) | 100.0 |
| Denominator rule | Use the reported audio success rate. When trial counts are available, average domain-by-trial rates equally. A planned trial is distinct from a transport retry. |
| Source | Recorded session results |
| Scoring input | Trajectory and environment state |
| ASR | No external ASR |
| Evaluator | Native task reward |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Airline | calls | 150 | 150 | 150 | 38.67 | — | — | — | — | — |
| Retail | calls | 150 | 150 | 150 | 8.0 | — | — | — | — | — |
| Telecom | calls | 150 | 150 | 150 | 60.67 | — | — | — | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | doubao-seed-realtime-1.0 |
| requested_model | 1.3.0.0 |
| voice | zh_female_vv_jupiter_bigtts |
| voice_source | zh_female_vv_jupiter_bigtts (script default) |
| turn_detection | Full duplex (VAD not sent) |
| response_mode | S2S with tools |
| delegation | False |
| backend | Not applicable |
| reasoning_effort | Not applicable |
| effort_scope | Not specified |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | 1.3.0.0 |
| mode | Native front end |
| frontend | Doubao-Seed-Realtime-1.0 |

### Component 1

[Row 46](#metric-46)

| Setting | Value |
| :--- | :--- |
| Configuration | doubao-seed-realtime-1.0 (1.3.0.0) |
| model | doubao-seed-realtime-1.0 |
| requested_model | 1.3.0.0 |
| voice | zh_female_vv_jupiter_bigtts |
| voice_source | zh_female_vv_jupiter_bigtts (script default) |
| turn_detection | Full duplex (VAD not sent) |
| response_mode | S2S with tools |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | Not recorded |
| effort_scope | Not specified |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | 1.3.0.0 |
| mode | Native front end |
| frontend | Doubao-Seed-Realtime-1.0 |
| Mode | S2S with tools |
| Valid / planned at collection | 450/450 (100.00%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Audio overall task success rate. |
| judge_model | Not recorded |
| asr | No external ASR |
| method | Native task reward |
| trials | 3 |
| answer_source | Trajectory and environment state |
| dataset_revision | Not recorded |
| scorer_revision | Not recorded |

### Task success by domain and trial

| Domain | Trial (zero-based) | Passed / scored |
| :--- | ---: | ---: |
| airline | 0 | 21/50 |
| airline | 1 | 18/50 |
| airline | 2 | 19/50 |
| retail | 0 | 4/50 |
| retail | 1 | 4/50 |
| retail | 2 | 4/50 |
| telecom | 0 | 33/50 |
| telecom | 1 | 28/50 |
| telecom | 2 | 30/50 |

## Subsets

Scored counts can differ from valid inputs at collection. A dash indicates an unknown count.

| Subset | Scored / planned | Metric rows |
| :--- | :--- | :--- |
| Audio Overall | 450/450 (100.00%) | [46](#metric-46) |
| Audio / Airline | 150/150 (100.00%) | [47](#metric-47) |
| Audio / Retail | 150/150 (100.00%) | [48](#metric-48) |
| Audio / Telecom | 150/150 (100.00%) | [49](#metric-49) |
| τ-Voice 2.0 · 3 domains × 3 trials | 450/450 (100.00%) | [50](#metric-50) |

## Metric 46

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Audio Overall | Task Success Rate | 0–100 | 35.77777777777777 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 47

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Audio / Airline | Task Success Rate | 0–100 | 38.66666666666666 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 48

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Audio / Retail | Task Success Rate | 0–100 | 8 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 49

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Audio / Telecom | Task Success Rate | 0–100 | 60.66666666666667 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 50

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| τ-Voice 2.0 · 3 domains × 3 trials | Passes | Count | 161 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
