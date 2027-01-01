# Data preparation and provider checks

These commands run in an installed environment or from a checkout. Use `python3 -m gigacompass` in place of `gigacompass` in a checkout. The three steps below use synthetic silence and a local fixture. They require no accounts.

```sh
gigacompass plan --task asr --benchmark silence --model offline
gigacompass prepare --task asr --benchmark silence --example --revision demo --sample-rate 24000
gigacompass evaluate --task asr --benchmark silence --revision demo --sample-rate 24000 --model offline --offline
```

Expect one attempted item and one correct answer. Repeat the last command with the network disabled. The dataset fingerprint stays the same. Change the task to `text` and the benchmark to `greeting` and omit `--sample-rate` to test a text-only provider. These checks have no leaderboard eligibility.

## Prepare your own data

For local S2S trial data, see [stage one or more subsets](staging.md) and [collect prepared audio](collection.md). The commands below use the original evaluation cache.

```sh
gigacompass prepare --task s2s --benchmark speech-fc --source-dir ./SpeechFC --revision original
gigacompass evaluate --task s2s --benchmark speech-fc --revision original --predictions ./predictions.jsonl --offline
```

* Place one `records.jsonl` or `manifest.jsonl` in the source directory. Alternatively, specify `--data path/to/file.jsonl` and optionally `--audio-root DIR`. Media paths must be relative to this root. Each item needs a unique ID. Supply a SHA256 hex digest per WAV to check against a trusted source.
* For a single public archive, replace `--source-dir DIR` with `--url HTTPS_URL --sha256 ZIP_DIGEST`. Use a public HTTPS URL without credentials or query parameters and a ZIP containing only the selected split's JSONL and WAV files. A retry can resume a partial download on servers supporting byte ranges. Use local import for gated data. No official dataset download URLs are bundled.
* `--split` names the selected input split. The importer processes all rows in order. Use a distinct revision for a different source or split. Repeat the revision, split and rate at evaluation. `--limit` limits evaluation only.
* `--data-root` overrides `GIGACOMPASS_DATA_ROOT`, which defaults to `./data`. The original built-in benchmarks keep `<benchmark>/<revision>/`. New benchmarks use `.cache/<task>/<benchmark>/<revision>/` and can reuse older caches belonging to the same task. In each cache, `source.json` identifies the input, `raw/` holds original files and `prepared/v1-<rate>/` stores normalized records, audio, a manifest and the per-item transformation log. The default recipe preserves the input rate. PCM WAV files are downmixed to mono PCM16. The reference resampler uses linear upsampling and area averaging for downsampling. A different conversion recipe can change results.
* A verified cache can be reused without a source. `--offline` requires an existing matching recipe and saved predictions or the built-in offline provider. It never creates files in the dataset. Integrity checks detect accidental changes. Use independent trusted hashes to authenticate the source. Keep sensitive data and run outputs outside Git.
* `evaluate --source-dir` and `evaluate --url` prepare on demand. The original direct `--data` replay and direct provider path remain available without a cache. The packaged SpeechFC example includes saved predictions only. Use `gigacompass evaluate speech-fc --example` to replay it. No missing recordings are synthesized during import.

### Record formats

For `gigacompass run`, use the [six-field SpeechFC example](../examples/speech-fc/standard/manifest.jsonl) and [template instructions](../tasks/s2s/benchmarks/speech-fc/README.md#standard-input).

For the separate replay workflow, SpeechFC accepts the [flat example](../examples/speech-fc/manifest.jsonl) with actual WAV files, or one object per line as below. It also accepts `groups.category`, `fields.functions` and `target.messages[-1].tool_calls`. The runner uses the pinned SpeechFC prompt. The category and local ID form the prediction ID, for example `demo###one`.

```json
{"id":"one","fields":{"tools":[{"name":"ping","parameters":{"type":"object","properties":{}}}]},"media":[{"type":"audio","path":"audio/one.wav"}],"groups":{"subset":"demo"},"target":{"calls":[{"name":"ping","arguments":{}}]},"metadata":{"source_id":"original-one"}}
```

For exact-text diagnostics use `{"id":"one","text":"hello","expected":"hello"}` or replace `text` with `"audio":"audio/one.wav"` for ASR. The normalized forms use `fields.text` or `media` and `target.text`. Labels and metadata stay with the evaluator.

## Offline duplex diagnostics

[Run all ten simulated profiles and verify, resume or rescore a run](offline-runs.md).

## Live diagnostic

The [FDB v3 single-record diagnostic](../tasks/s2s/benchmarks/fdb-v3/README.md) supports a real Bailian Live session or offline replay of a saved report. The [six additional adapters](duplex-providers.md) include offline diagnostics. Verify each service separately before relying on live results. Live evaluation can incur charges.

## Plan and run a provider

Run `gigacompass plan --task s2s --benchmark speech-fc --model offline` to see a missing tool capability. A failed check returns nonzero. A plan lists static requirements and cache presence. It does not inspect audio, load a provider, authenticate or guarantee permissions. A target without a registered implementation fails explicitly. No other model is selected.

Use `--provider module:Class` only for trusted local Python code. Static inspection cannot verify an arbitrary class. A named provider declares capabilities and implements `generate(request)`. For `--model` also implement `from_model(configuration)` as a class method and check the requested model and revision. See [the adapter guide](providers.md). Register credentials as `auth.api_key_env` on the provider or model. Export only the variables needed for the chosen branch. The CLI reads the process environment, skips unselected branches and treats blanks and `****` as missing. It does not automatically source shell files.

For streaming implementations, [Session.play](../gigacompass/sessions.py) concurrently sends indexed PCM frames and consumes provider events. Supply an async connection factory, a transport implementing `Connection` and an optional async event handler. The adapter identifies voice boundaries and interruptions. The session records monotonic timestamps and byte counts. With retries enabled, transports must confirm the exact offset after acknowledged chunks. Once any output has arrived, a disconnect terminates the attempt. See [transport tests](../tests/test_sessions.py) for a simulated duplex connection.
