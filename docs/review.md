# Offline submissions and score review

Run in a checkout with Python 3.10+. The examples use no model credentials. Use a new
directory for each trial. Never add the raw trial, private configuration, credentials,
input manifest or model transcripts to a contribution.

## From any completed S2S run to a PR

All 20 [benchmarks](../tasks/s2s/README.md) support directory export. For each benchmark the catalog links to a simulation with the selected cases, observations, judgments, scores, aggregation and a ready-to-check `package.json`. These display folders omit local checkpoints and audio. To practise without generating a run, use `gigacompass check examples/voicebench/output/package.json` followed by `gigacompass import examples/voicebench/output/package.json`. Both commands work offline.

Use the [two-case quickstart](../README.md#catalog) to practise the local steps. For an actual contribution, substitute a complete provider run or a replay of authorized recorded measurements. No service calls are made by these commands. Run them from the root of a clean contribution branch.

~~~sh
set -e
RUN=runs/s2s/fdb-v3/gpt-live-1/demo
ID=$(gigacompass export --run "$RUN")
PACKAGE="runs/exports/$ID.json"
gigacompass check "$PACKAGE"
gigacompass import "$PACKAGE"
~~~

1. **Export** requires the whole run directory. It verifies the selected samples, config binding, observation and judge checkpoints, referenced response audio hashes, the three case logs and `aggregation/summary.json`. It recomputes scores offline and never resumes a run. Restore missing files or finish the original run separately. A genuine failed answer can score zero. An incomplete selection cannot be exported. A complete `--limit` selection is a subset, with `settings.available` giving the size of the input list.
2. **Check** validates the model registration, revision, protocol, allowed fields, hashed IDs, adjustments and package ID. It recomputes coverage and metrics from reduced cases. **Import** repeats validation and writes `runs/pending/<ID>.json`. Repeating it with the same package reuses the file. Conflicting content fails. To inspect a package received elsewhere, start at `gigacompass check FILE`. The printed ID identifies it.
3. **Stop here for simulations.** The demo has two valid cases and simulated Pass@1 of 0.5. Simulated collection replays retain their simulation label. Neither simulations nor the offline fixture model qualify for PR preparation.

New runs use `s2s-run-2`. Their `settings.profile` holds the effective public parameters and a separate `profile_sha256`. Checks compare these with the trusted registration. Staged collections use `s2s-trial-2` with the same profile at the top level. Older v1 packages remain readable with their matching legacy registrations. Submit a new profile separately before proposing its measurements.

The one-command package retains model and provider identifiers, protocol, dataset and selected-manifest digests, configuration and source digests, reduced cases, coverage, metrics and adjustment counts. FDB v3.0 preserves separate simulated and semantic Pass@1 fields. The other runners retain `group_scores_100`, `groups_complete` and `missing_groups` alongside native `metrics`. Validation recomputes these from the reduced cases, with sensitive group names hashed. A complete selection can still lack a required subset, a pair or a nonzero denominator. Missing scores stay null. See the [VoiceBench example](../examples/voicebench/output/README.md) for three independent groups.

For new runs, settings describe the provider, versioned scorer, delegation setting, judge and relevant ASR or tool settings. For recorded replays the original scorer is retained and judge details are represented by digests. A replay of simulated data is still a simulation. For a system evaluation pass `--mode system` to export. Disclose changes with `--adjustments counts.json`. Do not put private details in this file.

### Prepare a measured result for review

Repeat the local steps above using your measured run. Inspect its package and confirm sharing rights. On a new branch based on the intended upstream revision, run the following with the **new** ID. The PR checks deliberately reject the demo.

~~~sh
set -e
gigacompass check "$PACKAGE" --for-pr
FILE=$(gigacompass prepare-pr "$ID")
git add -- "$FILE"
git diff --cached --stat
~~~

`prepare-pr` rechecks the pending copy against the installed registry. It writes `submissions/s2s/<ID>.json` without changing Git, contacting GitHub or opening a PR. Use a separate reviewed change for an unregistered model. If the staged diff shows exactly one new package, inspect the file and confirm that `origin` points to your fork. Then commit and push the dedicated branch.

~~~sh
git diff --cached -- "$FILE"
git commit -m "Submit S2S measurement for review"
git push -u origin HEAD
~~~

On GitHub choose **Compare & pull request** and select the upstream branch with the checker installed as the base. Fill out the [template](../.github/PULL_REQUEST_TEMPLATE.md) and follow the [review and correction policy](../CONTRIBUTING.md). Include no raw run files or secrets. The PR workflow checks the entire change, including unrelated files, against the base revision.

A passing check establishes consistency of the shared values. It cannot authenticate service calls or prove permission. Both local and merged packages remain `pending` and `eligible_for_leaderboard=false`. The frozen leaderboard does not load them.

## Reproduce a staged submission

~~~sh
mkdir -p runs/tutorial
python -m gigacompass trial voicebench --example --output runs/tutorial/private.json
python -m gigacompass.submissions export runs/tutorial/private.json --model offline \
  --config configs/models/offline.yaml --mode native --output runs/tutorial/package.json
python -m gigacompass.submissions check runs/tutorial/package.json
python -m gigacompass.submissions import runs/tutorial/package.json --inbox runs/tutorial/pending
~~~

This seven-split example uses synthetic observations. A second import of the same ID
returns the existing file. The content hash covers the source report digest, model
revision, mode, configuration digest, trial protocol, manifest digest, adjustments,
reduced observations, coverage and metrics. Adjustments can be supplied with
`--adjustments counts.json`, for example `{"retried":2,"audio":1}`. Counts may overlap.
Use explicit identifiers for new model configurations. An imported replay has a
self-declared model. Hashes demonstrate consistency only. Review provenance, access
rights and redaction independently. Pseudonymous IDs may still be linkable. Never
use a hash as evidence of consent or permission.

Only the reduced package is eligible for submission under
`submissions/s2s/<package_id>.json` after manual disclosure review. Local imports are
pending. A reviewer can recompute aggregates without a provider or raw audio. The
package cannot prove who produced a judgment or reconstruct deleted predictions.
It does not authorize promotion. The older catalog result format remains available
for registering draft metadata in [extensions](extensions.md).

## Recompute a review site

~~~sh
python -m gigacompass.candidate --output runs/tutorial/review
~~~

Open `runs/tutorial/review/index.html`. The command checks the locked hash list and
each file in the [frozen manifest](../results/s2s/snapshots/2027-01-01/SHA256SUMS), aligns 41 core inputs, and verifies each historical group,
capability, total and rank. **Published scores** opens first. It reports whether the 22 groups per profile, capability scores, totals and ranks match the published edition. FDB v1.0 reverses only Candor Pause. **Score details** shows the inputs and comparison notes.

`missing-inputs.csv` indexes the data rows of `metrics.csv` from one. All 410 required inputs are available, so the file contains only its header. This check excludes blank diagnostics. It cannot establish per-example coverage or independent reproduction.

Use **Candidate review** to assess new submissions separately. This view can be empty when no submissions have been provided. Missing inputs propagate upward without changing weights. A measured zero counts.

## Review a separate version

A maintainer starts with the generated `policy.json`. Select a new version, comparison
group, mode, model list, capabilities and group weights. Each group declares an
ordered set of globally unique input row numbers, dataset, protocol and scorer digests,
and a `primary` mapping from model name to preselected configuration digest. Freeze it
before evaluation. Record changes in `changes.json` and check remeasurement requirements.
Do not select the best result after seeing scores.

The review file is an object with a `records` list. For each reviewed observation use
the fields in [the synthetic review tests](../tests/test_release.py). Record the
canonical policy hash, distinct evidence digest, model, group, comparison, mode,
configuration, dataset, protocol, scorer, flags, valid and planned counts, a map
from input number to aligned percentage or null, and the review decision. A reviewer
must reconcile aligned values with source evidence and check any adjustments first.
Reports marked reference, provisional or excluded cannot enter Standard. Duplicate
eligible primaries fail. Only complete coverage with one matched verified primary
per group qualifies. Flag letters document facts and do not grant eligibility.

A separate reviewer computes the approved digest over `{"policy": policy, "records":
records}` with `gigacompass.datasets.fingerprint`. Pass `--policy POLICY --review REVIEW
--approved-digest HASH` to the candidate command. The digest detects later edits.
It is not an identity signature. Access control and explicit release approval remain
the maintainer's responsibility. No command reads pending results into a ranking,
publishes a website or alters the existing snapshot.
