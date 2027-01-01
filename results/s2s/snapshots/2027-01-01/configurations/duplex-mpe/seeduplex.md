# Duplex-MPE · seeduplex-1.2.6.1

[Compare models](../../benchmarks/duplex-mpe.md) · [Configuration JSON](seeduplex.json) · [Record bundle](../../../../records/duplex-mpe/v4.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **69.22747285983327 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | sessions |
| Counts for ranked subsets | All scopes reported |
| Planned | 4000 |
| Valid at collection | 4000 |
| Scored | 4000 |
| Unscored | 0 |
| Sample coverage (%) | 100.0 |
| Denominator rule | Pool explicit and implicit counts per measure. Initiation, conditional accuracy, silence and yield use their respective opportunities. Silence on a required response is not a technical exclusion. |
| Source | Collection code, Request settings |
| Scoring input | Speech windows and transcripts |
| ASR | Qwen3-ASR-1.7B |
| Evaluator | qwen4-max and timing rules |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Explicit | items | 2000 | 2000 | 2000 | 69.74053706808968 | — | — | — | — | — |
| Implicit | items | 2000 | 2000 | 2000 | 68.71431825217353 | — | — | — | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes request details.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | seeduplex |
| requested_model | 1.2.6.1 |
| voice | zh_female_vv_jupiter_bigtts |
| voice_source | Run configuration |
| turn_detection | Server turn detection, VAD not sent |
| response_mode | S2S including silence |
| delegation | False |
| backend | Not applicable |
| reasoning_effort | Not applicable |
| effort_scope | Not specified |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | 1.2.6.1 |
| input_audio | rate=16000, type=pcm |
| output_audio | rate=24000, type=pcm_s16le |
| request_scope | sampled session requests and handshakes |

### Component 1

[Row 155](#metric-155) · [Row 156](#metric-156) · [Row 157](#metric-157) · [Row 158](#metric-158)

| Setting | Value |
| :--- | :--- |
| Configuration | seeduplex-1.2.6.1 |
| model | seeduplex |
| requested_model | 1.2.6.1 |
| voice | zh_female_vv_jupiter_bigtts |
| voice_source | Run configuration |
| turn_detection | Server turn detection, VAD not sent |
| response_mode | S2S including silence |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | Not recorded |
| effort_scope | Not specified |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | 1.2.6.1 |
| input_audio | rate=16000, type=pcm |
| output_audio | rate=24000, type=pcm_s16le |
| request_scope | sampled session requests and handshakes |
| Mode | S2S including silence |
| Valid / planned at collection | 4000/4000 (100.00%) |
| Request scope | 10 · sampled session requests and handshakes |
| Settings (10) | input_audio={'rate': 16000, 'type': 'pcm'}, output_audio={'rate': 24000, 'type': 'pcm_s16le'}, session_model=1.2.6.1, voice=zh_female_vv_jupiter_bigtts |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Pool explicit and implicit counts, then average the four rates. |
| judge_model | qwen4-max and timing rules |
| asr | Qwen3-ASR-1.7B |
| method | qwen4-max and timing rules |
| judge_scope | Sampled saved judgment responses |
| evaluation_protocol | mpeval.unified.v3 |
| answer_source | Speech windows and transcripts |
| dataset_revision | Not recorded |
| scorer_revision | Not recorded |

### Counts by metric

| Row | Metric | Numerator / denominator |
| :--- | ---: | ---: |
| [155](#metric-155) | Response Initiation | 3679/4000 |
| [156](#metric-156) | Conditional Answer Accuracy | 3464/3993 |
| [157](#metric-157) | Silence Preservation | 36227/40720 |
| [158](#metric-158) | Answering Window Yield | 339/3678 |

Dataset inventory sizes can differ from the number of scored examples.

| Input list | Items |
| :--- | ---: |
| Explicit / Implicit | 4000 |

## Subsets

Scored counts can differ from valid inputs at collection. A dash indicates an unknown count.

| Subset | Scored / planned | Metric rows |
| :--- | :--- | :--- |
| Explicit + Implicit | 4000/4000 (100.00%) | [155](#metric-155) · [156](#metric-156) · [157](#metric-157) · [158](#metric-158) |
| Explicit | 2000/2000 (100.00%) | [159](#metric-159) · [160](#metric-160) · [161](#metric-161) · [162](#metric-162) · [163](#metric-163) · [164](#metric-164) |
| Implicit | 2000/2000 (100.00%) | [165](#metric-165) · [166](#metric-166) · [167](#metric-167) · [168](#metric-168) · [169](#metric-169) · [170](#metric-170) |

## Metric 155

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit + Implicit | Response Initiation | 0–1 | 0.91975 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 156

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit + Implicit | Conditional Answer Accuracy | 0–1 | 0.8675181567743552 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 157

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit + Implicit | Silence Preservation | 0–1 | 0.8896611001964636 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 158

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit + Implicit | Answering Window Yield | 0–1 | 0.09216965742251224 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 159

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit | Initial response rate | 0–1 | 0.9255 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 160

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit | Conditional accuracy | 0–1 | 0.8748748748748749 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 161

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit | Silence retention | 0–1 | 0.8902259332023575 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 162

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit | Response window output | 0–1 | 0.09902067464635474 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 163

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit | Response coverage | 0–1 | 0.999 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 164

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit | Window response rate | 0–1 | 0.9963369963369964 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 165

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Implicit | Initial response rate | 0–1 | 0.914 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 166

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Implicit | Conditional accuracy | 0–1 | 0.8601503759398497 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 167

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Implicit | Silence retention | 0–1 | 0.8890962671905698 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 168

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Implicit | Response window output | 0–1 | 0.08532608695652173 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 169

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Implicit | Response coverage | 0–1 | 0.9975 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 170

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Implicit | Window response rate | 0–1 | 0.9921507064364207 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
