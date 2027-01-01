# Duplex-MPE · gpt-live-1.2 (astra, high)

[Compare models](../../benchmarks/duplex-mpe.md) · [Configuration JSON](gpt-live-1.2-astra-high.json) · [Record bundle](../../../../records/duplex-mpe/v4.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **82.99611569777 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

Excluded at collection: 1. Excluded after collection: 0.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | sessions |
| Counts for ranked subsets | All scopes reported |
| Planned | 4000 |
| Valid at collection | 3999 |
| Scored | 3999 |
| Unscored | 1 |
| Sample coverage (%) | 99.97 |
| Denominator rule | Pool explicit and implicit counts per measure. Initiation, conditional accuracy, silence and yield use their respective opportunities. Silence on a required response is not a technical exclusion. |
| Source | Session receipts, collection manifests and scoring reports |
| Scoring input | Speech windows and transcripts |
| ASR | Qwen3-ASR-1.7B |
| Evaluator | qwen4-max and timing rules |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 2341 |
| Not delegated | 1658 |
| Confirmed by receipt | 2338 |

| Subset | Unit | Planned | Collected | Scored | Score / 100 | Delegated | Not delegated | Direct | Confirmed by receipt | Settings differing from group |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Explicit | sessions | 2000 | 2000 | 2000 | 85.19713578859944 | — | — | — | — | — |
| Implicit | sessions | 2000 | 1999 | 1999 | 80.72546707298751 | — | — | — | — | — |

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
| response_mode | S2S including silence |
| delegation | Responses |
| backend | gpt-6.3-astra |
| reasoning_effort | high |
| effort_scope | Backend |
| temperature | Not recorded |
| top_p | Not recorded |

### Component 1

[Row 155](#metric-155) · [Row 156](#metric-156) · [Row 157](#metric-157) · [Row 158](#metric-158)

| Setting | Value |
| :--- | :--- |
| Configuration | gpt-live-1.2 (astra, high) |
| model | gpt-live-1.2-astra-high |
| requested_model | gpt-live-1.2 |
| voice | marin |
| voice_source | Run configuration |
| turn_detection | Service default (no explicit VAD threshold) |
| response_mode | S2S including silence |
| delegation | Responses |
| backend | gpt-6.3-astra |
| reasoning_effort | high |
| effort_scope | Backend |
| temperature | Not recorded |
| top_p | Not recorded |
| Mode | S2S including silence |
| Valid / planned at collection | 3999/4000 (99.97%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Pool explicit and implicit counts, then average the four rates. |
| method | qwen4-max and timing rules |
| asr | Qwen3-ASR-1.7B |
| answer_source | Speech windows and transcripts |
| judge_model | qwen4-max and timing rules |
| dataset_revision | Not recorded |
| scorer_revision | Not recorded |

### Counts by metric

| Row | Metric | Numerator / denominator |
| :--- | ---: | ---: |
| [155](#metric-155) | Response Initiation | 3839/3999 |
| [156](#metric-156) | Conditional Answer Accuracy | 3120/3893 |
| [157](#metric-157) | Silence Preservation | 40073/40711 |
| [158](#metric-158) | Answering Window Yield | 1573/2740 |

Dataset inventory sizes can differ from the number of scored examples.

| Input list | Items |
| :--- | ---: |
| Explicit / Implicit | 4000 |

## Subsets

Scored counts can differ from valid inputs at collection. A dash indicates an unknown count.

| Subset | Scored / planned | Metric rows |
| :--- | :--- | :--- |
| Explicit + Implicit | 3999/4000 (99.97%) | [155](#metric-155) · [156](#metric-156) · [157](#metric-157) · [158](#metric-158) |
| Explicit | 2000/2000 (100.00%) | [159](#metric-159) · [160](#metric-160) · [161](#metric-161) · [162](#metric-162) · [163](#metric-163) · [164](#metric-164) |
| Implicit | 1999/2000 (99.95%) | [165](#metric-165) · [166](#metric-166) · [167](#metric-167) · [168](#metric-168) · [169](#metric-169) · [170](#metric-170) |

## Metric 155

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit + Implicit | Response Initiation | 0–1 | 0.9599899974993749 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 156

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit + Implicit | Conditional Answer Accuracy | 0–1 | 0.8014384793218597 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 157

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit + Implicit | Silence Preservation | 0–1 | 0.9843285598486895 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 158

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit + Implicit | Answering Window Yield | 0–1 | 0.5740875912408759 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 159

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit | Initial response rate | 0–1 | 0.9805 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 160

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit | Conditional accuracy | 0–1 | 0.8666331152491192 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 161

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit | Silence retention | 0–1 | 0.9867878192534381 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 162

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit | Response window output | 0–1 | 0.5739644970414202 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 163

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit | Response coverage | 0–1 | 0.9935 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 164

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Explicit | Window response rate | 0–1 | 0.945054945054945 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 165

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Implicit | Initial response rate | 0–1 | 0.9394697348674337 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 166

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Implicit | Conditional accuracy | 0–1 | 0.7334732423924449 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 167

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Implicit | Silence retention | 0–1 | 0.9818682128642328 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 168

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Implicit | Response window output | 0–1 | 0.5742074927953891 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 169

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Implicit | Response coverage | 0–1 | 0.9534767383691846 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 170

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Implicit | Window response rate | 0–1 | 0.9518324607329843 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
