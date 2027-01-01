# OAB · gpt-live-1 (astra, medium)

[Compare models](../../benchmarks/open-audio-bench.md) · [Configuration JSON](gpt-live-astra-medium.json) · [Record bundle](../../../../records/open-audio-bench/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **87.68580210898014 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

OAB4 uses only the four QA subsets. The five-subset mean adds AlpacaEval with equal weight.

AlpacaEval excludes two questions after three consecutive content filters on each. 197 of 199 were scored.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | questions |
| Counts for ranked subsets | All scopes reported |
| Planned | 2502 |
| Valid at collection | 2499 |
| Scored | 2499 |
| Unscored | 3 |
| Sample coverage (%) | 99.88 |
| Denominator rule | Average the four QA subset accuracies equally. Use the valid questions of each subset. Keep AlpacaEval and the five-subset average outside the score. |
| Source | Collection code |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | gpt-4o-2024-08-06 |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 1352 |
| Direct | 1147 |
| Silent without delegation | 0 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Reasoning QA | questions | 202 | 202 | 202 | 86.13861386138613 | 155 | — | 47 | — | — |
| Trivia QA | questions | 1000 | 998 | 998 | 94.98997995991984 | 614 | — | 384 | — | — |
| Web Questions | questions | 1000 | 999 | 999 | 81.28128128128128 | 518 | — | 481 | — | — |
| Llama Questions | questions | 300 | 300 | 300 | 88.33333333333333 | 65 | — | 235 | — | — |
| AlpacaEval (diagnostic) | questions | 199 | 197 | 197 | 70.81218274111676 | 102 | — | 95 | — | — |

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

[Row 10](#metric-10)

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
| Valid / planned at collection | 2499/2502 (99.88%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | OAB4 composite across four QA subsets. |
| judge_model | gpt-4o-2024-08-06 |
| asr | No external ASR |
| method | gpt-4o-2024-08-06 |
| answer_source | Native text |
| dataset_revision | Not recorded |
| scorer_revision | Not recorded |

Dataset inventory sizes can differ from the number of scored examples.

| Input list | Items |
| :--- | ---: |
| Reasoning QA | 202 |
| Trivia QA | 1000 |
| Web Questions | 1000 |
| Llama Questions | 300 |

## Subsets

Scored counts can differ from valid inputs at collection. A dash indicates an unknown count.

| Subset | Scored / planned | Metric rows |
| :--- | :--- | :--- |
| Four QA Subsets | 2499/2502 (99.88%) | [10](#metric-10) |
| Reasoning QA | 202/202 (100.00%) | [11](#metric-11) |
| Trivia QA | 998/1000 (99.80%) | [12](#metric-12) |
| Web Questions | 999/1000 (99.90%) | [13](#metric-13) |
| Llama Questions | 300/300 (100.00%) | [14](#metric-14) |
| AlpacaEval | 197/199 (98.99%) | [15](#metric-15) |
| Five Subsets | 2696/2701 (99.81%) | [16](#metric-16) |

## Metric 10

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Four QA Subsets | OAB4 | 0–100 | 87.68580210898014 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 11

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Reasoning QA | Accuracy | 0–100 | 86.13861386138613 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 12

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Trivia QA | Accuracy | 0–100 | 94.98997995991984 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 13

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Web Questions | Accuracy | 0–100 | 81.28128128128128 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 14

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Llama Questions | Accuracy | 0–100 | 88.33333333333333 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 15

**197 scored AlpacaEval questions**. AlpacaEval on the 0–100 scale.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| AlpacaEval | Score | 0–100 | 70.81218274111676 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 16

**197 scored AlpacaEval questions**. Equal mean of five percentage scores. The count covers AlpacaEval alone.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Five Subsets | Reported Average | 0–100 | 84.31107823540746 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
