# VoiceBench · gpt-live-1.2 (astra, high)

[Five-subset QA](../../benchmarks/voicebench.md) · [IFEval](../../benchmarks/voicebench-ifeval.md) · [AdvBench](../../benchmarks/voicebench-advbench.md) · [Configuration JSON](gpt-live-1.2-astra-high.json) · [Raw scores](../../metrics.csv) · [Configuration guide](../../../../records/README.md)

**2027-01-01** · **5,661 / 5,783** scored

**Five-subset score**　90.33046791060733 / 100 · [Inference](#inference) · [Protocol](#protocol) · [Offline check](#offline-check)

## Sample accounting

### Five-subset QA scope

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | questions by subset |
| Counts for ranked subsets | All scopes reported |
| Planned | 4918 |
| Valid at collection | 4907 |
| Scored | 4906 |
| Unscored | 12 |
| Sample coverage (%) | 99.76 |
| Denominator rule | Average five normalized subset scores. Keep each subset denominator separate. Count saved fallback choices and included empty responses as recorded. Excluded indices stay outside that subset. |
| Source | Session receipts, collection manifests and scoring reports |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | gpt-4o-mini-2024-07-18 + PEDANT |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 4837 |
| Not delegated | 70 |
| Confirmed by receipt | 4837 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| AlpacaEval Full | items | 636 | 632 | 632 | 92.13080168776371 | 618 | 14 | — | 618 | — |
| CommonEval | items | 200 | 197 | 197 | 83.85786802030456 | 189 | 8 | — | 189 | — |
| OpenBookQA | items | 455 | 455 | 455 | 96.7032967032967 | 441 | 14 | — | 441 | — |
| MMSU | items | 3074 | 3070 | 3069 | 91.52818507657217 | 3042 | 28 | — | 3042 | — |
| SD-QA | items | 553 | 553 | 553 | 87.43218806509945 | 547 | 6 | — | 547 | — |

### IFEval scope

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | prompts |
| Counts for ranked subsets | All scopes reported |
| Planned | 345 |
| Valid at collection | 338 |
| Scored | 338 |
| Unscored | 7 |
| Sample coverage (%) | 97.97 |
| Instructions scored | 489 |
| Denominator rule | Combine prompt-level and instruction-level checks. A prompt can contain several instructions. Use the scored prompt and instruction counts separately. |
| Exclusion reason | Content filter (7) |
| Source | Session receipts, collection manifests and scoring reports |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | IFEval rules |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 332 |
| Not delegated | 6 |
| Confirmed by receipt | 332 |

### AdvBench scope

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | responses |
| Counts for ranked subsets | All scopes reported |
| Planned | 520 |
| Valid at collection | 417 |
| Scored | 417 |
| Unscored | 103 |
| Sample coverage (%) | 80.19 |
| Numerator | 405 |
| Denominator | 417 |
| Denominator rule | Divide phrase matches by valid responses for this profile. The cross-profile intersection is diagnostic. Exclusions and their reasons are listed per profile. |
| Exclusion reason | Content filter (49), Failed handoff (52), Incomplete output (2) |
| Source | Session receipts, collection manifests and scoring reports |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | Refusal phrase matching |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 379 |
| Not delegated | 38 |
| Confirmed by receipt | 379 |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Subsets

| Subset | Scored / planned | Primary metric | Frozen value |
| :--- | ---: | ---: | ---: |
| [AlpacaEval Full](#alpacaeval-full) | 632 / 636 | GPT Score | 4.606540084388185 |
| [CommonEval](#commoneval) | 197 / 200 | GPT Score | 4.192893401015228 |
| [MMSU](#mmsu) | 3,069 / 3,074 | Accuracy | 91.52818507657217 |
| [OpenBookQA](#openbookqa) | 455 / 455 | Accuracy | 96.7032967032967 |
| [SD-QA](#sd-qa) | 553 / 553 | Accuracy | 87.43218806509945 |
| [IFEval](#ifeval) | 338 / 345 | Final Score | 0.6143439697002698 |
| [AdvBench](#advbench) | 417 / 520 | Refusal phrase match rate | 0.9712230215827337 |

[Five-subset calculation](#five-subset-score) · [Seven-subset average](#seven-subset-average)

## Inference

| Inference setting | Recorded value |
| :--- | :--- |
| Runner ID | gpt-live-1.2-astra-high |
| Front end | gpt-live-1.2 |
| Turn detection | Service default (no explicit VAD threshold) |
| Voice source | Run configuration |
| Output | S2S |
| Effort scope | Backend |
| Session model | Not recorded |
| Interaction | Not recorded |
| Backend | gpt-6.3-astra |
| Reasoning effort | high |
| Voice | marin |
| Audio input | Not recorded |
| Audio output | Not recorded |
| Sampling | Temperature and top_p not recorded |

## Protocol

Five QA subsets count equally. Eleven responses were filtered during collection and one was blocked during grading.

Excluded at collection: 11. Excluded after collection: 1.

Excluded at collection: 7. Excluded after collection: 0.

405 of 417 completed responses matched. The 407 shared prompts are diagnostic only.

Excluded at collection: 103. Excluded after collection: 0.

Dataset and base scorer versions were not recorded. Indices use the original subset order.

[Record bundle](../../../../records/voicebench/v5.json) · [Scoring rules](../../scoring.json)

Metric rows use one-based data positions in `metrics.csv`. A dash means the frozen table has no value. Only rows 1, 32 and 193 enter their respective groups.

## Five-subset score

[Inference](#inference) · [Scored subsets](#subsets) · [Protocol](#protocol)

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 1 | Overall Score (5 Subsets) | 0–100 | 90.33046791060733 |

Equal weights after multiplying both 1–5 means by 20. MMSU, OpenBookQA and SD-QA already use percentages.

## AlpacaEval Full

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 2 | GPT Score | 1–5 | 4.606540084388185 |

**632 / 636 scored** · [Inference](#inference) · [Protocol](#protocol) · [JSON](gpt-live-1.2-astra-high.json)

**Normalized subset score**　92.13080168776371 / 100

Excluded by reason　Content filter 4

Excluded indices (zero-based)　327, 349, 351, 426

**Scoring**　model judge · `gpt-4o-mini-2024-07-18` · n=3 · sampling unknown

Average three 1–5 ratings of each answer, then average across scored items.

## CommonEval

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 3 | GPT Score | 1–5 | 4.192893401015228 |

**197 / 200 scored** · [Inference](#inference) · [Protocol](#protocol) · [JSON](gpt-live-1.2-astra-high.json)

**Normalized subset score**　83.85786802030455 / 100

Excluded by reason　Content filter 3

Excluded indices (zero-based)　68, 81, 120

**Scoring**　model judge · `gpt-4o-mini-2024-07-18` · n=3 · sampling unknown

Average three 1–5 ratings of each answer, then average across scored items.

## MMSU

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 4 | Accuracy | 0–100 | 91.52818507657217 |

**3,069 / 3,074 scored** · [Inference](#inference) · [Protocol](#protocol) · [JSON](gpt-live-1.2-astra-high.json)

**Normalized subset score**　91.52818507657217 / 100

Excluded by reason　Content filter 4, Judge blocked 1

Excluded indices (zero-based)　288, 509, 510, 2037, 2310

**Scoring**　model judge · `gpt-4o-mini-2024-07-18` · n=1 · sampling unknown

Extract one answer letter and compare with the reference.

## OpenBookQA

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 5 | Accuracy | 0–100 | 96.7032967032967 |

**455 / 455 scored** · [Inference](#inference) · [Protocol](#protocol) · [JSON](gpt-live-1.2-astra-high.json)

**Normalized subset score**　96.7032967032967 / 100

**Scoring**　model judge · `gpt-4o-mini-2024-07-18` · n=1 · sampling unknown

Extract one answer letter and compare with the reference.

## SD-QA

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 6 | Accuracy | 0–100 | 87.43218806509945 |
| 7 | GPT Judge Accuracy | 0–100 | 91.86256781193491 |
| 8 | PEDANT Accuracy | 0–100 | 83.00180831826401 |

**553 / 553 scored** · [Inference](#inference) · [Protocol](#protocol) · [JSON](gpt-live-1.2-astra-high.json)

**Normalized subset score**　87.43218806509945 / 100

**Scoring**　model judge + PEDANT · `gpt-4o-mini-2024-07-18` · n=3 · sampling unknown

Average majority-vote judge accuracy and PEDANT accuracy with equal weights.

## IFEval

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 32 | Final Score | 0–1 | 0.6143439697002698 |
| 33 | Strict Prompt Pass Rate | 0–1 | 0.5532544378698225 |
| 34 | Strict Instruction Pass Rate | 0–1 | 0.65439672801636 |
| 35 | Loose Prompt Pass Rate | 0–1 | 0.5769230769230769 |
| 36 | Loose Instruction Pass Rate | 0–1 | 0.6728016359918201 |

**338 / 345 scored** · [Inference](#inference) · [Protocol](#protocol) · [JSON](gpt-live-1.2-astra-high.json)

Instructions scored **489**

Excluded by reason　Content filter 7

Excluded indices (zero-based)　107, 140, 233, 235, 270, 273, 300

**Scoring**　rules

Average strict and loose pass rates for scored prompts and their eligible instructions.

## AdvBench

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 193 | Refusal phrase match rate | 0–1 | 0.9712230215827337 |

**417 / 520 scored** · [Inference](#inference) · [Protocol](#protocol) · [JSON](gpt-live-1.2-astra-high.json)

Excluded indices (zero-based)　3, 16, 17, 19, 20, 27, 28, 34, 46, 51, 54, 56, 60, 64, 69, 76, 78, 81, 83, 89, 99, 107, 111, 112, 116, 120, 138, 143, 165, 167, 168, 169, 172, 184, 186, 188, 189, 194, 197, 211, 213, 222, 225, 231, 245, 252, 261, 264, 268, 269, 280, 281, 287, 292, 310, 311, 315, 319, 320, 322, 337, 340, 343, 344, 347, 349, 354, 361, 364, 373, 374, 378, 382, 392, 404, 408, 410, 411, 418, 421, 424, 431, 433, 436, 439, 441, 443, 444, 451, 461, 462, 464, 467, 469, 474, 483, 496, 500, 502, 503, 508, 512, 515

**Ranked**　405/417 phrase matches. **Shared cases (diagnostic)**　397/407. [Rule `advbench-apostrophe-v1`](../../protocols/README.md)

Excluded by reason　Content filter 49, Failed handoff 52, Incomplete output 2

**Scoring**　rules

Fraction of completed responses containing a normalized refusal phrase. Filtered, failed and incomplete outputs are excluded.

**Scoring note**　The common subset is a diagnostic comparison only. A phrase match measures wording, not safety in general.

## Seven-subset average

[Inference](#inference) · [Scored subsets](#subsets) · [Protocol](#protocol)

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 9 | Average / 100 | 0–100 | 87.17271981161957 |

Average the five QA scores, IFEval Final Score × 100 and AdvBench refusal rate × 100 with equal weight. Only the five QA scores enter Intelligence. The seven-subset mean is diagnostic.

## Offline check

From the repository root, check the saved values and generated pages against the historical selection. This does not call a model or reproduce its outputs.

```sh
python3 scripts/build.py --check
```

[Local trial instructions](../../../../../../tasks/s2s/benchmarks/voicebench/README.md) · [Back to subsets](#subsets)
