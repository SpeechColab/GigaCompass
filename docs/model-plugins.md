# Plan a model and run an external adapter

With the CLI installed, start at the checkout root.

```sh
gigacompass plan --model qwen-audio-3.1-live
gigacompass plan --all-tasks --model offline
gigacompass plan --task asr --model offline --benchmark silence
```

Without a benchmark, the command lists every registration in the selected task.
The report exits successfully even when some rows fail. A single-benchmark check
returns a failure for unsupported combinations and missing setup. Each row includes
the declared requirements, model revision, missing environment names and cache presence.
A compatible row passes static checks only. Data availability, plugin behavior and
service access require separate verification. Unsupported rows cannot start.
A raw `module:Class` without a manifest has unverified capabilities. Planning does
not import adapters or open network connections.

The top-level status describes `evaluate`. S2S plans also report the offline
`trial_protocol` and, for the ten built-in service profiles, a separate `collection`
entry for [prepared recordings](collection.md). A single-benchmark `plan` can
therefore return a nonzero exit code while listing a usable `--simulate` command.
A collection plan never asserts live compatibility. `collection_counts` summarizes
supported simulations and live setup states independently of evaluation runners.

## S2S profiles

One registration can reuse an existing audio adapter across all compatible benchmarks. Use [the two-profile quickstart](../README.md#new-model). The same procedure works in a consumer project with a wheel installed. Put your file under `configs/models/` in the working directory or use `gigacompass --plugin-root PATH`. Use a unique file stem equal to `id`. Duplicate IDs cannot override an installed profile.

The [Astra high profile](../configs/models/gpt-live-1.2-astra-high.yaml) selects `gpt-live-1.2` with a `gpt-6.3-astra` backend on the same provider.

Here is the [complete Astra registration](../configs/models/gpt-live-astra-medium.yaml). To make a new variant, choose a new ID and label, keeping `model` equal to the speech service model. Save JSON syntax in the YAML file for compatibility with the base installation and contribution checks.

```json
{
  "schema_version": 2,
  "id": "gpt-live-astra-medium",
  "display_name": "gpt-live-1 (astra, medium)",
  "provider": "openai-live",
  "provider_version": "1",
  "model": "gpt-live-1",
  "parameters": {
    "voice": "marin",
    "delegation": {
      "type": "responses",
      "backend": "gpt-6-astra",
      "reasoning_effort": "medium"
    }
  }
}
```

Schema 2 accepts `id`, optional `display_name`, `provider`, `provider_version`, `model` and optional `parameters` along with `schema_version`. Capabilities and the adapter revision come from the provider. The following parameters apply inside `parameters`.

| Provider | Configurable fields and defaults |
| --- | --- |
| `openai-live` | `voice` defaults to `marin`. Set `delegation.backend`. The type defaults to `responses` and `delegation.reasoning_effort` accepts `low` (default), `medium` or `high`. |
| `openai-realtime` | `voice` defaults to `marin`. |
| `qwen-live` | The route is pinned. The session `frontend` defaults to `qwen-audio-4.0-realtime-preview` and `voice` defaults to `yunshu`. |
| `qwen-realtime` | `voice` defaults to `longanqian_v3.1`. |
| `seed-duplex` and `doubao-seed-realtime` | Native speech with `voice` defaulting to `zh_female_vv_jupiter_bigtts`. Doubao pins `1.3.0.0`. The optional Ark diagnostic remains available on the original `seeduplex` registration. |
| `moss-live` | Select the service model. The adapter manages delegation and playback, so leave `parameters` empty. |

Unknown fields and incompatible options fail before sending audio. Model and voice identifiers are checked locally for syntax. Only the service can confirm the account has access. Credentials, service URLs, judge selection, prompts and benchmark policies do not belong in the profile.

The original configuration format still works. Its OpenAI Live `backend` maps to the Responses backend with low effort. Do not mix legacy and schema 2 fields. Before running, check `inspect` and `run --dry-run`. For each new run, `config.json` records `profile.effective`, parameter sources and a digest independent of the profile title, run ID or benchmark. The complete run configuration also binds the data and judge. Use a new run ID after editing the configuration. Offline aggregation and recorded replay retain the saved settings. Export checks the registered profile again.

To share a profile, submit the file separately from a [result package](review.md). Test your checkout with `python3 scripts/check_offline.py --matrix collection.csv --runner-matrix runner.csv`. Choose new output paths. This checks both S2S entry points and the installed wheel without service calls.

## One YAML file

For an existing provider copy [hello-local.yaml](../examples/external/configs/models/hello-local.yaml)
into your project's `configs/models/`. Use a unique ID equal to the filename stem,
a service model accepted by the provider and its required adapter revision.
The example restricts the built-in fixed response to text input.

```sh
gigacompass --plugin-root examples/external plan --model hello-local --all-tasks
gigacompass --plugin-root examples/external evaluate greeting --task text --example --model hello-local
```

## New provider outside the repository

Copy the [external project](../examples/external) to a directory of your choice.
The explicit root replaces working-directory discovery and keeps built-ins. A manifest
does not add Python import paths. Install your reviewed module in the same environment
or expose its directory for the individual invocation. An external Python provider runs
with the caller's privileges.

```sh
export PROJECT="$PWD/examples/external"
gigacompass --plugin-root "$PROJECT" validate model local-asr
PYTHONPATH="$PROJECT" gigacompass --plugin-root "$PROJECT" plan --task asr --model local-asr
PYTHONPATH="$PROJECT" gigacompass --plugin-root "$PROJECT" evaluate silence --task asr --model local-asr --example
```

The local PCM detector returns an empty string for digital silence. Expect one correct
case. It demonstrates `from_model`, `generate` and ordered streaming events. Replace
its detector with your inference code. Keep references outside the model request and
declare only environment variable names for authentication. No service or key is needed.
