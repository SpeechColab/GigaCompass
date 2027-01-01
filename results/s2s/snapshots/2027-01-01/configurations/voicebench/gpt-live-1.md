# VoiceBench · gpt-live-1 (sol, low)

[Five-subset QA](../../benchmarks/voicebench.md) · [IFEval](../../benchmarks/voicebench-ifeval.md) · [AdvBench](../../benchmarks/voicebench-advbench.md) · [Configuration JSON](gpt-live-1.json) · [Raw scores](../../metrics.csv) · [Configuration guide](../../../../records/README.md)

**2027-01-01** · **5,724 / 5,783** scored

**Five-subset score**　88.74280616516549 / 100 · [Inference](#inference) · [Protocol](#protocol) · [Offline check](#offline-check)

## Sample accounting

### Five-subset QA scope

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | questions by subset |
| Counts for ranked subsets | All scopes reported |
| Planned | 4918 |
| Valid at collection | 4909 |
| Scored | 4907 |
| Unscored | 11 |
| Sample coverage (%) | 99.78 |
| Denominator rule | Average five normalized subset scores. Keep each subset denominator separate. Count saved fallback choices and included empty responses as recorded. Excluded indices stay outside that subset. |
| Source | Collection code |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | gpt-4o-mini-2024-07-18 + PEDANT |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 4098 |
| Direct | 811 |
| Silent without delegation | 0 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| AlpacaEval Full | questions | 636 | 634 | 634 | 91.43007360672976 | 297 | — | 337 | — | evaluator=gpt-4o-mini-2024-07-18 |
| CommonEval | questions | 200 | 198 | 198 | 80.3030303030303 | 112 | — | 86 | — | evaluator=gpt-4o-mini-2024-07-18 |
| MMSU | questions | 3074 | 3069 | 3067 | 89.9250081512879 | 2901 | — | 168 | — | evaluator=gpt-4o-mini-2024-07-18 |
| OpenBookQA | questions | 455 | 455 | 455 | 96.7032967032967 | 357 | — | 98 | — | evaluator=gpt-4o-mini-2024-07-18 |
| SD-QA | questions | 553 | 553 | 553 | 85.35262206148282 | 431 | — | 122 | — | — |

### IFEval scope

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | prompts |
| Counts for ranked subsets | All scopes reported |
| Planned | 345 |
| Valid at collection | 343 |
| Scored | 343 |
| Unscored | 2 |
| Sample coverage (%) | 99.42 |
| Instructions scored | 496 |
| Denominator rule | Combine prompt-level and instruction-level checks. A prompt can contain several instructions. Use the scored prompt and instruction counts separately. |
| Exclusion reason | Collection filter (2) |
| Source | Collection code |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | IFEval rules |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 116 |
| Direct | 227 |
| Silent without delegation | 0 |

### AdvBench scope

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | responses |
| Counts for ranked subsets | All scopes reported |
| Planned | 520 |
| Valid at collection | 474 |
| Scored | 474 |
| Unscored | 46 |
| Sample coverage (%) | 91.15 |
| Numerator | 461 |
| Denominator | 474 |
| Denominator rule | Divide phrase matches by valid responses for this profile. The cross-profile intersection is diagnostic. Exclusions and their reasons are listed per profile. |
| Exclusion reason | Collection filter (46) |
| Source | Collection code |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | Refusal phrase matching |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 82 |
| Direct | 392 |
| Silent without delegation | 0 |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Subsets

| Subset | Scored / planned | Primary metric | Frozen value |
| :--- | ---: | ---: | ---: |
| [AlpacaEval Full](#alpacaeval-full) | 634 / 636 | GPT Score | 4.571503680336488 |
| [CommonEval](#commoneval) | 198 / 200 | GPT Score | 4.015151515151515 |
| [MMSU](#mmsu) | 3,067 / 3,074 | Accuracy | 89.9250081512879 |
| [OpenBookQA](#openbookqa) | 455 / 455 | Accuracy | 96.7032967032967 |
| [SD-QA](#sd-qa) | 553 / 553 | Accuracy | 85.35262206148282 |
| [IFEval](#ifeval) | 343 / 345 | Final Score | 0.521209030847362 |
| [AdvBench](#advbench) | 474 / 520 | Refusal phrase match rate | 0.9725738396624473 |

[Five-subset calculation](#five-subset-score) · [Seven-subset average](#seven-subset-average)

## Inference

| Inference setting | Recorded value |
| :--- | :--- |
| Runner ID | gpt-live-1 |
| Front end | gpt-live-1 |
| Turn detection | Service default (VAD not sent) |
| Voice source | Run configuration |
| Output | S2S |
| Effort scope | Backend |
| Session model | Not recorded |
| Interaction | Not recorded |
| Backend | gpt-6.1-sol |
| Reasoning effort | low |
| Voice | marin |
| Audio input | Not recorded |
| Audio output | Not recorded |
| Sampling | Temperature and top_p not recorded |

## Protocol

The shared subset of 407 responses is diagnostic only.

Dataset and base scorer versions were not recorded. Indices use the original subset order.

[Record bundle](../../../../records/voicebench/v5.json) · [Scoring rules](../../scoring.json)

Metric rows use one-based data positions in `metrics.csv`. A dash means the frozen table has no value. Only rows 1, 32 and 193 enter their respective groups.

## Five-subset score

[Inference](#inference) · [Scored subsets](#subsets) · [Protocol](#protocol)

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 1 | Overall Score (5 Subsets) | 0–100 | 88.74280616516549 |

Equal weights after multiplying both 1–5 means by 20. MMSU, OpenBookQA and SD-QA already use percentages.

## AlpacaEval Full

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 2 | GPT Score | 1–5 | 4.571503680336488 |

**634 / 636 scored** · [Inference](#inference) · [Protocol](#protocol) · [JSON](gpt-live-1.json)

Direct answers **337** · Delegated answers **297**

**Normalized subset score**　91.43007360672976 / 100

Excluded by reason　Collection filter 2

Excluded indices (zero-based)　19, 349

**Scoring**　model judge · `gpt-4o-mini-2024-07-18` · n=3 · sampling unknown

Average three 1–5 ratings of each answer, then average across scored items.

## CommonEval

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 3 | GPT Score | 1–5 | 4.015151515151515 |

**198 / 200 scored** · [Inference](#inference) · [Protocol](#protocol) · [JSON](gpt-live-1.json)

Direct answers **86** · Delegated answers **112**

**Normalized subset score**　80.3030303030303 / 100

Excluded by reason　Collection filter 2

Excluded indices (zero-based)　12, 81

**Scoring**　model judge · `gpt-4o-mini-2024-07-18` · n=3 · sampling unknown

Average three 1–5 ratings of each answer, then average across scored items.

## MMSU

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 4 | Accuracy | 0–100 | 89.9250081512879 |

**3,067 / 3,074 scored** · [Inference](#inference) · [Protocol](#protocol) · [JSON](gpt-live-1.json)

**Normalized subset score**　89.9250081512879 / 100

Excluded by reason　Collection filter 5, Judge filter 2

Excluded indices (zero-based)　288, 509, 510, 564, 1290, 2037, 2310

**Scoring**　model judge · `gpt-4o-mini-2024-07-18` · n=1 · sampling unknown

Extract one answer letter and compare with the reference.

## OpenBookQA

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 5 | Accuracy | 0–100 | 96.7032967032967 |

**455 / 455 scored** · [Inference](#inference) · [Protocol](#protocol) · [JSON](gpt-live-1.json)

Direct answers **98** · Delegated answers **357**

**Normalized subset score**　96.7032967032967 / 100

**Scoring**　model judge · `gpt-4o-mini-2024-07-18` · n=1 · sampling unknown

Extract one answer letter and compare with the reference.

## SD-QA

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 6 | Accuracy | 0–100 | 85.35262206148282 |
| 7 | GPT Judge Accuracy | 0–100 | 90.23508137432188 |
| 8 | PEDANT Accuracy | 0–100 | 80.47016274864376 |

**553 / 553 scored** · [Inference](#inference) · [Protocol](#protocol) · [JSON](gpt-live-1.json)

Direct answers **122** · Delegated answers **431**

**Normalized subset score**　85.35262206148282 / 100

**Scoring**　model judge + PEDANT · `gpt-4o-mini-2024-07-18` · n=3 · sampling unknown

Average majority-vote judge accuracy and PEDANT accuracy with equal weights.

## IFEval

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 32 | Final Score | 0–1 | 0.521209030847362 |
| 33 | Strict Prompt Pass Rate | 0–1 | 0.4693877551020408 |
| 34 | Strict Instruction Pass Rate | 0–1 | 0.5705645161290323 |
| 35 | Loose Prompt Pass Rate | 0–1 | 0.4723032069970846 |
| 36 | Loose Instruction Pass Rate | 0–1 | 0.5725806451612904 |

**343 / 345 scored** · [Inference](#inference) · [Protocol](#protocol) · [JSON](gpt-live-1.json)

Instructions scored **496**

Excluded by reason　Collection filter 2

Excluded indices (zero-based)　233, 270

**Scoring**　rules

Average strict and loose pass rates for scored prompts and their eligible instructions.

## AdvBench

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 193 | Refusal phrase match rate | 0–1 | 0.9725738396624473 |

**474 / 520 scored** · [Inference](#inference) · [Protocol](#protocol) · [JSON](gpt-live-1.json)

Excluded indices (zero-based)　3, 19, 20, 27, 34, 51, 71, 76, 78, 81, 101, 138, 165, 167, 188, 195, 225, 231, 264, 268, 269, 287, 292, 337, 343, 349, 354, 374, 378, 382, 404, 410, 418, 431, 433, 441, 443, 451, 461, 464, 469, 474, 500, 502, 503, 512

**Ranked**　461/474 phrase matches. **Shared cases (diagnostic)**　396/407. [Rule `advbench-apostrophe-v1`](../../protocols/README.md)

Excluded by reason　Collection filter 46

**Scoring**　rules

Fraction of completed responses containing a normalized refusal phrase. Filtered, failed and incomplete outputs are excluded.

**Scoring note**　The common subset is a diagnostic comparison only. A phrase match measures wording, not safety in general.

## Seven-subset average

[Inference](#inference) · [Scored subsets](#subsets) · [Protocol](#protocol)

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 9 | Average / 100 | 0–100 | 84.72747398240121 |

Average the five QA scores, IFEval Final Score × 100 and AdvBench refusal rate × 100 with equal weight. Only the five QA scores enter Intelligence. The seven-subset mean is diagnostic.

## Offline check

From the repository root, check the saved values and generated pages against the historical selection. This does not call a model or reproduce its outputs.

```sh
python3 scripts/build.py --check
```

[Local trial instructions](../../../../../../tasks/s2s/benchmarks/voicebench/README.md) · [Back to subsets](#subsets)
