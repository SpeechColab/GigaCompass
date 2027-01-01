# AudioMC · doubao-seed-realtime-1.0 (1.3.0.0)

[Compare models](../../benchmarks/audio-mc.md) · [Configuration JSON](doubao-seed-realtime-1.0.json) · [Record bundle](../../../../records/audio-mc/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **41.45474148516183 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

APR and ARS use overlapping groups by axis, audio cue and complete history. Group counts cannot be summed.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | conversations |
| Counts for ranked subsets | All scopes reported |
| Planned | 452 |
| Valid at collection | 452 |
| Scored | 452 |
| Unscored | 0 |
| Sample coverage (%) | 100.0 |
| Denominator rule | Average overall APR and ARS. Retain scored failures. Use each measure's eligible conversations or turns. Diagnostic axes overlap and cannot be added. |
| Source | Collection code, Request settings |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | qwen3.8-flash |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Inference Memory | questions | 132 | 132 | 132 | 39.10563973063973 | — | — | — | — | — |
| Instruction Retention | questions | 120 | 120 | 120 | 38.925925925925924 | — | — | — | — | — |
| Self-Coherence | questions | 83 | 83 | 83 | 43.390881207146265 | — | — | — | — | — |
| Voice Editing | questions | 117 | 117 | 117 | 45.32516628670475 | — | — | — | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | doubao-seed-realtime-1.0 |
| requested_model | 1.3.0.0 |
| voice | zh_female_vv_jupiter_bigtts |
| voice_source | Run configuration |
| turn_detection | Server VAD, commit after 2 s silence |
| response_mode | S2S |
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

[Row 18](#metric-18) · [Row 19](#metric-19)

| Setting | Value |
| :--- | :--- |
| Configuration | doubao-seed-realtime-1.0 (1.3.0.0) |
| model | doubao-seed-realtime-1.0 |
| requested_model | 1.3.0.0 |
| voice | zh_female_vv_jupiter_bigtts |
| voice_source | Run configuration |
| turn_detection | Server VAD, commit after 2 s silence |
| response_mode | S2S |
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
| Mode | S2S |
| Valid / planned at collection | 452/452 (100.00%) |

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
| Overall | 452/452 (100.00%) | [18](#metric-18) · [19](#metric-19) |
| Inference Memory | 132/132 (100.00%) | [20](#metric-20) · [21](#metric-21) |
| Instruction Retention | 120/120 (100.00%) | [22](#metric-22) · [23](#metric-23) |
| Self-Coherence | 83/83 (100.00%) | [24](#metric-24) · [25](#metric-25) |
| Voice Editing | 117/117 (100.00%) | [26](#metric-26) · [27](#metric-27) |
| Audio Cue Inference Memory | 42 / Not recorded | [28](#metric-28) · [29](#metric-29) |
| Complete History | 451 / Not recorded | [30](#metric-30) · [31](#metric-31) |

## Metric 18

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | APR | 0–100 | 29.86725663716814 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 19

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | ARS | 0–100 | 53.04222633315553 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 20

**132 conversations**. Group by axis, audio cue or complete history. These groups can overlap.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Inference Memory | APR | 0–100 | 34.84848484848485 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 21

**132 conversations**. Group by axis, audio cue or complete history. These groups can overlap.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Inference Memory | ARS | 0–100 | 43.36279461279461 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 22

**120 conversations**. Group by axis, audio cue or complete history. These groups can overlap.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Instruction Retention | APR | 0–100 | 28.33333333333333 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 23

**120 conversations**. Group by axis, audio cue or complete history. These groups can overlap.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Instruction Retention | ARS | 0–100 | 49.51851851851852 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 24

**83 conversations**. Group by axis, audio cue or complete history. These groups can overlap.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Self-Coherence | APR | 0–100 | 32.53012048192771 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 25

**83 conversations**. Group by axis, audio cue or complete history. These groups can overlap.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Self-Coherence | ARS | 0–100 | 54.25164193236483 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 26

**117 conversations**. Group by axis, audio cue or complete history. These groups can overlap.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Voice Editing | APR | 0–100 | 23.93162393162393 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 27

**117 conversations**. Group by axis, audio cue or complete history. These groups can overlap.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Voice Editing | ARS | 0–100 | 66.71870864178557 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 28

**42 conversations**. Group by axis, audio cue or complete history. These groups can overlap.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Audio Cue Inference Memory | APR | 0–100 | 26.19047619047619 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 29

**42 conversations**. Group by axis, audio cue or complete history. These groups can overlap.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Audio Cue Inference Memory | ARS | 0–100 | 29.36507936507937 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 30

**451 conversations**. Group by axis, audio cue or complete history. These groups can overlap.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Complete History | APR | 0–100 | 29.93348115299335 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 31

**451 conversations**. Group by axis, audio cue or complete history. These groups can overlap.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Complete History | ARS | 0–100 | 53.08592676109306 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
