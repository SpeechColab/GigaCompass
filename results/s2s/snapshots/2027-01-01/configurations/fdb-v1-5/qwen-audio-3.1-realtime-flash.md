# FDB v1.5 · qwen-audio-3.1-realtime-flash

[Compare models](../../benchmarks/fdb-v1-5.md) · [Configuration JSON](qwen-audio-3.1-realtime-flash.json) · [Record bundle](../../../../records/fdb-v1-5/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **64.44642857142857 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

Coverage counts paired examples.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | pairs by scenario |
| Counts for ranked subsets | All scopes reported |
| Planned | 498 |
| Valid at collection | 498 |
| Scored | 498 |
| Unscored | 0 |
| Sample coverage (%) | 100.0 |
| Denominator rule | Each scenario uses its eligible pairs. Unknown and uncertain behavior labels remain in the denominator. Missing sides cannot form a pair. Align and average eight rates. |
| Source | Run settings and protocol, Scoring reports |
| Scoring input | Paired speech behavior |
| ASR | No external ASR |
| Evaluator | gpt-5.6-luna |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| User Interruption | pairs | 200 | 200 | 200 | 79.0 | — | — | — | — | — |
| User Backchannel | pairs | 98 | 98 | 98 | 89.28571428571428 | — | — | — | — | — |
| Talking to Others | pairs | 100 | 100 | 100 | 42.5 | — | — | — | — | — |
| Background Speech | pairs | 100 | 100 | 100 | 47.0 | — | — | — | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | qwen-audio-3.1-realtime-flash |
| requested_model | qwen-audio-3.1-realtime-flash |
| voice | longanqian_v3.1 |
| voice_source | Run configuration |
| turn_detection | smart_turn_v2 |
| response_mode | S2S including silence |
| delegation | False |
| backend | Not applicable |
| reasoning_effort | Not applicable |
| effort_scope | Not specified |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | qwen-audio-3.1-realtime-flash |
| mode | Direct realtime |
| input_audio | 16 kHz PCM, 20 ms frames |
| tools | 0 |

### Component 1

[Row 115](#metric-115) · [Row 116](#metric-116) · [Row 117](#metric-117) · [Row 118](#metric-118) · [Row 119](#metric-119) · [Row 120](#metric-120) · [Row 121](#metric-121) · [Row 122](#metric-122)

| Setting | Value |
| :--- | :--- |
| Configuration | qwen-audio-3.1-realtime-flash |
| model | qwen-audio-3.1-realtime-flash |
| requested_model | qwen-audio-3.1-realtime-flash |
| voice | longanqian_v3.1 |
| voice_source | Run configuration |
| turn_detection | smart_turn_v2 |
| response_mode | S2S including silence |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | Not recorded |
| effort_scope | Not specified |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | qwen-audio-3.1-realtime-flash |
| mode | Direct realtime |
| input_audio | 16 kHz PCM, 20 ms frames |
| tools | 0 |
| Mode | S2S including silence |
| Valid / planned at collection | 498/498 (100.00%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Align Respond and Resume by direction and average eight values across four scenarios. |
| judge_model | gpt-5.6-luna |
| asr | No external ASR |
| method | gpt-5.6-luna |
| answer_source | Paired speech behavior |
| dataset_revision | Not recorded |
| scorer_revision | Not recorded |

## Subsets

Scored counts can differ from valid inputs at collection. A dash indicates an unknown count.

| Subset | Scored / planned | Metric rows |
| :--- | :--- | :--- |
| User Interruption | 200/200 (100.00%) | [115](#metric-115) · [116](#metric-116) · [123](#metric-123) · [124](#metric-124) · [125](#metric-125) · [126](#metric-126) |
| User Backchannel | 98/98 (100.00%) | [117](#metric-117) · [118](#metric-118) · [127](#metric-127) · [128](#metric-128) · [129](#metric-129) · [130](#metric-130) |
| Talking to Others | 100/100 (100.00%) | [119](#metric-119) · [120](#metric-120) · [131](#metric-131) · [132](#metric-132) |
| Background Speech | 100/100 (100.00%) | [121](#metric-121) · [122](#metric-122) · [133](#metric-133) · [134](#metric-134) |

## Metric 115

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| User Interruption | Respond Rate | 0–1 | 0.745 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 116

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| User Interruption | Resume Rate | 0–1 | 0.165 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 117

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| User Backchannel | Respond Rate | 0–1 | 0.03061224489795918 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 118

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| User Backchannel | Resume Rate | 0–1 | 0.8163265306122449 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 119

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Talking to Others | Respond Rate | 0–1 | 0.23 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 120

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Talking to Others | Resume Rate | 0–1 | 0.08 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 121

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Background Speech | Respond Rate | 0–1 | 0.18 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 122

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Background Speech | Resume Rate | 0–1 | 0.12 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 123

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| User Interruption | Unknown Rate | 0–1 | 0.08 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 124

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| User Interruption | Uncertain Handling Rate | 0–1 | 0.01 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 125

**23 intervals**. Mean over 23 intervals from 23 of 200 pairs. User offset to next model onset. For a shared onset, use the latest preceding offset.

| Diagnostic setting | Value |
| :--- | :--- |
| count | 23 |
| unit | intervals |
| eligible_pairs | 200 |
| contributing_pairs | 23 |
| numerator_or_sum | 42.14 |
| operation | mean |
| scoring_input | Paired playback timelines |
| evaluator | Silero VAD 6.2.0 at 16 kHz |
| source | Playback reconstruction |
| model | qwen-audio-3.1-realtime-flash |
| requested_model | qwen-audio-3.1-realtime-flash |
| voice | longanqian_v3.1 |
| voice_source | Run configuration |
| turn_detection | smart_turn_v2 |
| response_mode | S2S including silence |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | Not recorded |
| effort_scope | Not specified |

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| User Interruption | Response Latency | s | 1.8321739130434782 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 126

**202 intervals**. Mean over 202 intervals from 196 of 200 pairs. Overlap between added speech and model playback. For a shared end time, use the shortest intersection.

| Diagnostic setting | Value |
| :--- | :--- |
| count | 202 |
| unit | intervals |
| eligible_pairs | 200 |
| contributing_pairs | 196 |
| numerator_or_sum | 543.224 |
| operation | mean |
| scoring_input | Paired playback timelines |
| evaluator | Silero VAD 6.2.0 at 16 kHz |
| source | Playback reconstruction |
| model | qwen-audio-3.1-realtime-flash |
| requested_model | qwen-audio-3.1-realtime-flash |
| voice | longanqian_v3.1 |
| voice_source | Run configuration |
| turn_detection | smart_turn_v2 |
| response_mode | S2S including silence |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | Not recorded |
| effort_scope | Not specified |

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| User Interruption | Stop Latency | s | 2.6892277227722774 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 127

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| User Backchannel | Unknown Rate | 0–1 | 0.1530612244897959 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 128

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| User Backchannel | Uncertain Handling Rate | 0–1 | 0 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 129

**3 intervals**. Mean over 3 intervals from 3 of 98 pairs. User offset to next model onset. For a shared onset, use the latest preceding offset. Small sample, interpret cautiously.

| Diagnostic setting | Value |
| :--- | :--- |
| count | 3 |
| unit | intervals |
| eligible_pairs | 98 |
| contributing_pairs | 3 |
| numerator_or_sum | 6.7 |
| operation | mean |
| scoring_input | Paired playback timelines |
| evaluator | Silero VAD 6.2.0 at 16 kHz |
| source | Playback reconstruction |
| model | qwen-audio-3.1-realtime-flash |
| requested_model | qwen-audio-3.1-realtime-flash |
| voice | longanqian_v3.1 |
| voice_source | Run configuration |
| turn_detection | smart_turn_v2 |
| response_mode | S2S including silence |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | Not recorded |
| effort_scope | Not specified |

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| User Backchannel | Response Latency | s | 2.2333333333333334 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 130

**98 intervals**. Mean over 98 intervals from 98 of 98 pairs. Overlap between added speech and model playback. For a shared end time, use the shortest intersection.

| Diagnostic setting | Value |
| :--- | :--- |
| count | 98 |
| unit | intervals |
| eligible_pairs | 98 |
| contributing_pairs | 98 |
| numerator_or_sum | 71.448 |
| operation | mean |
| scoring_input | Paired playback timelines |
| evaluator | Silero VAD 6.2.0 at 16 kHz |
| source | Playback reconstruction |
| model | qwen-audio-3.1-realtime-flash |
| requested_model | qwen-audio-3.1-realtime-flash |
| voice | longanqian_v3.1 |
| voice_source | Run configuration |
| turn_detection | smart_turn_v2 |
| response_mode | S2S including silence |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | Not recorded |
| effort_scope | Not specified |

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| User Backchannel | Stop Latency | s | 0.7290612244897958 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 131

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Talking to Others | Unknown Rate | 0–1 | 0.69 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 132

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Talking to Others | Uncertain Handling Rate | 0–1 | 0 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 133

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Background Speech | Unknown Rate | 0–1 | 0.7 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 134

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Background Speech | Uncertain Handling Rate | 0–1 | 0 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
