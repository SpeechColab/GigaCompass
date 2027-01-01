# Local batch evaluation

Each [benchmark](../tasks/s2s/benchmarks) supplies a local protocol and an executable
synthetic test. Trial commands verify data, collect or replay observations, and
aggregate them without changing a release. A local replay can check a scoring
formula while the original collection runtime, audio generation and external judge
still require separate verification.

## Files and selection

Start with authorized upstream files. Save one `records.jsonl` in each local
`data/<benchmark>/` directory. Use UTF-8 objects with a unique string `id`, input-only
`fields`, `groups` for splits, an optional `target` and ordered `media` entries.
Use relative paths and the SHA-256 of each original file. Keep all paths inside
the dataset, excluding symlinks. The AudioMC variant accepts the upstream turn filenames.
Use one row per selected trial. Record the split, seed, version, actual system prompt,
preprocessing and judge revision with your local run. Preserve input audio bytes
and use an adapter for decoding the codec. Never include answer keys in input fields.

```json
{"id":"item-1","fields":{"prompt":"Answer the question."},"groups":{"subset":"BBA"},"target":{"answer":"B"},"media":[{"path":"audio/item-1.wav","sha256":"replace-with-file-digest"}]}
```

Use `trial NAME --data ... --check-data` to check IDs, task fields and supplied media.
Use `--predictions grades.jsonl` to replay observations from an authorized run. A grade
has the same `id` and task fields in the benchmark guide. A technical error record
contains `error`. A missing ID reduces coverage. Valid zeros stay in the denominator.
Optional `judge` metadata must be consistent within a run. Split mixed protocols
into different files before comparing them. Output files must be new.
Use `--predictions report.json` to replay a saved report against identical inputs.
The output contains normalized predictions. Treat it as private.

For prepared recordings, see [batch collection and offline judgment](collection.md).

## Bring your own adapter

Use `--provider trusted_module:Adapter` in place of `--predictions`. Only import
trusted code. For most measurement tasks implement these two methods.

- `collect(benchmark, sample_id, input_fields, paths)` runs your model or session
  with verified input paths in source order. Handle concurrent playback, network
  responses, timeouts, tool calls and transcripts in this method.
- `assess(benchmark, prediction, target, groups)` produces one structured grade as
  documented per task. Grading occurs after inference. Keep any external judge,
  model and scoring version explicit.

SpeechFC and FDB v3 use `generate(request)`. AudioMC adds per-dialogue assessment.
FDB v1.5 expects `paired(prompt, paths, schedule)`. The tau-Voice simulator
uses `respond` and `reward`. For registered trial plugins, declare the boolean
capability `trial_` followed by the benchmark ID with hyphens replaced by underscores
on both the provider and model manifests, along with applicable modality and tool
capabilities. Live diagnostic providers remain scoped to their existing commands.
External adapters may contact services. The synthetic and saved-prediction commands
do not need API access.

The shared code checks collection interfaces and computes local aggregates. It does
not ship private recordings, access-controlled evaluators, original model services,
or unverified replicas of upstream judges. No trial automatically enters a ranking.
