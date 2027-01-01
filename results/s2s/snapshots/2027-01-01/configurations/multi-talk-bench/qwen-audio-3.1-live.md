# MultiTalkBench · qwen-audio-3.1-live

[Compare models](../../benchmarks/multi-talk-bench.md) · [Configuration JSON](qwen-audio-3.1-live.json) · [Record bundle](../../../../records/multi-talk-bench/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **50.51386138613861 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

101 of 104 scored. Six roles judged again.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | role sessions |
| Counts for ranked subsets | All scopes reported |
| Planned | 104 |
| Valid at collection | 101 |
| Scored | 101 |
| Unscored | 3 |
| Sample coverage (%) | 97.12 |
| Denominator rule | Average valid meeting and target-role sessions. Keep valid silent and zero-score sessions. A handoff or a replacement judgment does not create a new role session. |
| Source | Session receipts, Per-example traces, Request settings |
| Scoring input | Native transcripts and timeline |
| ASR | No external ASR |
| Evaluator | qwen3.5-27b |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 53 |
| Direct | 48 |
| Silent without delegation | 0 |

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
| response_mode | S2S |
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

[Row 171](#metric-171)

| Setting | Value |
| :--- | :--- |
| Configuration | qwen-audio-3.1-live |
| model | qwen-audio-3.1-live |
| requested_model | qwen-audio-3.1-live |
| voice | yunshu |
| voice_source | Run configuration |
| turn_detection | duplex |
| response_mode | S2S |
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
| Mode | S2S |
| Valid / planned at collection | 101/104 (97.12%) |
| Request scope | 10 · sampled session requests and handshakes |
| Settings (10) | backend=qwen4-max, delegation=responses, input_audio=pcm, mode={'type': 'duplex'}, output_audio=pcm, session_model=qwen-audio-4.0-realtime-preview, voice=yunshu |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Mean score across valid role sessions. |
| judge_model | qwen3.5-27b |
| asr | No external ASR |
| revision | bailian-qwen35-27b-nonthinking-v1 |
| sessions_scored | 101 |
| method | qwen3.5-27b |
| answer_source | Native transcripts and timeline |
| dataset_revision | Not recorded |
| scorer_revision | Not recorded |

Dataset inventory sizes can differ from the number of scored examples.

| Input list | Items |
| :--- | ---: |
| Test · meeting × target role | 104 |

## Subsets

Scored counts can differ from valid inputs at collection. A dash indicates an unknown count.

| Subset | Scored / planned | Metric rows |
| :--- | :--- | :--- |
| Overall | 101/104 (97.12%) | [171](#metric-171) |
| Multi-Party Dialogue | — | [172](#metric-172) · [173](#metric-173) · [174](#metric-174) |
| Valid role sessions | 101/104 (97.12%) | [175](#metric-175) |
| Session diagnostics | — | [176](#metric-176) · [177](#metric-177) · [178](#metric-178) |

## Metric 171

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Mean score per session | 0–100 | 50.51386138613861 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 172

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Multi-Party Dialogue | General | 0–100 | 56.862 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 173

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Multi-Party Dialogue | Multi-Party Interaction (MPIQ) | 0–100 | 48.519 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 174

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Multi-Party Dialogue | Role-Specific | 0–100 | 46.161 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 175

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Valid role sessions | Scored sessions | Count | 101 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 176

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Session diagnostics | Silent sessions | Count | 17 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 177

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Session diagnostics | Zero-score sessions | Count | 24 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 178

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Session diagnostics | Sessions rescored for role formatting | Count | 6 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
