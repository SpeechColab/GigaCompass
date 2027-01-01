# DuplexLedger · qwen-audio-3.1-realtime-plus

[Compare models](../../benchmarks/duplex-ledger.md) · [Configuration JSON](qwen-audio-3.1-realtime-plus.json) · [Record bundle](../../../../records/duplex-ledger/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **29.57992998833139 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | sessions |
| Counts for ranked subsets | All scopes reported |
| Planned | 857 |
| Valid at collection | 857 |
| Scored | 857 |
| Unscored | 0 |
| Sample coverage (%) | 100.0 |
| Numerator | 507 |
| Denominator | 1714 |
| Denominator unit | latest-value questions |
| Denominator rule | Divide correct latest values by latest-value questions in the final window. Session coverage and original-window diagnostics have separate counts. |
| Source | Run settings and protocol, Scoring reports |
| Scoring input | ASR transcripts |
| ASR | Whisper small |
| Evaluator | exact-first-v1 |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes request details.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | qwen-audio-3.1-realtime-plus |
| requested_model | qwen-audio-3.1-realtime-plus |
| voice | longanqian_v3.1 |
| voice_source | Run configuration |
| turn_detection | smart_turn_v2 (3000 ms acknowledged) |
| response_mode | S2S |
| delegation | False |
| backend | Not applicable |
| reasoning_effort | Not applicable |
| effort_scope | Not specified |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | qwen-audio-3.1-realtime-plus |
| mode | silence_duration_ms=3000, threshold=0.5, type=smart_turn_v2 |
| input_audio | pcm |
| output_audio | pcm |
| request_scope | sampled session requests and handshakes |

### Component 1

[Row 37](#metric-37)

| Setting | Value |
| :--- | :--- |
| Configuration | qwen-audio-3.1-realtime-plus |
| model | qwen-audio-3.1-realtime-plus |
| requested_model | qwen-audio-3.1-realtime-plus |
| voice | longanqian_v3.1 |
| voice_source | Run configuration |
| turn_detection | smart_turn_v2 (3000 ms acknowledged) |
| response_mode | S2S |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | Not recorded |
| effort_scope | Not specified |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | qwen-audio-3.1-realtime-plus |
| mode | silence_duration_ms=3000, threshold=0.5, type=smart_turn_v2 |
| input_audio | pcm |
| output_audio | pcm |
| request_scope | sampled session requests and handshakes |
| Mode | S2S |
| Valid / planned at collection | 857/857 (100.00%) |
| Request scope | 10 · sampled session requests and handshakes |
| Settings (10) | input_audio=pcm, mode={'silence_duration_ms': 3000, 'threshold': 0.5, 'type': 'smart_turn_v2'}, output_audio=pcm, session_model=qwen-audio-3.1-realtime-plus, voice=longanqian_v3.1 |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Latest-value accuracy × 100 with exact match preferred in the final window. |
| judge_model | Not recorded |
| asr | Whisper small |
| latest_value_correct | 507 |
| questions | 1714 |
| sessions_scored | 857 |
| method | exact-first-v1 |
| metric_version | duplexledger-offline-metric-1.0+exact-first-v1 |
| numerator | 507 |
| denominator | 1714 |
| denominator_unit | latest-value questions |
| answer_source | ASR transcripts |
| dataset_revision | Not recorded |
| scorer_revision | Not recorded |

Dataset inventory sizes can differ from the number of scored examples.

| Input list | Items |
| :--- | ---: |
| v3.0.0 · all（dev + test） | 1094 |

## Subsets

Scored counts can differ from valid inputs at collection. A dash indicates an unknown count.

| Subset | Scored / planned | Metric rows |
| :--- | :--- | :--- |
| Scored scope | 857/857 (100.00%) | [37](#metric-37) · [38](#metric-38) · [39](#metric-39) · [40](#metric-40) |
| Original window and rule (reference) | 857/857 (100.00%) | [41](#metric-41) · [42](#metric-42) · [43](#metric-43) · [44](#metric-44) · [45](#metric-45) |

## Metric 37

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scored scope | Latest Value Accuracy | 0–1 | 0.2957992998833139 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 38

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scored scope | Response Rate | 0–1 | 0.9877479579929989 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 39

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scored scope | Distractor Rejection Accuracy | 0–1 | 0.9929988331388565 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 40

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scored scope | Summary Fact Coverage | 0–1 | 0.1475917282510048 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 41

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Original window and rule (reference) | Latest-value accuracy | 0–1 | 0.2952158693115519 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 42

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Original window and rule (reference) | Answer rate | 0–1 | 0.9877479579929989 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 43

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Original window and rule (reference) | Memory questions | Count | 5142 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 44

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Original window and rule (reference) | Latest-value questions | Count | 1714 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 45

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Original window and rule (reference) | Scored sessions | Count | 857 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
