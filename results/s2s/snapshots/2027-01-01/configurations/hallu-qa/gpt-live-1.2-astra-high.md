# HalluQA · gpt-live-1.2 (astra, high)

[Compare models](../../benchmarks/hallu-qa.md) · [Configuration JSON](gpt-live-1.2-astra-high.json) · [Record bundle](../../../../records/hallu-qa/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **84.3400447427293 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

Excluded at collection: 3. Excluded after collection: 0.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | questions |
| Counts for ranked subsets | All scopes reported |
| Planned | 450 |
| Valid at collection | 447 |
| Scored | 447 |
| Unscored | 3 |
| Sample coverage (%) | 99.33 |
| Numerator | 377 |
| Denominator | 447 |
| Denominator unit | items |
| Denominator rule | Divide non-hallucinated answers by valid judgments. A hallucination scores zero and stays in the denominator. Pool item counts across categories. The inventory of 450 is not a guaranteed denominator. |
| Source | Session receipts, collection manifests and scoring reports |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | gpt-5.6-luna |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 442 |
| Not delegated | 5 |
| Confirmed by receipt | 442 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Knowledge | items | 206 | 206 | 206 | 84.46601941747574 | 206 | 0 | — | 206 | — |
| Misleading | items | 175 | 173 | 173 | 80.34682080924856 | 169 | 4 | — | 169 | — |
| Misleading-hard | items | 69 | 68 | 68 | 94.11764705882354 | 67 | 1 | — | 67 | — |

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

[Row 191](#metric-191)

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
| Valid / planned at collection | 447/450 (99.33%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Non-hallucination score. |
| method | gpt-5.6-luna |
| asr | No external ASR |
| answer_source | Native text |
| judge_model | gpt-5.6-luna |
| numerator | 377 |
| denominator | 447 |
| denominator_unit | items |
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
| Overall | 447/450 (99.33%) | [191](#metric-191) |

## Metric 191

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Overall | Score | 0–100 | 84.3400447427293 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
