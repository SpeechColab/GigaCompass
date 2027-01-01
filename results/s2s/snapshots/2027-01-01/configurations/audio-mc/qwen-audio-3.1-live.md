# AudioMC · qwen-audio-3.1-live

[Compare models](../../benchmarks/audio-mc.md) · [Configuration JSON](qwen-audio-3.1-live.json) · [Record bundle](../../../../records/audio-mc/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **48.63163538771946 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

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
| Source | Session receipts, Per-example traces, Request settings |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | qwen3.8-flash |

| Routing | Recorded value |
| :--- | :--- |
| Basis | scored |
| Delegated | 227 |
| Direct | 225 |
| Silent without delegation | 0 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Inference Memory | questions | 132 | 132 | 132 | 40.57870370370371 | 65 | — | 67 | — | — |
| Instruction Retention | questions | 120 | 120 | 120 | 53.21792328042328 | 40 | — | 80 | — | — |
| Self-Coherence | questions | 83 | 83 | 83 | 46.99296687248494 | 34 | — | 49 | — | — |
| Voice Editing | questions | 117 | 117 | 117 | 54.17558343840396 | 88 | — | 29 | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes request details.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | qwen-audio-3.1-live |
| requested_model | qwen-audio-3.1-live |
| voice | yunshu |
| voice_source | Run configuration |
| turn_detection | duplex |
| response_mode | S2S |
| delegation | Responses |
| backend | qwen4-max |
| reasoning_effort | Not sent or echoed |
| effort_scope | Not sent or echoed |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | qwen-audio-4.0-realtime-preview |
| mode | type=duplex |
| input_audio | pcm |
| output_audio | pcm |
| request_scope | batch requests |

### Component 1

[Row 18](#metric-18) · [Row 19](#metric-19)

| Setting | Value |
| :--- | :--- |
| Configuration | qwen-audio-3.1-live |
| model | qwen-audio-3.1-live |
| requested_model | qwen-audio-3.1-live |
| voice | yunshu |
| voice_source | Run configuration |
| turn_detection | duplex |
| response_mode | S2S |
| delegation | Responses |
| backend | qwen4-max |
| reasoning_effort | Not recorded |
| effort_scope | Not sent or echoed |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | qwen-audio-4.0-realtime-preview |
| mode | type=duplex |
| input_audio | pcm |
| output_audio | pcm |
| request_scope | batch requests |
| Mode | S2S |
| Valid / planned at collection | 452/452 (100.00%) |
| scored | 452 |
| judge | qwen3.8-flash |
| delegated | 227 |
| Direct | 225 |
| Delegated / scored | 227/452 (50.22%) |
| Request scope | 452 · batch requests |
| Settings (452) | backend=qwen4-max, delegation=responses, input_audio=pcm, mode={'type': 'duplex'}, output_audio=pcm, reasoning_effort=default, session_model=qwen-audio-4.0-realtime-preview, voice=yunshu |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Equal weights for overall APR and ARS. |
| judge_model | qwen3.8-flash |
| asr | No external ASR |
| temperature | 0 |
| top_p | 1 |
| enable_thinking | False |
| seed | 42 |
| max_tokens | 8192 |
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
| Overall | APR | 0–100 | 38.05309734513274 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 19

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | ARS | 0–100 | 59.21017343030617 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 20

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Inference Memory | APR | 0–100 | 36.36363636363636 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 21

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Inference Memory | ARS | 0–100 | 44.79377104377105 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 22

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Instruction Retention | APR | 0–100 | 42.5 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 23

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Instruction Retention | ARS | 0–100 | 63.93584656084656 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 24

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Self-Coherence | APR | 0–100 | 38.55421686746988 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 25

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Self-Coherence | ARS | 0–100 | 55.4317168775 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 26

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Voice Editing | APR | 0–100 | 35.04273504273505 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 27

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Voice Editing | ARS | 0–100 | 73.30843183407286 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 28

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Audio Cue Inference Memory | APR | 0–100 | 16.66666666666667 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 29

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Audio Cue Inference Memory | ARS | 0–100 | 21.03174603174603 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 30

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Complete History | APR | 0–100 | 38.13747228381375 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 31

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Complete History | ARS | 0–100 | 59.26755001588705 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
