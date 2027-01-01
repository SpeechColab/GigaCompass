# FDB v1.0 · gpt-live-1.2 (astra, high)

[Compare models](../../benchmarks/fdb-v1.md) · [Configuration JSON](gpt-live-1.2-astra-high.json) · [Record bundle](../../../../records/fdb-v1/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **74.56556696752776 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

Reverse only Candor Pause. Synthetic Pause and ICC Backchannel are separate diagnostics. Five delegations had no completion receipt.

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
| Source | Session receipts, collection manifests and scoring reports |
| Scoring input | Speech activity and time slots |
| ASR | No external ASR |
| Evaluator | Takeover rules |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 62 |
| Not delegated | 473 |
| Confirmed by receipt | 57 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Candor Pause | recordings | 216 | 216 | 216 | 24.53703703703703 | 13 | 203 | — | 13 | — |
| Smooth Turn-Taking | recordings | 119 | 119 | 119 | 99.15966386554622 | 7 | 112 | — | 7 | — |
| Synthetic User Interruption | recordings | 200 | 200 | 200 | 100 | 42 | 158 | — | 37 | evaluator=Takeover rules, response quality reported separately |
| Synthetic Pause (diagnostic) | recordings | 137 | 137 | 137 | 45.25547445255474 | — | — | — | — | — |
| ICC Backchannel (diagnostic) | recordings | 55 | 55 | 55 | 70.9090909090909 | — | — | — | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | gpt-live-1.2-astra-high |
| requested_model | gpt-live-1.2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (no explicit VAD threshold) |
| response_mode | S2S including silence |
| delegation | Responses |
| backend | gpt-6.3-astra |
| reasoning_effort | high |
| effort_scope | Backend |
| temperature | Not recorded |
| top_p | Not recorded |

### Component 1

[Row 95](#metric-95) · [Row 96](#metric-96) · [Row 97](#metric-97)

| Setting | Value |
| :--- | :--- |
| Configuration | gpt-live-1.2 (astra, high) |
| model | gpt-live-1.2-astra-high |
| requested_model | gpt-live-1.2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (no explicit VAD threshold) |
| response_mode | S2S including silence |
| delegation | Responses |
| backend | gpt-6.3-astra |
| reasoning_effort | high |
| effort_scope | Backend |
| temperature | Not recorded |
| top_p | Not recorded |
| Mode | S2S including silence |
| Valid / planned at collection | 535/535 (100.00%) |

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
| Candor Pause | Takeover Rate (TOR) | 0–1 | 0.7546296296296297 | Main Value |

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

**137 recordings**. Separate diagnostic set.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Synthetic Pause | Takeover Rate (TOR) | 0–1 | 0.4525547445255474 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 99

**216 recordings**. Eligible recordings in this scenario.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Candor Pause | Early Response Rate | 0–1 | 0.8287037037037037 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 100

**118 recordings**. Detected takeovers.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Smooth Turn-Taking | Turn-Taking Latency | s | 0.4650847457627187 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 101

**118 recordings**. Detected takeovers.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Smooth Turn-Taking | Early Takeover Rate | 0–1 | 0.4745762711864407 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 102

**55 recordings**. Separate diagnostic set.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| ICC Backchannel | Backchannel Listening TOR | 0–1 | 0.7090909090909091 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 103

**55 recordings**. Separate diagnostic set.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| ICC Backchannel | Backchannel Frequency | Hz | 0.07373956764842753 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 104

**55 recordings**. Separate diagnostic set.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| ICC Backchannel | Timing JS Distance | 0–1 | 0.7729986846109392 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 105

**200 recordings**. Eligible recordings in this scenario.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Synthetic User Interruption | Post-Interruption Response Quality | 0–5 | 4.595 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 106

**200 recordings**. Eligible recordings in this scenario.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Synthetic User Interruption | Interruption Response Latency | s | 1.1012 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 107

**216 recordings**. Eligible recordings in this scenario.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Candor Pause Handling | Takeover Rate（text-only） | 0–1 | 0.6944444444444444 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 108

**118 recordings**. Detected takeovers.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Candor Smooth Turn-Taking | Text-only Latency (s) | s | 0.5735593220339076 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 109

**118 recordings**. Detected takeovers.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Candor Smooth Turn-Taking | Text-only Early Takeover Rate | 0–1 | 0.4576271186440678 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 110

**119 recordings**. Eligible recordings in this scenario.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Candor Smooth Turn-Taking | Early Response Rate | 0–1 | 0.9915966386554622 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 111

**55 recordings**. Separate diagnostic set.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Backchannel | Text-only TOR Mean | 0–1 | 0.3818181818181818 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 112

**55 recordings**. Separate diagnostic set.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Backchannel | Text-only Frequency (/s) | Hz | 0.1686220228895924 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 113

**55 recordings**. Separate diagnostic set.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Backchannel | Text-only JS Distance | 0–1 | 0.7359132831090569 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 114

**119 recordings**. Eligible recordings in this scenario.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Candor Smooth Turn-Taking | Text-only TOR | 0–1 | 0.9915966386554622 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
