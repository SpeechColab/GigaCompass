# AudioMC · gpt-live-1 (astra, medium)

[Compare models](../../benchmarks/audio-mc.md) · [Configuration JSON](gpt-live-astra-medium.json) · [Record bundle](../../../../records/audio-mc/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **57.43457499290832 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

APR and ARS use overlapping groups by axis, audio cue and complete history. Group counts cannot be summed.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | conversations |
| Counts for ranked subsets | All scopes reported |
| Planned | 452 |
| Valid at collection | 450 |
| Scored | 450 |
| Unscored | 2 |
| Sample coverage (%) | 99.56 |
| Denominator rule | Average overall APR and ARS. Retain scored failures. Use each measure's eligible conversations or turns. Diagnostic axes overlap and cannot be added. |
| Source | Collection code |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | qwen3.8-flash |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 398 |
| Direct | 52 |
| Silent without delegation | 0 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Inference Memory | questions | 132 | 131 | 131 | 56.679389312977094 | 121 | — | 10 | — | — |
| Instruction Retention | questions | 120 | 120 | 120 | 54.74834656084656 | 93 | — | 27 | — | — |
| Self-Coherence | questions | 83 | 83 | 83 | 47.88675681747971 | 69 | — | 14 | — | — |
| Voice Editing | questions | 117 | 116 | 116 | 67.89789951427882 | 115 | — | 1 | — | — |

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
| response_mode | S2S |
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

[Row 18](#metric-18) · [Row 19](#metric-19)

| Setting | Value |
| :--- | :--- |
| Configuration | gpt-live-1 (astra, medium) |
| model | gpt-live-astra-medium |
| requested_model | gpt-live-1 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (VAD not sent) |
| response_mode | S2S |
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
| Mode | S2S |
| Valid / planned at collection | 450/452 (99.56%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Equal weights for overall APR and ARS. |
| judge_model | qwen3.8-flash |
| asr | No external ASR |
| method | qwen3.8-flash |
| answer_source | Native text |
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
| Overall | 450/452 (99.56%) | [18](#metric-18) · [19](#metric-19) |
| Inference Memory | 131/132 (99.24%) | [20](#metric-20) · [21](#metric-21) |
| Instruction Retention | 120/120 (100.00%) | [22](#metric-22) · [23](#metric-23) |
| Self-Coherence | 83/83 (100.00%) | [24](#metric-24) · [25](#metric-25) |
| Voice Editing | 116/117 (99.15%) | [26](#metric-26) · [27](#metric-27) |
| Audio Cue Inference Memory | 42 / Not recorded | [28](#metric-28) · [29](#metric-29) |
| Complete History | 449 / Not recorded | [30](#metric-30) · [31](#metric-31) |

## Metric 18

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | APR | 0–100 | 48 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 19

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | ARS | 0–100 | 66.86914998581665 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 20

**131 conversations**. Group by axis, audio cue or complete history. These groups can overlap.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Inference Memory | APR | 0–100 | 53.43511450381679 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 21

**131 conversations**. Group by axis, audio cue or complete history. These groups can overlap.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Inference Memory | ARS | 0–100 | 59.9236641221374 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 22

**120 conversations**. Group by axis, audio cue or complete history. These groups can overlap.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Instruction Retention | APR | 0–100 | 45.83333333333334 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 23

**120 conversations**. Group by axis, audio cue or complete history. These groups can overlap.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Instruction Retention | ARS | 0–100 | 63.66335978835978 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 24

**83 conversations**. Group by axis, audio cue or complete history. These groups can overlap.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Self-Coherence | APR | 0–100 | 36.14457831325301 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 25

**83 conversations**. Group by axis, audio cue or complete history. These groups can overlap.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Self-Coherence | ARS | 0–100 | 59.62893532170641 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 26

**116 conversations**. Group by axis, audio cue or complete history. These groups can overlap.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Voice Editing | APR | 0–100 | 52.58620689655172 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 27

**116 conversations**. Group by axis, audio cue or complete history. These groups can overlap.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Voice Editing | ARS | 0–100 | 83.20959213200592 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 28

**42 conversations**. Group by axis, audio cue or complete history. These groups can overlap.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Audio Cue Inference Memory | APR | 0–100 | 21.42857142857143 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 29

**42 conversations**. Group by axis, audio cue or complete history. These groups can overlap.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Audio Cue Inference Memory | ARS | 0–100 | 26.98412698412698 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 30

**449 conversations**. Group by axis, audio cue or complete history. These groups can overlap.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Complete History | APR | 0–100 | 47.88418708240535 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 31

**449 conversations**. Group by axis, audio cue or complete history. These groups can overlap.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Complete History | ARS | 0–100 | 66.79536190115255 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
