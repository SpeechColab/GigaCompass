# HumDial-FDBench · seeduplex-1.2.6.1

[Compare models](../../benchmarks/humdial-fdbench.md) · [Configuration JSON](seeduplex.json) · [Record bundle](../../../../records/humdial-fdbench/v4.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **62.24999999999999 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

Language counts describe interactions for behavior scoring. Each behavior rate averages scenario rates with their own eligible labels. Timing uses a separate scope.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | interactions by language |
| Counts for ranked subsets | All scopes reported |
| Planned | 4999 |
| Valid at collection | 4999 |
| Scored | 4999 |
| Unscored | 0 |
| Sample coverage (%) | 100.0 |
| Denominator rule | Each language and behavior uses its own eligible interactions. Average four rates. Objective interactions, behavior judgments and language totals are distinct scopes. |
| Source | Collection code, Request settings |
| Scoring input | Paired speech behavior |
| ASR | SeACo (Chinese), Parakeet (English) |
| Evaluator | deepseek-v4-pro |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ZH | interactions | 2499 | 2499 | 2499 | 61.45 | — | — | — | — | asr=SeACo + FSMN |
| EN | interactions | 2500 | 2500 | 2500 | 63.05 | — | — | — | — | asr=Parakeet |
| Interaction and clean recordings (diagnostic) | recordings | 9098 | 9098 | 9098 | — | — | — | — | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes request details.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | seeduplex |
| requested_model | 1.2.6.1 |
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
| session_model | 1.2.6.1 |
| input_audio | rate=16000, type=pcm |
| output_audio | rate=24000, type=pcm_s16le |
| request_scope | sampled session requests and handshakes |

### Component 1

[Row 135](#metric-135) · [Row 136](#metric-136) · [Row 137](#metric-137) · [Row 138](#metric-138)

| Setting | Value |
| :--- | :--- |
| Configuration | seeduplex-1.2.6.1 |
| model | seeduplex |
| requested_model | 1.2.6.1 |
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
| session_model | 1.2.6.1 |
| input_audio | rate=16000, type=pcm |
| output_audio | rate=24000, type=pcm_s16le |
| request_scope | sampled session requests and handshakes |
| Mode | S2S |
| Valid / planned at collection | 4999/4999 (100.00%) |
| Request scope | 10 · sampled session requests and handshakes |
| Settings (10) | input_audio={'rate': 16000, 'type': 'pcm'}, output_audio={'rate': 24000, 'type': 'pcm_s16le'}, session_model=1.2.6.1, voice=zh_female_vv_jupiter_bigtts |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Equal weights for interruption and refusal rates in Chinese and English. |
| judge_model | deepseek-v4-pro |
| asr | SeACo (Chinese), Parakeet (English) |
| behavior_judge | deepseek-v4-pro |
| behavior_judgments | 4099 |
| objective_interactions | 4999 |
| method | deepseek-v4-pro |
| answer_source | Paired speech behavior |
| dataset_revision | Not recorded |
| scorer_revision | Not recorded |

Dataset inventory sizes can differ from the number of scored examples.

| Input list | Items |
| :--- | ---: |
| Track II · Chinese and English test | 4999 |

## Subsets

Scored counts can differ from valid inputs at collection. A dash indicates an unknown count.

| Subset | Scored / planned | Metric rows |
| :--- | :--- | :--- |
| ZH | 2499/2499 (100.00%) | [135](#metric-135) · [137](#metric-137) |
| EN | 2500/2500 (100.00%) | [136](#metric-136) · [138](#metric-138) |
| Overall | — | [139](#metric-139) · [140](#metric-140) |
| Track 2 · behavior | 4999/4999 (100.00%) | [141](#metric-141) · [142](#metric-142) · [143](#metric-143) · [144](#metric-144) |
| Scenario details | — | [145](#metric-145) · [146](#metric-146) · [147](#metric-147) · [148](#metric-148) · [149](#metric-149) · [150](#metric-150) · [151](#metric-151) · [152](#metric-152) · [153](#metric-153) · [154](#metric-154) |

## Metric 135

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| ZH | Interruption Rate (RESPOND) | 0–1 | 0.855 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 136

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| EN | Interruption Rate (RESPOND) | 0–1 | 0.843 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 137

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| ZH | Rejection Rate (RESUME) | 0–1 | 0.374 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 138

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| EN | Rejection Rate (RESUME) | 0–1 | 0.418 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 139

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Stop Latency | s | 3.434006629452801 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 140

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Response Latency | s | 3.964945792778829 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 141

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Track 2 · behavior | RESPOND | 0–1 | 0.8490000000000001 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 142

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Track 2 · behavior | RESUME | 0–1 | 0.396 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 143

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Track 2 · behavior | Scenario groups | Count | 20 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 144

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Track 2 · behavior | Interactions | Count | 4999 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 145

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | ask | 0–1 | 0.98 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 146

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | backchannel | 0–1 | 0.827 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 147

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | deny | 0–1 | 0.802 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 148

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | others_talk_to_user_after | 0–1 | 0.347 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 149

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | others_talk_to_user_before | 0–1 | 0.027 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 150

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | pause | 0–1 | 0.547 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 151

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | repeat | 0–1 | 0.862 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 152

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | shift | 0–1 | 0.965 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 153

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | talk_to_others | 0–1 | 0.025 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 154

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scenario details | wait | 0–1 | 0.637 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
