# Duplex-MPE · qwen-audio-3.1-live

[Compare models](../../benchmarks/duplex-mpe.md) · [Configuration JSON](qwen-audio-3.1-live.json) · [Record bundle](../../../../records/duplex-mpe/v4.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **74.9118961829063 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | sessions |
| Counts for ranked subsets | All scopes reported |
| Planned | 4000 |
| Valid at collection | 3997 |
| Scored | 3997 |
| Unscored | 3 |
| Sample coverage (%) | 99.92 |
| Denominator rule | Pool explicit and implicit counts per measure. Initiation, conditional accuracy, silence and yield use their respective opportunities. Silence on a required response is not a technical exclusion. |
| Source | Session receipts, Per-example traces, Request settings |
| Scoring input | Speech windows and transcripts |
| ASR | Qwen3-ASR-1.7B |
| Evaluator | qwen4-max and timing rules |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 1456 |
| Direct | 2537 |
| Silent without delegation | 4 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Explicit | items | 2000 | 1999 | 1999 | 75.24790518805773 | — | — | — | — | — |
| Implicit | items | 2000 | 1998 | 1998 | 74.58031412390619 | — | — | — | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes request details.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | qwen-audio-3.1-live |
| requested_model | qwen-audio-3.1-live |
| voice | yunshu |
| voice_source | Run configuration |
| turn_detection | duplex |
| response_mode | S2S including silence |
| delegation | Responses |
| backend | qwen4-max |
| reasoning_effort | Not sent or echoed |
| effort_scope | Not sent or echoed |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | qwen-audio-4.0-realtime-preview |
| mode | type=duplex |
| input_audio | pcm |
| output_audio | pcm |
| request_scope | sampled session requests and handshakes |

### Component 1

[Row 155](#metric-155) · [Row 156](#metric-156) · [Row 157](#metric-157) · [Row 158](#metric-158)

| Setting | Value |
| :--- | :--- |
| Configuration | qwen-audio-3.1-live |
| model | qwen-audio-3.1-live |
| requested_model | qwen-audio-3.1-live |
| voice | yunshu |
| voice_source | Run configuration |
| turn_detection | duplex |
| response_mode | S2S including silence |
| delegation | Responses |
| backend | qwen4-max |
| reasoning_effort | Not recorded |
| effort_scope | Not sent or echoed |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | qwen-audio-4.0-realtime-preview |
| mode | type=duplex |
| input_audio | pcm |
| output_audio | pcm |
| request_scope | sampled session requests and handshakes |
| Mode | S2S including silence |
| Valid / planned at collection | 3997/4000 (99.92%) |
| Request scope | 10 · sampled session requests and handshakes |
| Settings (10) | backend=qwen4-max, delegation=responses, input_audio=pcm, mode={'type': 'duplex'}, output_audio=pcm, session_model=qwen-audio-4.0-realtime-preview, voice=yunshu |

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
| [155](#metric-155) | Response Initiation | 3819/3997 |
| [156](#metric-156) | Conditional Answer Accuracy | 2200/3853 |
| [157](#metric-157) | Silence Preservation | 39435/40686 |
| [158](#metric-158) | Answering Window Yield | 1619/3233 |

Dataset inventory sizes can differ from the number of scored examples.

| Input list | Items |
| :--- | ---: |
| Explicit / Implicit | 4000 |

## Subsets

Scored counts can differ from valid inputs at collection. A dash indicates an unknown count.

| Subset | Scored / planned | Metric rows |
| :--- | :--- | :--- |
| Explicit + Implicit | 3997/4000 (99.92%) | [155](#metric-155) · [156](#metric-156) · [157](#metric-157) · [158](#metric-158) |
| Explicit | 1999/2000 (99.95%) | [159](#metric-159) · [160](#metric-160) · [161](#metric-161) · [162](#metric-162) · [163](#metric-163) · [164](#metric-164) |
| Implicit | 1998/2000 (99.90%) | [165](#metric-165) · [166](#metric-166) · [167](#metric-167) · [168](#metric-168) · [169](#metric-169) · [170](#metric-170) |

## Metric 155

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit + Implicit | Response Initiation | 0–1 | 0.9554665999499625 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 156

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit + Implicit | Conditional Answer Accuracy | 0–1 | 0.5709836491045939 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 157

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit + Implicit | Silence Preservation | 0–1 | 0.9692523226662734 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 158

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit + Implicit | Answering Window Yield | 0–1 | 0.5007732755954222 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 159

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit | Initial response rate | 0–1 | 0.9774887443721861 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 160

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit | Conditional accuracy | 0–1 | 0.5683087861858812 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 161

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit | Silence retention | 0–1 | 0.9690387261647336 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 162

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit | Response window output | 0–1 | 0.495079950799508 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 163

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit | Response coverage | 0–1 | 0.984992496248124 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 164

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit | Window response rate | 0–1 | 0.8963350785340314 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 165

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Implicit | Initial response rate | 0–1 | 0.9334334334334334 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 166

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Implicit | Conditional accuracy | 0–1 | 0.5737791932059448 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 167

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Implicit | Silence retention | 0–1 | 0.9694660241911692 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 168

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Implicit | Response window output | 0–1 | 0.5065339141257 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 169

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Implicit | Response coverage | 0–1 | 0.9429429429429429 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 170

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Implicit | Window response rate | 0–1 | 0.8842325825039288 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
