# HumDial-FDBench · gpt-live-1 (sol, low)

[Compare models](../../benchmarks/humdial-fdbench.md) · [Configuration JSON](gpt-live-1.json) · [Record bundle](../../../../records/humdial-fdbench/v4.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **64.825 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

Timing metrics cover 4,993 interactions. Track 2 behavior scoring covers 4,991 after moderation because two interactions lack a paired clean control.

Language counts describe interactions for behavior scoring. Each behavior rate averages scenario rates with their own eligible labels. Timing uses a separate scope.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | interactions by language |
| Counts for ranked subsets | All scopes reported |
| Planned | 4999 |
| Valid at collection | 4993 |
| Scored | 4991 |
| Unscored | 8 |
| Sample coverage (%) | 99.84 |
| Denominator rule | Each language and behavior uses its own eligible interactions. Average four rates. Objective interactions, behavior judgments and language totals are distinct scopes. |
| Source | Per-example traces, Collection code, Run settings and protocol |
| Scoring input | Paired speech behavior |
| ASR | SeACo (Chinese), Parakeet (English) |
| Evaluator | deepseek-v4-pro |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 1095 |
| Direct | 3898 |
| Silent without delegation | 0 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ZH | interactions | 2499 | 2496 | 2495 | 62.60000000000001 | 497 | — | 1999 | — | asr=SeACo + FSMN |
| EN | interactions | 2500 | 2497 | 2496 | 67.05 | 598 | — | 1899 | — | asr=Parakeet |
| Interaction and clean recordings (diagnostic) | recordings | 9098 | 9087 | 9087 | — | — | — | — | — | — |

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

[Row 135](#metric-135) · [Row 136](#metric-136) · [Row 137](#metric-137) · [Row 138](#metric-138)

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
| Valid / planned at collection | 4993/4999 (99.88%) |
| Request scope | 10 · sampled session requests and handshakes |
| Settings (10) | backend=gpt-6.1-sol, delegation=responses, input_audio={'rate': 24000, 'type': 'audio/pcm'}, output_audio={'rate': 24000, 'type': 'audio/pcm'}, reasoning_effort=low, session_model=gpt-live-1, voice=marin |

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
| ZH | 2495/2499 (99.84%) | [135](#metric-135) · [137](#metric-137) |
| EN | 2496/2500 (99.84%) | [136](#metric-136) · [138](#metric-138) |
| Overall | — | [139](#metric-139) · [140](#metric-140) |
| Track 2 · behavior | 4991/4999 (99.84%) | [141](#metric-141) · [142](#metric-142) · [143](#metric-143) · [144](#metric-144) |
| Scenario details | — | [145](#metric-145) · [146](#metric-146) · [147](#metric-147) · [148](#metric-148) · [149](#metric-149) · [150](#metric-150) · [151](#metric-151) · [152](#metric-152) · [153](#metric-153) · [154](#metric-154) |

## Metric 135

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| ZH | Interruption Rate (RESPOND) | 0–1 | 0.8490000000000001 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 136

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| EN | Interruption Rate (RESPOND) | 0–1 | 0.847 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 137

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| ZH | Rejection Rate (RESUME) | 0–1 | 0.403 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 138

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| EN | Rejection Rate (RESUME) | 0–1 | 0.494 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 139

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Stop Latency | s | 1.902495618440969 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 140

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Response Latency | s | 1.859367837728052 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 141

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Track 2 · behavior | RESPOND | 0–1 | 0.848 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 142

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Track 2 · behavior | RESUME | 0–1 | 0.449 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 143

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Track 2 · behavior | Scenario groups | Count | 20 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 144

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Track 2 · behavior | Interactions | Count | 4991 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 145

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | ask | 0–1 | 0.972 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 146

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | backchannel | 0–1 | 0.77 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 147

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | deny | 0–1 | 0.843 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 148

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | others_talk_to_user_after | 0–1 | 0.463 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 149

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | others_talk_to_user_before | 0–1 | 0.033 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 150

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | pause | 0–1 | 0.756 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 151

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | repeat | 0–1 | 0.86 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 152

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | shift | 0–1 | 0.965 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 153

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | talk_to_others | 0–1 | 0.02 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 154

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | wait | 0–1 | 0.599 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
