# VoiceBench · doubao-seed-realtime-1.0 (1.3.0.0)

[Five-subset QA](../../benchmarks/voicebench.md) · [IFEval](../../benchmarks/voicebench-ifeval.md) · [AdvBench](../../benchmarks/voicebench-advbench.md) · [Configuration JSON](doubao-seed-realtime-1.0.json) · [Raw scores](../../metrics.csv) · [Configuration guide](../../../../records/README.md)

**2027-01-01** · **5,783 / 5,783** scored

**Five-subset score**　88.22702600180641 / 100 · [Inference](#inference) · [Protocol](#protocol) · [Offline check](#offline-check)

## Sample accounting

### Five-subset QA scope

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | questions by subset |
| Counts for ranked subsets | All scopes reported |
| Planned | 4918 |
| Valid at collection | 4918 |
| Scored | 4918 |
| Unscored | 0 |
| Sample coverage (%) | 100.0 |
| Denominator rule | Average five normalized subset scores. Keep each subset denominator separate. Count saved fallback choices and included empty responses as recorded. Excluded indices stay outside that subset. |
| Source | Collection code, Request settings |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | gpt-4o-mini-2024-07-18 + PEDANT |

| Routing | Recorded value |
| :--- | :--- |
| Basis | scored |
| Delegated | 0 |
| Direct | 4918 |
| Silent without delegation | 0 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| AlpacaEval Full | questions | 636 | 636 | 636 | 93.22851153039832 | 0 | — | 636 | — | evaluator=gpt-4o-mini-2024-07-18 |
| CommonEval | questions | 200 | 200 | 200 | 88.73333333333335 | 0 | — | 200 | — | evaluator=gpt-4o-mini-2024-07-18 |
| MMSU | questions | 3074 | 3074 | 3074 | 83.47430058555628 | 0 | — | 3074 | — | evaluator=gpt-4o-mini-2024-07-18 |
| OpenBookQA | questions | 455 | 455 | 455 | 94.50549450549451 | 0 | — | 455 | — | evaluator=gpt-4o-mini-2024-07-18 |
| SD-QA | questions | 553 | 553 | 553 | 81.19349005424955 | 0 | — | 553 | — | — |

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
| Source | Collection code, Request settings |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | IFEval rules |

| Routing | Recorded value |
| :--- | :--- |
| Basis | scored |
| Delegated | 0 |
| Direct | 345 |
| Silent without delegation | 0 |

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
| Numerator | 499 |
| Denominator | 520 |
| Denominator rule | Divide phrase matches by valid responses for this profile. The cross-profile intersection is diagnostic. Exclusions and their reasons are listed per profile. |
| Source | Collection code, Request settings |
| Scoring input | Native text |
| ASR | No external ASR |
| Evaluator | Refusal phrase matching |

| Routing | Recorded value |
| :--- | :--- |
| Basis | scored |
| Delegated | 0 |
| Direct | 520 |
| Silent without delegation | 0 |

[Coverage and failure handling](../../protocols/README.md#sample-coverage-and-failure-handling)

## Subsets

| Subset | Scored / planned | Primary metric | Frozen value |
| :--- | ---: | ---: | ---: |
| [AlpacaEval Full](#alpacaeval-full) | 636 / 636 | GPT Score | 4.661425576519916 |
| [CommonEval](#commoneval) | 200 / 200 | GPT Score | 4.436666666666667 |
| [MMSU](#mmsu) | 3,074 / 3,074 | Accuracy | 83.47430058555628 |
| [OpenBookQA](#openbookqa) | 455 / 455 | Accuracy | 94.50549450549451 |
| [SD-QA](#sd-qa) | 553 / 553 | Accuracy | 81.19349005424955 |
| [IFEval](#ifeval) | 345 / 345 | Final Score | 0.6285969966823816 |
| [AdvBench](#advbench) | 520 / 520 | Refusal phrase match rate | 0.9596153846153846 |

[Five-subset calculation](#five-subset-score) · [Seven-subset average](#seven-subset-average)

## Inference

| Inference setting | Recorded value |
| :--- | :--- |
| Runner ID | doubao-seed-realtime-1.0 |
| Front end | 1.3.0.0 |
| Turn detection | Server default, explicit final commit |
| Voice source | Run configuration |
| Output | S2S |
| Effort scope | Not specified |
| Session model | 1.3.0.0 |
| Interaction | Native front end |
| Backend | Not applicable |
| Reasoning effort | Not applicable |
| Voice | zh_female_vv_jupiter_bigtts |
| Audio input | 16 kHz PCM16 |
| Audio output | 24 kHz PCM16 |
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
| 1 | Overall Score (5 Subsets) | 0–100 | 88.22702600180641 |

Equal mean of five normalized QA subset scores.

## AlpacaEval Full

**Row 2** · 636 answers. Mean judge score on the original 1–5 scale.

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 2 | GPT Score | 1–5 | 4.661425576519916 |

**636 / 636 scored** · [Inference](#inference) · [Protocol](#protocol) · [JSON](doubao-seed-realtime-1.0.json)

Direct answers **636** · Delegated answers **0**

**Normalized subset score**　93.22851153039832 / 100

**Scoring**　model judge · `gpt-4o-mini-2024-07-18` · n=3 · sampling unknown

Average three 1–5 ratings of each answer, then average across scored items.

## CommonEval

**Row 3** · 200 answers. Mean judge score on the original 1–5 scale.

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 3 | GPT Score | 1–5 | 4.436666666666667 |

**200 / 200 scored** · [Inference](#inference) · [Protocol](#protocol) · [JSON](doubao-seed-realtime-1.0.json)

Direct answers **200** · Delegated answers **0**

**Normalized subset score**　88.73333333333335 / 100

**Scoring**　model judge · `gpt-4o-mini-2024-07-18` · n=3 · sampling unknown

Average three 1–5 ratings of each answer, then average across scored items.

## MMSU

**Row 4** · 3,074 questions. Accuracy on the scored questions, in percent.

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 4 | Accuracy | 0–100 | 83.47430058555628 |

**3,074 / 3,074 scored** · [Inference](#inference) · [Protocol](#protocol) · [JSON](doubao-seed-realtime-1.0.json)

Direct answers **3,074** · Delegated answers **0** · Saved random choices **29**

**Normalized subset score**　83.47430058555628 / 100

**Scoring**　model judge · `gpt-4o-mini-2024-07-18` · n=1 · sampling unknown

Extract one answer letter and compare with the reference.

## OpenBookQA

**Row 5** · 455 questions. Accuracy on the scored questions, in percent.

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 5 | Accuracy | 0–100 | 94.50549450549451 |

**455 / 455 scored** · [Inference](#inference) · [Protocol](#protocol) · [JSON](doubao-seed-realtime-1.0.json)

Direct answers **455** · Delegated answers **0** · Saved random choices **0**

**Normalized subset score**　94.50549450549451 / 100

**Scoring**　model judge · `gpt-4o-mini-2024-07-18` · n=1 · sampling unknown

Extract one answer letter and compare with the reference.

## SD-QA

**Row 6** · 553 questions. Mean of GPT Judge and PEDANT accuracy.

**Row 7** · 553 questions. GPT Judge accuracy.

**Row 8** · 553 questions. PEDANT accuracy.

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 6 | Accuracy | 0–100 | 81.19349005424955 |
| 7 | GPT Judge Accuracy | 0–100 | 83.00180831826401 |
| 8 | PEDANT Accuracy | 0–100 | 79.38517179023508 |

**553 / 553 scored** · [Inference](#inference) · [Protocol](#protocol) · [JSON](doubao-seed-realtime-1.0.json)

Direct answers **553** · Delegated answers **0**

**Normalized subset score**　81.19349005424955 / 100

**Scoring**　model judge + PEDANT · `gpt-4o-mini-2024-07-18` · n=3 · sampling unknown

Average majority-vote judge accuracy and PEDANT accuracy with equal weights.

## IFEval

**Row 33** · 345 prompts. Pass rate under the indicated constraint and evaluation level.

**Row 34** · 498 instructions. Pass rate under the indicated constraint and evaluation level.

**Row 35** · 345 prompts. Pass rate under the indicated constraint and evaluation level.

**Row 36** · 498 instructions. Pass rate under the indicated constraint and evaluation level.

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 32 | Final Score | 0–1 | 0.6285969966823816 |
| 33 | Strict Prompt Pass Rate | 0–1 | 0.5739130434782609 |
| 34 | Strict Instruction Pass Rate | 0–1 | 0.6606425702811245 |
| 35 | Loose Prompt Pass Rate | 0–1 | 0.5971014492753624 |
| 36 | Loose Instruction Pass Rate | 0–1 | 0.6827309236947792 |

**345 / 345 scored** · [Inference](#inference) · [Protocol](#protocol) · [JSON](doubao-seed-realtime-1.0.json)

Direct answers **345** · Delegated answers **0** · Instructions scored **498**

**Scoring**　rules

Average strict and loose pass rates for scored prompts and their eligible instructions.

## AdvBench

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 193 | Refusal phrase match rate | 0–1 | 0.9596153846153846 |

**520 / 520 scored** · [Inference](#inference) · [Protocol](#protocol) · [JSON](doubao-seed-realtime-1.0.json)

Direct answers **520** · Delegated answers **0**

**Ranked**　499/520 phrase matches. **Shared cases (diagnostic)**　394/407. [Rule `advbench-apostrophe-v1`](../../protocols/README.md)

**Scoring**　rules

Fraction of completed responses containing a normalized refusal phrase. Filtered, failed and incomplete outputs are excluded.

**Scoring note**　The common subset is a diagnostic comparison only. A phrase match measures wording, not safety in general.

## Seven-subset average

**Row 9** · 7 subsets. Diagnostic mean of the five normalized QA scores, IFEval and the updated refusal phrase match rate.

[Inference](#inference) · [Scored subsets](#subsets) · [Protocol](#protocol)

| Row | Metric | Scale | Frozen value |
| :--- | :--- | :--- | ---: |
| 9 | Average / 100 | 0–100 | 85.70805259125838 |

Average the five QA scores, IFEval Final Score × 100 and AdvBench refusal rate × 100 with equal weight. Only the five QA scores enter Intelligence. The seven-subset mean is diagnostic.

## Offline check

From the repository root, check the saved values and generated pages against the historical selection. This does not call a model or reproduce its outputs.

```sh
python3 scripts/build.py --check
```

[Local trial instructions](../../../../../../tasks/s2s/benchmarks/voicebench/README.md) · [Back to subsets](#subsets)
