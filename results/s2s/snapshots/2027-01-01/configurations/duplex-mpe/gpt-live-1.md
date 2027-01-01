# Duplex-MPE · gpt-live-1 (sol, low)

[Compare models](../../benchmarks/duplex-mpe.md) · [Configuration JSON](gpt-live-1.json) · [Record bundle](../../../../records/duplex-mpe/v4.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **74.89019884510873 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | sessions |
| Counts for ranked subsets | All scopes reported |
| Planned | 4000 |
| Valid at collection | 3995 |
| Scored | 3995 |
| Unscored | 5 |
| Sample coverage (%) | 99.88 |
| Denominator rule | Pool explicit and implicit counts per measure. Initiation, conditional accuracy, silence and yield use their respective opportunities. Silence on a required response is not a technical exclusion. |
| Source | Per-example traces, Collection code, Run settings and protocol |
| Scoring input | Speech windows and transcripts |
| ASR | Qwen3-ASR-1.7B |
| Evaluator | qwen4-max and timing rules |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 3343 |
| Direct | 652 |
| Silent without delegation | 0 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Explicit | items | 2000 | 1999 | 1999 | 76.27912994988876 | 1653 | — | 346 | — | — |
| Implicit | items | 2000 | 1996 | 1996 | 73.49243143078499 | 1690 | — | 306 | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes request details.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | gpt-live-1 |
| requested_model | gpt-live-1 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (VAD not sent) |
| response_mode | S2S including silence |
| delegation | Responses |
| backend | gpt-6.1-sol |
| reasoning_effort | low |
| effort_scope | Backend |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | gpt-live-1 |
| input_audio | rate=24000, type=audio/pcm |
| output_audio | rate=24000, type=audio/pcm |
| request_scope | sampled session requests and handshakes |

### Component 1

[Row 155](#metric-155) · [Row 156](#metric-156) · [Row 157](#metric-157) · [Row 158](#metric-158)

| Setting | Value |
| :--- | :--- |
| Configuration | gpt-live-1 (sol, low) |
| model | gpt-live-1 |
| requested_model | gpt-live-1 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (VAD not sent) |
| response_mode | S2S including silence |
| delegation | Responses |
| backend | gpt-6.1-sol |
| reasoning_effort | low |
| effort_scope | Backend |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | gpt-live-1 |
| input_audio | rate=24000, type=audio/pcm |
| output_audio | rate=24000, type=audio/pcm |
| request_scope | sampled session requests and handshakes |
| Mode | S2S including silence |
| Valid / planned at collection | 3995/4000 (99.88%) |
| Request scope | 10 · sampled session requests and handshakes |
| Settings (10) | backend=gpt-6.1-sol, delegation=responses, input_audio={'rate': 24000, 'type': 'audio/pcm'}, output_audio={'rate': 24000, 'type': 'audio/pcm'}, reasoning_effort=low, session_model=gpt-live-1, voice=marin |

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
| [155](#metric-155) | Response Initiation | 3936/3995 |
| [156](#metric-156) | Conditional Answer Accuracy | 3139/3958 |
| [157](#metric-157) | Silence Preservation | 38286/40669 |
| [158](#metric-158) | Answering Window Yield | 594/2153 |

Dataset inventory sizes can differ from the number of scored examples.

| Input list | Items |
| :--- | ---: |
| Explicit / Implicit | 4000 |

## Subsets

Scored counts can differ from valid inputs at collection. A dash indicates an unknown count.

| Subset | Scored / planned | Metric rows |
| :--- | :--- | :--- |
| Explicit + Implicit | 3995/4000 (99.88%) | [155](#metric-155) · [156](#metric-156) · [157](#metric-157) · [158](#metric-158) |
| Explicit | 1999/2000 (99.95%) | [159](#metric-159) · [160](#metric-160) · [161](#metric-161) · [162](#metric-162) · [163](#metric-163) · [164](#metric-164) |
| Implicit | 1996/2000 (99.80%) | [165](#metric-165) · [166](#metric-166) · [167](#metric-167) · [168](#metric-168) · [169](#metric-169) · [170](#metric-170) |

## Metric 155

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit + Implicit | Response Initiation | 0–1 | 0.9852315394242803 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 156

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit + Implicit | Conditional Answer Accuracy | 0–1 | 0.7930773117736231 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 157

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit + Implicit | Silence Preservation | 0–1 | 0.9414050013523814 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 158

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit + Implicit | Answering Window Yield | 0–1 | 0.2758941012540641 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 159

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit | Initial response rate | 0–1 | 0.9879939969984992 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 160

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit | Conditional accuracy | 0–1 | 0.8591549295774648 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 161

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit | Silence retention | 0–1 | 0.9425061425061425 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 162

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit | Response window output | 0–1 | 0.2615101289134438 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 163

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit | Response coverage | 0–1 | 0.9944972486243121 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 164

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit | Window response rate | 0–1 | 0.9858638743455498 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 165

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Implicit | Initial response rate | 0–1 | 0.9824649298597194 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 166

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Implicit | Conditional accuracy | 0–1 | 0.7263959390862944 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 167

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Implicit | Silence retention | 0–1 | 0.9403021802254048 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 168

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Implicit | Response window output | 0–1 | 0.2905342080599813 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 169

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Implicit | Response coverage | 0–1 | 0.9869739478957916 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 170

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Implicit | Window response rate | 0–1 | 0.9863660199265862 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
