# Change log

## v1.0.0 · First public S2S snapshot (2027-01-01)

- [Leaderboard](results/s2s/snapshots/2027-01-01/README.md) covers ten model profiles, 20 benchmarks and five capabilities. VoiceBench contributes three of the 22 scored groups.
- Overall weights are **25% Intelligence**, **20% Instruction Following**, **25% Agent / Tool Use**, **20% Full Duplex** and **10% Safety & Trustworthiness**. The weights apply only to the overall score. Within each capability, groups retain equal weight.
- [Scoring methodology](docs/methodology.md) explains how 410 core inputs yield 220 group scores and ten overall ranks. The [protocols](results/s2s/snapshots/2027-01-01/protocols/README.md) document AdvBench denominators and FDB v1.0 audio handling.
- [Model configurations](results/s2s/snapshots/2027-01-01/configuration-matrix.csv) link individual scores to protocols, subset coverage and known limits.
- [Run an evaluation](docs/s2s-runner.md) using the six-field input format, simulated examples and local aggregation. [Register a profile](docs/model-plugins.md#s2s-profiles) or [submit evaluation results](CONTRIBUTING.md).
