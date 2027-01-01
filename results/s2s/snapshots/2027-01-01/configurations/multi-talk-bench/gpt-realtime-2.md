# MultiTalkBench · gpt-realtime-2 (high)

[Compare models](../../benchmarks/multi-talk-bench.md) · [Configuration JSON](gpt-realtime-2.json) · [Record bundle](../../../../records/multi-talk-bench/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **86.467 / 100** · Mixed sessions · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

Mixed collection. 28 full and 72 segmented meetings, 100 of 104 scored.

Two sessions included filtered responses.

Repeat role judgments count only requests with an added format instruction. Retries of identical requests are excluded.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | role sessions |
| Counts for ranked subsets | All scopes reported |
| Planned | 104 |
| Valid at collection | 100 |
| Scored | 100 |
| Unscored | 4 |
| Sample coverage (%) | 96.15 |
| Denominator rule | Average valid meeting and target-role sessions. Keep valid silent and zero-score sessions. A handoff or a replacement judgment does not create a new role session. |
| Source | Recorded session results |
| Scoring input | Native transcripts and timeline |
| ASR | No external ASR |
| Evaluator | qwen3.5-27b |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | gpt-realtime-2 |
| requested_model | gpt-realtime-2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Full or segmented sessions, server_vad 1000 ms |
| response_mode | S2S |
| delegation | False |
| backend | Not applicable |
| reasoning_effort | high |
| effort_scope | Model |
| temperature | Not recorded |
| top_p | Not recorded |

### Component 1

[Row 171](#metric-171)

| Setting | Value |
| :--- | :--- |
| Configuration | gpt-realtime-2 (high) |
| model | gpt-realtime-2 |
| requested_model | gpt-realtime-2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Full or segmented sessions, server_vad 1000 ms |
| response_mode | S2S |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | high |
| effort_scope | Model |
| temperature | Not recorded |
| top_p | Not recorded |
| Mode | S2S |
| Valid / planned at collection | 100/104 (96.15%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Mean score across valid role sessions. |
| judge_model | qwen3.5-27b |
| asr | No external ASR |
| revision | bailian-qwen35-27b-nonthinking-v1 |
| sessions_scored | 100 |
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
| Overall | 100/104 (96.15%) | [171](#metric-171) |
| Multi-Party Dialogue | — | [172](#metric-172) · [173](#metric-173) · [174](#metric-174) |
| Valid role sessions | 100/104 (96.15%) | [175](#metric-175) |
| Session diagnostics | 100/104 (96.15%) | [176](#metric-176) · [177](#metric-177) · [178](#metric-178) |

## Metric 171

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Mean score per session | 0–100 | 86.467 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 172

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Multi-Party Dialogue | General | 0–100 | 93.16 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 173

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Multi-Party Dialogue | Multi-Party Interaction (MPIQ) | 0–100 | 84.744 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 174

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Multi-Party Dialogue | Role-Specific | 0–100 | 81.496 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 175

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Valid role sessions | Scored sessions | Count | 100 | Diagnostic |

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

**100 scored sessions**. Count a repeat role judgment only if the accepted request added formatting instructions. Identical retries do not count.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Session diagnostics | Sessions rescored for role formatting | Count | 0 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
