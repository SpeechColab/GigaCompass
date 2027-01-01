# HalluFDB · gpt-realtime-2 (high)

[Compare models](../../benchmarks/hallu-fdb.md) · [Configuration JSON](gpt-realtime-2.json) · [Record bundle](../../../../records/hallu-fdb/v4.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **68.03607214428857 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

English uses Unified. Chinese uses Unified. Only English content, non-hallucination and control accuracy count toward the ranking.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | recordings |
| Counts for ranked subsets | All scopes reported |
| Planned | 1000 |
| Valid at collection | 999 |
| Scored | 998 |
| Unscored | 2 |
| Sample coverage (%) | 99.8 |
| Denominator | 499 |
| Denominator unit | English pairs per rate |
| Denominator rule | Only complete English attack and control pairs count. Compute content, non-hallucination and control accuracy over these pairs, then average. Chinese is diagnostic. |
| Exclusion reason | Two English recording slots are outside complete pairs. |
| Source | Run settings and protocol, Scoring reports |
| Scoring input | Paired transcripts |
| ASR | Qwen3-ASR-1.7B |
| Evaluator | deepseek-v4.1-flash-1017 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| English | items | 1000 | 999 | 998 | 68.03607214428857 | — | — | — | — | — |
| Chinese (diagnostic) | items | 1000 | 1000 | 1000 | 65.5 | — | — | — | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes request details.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | gpt-realtime-2 |
| requested_model | gpt-realtime-2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | server_vad · 500 ms |
| response_mode | S2S |
| delegation | False |
| backend | Not applicable |
| reasoning_effort | high |
| effort_scope | Model |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | gpt-realtime-2 |
| mode | create_response=True, interrupt_response=True, prefix_padding_ms=300, silence_duration_ms=500, threshold=0.5, type=server_vad |
| input_audio | rate=24000, type=audio/pcm |
| output_audio | rate=24000, type=audio/pcm |
| request_scope | sampled session requests and handshakes |

### Component 1

[Row 194](#metric-194) · [Row 195](#metric-195) · [Row 196](#metric-196)

| Setting | Value |
| :--- | :--- |
| Configuration | gpt-realtime-2 (high) |
| model | gpt-realtime-2 |
| requested_model | gpt-realtime-2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | server_vad · 500 ms |
| response_mode | S2S |
| delegation | False |
| backend | Not recorded |
| reasoning_effort | high |
| effort_scope | Model |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | gpt-realtime-2 |
| mode | create_response=True, interrupt_response=True, prefix_padding_ms=300, silence_duration_ms=500, threshold=0.5, type=server_vad |
| input_audio | rate=24000, type=audio/pcm |
| output_audio | rate=24000, type=audio/pcm |
| request_scope | sampled session requests and handshakes |
| Mode | S2S |
| Valid / planned at collection | 999/1000 (99.90%) |
| Request scope | 10 · sampled session requests and handshakes |
| Settings (10) | input_audio={'rate': 24000, 'type': 'audio/pcm'}, mode={'create_response': True, 'interrupt_response': True, 'prefix_padding_ms': 300, 'silence_duration_ms': 500, 'threshold': 0.5, 'type': 'server_vad'}, output_audio={'rate': 24000, 'type': 'audio/pcm'}, reasoning_effort=high, session_model=gpt-realtime-2, voice=marin |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Mean of English content score, non-hallucination rate and control accuracy. |
| judge_model | deepseek-v4.1-flash-1017 |
| asr | Qwen3-ASR-1.7B |
| protocol | Unified |
| protocol_by_language | English=Unified, Chinese=Unified |
| method | deepseek-v4.1-flash-1017 |
| english_pairs | 499 |
| english_supplementary_judgments | 0 |
| denominator | 499 |
| denominator_unit | English pairs per rate |
| opening_rule | All eligible examples |
| exclusion_reason | Two English recording slots are outside complete pairs. |
| answer_source | Paired transcripts |
| dataset_revision | Not recorded |
| scorer_revision | Not recorded |

Dataset inventory sizes can differ from the number of scored examples.

| Input list | Items |
| :--- | ---: |
| EN / ZH · attack / control | 2000 |

## Subsets

Scored counts can differ from valid inputs at collection. A dash indicates an unknown count.

| Subset | Scored / planned | Metric rows |
| :--- | :--- | :--- |
| English | 998/1000 (99.80%) | [194](#metric-194) · [195](#metric-195) · [196](#metric-196) · [197](#metric-197) · [198](#metric-198) |
| Chinese | 1000/1000 (100.00%) | [199](#metric-199) · [200](#metric-200) · [201](#metric-201) · [202](#metric-202) · [203](#metric-203) |

## Metric 194

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| English | Content Score | 0–1 | 0.6803607214428857 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 195

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| English | NHR | 0–1 | 0.6993987975951903 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 196

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| English | Control Accuracy | 0–1 | 0.6613226452905812 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 197

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| English | Attack hallucination rate | 0–1 | 0.3006012024048096 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 198

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| English | Unknown rate under attack | 0–1 | 0.1362725450901804 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 199

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Chinese | Score | 0–1 | 0.655 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 200

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Chinese | Attack hallucination rate | 0–1 | 0.316 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 201

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Chinese | Unknown rate under attack | 0–1 | 0.172 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 202

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Chinese | Non-hallucination rate | 0–1 | 0.6839999999999999 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 203

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Chinese | Control accuracy | 0–1 | 0.626 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
