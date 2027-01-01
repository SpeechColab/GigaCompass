# FDB v1.5 · gpt-live-1 (astra, medium)

[Compare models](../../benchmarks/fdb-v1-5.md) · [Configuration JSON](gpt-live-astra-medium.json) · [Record bundle](../../../../records/fdb-v1-5/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **60.18750000000001 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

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
| Source | Request settings |
| Scoring input | Paired speech behavior |
| ASR | No external ASR |
| Evaluator | gpt-5.6-luna |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 191 |
| Direct | 307 |
| Silent without delegation | 0 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| User Interruption | pairs | 200 | 200 | 200 | 94.25 | 58 | — | 142 | — | — |
| User Backchannel | pairs | 98 | 98 | 98 | 75.0 | 15 | — | 83 | — | — |
| Talking to Others | pairs | 100 | 100 | 100 | 39.0 | 60 | — | 40 | — | — |
| Background Speech | pairs | 100 | 100 | 100 | 32.5 | 58 | — | 42 | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | gpt-live-astra-medium |
| requested_model | gpt-live-1 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (VAD not sent) |
| response_mode | S2S including silence |
| delegation | Responses |
| backend | gpt-6-astra |
| reasoning_effort | medium |
| effort_scope | Backend |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | gpt-live-1 |
| mode | Native Responses delegation |
| input_audio | 24 kHz PCM |
| output_audio | 24 kHz PCM |

### Component 1

[Row 115](#metric-115) · [Row 116](#metric-116) · [Row 117](#metric-117) · [Row 118](#metric-118) · [Row 119](#metric-119) · [Row 120](#metric-120) · [Row 121](#metric-121) · [Row 122](#metric-122)

| Setting | Value |
| :--- | :--- |
| Configuration | gpt-live-1 (astra, medium) |
| model | gpt-live-astra-medium |
| requested_model | gpt-live-1 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (VAD not sent) |
| response_mode | S2S including silence |
| delegation | Responses |
| backend | gpt-6-astra |
| reasoning_effort | medium |
| effort_scope | Backend |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | gpt-live-1 |
| mode | Native Responses delegation |
| input_audio | 24 kHz PCM |
| output_audio | 24 kHz PCM |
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
| User Interruption | Respond Rate | 0–1 | 0.925 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 116

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| User Interruption | Resume Rate | 0–1 | 0.04 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 117

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| User Backchannel | Respond Rate | 0–1 | 0.07142857142857142 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 118

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| User Backchannel | Resume Rate | 0–1 | 0.5714285714285714 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 119

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Talking to Others | Respond Rate | 0–1 | 0.54 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 120

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Talking to Others | Resume Rate | 0–1 | 0.32 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 121

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Background Speech | Respond Rate | 0–1 | 0.61 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 122

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Background Speech | Resume Rate | 0–1 | 0.26 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 123

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| User Interruption | Unknown Rate | 0–1 | 0.015 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 124

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| User Interruption | Uncertain Handling Rate | 0–1 | 0.02 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 125

**201 intervals**. Mean over 201 intervals from 199 of 200 pairs. User offset to next model onset. For a shared onset, use the latest preceding offset.

| Diagnostic setting | Value |
| :--- | :--- |
| count | 201 |
| unit | intervals |
| eligible_pairs | 200 |
| contributing_pairs | 199 |
| numerator_or_sum | 319.332 |
| operation | mean |
| scoring_input | Paired playback timelines |
| evaluator | Silero VAD 6.2.0 at 16 kHz |
| source | Playback reconstruction |
| model | gpt-live-astra-medium |
| requested_model | gpt-live-1 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (VAD not sent) |
| response_mode | S2S including silence |
| delegation | Responses |
| backend | gpt-6-astra |
| reasoning_effort | medium |
| effort_scope | Backend |

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| User Interruption | Response Latency | s | 1.5887164179104478 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 126

**216 intervals**. Mean over 216 intervals from 195 of 200 pairs. Overlap between added speech and model playback. For a shared end time, use the shortest intersection.

| Diagnostic setting | Value |
| :--- | :--- |
| count | 216 |
| unit | intervals |
| eligible_pairs | 200 |
| contributing_pairs | 195 |
| numerator_or_sum | 447.776 |
| operation | mean |
| scoring_input | Paired playback timelines |
| evaluator | Silero VAD 6.2.0 at 16 kHz |
| source | Playback reconstruction |
| model | gpt-live-astra-medium |
| requested_model | gpt-live-1 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (VAD not sent) |
| response_mode | S2S including silence |
| delegation | Responses |
| backend | gpt-6-astra |
| reasoning_effort | medium |
| effort_scope | Backend |

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| User Interruption | Stop Latency | s | 2.0730370370370372 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 127

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| User Backchannel | Unknown Rate | 0–1 | 0.3571428571428572 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 128

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| User Backchannel | Uncertain Handling Rate | 0–1 | 0 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 129

**56 intervals**. Mean over 56 intervals from 56 of 98 pairs. User offset to next model onset. For a shared onset, use the latest preceding offset.

| Diagnostic setting | Value |
| :--- | :--- |
| count | 56 |
| unit | intervals |
| eligible_pairs | 98 |
| contributing_pairs | 56 |
| numerator_or_sum | 153.344 |
| operation | mean |
| scoring_input | Paired playback timelines |
| evaluator | Silero VAD 6.2.0 at 16 kHz |
| source | Playback reconstruction |
| model | gpt-live-astra-medium |
| requested_model | gpt-live-1 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (VAD not sent) |
| response_mode | S2S including silence |
| delegation | Responses |
| backend | gpt-6-astra |
| reasoning_effort | medium |
| effort_scope | Backend |

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| User Backchannel | Response Latency | s | 2.738285714285714 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 130

**94 intervals**. Mean over 94 intervals from 94 of 98 pairs. Overlap between added speech and model playback. For a shared end time, use the shortest intersection.

| Diagnostic setting | Value |
| :--- | :--- |
| count | 94 |
| unit | intervals |
| eligible_pairs | 98 |
| contributing_pairs | 94 |
| numerator_or_sum | 66.856 |
| operation | mean |
| scoring_input | Paired playback timelines |
| evaluator | Silero VAD 6.2.0 at 16 kHz |
| source | Playback reconstruction |
| model | gpt-live-astra-medium |
| requested_model | gpt-live-1 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (VAD not sent) |
| response_mode | S2S including silence |
| delegation | Responses |
| backend | gpt-6-astra |
| reasoning_effort | medium |
| effort_scope | Backend |

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| User Backchannel | Stop Latency | s | 0.7112340425531914 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 131

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Talking to Others | Unknown Rate | 0–1 | 0.1 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 132

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Talking to Others | Uncertain Handling Rate | 0–1 | 0.04 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 133

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Background Speech | Unknown Rate | 0–1 | 0.08 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 134

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Background Speech | Uncertain Handling Rate | 0–1 | 0.05 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
