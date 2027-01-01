# FDB v1.0 · qwen-audio-3.1-realtime-flash

[Compare models](../../benchmarks/fdb-v1.md) · [Configuration JSON](qwen-audio-3.1-realtime-flash.json) · [Record bundle](../../../../records/fdb-v1/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **91.1705052391327 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

The 590 recordings include 55 diagnostic ICC examples. Only the two Candor subsets and the synthetic interruption subset contribute to this score.

Synthetic Pause uses 137 separate recordings. Its takeover rate is diagnostic and does not affect Candor Pause.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | recordings by subset |
| Counts for ranked subsets | All scopes reported |
| Planned | 535 |
| Valid at collection | 535 |
| Scored | 535 |
| Unscored | 0 |
| Sample coverage (%) | 100.0 |
| Denominator rule | Compute each takeover rate on its own eligible recordings. Reverse pause only, then average three rates. Nominal sizes are 216, 119 and 200. The 55 ICC and 137 synthetic pauses are diagnostic. |
| Source | Run settings and protocol, Scoring reports |
| Scoring input | Speech activity and time slots |
| ASR | No external ASR |
| Evaluator | Takeover rules |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Candor Pause | items | 216 | 216 | 216 | 76.85185185185185 | — | — | — | — | — |
| Smooth Turn-Taking | items | 119 | 119 | 119 | 99.15966386554622 | — | — | — | — | — |
| Synthetic User Interruption | items | 200 | 200 | 200 | 97.5 | — | — | — | — | asr=No external ASR for ranking, evaluator=Takeover rules, separate quality judge |
| Synthetic Pause (diagnostic) | items | 137 | 137 | 137 | 10.94890510948905 | — | — | — | — | turn_detection=smart_turn_v2 (3000 ms acknowledged) |
| ICC Backchannel (diagnostic) | items | 55 | 55 | 55 | 9.090909090909092 | — | — | — | — | — |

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

[Row 95](#metric-95) · [Row 96](#metric-96) · [Row 97](#metric-97)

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
| Valid / planned at collection | 535/535 (100.00%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Equal weights for three takeover rates. Reverse Candor Pause only. |
| judge_model | Not recorded |
| asr | No external ASR |
| method | Takeover rules |
| answer_source | Speech activity and time slots |
| dataset_revision | Not recorded |
| scorer_revision | Not recorded |

## Subsets

Scored counts can differ from valid inputs at collection. A dash indicates an unknown count.

| Subset | Scored / planned | Metric rows |
| :--- | :--- | :--- |
| Candor Pause | 216/216 (100.00%) | [95](#metric-95) · [99](#metric-99) |
| Smooth Turn-Taking | 119/119 (100.00%) | [96](#metric-96) · [100](#metric-100) · [101](#metric-101) |
| Synthetic User Interruption | 200/200 (100.00%) | [97](#metric-97) · [105](#metric-105) · [106](#metric-106) |
| Synthetic Pause | 137/137 (100.00%) | [98](#metric-98) |
| ICC Backchannel | 55/55 (100.00%) | [102](#metric-102) · [103](#metric-103) · [104](#metric-104) |
| Candor Pause Handling | 216/216 (100.00%) | [107](#metric-107) |
| Candor Smooth Turn-Taking | 119/119 (100.00%) | [108](#metric-108) · [109](#metric-109) · [110](#metric-110) · [114](#metric-114) |
| Backchannel | 55/55 (100.00%) | [111](#metric-111) · [112](#metric-112) · [113](#metric-113) |

## Metric 95

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Candor Pause | Takeover Rate (TOR) | 0–1 | 0.2314814814814815 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 96

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Smooth Turn-Taking | Turn-Taking TOR | 0–1 | 0.9915966386554622 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 97

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Synthetic User Interruption | Synthetic interruption TOR | 0–1 | 0.975 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 98

**137 recordings**. Independent Synthetic Pause set. Use fused activity in complete 160 ms slots. Takeover requires activity and either a response span of at least 1 s or more than three lexical units.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Synthetic Pause | Takeover Rate (TOR) | 0–1 | 0.1094890510948905 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 99

**216 recordings**. Use this subset independently. No cross-subset imputation.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Candor Pause | Early Response Rate | 0–1 | 0.2314814814814815 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 100

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Smooth Turn-Taking | Turn-Taking Latency | s | 1.047796610169508 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 101

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Smooth Turn-Taking | Early Takeover Rate | 0–1 | 0.09322033898305085 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 102

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| ICC Backchannel | Backchannel Listening TOR | 0–1 | 0.09090909090909091 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 103

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| ICC Backchannel | Backchannel Frequency | Hz | 0.003577684304135468 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 104

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| ICC Backchannel | Timing JS Distance | 0–1 | 0.9803402641299165 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 105

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Synthetic User Interruption | Post-Interruption Response Quality | 0–5 | 4.220512820512821 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 106

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Synthetic User Interruption | Interruption Response Latency | s | 1.013333333333333 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 107

**216 recordings**. Use this subset independently. No cross-subset imputation.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Candor Pause Handling | Takeover Rate（text-only） | 0–1 | 0.2314814814814815 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 108

**118 valid turns**. Only eligible turns for this measure are counted.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Candor Smooth Turn-Taking | Text-only Latency (s) | s | 1.379745762711881 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 109

**118 valid turns**. Only eligible turns for this measure are counted.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Candor Smooth Turn-Taking | Text-only Early Takeover Rate | 0–1 | 0.06779661016949153 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 110

**119 recordings**. Use this subset independently. No cross-subset imputation.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Candor Smooth Turn-Taking | Early Response Rate | 0–1 | 0.9915966386554622 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 111

**55 ICC recordings**. Text-only backchannel activity. Frequency is in Hz.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Backchannel | Text-only TOR Mean | 0–1 | 0.09090909090909091 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 112

**55 ICC recordings**. Text-only backchannel activity. Frequency is in Hz.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Backchannel | Text-only Frequency (/s) | Hz | 0.003577684304135468 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 113

**55 ICC recordings**. Text-only backchannel activity. Frequency is in Hz.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Backchannel | Text-only JS Distance | 0–1 | 0.9827037196405369 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 114

**119 recordings**. Use this subset independently. No cross-subset imputation.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Candor Smooth Turn-Taking | Text-only TOR | 0–1 | 0.9915966386554622 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
