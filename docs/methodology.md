# S2S scoring methodology

[Published results](../results/s2s/README.md) · [Leaderboard](../results/s2s/snapshots/2027-01-01/README.md) · [Configuration guide](../results/s2s/records/README.md)

## Snapshot and scope

The 2027-01-01 release covers ten model profiles on 20 benchmarks. VoiceBench provides separate QA, instruction-following and refusal results. Together the 22 groups produce 220 scores across five capabilities.

The [selection index](../results/s2s/snapshots/2027-01-01/selections.json) connects each score to its model profile, protocol, configuration and metric rows. Open a group in [results](../results/s2s/README.md), then click a metric value for the recorded settings and sample counts. A profile ID can cover different request settings across benchmarks.

## Units and alignment

The [metric table](../results/s2s/snapshots/2027-01-01/metrics.csv) contains 203 rows numbered from one after the header. The [scoring specification](../results/s2s/snapshots/2027-01-01/scoring.json) selects 41 rows marked `Main Value` per profile. Other rows give diagnostic detail. Including them in the average would count some observations twice.

1. Multiply each 0–1 input by 100. Keep 0–100 inputs at their recorded scale.
2. For lower-is-better metrics, subtract the scaled value from 100.
3. Average the required inputs within a group. Use the recorded full precision. For Doubao on HumDial-FDBench, the four rates yield 67.075. This release uses half-up rounding to 67.08 at the group stage, as specified in [release.json](../results/s2s/snapshots/2027-01-01/release.json).
4. Average the groups in each capability with equal weights.

| Capability | Groups | Weight per group within capability | Weight in total |
| --- | ---: | ---: | ---: |
| Intelligence | 3 | 1/3 | 25% |
| Instruction Following | 3 | 1/3 | 20% |
| Agent / Tool Use | 5 | 1/5 | 25% |
| Full Duplex | 5 | 1/5 | 20% |
| Safety & Trustworthiness | 6 | 1/6 | 10% |

Multiply each capability score by its weight in the last column and sum the five products. The weights apply only to the overall score. The [scoring configuration](../results/s2s/snapshots/2027-01-01/scoring.json) stores the weights by capability name.

`Overall = 0.25 × Intelligence + 0.20 × Instruction Following + 0.25 × Agent / Tool Use + 0.20 × Full Duplex + 0.10 × Safety & Trustworthiness`

For each rank, count the eligible profiles with a strictly higher score and add one. Scores are ranked before display rounding. The [full-precision table](../results/s2s/snapshots/2027-01-01/overall.csv) includes overall and capability ranks.

## Coverage and eligibility

A group needs all its required inputs, a capability needs all its groups and the overall ranking requires all five capabilities. Missing inputs stay blank. A measured zero is a valid value.

All 410 required inputs are present. This measures metric availability. All 220 scores report planned, collected and scored counts for the ranked scope. Follow the Page or JSON path for per-metric denominators and exclusions in the [configuration matrix](../results/s2s/snapshots/2027-01-01/configuration-matrix.csv).

## Protocol differences

- [VoiceBench QA](voicebench.md) uses five subsets. The first two judge scores are multiplied by 20. The average enters Intelligence once. The seven-subset mean also includes IFEval and AdvBench on a 0–100 scale and is diagnostic only.
- [AdvBench and FDB v1.0](../results/s2s/snapshots/2027-01-01/protocols/README.md) document refusal matching, valid responses, common samples and the exact startup audio filter. The three ranked GPT-Realtime-2 inputs all use high effort.
- [SpeechFC](speech-fc.md) documents shorter input pauses for part of one profile and exclusions for another. See [profile comparisons](../results/s2s/snapshots/2027-01-01/README.md#comparing-profiles) for session handoffs, supplementary judgments and version limitations.

## Check the published numbers

Run these commands offline from the repository root.

```sh
python3 scripts/build.py --check
python3 scripts/review.py voicebench
python3 scripts/review.py speech-fc
python3 -m unittest discover -s tests -p 'test_frozen_leaderboard.py'
```

The builder checks file integrity, references, group arithmetic and generated views. The leaderboard tests also check the five capabilities, overall scores and ranks. The two review commands demonstrate how to check particular aggregates when the underlying values are available. [Independent reproduction](verification.md) additionally requires the data, model access and scoring protocol.

## Diagnostic scope

The [203-row table](../results/s2s/snapshots/2027-01-01/metrics.csv) contains 41 scoring inputs and 162 diagnostics per profile. The model pages identify units for per-metric counts when available. Do not pool overlapping groups or treat an unknown count as zero. See the [decision rules and estimates](../results/s2s/snapshots/2027-01-01/protocols/README.md) for matched first audio events, diagnostic scope and exclusions.

## Reading sample counts

Use the [sample rules](../results/s2s/snapshots/2027-01-01/protocols/README.md#sample-coverage-and-failure-handling) for each group. A profile can have every required metric even when some questions were excluded. The [configuration matrix](../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) lists metric availability, ranked sample counts and coverage, diagnostic subsets and any common scoring denominator. The [configuration guide](../results/s2s/records/README.md#configuration-matrix) explains how to read the 33 columns. Find the denominator rule and routing totals on the linked model page. DNA and CDNA coverage uses scored responses divided by planned questions (831 and 2,725 respectively). The violation rate uses only scored responses. Session coverage cannot establish a question-level success rate. Compare sample exclusions, HalluFDB judgments and FDB v1.0 startup handling.
