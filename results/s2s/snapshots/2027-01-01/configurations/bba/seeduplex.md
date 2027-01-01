# BBA · seeduplex-1.2.6.1

[Compare models](../../benchmarks/bba.md) · [Configuration JSON](seeduplex.json) · [Record bundle](../../../../records/bba/v6.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **90.8 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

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
| Numerator | 908 |
| Denominator | 1000 |
| Denominator unit | questions |
| Denominator rule | Correct answers out of eligible BBA speech questions. Each profile starts with 1,000. GPT Live 1.2 scored 999 after one filtered response. All profiles use Whisper large-v3 transcripts. |
| Source | Collection code, Request settings |
| Scoring input | Speech transcript |
| ASR | Whisper large-v3 |
| Evaluator | gpt-4o-mini-2024-07-18 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| formal_fallacies | questions | 250 | 250 | 250 | 87.6 | — | — | — | — | — |
| navigate | questions | 250 | 250 | 250 | 92.8 | — | — | — | — | — |
| object_counting | questions | 250 | 250 | 250 | 96.4 | — | — | — | — | — |
| web_of_lies | questions | 250 | 250 | 250 | 86.4 | — | — | — | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes request details.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | seeduplex |
| requested_model | 1.2.6.1 |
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
| session_model | 1.2.6.1 |
| mode | Native front end |
| input_audio | rate=16000, type=pcm |
| output_audio | rate=24000, type=pcm_s16le |
| request_scope | Scored conversations |
| frame_ms | 20 |

### Component 1

[Row 17](#metric-17)

| Setting | Value |
| :--- | :--- |
| Configuration | seeduplex-1.2.6.1 |
| model | seeduplex |
| requested_model | 1.2.6.1 |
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
| session_model | 1.2.6.1 |
| mode | Native front end |
| input_audio | rate=16000, type=pcm |
| output_audio | rate=24000, type=pcm_s16le |
| request_scope | Scored conversations |
| frame_ms | 20 |
| Mode | S2S |
| Valid / planned at collection | 1000/1000 (100.00%) |
| scored | 1000 |
| judge | gpt-4o-mini-2024-07-18 |
| delegated | 0 |
| asr | Whisper |
| Direct | 1000 |
| Delegated / scored | 0/1000 (0.00%) |
| Request scope | 1000 · Scored conversations |
| Settings (1000) | session_model=1.2.6.1, voice=zh_female_vv_jupiter_bigtts, mode=Native front end, delegation=False, input_audio={'rate': 16000, 'type': 'pcm'}, output_audio={'rate': 24000, 'type': 'pcm_s16le'}, frame_ms=20 |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Big Bench Audio (BBA) in S2S mode. Whisper large-v3 (ASR) transcribes the spoken response. The judge (gpt-4o-mini-2024-07-18) compares the transcript with the reference answer. |
| method | gpt-4o-mini-2024-07-18 |
| asr | Whisper large-v3 |
| answer_source | Speech transcript |
| judge_model | gpt-4o-mini-2024-07-18 |
| judged | 1000 |
| numerator | 908 |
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
| Overall | Score | 0–100 | 90.8 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
