# Tau2Bench · gpt-live-1 (sol, low)

[Compare models](../../benchmarks/tau2-bench.md) · [Configuration JSON](gpt-live-1.json) · [Record bundle](../../../../records/tau2-bench/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **78 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

The audio sessions use gpt-6-sol low. Native task rewards determine the score.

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
| Source | Session receipts, Per-example traces |
| Scoring input | Tool traces and environment state |
| ASR | No external ASR |
| Evaluator | Native reward (user simulation checked separately) |

| Routing | Recorded value |
| :--- | :--- |
| Basis | scored |
| Delegated | 450 |
| Direct | 0 |
| Silent without delegation | 0 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Airline | calls | 150 | 150 | 150 | 77.33 | — | — | — | — | — |
| Retail | calls | 150 | 150 | 150 | 66.67 | — | — | — | — | — |
| Telecom | calls | 150 | 150 | 150 | 90.0 | — | — | — | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | gpt-live-1 |
| requested_model | gpt-live-1 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (adapter omitted VAD) |
| response_mode | S2S with tools |
| delegation | Responses |
| backend | gpt-6-sol |
| reasoning_effort | low |
| effort_scope | Backend |
| temperature | Not recorded |
| top_p | Not recorded |

### Component 1

[Row 46](#metric-46)

| Setting | Value |
| :--- | :--- |
| Configuration | gpt-live-1 (sol, low) |
| model | gpt-live-1 |
| requested_model | gpt-live-1 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (adapter omitted VAD) |
| response_mode | S2S with tools |
| delegation | Responses |
| backend | gpt-6-sol |
| reasoning_effort | low |
| effort_scope | Backend |
| temperature | Not recorded |
| top_p | Not recorded |
| Mode | S2S with tools |
| Valid / planned at collection | 450/450 (100.00%) |
| scored | 450 |
| trials | 3 |
| successes | 351 |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Audio overall task success rate. |
| judge_model | Not recorded |
| asr | No external ASR |
| method | Native reward (user simulation checked separately) |
| answer_source | Tool traces and environment state |
| dataset_revision | Not recorded |
| scorer_revision | Not recorded |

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
| Audio Overall | Task Success Rate | 0–100 | 78 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 47

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Audio / Airline | Task Success Rate | 0–100 | 77.33333333333333 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 48

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Audio / Retail | Task Success Rate | 0–100 | 66.66666666666667 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 49

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Audio / Telecom | Task Success Rate | 0–100 | 90 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 50

**450 attempts**. Count of successful audio attempts across three domains and three trials. User simulation checks are separate.

| Diagnostic setting | Value |
| :--- | :--- |
| count | 450 |
| unit | attempts |
| numerator_or_sum | 351.0 |
| operation | count |
| scoring_input | Tool traces and environment state |
| evaluator | Native reward |
| source | Audio task rewards |
| model | gpt-live-1 |
| requested_model | gpt-live-1 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (adapter omitted VAD) |
| response_mode | S2S with tools |
| delegation | Responses |
| backend | gpt-6-sol |
| reasoning_effort | low |
| effort_scope | Backend |

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| τ-Voice 2.0 · 3 domains × 3 trials | Passes | Count | 351 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
