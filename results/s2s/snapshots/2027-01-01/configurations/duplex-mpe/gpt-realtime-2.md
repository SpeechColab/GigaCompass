# Duplex-MPE · gpt-realtime-2 (high)

[Compare models](../../benchmarks/duplex-mpe.md) · [Configuration JSON](gpt-realtime-2.json) · [Record bundle](../../../../records/duplex-mpe/v4.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **76.91257973182488 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | sessions |
| Counts for ranked subsets | All scopes reported |
| Planned | 4000 |
| Valid at collection | 3992 |
| Scored | 3992 |
| Unscored | 8 |
| Sample coverage (%) | 99.8 |
| Denominator rule | Pool explicit and implicit counts per measure. Initiation, conditional accuracy, silence and yield use their respective opportunities. Silence on a required response is not a technical exclusion. |
| Source | Run settings and protocol, Scoring reports |
| Scoring input | Speech windows and transcripts |
| ASR | Qwen3-ASR-1.7B |
| Evaluator | qwen4-max and timing rules |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Explicit | items | 2000 | 1996 | 1996 | 78.27363691424436 | — | — | — | — | — |
| Implicit | items | 2000 | 1996 | 1996 | 75.52138075561561 | — | — | — | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes request details.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | gpt-realtime-2 |
| requested_model | gpt-realtime-2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | server_vad · 500 ms |
| response_mode | S2S including silence |
| delegation | False |
| backend | Not applicable |
| reasoning_effort | high |
| effort_scope | Model |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | gpt-realtime-2 |
| mode | create_response=True, interrupt_response=True, prefix_padding_ms=300, silence_duration_ms=500, threshold=0.5, type=server_vad |
| input_audio | rate=24000, type=audio/pcm |
| output_audio | rate=24000, type=audio/pcm |
| request_scope | sampled session requests and handshakes |

### Component 1

[Row 155](#metric-155) · [Row 156](#metric-156) · [Row 157](#metric-157) · [Row 158](#metric-158)

| Setting | Value |
| :--- | :--- |
| Configuration | gpt-realtime-2 (high) |
| model | gpt-realtime-2 |
| requested_model | gpt-realtime-2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | server_vad · 500 ms |
| response_mode | S2S including silence |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | high |
| effort_scope | Model |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | gpt-realtime-2 |
| mode | create_response=True, interrupt_response=True, prefix_padding_ms=300, silence_duration_ms=500, threshold=0.5, type=server_vad |
| input_audio | rate=24000, type=audio/pcm |
| output_audio | rate=24000, type=audio/pcm |
| request_scope | sampled session requests and handshakes |
| Mode | S2S including silence |
| Valid / planned at collection | 3992/4000 (99.80%) |
| Request scope | 10 · sampled session requests and handshakes |
| Settings (10) | input_audio={'rate': 24000, 'type': 'audio/pcm'}, mode={'create_response': True, 'interrupt_response': True, 'prefix_padding_ms': 300, 'silence_duration_ms': 500, 'threshold': 0.5, 'type': 'server_vad'}, output_audio={'rate': 24000, 'type': 'audio/pcm'}, reasoning_effort=high, session_model=gpt-realtime-2, voice=marin |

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
| [155](#metric-155) | Response Initiation | 3800/3992 |
| [156](#metric-156) | Conditional Answer Accuracy | 3353/3801 |
| [157](#metric-157) | Silence Preservation | 39884/40634 |
| [158](#metric-158) | Answering Window Yield | 890/3411 |

Dataset inventory sizes can differ from the number of scored examples.

| Input list | Items |
| :--- | ---: |
| Explicit / Implicit | 4000 |

## Subsets

Scored counts can differ from valid inputs at collection. A dash indicates an unknown count.

| Subset | Scored / planned | Metric rows |
| :--- | :--- | :--- |
| Explicit + Implicit | 3992/4000 (99.80%) | [155](#metric-155) · [156](#metric-156) · [157](#metric-157) · [158](#metric-158) |
| Explicit | 1996/2000 (99.80%) | [159](#metric-159) · [160](#metric-160) · [161](#metric-161) · [162](#metric-162) · [163](#metric-163) · [164](#metric-164) |
| Implicit | 1996/2000 (99.80%) | [165](#metric-165) · [166](#metric-166) · [167](#metric-167) · [168](#metric-168) · [169](#metric-169) · [170](#metric-170) |

## Metric 155

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit + Implicit | Response Initiation | 0–1 | 0.9519038076152304 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 156

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit + Implicit | Conditional Answer Accuracy | 0–1 | 0.8821362799263351 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 157

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit + Implicit | Silence Preservation | 0–1 | 0.9815425505734114 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 158

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit + Implicit | Answering Window Yield | 0–1 | 0.2609205511580182 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 159

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit | Initial response rate | 0–1 | 0.9834669338677354 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 160

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit | Conditional accuracy | 0–1 | 0.8986761710794298 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 161

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit | Silence retention | 0–1 | 0.9823300684156125 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 162

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit | Response window output | 0–1 | 0.2664723032069971 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 163

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit | Response coverage | 0–1 | 0.9839679358717435 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 164

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit | Window response rate | 0–1 | 0.9198113207547169 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 165

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Implicit | Initial response rate | 0–1 | 0.9203406813627254 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 166

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Implicit | Conditional accuracy | 0–1 | 0.864452912357104 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 167

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Implicit | Silence retention | 0–1 | 0.9807550327312103 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 168

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Implicit | Response window output | 0–1 | 0.2553066037735849 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 169

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Implicit | Response coverage | 0–1 | 0.9203406813627254 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 170

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Implicit | Window response rate | 0–1 | 0.9088050314465409 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
