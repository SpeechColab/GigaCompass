# Tau2Bench · gpt-live-1 (astra, medium)

[Compare models](../../benchmarks/tau2-bench.md) · [Configuration JSON](gpt-live-astra-medium.json) · [Record bundle](../../../../records/tau2-bench/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **77.72940287226001 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

Four attempts with infrastructure failures are excluded. There were 347 successes in 446 scored attempts out of 450. Each of the nine domain × trial rates has equal weight.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | task attempts |
| Counts for ranked subsets | All scopes reported |
| Planned | 450 |
| Valid at collection | 446 |
| Scored | 446 |
| Unscored | 4 |
| Sample coverage (%) | 99.11 |
| Denominator rule | Use the reported audio success rate. When trial counts are available, average domain-by-trial rates equally. A planned trial is distinct from a transport retry. |
| Source | Session receipts, Collection code |
| Scoring input | Trajectory and environment state |
| ASR | No external ASR |
| Evaluator | Native task reward |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 446 |
| Direct | 0 |
| Silent without delegation | 0 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Airline | calls | 150 | 149 | 149 | 82.53 | 149 | — | 0 | — | — |
| Retail | calls | 150 | 147 | 147 | 63.32 | 147 | — | 0 | — | — |
| Telecom | calls | 150 | 150 | 150 | 87.33 | 150 | — | 0 | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | gpt-live-astra-medium |
| requested_model | gpt-live-1 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (adapter omitted VAD) |
| response_mode | S2S with tools |
| delegation | Responses |
| backend | gpt-6-astra |
| reasoning_effort | medium |
| effort_scope | Backend |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | gpt-live-1 |
| mode | Native Responses delegation |

### Component 1

[Row 46](#metric-46)

| Setting | Value |
| :--- | :--- |
| Configuration | gpt-live-1 (astra, medium) |
| model | gpt-live-astra-medium |
| requested_model | gpt-live-1 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (adapter omitted VAD) |
| response_mode | S2S with tools |
| delegation | Responses |
| backend | gpt-6-astra |
| reasoning_effort | medium |
| effort_scope | Backend |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | gpt-live-1 |
| mode | Native Responses delegation |
| Mode | S2S with tools |
| Valid / planned at collection | 446/450 (99.11%) |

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
| airline | 0 | 39/49 |
| retail | 0 | 29/50 |
| telecom | 0 | 42/50 |
| airline | 1 | 42/50 |
| retail | 1 | 32/49 |
| telecom | 1 | 46/50 |
| airline | 2 | 42/50 |
| retail | 2 | 32/48 |
| telecom | 2 | 43/50 |

## Subsets

Scored counts can differ from valid inputs at collection. A dash indicates an unknown count.

| Subset | Scored / planned | Metric rows |
| :--- | :--- | :--- |
| Audio Overall | 446/450 (99.11%) | [46](#metric-46) |
| Audio / Airline | 149/150 (99.33%) | [47](#metric-47) |
| Audio / Retail | 147/150 (98.00%) | [48](#metric-48) |
| Audio / Telecom | 150/150 (100.00%) | [49](#metric-49) |
| τ-Voice 2.0 · 3 domains × 3 trials | 446/450 (99.11%) | [50](#metric-50) |

## Metric 46

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Audio Overall | Task Success Rate | 0–100 | 77.72940287226001 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 47

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Audio / Airline | Task Success Rate | 0–100 | 82.53061224489797 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 48

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Audio / Retail | Task Success Rate | 0–100 | 63.32426303854874 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 49

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Audio / Telecom | Task Success Rate | 0–100 | 87.33333333333333 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 50

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| τ-Voice 2.0 · 3 domains × 3 trials | Passes | Count | 347 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
