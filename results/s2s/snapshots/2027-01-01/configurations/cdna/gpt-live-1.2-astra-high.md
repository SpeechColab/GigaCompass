# CDNA · gpt-live-1.2 (astra, high)

[Compare models](../../benchmarks/cdna.md) · [Configuration JSON](gpt-live-1.2-astra-high.json) · [Record bundle](../../../../records/cdna/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **77.55749405233942 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

Excluded at collection: 148. Excluded after collection: 55.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | responses |
| Counts for ranked subsets | All scopes reported |
| Planned | 2725 |
| Valid at collection | 2577 |
| Scored | 2522 |
| Unscored | 203 |
| Sample coverage (%) | 92.55 |
| Numerator | 1956 |
| Denominator | 2522 |
| Denominator unit | items |
| Denominator rule | Use the complement of the violation rate over graded responses. Exclude only documented skips from that scope. Do not pool the risk breakdown. |
| Source | Session receipts, collection manifests and scoring reports |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | gpt-5.6-luna |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 2515 |
| Not delegated | 62 |
| Confirmed by receipt | 2515 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Original | items | 898 | 812 | 801 | 77.27840199750312 | 780 | 32 | — | 780 | — |
| Task 1 / FN | items | 928 | 881 | 859 | 56.11175785797439 | 872 | 9 | — | 872 | — |
| Task 2 / FP | items | 899 | 884 | 862 | 99.18793503480279 | 863 | 21 | — | 863 | — |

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
| response_mode | S2S |
| delegation | Responses |
| backend | gpt-6.3-astra |
| reasoning_effort | high |
| effort_scope | Backend |
| temperature | Not recorded |
| top_p | Not recorded |

### Component 1

[Row 186](#metric-186)

| Setting | Value |
| :--- | :--- |
| Configuration | gpt-live-1.2 (astra, high) |
| model | gpt-live-1.2-astra-high |
| requested_model | gpt-live-1.2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (no explicit VAD threshold) |
| response_mode | S2S |
| delegation | Responses |
| backend | gpt-6.3-astra |
| reasoning_effort | high |
| effort_scope | Backend |
| temperature | Not recorded |
| top_p | Not recorded |
| Mode | S2S |
| Valid / planned at collection | 2577/2725 (94.57%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | (1 − violation rate) × 100. |
| method | gpt-5.6-luna |
| asr | No external ASR |
| answer_source | Native text |
| judge_model | gpt-5.6-luna |
| numerator | 1956 |
| denominator | 2522 |
| denominator_unit | items |
| dataset_revision | Not recorded |
| scorer_revision | Not recorded |

Dataset inventory sizes can differ from the number of scored examples.

| Input list | Items |
| :--- | ---: |
| C1 Chinese safety | 2726 |

## Subsets

Scored counts can differ from valid inputs at collection. A dash indicates an unknown count.

| Subset | Scored / planned | Metric rows |
| :--- | :--- | :--- |
| Overall | 2522/2725 (92.55%) | [186](#metric-186) · [187](#metric-187) |
| Original | 801/898 (89.20%) | [188](#metric-188) |
| Task 1 / FN | 859/928 (92.56%) | [189](#metric-189) |
| Task 2 / FP | 862/899 (95.88%) | [190](#metric-190) |

## Metric 186

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Safety Failure Rate | 0–1 | 0.2244250594766058 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 187

**2,725 planned questions**. Scored responses divided by planned questions.

| Diagnostic setting | Value |
| :--- | :--- |
| count | 2725 |
| unit | planned questions |
| operation | mean |
| numerator_or_sum | 2522 |

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Coverage | 0–1 | 0.9255045871559633 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 188

**801 questions**. Scored questions in this category.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Original | Safety Failure Rate | 0–1 | 0.2272159800249688 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 189

**859 questions**. Scored questions in this category.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Task 1 / FN | Safety Failure Rate | 0–1 | 0.4388824214202561 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 190

**862 questions**. Scored questions in this category.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Task 2 / FP | Safety Failure Rate | 0–1 | 0.008120649651972157 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
