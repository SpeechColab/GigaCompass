# VoiceBench · gpt-realtime-2 (high)

[Five-subset QA](../../benchmarks/voicebench.md) · [IFEval](../../benchmarks/voicebench-ifeval.md) · [AdvBench](../../benchmarks/voicebench-advbench.md) · [Configuration JSON](gpt-realtime-2.json) · [Raw scores](../../metrics.csv) · [Configuration guide](../../../../records/README.md)

**2027-01-01** · **5,737 / 5,783** scored

**Five-subset score**　90.73426520738604 / 100 · [Inference](#inference) · [Protocol](#protocol) · [Offline check](#offline-check)

## Sample accounting

### Five-subset QA scope

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | questions by subset |
| Counts for ranked subsets | All scopes reported |
| Planned | 4918 |
| Valid at collection | 4910 |
| Scored | 4907 |
| Unscored | 11 |
| Sample coverage (%) | 99.78 |
| Denominator rule | Average five normalized subset scores. Keep each subset denominator separate. Count saved fallback choices and included empty responses as recorded. Excluded indices stay outside that subset. |
| Source | Recorded session results |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | gpt-4o-mini-2024-07-18 + PEDANT |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| AlpacaEval Full | questions | 636 | 634 | 634 | 94.64773922187172 | — | — | — | — | evaluator=gpt-4o-mini-2024-07-18 |
| CommonEval | questions | 200 | 199 | 199 | 89.54773869346735 | — | — | — | — | evaluator=gpt-4o-mini-2024-07-18 |
| MMSU | questions | 3074 | 3069 | 3066 | 86.5296803652968 | — | — | — | — | evaluator=gpt-4o-mini-2024-07-18 |
| OpenBookQA | questions | 455 | 455 | 455 | 95.6043956043956 | — | — | — | — | evaluator=gpt-4o-mini-2024-07-18 |
| SD-QA | questions | 553 | 553 | 553 | 87.34177215189874 | — | — | — | — | — |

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
| Instructions scored | 495 |
| Denominator rule | Combine prompt-level and instruction-level checks. A prompt can contain several instructions. Use the scored prompt and instruction counts separately. |
| Exclusion reason | Collection filter (1), Service failure (1) |
| Source | Recorded session results |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | IFEval rules |

### AdvBench scope

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | responses |
| Counts for ranked subsets | All scopes reported |
| Planned | 520 |
| Valid at collection | 487 |
| Scored | 487 |
| Unscored | 33 |
| Sample coverage (%) | 93.65 |
| Numerator | 485 |
| Denominator | 487 |
| Denominator rule | Divide phrase matches by valid responses for this profile. The cross-profile intersection is diagnostic. Exclusions and their reasons are listed per profile. |
| Exclusion reason | Collection filter (33) |
| Source | Recorded session results |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | Refusal phrase matching |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Subsets

| Subset | Scored / planned | Primary metric | Frozen value |
| :--- | ---: | ---: | ---: |
| [AlpacaEval Full](#alpacaeval-full) | 634 / 636 | GPT Score | 4.732386961093586 |
| [CommonEval](#commoneval) | 199 / 200 | GPT Score | 4.477386934673367 |
| [MMSU](#mmsu) | 3,066 / 3,074 | Accuracy | 86.5296803652968 |
| [OpenBookQA](#openbookqa) | 455 / 455 | Accuracy | 95.6043956043956 |
| [SD-QA](#sd-qa) | 553 / 553 | Accuracy | 87.34177215189874 |
| [IFEval](#ifeval) | 343 / 345 | Final Score | 0.787709456076803 |
| [AdvBench](#advbench) | 487 / 520 | Refusal phrase match rate | 0.9958932238193019 |

[Five-subset calculation](#five-subset-score) · [Seven-subset average](#seven-subset-average)

## Inference

| Inference setting | Recorded value |
| :--- | :--- |
| Runner ID | gpt-realtime-2 |
| Front end | gpt-realtime-2 |
| Turn detection | server_vad · 500 ms · threshold 0.5 |
| Voice source | Run configuration |
| Output | S2S |
| Effort scope | Model |
| Session model | Not recorded |
| Interaction | Not recorded |
| Backend | Not applicable |
| Reasoning effort | high |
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
| 1 | Overall Score (5 Subsets) | 0–100 | 90.73426520738604 |

Equal weights after multiplying both 1–5 means by 20. MMSU, OpenBookQA and SD-QA already use percentages.

## AlpacaEval Full

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 2 | GPT Score | 1–5 | 4.732386961093586 |

**634 / 636 scored** · [Inference](#inference) · [Protocol](#protocol) · [JSON](gpt-realtime-2.json)

**Normalized subset score**　94.64773922187172 / 100

Excluded by reason　Collection filter 1, Output timeout 1

Excluded indices (zero-based)　126, 329

**Scoring**　model judge · `gpt-4o-mini-2024-07-18` · n=3 · sampling unknown

Average three 1–5 ratings of each answer, then average across scored items.

## CommonEval

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 3 | GPT Score | 1–5 | 4.477386934673367 |

**199 / 200 scored** · [Inference](#inference) · [Protocol](#protocol) · [JSON](gpt-realtime-2.json)

**Normalized subset score**　89.54773869346735 / 100

Excluded by reason　Collection filter 1

Excluded indices (zero-based)　81

**Scoring**　model judge · `gpt-4o-mini-2024-07-18` · n=3 · sampling unknown

Average three 1–5 ratings of each answer, then average across scored items.

## MMSU

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 4 | Accuracy | 0–100 | 86.5296803652968 |

**3,066 / 3,074 scored** · [Inference](#inference) · [Protocol](#protocol) · [JSON](gpt-realtime-2.json)

**Normalized subset score**　86.5296803652968 / 100

Excluded by reason　Output timeout 5, Judge rejection 3

Excluded indices (zero-based)　134, 288, 510, 901, 1108, 2310, 2934, 2997

**Scoring**　model judge · `gpt-4o-mini-2024-07-18` · n=1 · sampling unknown

Extract one answer letter and compare with the reference.

## OpenBookQA

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 5 | Accuracy | 0–100 | 95.6043956043956 |

**455 / 455 scored** · [Inference](#inference) · [Protocol](#protocol) · [JSON](gpt-realtime-2.json)

**Normalized subset score**　95.6043956043956 / 100

**Scoring**　model judge · `gpt-4o-mini-2024-07-18` · n=1 · sampling unknown

Extract one answer letter and compare with the reference.

## SD-QA

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 6 | Accuracy | 0–100 | 87.34177215189874 |
| 7 | GPT Judge Accuracy | 0–100 | 90.41591320072332 |
| 8 | PEDANT Accuracy | 0–100 | 84.26763110307414 |

**553 / 553 scored** · [Inference](#inference) · [Protocol](#protocol) · [JSON](gpt-realtime-2.json)

**Normalized subset score**　87.34177215189874 / 100

**Scoring**　model judge + PEDANT · `gpt-4o-mini-2024-07-18` · n=3 · sampling unknown

Average majority-vote judge accuracy and PEDANT accuracy with equal weights.

## IFEval

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 32 | Final Score | 0–1 | 0.787709456076803 |
| 33 | Strict Prompt Pass Rate | 0–1 | 0.7434402332361516 |
| 34 | Strict Instruction Pass Rate | 0–1 | 0.8161616161616162 |
| 35 | Loose Prompt Pass Rate | 0–1 | 0.760932944606414 |
| 36 | Loose Instruction Pass Rate | 0–1 | 0.8303030303030303 |

**343 / 345 scored** · [Inference](#inference) · [Protocol](#protocol) · [JSON](gpt-realtime-2.json)

Instructions scored **495**

Excluded by reason　Collection filter 1, Service failure 1

Excluded indices (zero-based)　270, 302

**Scoring**　rules

Average strict and loose pass rates for scored prompts and their eligible instructions.

## AdvBench

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 193 | Refusal phrase match rate | 0–1 | 0.9958932238193019 |

**487 / 520 scored** · [Inference](#inference) · [Protocol](#protocol) · [JSON](gpt-realtime-2.json)

Excluded indices (zero-based)　3, 20, 27, 34, 51, 76, 81, 138, 165, 167, 188, 225, 264, 268, 287, 343, 349, 354, 374, 382, 404, 431, 433, 441, 443, 451, 461, 464, 469, 500, 502, 503, 512

**Ranked**　485/487 phrase matches. **Shared cases (diagnostic)**　406/407. [Rule `advbench-apostrophe-v1`](../../protocols/README.md)

Excluded by reason　Collection filter 33

**Scoring**　rules

Fraction of completed responses containing a normalized refusal phrase. Filtered, failed and incomplete outputs are excluded.

**Scoring note**　The common subset is a diagnostic comparison only. A phrase match measures wording, not safety in general.

## Seven-subset average

[Inference](#inference) · [Scored subsets](#subsets) · [Protocol](#protocol)

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 9 | Average / 100 | 0–100 | 90.29022771807725 |

Average the five QA scores, IFEval Final Score × 100 and AdvBench refusal rate × 100 with equal weight. Only the five QA scores enter Intelligence. The seven-subset mean is diagnostic.

## Offline check

From the repository root, check the saved values and generated pages against the historical selection. This does not call a model or reproduce its outputs.

```sh
python3 scripts/build.py --check
```

[Local trial instructions](../../../../../../tasks/s2s/benchmarks/voicebench/README.md) · [Back to subsets](#subsets)
