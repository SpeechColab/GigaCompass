# OAB · gpt-live-1 (sol, low)

[Compare models](../../benchmarks/open-audio-bench.md) · [Configuration JSON](gpt-live-1.json) · [Record bundle](../../../../records/open-audio-bench/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **87.08380714490954 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

AlpacaEval is scored separately on prediction text. Its five-subset mean does not affect OAB4.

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
| Evaluator | gpt-4o-2024-08-06 (Reasoning QA), gpt-4o-mini (remaining QA) |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 1333 |
| Direct | 1166 |
| Silent without delegation | 0 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Reasoning QA | questions | 202 | 202 | 202 | 83.66336633663366 | 146 | — | 56 | — | evaluator=gpt-4o-2024-08-06 |
| Trivia QA | questions | 1000 | 998 | 998 | 95.19038076152304 | 604 | — | 394 | — | evaluator=gpt-4o-mini |
| Web Questions | questions | 1000 | 999 | 999 | 81.48148148148148 | 512 | — | 487 | — | evaluator=gpt-4o-mini |
| Llama Questions | questions | 300 | 300 | 300 | 88 | 71 | — | 229 | — | evaluator=gpt-4o-mini |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | gpt-live-1 |
| requested_model | gpt-live-1 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (VAD not sent) |
| response_mode | S2S |
| delegation | Responses |
| backend | gpt-6.1-sol |
| reasoning_effort | low |
| effort_scope | Backend |
| temperature | Not recorded |
| top_p | Not recorded |

### Component 1

[Row 10](#metric-10)

| Setting | Value |
| :--- | :--- |
| Configuration | gpt-live-1 (sol, low) |
| model | gpt-live-1 |
| requested_model | gpt-live-1 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (VAD not sent) |
| response_mode | S2S |
| delegation | Responses |
| backend | gpt-6.1-sol |
| reasoning_effort | low |
| effort_scope | Backend |
| temperature | Not recorded |
| top_p | Not recorded |
| Mode | S2S |
| Valid / planned at collection | 2499/2502 (99.88%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | OAB4 composite across four QA subsets. |
| method | gpt-4o-2024-08-06 (Reasoning QA), gpt-4o-mini (remaining QA) |
| asr | No external ASR |
| answer_source | Native text |
| judge_model | gpt-4o-2024-08-06 (Reasoning QA), gpt-4o-mini (remaining QA) |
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
| AlpacaEval | 194/199 (97.49%) | [15](#metric-15) |
| Five Subsets | 2693/2701 (99.70%) | [16](#metric-16) |

## Metric 10

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Four QA Subsets | OAB4 | 0–100 | 87.08380714490954 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 11

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Reasoning QA | Accuracy | 0–100 | 83.66336633663366 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 12

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Trivia QA | Accuracy | 0–100 | 95.19038076152304 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 13

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Web Questions | Accuracy | 0–100 | 81.48148148148148 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 14

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Llama Questions | Accuracy | 0–100 | 88 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 15

**194 answers**. Mean AlpacaEval judgment on a 0–100 scale. Content-filtered answers excluded.

| Diagnostic setting | Value |
| :--- | :--- |
| count | 194 |
| unit | answers |
| numerator_or_sum | 13930.0 |
| operation | mean |
| scoring_input | Native prediction text |
| evaluator | gpt-4o-2024-08-06 |
| source | Supplementary AlpacaEval |
| model | gpt-live-1 |
| requested_model | gpt-live-1 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (VAD not sent) |
| response_mode | S2S |
| delegation | Responses |
| backend | gpt-6.1-sol |
| reasoning_effort | low |
| effort_scope | Backend |

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| AlpacaEval | Score | 0–100 | 71.80412371134021 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 16

**5 subsets**. Equal mean of the four unrounded QA percentages and the supplementary AlpacaEval score.

| Diagnostic setting | Value |
| :--- | :--- |
| count | 5 |
| unit | subsets |
| numerator_or_sum | 420.1393522909784 |
| operation | mean |
| scoring_input | Five subset scores |
| evaluator | Arithmetic mean |
| source | Supplementary AlpacaEval |
| model | gpt-live-1 |
| requested_model | gpt-live-1 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (VAD not sent) |
| response_mode | S2S |
| delegation | Responses |
| backend | gpt-6.1-sol |
| reasoning_effort | low |
| effort_scope | Backend |

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Five Subsets | Reported Average | 0–100 | 84.02787045819568 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
