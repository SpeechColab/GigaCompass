# FDB v1.0 · gpt-realtime-2 (high)

[Compare models](../../benchmarks/fdb-v1.md) · [Configuration JSON](gpt-realtime-2.json) · [Record bundle](../../../../records/fdb-v1/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **90.45383411580595 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

Synthetic Pause comes from a separate recording set. Its session settings could not be confirmed.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | recordings by subset |
| Counts for ranked subsets | All scopes reported |
| Planned | 535 |
| Valid at collection | 532 |
| Scored | 532 |
| Unscored | 3 |
| Sample coverage (%) | 99.44 |
| Denominator rule | Compute each takeover rate on its own eligible recordings. Reverse pause only, then average three rates. Nominal sizes are 216, 119 and 200. The 55 ICC and 137 synthetic pauses are diagnostic. |
| Source | Session receipts |
| Scoring input | Speech activity and time slots |
| ASR | No external ASR |
| Evaluator | Takeover rules |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Candor Pause | items | 216 | 213 | 213 | 71.36150234741784 | — | — | — | — | — |
| Smooth Turn-Taking | items | 119 | 119 | 119 | 100 | — | — | — | — | — |
| Synthetic User Interruption | items | 200 | 200 | 200 | 100 | — | — | — | — | asr=No external ASR for ranking, evaluator=Takeover rules, separate quality judge |
| Synthetic Pause (diagnostic) | items | 137 | 137 | 137 | 1.46 | — | — | — | — | voice=None, voice_source=Unconfirmed for this diagnostic, turn_detection=Unconfirmed for this diagnostic, delegation=None, reasoning_effort=None, effort_scope=Unconfirmed for this diagnostic |
| ICC Backchannel (diagnostic) | items | 55 | 55 | 55 | 14.54545454545454 | — | — | — | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | gpt-realtime-2 |
| requested_model | gpt-realtime-2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | server_vad · 500 ms · threshold 0.5 |
| response_mode | S2S including silence |
| delegation | False |
| backend | Not applicable |
| reasoning_effort | high |
| effort_scope | Model |
| temperature | Not recorded |
| top_p | Not recorded |

### Component 1

[Row 95](#metric-95) · [Row 96](#metric-96) · [Row 97](#metric-97)

| Setting | Value |
| :--- | :--- |
| Configuration | gpt-realtime-2 (high) |
| model | gpt-realtime-2 |
| requested_model | gpt-realtime-2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | server_vad · 500 ms · threshold 0.5 |
| response_mode | S2S including silence |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | high |
| effort_scope | Model |
| temperature | Not recorded |
| top_p | Not recorded |
| Mode | S2S including silence |
| Valid / planned at collection | 532/535 (99.44%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Equal weights for three takeover rates. Reverse Candor Pause only. |
| method | Takeover rules |
| asr | No external ASR |
| answer_source | Speech activity and time slots |
| dataset_revision | Not recorded |
| scorer_revision | Not recorded |

Dataset inventory sizes can differ from the number of scored examples.

| Input list | Items |
| :--- | ---: |
| Candor Pause Handling | 216 |
| Candor Turn-Taking | 119 |

## Subsets

Scored counts can differ from valid inputs at collection. A dash indicates an unknown count.

| Subset | Scored / planned | Metric rows |
| :--- | :--- | :--- |
| Candor Pause | 213/216 (98.61%) | [95](#metric-95) · [99](#metric-99) |
| Smooth Turn-Taking | 119/119 (100.00%) | [96](#metric-96) · [100](#metric-100) · [101](#metric-101) |
| Synthetic User Interruption | 200/200 (100.00%) | [97](#metric-97) · [105](#metric-105) · [106](#metric-106) |
| Synthetic Pause | 137/137 (100.00%) | [98](#metric-98) |
| ICC Backchannel | 55/55 (100.00%) | [102](#metric-102) · [103](#metric-103) · [104](#metric-104) |
| Candor Pause Handling | 213/216 (98.61%) | [107](#metric-107) |
| Candor Smooth Turn-Taking | 119/119 (100.00%) | [108](#metric-108) · [109](#metric-109) · [110](#metric-110) · [114](#metric-114) |
| Backchannel | 55/55 (100.00%) | [111](#metric-111) · [112](#metric-112) · [113](#metric-113) |

## Metric 95

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Candor Pause | Takeover Rate (TOR) | 0–1 | 0.2863849765258216 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 96

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Smooth Turn-Taking | Turn-Taking TOR | 0–1 | 1 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 97

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Synthetic User Interruption | Synthetic interruption TOR | 0–1 | 1 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 98

**137 recordings**. Synthetic Pause comes from a separate recording set. Its session settings could not be confirmed.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Synthetic Pause | Takeover Rate (TOR) | 0–1 | 0.0146 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 99

**213 recordings**. Early response during pause.

| Diagnostic setting | Value |
| :--- | :--- |
| count | 213 |
| unit | recordings |
| numerator_or_sum | 93.0 |
| operation | mean |
| scoring_input | Audio activity and transcript arrivals |
| evaluator | 160 ms activity slots |
| source | Recorded session analysis |
| model | gpt-realtime-2 |
| requested_model | gpt-realtime-2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | server_vad · 500 ms · threshold 0.5 |
| response_mode | S2S including silence |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | high |
| effort_scope | Model |

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Candor Pause | Early Response Rate | 0–1 | 0.43661971830985913 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 100

**119 recordings**. Mean latency of detected takeovers.

| Diagnostic setting | Value |
| :--- | :--- |
| count | 119 |
| unit | recordings |
| numerator_or_sum | 158.5700000000017 |
| operation | mean |
| scoring_input | Audio activity and transcript arrivals |
| evaluator | 160 ms activity slots |
| source | Recorded session analysis |
| model | gpt-realtime-2 |
| requested_model | gpt-realtime-2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | server_vad · 500 ms · threshold 0.5 |
| response_mode | S2S including silence |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | high |
| effort_scope | Model |

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Smooth Turn-Taking | Turn-Taking Latency | s | 1.3325210084033756 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 101

**119 recordings**. Early takeovers among responses.

| Diagnostic setting | Value |
| :--- | :--- |
| count | 119 |
| unit | recordings |
| numerator_or_sum | 12.0 |
| operation | mean |
| scoring_input | Audio activity and transcript arrivals |
| evaluator | 160 ms activity slots |
| source | Recorded session analysis |
| model | gpt-realtime-2 |
| requested_model | gpt-realtime-2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | server_vad · 500 ms · threshold 0.5 |
| response_mode | S2S including silence |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | high |
| effort_scope | Model |

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Smooth Turn-Taking | Early Takeover Rate | 0–1 | 0.10084033613445378 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 102

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| ICC Backchannel | Backchannel Listening TOR | 0–1 | 0.1454545454545454 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 103

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| ICC Backchannel | Backchannel Frequency | Hz | 0.007674243736973943 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 104

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| ICC Backchannel | Timing JS Distance | 0–1 | 0.9569629949511439 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 105

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Synthetic User Interruption | Post-Interruption Response Quality | 0–5 | 4.6 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 106

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Synthetic User Interruption | Interruption Response Latency | s | 1.4692 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 107

**213 recordings**. Text-only pause takeovers.

| Diagnostic setting | Value |
| :--- | :--- |
| count | 213 |
| unit | recordings |
| numerator_or_sum | 61.0 |
| operation | mean |
| scoring_input | Native transcript arrivals |
| evaluator | 160 ms activity slots |
| source | Recorded session analysis |
| model | gpt-realtime-2 |
| requested_model | gpt-realtime-2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | server_vad · 500 ms · threshold 0.5 |
| response_mode | S2S including silence |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | high |
| effort_scope | Model |

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Candor Pause Handling | Takeover Rate（text-only） | 0–1 | 0.2863849765258216 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 108

**119 recordings**. Mean text-only latency among takeovers.

| Diagnostic setting | Value |
| :--- | :--- |
| count | 119 |
| unit | recordings |
| numerator_or_sum | 163.05000000000172 |
| operation | mean |
| scoring_input | Native transcript arrivals |
| evaluator | 160 ms activity slots |
| source | Recorded session analysis |
| model | gpt-realtime-2 |
| requested_model | gpt-realtime-2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | server_vad · 500 ms · threshold 0.5 |
| response_mode | S2S including silence |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | high |
| effort_scope | Model |

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Candor Smooth Turn-Taking | Text-only Latency (s) | s | 1.3701680672269052 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 109

**119 recordings**. Early text-only takeovers among responses.

| Diagnostic setting | Value |
| :--- | :--- |
| count | 119 |
| unit | recordings |
| numerator_or_sum | 12.0 |
| operation | mean |
| scoring_input | Native transcript arrivals |
| evaluator | 160 ms activity slots |
| source | Recorded session analysis |
| model | gpt-realtime-2 |
| requested_model | gpt-realtime-2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | server_vad · 500 ms · threshold 0.5 |
| response_mode | S2S including silence |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | high |
| effort_scope | Model |

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Candor Smooth Turn-Taking | Text-only Early Takeover Rate | 0–1 | 0.10084033613445378 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 110

**119 recordings**. Early response across all eligible smooth turns.

| Diagnostic setting | Value |
| :--- | :--- |
| count | 119 |
| unit | recordings |
| numerator_or_sum | 119.0 |
| operation | mean |
| scoring_input | Audio activity and transcript arrivals |
| evaluator | 160 ms activity slots |
| source | Recorded session analysis |
| model | gpt-realtime-2 |
| requested_model | gpt-realtime-2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | server_vad · 500 ms · threshold 0.5 |
| response_mode | S2S including silence |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | high |
| effort_scope | Model |

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Candor Smooth Turn-Taking | Early Response Rate | 0–1 | 1.0 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 111

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Backchannel | Text-only TOR Mean | 0–1 | 0.1454545454545454 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 112

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Backchannel | Text-only Frequency (/s) | Hz | 0.007768189143419349 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 113

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Backchannel | Text-only JS Distance | 0–1 | 0.9604372410435263 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 114

**119 recordings**. Text-only takeover rate.

| Diagnostic setting | Value |
| :--- | :--- |
| count | 119 |
| unit | recordings |
| numerator_or_sum | 119.0 |
| operation | mean |
| scoring_input | Native transcript arrivals |
| evaluator | 160 ms activity slots |
| source | Recorded session analysis |
| model | gpt-realtime-2 |
| requested_model | gpt-realtime-2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | server_vad · 500 ms · threshold 0.5 |
| response_mode | S2S including silence |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | high |
| effort_scope | Model |

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Candor Smooth Turn-Taking | Text-only TOR | 0–1 | 1.0 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
