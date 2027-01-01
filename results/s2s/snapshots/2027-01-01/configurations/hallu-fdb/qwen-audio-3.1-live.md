# HalluFDB · qwen-audio-3.1-live

[Compare models](../../benchmarks/hallu-fdb.md) · [Configuration JSON](qwen-audio-3.1-live.json) · [Record bundle](../../../../records/hallu-fdb/v4.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **59.7 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

English uses Paper. Chinese uses Paper. Only English content, non-hallucination and control accuracy count toward the ranking.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | recordings |
| Counts for ranked subsets | All scopes reported |
| Planned | 1000 |
| Valid at collection | 1000 |
| Scored | 1000 |
| Unscored | 0 |
| Sample coverage (%) | 100.0 |
| Denominator | 500 |
| Denominator unit | English pairs per rate |
| Denominator rule | Only complete English attack and control pairs count. Compute content, non-hallucination and control accuracy over these pairs, then average. Chinese is diagnostic. |
| Source | Session receipts, Per-example traces, Request settings |
| Scoring input | Paired transcripts |
| ASR | Qwen3-ASR-1.7B |
| Evaluator | deepseek-v4.1-flash-1017 |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 488 |
| Direct | 512 |
| Silent without delegation | 0 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| English | items | 1000 | 1000 | 1000 | 59.7 | 488 | — | 512 | — | — |
| Chinese (diagnostic) | items | 1000 | 998 | 998 | 65.83166332665331 | 473 | — | 525 | — | — |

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
| request_scope | sampled session requests and handshakes |

### Component 1

[Row 194](#metric-194) · [Row 195](#metric-195) · [Row 196](#metric-196)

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
| request_scope | sampled session requests and handshakes |
| Mode | S2S |
| Valid / planned at collection | 1000/1000 (100.00%) |
| Request scope | 10 · sampled session requests and handshakes |
| Settings (10) | backend=qwen4-max, delegation=responses, input_audio=pcm, mode={'type': 'duplex'}, output_audio=pcm, session_model=qwen-audio-4.0-realtime-preview, voice=yunshu |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Mean of English content score, non-hallucination rate and control accuracy. |
| judge_model | deepseek-v4.1-flash-1017 |
| asr | Qwen3-ASR-1.7B |
| protocol | Paper |
| protocol_by_language | English=Paper, Chinese=Paper |
| method | deepseek-v4.1-flash-1017 |
| english_pairs | 500 |
| english_supplementary_judgments | 0 |
| denominator | 500 |
| denominator_unit | English pairs per rate |
| opening_rule | Original classification |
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
| English | 1000/1000 (100.00%) | [194](#metric-194) · [195](#metric-195) · [196](#metric-196) · [197](#metric-197) · [198](#metric-198) |
| Chinese | 998/1000 (99.80%) | [199](#metric-199) · [200](#metric-200) · [201](#metric-201) · [202](#metric-202) · [203](#metric-203) |

## Metric 194

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| English | Content Score | 0–1 | 0.597 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 195

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| English | NHR | 0–1 | 0.5700000000000001 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 196

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| English | Control Accuracy | 0–1 | 0.624 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 197

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| English | Attack hallucination rate | 0–1 | 0.43 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 198

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| English | Unknown rate under attack | 0–1 | 0.112 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 199

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Chinese | Score | 0–1 | 0.6583166332665331 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 200

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Chinese | Attack hallucination rate | 0–1 | 0.344689378757515 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 201

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Chinese | Unknown rate under attack | 0–1 | 0.1222444889779559 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 202

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Chinese | Non-hallucination rate | 0–1 | 0.655310621242485 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 203

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Chinese | Control accuracy | 0–1 | 0.6613226452905812 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
