# Tau2Bench · gpt-live-1.2 (astra, high)

[Compare models](../../benchmarks/tau2-bench.md) · [Configuration JSON](gpt-live-1.2-astra-high.json) · [Record bundle](../../../../records/tau2-bench/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **80.84353741496598 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

362 successes in 448 valid audio attempts. Weight the nine domain and trial rates equally. Telecom trials include 50, 49 and 49 attempts.

Excluded at collection: 2. Excluded after collection: 0.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | task attempts |
| Counts for ranked subsets | All scopes reported |
| Planned | 450 |
| Valid at collection | 448 |
| Scored | 448 |
| Unscored | 2 |
| Sample coverage (%) | 99.56 |
| Denominator rule | Use the reported audio success rate. When trial counts are available, average domain-by-trial rates equally. A planned trial is distinct from a transport retry. |
| Source | Session receipts, collection manifests and scoring reports |
| Scoring input | Trajectory and environment state |
| ASR | No external ASR |
| Evaluator | Native task reward |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 448 |
| Not delegated | 0 |
| Confirmed by receipt | 448 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Airline | attempts | 150 | 150 | 150 | 80.66666666666666 | 150 | 0 | — | 150 | — |
| Retail | attempts | 150 | 150 | 150 | 73.33333333333333 | 150 | 0 | — | 150 | — |
| Telecom | attempts | 150 | 148 | 148 | 88.53061224489795 | 148 | 0 | — | 148 | — |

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

[Row 46](#metric-46)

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
| Valid / planned at collection | 448/450 (99.56%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Audio overall task success rate. |
| method | Native task reward |
| asr | No external ASR |
| answer_source | Trajectory and environment state |
| trials | 3 |
| successes | 362 |
| excluded_attempts | ['telecom-039-1', 'telecom-041-2'] |
| dataset_revision | Not recorded |
| scorer_revision | Not recorded |

### Task success by domain and trial

| Domain | Trial (zero-based) | Passed / scored |
| :--- | ---: | ---: |
| airline | 0 | 39/50 |
| airline | 1 | 41/50 |
| airline | 2 | 41/50 |
| retail | 0 | 35/50 |
| retail | 1 | 39/50 |
| retail | 2 | 36/50 |
| telecom | 0 | 43/50 |
| telecom | 1 | 44/49 |
| telecom | 2 | 44/49 |

## Subsets

Scored counts can differ from valid inputs at collection. A dash indicates an unknown count.

| Subset | Scored / planned | Metric rows |
| :--- | :--- | :--- |
| Audio Overall | 448/450 (99.56%) | [46](#metric-46) |
| Audio / Airline | 150/150 (100.00%) | [47](#metric-47) |
| Audio / Retail | 150/150 (100.00%) | [48](#metric-48) |
| Audio / Telecom | 148/150 (98.67%) | [49](#metric-49) |
| τ-Voice 2.0 · 3 domains × 3 trials | 448/450 (99.56%) | [50](#metric-50) |

## Metric 46

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Audio Overall | Task Success Rate | 0–100 | 80.84353741496598 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 47

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Audio / Airline | Task Success Rate | 0–100 | 80.66666666666666 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 48

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Audio / Retail | Task Success Rate | 0–100 | 73.33333333333333 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 49

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Audio / Telecom | Task Success Rate | 0–100 | 88.53061224489795 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 50

**448 attempts**. Successful audio attempts across the nine cells. The score averages their rates.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| τ-Voice 2.0 · 3 domains × 3 trials | Passes | Count | 362 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
