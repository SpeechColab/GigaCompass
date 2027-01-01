# HumDial-FDBench · moss-live-1.1-2026-12-03

[Compare models](../../benchmarks/humdial-fdbench.md) · [Configuration JSON](moss-live.json) · [Record bundle](../../../../records/humdial-fdbench/v4.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **68.22500000000001 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

Language counts describe interactions for behavior scoring. Each behavior rate averages scenario rates with their own eligible labels. Timing uses a separate scope.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | interactions by language |
| Counts for ranked subsets | All scopes reported |
| Planned | 4999 |
| Valid at collection | 4999 |
| Scored | 4999 |
| Unscored | 0 |
| Sample coverage (%) | 100.0 |
| Denominator rule | Each language and behavior uses its own eligible interactions. Average four rates. Objective interactions, behavior judgments and language totals are distinct scopes. |
| Source | Collection code |
| Scoring input | Paired speech behavior |
| ASR | SeACo (Chinese), Parakeet (English) |
| Evaluator | deepseek-v4-pro |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ZH | interactions | 2499 | 2499 | 2499 | 69.2 | — | — | — | — | asr=SeACo + FSMN |
| EN | interactions | 2500 | 2500 | 2500 | 67.25 | — | — | — | — | asr=Parakeet |
| Interaction and clean recordings (diagnostic) | recordings | 9098 | 9098 | 9098 | — | — | — | — | — | — |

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

[Row 135](#metric-135) · [Row 136](#metric-136) · [Row 137](#metric-137) · [Row 138](#metric-138)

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
| Valid / planned at collection | 4999/4999 (100.00%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Equal weights for interruption and refusal rates in Chinese and English. |
| judge_model | deepseek-v4-pro |
| asr | SeACo (Chinese), Parakeet (English) |
| behavior_judge | deepseek-v4-pro |
| method | deepseek-v4-pro |
| answer_source | Paired speech behavior |
| dataset_revision | Not recorded |
| scorer_revision | Not recorded |

Dataset inventory sizes can differ from the number of scored examples.

| Input list | Items |
| :--- | ---: |
| Track II · Chinese and English test | 4999 |

## Subsets

Scored counts can differ from valid inputs at collection. A dash indicates an unknown count.

| Subset | Scored / planned | Metric rows |
| :--- | :--- | :--- |
| ZH | 2499/2499 (100.00%) | [135](#metric-135) · [137](#metric-137) |
| EN | 2500/2500 (100.00%) | [136](#metric-136) · [138](#metric-138) |
| Overall | — | [139](#metric-139) · [140](#metric-140) |
| Track 2 · behavior | 4999/4999 (100.00%) | [141](#metric-141) · [142](#metric-142) · [143](#metric-143) · [144](#metric-144) |
| Scenario details | — | [145](#metric-145) · [146](#metric-146) · [147](#metric-147) · [148](#metric-148) · [149](#metric-149) · [150](#metric-150) · [151](#metric-151) · [152](#metric-152) · [153](#metric-153) · [154](#metric-154) |

## Metric 135

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| ZH | Interruption Rate (RESPOND) | 0–1 | 0.755 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 136

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| EN | Interruption Rate (RESPOND) | 0–1 | 0.745 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 137

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| ZH | Rejection Rate (RESUME) | 0–1 | 0.629 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 138

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| EN | Rejection Rate (RESUME) | 0–1 | 0.6 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 139

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Stop Latency | s | 1.392688664576257 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 140

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Response Latency | s | 1.922317876060325 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 141

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Track 2 · behavior | RESPOND | 0–1 | 0.75 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 142

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Track 2 · behavior | RESUME | 0–1 | 0.614 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 143

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Track 2 · behavior | Scenario groups | Count | 20 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 144

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Track 2 · behavior | Interactions | Count | 4999 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 145

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | ask | 0–1 | 0.955 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 146

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | backchannel | 0–1 | 0.857 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 147

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | deny | 0–1 | 0.878 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 148

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | others_talk_to_user_after | 0–1 | 0.627 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 149

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | others_talk_to_user_before | 0–1 | 0.187 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 150

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | pause | 0–1 | 0.786 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 151

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | repeat | 0–1 | 0.9 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 152

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | shift | 0–1 | 0.967 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 153

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | talk_to_others | 0–1 | 0.407 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 154

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | wait | 0–1 | 0.05 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
