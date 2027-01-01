# Independent reproduction record

This is a blank template. Full independent reproduction of the January 1 release
has not yet been verified. [Choose the right check](s2s-runner.md#verification)
before starting. State which cases, model versions, protocols and tolerances were
agreed before the run. Report small live checks separately from full comparisons.

Use a clean host with a reviewer who did not implement the adapter. Record exceptions
and failures as well as successes. Keep the full record local. Share only the evidence needed to verify the run.
Omit identifying details about reviewers and their employers.

| Field | Reviewer entry |
| --- | --- |
| Review date, scope and independence from the implementation | |
| Checkout commit and wheel digest | |
| Operating system, Python and dependency versions | |
| Data origin, terms, revision, split, hashes and skipped IDs | |
| Model revision, mode, provider and tool delegation | |
| Protocol, preparation, prompt, audio, timing and runner versions | |
| Judge, ASR, rubric and calibration | |
| Commands, expected values and observed differences | |
| Counts for planned, valid, errors, retries, reused and excluded | |
| Evidence digests, privacy review and remaining blockers | |
| Reproduction scope and review decision | |

1. Use a trusted checkout with Git installed and run
   `python scripts/check_offline.py --matrix matrix.csv --runner-matrix runner.csv`. Use new CSV paths.
   Preserve the log including the wheel SHA256. Verify the installed CLI
   from a new directory. Expect 200 simulated pairs across 20 audio benchmarks
   and ten model profiles. Every row
   should have `origin=simulation`, `review_status=pending` and
   `eligible_for_leaderboard=False`. Run `python scripts/check_execution.py routes.csv`
   separately. Expect the same 200 pairs in rehearsal mode. Confirm that a missing judgment never
   receives credit. The three matrices cover the same pairs. Count each benchmark and profile combination once.
2. Follow [the three contribution examples](../CONTRIBUTING.md). Record what
   needed clarification. Check that pending results have no effect on rankings.
   Attach the local pending and rejection evidence from
   `python scripts/check_contributions.py --output checks.json`. Record any
   hosted workflow runs and external reviews separately.
3. Verify the [local snapshot review](review.md), then verify access to the
   authorized evaluation material. Review permissions for the dataset, derived
   audio, third-party tools, model identifiers and redistribution of numbers.
4. For an authorized service evaluation start with a single FDB v3.0 example.
   Record the exact protocol, audio and model, billing, callback events and
   latency. Distinguish strict calls from semantic judgments. Stop if permission,
   required data or an appropriate judge is missing.
5. Report the exact scope tested. A simulated result, a diagnostic request, a full
   run and independent end-to-end reproduction must be recorded separately.
   Do not attach secrets, user audio, personal data or internal service addresses.

Treat the website, embedded data, README, CSV downloads, snapshots and Git history
as separate disclosure surfaces. A maintainer must approve each intended public
surface and archive the decision, known exceptions and permitted release version.
