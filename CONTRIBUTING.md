# Contributing to GigaCompass

[Project](README.md) · [Benchmark catalog](tasks/s2s/README.md) · [Release checklist](docs/release.md)

## Share reproducible evidence

Use the same criteria for every model and provider. Describe the dataset, sampling, effective model version, protocol, judge and exclusions. Identify differences that affect comparison, including changed prompts, reused measurements or mixed configurations. Label a simulation, replay or service run explicitly. Model names in examples identify compatible interfaces and do not imply endorsement.

To report a score or configuration error, include the release date, group, model, metric rows, expected and observed values, and a public reference or a minimal synthetic example. See the [configuration guide](results/s2s/records/README.md) and [result review process](docs/review.md).

## Protect contributor and participant privacy

- Review the proposed diff, generated reports, screenshots and commit metadata. Replace account identifiers, employer-specific paths, private endpoints and credentials with public examples or environment variable names.
- Use a public contributor handle if desired. To keep a personal address out of future commits, copy the exact noreply address from your GitHub email settings and set it for this clone with `git config --local user.email "<your GitHub noreply address>"`. Verify both `git var GIT_AUTHOR_IDENT` and `git var GIT_COMMITTER_IDENT` locally. These commands do not change existing commits.
- Keep original recordings, transcripts, prompts containing personal data, service logs and individual account details outside the contribution. Preserve required author credits, citations, license notices and public model identifiers.

## Maintain S2S input examples

When changing a one-command input template, generate it in an empty directory with `gigacompass template <id> --output data/s2s/<id>-demo`. Copy only its synthetic `manifest.jsonl` to `examples/<id>/`. SpeechFC uses `examples/speech-fc/standard/` to preserve its flat replay fixture. FDB v3.0 reads its example directly when generating a template. Keep audio local.

Update both benchmark guides under `tasks/s2s/benchmarks/<id>/`, including the field descriptions and the complete first JSON object. Run `python scripts/build.py` to refresh the catalog. Run `python -m unittest discover -s tests -p 'test_runner.py'` to compare every example with the CLI and validate it against the generated audio.

## Maintain S2S output examples

Run `python scripts/check_runners.py` to test every model and benchmark offline, including export, validation, local import and rejection of simulations at PR preflight. The command writes to a temporary directory. When the intended output changes, run `python scripts/check_runners.py --refresh-examples` to replace the demonstration files with fresh local simulations. Review the affected `examples/<id>/output/README.md` explanations and links before committing. Timing and dependent digests can change. Keep raw user data, audio and checkpoints out of Git.

## Propose a benchmark

1. Identify an upstream release, its authors, access terms, split, sample count and modality. Distinguish public audio, adapted text and gated material. Document any changes to audio or prompts.
2. Run `gigacompass create benchmark my-check --task s2s` from the intended project directory. Update the README and manifest, record version and input requirements, and include data access instructions.
3. Give each metric a stable local name and specify its scale, direction, denominator and coverage. Keep missing values separate from real zeros.
4. Validate the contribution offline and run its generated test. See the [extension guide](docs/extensions.md). Keep all prior scoring definitions and frozen results unchanged.

## Connect a model or provider

Use the [new model walkthrough](README.md#new-model) to register a compatible model or generate a provider. Pin the revision, document supported capabilities and test the adapter offline. See the [FDB v3.0 interface guide](docs/providers.md#custom-fdb) for request and response fields. Keep credentials, private endpoints and restricted inputs out of Git.

## Submit an evaluation result

1. Run your [chosen S2S benchmark](tasks/s2s/README.md) through aggregation using the [walkthrough](README.md#catalog), or [score existing predictions](docs/providers.md#saved-predictions) against the matching manifest. Use the [run record template](examples/run-record.json) locally to collect provenance.
2. [Export, check and locally import](README.md#submit) a separate package per benchmark, model revision and protocol. Verify the package ID, inspect disclosures and confirm redistribution rights. Simulation packages are for offline testing only.
3. Run the [PR preflight and preparation steps](docs/review.md) and submit only `submissions/s2s/<package_id>.json` in a result PR. Fill in the [PR checklist](.github/PULL_REQUEST_TEMPLATE.md) with the evidence below. Keep the run record, unreduced reports, private settings, audio, prompts and transcripts local.

| Submission | Evidence to include |
| --- | --- |
| Local measurement | Versioned configuration, public dataset revision, scorer, attempted and valid counts, and a reproducible command |
| Published reference | Source URL and table or section, model revision if known, and protocol differences |
| Reused measurement | Original run, affected metrics, reason for reuse and unaffected controls |
| Adjusted protocol | Changed inputs, affected count and comparison group. Keep the original protocol separately identifiable. |

A maintainer independent of the submission checks permission, redaction, declared versions, sampling, scoring, adjustments and comparability. Disclose relevant interests. Authors and reviewers with a conflict should request another reviewer. Missing evidence may require clarification or rejection. A valid subset can document a diagnostic result. It cannot stand in for an entire dataset.

The reviewer records a decision and rationale on the PR. There is no guaranteed review time. Request reconsideration from another maintainer on the same PR with new evidence. Report errors by linking the package ID and affected metric in an issue, leaving private material out. Submit a correction as a new package with a new ID and link the superseded one. A merge keeps the package pending. Only a separate release review can select it for a future snapshot. Preserve all [frozen results](results/s2s/README.md).

## Validate a change

Run `python scripts/check_offline.py` on trusted code with Python, pip, setuptools,
wheel and Git available locally. This checks the static build, examples, tests,
mock services, isolated wheel install, package import and preview without a provider
key. Package building never downloads dependencies. Install the build tools first.

For additive community PRs run the following in a trusted checkout. Supply full
commit IDs from the Git repository containing the two trees. Compare the trusted
base with a merge of that base and the proposed change.

~~~sh
python -m gigacompass.contributions --repo /path/to/repository "$BASE" "$MERGE"
~~~

Only regular files in new benchmark, model, provider and reduced submission paths
are accepted. Use JSON-compatible YAML for review. Existing file changes need
a separate maintainer review. Invalid references, duplicate IDs, missing sample
files, changed historical assets, suspicious secrets and inconsistent package
arithmetic fail the check. The checker reads Git objects and never imports the
proposed adapter. Its pattern checks cannot replace a disclosure review. Test new
code only after source review in an isolated environment without credentials.
For PRs touching `submissions/`, the [repository workflow](.github/workflows/pages.yml)
runs the base revision's checker with `--results-only` against the proposed merge
tree. This requires a base with the checker installed and GitHub Actions enabled.
A result PR must add exactly one new regular JSON file and leave all existing files
unchanged. A passing check does not authorize publication. The separate
[extension template](docs/contributions.yaml) is optional for additive code reviews.

Run `python scripts/check_contributions.py --output checks.json` from a trusted
checkout with Git installed. This builds six disposable local Git histories.
A benchmark, a provider with its model, and a reduced result must reach pending
review. Duplicate samples, a dangling provider and an incorrect aggregate with a
recomputed package ID must be rejected. The output records the checker digest
and tree IDs. These local checks do not trigger a hosted workflow.

- [Register tasks and providers](docs/extensions.md)
- [Plan compatibility and use an external model](docs/model-plugins.md)
- [Trial protocols and per-benchmark examples](docs/trials.md)
- [Submit and review results](docs/review.md)
- [Independent verification record](docs/verification.md)
