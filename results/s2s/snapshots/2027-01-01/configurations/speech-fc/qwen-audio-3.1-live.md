# SpeechFC · qwen-audio-3.1-live

[Compare models](../../benchmarks/speech-fc.md) · [Configuration JSON](qwen-audio-3.1-live.json) · [Record bundle](../../../../records/speech-fc/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **70.53898482469911 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | requests |
| Counts for ranked subsets | All scopes reported |
| Planned | 1914 |
| Valid at collection | 1911 |
| Scored | 1911 |
| Unscored | 3 |
| Sample coverage (%) | 99.84 |
| Numerator | 1348 |
| Denominator | 1911 |
| Denominator unit | questions |
| Denominator rule | Use scored requests. A missing call or invalid argument in a completed answer is a failed request. Exclude documented technical skips. Diagnostic tool counts can overlap. |
| Source | Run settings and protocol, Scoring reports |
| Scoring input | Native tool events |
| ASR | No external ASR |
| Evaluator | Strict SpeechFC matching |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| BFCL_Single | questions | 578 | 577 | 577 | 78.16291161178509 | — | — | — | — | — |
| BFCL_Parallel | questions | 372 | 372 | 372 | 68.81720430107526 | — | — | — | — | — |
| ACEBench_Single | questions | 208 | 208 | 208 | 47.115384615384606 | — | — | — | — | — |
| ACEBench_Parallel | questions | 88 | 88 | 88 | 53.40909090909091 | — | — | — | — | — |
| SmartInteract | questions | 668 | 666 | 666 | 74.47447447447448 | — | — | — | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | qwen-audio-3.1-live |
| requested_model | qwen-audio-3.1-live |
| voice | yunshu |
| voice_source | Run configuration |
| turn_detection | duplex |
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
| Configuration | qwen-audio-3.1-live |
| model | qwen-audio-3.1-live |
| requested_model | qwen-audio-3.1-live |
| voice | yunshu |
| voice_source | Run configuration |
| turn_detection | duplex |
| response_mode | S2S with tools |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | Not recorded |
| effort_scope | Not specified |
| temperature | Not recorded |
| top_p | Not recorded |
| Mode | S2S with tools |
| Valid / planned at collection | 1911/1914 (99.84%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Tool call accuracy. |
| method | Strict SpeechFC matching |
| asr | No external ASR |
| answer_source | Native tool events |
| numerator | 1348 |
| denominator | 1911 |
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
| Overall · ranked | 1911/1914 (99.84%) | [51](#metric-51) |
| BFCL_Single | 577/578 (99.83%) | [52](#metric-52) |
| BFCL_Parallel | 372/372 (100.00%) | [53](#metric-53) |
| ACEBench_Single | 208/208 (100.00%) | [54](#metric-54) |
| ACEBench_Parallel | 88/88 (100.00%) | [55](#metric-55) |
| SmartInteract | 666/668 (99.70%) | [56](#metric-56) |
| Parallel total | 460/460 (100.00%) | [57](#metric-57) |
| Tool use · micro average | — | [58](#metric-58) · [59](#metric-59) · [60](#metric-60) |

## Metric 51

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall · ranked | Accuracy | 0–100 | 70.53898482469911 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 52

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| BFCL_Single | Accuracy | 0–1 | 0.7816291161178509 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 53

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| BFCL_Parallel | Accuracy | 0–1 | 0.6881720430107526 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 54

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| ACEBench_Single | Accuracy | 0–1 | 0.4711538461538461 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 55

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| ACEBench_Parallel | Accuracy | 0–1 | 0.5340909090909091 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 56

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| SmartInteract | Accuracy | 0–1 | 0.7447447447447447 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 57

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Parallel total | Accuracy | 0–1 | 0.658695652173913 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 58

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool use · micro average | micro_precision | 0–1 | 0.9839807769323188 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 59

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool use · micro average | micro_recall | 0–1 | 0.8870036101083032 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 60

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool use · micro average | micro_f1 | 0–1 | 0.9329789253844694 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
