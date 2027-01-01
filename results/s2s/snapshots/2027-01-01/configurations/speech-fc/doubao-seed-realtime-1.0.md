# SpeechFC · doubao-seed-realtime-1.0 (1.3.0.0)

[Compare models](../../benchmarks/speech-fc.md) · [Configuration JSON](doubao-seed-realtime-1.0.json) · [Record bundle](../../../../records/speech-fc/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **56.68756530825496 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

1,085 correct out of 1,914 scored. Missing calls or mistyped arguments in a completed response count as errors.

1,454 standard cases and 460 parallel cases. The parallel subtotal overlaps the BFCL and ACEBench breakdowns. Function-name micro metrics cannot substitute for argument accuracy.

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
| Numerator | 1085 |
| Denominator | 1914 |
| Denominator unit | questions |
| Denominator rule | Use scored requests. A missing call or invalid argument in a completed answer is a failed request. Exclude documented technical skips. Diagnostic tool counts can overlap. |
| Source | Collection code, Request settings |
| Scoring input | Native tool events |
| ASR | No external ASR |
| Evaluator | Strict SpeechFC matching |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| BFCL_Single | questions | 578 | 578 | 578 | 78.37370242214533 | — | — | — | — | — |
| BFCL_Parallel | questions | 372 | 372 | 372 | 45.698924731182785 | — | — | — | — | — |
| ACEBench_Single | questions | 208 | 208 | 208 | 40.384615384615394 | — | — | — | — | — |
| ACEBench_Parallel | questions | 88 | 88 | 88 | 3.4090909090909087 | — | — | — | — | — |
| SmartInteract | questions | 668 | 668 | 668 | 56.137724550898206 | — | — | — | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | doubao-seed-realtime-1.0 |
| requested_model | 1.3.0.0 |
| voice | zh_female_vv_jupiter_bigtts |
| voice_source | Run configuration |
| turn_detection | Server turn detection, VAD not sent |
| response_mode | S2S with tools |
| delegation | False |
| backend | Not applicable |
| reasoning_effort | Not applicable |
| effort_scope | Not specified |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | 1.3.0.0 |
| mode | Native front end |
| input_audio | 16 kHz PCM16 |
| output_audio | 24 kHz PCM16 |
| frontend | Doubao-Seed-Realtime-1.0 |

### Component 1

[Row 51](#metric-51)

| Setting | Value |
| :--- | :--- |
| Configuration | doubao-seed-realtime-1.0 (1.3.0.0) |
| model | doubao-seed-realtime-1.0 |
| requested_model | 1.3.0.0 |
| voice | zh_female_vv_jupiter_bigtts |
| voice_source | Run configuration |
| turn_detection | Server turn detection, VAD not sent |
| response_mode | S2S with tools |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | Not recorded |
| effort_scope | Not specified |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | 1.3.0.0 |
| mode | Native front end |
| input_audio | 16 kHz PCM16 |
| output_audio | 24 kHz PCM16 |
| frontend | Doubao-Seed-Realtime-1.0 |
| Mode | S2S with tools |
| Valid / planned at collection | 1914/1914 (100.00%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Tool call accuracy. |
| judge_model | Not recorded |
| asr | No external ASR |
| method | Strict SpeechFC matching |
| correct | 1085 |
| scored | 1914 |
| planned | 1914 |
| numerator | 1085 |
| denominator | 1914 |
| denominator_unit | questions |
| answer_source | Native tool events |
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
| Tool use · micro average | 1914/1914 (100.00%) | [58](#metric-58) · [59](#metric-59) · [60](#metric-60) |

## Metric 51

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall · ranked | Accuracy | 0–100 | 56.68756530825496 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 52

**578 questions**. Accuracy with native argument types on a 0–1 scale.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| BFCL_Single | Accuracy | 0–1 | 0.7837370242214533 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 53

**372 questions**. Accuracy with native argument types on a 0–1 scale.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| BFCL_Parallel | Accuracy | 0–1 | 0.4569892473118279 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 54

**208 questions**. Accuracy with native argument types on a 0–1 scale.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| ACEBench_Single | Accuracy | 0–1 | 0.4038461538461539 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 55

**88 questions**. Accuracy with native argument types on a 0–1 scale.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| ACEBench_Parallel | Accuracy | 0–1 | 0.03409090909090909 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 56

**668 questions**. Accuracy with native argument types on a 0–1 scale.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| SmartInteract | Accuracy | 0–1 | 0.561377245508982 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 57

**460 questions**. Combined BFCL and ACEBench parallel cases. Already counted in both subsets.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Parallel total | Accuracy | 0–1 | 0.3760869565217391 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 58

**1,914 questions**. Match function-name multisets per question. Micro precision and recall use predicted and reference call counts respectively. F1 is their harmonic mean.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool use · micro average | micro_precision | 0–1 | 0.9841269841269841 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 59

**1,914 questions**. Match function-name multisets per question. Micro precision and recall use predicted and reference call counts respectively. F1 is their harmonic mean.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool use · micro average | micro_recall | 0–1 | 0.7825459790840246 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 60

**1,914 questions**. Match function-name multisets per question. Micro precision and recall use predicted and reference call counts respectively. F1 is their harmonic mean.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Tool use · micro average | micro_f1 | 0–1 | 0.8718360787464845 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
