# SpeechFC · qwen-audio-3.1-realtime-flash

[Compare models](../../benchmarks/speech-fc.md) · [Configuration JSON](qwen-audio-3.1-realtime-flash.json) · [Record bundle](../../../../records/speech-fc/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **83.07210031347962 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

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
| Numerator | 1590 |
| Denominator | 1914 |
| Denominator unit | questions |
| Denominator rule | Use scored requests. A missing call or invalid argument in a completed answer is a failed request. Exclude documented technical skips. Diagnostic tool counts can overlap. |
| Source | Run settings and protocol, Scoring reports |
| Scoring input | Native tool events |
| ASR | No external ASR |
| Evaluator | Strict SpeechFC matching |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| BFCL_Single | questions | 578 | 578 | 578 | 90.65743944636678 | — | — | — | — | — |
| BFCL_Parallel | questions | 372 | 372 | 372 | 83.87096774193549 | — | — | — | — | — |
| ACEBench_Single | questions | 208 | 208 | 208 | 66.34615384615384 | — | — | — | — | — |
| ACEBench_Parallel | questions | 88 | 88 | 88 | 76.13636363636364 | — | — | — | — | — |
| SmartInteract | questions | 668 | 668 | 668 | 82.18562874251496 | — | — | — | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | qwen-audio-3.1-realtime-flash |
| requested_model | qwen-audio-3.1-realtime-flash |
| voice | longanqian_v3.1 |
| voice_source | Run configuration |
| turn_detection | smart_turn_v2 |
| response_mode | S2S with tools |
| delegation | False |
| backend | Not applicable |
| reasoning_effort | Not applicable |
| effort_scope | Not specified |
| temperature | Not recorded |
| top_p | Not recorded |

### Component 1

[Row 51](#metric-51)

| Setting | Value |
| :--- | :--- |
| Configuration | qwen-audio-3.1-realtime-flash |
| model | qwen-audio-3.1-realtime-flash |
| requested_model | qwen-audio-3.1-realtime-flash |
| voice | longanqian_v3.1 |
| voice_source | Run configuration |
| turn_detection | smart_turn_v2 |
| response_mode | S2S with tools |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | Not recorded |
| effort_scope | Not specified |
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
| numerator | 1590 |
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
| Overall · ranked | Accuracy | 0–100 | 83.07210031347962 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 52

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| BFCL_Single | Accuracy | 0–1 | 0.9065743944636678 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 53

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| BFCL_Parallel | Accuracy | 0–1 | 0.8387096774193549 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 54

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| ACEBench_Single | Accuracy | 0–1 | 0.6634615384615384 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 55

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| ACEBench_Parallel | Accuracy | 0–1 | 0.7613636363636364 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 56

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| SmartInteract | Accuracy | 0–1 | 0.8218562874251496 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 57

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Parallel total | Accuracy | 0–1 | 0.8239130434782609 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 58

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool use · micro average | micro_precision | 0–1 | 0.991250455705432 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 59

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool use · micro average | micro_recall | 0–1 | 0.9805265055896142 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 60

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool use · micro average | micro_f1 | 0–1 | 0.985859318346628 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
