# OAB · qwen-audio-3.1-realtime-plus

[Compare models](../../benchmarks/open-audio-bench.md) · [Configuration JSON](qwen-audio-3.1-realtime-plus.json) · [Record bundle](../../../../records/open-audio-bench/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **86.27169966996699 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

AlpacaEval is scored separately on prediction text. Its five-subset mean does not affect OAB4.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | questions |
| Counts for ranked subsets | All scopes reported |
| Planned | 2502 |
| Valid at collection | 2502 |
| Scored | 2502 |
| Unscored | 0 |
| Sample coverage (%) | 100.0 |
| Denominator rule | Average the four QA subset accuracies equally. Use the valid questions of each subset. Keep AlpacaEval and the five-subset average outside the score. |
| Source | Run settings and protocol, Scoring reports |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | gpt-4o-2024-08-06 (Reasoning QA), gpt-4o-mini (remaining QA) |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Reasoning QA | questions | 202 | 202 | 202 | 84.65346534653466 | — | — | — | — | evaluator=gpt-4o-2024-08-06 |
| Trivia QA | questions | 1000 | 1000 | 1000 | 89.5 | — | — | — | — | evaluator=gpt-4o-mini |
| Web Questions | questions | 1000 | 1000 | 1000 | 81.6 | — | — | — | — | evaluator=gpt-4o-mini |
| Llama Questions | questions | 300 | 300 | 300 | 89.33333333333333 | — | — | — | — | evaluator=gpt-4o-mini |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | qwen-audio-3.1-realtime-plus |
| requested_model | qwen-audio-3.1-realtime-plus |
| voice | longanqian_v3.1 |
| voice_source | Run configuration |
| turn_detection | smart_turn_v2 |
| response_mode | S2S |
| delegation | False |
| backend | Not applicable |
| reasoning_effort | Not applicable |
| effort_scope | Not specified |
| temperature | Not recorded |
| top_p | Not recorded |

### Component 1

[Row 10](#metric-10)

| Setting | Value |
| :--- | :--- |
| Configuration | qwen-audio-3.1-realtime-plus |
| model | qwen-audio-3.1-realtime-plus |
| requested_model | qwen-audio-3.1-realtime-plus |
| voice | longanqian_v3.1 |
| voice_source | Run configuration |
| turn_detection | smart_turn_v2 |
| response_mode | S2S |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | Not recorded |
| effort_scope | Not specified |
| temperature | Not recorded |
| top_p | Not recorded |
| Mode | S2S |
| Valid / planned at collection | 2502/2502 (100.00%) |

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
| Four QA Subsets | 2502/2502 (100.00%) | [10](#metric-10) |
| Reasoning QA | 202/202 (100.00%) | [11](#metric-11) |
| Trivia QA | 1000/1000 (100.00%) | [12](#metric-12) |
| Web Questions | 1000/1000 (100.00%) | [13](#metric-13) |
| Llama Questions | 300/300 (100.00%) | [14](#metric-14) |
| AlpacaEval | 199/199 (100.00%) | [15](#metric-15) |
| Five Subsets | 2701/2701 (100.00%) | [16](#metric-16) |

## Metric 10

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Four QA Subsets | OAB4 | 0–100 | 86.27169966996699 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 11

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Reasoning QA | Accuracy | 0–100 | 84.65346534653466 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 12

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Trivia QA | Accuracy | 0–100 | 89.5 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 13

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Web Questions | Accuracy | 0–100 | 81.6 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 14

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Llama Questions | Accuracy | 0–100 | 89.33333333333333 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 15

**199 answers**. Mean AlpacaEval judgment on a 0–100 scale. Content-filtered answers excluded.

| Diagnostic setting | Value |
| :--- | :--- |
| count | 199 |
| unit | answers |
| numerator_or_sum | 18050.0 |
| operation | mean |
| scoring_input | Native prediction text |
| evaluator | gpt-4o-2024-08-06 |
| source | Supplementary AlpacaEval |
| model | qwen-audio-3.1-realtime-plus |
| requested_model | qwen-audio-3.1-realtime-plus |
| voice | longanqian_v3.1 |
| voice_source | Run configuration |
| turn_detection | smart_turn_v2 |
| response_mode | S2S |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | Not recorded |
| effort_scope | Not specified |

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| AlpacaEval | Score | 0–100 | 90.7035175879397 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 16

**5 subsets**. Equal mean of the four unrounded QA percentages and the supplementary AlpacaEval score.

| Diagnostic setting | Value |
| :--- | :--- |
| count | 5 |
| unit | subsets |
| numerator_or_sum | 435.79031626780767 |
| operation | mean |
| scoring_input | Five subset scores |
| evaluator | Arithmetic mean |
| source | Supplementary AlpacaEval |
| model | qwen-audio-3.1-realtime-plus |
| requested_model | qwen-audio-3.1-realtime-plus |
| voice | longanqian_v3.1 |
| voice_source | Run configuration |
| turn_detection | smart_turn_v2 |
| response_mode | S2S |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | Not recorded |
| effort_scope | Not specified |

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Five Subsets | Reported Average | 0–100 | 87.15806325356154 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
