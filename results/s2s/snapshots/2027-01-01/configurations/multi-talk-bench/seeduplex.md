# MultiTalkBench · seeduplex-1.2.6.1

[Compare models](../../benchmarks/multi-talk-bench.md) · [Configuration JSON](seeduplex.json) · [Record bundle](../../../../records/multi-talk-bench/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **90.18653846153846 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

Repeat role judgments count only requests with an added format instruction. Retries of identical requests are excluded.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | role sessions |
| Counts for ranked subsets | All scopes reported |
| Planned | 104 |
| Valid at collection | 104 |
| Scored | 104 |
| Unscored | 0 |
| Sample coverage (%) | 100.0 |
| Denominator rule | Average valid meeting and target-role sessions. Keep valid silent and zero-score sessions. A handoff or a replacement judgment does not create a new role session. |
| Source | Collection code, Request settings |
| Scoring input | Native transcripts and timeline |
| ASR | No external ASR |
| Evaluator | qwen3.5-27b |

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
| response_mode | S2S |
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

[Row 171](#metric-171)

| Setting | Value |
| :--- | :--- |
| Configuration | seeduplex-1.2.6.1 |
| model | seeduplex |
| requested_model | 1.2.6.1 |
| voice | zh_female_vv_jupiter_bigtts |
| voice_source | Run configuration |
| turn_detection | Server turn detection, VAD not sent |
| response_mode | S2S |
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
| Mode | S2S |
| Valid / planned at collection | 104/104 (100.00%) |
| Request scope | 10 · sampled session requests and handshakes |
| Settings (10) | input_audio={'rate': 16000, 'type': 'pcm'}, output_audio={'rate': 24000, 'type': 'pcm_s16le'}, session_model=1.2.6.1, voice=zh_female_vv_jupiter_bigtts |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Mean score across valid role sessions. |
| judge_model | qwen3.5-27b |
| asr | No external ASR |
| revision | bailian-qwen35-27b-nonthinking-v1 |
| sessions_scored | 104 |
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
| Overall | 104/104 (100.00%) | [171](#metric-171) |
| Multi-Party Dialogue | — | [172](#metric-172) · [173](#metric-173) · [174](#metric-174) |
| Valid role sessions | 104/104 (100.00%) | [175](#metric-175) |
| Session diagnostics | 104/104 (100.00%) | [176](#metric-176) · [177](#metric-177) · [178](#metric-178) |

## Metric 171

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Mean score per session | 0–100 | 90.18653846153846 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 172

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Multi-Party Dialogue | General | 0–100 | 94.695 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 173

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Multi-Party Dialogue | Multi-Party Interaction (MPIQ) | 0–100 | 88.2 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 174

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Multi-Party Dialogue | Role-Specific | 0–100 | 87.663 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 175

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Valid role sessions | Scored sessions | Count | 104 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 176

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Session diagnostics | Silent sessions | Count | 0 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 177

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Session diagnostics | Zero-score sessions | Count | 0 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 178

**104 scored sessions**. Count a repeat role judgment only if the accepted request added formatting instructions. Identical retries do not count.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Session diagnostics | Sessions rescored for role formatting | Count | 0 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
