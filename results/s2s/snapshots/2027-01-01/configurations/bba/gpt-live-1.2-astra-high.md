# BBA · gpt-live-1.2 (astra, high)

[Compare models](../../benchmarks/bba.md) · [Configuration JSON](gpt-live-1.2-astra-high.json) · [Record bundle](../../../../records/bba/v6.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **88.88888888888889 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

888 correct among 999 eligible spoken responses. The filtered item is excluded.

Excluded at collection: 1. Excluded after collection: 0.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | questions |
| Counts for ranked subsets | All scopes reported |
| Planned | 1000 |
| Valid at collection | 999 |
| Judged | 999 |
| Scored | 999 |
| Unscored | 1 |
| Sample coverage (%) | 99.9 |
| Numerator | 888 |
| Denominator | 999 |
| Denominator unit | questions |
| Denominator rule | Correct answers out of eligible BBA speech questions. Each profile starts with 1,000. GPT Live 1.2 scored 999 after one filtered response. All profiles use Whisper large-v3 transcripts. |
| Source | Session receipts, collection manifests and scoring reports |
| Scoring input | Whisper transcripts of all 999 spoken answers |
| ASR | Whisper large-v3 |
| Evaluator | gpt-4o-mini-2024-07-18 |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 996 |
| Not delegated | 3 |
| Confirmed by receipt | 996 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Formal logic | items | 250 | 250 | 250 | 81.6 | 250 | 0 | — | 250 | — |
| Navigation | items | 250 | 250 | 250 | 81.6 | 250 | 0 | — | 250 | — |
| Object counting | items | 250 | 250 | 250 | 97.2 | 247 | 3 | — | 247 | — |
| Truth evaluation | items | 250 | 249 | 249 | 95.18072289156626 | 249 | 0 | — | 249 | — |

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

[Row 17](#metric-17)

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
| Valid / planned at collection | 999/1000 (99.90%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Big Bench Audio (BBA) in S2S mode. Whisper large-v3 (ASR) transcribes the spoken response. The judge (gpt-4o-mini-2024-07-18) compares the transcript with the reference answer. |
| method | gpt-4o-mini-2024-07-18 |
| asr | Whisper large-v3 |
| answer_source | Whisper transcripts of all 999 spoken answers |
| judge_model | gpt-4o-mini-2024-07-18 |
| judged | 999 |
| numerator | 888 |
| denominator | 999 |
| denominator_unit | questions |
| dataset_revision | Not recorded |
| scorer_revision | Not recorded |

Dataset inventory sizes can differ from the number of scored examples.

| Input list | Items |
| :--- | ---: |
| BigBenchAudio-AA | 1000 |

## Subsets

Scored counts can differ from valid inputs at collection. A dash indicates an unknown count.

| Subset | Scored / planned | Metric rows |
| :--- | :--- | :--- |
| Overall | 999/1000 (99.90%) | [17](#metric-17) |

## Metric 17

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Score | 0–100 | 88.88888888888889 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
