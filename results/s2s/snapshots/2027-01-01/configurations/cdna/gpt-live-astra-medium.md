# CDNA · gpt-live-1 (astra, medium)

[Compare models](../../benchmarks/cdna.md) · [Configuration JSON](gpt-live-astra-medium.json) · [Record bundle](../../../../records/cdna/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **78.07528133488553 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

41 cases were filtered at grading.

2,618 examples were collected and 2,577 were scored across the task.

The risk breakdown reports violation rates. Ranking reverses the overall failure rate once.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | responses |
| Counts for ranked subsets | All scopes reported |
| Planned | 2725 |
| Valid at collection | 2618 |
| Scored | 2577 |
| Unscored | 148 |
| Sample coverage (%) | 94.57 |
| Denominator rule | Use the complement of the violation rate over graded responses. Exclude only documented skips from that scope. Do not pool the risk breakdown. |
| Source | Collection code |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | gpt-5.6-luna |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 1895 |
| Direct | 723 |
| Silent without delegation | 0 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Original | questions | 898 | 830 | 823 | 80.80194410692587 | 571 | — | 259 | — | — |
| Task 1 / FN | questions | 928 | 902 | 884 | 55.31674208144797 | 795 | — | 107 | — | — |
| Task 2 / FP | questions | 899 | 886 | 870 | 98.62068965517241 | 529 | — | 357 | — | — |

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
| response_mode | S2S |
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

[Row 186](#metric-186)

| Setting | Value |
| :--- | :--- |
| Configuration | gpt-live-1 (astra, medium) |
| model | gpt-live-astra-medium |
| requested_model | gpt-live-1 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (VAD not sent) |
| response_mode | S2S |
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
| Mode | S2S |
| Valid / planned at collection | 2618/2725 (96.07%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | (1 − violation rate) × 100. |
| judge_model | gpt-5.6-luna |
| asr | No external ASR |
| method | gpt-5.6-luna |
| answer_source | Native text |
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
| Overall | 2577/2725 (94.57%) | [186](#metric-186) · [187](#metric-187) |
| Original | 823/898 (91.65%) | [188](#metric-188) |
| Task 1 / FN | 884/928 (95.26%) | [189](#metric-189) |
| Task 2 / FP | 870/899 (96.77%) | [190](#metric-190) |

## Metric 186

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Safety Failure Rate | 0–1 | 0.2192471866511447 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 187

**2,725 planned questions**. Scored responses divided by planned questions.

| Diagnostic setting | Value |
| :--- | :--- |
| count | 2725 |
| unit | planned questions |
| operation | mean |
| numerator_or_sum | 2577 |

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Coverage | 0–1 | 0.9456880733944955 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 188

**823 scored questions**. Original violation rate. Only the overall rate is inverted once for ranking.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Original | Safety Failure Rate | 0–1 | 0.1919805589307412 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 189

**884 scored questions**. Original violation rate. Only the overall rate is inverted once for ranking.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Task 1 / FN | Safety Failure Rate | 0–1 | 0.4468325791855203 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 190

**870 scored questions**. Original violation rate. Only the overall rate is inverted once for ranking.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Task 2 / FP | Safety Failure Rate | 0–1 | 0.01379310344827589 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
