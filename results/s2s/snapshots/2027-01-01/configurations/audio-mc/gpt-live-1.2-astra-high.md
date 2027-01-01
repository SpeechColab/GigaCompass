# AudioMC · gpt-live-1.2 (astra, high)

[Compare models](../../benchmarks/audio-mc.md) · [Configuration JSON](gpt-live-1.2-astra-high.json) · [Record bundle](../../../../records/audio-mc/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **59.04256643653964 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

Excluded at collection: 4. Excluded after collection: 0.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | conversations |
| Counts for ranked subsets | All scopes reported |
| Planned | 452 |
| Valid at collection | 448 |
| Scored | 448 |
| Unscored | 4 |
| Sample coverage (%) | 99.12 |
| Denominator rule | Average overall APR and ARS. Retain scored failures. Use each measure's eligible conversations or turns. Diagnostic axes overlap and cannot be added. |
| Source | Session receipts, collection manifests and scoring reports |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | qwen3.8-flash |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 414 |
| Not delegated | 34 |
| Confirmed by receipt | 414 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Inference Memory | items | 132 | 132 | 132 | 61.92550505050505 | — | — | — | — | — |
| Instruction Retention | items | 120 | 119 | 119 | 55.90002667733759 | — | — | — | — | — |
| Self-Coherence | items | 83 | 82 | 82 | 47.07603879859978 | — | — | — | — | — |
| Voice Editing | items | 117 | 115 | 115 | 67.51795426795427 | — | — | — | — | — |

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
| response_mode | S2S |
| delegation | Responses |
| backend | gpt-6.3-astra |
| reasoning_effort | high |
| effort_scope | Backend |
| temperature | Not recorded |
| top_p | Not recorded |

### Component 1

[Row 18](#metric-18) · [Row 19](#metric-19)

| Setting | Value |
| :--- | :--- |
| Configuration | gpt-live-1.2 (astra, high) |
| model | gpt-live-1.2-astra-high |
| requested_model | gpt-live-1.2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (no explicit VAD threshold) |
| response_mode | S2S |
| delegation | Responses |
| backend | gpt-6.3-astra |
| reasoning_effort | high |
| effort_scope | Backend |
| temperature | Not recorded |
| top_p | Not recorded |
| Mode | S2S |
| Valid / planned at collection | 448/452 (99.12%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Equal weights for overall APR and ARS. |
| method | qwen3.8-flash |
| asr | No external ASR |
| answer_source | Native text |
| judge_model | qwen3.8-flash |
| dataset_revision | Not recorded |
| scorer_revision | Not recorded |

Dataset inventory sizes can differ from the number of scored examples.

| Input list | Items |
| :--- | ---: |
| Audio MultiChallenge | 452 |

## Subsets

Scored counts can differ from valid inputs at collection. A dash indicates an unknown count.

| Subset | Scored / planned | Metric rows |
| :--- | :--- | :--- |
| Overall | 448/452 (99.12%) | [18](#metric-18) · [19](#metric-19) |
| Inference Memory | 132/132 (100.00%) | [20](#metric-20) · [21](#metric-21) |
| Instruction Retention | 119/120 (99.17%) | [22](#metric-22) · [23](#metric-23) |
| Self-Coherence | 82/83 (98.80%) | [24](#metric-24) · [25](#metric-25) |
| Voice Editing | 115/117 (98.29%) | [26](#metric-26) · [27](#metric-27) |
| Audio Cue Inference Memory | 42 / Not recorded | [28](#metric-28) · [29](#metric-29) |
| Complete History | 447 / Not recorded | [30](#metric-30) · [31](#metric-31) |

## Metric 18

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | APR | 0–100 | 50.66964285714285 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 19

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | ARS | 0–100 | 67.41549001593644 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 20

**132 conversations**. Scored conversations in this scope.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Inference Memory | APR | 0–100 | 58.33333333333334 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 21

**132 conversations**. Scored conversations in this scope.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Inference Memory | ARS | 0–100 | 65.51767676767678 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 22

**119 conversations**. Scored conversations in this scope.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Instruction Retention | APR | 0–100 | 47.05882352941176 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 23

**119 conversations**. Scored conversations in this scope.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Instruction Retention | ARS | 0–100 | 64.74122982526343 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 24

**82 conversations**. Scored conversations in this scope.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Self-Coherence | APR | 0–100 | 36.58536585365854 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 25

**82 conversations**. Scored conversations in this scope.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Self-Coherence | ARS | 0–100 | 57.56671174354101 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 26

**115 conversations**. Scored conversations in this scope.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Voice Editing | APR | 0–100 | 55.65217391304348 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 27

**115 conversations**. Scored conversations in this scope.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Voice Editing | ARS | 0–100 | 79.38373462286505 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 28

**42 conversations**. Scored conversations in this scope.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Audio Cue Inference Memory | APR | 0–100 | 33.33333333333333 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 29

**42 conversations**. Scored conversations in this scope.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Audio Cue Inference Memory | ARS | 0–100 | 35.71428571428572 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 30

**447 conversations**. Scored conversations in this scope.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Complete History | APR | 0–100 | 50.55928411633109 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 31

**447 conversations**. Scored conversations in this scope.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Complete History | ARS | 0–100 | 67.34259402044637 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
