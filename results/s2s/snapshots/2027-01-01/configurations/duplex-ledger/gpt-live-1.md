# DuplexLedger · gpt-live-1 (sol, low)

[Compare models](../../benchmarks/duplex-ledger.md) · [Configuration JSON](gpt-live-1.json) · [Record bundle](../../../../records/duplex-ledger/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **37.85377358490566 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | sessions |
| Counts for ranked subsets | All scopes reported |
| Planned | 857 |
| Valid at collection | 849 |
| Scored | 848 |
| Unscored | 9 |
| Sample coverage (%) | 98.95 |
| Numerator | 642 |
| Denominator | 1696 |
| Denominator unit | latest-value questions |
| Denominator rule | Divide correct latest values by latest-value questions in the final window. Session coverage and original-window diagnostics have separate counts. |
| Source | Per-example traces, Collection code, Run settings and protocol |
| Scoring input | ASR transcripts |
| ASR | Whisper small |
| Evaluator | exact-first-v1 |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 384 |
| Direct | 465 |
| Silent without delegation | 0 |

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
| response_mode | S2S |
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

[Row 37](#metric-37)

| Setting | Value |
| :--- | :--- |
| Configuration | gpt-live-1 (sol, low) |
| model | gpt-live-1 |
| requested_model | gpt-live-1 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (VAD not sent) |
| response_mode | S2S |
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
| Mode | S2S |
| Valid / planned at collection | 849/857 (99.07%) |
| Request scope | 10 · sampled session requests and handshakes |
| Settings (10) | backend=gpt-6.1-sol, delegation=responses, input_audio={'rate': 24000, 'type': 'audio/pcm'}, output_audio={'rate': 24000, 'type': 'audio/pcm'}, reasoning_effort=low, session_model=gpt-live-1, voice=marin |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Latest-value accuracy × 100 with exact match preferred in the final window. |
| judge_model | Not recorded |
| asr | Whisper small |
| latest_value_correct | 642 |
| questions | 1696 |
| sessions_scored | 848 |
| method | exact-first-v1 |
| metric_version | duplexledger-offline-metric-1.0+exact-first-v1 |
| numerator | 642 |
| denominator | 1696 |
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
| Scored scope | 848/857 (98.95%) | [37](#metric-37) · [38](#metric-38) · [39](#metric-39) · [40](#metric-40) |
| Original window and rule (reference) | 782/857 (91.25%) | [41](#metric-41) · [42](#metric-42) · [43](#metric-43) · [44](#metric-44) · [45](#metric-45) |

## Metric 37

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scored scope | Latest Value Accuracy | 0–1 | 0.3785377358490566 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 38

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scored scope | Response Rate | 0–1 | 0.9832940251572327 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 39

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scored scope | Distractor Rejection Accuracy | 0–1 | 0.6438679245283019 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 40

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scored scope | Summary Fact Coverage | 0–1 | 0.1268704140461216 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 41

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Original window and rule (reference) | Latest-value accuracy | 0–1 | 0.3631713554987212 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 42

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Original window and rule (reference) | Answer rate | 0–1 | 0.9833759590792839 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 43

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Original window and rule (reference) | Memory questions | Count | 4692 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 44

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Original window and rule (reference) | Latest-value questions | Count | 1564 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 45

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Original window and rule (reference) | Scored sessions | Count | 782 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
