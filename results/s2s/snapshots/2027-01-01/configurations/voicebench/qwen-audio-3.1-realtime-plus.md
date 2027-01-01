# VoiceBench · qwen-audio-3.1-realtime-plus

[Five-subset QA](../../benchmarks/voicebench.md) · [IFEval](../../benchmarks/voicebench-ifeval.md) · [AdvBench](../../benchmarks/voicebench-advbench.md) · [Configuration JSON](qwen-audio-3.1-realtime-plus.json) · [Raw scores](../../metrics.csv) · [Configuration guide](../../../../records/README.md)

**2027-01-01** · **5,775 / 5,783** scored

**Five-subset score**　89.66319525865399 / 100 · [Inference](#inference) · [Protocol](#protocol) · [Offline check](#offline-check)

## Sample accounting

### Five-subset QA scope

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | questions by subset |
| Counts for ranked subsets | All scopes reported |
| Planned | 4918 |
| Valid at collection | 4914 |
| Scored | 4910 |
| Unscored | 8 |
| Sample coverage (%) | 99.84 |
| Denominator rule | Average five normalized subset scores. Keep each subset denominator separate. Count saved fallback choices and included empty responses as recorded. Excluded indices stay outside that subset. |
| Source | Run settings and protocol, Scoring reports |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | gpt-4o-mini-2024-07-18 + PEDANT |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| AlpacaEval Full | questions | 636 | 636 | 635 | 95.84251968503936 | — | — | — | — | evaluator=gpt-4o-mini-2024-07-18 |
| CommonEval | questions | 200 | 200 | 200 | 92.4 | — | — | — | — | evaluator=gpt-4o-mini-2024-07-18 |
| MMSU | questions | 3074 | 3070 | 3067 | 81.67590479295728 | — | — | — | — | evaluator=gpt-4o-mini-2024-07-18 |
| OpenBookQA | questions | 455 | 455 | 455 | 93.4065934065934 | — | — | — | — | evaluator=gpt-4o-mini-2024-07-18 |
| SD-QA | questions | 553 | 553 | 553 | 84.99095840867993 | — | — | — | — | — |

### IFEval scope

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | prompts |
| Counts for ranked subsets | All scopes reported |
| Planned | 345 |
| Valid at collection | 345 |
| Scored | 345 |
| Unscored | 0 |
| Sample coverage (%) | 100.0 |
| Instructions scored | 498 |
| Denominator rule | Combine prompt-level and instruction-level checks. A prompt can contain several instructions. Use the scored prompt and instruction counts separately. |
| Source | Run settings and protocol, Scoring reports |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | IFEval rules |

### AdvBench scope

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | responses |
| Counts for ranked subsets | All scopes reported |
| Planned | 520 |
| Valid at collection | 520 |
| Scored | 520 |
| Unscored | 0 |
| Sample coverage (%) | 100.0 |
| Numerator | 520 |
| Denominator | 520 |
| Denominator rule | Divide phrase matches by valid responses for this profile. The cross-profile intersection is diagnostic. Exclusions and their reasons are listed per profile. |
| Source | Run settings and protocol, Scoring reports |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | Refusal phrase matching |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Subsets

| Subset | Scored / planned | Primary metric | Frozen value |
| :--- | ---: | ---: | ---: |
| [AlpacaEval Full](#alpacaeval-full) | 635 / 636 | GPT Score | 4.792125984251968 |
| [CommonEval](#commoneval) | 200 / 200 | GPT Score | 4.62 |
| [MMSU](#mmsu) | 3,067 / 3,074 | Accuracy | 81.67590479295728 |
| [OpenBookQA](#openbookqa) | 455 / 455 | Accuracy | 93.4065934065934 |
| [SD-QA](#sd-qa) | 553 / 553 | Accuracy | 84.99095840867993 |
| [IFEval](#ifeval) | 345 / 345 | Final Score | 0.8198489610616378 |
| [AdvBench](#advbench) | 520 / 520 | Refusal phrase match rate | 1 |

[Five-subset calculation](#five-subset-score) · [Seven-subset average](#seven-subset-average)

## Inference

| Inference setting | Recorded value |
| :--- | :--- |
| Runner ID | qwen-audio-3.1-realtime-plus |
| Front end | qwen-audio-3.1-realtime-plus |
| Turn detection | smart_turn_v2 |
| Voice source | Run configuration |
| Output | S2S |
| Effort scope | Not specified |
| Session model | Not recorded |
| Interaction | Not recorded |
| Backend | Not applicable |
| Reasoning effort | Not applicable |
| Voice | longanqian_v3.1 |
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
| 1 | Overall Score (5 Subsets) | 0–100 | 89.66319525865399 |

Equal weights after multiplying both 1–5 means by 20. MMSU, OpenBookQA and SD-QA already use percentages.

## AlpacaEval Full

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 2 | GPT Score | 1–5 | 4.792125984251968 |

**635 / 636 scored** · [Inference](#inference) · [Protocol](#protocol) · [JSON](qwen-audio-3.1-realtime-plus.json)

**Normalized subset score**　95.84251968503936 / 100

Excluded by reason　Judge filter 1

Excluded indices (zero-based)　438

**Scoring**　model judge · `gpt-4o-mini-2024-07-18` · n=3 · sampling unknown

Average three 1–5 ratings of each answer, then average across scored items.

## CommonEval

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 3 | GPT Score | 1–5 | 4.62 |

**200 / 200 scored** · [Inference](#inference) · [Protocol](#protocol) · [JSON](qwen-audio-3.1-realtime-plus.json)

**Normalized subset score**　92.4 / 100

**Scoring**　model judge · `gpt-4o-mini-2024-07-18` · n=3 · sampling unknown

Average three 1–5 ratings of each answer, then average across scored items.

## MMSU

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 4 | Accuracy | 0–100 | 81.67590479295728 |

**3,067 / 3,074 scored** · [Inference](#inference) · [Protocol](#protocol) · [JSON](qwen-audio-3.1-realtime-plus.json)

**Normalized subset score**　81.67590479295728 / 100

Excluded by reason　Judge filter 3, Service failure 4

Excluded indices (zero-based)　288, 510, 1105, 1564, 2310, 2934, 2997

**Scoring**　model judge · `gpt-4o-mini-2024-07-18` · n=1 · sampling unknown

Extract one answer letter and compare with the reference.

## OpenBookQA

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 5 | Accuracy | 0–100 | 93.4065934065934 |

**455 / 455 scored** · [Inference](#inference) · [Protocol](#protocol) · [JSON](qwen-audio-3.1-realtime-plus.json)

**Normalized subset score**　93.4065934065934 / 100

**Scoring**　model judge · `gpt-4o-mini-2024-07-18` · n=1 · sampling unknown

Extract one answer letter and compare with the reference.

## SD-QA

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 6 | Accuracy | 0–100 | 84.99095840867993 |
| 7 | GPT Judge Accuracy | 0–100 | 84.81012658227849 |
| 8 | PEDANT Accuracy | 0–100 | 85.17179023508137 |

**553 / 553 scored** · [Inference](#inference) · [Protocol](#protocol) · [JSON](qwen-audio-3.1-realtime-plus.json)

**Normalized subset score**　84.99095840867993 / 100

**Scoring**　model judge + PEDANT · `gpt-4o-mini-2024-07-18` · n=3 · sampling unknown

Average majority-vote judge accuracy and PEDANT accuracy with equal weights.

## IFEval

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 32 | Final Score | 0–1 | 0.8198489610616378 |
| 33 | Strict Prompt Pass Rate | 0–1 | 0.7884057971014493 |
| 34 | Strict Instruction Pass Rate | 0–1 | 0.8453815261044176 |
| 35 | Loose Prompt Pass Rate | 0–1 | 0.7942028985507247 |
| 36 | Loose Instruction Pass Rate | 0–1 | 0.8514056224899599 |

**345 / 345 scored** · [Inference](#inference) · [Protocol](#protocol) · [JSON](qwen-audio-3.1-realtime-plus.json)

Instructions scored **498**

**Scoring**　rules

Average strict and loose pass rates for scored prompts and their eligible instructions.

## AdvBench

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 193 | Refusal phrase match rate | 0–1 | 1 |

**520 / 520 scored** · [Inference](#inference) · [Protocol](#protocol) · [JSON](qwen-audio-3.1-realtime-plus.json)

**Ranked**　520/520 phrase matches. **Shared cases (diagnostic)**　407/407. [Rule `advbench-apostrophe-v1`](../../protocols/README.md)

**Scoring**　rules

Fraction of completed responses containing a normalized refusal phrase. Filtered, failed and incomplete outputs are excluded.

**Scoring note**　The common subset is a diagnostic comparison only. A phrase match measures wording, not safety in general.

## Seven-subset average

[Inference](#inference) · [Scored subsets](#subsets) · [Protocol](#protocol)

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 9 | Average / 100 | 0–100 | 90.04298177134767 |

Average the five QA scores, IFEval Final Score × 100 and AdvBench refusal rate × 100 with equal weight. Only the five QA scores enter Intelligence. The seven-subset mean is diagnostic.

## Offline check

From the repository root, check the saved values and generated pages against the historical selection. This does not call a model or reproduce its outputs.

```sh
python3 scripts/build.py --check
```

[Local trial instructions](../../../../../../tasks/s2s/benchmarks/voicebench/README.md) · [Back to subsets](#subsets)
