# Release readiness

[Project](../README.md) · [Current scoring rules](../results/s2s/snapshots/2027-01-01/README.md) · [Methodology](methodology.md) · [Contributions](../CONTRIBUTING.md)

Review each release against the same criteria for all benchmarks, providers and contributors. Label what was checked offline, which services were exercised, and what an independent reviewer reproduced. A score in the historical snapshot does not certify present-day service access.

## Verification scope

| Area | Included | What independent reproduction also requires |
| --- | --- | --- |
| Discovery | Source links and an evaluation plan for each S2S entry | Pin exact revisions, sample lists, access terms and adapted audio availability |
| Results | Group scores, model settings and subset counts | Confirm unknown parameters and the comparability of results |
| Arithmetic | Recompute the pinned groups, capabilities, ranks and weighted totals | Independent per-example regrading |
| Execution | 20 benchmarks × ten profiles in offline simulation | Verify services, official judges, simulators and controlled timing per protocol |
| Participation | Contribution guide, data-only checks and pending packages | Independent review of the proposed data, adapter and scoring rules |

## Public disclosure checklist

- Use public project names and upstream citations. Keep service names only where they identify a model, endpoint, protocol or observed setting. Avoid claims of provider endorsement.
- Check the proposed diff, configuration defaults, committed examples, generated Markdown and JSON, exported CSVs, the full HTML payload, screenshots and package contents. Exclude personal contact details, private infrastructure, keys, account IDs and participant data.
- Review commit author and committer metadata separately from files. See [contributor privacy](../CONTRIBUTING.md#protect-contributor-and-participant-privacy). A change to local Git configuration only applies to future commits.
- Check that each public dataset, model revision, audio adaptation and metric can be described and shared at the stated level. Keep any unresolved attribution visible. Publish only evidence that can be redistributed.
- Apply the same scoring rules to comparable runs. Document partial coverage, exclusions, changed audio, retries and reused settings in the [model configurations](../results/s2s/records/README.md). Publish only the details needed to interpret or reproduce a score.

## Verify an example

Start with [FDB v3.0](../tasks/s2s/benchmarks/fdb-v3/README.md). Use the [offline walkthrough](s2s-runner.md) to validate input, simulated inference, scoring and aggregation. Compare the example output with the expected local results. For independent service verification, record the [protocol and scope](verification.md), including the difference between strict tool matching and semantic judging.

## Before tagging a snapshot

- Review the [run records](../examples/run-record.json), source labels and denominator choices. Only label a benchmark as rerunnable after an independent run from a clean checkout.
- Confirm the disclosure scope for the CSV, README, screenshots, generated HTML, downloads and Git history. The offline page embeds the complete matrix even when filters hide rows.
- Verify upstream access and attribution, check the [project license](../LICENSE) and third-party terms, and review the bundled font notice. Avoid redistributing datasets by default.
- Rebuild, run tests, check links and test both languages. Review any change in scoring rules or model scope before publishing.
- Record the version, source date and change summary in the [change log](../CHANGELOG.md). Keep published snapshots immutable when adding a new release.

## Preview the offline leaderboard

The [page sources](../web/) and the selected snapshot determine the standalone HTML. Run `python3 scripts/leaderboard.py > preview.html` to preview it locally. The renderer reads the published ranks, scores, required inputs and model configurations. Test filtered views, downloads and the path from a metric to its configuration. A preview does not modify a release.

When preparing a new snapshot, render its HTML and capture the preview before computing the manifest. Run `python3 scripts/build.py` to generate both `index.html` and `site/index.html`. Commit both files with the snapshot. Run `python3 scripts/build.py --check` to confirm that both match the frozen page byte for byte.

## Publish the leaderboard on GitHub Pages

The [project homepage](https://speechcolab.github.io/GigaCompass/) and the [existing /site/ link](https://speechcolab.github.io/GigaCompass/site/) serve the same self-contained leaderboard. Review the full HTML before publishing. It contains the results matrix, protocol notes and model configuration JSON, even when a filter hides them.

### Publish from a branch

With **Settings → Pages → Deploy from a branch** set to `main` and `/ (root)`, GitHub Pages publishes the committed files after a merge. The root `index.html` serves the leaderboard while GitHub displays the README on the repository page. This mode publishes other eligible files in the source directory too. The workflow variable below only controls the alternative Actions deployment.

### Publish only the leaderboard with GitHub Actions

The [Publish leaderboard workflow](../.github/workflows/pages.yml) stages the same verified page at both paths.

#### Check a release without publishing

Once the workflow is on `main`, open **Actions → Publish leaderboard → Run workflow**. Select `main`, leave the publication checkbox clear and run the workflow. It verifies the committed outputs and runs the tests without uploading a Pages artifact. This check works before Pages is enabled.

#### Deploy a reviewed release

1. After approval, have a repository administrator select **Settings → Pages → Build and deployment → Source → GitHub Actions**. Keep the repository visibility unchanged unless a separate review approves opening the repository and its history.
2. Open **Actions → Publish leaderboard → Run workflow**, select `main` and check the publication box. Confirm that the selected revision is approved, then run the workflow.
3. Open the URL reported by the `github-pages` environment. Compare the profile names, totals and ranks with the [frozen table](../results/s2s/snapshots/2027-01-01/overall.csv). Check the configuration for a benchmark score and a raw metric. Test CSV and JSON downloads from all four sections. The README links to the snapshot so the scores are available before deployment.

#### Optional automatic updates

To publish future reviewed site changes on `main`, set the repository variable `GIGACOMPASS_AUTO_DEPLOY` to `true` under **Settings → Secrets and variables → Actions → Variables**. Leave it unset for manual releases. Removing it stops automatic deployments and leaves the existing site online.

For each update, run `python3 scripts/build.py` and commit the generated files with the source changes. The workflow checks them against the inputs and stops if a file is stale. Pull requests run the read-only build, test suite, 200 simulations and historical score checks. Changes on main to release inputs, including files under `results/s2s/`, also run verification even with automatic deployment disabled. A separate job stages the page only after successful checks on main and an explicit publish request or an enabled automatic push. PRs cannot stage or deploy the site.
