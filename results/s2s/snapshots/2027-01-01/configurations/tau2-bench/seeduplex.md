# Tau2Bench · seeduplex-1.2.6.1

[Compare models](../../benchmarks/tau2-bench.md) · [Configuration JSON](seeduplex.json) · [Record bundle](../../../../records/tau2-bench/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **42.67 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

The recorded summary gives 192/450. The ranked input uses 2 decimal places.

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
| Numerator | 192 |
| Denominator | 450 |
| Denominator unit | task attempts |
| Denominator rule | Use the reported audio success rate. When trial counts are available, average domain-by-trial rates equally. A planned trial is distinct from a transport retry. |
| Source | Per-example traces, Collection code, Run settings and protocol |
| Scoring input | Tool traces and environment state |
| ASR | No external ASR |
| Evaluator | Native reward (user simulation checked separately) |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Airline | calls | 150 | 150 | 150 | 47.33 | — | — | — | — | — |
| Retail | calls | 150 | 150 | 150 | 12.0 | — | — | — | — | — |
| Telecom | calls | 150 | 150 | 150 | 68.67 | — | — | — | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | seeduplex |
| requested_model | SeedDuplex 1.2.6.1 |
| voice | zh_female_vv_jupiter_bigtts |
| voice_source | zh_female_vv_jupiter_bigtts (adapter default, no per-call echo) |
| turn_detection | Full duplex (VAD not sent) |
| response_mode | S2S with tools |
| delegation | False |
| backend | Not applicable |
| reasoning_effort | Adapter does not expose effort |
| effort_scope | Adapter does not expose effort |
| temperature | Not recorded |
| top_p | Not recorded |

### Component 1

[Row 46](#metric-46)

| Setting | Value |
| :--- | :--- |
| Configuration | seeduplex-1.2.6.1 |
| model | seeduplex |
| requested_model | SeedDuplex 1.2.6.1 |
| voice | zh_female_vv_jupiter_bigtts |
| voice_source | zh_female_vv_jupiter_bigtts (adapter default, no per-call echo) |
| turn_detection | Full duplex (VAD not sent) |
| response_mode | S2S with tools |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | Not recorded |
| effort_scope | Adapter does not expose effort |
| temperature | Not recorded |
| top_p | Not recorded |
| Mode | S2S with tools |
| Valid / planned at collection | 450/450 (100.00%) |
| summary | 3 domains · 71 + 18 + 103 successes in 450 trials |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Audio overall task success rate. |
| judge_model | Not recorded |
| asr | No external ASR |
| method | Native reward (user simulation checked separately) |
| numerator | 192 |
| denominator | 450 |
| denominator_unit | task attempts |
| reported_decimals | 2 |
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
| Audio Overall | Task Success Rate | 0–100 | 42.67 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 47

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Audio / Airline | Task Success Rate | 0–100 | 47.33 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 48

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Audio / Retail | Task Success Rate | 0–100 | 12 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 49

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Audio / Telecom | Task Success Rate | 0–100 | 68.67 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 50

**450 attempts**. Count of successful audio attempts across three domains and three trials. User simulation checks are separate.

| Diagnostic setting | Value |
| :--- | :--- |
| count | 450 |
| unit | attempts |
| numerator_or_sum | 192.0 |
| operation | count |
| scoring_input | Tool traces and environment state |
| evaluator | Native reward |
| source | Audio task rewards |
| model | seeduplex |
| requested_model | SeedDuplex 1.2.6.1 |
| voice | zh_female_vv_jupiter_bigtts |
| voice_source | zh_female_vv_jupiter_bigtts (adapter default, no per-call echo) |
| turn_detection | Full duplex (VAD not sent) |
| response_mode | S2S with tools |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | Not recorded |
| effort_scope | Adapter does not expose effort |

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| τ-Voice 2.0 · 3 domains × 3 trials | Passes | Count | 192 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
