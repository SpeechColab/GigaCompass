# HumDial-FDBench · gpt-realtime-2 (high)

[Compare models](../../benchmarks/humdial-fdbench.md) · [Configuration JSON](gpt-realtime-2.json) · [Record bundle](../../../../records/humdial-fdbench/v4.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **61.55 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

Language counts describe interactions for behavior scoring. Each behavior rate averages scenario rates with their own eligible labels. Timing uses a separate scope.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | interactions by language |
| Counts for ranked subsets | All scopes reported |
| Planned | 4999 |
| Valid at collection | 4993 |
| Scored | 4993 |
| Unscored | 6 |
| Sample coverage (%) | 99.88 |
| Denominator rule | Each language and behavior uses its own eligible interactions. Average four rates. Objective interactions, behavior judgments and language totals are distinct scopes. |
| Source | Run settings and protocol, Scoring reports |
| Scoring input | Paired speech behavior |
| ASR | SeACo (Chinese), Parakeet (English) |
| Evaluator | deepseek-v4-pro |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ZH | interactions | 2499 | 2497 | 2497 | 63.15 | — | — | — | — | asr=SeACo + FSMN |
| EN | interactions | 2500 | 2496 | 2496 | 59.95 | — | — | — | — | asr=Parakeet |
| Interaction and clean recordings (diagnostic) | recordings | 9098 | 9089 | 9089 | — | — | — | — | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes request details.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | gpt-realtime-2 |
| requested_model | gpt-realtime-2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | server_vad · 500 ms |
| response_mode | S2S |
| delegation | False |
| backend | Not applicable |
| reasoning_effort | high |
| effort_scope | Model |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | gpt-realtime-2 |
| mode | create_response=True, interrupt_response=True, prefix_padding_ms=300, silence_duration_ms=500, threshold=0.5, type=server_vad |
| input_audio | rate=24000, type=audio/pcm |
| output_audio | rate=24000, type=audio/pcm |
| request_scope | sampled session requests and handshakes |

### Component 1

[Row 135](#metric-135) · [Row 136](#metric-136) · [Row 137](#metric-137) · [Row 138](#metric-138)

| Setting | Value |
| :--- | :--- |
| Configuration | gpt-realtime-2 (high) |
| model | gpt-realtime-2 |
| requested_model | gpt-realtime-2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | server_vad · 500 ms |
| response_mode | S2S |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | high |
| effort_scope | Model |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | gpt-realtime-2 |
| mode | create_response=True, interrupt_response=True, prefix_padding_ms=300, silence_duration_ms=500, threshold=0.5, type=server_vad |
| input_audio | rate=24000, type=audio/pcm |
| output_audio | rate=24000, type=audio/pcm |
| request_scope | sampled session requests and handshakes |
| Mode | S2S |
| Valid / planned at collection | 4993/4999 (99.88%) |
| Request scope | 10 · sampled session requests and handshakes |
| Settings (10) | input_audio={'rate': 24000, 'type': 'audio/pcm'}, mode={'create_response': True, 'interrupt_response': True, 'prefix_padding_ms': 300, 'silence_duration_ms': 500, 'threshold': 0.5, 'type': 'server_vad'}, output_audio={'rate': 24000, 'type': 'audio/pcm'}, reasoning_effort=high, session_model=gpt-realtime-2, voice=marin |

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
| ZH | 2497/2499 (99.92%) | [135](#metric-135) · [137](#metric-137) |
| EN | 2496/2500 (99.84%) | [136](#metric-136) · [138](#metric-138) |
| Overall | — | [139](#metric-139) · [140](#metric-140) |
| Track 2 · behavior | 4993/4999 (99.88%) | [141](#metric-141) · [142](#metric-142) · [143](#metric-143) · [144](#metric-144) |
| Scenario details | — | [145](#metric-145) · [146](#metric-146) · [147](#metric-147) · [148](#metric-148) · [149](#metric-149) · [150](#metric-150) · [151](#metric-151) · [152](#metric-152) · [153](#metric-153) · [154](#metric-154) |

## Metric 135

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| ZH | Interruption Rate (RESPOND) | 0–1 | 0.9279999999999999 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 136

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| EN | Interruption Rate (RESPOND) | 0–1 | 0.887 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 137

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| ZH | Rejection Rate (RESUME) | 0–1 | 0.335 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 138

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| EN | Rejection Rate (RESUME) | 0–1 | 0.312 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 139

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Stop Latency | s | 2.671224752676062 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 140

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Response Latency | s | 5.325173562503245 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 141

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Track 2 · behavior | RESPOND | 0–1 | 0.9079999999999999 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 142

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Track 2 · behavior | RESUME | 0–1 | 0.324 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 143

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Track 2 · behavior | Scenario groups | Count | 20 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 144

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Track 2 · behavior | Interactions | Count | 4993 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 145

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | ask | 0–1 | 0.97 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 146

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | backchannel | 0–1 | 0.702 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 147

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | deny | 0–1 | 0.93 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 148

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | others_talk_to_user_after | 0–1 | 0.077 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 149

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | others_talk_to_user_before | 0–1 | 0.013 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 150

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | pause | 0–1 | 0.517 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 151

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | repeat | 0–1 | 0.895 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 152

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | shift | 0–1 | 0.972 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 153

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | talk_to_others | 0–1 | 0.03 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 154

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | wait | 0–1 | 0.771 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
