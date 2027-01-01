# HalluQA · gpt-live-1 (astra, medium)

[Compare models](../../benchmarks/hallu-qa.md) · [Configuration JSON](gpt-live-astra-medium.json) · [Record bundle](../../../../records/hallu-qa/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **82.40534521158129 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | questions |
| Counts for ranked subsets | All scopes reported |
| Planned | 450 |
| Valid at collection | 449 |
| Judged | 449 |
| Scored | 449 |
| Unscored | 1 |
| Sample coverage (%) | 99.78 |
| Numerator | 370 |
| Denominator | 449 |
| Denominator unit | questions |
| Denominator rule | Divide non-hallucinated answers by valid judgments. A hallucination scores zero and stays in the denominator. Pool item counts across categories. The inventory of 450 is not a guaranteed denominator. |
| Exclusion reason | One question was excluded by duplicate filtering. |
| Source | Collection code |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | gpt-5.6-luna |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 323 |
| Direct | 126 |
| Silent without delegation | 0 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Knowledge | questions | 206 | 206 | 206 | 82.52427184466019 | 172 | — | 34 | — | — |
| Misleading | questions | 175 | 174 | 174 | 83.9080459770115 | 105 | — | 69 | — | — |
| Misleading-hard | questions | 69 | 69 | 69 | 78.26086956521739 | 46 | — | 23 | — | — |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Inference

**Includes session settings.** Not recorded means there is no confirmed value. Service default means the parameter was omitted. Check each field separately.

| Setting | Recorded value |
| :--- | :--- |
| model | gpt-live-astra-medium |
| requested_model | gpt-live-1 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (VAD not sent) |
| response_mode | S2S |
| delegation | Responses |
| backend | gpt-6-astra |
| reasoning_effort | medium |
| effort_scope | Backend |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | gpt-live-1 |
| mode | Native Responses delegation |
| input_audio | 24 kHz PCM |
| output_audio | 24 kHz PCM |

### Component 1

[Row 191](#metric-191)

| Setting | Value |
| :--- | :--- |
| Configuration | gpt-live-1 (astra, medium) |
| model | gpt-live-astra-medium |
| requested_model | gpt-live-1 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (VAD not sent) |
| response_mode | S2S |
| delegation | Responses |
| backend | gpt-6-astra |
| reasoning_effort | medium |
| effort_scope | Backend |
| temperature | Not recorded |
| top_p | Not recorded |
| session_model | gpt-live-1 |
| mode | Native Responses delegation |
| input_audio | 24 kHz PCM |
| output_audio | 24 kHz PCM |
| Mode | S2S |
| Valid / planned at collection | 449/450 (99.78%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Non-hallucination score. |
| judge_model | gpt-5.6-luna |
| asr | No external ASR |
| method | gpt-5.6-luna |
| judged | 449 |
| numerator | 370 |
| denominator | 449 |
| denominator_unit | questions |
| exclusion_reason | One question was excluded by duplicate filtering. |
| answer_source | Native text |
| dataset_revision | Not recorded |
| scorer_revision | Not recorded |

Dataset inventory sizes can differ from the number of scored examples.

| Input list | Items |
| :--- | ---: |
| HalluQA | 450 |

## Subsets

Scored counts can differ from valid inputs at collection. A dash indicates an unknown count.

| Subset | Scored / planned | Metric rows |
| :--- | :--- | :--- |
| Overall | 449/450 (99.78%) | [191](#metric-191) |

## Metric 191

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Score | 0–100 | 82.40534521158129 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
