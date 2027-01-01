# SpeechFC · gpt-realtime-2 (high)

[Compare models](../../benchmarks/speech-fc.md) · [Configuration JSON](gpt-realtime-2.json) · [Record bundle](../../../../records/speech-fc/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **68.49529780564264 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | requests |
| Counts for ranked subsets | All scopes reported |
| Planned | 1914 |
| Valid at collection | 1914 |
| Scored | 1914 |
| Unscored | 0 |
| Sample coverage (%) | 100.0 |
| Numerator | 1311 |
| Denominator | 1914 |
| Denominator unit | questions |
| Denominator rule | Use scored requests. A missing call or invalid argument in a completed answer is a failed request. Exclude documented technical skips. Diagnostic tool counts can overlap. |
| Source | Recorded session results |
| Scoring input | Native tool events |
| ASR | No external ASR |
| Evaluator | Strict SpeechFC matching |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| BFCL_Single | questions | 578 | 578 | 578 | 80.96885813148789 | — | — | — | — | — |
| BFCL_Parallel | questions | 372 | 372 | 372 | 73.11827956989248 | — | — | — | — | — |
| ACEBench_Single | questions | 208 | 208 | 208 | 49.519230769230774 | — | — | — | — | — |
| ACEBench_Parallel | questions | 88 | 88 | 88 | 50.0 | — | — | — | — | — |
| SmartInteract | questions | 668 | 668 | 668 | 63.47305389221557 | — | — | — | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | gpt-realtime-2 |
| requested_model | gpt-realtime-2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | server_vad · 500 ms · threshold 0.5 |
| response_mode | S2S with tools |
| delegation | False |
| backend | Not applicable |
| reasoning_effort | high |
| effort_scope | Model |
| temperature | Not recorded |
| top_p | Not recorded |

### Component 1

[Row 51](#metric-51)

| Setting | Value |
| :--- | :--- |
| Configuration | gpt-realtime-2 (high) |
| model | gpt-realtime-2 |
| requested_model | gpt-realtime-2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | server_vad · 500 ms · threshold 0.5 |
| response_mode | S2S with tools |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | high |
| effort_scope | Model |
| temperature | Not recorded |
| top_p | Not recorded |
| Mode | S2S with tools |
| Valid / planned at collection | 1914/1914 (100.00%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Tool call accuracy. |
| method | Strict SpeechFC matching |
| asr | No external ASR |
| answer_source | Native tool events |
| numerator | 1311 |
| denominator | 1914 |
| denominator_unit | questions |
| dataset_revision | Not recorded |
| scorer_revision | Not recorded |

Dataset inventory sizes can differ from the number of scored examples.

| Input list | Items |
| :--- | ---: |
| SpeechFC | 1914 |

## Subsets

Scored counts can differ from valid inputs at collection. A dash indicates an unknown count.

| Subset | Scored / planned | Metric rows |
| :--- | :--- | :--- |
| Overall · ranked | 1914/1914 (100.00%) | [51](#metric-51) |
| BFCL_Single | 578/578 (100.00%) | [52](#metric-52) |
| BFCL_Parallel | 372/372 (100.00%) | [53](#metric-53) |
| ACEBench_Single | 208/208 (100.00%) | [54](#metric-54) |
| ACEBench_Parallel | 88/88 (100.00%) | [55](#metric-55) |
| SmartInteract | 668/668 (100.00%) | [56](#metric-56) |
| Parallel total | 460/460 (100.00%) | [57](#metric-57) |
| Tool use · micro average | — | [58](#metric-58) · [59](#metric-59) · [60](#metric-60) |

## Metric 51

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall · ranked | Accuracy | 0–100 | 68.49529780564264 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 52

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| BFCL_Single | Accuracy | 0–1 | 0.8096885813148789 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 53

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| BFCL_Parallel | Accuracy | 0–1 | 0.7311827956989247 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 54

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| ACEBench_Single | Accuracy | 0–1 | 0.4951923076923077 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 55

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| ACEBench_Parallel | Accuracy | 0–1 | 0.5 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 56

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| SmartInteract | Accuracy | 0–1 | 0.6347305389221557 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 57

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Parallel total | Accuracy | 0–1 | 0.6869565217391305 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 58

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool use · micro average | micro_precision | 0–1 | 0.9855126300148589 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 59

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool use · micro average | micro_recall | 0–1 | 0.9567255679769203 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 60

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool use · micro average | micro_f1 | 0–1 | 0.9709057639524246 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
