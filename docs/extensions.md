# Local extensions and offline checks

Python 3.10 or later is required. The bundled examples use the standard library. A normal installation puts `gigacompass` on the command line. Install `.[yaml]` for general YAML. Built-in manifests and generated templates use the JSON subset of YAML.

~~~sh
python -m pip install .
gigacompass list
gigacompass list tasks
gigacompass inspect speech-fc --task s2s
gigacompass evaluate speech-fc --example
gigacompass evaluate silence --task asr --example
gigacompass evaluate greeting --task text --example
gigacompass validate
~~~

The SpeechFC example replays three saved predictions and reports two matches. The ASR example generates 100 ms of silence and checks for an empty transcript. The text example passes no audio. Both use a deterministic fixture provider. All three results are unranked. The 20-entry S2S catalog contains benchmark plans. A catalog entry without a runner returns a clear error if invoked.

## Add a benchmark or task

~~~sh
gigacompass create benchmark small-check --task asr
gigacompass validate benchmark small-check --task asr
gigacompass list --task asr
python -m unittest discover -s tasks/asr/benchmarks/small-check/tests
~~~

Each new directory contains a README, versioned benchmark manifest, sample and expected result. The generated example uses the built-in exact-text runner. Replace the synthetic data and document the data release, selection, licensing, prompts, preparation and protocol before submitting real results. A new task only needs `tasks/<task>/task.yaml` declaring its ID, version and input modalities to use an existing runner. See [ASR](../tasks/asr/task.yaml) and [text](../tasks/text/task.yaml). Single-task listing, inspection, planning, preparation and evaluation load the selected task and shared model and provider configs. As before, `gigacompass validate` checks the entire collection even when resolving a specific entry.

### Supply a task-specific runner

Declare `"runner": "local"` and an `output` of `text` or `audio` in `tasks/<task>/benchmarks/<id>/benchmark.yaml` and place `runner.py` beside it. The runner defines `evaluate(spec, data, *, provider, replay, audio_root, limit)`. The framework passes the benchmark manifest, a JSONL path and the selected provider or replay path. Declare model requirements in `required`. Return a JSON-compatible dictionary containing `overall.errors` and `overall.missing` counts and optional `cases`. Local reports are unranked.

Discovery, validation and planning read metadata only. After reviewing the Python code, run `gigacompass evaluate <id> --task <task> --data <samples.jsonl> --provider <provider> --trust-runner`. The flag allows that runner to execute with your local permissions.

Direct `--data` with a provider passes the original file. For `prepare` or cached evaluation, each local runner record needs a unique `id`, `fields` and `target` objects, plus one WAV in `media` for audio input. See the [extension tests](../tests/test_extensions.py) for a complete offline example.

## Add a provider and register a model

~~~sh
gigacompass create provider local-demo
python -m unittest discover -s configs/providers/local-demo/tests
gigacompass list providers
~~~

The directory contains a trusted local adapter and `model.example.yaml`. Copy that file into `configs/models/local-demo.yaml` to index it. For an existing provider only a model declaration is needed. See [the offline configuration](../configs/models/offline.yaml). Use `auth.api_key_env` for the name of an environment variable. Never put credentials in manifests. Model registration records capabilities and a revision. It does not verify a remote service.

Discovery reads the installed manifests plus matching paths in the working directory. It does not import contribution code. Only run adapters you trust. To execute a generated provider, put its directory on `PYTHONPATH` and pass `--provider local-demo` or its explicit `module:Class` entry point. The request contains the public prompt, audio if present, tool schemas and previous history. References and future turns stay with the evaluator. A local adapter runs as ordinary Python with the caller's permissions.

## Register an unranked candidate

Create `results/text/submissions/greeting-check/result.json` with the following fields. Run `gigacompass validate result greeting-check --task text` and `gigacompass list results --task text`. Registration checks references and pinned versions. It never edits the published tables.

~~~json
{
  "id": "greeting-check", "version": "1", "task": "text",
  "benchmark": "greeting", "benchmark_version": "1", "protocol": "greeting-v1",
  "model": "offline", "model_version": "1", "metrics": {"accuracy": 100.0},
  "review_status": "pending", "eligible_for_leaderboard": false
}
~~~

## IDs and provenance

A collection pins one version per object kind, task namespace and ID. Use lowercase letters, digits, hyphens and underscores. Use a new ID when two versions must coexist. Conflicting and repeated declarations are errors. Static manifests use `id` and references use the corresponding ID field. The [example crosswalk](../tasks/s2s/legacy-ids.json) links the contract examples to the 203 metric rows and ten profiles of the [2027-01-01 snapshot](../results/s2s/snapshots/2027-01-01/README.md). In these examples, `legacy_row` counts data rows from one in that snapshot’s `metrics.csv`. A row identifies a metric, not a claim that an example was ranked.

| Reference | Scope | Meaning |
| --- | --- | --- |
| `task_id` | Global | Input modalities and task family |
| `benchmark_id` | Task | Dataset and evaluation recipe |
| `model_id` | Global | Model family and service identity |
| `config_id` | Global | One fixed version and routing configuration |
| `protocol_id` | Task | Evaluation conditions and scoring rules |
| `run_id` | Local execution | Resume a local evaluation or join a component to a run defined in the same example |
| `result_id` | Task | A published score for a model and scoring group |
| `release_id` | Global | A versioned set of result selections |

For a published score, start with the [configuration matrix](../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) and [record bundles](../results/s2s/records/README.md). A snapshot links the scoring inputs directly to its configurations and protocols.

The [local validation examples](../examples/contracts/) illustrate adjusted SpeechFC inputs, BBA alternatives, MultiTalkBench collection methods and a cross-configuration FDB v1.0 score. Each example defines all its own execution references. Its comparison rules apply only to that example.

## Regression checks

~~~sh
python -m unittest discover -s tests
python scripts/build.py --check
python scripts/check_install.py
~~~

The last check requires pip, setuptools 68 or newer, wheel and venv locally. It builds without an index, installs in an isolated environment and exercises both templates. It also checks five CLI outputs byte for byte against the regression fixtures. No model credentials are needed.
