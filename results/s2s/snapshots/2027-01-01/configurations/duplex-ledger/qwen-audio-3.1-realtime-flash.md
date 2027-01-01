# DuplexLedger · qwen-audio-3.1-realtime-flash

[Compare models](../../benchmarks/duplex-ledger.md) · [Configuration JSON](qwen-audio-3.1-realtime-flash.json) · [Record bundle](../../../../records/duplex-ledger/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **30.51341890315052 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

857 independent Flash sessions. The client stopped queued playback at timeout, which can shorten the scoring window.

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
| Numerator | 523 |
| Denominator | 1714 |
| Denominator unit | latest-value questions |
| Denominator rule | Divide correct latest values by latest-value questions in the final window. Session coverage and original-window diagnostics have separate counts. |
| Source | Session receipts, Run settings and protocol |
| Scoring input | ASR transcripts |
| ASR | Whisper small |
| Evaluator | exact-first-v1 |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | qwen-audio-3.1-realtime-flash |
| requested_model | qwen-audio-3.1-realtime-flash |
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
| playback_timeout | stop queued audio locally |

### Component 1

[Row 37](#metric-37)

| Setting | Value |
| :--- | :--- |
| Configuration | qwen-audio-3.1-realtime-flash |
| model | qwen-audio-3.1-realtime-flash |
| requested_model | qwen-audio-3.1-realtime-flash |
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
| playback_timeout | stop queued audio locally |
| Mode | S2S |
| Valid / planned at collection | 857/857 (100.00%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Latest-value accuracy × 100 with exact match preferred in the final window. |
| judge_model | Not recorded |
| asr | Whisper small |
| latest_value_correct | 523 |
| questions | 1714 |
| sessions_scored | 857 |
| method | exact-first-v1 |
| numerator | 523 |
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
| Scored scope | Latest Value Accuracy | 0–1 | 0.3051341890315052 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 38

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scored scope | Response Rate | 0–1 | 0.9877479579929989 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 39

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scored scope | Distractor Rejection Accuracy | 0–1 | 0.9894982497082847 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 40

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scored scope | Summary Fact Coverage | 0–1 | 0.134885906910411 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 41

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Original window and rule (reference) | Latest-value accuracy | 0–1 | 0.3033838973162194 | Diagnostic |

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
