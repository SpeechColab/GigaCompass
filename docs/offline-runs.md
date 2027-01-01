# Offline diagnostics, recovery and rescoring

[First run](first-run.md) · [Model profiles](duplex-providers.md) · [Provider adapters](providers.md)

The simulated path exercises the ten registered S2S profiles using local event streams, synthetic silence and the FDB v3 tool schema. It needs Python 3.10+ on a POSIX system with file locking. It requires no account, optional packages or downloaded benchmark. The real single-record probe is a separate command. **Keep `--simulate` on diagnostic evaluation commands.**

## One command for all ten profiles

From the source checkout, choose a new directory for each suite.

```sh
python3 scripts/check_workflows.py runs/synthetic-suite
python3 scripts/check_providers.py
```

The first command clears credentials, blocks socket connections and DNS, prepares one two-case dataset, reuses the verified cache across models and checks each report. It saves a `matrix.json` and individual run directories. The local service always calls `clock` with Tokyo, even for the Paris input. Expect two valid attempts, one correct and one valid zero per model. None of these numbers measure model quality. The second command includes failure and interruption tests.

## Use the installed CLI

Choose unique run IDs under the same runs root. Use a separate data revision for your own recordings. These commands use fixtures only.

```sh
gigacompass evaluate --simulate --model gpt-live-1 --benchmark fdb-v3 --example --revision mini --run original
gigacompass verify --run original
gigacompass report --run original
gigacompass resume --run original
gigacompass score --run original --save second --judge-version v2 --rubric names
gigacompass report --run second
```

The exact rubric compares the multiset of function names and JSON arguments, including multiplicity. The diagnostic `names` rubric compares names and multiplicity alone. It yields 2/2 on the same predictions. Score always creates a new child directory. The original judgments, event traces, output audio and predictions remain available. There is no automatic score publication.

For separate inference and scoring or a simulated Seed delegated route, use the prepared dataset from the first command.

```sh
gigacompass infer --simulate --offline --model seeduplex --delegate --benchmark fdb-v3 --revision mini --run collected
gigacompass score --run collected --save strict
gigacompass verify --run strict
```

With no cached input, use `--example` or the local [FDB record format](../tasks/s2s/benchmarks/fdb-v3/README.md) with `--source-dir` and a new revision. The service still returns a fixed synthetic tool call. Remote data URLs are disabled on this path. Use `--data-root` to select a cache and `--runs-root` on every command to select a different run tree.

## Recovery and evidence

Each run has its own directory under `runs/s2s/fdb-v3/<model>/<run-id>/`. Keep these files private. WAV files, local prompts and labels may be sensitive.

- `identity.json`, `config.yaml` (JSON syntax), `environment.json`, `data_manifest.json`, `samples.jsonl` and `inputs/` capture configuration, package fingerprint, source revision, selection and input bytes. No environment dump or credential is stored.
- `checkpoints/` records begin and end events atomically for each attempt. After interruption, resume with the same code and environment. It verifies the selection and committed files, skips completed units and records an interrupted attempt before restarting its whole unit. The file lock prevents concurrent writers. Set `--retries` to 0–3 at creation, default 1. Only interruption, connection and timeout failures consume this retry budget. A wrong answer never triggers a retry.
- `attempts.jsonl`, `predictions.jsonl`, `audio/`, `events/` and `failures.jsonl` preserve history and distinguish collected responses from failed requests. Only one prediction per unit is adopted. Unfinished scoring can reuse successful stage checkpoints in `cache/`.
- `transcripts.jsonl` and `judgments.jsonl` capture parsed stage results, configuration and cache keys. `adjustments.jsonl` is empty for these unchanged fixtures. A service failure or invalid judgment marks the run incomplete, sets accuracy to null and returns a nonzero exit. Valid zeros remain in the denominator. An inference-only run has no final score.
- `scores.json`, `summary.json` and `report.md` give per-item, group and overall results. `run.json` is written last and records output digests. `verify` checks stored data integrity. It does not authenticate the producer or certify a submission.

## Optional Python scoring plugins

The CLI uses a transcript fixture, optional local delegation and a deterministic binary judge. It performs no speech recognition or semantic judgment. [Pipeline](../gigacompass/auxiliary.py) accepts trusted Python callables and parser functions directly. No dynamic imports are read from saved reports. Inference receives only audio, prompt, tools and ID. Only the judge receives the expected calls. The optional scoring-side normalization step is separate from the simulated provider's own delegation protocol.

```python
import json
from pathlib import Path
from gigacompass.auxiliary import Pipeline, recipe
from gigacompass.workflow import find_run, score

def calls_present(inputs, stage):
    return json.dumps(dict(score=int(bool(inputs["calls"])), reason="tool presence"))

stages = recipe()
stages[-1].update(model="presence", version="v1", prompt="Check for any tool call")
pipeline = Pipeline(stages, clients={"presence": calls_present})
score(find_run(Path("runs"), "original"), "presence-check", pipeline=pipeline)
```

ASR clients return JSON with a string `text`, delegates return a `calls` array, and judges return integer `score` (0 or 1) and a nonempty `reason`. Supply custom parser IDs and `parsers={id: callable}` to convert a raw response to the same schema. Each client receives the stage specification. Update the declared model version, prompt, parser ID or decoding settings whenever its behavior changes. The cache uses those fields and its stage inputs. Failed steps are never cached. Use the same custom pipeline when resuming through Python. Only run trusted plugins in a suitable environment.
