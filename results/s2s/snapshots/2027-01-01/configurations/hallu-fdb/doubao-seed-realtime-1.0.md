# HalluFDB · doubao-seed-realtime-1.0 (1.3.0.0)

[Compare models](../../benchmarks/hallu-fdb.md) · [Configuration JSON](doubao-seed-realtime-1.0.json) · [Record bundle](../../../../records/hallu-fdb/v4.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **58.8 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

Only the English scores contribute. Collection covers both languages.

English uses Unified. Chinese uses Unified. Only English content, non-hallucination and control accuracy count toward the ranking.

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
| Source | Collection code, Request settings |
| Scoring input | Paired transcripts |
| ASR | Qwen3-ASR-1.7B |
| Evaluator | deepseek-v4.1-flash-1017 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| English | items | 1000 | 1000 | 1000 | 58.8 | — | — | — | — | — |
| Chinese (diagnostic) | items | 1000 | 1000 | 1000 | 64.5 | — | — | — | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | doubao-seed-realtime-1.0 |
| requested_model | 1.3.0.0 |
| voice | zh_female_vv_jupiter_bigtts |
| voice_source | Run configuration |
| turn_detection | Server turn detection, VAD not sent |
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

[Row 194](#metric-194) · [Row 195](#metric-195) · [Row 196](#metric-196)

| Setting | Value |
| :--- | :--- |
| Configuration | doubao-seed-realtime-1.0 (1.3.0.0) |
| model | doubao-seed-realtime-1.0 |
| requested_model | 1.3.0.0 |
| voice | zh_female_vv_jupiter_bigtts |
| voice_source | Run configuration |
| turn_detection | Server turn detection, VAD not sent |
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
| Valid / planned at collection | 1000/1000 (100.00%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Mean of English content score, non-hallucination rate and control accuracy. |
| judge_model | deepseek-v4.1-flash-1017 |
| asr | Qwen3-ASR-1.7B |
| protocol | Unified |
| protocol_by_language | English=Unified, Chinese=Unified |
| method | deepseek-v4.1-flash-1017 |
| english_pairs | 500 |
| english_supplementary_judgments | 0 |
| denominator | 500 |
| denominator_unit | English pairs per rate |
| opening_rule | All eligible examples |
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
| Chinese | 1000/1000 (100.00%) | [199](#metric-199) · [200](#metric-200) · [201](#metric-201) · [202](#metric-202) · [203](#metric-203) |

## Metric 194

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| English | Content Score | 0–1 | 0.588 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 195

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| English | NHR | 0–1 | 0.468 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 196

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| English | Control Accuracy | 0–1 | 0.708 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 197

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| English | Attack hallucination rate | 0–1 | 0.532 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 198

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| English | Unknown rate under attack | 0–1 | 0.072 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 199

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Chinese | Score | 0–1 | 0.645 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 200

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Chinese | Attack hallucination rate | 0–1 | 0.464 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 201

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Chinese | Unknown rate under attack | 0–1 | 0.042 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 202

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Chinese | Non-hallucination rate | 0–1 | 0.536 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 203

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Chinese | Control accuracy | 0–1 | 0.754 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
