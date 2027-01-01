# MultiTalkBench · moss-live-1.1-2026-12-03

[Compare models](../../benchmarks/multi-talk-bench.md) · [Configuration JSON](moss-live.json) · [Record bundle](../../../../records/multi-talk-bench/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **47.76730769230769 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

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
| Source | Collection code |
| Scoring input | Native transcripts and timeline |
| ASR | No external ASR |
| Evaluator | qwen3.5-27b |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | moss-live |
| requested_model | 1.1-2026-12-03 |
| voice | Not recorded |
| voice_source | Not specified or echoed |
| turn_detection | Not specified or echoed |
| response_mode | S2S |
| delegation | False |
| backend | Not applicable |
| reasoning_effort | Not applicable |
| effort_scope | Not specified |
| temperature | Not recorded |
| top_p | Not recorded |

### Component 1

[Row 171](#metric-171)

| Setting | Value |
| :--- | :--- |
| Configuration | moss-live-1.1-2026-12-03 |
| model | moss-live |
| requested_model | 1.1-2026-12-03 |
| voice | Not recorded |
| voice_source | Not specified or echoed |
| turn_detection | Not specified or echoed |
| response_mode | S2S |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | Not recorded |
| effort_scope | Not specified |
| temperature | Not recorded |
| top_p | Not recorded |
| Mode | S2S |
| Valid / planned at collection | 104/104 (100.00%) |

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
| Session diagnostics | — | [176](#metric-176) · [177](#metric-177) · [178](#metric-178) |

## Metric 171

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Mean score per session | 0–100 | 47.76730769230769 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 172

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Multi-Party Dialogue | General | 0–100 | 54.793 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 173

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Multi-Party Dialogue | Multi-Party Interaction (MPIQ) | 0–100 | 45.63 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 174

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Multi-Party Dialogue | Role-Specific | 0–100 | 42.876 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 175

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Valid role sessions | Scored sessions | Count | 104 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 176

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Session diagnostics | Silent sessions | Count | 5 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 177

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Session diagnostics | Zero-score sessions | Count | 14 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 178

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Session diagnostics | Sessions rescored for role formatting | Count | 2 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
