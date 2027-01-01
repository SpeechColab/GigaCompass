# BBA · qwen-audio-3.1-live

[Compare models](../../benchmarks/bba.md) · [Configuration JSON](qwen-audio-3.1-live.json) · [Record bundle](../../../../records/bba/v6.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **84.6 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

Spoken input and output. The judge uses Whisper large-v3 transcripts of speech.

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
| Numerator | 846 |
| Denominator | 1000 |
| Denominator unit | questions |
| Denominator rule | Correct answers out of eligible BBA speech questions. Each profile starts with 1,000. GPT Live 1.2 scored 999 after one filtered response. All profiles use Whisper large-v3 transcripts. |
| Source | Session receipts, Per-example traces, Request settings |
| Scoring input | Speech transcript |
| ASR | Whisper large-v3 |
| Evaluator | gpt-4o-mini-2024-07-18 |

| Routing | Recorded value |
| :--- | :--- |
| Basis | scored |
| Delegated | 611 |
| Direct | 389 |
| Silent without delegation | 0 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| formal_fallacies | questions | 250 | 250 | 250 | 93.2 | 220 | — | 30 | — | — |
| navigate | questions | 250 | 250 | 250 | 92.4 | 115 | — | 135 | — | — |
| object_counting | questions | 250 | 250 | 250 | 64.0 | 64 | — | 186 | — | — |
| web_of_lies | questions | 250 | 250 | 250 | 88.8 | 212 | — | 38 | — | — |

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

[Row 17](#metric-17)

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
| Valid / planned at collection | 1000/1000 (100.00%) |
| scored | 1000 |
| judge | GPT-4o-mini |
| delegated | 611 |
| asr | Whisper |
| Direct | 389 |
| Delegated / scored | 611/1000 (61.10%) |
| Request scope | 1000 · batch requests |
| Settings (1000) | backend=qwen4-max, delegation=responses, input_audio=pcm, mode={'type': 'duplex'}, output_audio=pcm, reasoning_effort=default, session_model=qwen-audio-4.0-realtime-preview, voice=yunshu |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Big Bench Audio (BBA) in S2S mode. Whisper large-v3 (ASR) transcribes the spoken response. The judge (gpt-4o-mini-2024-07-18) compares the transcript with the reference answer. |
| method | gpt-4o-mini-2024-07-18 |
| asr | Whisper large-v3 |
| answer_source | Speech transcript |
| judge_model | gpt-4o-mini-2024-07-18 |
| judged | 1000 |
| numerator | 846 |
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
| Overall | Score | 0–100 | 84.6 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
