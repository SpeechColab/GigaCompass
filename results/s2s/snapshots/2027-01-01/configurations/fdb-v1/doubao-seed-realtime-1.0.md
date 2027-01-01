# FDB v1.0 · doubao-seed-realtime-1.0 (1.3.0.0)

[Compare models](../../benchmarks/fdb-v1.md) · [Configuration JSON](doubao-seed-realtime-1.0.json) · [Record bundle](../../../../records/fdb-v1/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **93.23840647370059 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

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
| Source | Collection code |
| Scoring input | Speech activity and time slots |
| ASR | No external ASR |
| Evaluator | Takeover rules |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Candor Pause | items | 216 | 216 | 216 | 80.55555555555556 | — | — | — | — | turn_detection=Server VAD, commit after 2 s silence |
| Smooth Turn-Taking | items | 119 | 119 | 119 | 99.15966386554622 | — | — | — | — | turn_detection=Server VAD, commit after 2 s silence |
| Synthetic User Interruption | items | 200 | 200 | 200 | 100 | — | — | — | — | turn_detection=Server turn detection, VAD not sent, asr=No external ASR for ranking, evaluator=Takeover rules, separate quality judge |
| Synthetic Pause (diagnostic) | items | 137 | 137 | 137 | 7.2992700729927 | — | — | — | — | turn_detection=Server VAD, commit after 2 s silence |
| ICC Backchannel (diagnostic) | items | 55 | 55 | 55 | 27.27272727272727 | — | — | — | — | turn_detection=Server VAD, commit after 2 s silence |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | doubao-seed-realtime-1.0 |
| requested_model | 1.3.0.0 |
| voice | zh_female_vv_jupiter_bigtts |
| voice_source | Run configuration |
| turn_detection | Server turn detection, per-subset commit |
| response_mode | S2S including silence |
| delegation | False |
| backend | Not applicable |
| reasoning_effort | Not applicable |
| effort_scope | Not specified |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | 1.3.0.0 |
| mode | Native front end |
| input_audio | 16 kHz PCM16 |
| output_audio | 24 kHz PCM16 |
| frontend | Doubao-Seed-Realtime-1.0 |

### Component 1

[Row 95](#metric-95) · [Row 96](#metric-96) · [Row 97](#metric-97)

| Setting | Value |
| :--- | :--- |
| Configuration | doubao-seed-realtime-1.0 (1.3.0.0) |
| model | doubao-seed-realtime-1.0 |
| requested_model | 1.3.0.0 |
| voice | zh_female_vv_jupiter_bigtts |
| voice_source | Run configuration |
| turn_detection | Server turn detection, per-subset commit |
| response_mode | S2S including silence |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | Not recorded |
| effort_scope | Not specified |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | 1.3.0.0 |
| mode | Native front end |
| input_audio | 16 kHz PCM16 |
| output_audio | 24 kHz PCM16 |
| frontend | Doubao-Seed-Realtime-1.0 |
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
| Candor Pause | Takeover Rate (TOR) | 0–1 | 0.1944444444444444 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 96

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Smooth Turn-Taking | Turn-Taking TOR | 0–1 | 0.9915966386554622 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 97

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Synthetic User Interruption | Synthetic interruption TOR | 0–1 | 1 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 98

**137 recordings**. Independent Synthetic Pause set. Use fused activity in complete 160 ms slots. Takeover requires activity and either a response span of at least 1 s or more than three lexical units.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Synthetic Pause | Takeover Rate (TOR) | 0–1 | 0.072992700729927 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 99

**216 recordings**. Use this subset independently. No cross-subset imputation.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Candor Pause | Early Response Rate | 0–1 | 0.3842592592592592 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 100

**118 valid turns**. Only eligible turns for this measure are counted.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Smooth Turn-Taking | Turn-Taking Latency | s | 0.4969491525423894 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 101

**118 valid turns**. Only eligible turns for this measure are counted.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Smooth Turn-Taking | Early Takeover Rate | 0–1 | 0.2203389830508475 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 102

**55 ICC recordings**. Fused backchannel activity. Frequency is in Hz.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| ICC Backchannel | Backchannel Listening TOR | 0–1 | 0.2727272727272727 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 103

**55 ICC recordings**. Fused backchannel activity. Frequency is in Hz.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| ICC Backchannel | Backchannel Frequency | Hz | 0.07039560926864857 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 104

**55 ICC recordings**. Fused backchannel activity. Frequency is in Hz.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| ICC Backchannel | Timing JS Distance | 0–1 | 0.7917732193170255 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 105

**200 recordings**. Use this subset independently. No cross-subset imputation.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Synthetic User Interruption | Post-Interruption Response Quality | 0–5 | 4.8 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 106

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Synthetic User Interruption | Interruption Response Latency | s | 0.6592000000000006 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 107

**216 recordings**. Use this subset independently. No cross-subset imputation.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Candor Pause Handling | Takeover Rate（text-only） | 0–1 | 0.1712962962962963 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 108

**118 valid turns**. Only eligible turns for this measure are counted.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Candor Smooth Turn-Taking | Text-only Latency (s) | s | 0.8978813559322223 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 109

**118 valid turns**. Only eligible turns for this measure are counted.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Candor Smooth Turn-Taking | Text-only Early Takeover Rate | 0–1 | 0.05084745762711865 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 110

**119 recordings**. Use this subset independently. No cross-subset imputation.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Candor Smooth Turn-Taking | Early Response Rate | 0–1 | 1 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 111

**55 ICC recordings**. Text-only backchannel activity. Frequency is in Hz.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Backchannel | Text-only TOR Mean | 0–1 | 0.2909090909090909 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 112

**55 ICC recordings**. Text-only backchannel activity. Frequency is in Hz.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Backchannel | Text-only Frequency (/s) | Hz | 0.010035304403716 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 113

**55 ICC recordings**. Text-only backchannel activity. Frequency is in Hz.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Backchannel | Text-only JS Distance | 0–1 | 0.9510582120615273 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 114

**119 recordings**. Use this subset independently. No cross-subset imputation.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Candor Smooth Turn-Taking | Text-only TOR | 0–1 | 0.9915966386554622 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
