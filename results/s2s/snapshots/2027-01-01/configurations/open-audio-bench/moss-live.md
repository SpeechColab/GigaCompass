# OAB · moss-live-1.1-2026-12-03

[Compare models](../../benchmarks/open-audio-bench.md) · [Configuration JSON](moss-live.json) · [Record bundle](../../../../records/open-audio-bench/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **81.57363184079603 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

Three items were collected again in eager mode. One Reasoning QA item was excluded. The four equally weighted QA subsets cover 2,501 of 2,502 prompts. AlpacaEval (199/199) is diagnostic only.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | questions |
| Counts for ranked subsets | All scopes reported |
| Planned | 2502 |
| Valid at collection | 2501 |
| Scored | 2501 |
| Unscored | 1 |
| Sample coverage (%) | 99.96 |
| Denominator rule | Average the four QA subset accuracies equally. Use the valid questions of each subset. Keep AlpacaEval and the five-subset average outside the score. |
| Source | Collection code |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | gpt-4o-2024-08-06 |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 1 |
| Direct | 2500 |
| Silent without delegation | 0 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Reasoning QA | questions | 202 | 201 | 201 | 81.09452736318408 | 1 | — | 200 | — | — |
| Trivia QA | questions | 1000 | 1000 | 1000 | 84.8 | 0 | — | 1000 | — | — |
| Web Questions | questions | 1000 | 1000 | 1000 | 76.4 | 0 | — | 1000 | — | — |
| Llama Questions | questions | 300 | 300 | 300 | 84 | 0 | — | 300 | — | — |
| AlpacaEval (diagnostic) | questions | 199 | 199 | 199 | 67.1859296482412 | 1 | — | 198 | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | moss-live |
| requested_model | 1.1-2026-12-03 |
| voice | Not recorded |
| voice_source | Not specified or echoed |
| turn_detection | Not specified or echoed |
| response_mode | S2S |
| delegation | Server-managed (3 eager samples) |
| backend | Not recorded |
| reasoning_effort | Managed by service, not echoed |
| effort_scope | Managed by service, not echoed |
| temperature | Not recorded |
| top_p | Not recorded |

### Component 1

[Row 10](#metric-10)

| Setting | Value |
| :--- | :--- |
| Configuration | moss-live-1.1-2026-12-03 |
| model | moss-live |
| requested_model | 1.1-2026-12-03 |
| voice | Not recorded |
| voice_source | Not specified or echoed |
| turn_detection | Not specified or echoed |
| response_mode | S2S |
| delegation | Server-managed (3 eager samples) |
| backend | Not recorded |
| reasoning_effort | Not recorded |
| effort_scope | Managed by service, not echoed |
| temperature | Not recorded |
| top_p | Not recorded |
| Mode | S2S |
| Valid / planned at collection | 2501/2502 (99.96%) |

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
| Four QA Subsets | 2501/2502 (99.96%) | [10](#metric-10) |
| Reasoning QA | 201/202 (99.50%) | [11](#metric-11) |
| Trivia QA | 1000/1000 (100.00%) | [12](#metric-12) |
| Web Questions | 1000/1000 (100.00%) | [13](#metric-13) |
| Llama Questions | 300/300 (100.00%) | [14](#metric-14) |
| AlpacaEval | 199/199 (100.00%) | [15](#metric-15) |
| Five Subsets | 2700/2701 (99.96%) | [16](#metric-16) |

## Metric 10

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Four QA Subsets | OAB4 | 0–100 | 81.57363184079603 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 11

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Reasoning QA | Accuracy | 0–100 | 81.09452736318408 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 12

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Trivia QA | Accuracy | 0–100 | 84.8 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 13

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Web Questions | Accuracy | 0–100 | 76.4 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 14

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Llama Questions | Accuracy | 0–100 | 84 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 15

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| AlpacaEval | Score | 0–100 | 67.1859296482412 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 16

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Five Subsets | Reported Average | 0–100 | 78.69609140228506 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
