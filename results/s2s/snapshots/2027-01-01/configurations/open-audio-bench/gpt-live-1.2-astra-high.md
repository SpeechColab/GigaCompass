# OAB · gpt-live-1.2 (astra, high)

[Compare models](../../benchmarks/open-audio-bench.md) · [Configuration JSON](gpt-live-1.2-astra-high.json) · [Record bundle](../../../../records/open-audio-bench/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **89.20048513860395 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

Only the four QA subsets count. The independent AlpacaEval observation covers 197 of 199 items.

Excluded at collection: 2. Excluded after collection: 0.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | questions |
| Counts for ranked subsets | All scopes reported |
| Planned | 2502 |
| Valid at collection | 2500 |
| Scored | 2500 |
| Unscored | 2 |
| Sample coverage (%) | 99.92 |
| Denominator rule | Average the four QA subset accuracies equally. Use the valid questions of each subset. Keep AlpacaEval and the five-subset average outside the score. |
| Source | Session receipts, collection manifests and scoring reports |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | gpt-4o-2024-08-06 |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 2437 |
| Not delegated | 63 |
| Confirmed by receipt | 2434 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Reasoning QA | items | 202 | 202 | 202 | 87.62376237623762 | 200 | 2 | — | 199 | — |
| Trivia QA | items | 1000 | 999 | 999 | 95.49549549549549 | 970 | 29 | — | 969 | — |
| Web Questions | items | 1000 | 999 | 999 | 82.68268268268268 | 980 | 19 | — | 979 | — |
| Llama Questions | items | 300 | 300 | 300 | 91 | 287 | 13 | — | 287 | — |
| AlpacaEval (diagnostic) | items | 199 | 197 | 197 | 78.83248730964468 | — | — | — | — | — |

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

[Row 10](#metric-10)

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
| Valid / planned at collection | 2500/2502 (99.92%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | OAB4 composite across four QA subsets. |
| method | gpt-4o-2024-08-06 |
| asr | No external ASR |
| answer_source | Native text |
| judge_model | gpt-4o-2024-08-06 |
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
| Four QA Subsets | 2500/2502 (99.92%) | [10](#metric-10) |
| Reasoning QA | 202/202 (100.00%) | [11](#metric-11) |
| Trivia QA | 999/1000 (99.90%) | [12](#metric-12) |
| Web Questions | 999/1000 (99.90%) | [13](#metric-13) |
| Llama Questions | 300/300 (100.00%) | [14](#metric-14) |
| AlpacaEval | 197/199 (98.99%) | [15](#metric-15) |
| Five Subsets | 2697/2701 (99.85%) | [16](#metric-16) |

## Metric 10

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Four QA Subsets | OAB4 | 0–100 | 89.20048513860395 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 11

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Reasoning QA | Accuracy | 0–100 | 87.62376237623762 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 12

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Trivia QA | Accuracy | 0–100 | 95.49549549549549 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 13

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Web Questions | Accuracy | 0–100 | 82.68268268268268 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 14

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Llama Questions | Accuracy | 0–100 | 91 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 15

**197 answers**. AlpacaEval excludes two filtered items. Four QA subsets determine the ranking.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| AlpacaEval | Score | 0–100 | 78.83248730964468 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 16

**5 subsets**. Mean of four QA percentages and AlpacaEval.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Five Subsets | Reported Average | 0–100 | 87.1268855728121 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
