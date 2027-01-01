# AsyncVoiceBench · seeduplex-1.2.6.1

[Compare models](../../benchmarks/async-voice-bench.md) · [Configuration JSON](seeduplex.json) · [Record bundle](../../../../records/async-voice-bench/v4.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **61.69933554817276 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | episodes |
| Counts for ranked subsets | All scopes reported |
| Planned | 100 |
| Valid at collection | 100 |
| Scored | 100 |
| Unscored | 0 |
| Sample coverage (%) | 100.0 |
| Denominator rule | Average episode Pass@1 and answered follow-ups divided by eligible follow-ups. A missing follow-up answer on an eligible question is a failure. Never use episodes as the question denominator. |
| Source | Collection code, Request settings |
| Scoring input | Tool events and answer windows |
| ASR | Qwen3-ASR-1.7B |
| Evaluator | Rules, episode judge gpt-5.2-2025-12-11 |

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
| response_mode | S2S with tools |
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

[Row 81](#metric-81) · [Row 82](#metric-82)

| Setting | Value |
| :--- | :--- |
| Configuration | seeduplex-1.2.6.1 |
| model | seeduplex |
| requested_model | 1.2.6.1 |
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
| session_model | 1.2.6.1 |
| input_audio | rate=16000, type=pcm |
| output_audio | rate=24000, type=pcm_s16le |
| request_scope | sampled session requests and handshakes |
| Mode | S2S with tools |
| Valid / planned at collection | 100/100 (100.00%) |
| Request scope | 10 · sampled session requests and handshakes |
| Settings (10) | input_audio={'rate': 16000, 'type': 'pcm'}, output_audio={'rate': 24000, 'type': 'pcm_s16le'}, session_model=1.2.6.1, voice=zh_female_vv_jupiter_bigtts |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Pass@1 and follow-up answer rate, equally weighted. |
| judge_model | Rules, episode judge gpt-5.2-2025-12-11 |
| asr | Qwen3-ASR-1.7B |
| method | Rules, episode judge gpt-5.2-2025-12-11 |
| judge_reasoning_effort | medium |
| followups_answered | 242 |
| followups | 301 |
| answer_source | Tool events and answer windows |
| dataset_revision | Not recorded |
| scorer_revision | Not recorded |

### Counts by metric

| Row | Metric | Numerator / denominator |
| :--- | ---: | ---: |
| [82](#metric-82) | Follow-Up Answer Rate | 242/301 |

Dataset inventory sizes can differ from the number of scored examples.

| Input list | Items |
| :--- | ---: |
| English · 100 episodes | 100 |

## Subsets

Scored counts can differ from valid inputs at collection. A dash indicates an unknown count.

| Subset | Scored / planned | Metric rows |
| :--- | :--- | :--- |
| Asynchronous Tasks | 100/100 (100.00%) | [81](#metric-81) · [82](#metric-82) · [83](#metric-83) |
| Whole episode · all | — | [84](#metric-84) · [85](#metric-85) · [86](#metric-86) · [87](#metric-87) · [88](#metric-88) · [89](#metric-89) · [90](#metric-90) · [91](#metric-91) · [92](#metric-92) · [93](#metric-93) · [94](#metric-94) |

## Metric 81

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Asynchronous Tasks | Pass@1 | 0–1 | 0.43 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 82

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Asynchronous Tasks | Follow-Up Answer Rate | 0–1 | 0.8039867109634552 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 83

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Asynchronous Tasks | Follow-Up Latency (P50) | s | 2.23 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 84

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Whole episode · all | Tool selection | 0–1 | 0.9136 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 85

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Whole episode · all | Argument accuracy | 0–1 | 0.8133 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 86

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Whole episode · all | Interaction success rate | 0–1 | 0.06 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 87

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Whole episode · all | Response quality | 0–1 | 0.626 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 88

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Whole episode · all | Naturalness | 0–1 | 0.6249 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 89

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Whole episode · all | Follow-up latency P90 (s) | s | 3.38 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 90

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Whole episode · all | Naturalness · dispatch | 0–1 | 0.7248 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 91

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Whole episode · all | Naturalness · wait | 0–1 | 0.755 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 92

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Whole episode · all | Naturalness · delivery | 0–1 | 0.1875 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 93

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Whole episode · all | Dispatch silence P50 (s) | s | 3.28 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 94

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Whole episode · all | Overlaps per episode | / ep | 0.05 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
