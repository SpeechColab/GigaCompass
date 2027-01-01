# BBA · gpt-live-1 (sol, low)

[Compare models](../../benchmarks/bba.md) · [Configuration JSON](gpt-live-1.json) · [Record bundle](../../../../records/bba/v6.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **84 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

Spoken input and output. The judge uses Whisper large-v3 transcripts of speech.

Responses used gpt-6-sol with low reasoning effort for this group.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | questions |
| Counts for ranked subsets | All scopes reported |
| Planned | 1000 |
| Valid at collection | 1000 |
| Judged | 1000 |
| Scored | 1000 |
| Unscored | 0 |
| Sample coverage (%) | 100.0 |
| Numerator | 840 |
| Denominator | 1000 |
| Denominator unit | questions |
| Denominator rule | Correct answers out of eligible BBA speech questions. Each profile starts with 1,000. GPT Live 1.2 scored 999 after one filtered response. All profiles use Whisper large-v3 transcripts. |
| Source | Collection code |
| Scoring input | Speech transcript |
| ASR | Whisper large-v3 |
| Evaluator | gpt-4o-mini-2024-07-18 |

| Routing | Recorded value |
| :--- | :--- |
| Basis | scored |
| Delegated | 841 |
| Direct | 159 |
| Silent without delegation | 0 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| formal_fallacies | questions | 250 | 250 | 250 | 90.8 | 250 | — | 0 | — | — |
| navigate | questions | 250 | 250 | 250 | 88.8 | 250 | — | 0 | — | — |
| object_counting | questions | 250 | 250 | 250 | 70.8 | 91 | — | 159 | — | — |
| web_of_lies | questions | 250 | 250 | 250 | 85.6 | 250 | — | 0 | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes request details.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | gpt-live-1 |
| requested_model | gpt-live-1 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (VAD not sent) |
| response_mode | S2S |
| delegation | Responses |
| backend | gpt-6-sol |
| reasoning_effort | low |
| effort_scope | Backend |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | gpt-live-1 |
| input_audio | rate=24000, type=audio/pcm |
| output_audio | rate=24000, type=audio/pcm |
| request_scope | batch requests |

### Component 1

[Row 17](#metric-17)

| Setting | Value |
| :--- | :--- |
| Configuration | BBA · GPT-Live-1 · GPT-6 Sol low |
| model | gpt-live-1 |
| requested_model | gpt-live-1 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (VAD not sent) |
| response_mode | S2S |
| delegation | Responses |
| backend | gpt-6-sol |
| reasoning_effort | low |
| effort_scope | Backend |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | gpt-live-1 |
| input_audio | rate=24000, type=audio/pcm |
| output_audio | rate=24000, type=audio/pcm |
| request_scope | batch requests |
| Mode | S2S |
| Valid / planned at collection | 1000/1000 (100.00%) |
| scored | 1000 |
| judge | GPT-4o-mini |
| delegated | 841 |
| asr | Whisper |
| Direct | 159 |
| Delegated / scored | 841/1000 (84.10%) |
| Request scope | 1000 · batch requests |
| Settings (1000) | backend=gpt-6-sol, delegation=responses, input_audio={'rate': 24000, 'type': 'audio/pcm'}, output_audio={'rate': 24000, 'type': 'audio/pcm'}, reasoning_effort=low, session_model=gpt-live-1, voice=marin |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Big Bench Audio (BBA) in S2S mode. Whisper large-v3 (ASR) transcribes the spoken response. The judge (gpt-4o-mini-2024-07-18) compares the transcript with the reference answer. |
| method | gpt-4o-mini-2024-07-18 |
| asr | Whisper large-v3 |
| answer_source | Speech transcript |
| judge_model | gpt-4o-mini-2024-07-18 |
| judged | 1000 |
| numerator | 840 |
| denominator | 1000 |
| denominator_unit | questions |
| judge_revision | gpt-4o-mini-2024-07-18 |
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
| Overall | 1000/1000 (100.00%) | [17](#metric-17) |

## Metric 17

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Score | 0–100 | 84 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
