# DuplexLedger · gpt-live-1.2 (astra, high)

[Compare models](../../benchmarks/duplex-ledger.md) · [Configuration JSON](gpt-live-1.2-astra-high.json) · [Record bundle](../../../../records/duplex-ledger/v5.json) · [Scoring rules](../../scoring.json) · [Configuration guide](../../../../records/README.md)

**2027-01-01**　Score **46.3905325443787 / 100** · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

845 complete sessions. Nineteen questions used a native-text fallback and 22 had no answer.

Excluded at collection: 12. Excluded after collection: 0.

## Sample accounting

| Measure | Ranked scope |
| :--- | :--- |
| Sample unit | sessions |
| Counts for ranked subsets | All scopes reported |
| Planned | 857 |
| Valid at collection | 845 |
| Scored | 845 |
| Unscored | 12 |
| Sample coverage (%) | 98.6 |
| Denominator rule | Divide correct latest values by latest-value questions in the final window. Session coverage and original-window diagnostics have separate counts. |
| Source | Session receipts, collection manifests and scoring reports |
| Scoring input | ASR with native text fallback |
| ASR | Whisper small |
| Evaluator | exact-first-v1 |

| Routing | Recorded value |
| :--- | :--- |
| Basis | collected |
| Delegated | 558 |
| Not delegated | 287 |
| Confirmed by receipt | 558 |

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

[Row 37](#metric-37)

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
| Valid / planned at collection | 845/857 (98.60%) |

## Scoring

| Field | Value |
| :--- | :--- |
| rule | Latest-value accuracy × 100 with exact match preferred in the final window. |
| method | exact-first-v1 |
| asr | Whisper small |
| answer_source | ASR with native text fallback |
| dataset_revision | Not recorded |
| scorer_revision | Not recorded |

Dataset inventory sizes can differ from the number of scored examples.

| Input list | Items |
| :--- | ---: |
| v3.0.0 · all（dev + test） | 1094 |

## Subsets

Scored counts can differ from valid inputs at collection. A dash indicates an unknown count.

| Subset | Scored / planned | Metric rows |
| :--- | :--- | :--- |
| Scored scope | 845/857 (98.60%) | [37](#metric-37) · [38](#metric-38) · [39](#metric-39) · [40](#metric-40) |
| Original window and rule (reference) | 845/857 (98.60%) | [41](#metric-41) · [42](#metric-42) · [43](#metric-43) · [44](#metric-44) · [45](#metric-45) |

## Metric 37

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scored scope | Latest Value Accuracy | 0–1 | 0.463905325443787 | Main Value |

[Component 1](#component-1) · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 38

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scored scope | Response Rate | 0–1 | 0.9956607495069033 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 39

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scored scope | Distractor Rejection Accuracy | 0–1 | 0.9822485207100592 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 40

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Scored scope | Summary Fact Coverage | 0–1 | 0.1277777777777778 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 41

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Original window and rule (reference) | Latest-value accuracy | 0–1 | 0.4325443786982249 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 42

**5,070 questions**. Reference scope from the recorded dialogue sessions.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Original window and rule (reference) | Answer rate | 0–1 | 0.9956607495069033 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 43

**5,070 questions**. Reference scope from the recorded dialogue sessions.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Original window and rule (reference) | Memory questions | Count | 5070 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 44

**1,690 questions**. Reference scope from the recorded dialogue sessions.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Original window and rule (reference) | Latest-value questions | Count | 1690 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)

## Metric 45

**845 sessions**. Reference scope from the recorded dialogue sessions.

| Subset | Metric | Scale | Value | Role |
| :--- | :--- | :--- | :--- | :--- |
| Original window and rule (reference) | Scored sessions | Count | 845 | Diagnostic |

Diagnostic only · [Inference](#inference) · [Scoring](#scoring) · [Subsets](#subsets)
