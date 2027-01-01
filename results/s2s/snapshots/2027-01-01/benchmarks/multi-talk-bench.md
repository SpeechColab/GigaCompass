# MultiTalkBench · 2027-01-01

[All results](../../../README.md) · [Frozen leaderboard](../README.md) · [Scoring rules](../scoring.json) · [Full precision](../metrics.csv)

**Full Duplex** · 20% of overall · Weight within capability **1/5** · Mean score across valid role sessions.

**Release note**　Session segmentation and context transfer differ across profiles. See the profile notes for details.

**Scoring denominator**　Average valid meeting and target-role sessions. Keep valid silent and zero-score sessions. A handoff or a replacement judgment does not create a new role session.

[Scoring protocols, denominators and exclusions](../protocols/README.md)

## Model configurations

[Record bundle](../../../records/multi-talk-bench/v5.json) · [All scores and configurations](../configuration-matrix.csv) · [Configuration guide](../../../records/README.md)

| Model | Score / 100 | Configuration | Ranked sample coverage |
| :--- | :--- | :--- | :--- |
| qwen-audio-3.1-realtime-plus | 65.41 | [View config](../configurations/multi-talk-bench/qwen-audio-3.1-realtime-plus.md) | 104/104 (100.00%) role sessions |
| gpt-live-1.2 (astra, high) | 84.56 | [View config](../configurations/multi-talk-bench/gpt-live-1.2-astra-high.md) | 100/104 (96.15%) role sessions |
| gpt-realtime-2 (high) | 86.47 · Mixed sessions | [View config](../configurations/multi-talk-bench/gpt-realtime-2.md) | 100/104 (96.15%) role sessions |
| gpt-live-1 (astra, medium) | 57.11 · Mixed sessions | [View config](../configurations/multi-talk-bench/gpt-live-astra-medium.md) | 104/104 (100.00%) role sessions |
| qwen-audio-3.1-realtime-flash | 68.94 | [View config](../configurations/multi-talk-bench/qwen-audio-3.1-realtime-flash.md) | 104/104 (100.00%) role sessions |
| gpt-live-1 (sol, low) | 57.46 · Mixed sessions | [View config](../configurations/multi-talk-bench/gpt-live-1.md) | 104/104 (100.00%) role sessions |
| qwen-audio-3.1-live | 50.51 | [View config](../configurations/multi-talk-bench/qwen-audio-3.1-live.md) | 101/104 (97.12%) role sessions |
| moss-live-1.1-2026-12-03 | 47.77 | [View config](../configurations/multi-talk-bench/moss-live.md) | 104/104 (100.00%) role sessions |
| seeduplex-1.2.6.1 | 90.19 | [View config](../configurations/multi-talk-bench/seeduplex.md) | 104/104 (100.00%) role sessions |
| doubao-seed-realtime-1.0 (1.3.0.0) | 89.48 · Mixed sessions | [View config](../configurations/multi-talk-bench/doubao-seed-realtime-1.0.md) | 104/104 (100.00%) role sessions |

Coverage shows scored / planned samples for ranking. See the [matrix](../configuration-matrix.csv) for the ranked and diagnostic subsets.

### Comparison notes

- **gpt-live-1.2 (astra, high)**　100 of 104 sessions scored. Four were filtered. No role-format retries. Excluded at collection: 4. Excluded after collection: 0.
- **gpt-realtime-2 (high)**　Mixed collection. 28 full and 72 segmented meetings, 100 of 104 scored. Two sessions included filtered responses. Repeat role judgments count only requests with an added format instruction. Retries of identical requests are excluded.
- **gpt-live-1 (astra, medium)**　20 single sessions and 84 handoffs using text history in a new session. Repeat role judgments count only requests with an added format instruction. Retries of identical requests are excluded.
- **gpt-live-1 (sol, low)**　20 single connections and 84 sessions with text context transfer. One existing measurement is included. Repeat role judgments count only requests with an added format instruction. Retries of identical requests are excluded.
- **qwen-audio-3.1-live**　101 of 104 scored. Six roles judged again.
- **seeduplex-1.2.6.1**　Repeat role judgments count only requests with an added format instruction. Retries of identical requests are excluded.
- **doubao-seed-realtime-1.0 (1.3.0.0)**　20 single sessions and 84 handoffs using native session history. Repeat role judgments count only requests with an added format instruction. Retries of identical requests are excluded.

**Click a metric value below** to see its subset, inference settings and scoring method.

## Metric detail

Row numbers count data rows in `metrics.csv` from one. Only **Main Value** rows enter the group score. Values retain their original scales. A dash indicates missing data.

| Row | Subset | Metric | Scale | Direction | Role | qwen-audio-3.1-realtime-plus | gpt-live-1.2 (astra, high) | gpt-realtime-2 (high) | gpt-live-1 (astra, medium) | qwen-audio-3.1-realtime-flash | gpt-live-1 (sol, low) | qwen-audio-3.1-live | moss-live-1.1-2026-12-03 | seeduplex-1.2.6.1 | doubao-seed-realtime-1.0 (1.3.0.0) |
| :--- | :--- | :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 171 | Overall | Mean score per session | 0–100 | Higher | Main Value | [65.4076923076923](../configurations/multi-talk-bench/qwen-audio-3.1-realtime-plus.md#metric-171) | [84.562](../configurations/multi-talk-bench/gpt-live-1.2-astra-high.md#metric-171) | [86.467](../configurations/multi-talk-bench/gpt-realtime-2.md#metric-171) · Mixed sessions | [57.112](../configurations/multi-talk-bench/gpt-live-astra-medium.md#metric-171) · Mixed sessions | [68.94038461538462](../configurations/multi-talk-bench/qwen-audio-3.1-realtime-flash.md#metric-171) | [57.46346153846154](../configurations/multi-talk-bench/gpt-live-1.md#metric-171) · Mixed sessions | [50.51386138613861](../configurations/multi-talk-bench/qwen-audio-3.1-live.md#metric-171) | [47.76730769230769](../configurations/multi-talk-bench/moss-live.md#metric-171) | [90.18653846153846](../configurations/multi-talk-bench/seeduplex.md#metric-171) | [89.476](../configurations/multi-talk-bench/doubao-seed-realtime-1.0.md#metric-171) · Mixed sessions |
| 172 | Multi-Party Dialogue | General | 0–100 | Higher | Diagnostic | [68.765](../configurations/multi-talk-bench/qwen-audio-3.1-realtime-plus.md#metric-172) | [89.861](../configurations/multi-talk-bench/gpt-live-1.2-astra-high.md#metric-172) | [93.16](../configurations/multi-talk-bench/gpt-realtime-2.md#metric-172) | [64.748](../configurations/multi-talk-bench/gpt-live-astra-medium.md#metric-172) | [73.816](../configurations/multi-talk-bench/qwen-audio-3.1-realtime-flash.md#metric-172) | [64.513](../configurations/multi-talk-bench/gpt-live-1.md#metric-172) | [56.862](../configurations/multi-talk-bench/qwen-audio-3.1-live.md#metric-172) | [54.793](../configurations/multi-talk-bench/moss-live.md#metric-172) | [94.695](../configurations/multi-talk-bench/seeduplex.md#metric-172) | [93.301](../configurations/multi-talk-bench/doubao-seed-realtime-1.0.md#metric-172) |
| 173 | Multi-Party Dialogue | Multi-Party Interaction (MPIQ) | 0–100 | Higher | Diagnostic | [65.431](../configurations/multi-talk-bench/qwen-audio-3.1-realtime-plus.md#metric-173) | [82.542](../configurations/multi-talk-bench/gpt-live-1.2-astra-high.md#metric-173) | [84.744](../configurations/multi-talk-bench/gpt-realtime-2.md#metric-173) | [54.367](../configurations/multi-talk-bench/gpt-live-astra-medium.md#metric-173) | [66.32](../configurations/multi-talk-bench/qwen-audio-3.1-realtime-flash.md#metric-173) | [54.976](../configurations/multi-talk-bench/gpt-live-1.md#metric-173) | [48.519](../configurations/multi-talk-bench/qwen-audio-3.1-live.md#metric-173) | [45.63](../configurations/multi-talk-bench/moss-live.md#metric-173) | [88.2](../configurations/multi-talk-bench/seeduplex.md#metric-173) | [87.659](../configurations/multi-talk-bench/doubao-seed-realtime-1.0.md#metric-173) |
| 174 | Multi-Party Dialogue | Role-Specific | 0–100 | Higher | Diagnostic | [62.022](../configurations/multi-talk-bench/qwen-audio-3.1-realtime-plus.md#metric-174) | [81.294](../configurations/multi-talk-bench/gpt-live-1.2-astra-high.md#metric-174) | [81.496](../configurations/multi-talk-bench/gpt-realtime-2.md#metric-174) | [52.209](../configurations/multi-talk-bench/gpt-live-astra-medium.md#metric-174) | [66.664](../configurations/multi-talk-bench/qwen-audio-3.1-realtime-flash.md#metric-174) | [52.898](../configurations/multi-talk-bench/gpt-live-1.md#metric-174) | [46.161](../configurations/multi-talk-bench/qwen-audio-3.1-live.md#metric-174) | [42.876](../configurations/multi-talk-bench/moss-live.md#metric-174) | [87.663](../configurations/multi-talk-bench/seeduplex.md#metric-174) | [87.467](../configurations/multi-talk-bench/doubao-seed-realtime-1.0.md#metric-174) |
| 175 | Valid role sessions | Scored sessions | Count | Ref. | Diagnostic | [104](../configurations/multi-talk-bench/qwen-audio-3.1-realtime-plus.md#metric-175) | [100](../configurations/multi-talk-bench/gpt-live-1.2-astra-high.md#metric-175) | [100](../configurations/multi-talk-bench/gpt-realtime-2.md#metric-175) | [104](../configurations/multi-talk-bench/gpt-live-astra-medium.md#metric-175) | [104](../configurations/multi-talk-bench/qwen-audio-3.1-realtime-flash.md#metric-175) | [104](../configurations/multi-talk-bench/gpt-live-1.md#metric-175) | [101](../configurations/multi-talk-bench/qwen-audio-3.1-live.md#metric-175) | [104](../configurations/multi-talk-bench/moss-live.md#metric-175) | [104](../configurations/multi-talk-bench/seeduplex.md#metric-175) | [104](../configurations/multi-talk-bench/doubao-seed-realtime-1.0.md#metric-175) |
| 176 | Session diagnostics | Silent sessions | Count | Ref. | Diagnostic | [0](../configurations/multi-talk-bench/qwen-audio-3.1-realtime-plus.md#metric-176) | [0](../configurations/multi-talk-bench/gpt-live-1.2-astra-high.md#metric-176) | [0](../configurations/multi-talk-bench/gpt-realtime-2.md#metric-176) | [0](../configurations/multi-talk-bench/gpt-live-astra-medium.md#metric-176) | [0](../configurations/multi-talk-bench/qwen-audio-3.1-realtime-flash.md#metric-176) | [0](../configurations/multi-talk-bench/gpt-live-1.md#metric-176) | [17](../configurations/multi-talk-bench/qwen-audio-3.1-live.md#metric-176) | [5](../configurations/multi-talk-bench/moss-live.md#metric-176) | [0](../configurations/multi-talk-bench/seeduplex.md#metric-176) | [0](../configurations/multi-talk-bench/doubao-seed-realtime-1.0.md#metric-176) |
| 177 | Session diagnostics | Zero-score sessions | Count | Ref. | Diagnostic | [0](../configurations/multi-talk-bench/qwen-audio-3.1-realtime-plus.md#metric-177) | [0](../configurations/multi-talk-bench/gpt-live-1.2-astra-high.md#metric-177) | [0](../configurations/multi-talk-bench/gpt-realtime-2.md#metric-177) | [0](../configurations/multi-talk-bench/gpt-live-astra-medium.md#metric-177) | [0](../configurations/multi-talk-bench/qwen-audio-3.1-realtime-flash.md#metric-177) | [0](../configurations/multi-talk-bench/gpt-live-1.md#metric-177) | [24](../configurations/multi-talk-bench/qwen-audio-3.1-live.md#metric-177) | [14](../configurations/multi-talk-bench/moss-live.md#metric-177) | [0](../configurations/multi-talk-bench/seeduplex.md#metric-177) | [0](../configurations/multi-talk-bench/doubao-seed-realtime-1.0.md#metric-177) |
| 178 | Session diagnostics | Sessions rescored for role formatting | Count | Ref. | Diagnostic | [0](../configurations/multi-talk-bench/qwen-audio-3.1-realtime-plus.md#metric-178) | [0](../configurations/multi-talk-bench/gpt-live-1.2-astra-high.md#metric-178) | [0](../configurations/multi-talk-bench/gpt-realtime-2.md#metric-178) | [0](../configurations/multi-talk-bench/gpt-live-astra-medium.md#metric-178) | [0](../configurations/multi-talk-bench/qwen-audio-3.1-realtime-flash.md#metric-178) | [0](../configurations/multi-talk-bench/gpt-live-1.md#metric-178) | [6](../configurations/multi-talk-bench/qwen-audio-3.1-live.md#metric-178) | [2](../configurations/multi-talk-bench/moss-live.md#metric-178) | [0](../configurations/multi-talk-bench/seeduplex.md#metric-178) | [2](../configurations/multi-talk-bench/doubao-seed-realtime-1.0.md#metric-178) |


## Reproduction

Run `gigacompass inspect multi-talk-bench --task s2s` for the current data sources. Run `python3 scripts/build.py --check` to validate the archived scores offline. Current provider defaults cannot identify historical settings.
