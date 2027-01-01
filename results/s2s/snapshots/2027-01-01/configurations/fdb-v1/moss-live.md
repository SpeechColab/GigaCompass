# FDB v1.0 · moss-live-1.1-2026-12-03

[Compare models](../../benchmarks/fdb-v1.md) · [Configuration JSON](moss-live.json) · [Record bundle](../../../../records/fdb-v1/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **91.66785973648719 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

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
| Candor Pause | items | 216 | 216 | 216 | 92.12962962962963 | — | — | — | — | — |
| Smooth Turn-Taking | items | 119 | 119 | 119 | 84.87394957983193 | — | — | — | — | — |
| Synthetic User Interruption | items | 200 | 200 | 200 | 98.0 | — | — | — | — | asr=No external ASR for ranking, evaluator=Takeover rules, separate quality judge |
| Synthetic Pause (diagnostic) | items | 137 | 137 | 137 | 8.75912408759124 | — | — | — | — | — |
| ICC Backchannel (diagnostic) | items | 55 | 55 | 55 | 3.6363636363636362 | — | — | — | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**By component.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

This score combines different settings. Each component lists its scoring inputs.

### Component 1

[Row 95](#metric-95) · [Row 96](#metric-96)

| Setting | Value |
| :--- | :--- |
| Configuration | moss-live-1.1-2026-12-03 |
| model | moss-live |
| requested_model | 1.1-2026-12-03 |
| voice | Not recorded |
| voice_source | Not specified or echoed |
| turn_detection | Not specified or echoed |
| response_mode | S2S including silence |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | Not recorded |
| effort_scope | Not specified |
| temperature | Not recorded |
| top_p | Not recorded |
| Mode | S2S including silence |
| Valid / planned at collection | 335/335 (100.00%) |

### Component 2

[Row 97](#metric-97)

| Setting | Value |
| :--- | :--- |
| Configuration | moss-live-1.1-2026-12-03 · Synthetic interruption |
| model | moss-live |
| requested_model | 1.1-2026-12-03 |
| voice | Not recorded |
| voice_source | Not specified or echoed |
| turn_detection | Not specified or echoed |
| response_mode | S2S including silence |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | Not recorded |
| effort_scope | Not specified |
| temperature | Not recorded |
| top_p | Not recorded |
| Mode | S2S including silence |
| Valid / planned at collection | 200/200 (100.00%) |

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
| Candor Pause | Takeover Rate (TOR) | 0–1 | 0.0787037037037037 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 96

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Smooth Turn-Taking | Turn-Taking TOR | 0–1 | 0.8487394957983193 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 97

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Synthetic User Interruption | Synthetic interruption TOR | 0–1 | 0.98 | Main Value |

[Component 2](#component-2) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 98

**137 recordings**. Independent Synthetic Pause set. Use fused activity in complete 160 ms slots. Takeover requires activity and either a response span of at least 1 s or more than three lexical units.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Synthetic Pause | Takeover Rate (TOR) | 0–1 | 0.08759124087591241 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 99

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Candor Pause | Early Response Rate | 0–1 | 0.212962962962963 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 100

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Smooth Turn-Taking | Turn-Taking Latency | s | 1.912376237623773 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 101

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Smooth Turn-Taking | Early Takeover Rate | 0–1 | 0.06930693069306931 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 102

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| ICC Backchannel | Backchannel Listening TOR | 0–1 | 0.03636363636363636 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 103

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| ICC Backchannel | Backchannel Frequency | Hz | 0.0160171473938551 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 104

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| ICC Backchannel | Timing JS Distance | 0–1 | 0.912434082209658 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 105

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Synthetic User Interruption | Post-Interruption Response Quality | 0–5 | 4.678571428571429 | Diagnostic |

[Component 2](#component-2) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 106

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Synthetic User Interruption | Interruption Response Latency | s | 1.176326530612245 | Diagnostic |

[Component 2](#component-2) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 107

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Candor Pause Handling | Takeover Rate（text-only） | 0–1 | 0.04629629629629629 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 108

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Candor Smooth Turn-Taking | Text-only Latency (s) | s | 2.36098901098902 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 109

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Candor Smooth Turn-Taking | Text-only Early Takeover Rate | 0–1 | 0.05494505494505494 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 110

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Candor Smooth Turn-Taking | Early Response Rate | 0–1 | 0.9411764705882353 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 111

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Backchannel | Text-only TOR Mean | 0–1 | 0 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 112

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Backchannel | Text-only Frequency (/s) | Hz | 0.0175280823463485 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 113

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Backchannel | Text-only JS Distance | 0–1 | 0.9218287253329277 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 114

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Candor Smooth Turn-Taking | Text-only TOR | 0–1 | 0.7647058823529411 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
