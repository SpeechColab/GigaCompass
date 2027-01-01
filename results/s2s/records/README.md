# Reading a published S2S score

[Results by group](../README.md) · [Configuration matrix](../snapshots/2027-01-01/configuration-matrix.csv) · [Scoring rules](../snapshots/2027-01-01/scoring.json)

Choose a group in the results, then **View config** beside a model. A metric value links directly to its section. The matrix lists 220 scores for ten model profiles across 22 scoring groups. There are 200 model pages because VoiceBench shares one page across three groups.

The [selection index](../snapshots/2027-01-01/selections.json) pins one bundle per benchmark. Bundle version numbers identify configurations and protocols independently of the snapshot date. All 220 scores report planned, collected and scored counts for the ranked scope. Missing counts are unknown.

A missing field indicates an unavailable value. A service default applies only where the request omitted a parameter by design. A requested version without an echo does not establish the version that served the request. A rule-based metric needs no judge model.

## Configuration matrix

The 33 columns describe one **Group** and **Runner ID** per row within a release. Filter by both to find a score. The two file paths are relative to the snapshot directory.

| Columns | How to read them |
| --- | --- |
| 1–7 · Release to Core inputs | Score is the published group score. The Core inputs column shows available / required metrics, including measured zeros. |
| 8–15 · Sample unit to Exclusion reason | Planned, Valid at collection and Scored refer to the same ranked population. Sample coverage (%) is 100 × Scored / Planned. Read each subset as scored / planned. Diagnostics may overlap other subsets or use a different unit. |
| 16–23 · Requested model to Reasoning effort | Compare the requested route with the session model. A requested version can be unconfirmed. Use Page for component overrides and sampling parameters. |
| 24–30 · Scoring input to Scoring rule | Check ASR and Evaluator. A shared denominator can count pairs, questions or windows. Individual rates may have different denominators. |
| 31–33 · Notes, Page, JSON | Read comparison limits and open the full settings and per-metric details. |

A blank optional field means no separate value is provided. For example, a composite score may have no single numerator. An empty exclusion reason does not prove every sample was scored. Check the counts and Notes. **Not recorded** means unknown, **Not applicable** indicates an unused setting, and **Service default** indicates a parameter left to the service. Preserve explicit zeros and false values.

For CSV integrations, use the named setting columns in place of the combined inference summary. Read `groups[group_id].sample_accounting` for judgment counts and denominator rules, `groups[group_id].evaluation` for original collection and routing counts, and `components` for per-input overrides. Use the benchmark ID in the JSON to look up the record bundle under `records` in the selection index. Detailed counts can cover more samples than the ranking.

## What to compare

| Question | Where to look |
| --- | --- |
| Which model answered? | Inference settings include the session model, backend, voice, interaction mode, audio and sampling parameters when known. |
| Which examples counted? | Check scored / planned counts and subset exclusions. The inventory, valid inputs and scoring denominator can differ. |
| How did each metric contribute? | Follow the numbered rows in [metrics.csv](../snapshots/2027-01-01/metrics.csv). Only `Main Value` rows contribute. The [release notes](../snapshots/2027-01-01/README.md) explain direction, scaling and weights. |
| Can I reproduce the score? | Check dataset revisions, prompts, judge parameters, scoring versions and comparison notes. Blank settings and `null` mean unknown. A dash or “Not recorded” in coverage means a missing count. A measured zero still counts. |

For example, [gpt-live-1 (sol, low) on DuplexLedger](../snapshots/2027-01-01/configurations/duplex-ledger/gpt-live-1.md#subsets) has 849 valid sessions at collection and 848 in the final score. [gpt-realtime-2 on FDB v1.0](../snapshots/2027-01-01/configurations/fdb-v1/gpt-realtime-2.md) uses high effort across all three inputs. [seeduplex-1.2.6.1 on FDB v3.0](../snapshots/2027-01-01/configurations/fdb-v3/seeduplex.md) scored 64/100 with native tools. The requested version was 1.2.6.1. The service did not echo the version. Strict matching gave 55/100.

## Reading the JSON

1. [latest.json](../latest.json) points to the release. Its [selections.json](../snapshots/2027-01-01/selections.json) maps each scoring group and model to its input rows and pins the public record bundles and configuration files by checksum.
2. Open `configurations/<benchmark>/<model>.json` in that release. Read `inference`, `subsets`, `scoring` and `metrics`. For VoiceBench, scoring is specified separately for each subset. Metric keys count data rows in `metrics.csv` starting at one. The optional `observations` map uses those keys to specify counts, units, methods and estimates for diagnostic metrics. Consult the [diagnostic scopes](../snapshots/2027-01-01/protocols/README.md#reading-the-configuration-files) before comparing denominators.
3. A record bundle such as [FDB v3.0](fdb-v3/v5.json) contains configuration labels and protocols. Each component's `config_id` and `protocol_id` identify those entries. When a group combines settings, use the individual components. A diagnostic metric can point to a component without contributing to the score.
4. Inventory hashes describe candidate input lists. Check the actual scored counts separately. Dataset and base scorer versions are unavailable. The [scoring protocols](../snapshots/2027-01-01/protocols/README.md) specify the refusal matcher and startup filter separately. Current provider defaults cannot fill missing settings.

## VoiceBench metric details

[QA](../snapshots/2027-01-01/benchmarks/voicebench.md), [IFEval](../snapshots/2027-01-01/benchmarks/voicebench-ifeval.md) and [AdvBench](../snapshots/2027-01-01/benchmarks/voicebench-advbench.md) have distinct denominators. For [qwen-audio-3.1-live on AlpacaEval Full](../snapshots/2027-01-01/configurations/voicebench/qwen-audio-3.1-live.md#alpacaeval-full), 629 of 636 answers were scored. The seven excluded indices use the original zero-based ordering.

Where `scored_inputs_sha256` is available, form a list of `[index, audio_sha256]` pairs in ascending index order, skipping excluded indices. Hash the UTF-8 bytes of Python `json.dumps(pairs, sort_keys=True, separators=(",", ":"))` with SHA-256.

## Checking results

Run `python3 scripts/build.py --check` from the project root to verify the public files, metric references and generated pages offline. [Independent reproduction](../../../docs/verification.md) requires matching data, model and scorer versions. For corrections, include the snapshot, group, model, metric rows and a public example in accordance with [CONTRIBUTING.md](../../../CONTRIBUTING.md).

## Interpreting the fields

Use the configuration page for the selected group. A record bundle identifies shared settings. A page also includes scoring details and the group's `sample_accounting`. "Service default" means an omitted parameter was documented. "Not applicable" means the scoring or request path did not use the field. "Not recorded" means there is no confirmed value. A label alone can describe a profile without confirming the parameter sent to the service. When records disagree, read the note and leave the conflicting value unresolved. Current runner defaults cannot fill these gaps.


## Reading one result

Use `groups[group_id].evaluation` for the planned, valid and scored populations, scoring input, ASR, judge and source. Subsets inherit the group settings unless `overrides` specifies differences. For VoiceBench, select the group’s own `inference`. Other benchmarks use the top-level `inference`. A transcript can be the input to a judge even when the model returned audio.

The optional `routing.basis` distinguishes collected examples from scored examples. Count a pair with delegation on either track once. For gpt-live-1.2 (astra, high), `not_delegated` includes any silence in the collected set. It cannot be interpreted as a count of direct answers. A delegation and a confirmed completion receipt are counted separately. The `observations` map lists metric-specific denominators and methods, including separate diagnostic settings. The `unavailable` map records why a diagnostic has no value.
