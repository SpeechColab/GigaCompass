# AudioMC · moss-live-1.1-2026-12-03

[Compare models](../../benchmarks/audio-mc.md) · [Configuration JSON](moss-live.json) · [Record bundle](../../../../records/audio-mc/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **42.87695619277477 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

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
| Source | Collection code |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | qwen3.8-flash |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 9 |
| Direct | 443 |
| Silent without delegation | 0 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Inference Memory | questions | 132 | 132 | 132 | 37.72306397306399 | 4 | — | 128 | — | — |
| Instruction Retention | questions | 120 | 120 | 120 | 39.6686507936508 | 2 | — | 118 | — | — |
| Self-Coherence | questions | 83 | 83 | 83 | 42.654935426019755 | 1 | — | 82 | — | — |
| Voice Editing | questions | 117 | 117 | 117 | 52.13967537685487 | 2 | — | 115 | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | moss-live |
| requested_model | 1.1-2026-12-03 |
| voice | Not recorded |
| voice_source | Not specified or echoed |
| turn_detection | Not specified or echoed |
| response_mode | S2S |
| delegation | Server-managed |
| backend | Not recorded |
| reasoning_effort | Managed by service, not echoed |
| effort_scope | Managed by service, not echoed |
| temperature | Not recorded |
| top_p | Not recorded |

### Component 1

[Row 18](#metric-18) · [Row 19](#metric-19)

| Setting | Value |
| :--- | :--- |
| Configuration | moss-live-1.1-2026-12-03 |
| model | moss-live |
| requested_model | 1.1-2026-12-03 |
| voice | Not recorded |
| voice_source | Not specified or echoed |
| turn_detection | Not specified or echoed |
| response_mode | S2S |
| delegation | Server-managed |
| backend | Not recorded |
| reasoning_effort | Not recorded |
| effort_scope | Managed by service, not echoed |
| temperature | Not recorded |
| top_p | Not recorded |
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
| Audio Cue Inference Memory | — | [28](#metric-28) · [29](#metric-29) |
| Complete History | — | [30](#metric-30) · [31](#metric-31) |

## Metric 18

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | APR | 0–100 | 32.30088495575221 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 19

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | ARS | 0–100 | 53.45302742979734 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 20

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Inference Memory | APR | 0–100 | 33.33333333333334 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 21

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Inference Memory | ARS | 0–100 | 42.11279461279462 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 22

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Instruction Retention | APR | 0–100 | 27.5 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 23

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Instruction Retention | ARS | 0–100 | 51.83730158730159 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 24

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Self-Coherence | APR | 0–100 | 33.73493975903614 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 25

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Self-Coherence | ARS | 0–100 | 51.57493109300337 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 26

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Voice Editing | APR | 0–100 | 35.04273504273505 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 27

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Voice Editing | ARS | 0–100 | 69.23661571097469 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 28

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Audio Cue Inference Memory | APR | 0–100 | 19.04761904761905 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 29

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Audio Cue Inference Memory | ARS | 0–100 | 25 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 30

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Complete History | APR | 0–100 | 32.37250554323725 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 31

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Complete History | ARS | 0–100 | 53.49763872491145 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
