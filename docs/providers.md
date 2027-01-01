# Model service interface

[English walkthrough](../README.md#services) · [中文操作步骤](../README_zh-CN.md#services) · [Interface](../gigacompass/provider.py) · [Contribution rules](../CONTRIBUTING.md)

The example throughout this guide is **FDB v3.0**. A model manifest pins an identity and revision. A provider converts a request into the service protocol and returns normalized calls. The benchmark owns the references and scores. Keep credentials and service-specific private settings outside Git.

## Choose an entry point

| What you have | Command | Output |
| --- | --- | --- |
| A registered profile | `gigacompass plan --benchmark fdb-v3 --model qwen-audio-3.1-live` | Static requirements, dependencies, missing environment variables and a collection plan |
| A staged manifest and a built-in audio profile | `python -m gigacompass.collection run fdb-v3` then `python -m gigacompass.collection grade` | Private observations and a batch report suitable for [package export](../README.md#submit) |
| A trusted custom adapter | `gigacompass trial fdb-v3 --data MANIFEST --provider module:Class` | A private trial report when `--output FILE` is supplied |
| Existing predictions | `gigacompass trial fdb-v3 --data MANIFEST --predictions FILE` | Offline coverage and metrics |
| One connection to diagnose | [`gigacompass prepare` and `gigacompass evaluate --limit 1`](../tasks/s2s/benchmarks/fdb-v3/README.md#prepare-one-input) | A separate single-record report for offline replay |

Run `gigacompass list models`, `gigacompass list providers` and `gigacompass inspect fdb-v3 --task s2s` before choosing a model. A failed single-benchmark plan can still list a usable rehearsal. Its top-level status describes `evaluate`. A passing plan cannot verify a remote account, model revision or recording. See [model planning](model-plugins.md).

## Built-in audio profiles

[Register a profile](model-plugins.md#s2s-profiles) by adding one file. The CLI selects the profile ID. The adapter sends the service model and effective parameters.

| Model ID | Provider | Environment variables |
| --- | --- | --- |
| `qwen-audio-3.1-live` | [Bailian Live](../configs/providers/qwen-live/provider.yaml) | `DASHSCOPE_API_KEY` and `BAILIAN_WORKSPACE_ID` |
| `qwen-audio-3.1-realtime-plus`, `qwen-audio-3.1-realtime-flash` | [Bailian Realtime](../configs/providers/qwen-realtime/provider.yaml) | `DASHSCOPE_API_KEY` and `BAILIAN_WORKSPACE_ID` |
| `gpt-live-1`, [`gpt-live-astra-medium`](../configs/models/gpt-live-astra-medium.yaml), [`gpt-live-1.2-astra-high`](../configs/models/gpt-live-1.2-astra-high.yaml), `gpt-realtime-2` | [OpenAI Live](../configs/providers/openai-live/provider.yaml), [OpenAI Realtime](../configs/providers/openai-realtime/provider.yaml) | `OPENAI_API_KEY` |
| `seeduplex` | [SeedDuplex](../configs/providers/seed-duplex/provider.yaml) | `VOLCENGINE_SPEECH_API_KEY`. Optional `--delegate` also requires `ARK_API_KEY` |
| `doubao-seed-realtime-1.0` | [Doubao Seed Realtime 1.0](../configs/providers/doubao-seed-realtime/provider.yaml) | `VOLCENGINE_SPEECH_API_KEY` for direct speech and native tool calls |
| `moss-live` | [MOSS Live](../configs/providers/moss-live/provider.yaml) | `MOSS_API_KEY` |

For the [Bailian example](../README.md#services), inspect the [model configuration](../configs/models/qwen-audio-3.1-live.yaml) and [session adapter](../gigacompass/qwen_live.py). The requested model is `qwen-audio-3.1-live`. The configured front end is `qwen-audio-4.0-realtime-preview` with voice `yunshu`. Retain both identifiers. Input is mono PCM16 at 16 kHz in 20 ms frames. The client sends a five-second silent tail, which can truncate late output. Distinct calls receive simulated tool replies. No booking, payment or other external action is executed by the built-in tool handler.

The [adapter checks](duplex-providers.md) exercise the transport offline. A successful simulation cannot establish service access or reproduce a published score. Check model availability, supported settings and costs with the provider before enabling live requests. Read the [execution guide](execution.md) for persistent sessions, independent tracks and local tool environments.

<a name="custom-fdb"></a>

## Connect a custom FDB v3.0 model

### Test the request and response contract

Complete the [offline data step](../README.md#prepare) first. For an isolated test, save the following as `runs/fdb_adapter.py`. It accepts the staged example and returns one fixed tool call. It reads no answer key and contacts no service.

```python
from gigacompass.provider import Response


class Adapter:
    def generate(self, request):
        if not request.audio_wav or not any(t["name"] == "lookup" for t in request.tools):
            raise ValueError("Expected the FDB walkthrough fixture")
        return Response(calls=(
            {"function": "lookup", "args": {"code": 1}, "call_id": "demo-1"},
        ))
```

```sh
PYTHONPATH=runs python -m gigacompass trial fdb-v3 \
  --data data/fdb-v3/demo-v1/trial/manifest.jsonl \
  --provider fdb_adapter:Adapter --output runs/fdb-adapter-report.json
```

Expect one valid response, strict accuracy 0 and tool-selection F1 about 0.667. An arbitrary adapter can make network calls, so inspect its code first. The CLI cannot identify a scripted custom provider automatically. Keep this report local and exclude it from measured submissions.

The older [generic adapter demo](../examples/adapters.py) uses `name` and `arguments`. The FDB v3.0 runner reads `function` and `args` as shown above. Translate service-specific fields in your adapter before returning a response.

### Register an implementation

Use the [provider scaffold](../README.md#new-model) once. The generated `my-audio` implementation and its test target fixed text. Replace both when adapting the scaffold to your actual audio model.

| File | What to implement |
| --- | --- |
| `configs/providers/my-audio/provider.yaml` | Set `entrypoint` to `my_audio:Adapter`. Pin the provider version and supported capabilities. If needed, set `auth.api_key_env` to a variable name only |
| `configs/models/my-audio.yaml` | Match the filename and `id`. Set `provider`, `provider_version`, the actual service `model`, its `revision` and the supported capabilities |
| `configs/providers/my-audio/my_audio.py` | Implement the class method `from_model(cls, configuration)` for `--model` and `generate(request)` for FDB v3.0. A direct `--provider module:Class` call constructs the adapter with no arguments |
| `configs/providers/my-audio/tests/` | Check audio input, repeated calls, no calls, argument errors and transport failure with a local fake service |

For the **registered FDB trial** both manifests must declare `audio_input`, `tool_calling`, `duplex`, `mock_tool_reply` and `trial_fdb_v3` as true. Only declare features you implement. If the provider restricts `runners`, include `trial-fdb-v3`. A model YAML alone cannot redirect a provider pinned to another service ID.

The [trial runner](../gigacompass/benchmarks/fdb_batch.py) passes `request.sample_id`, `request.audio_wav`, `request.prompt` and `request.tools`. Handle the conversation, audio conversion, tool callbacks and timeouts in the adapter. Return the final `Response.calls` tuple using `function` and `args`. Optional `call_id` and monotonic `elapsed_ms` preserve retries and timing. The same ID must never carry different arguments. A valid no-call reply has `calls=()`. Signal a service timeout with `TimeoutError`. The scorer counts it separately from a valid mismatch.

After implementing and testing the adapter, check both registrations. Install the module or add the trusted provider directory to `PYTHONPATH`. **The last command invokes your adapter on every row in the selected manifest and may incur charges.** Use a one-record pilot first.

```sh
gigacompass validate provider my-audio
gigacompass validate model my-audio
python -m unittest discover -s configs/providers/my-audio/tests
PYTHONPATH=configs/providers/my-audio gigacompass trial fdb-v3 \
  --data data/fdb-v3/pilot-v1/trial/manifest.jsonl \
  --model my-audio --output runs/my-audio-report.json
```

This extends `trial`. The built-in `collection run` profiles and single-request diagnostic have separate transport checks. See [extension requirements](extensions.md) and [external plugin roots](model-plugins.md).

<a name="saved-predictions"></a>

## Score and submit existing predictions

If you already collected responses, prepare the matching manifest as in the [one-record pilot](../README.md#services). Write one UTF-8 JSON object per attempted case to `runs/predictions.jsonl`. Match the staged ID exactly. This example illustrates the file shape.

```json
{"id":"one","calls":[{"function":"clock","args":{},"call_id":"t1","elapsed_ms":210}]}
```

```sh
gigacompass trial fdb-v3 --data data/fdb-v3/pilot-v1/trial/manifest.jsonl \
  --predictions runs/predictions.jsonl --output runs/fdb-replay.json
```

Review `coverage` before interpreting a score. A missing prediction or service error reduces coverage. Strict accuracy compares tool names and JSON arguments with multiplicity. The semantic metric requires [separate judgments](../tasks/s2s/benchmarks/fdb-v3/README.md#multi-record-offline-evaluation). Replay does not run a judge.

For a real result from a registered `my-audio` model, record the exact inference configuration in a private JSON file such as `runs/my-audio-config.json`. Use `runs/my-audio-report.json` for an adapter run or `runs/fdb-replay.json` for existing predictions. For a `collection grade` report, use its original `settings.json` instead. The single-record diagnostic report has a different schema.

```sh
python -m gigacompass.submissions export runs/fdb-replay.json \
  --model my-audio --config runs/my-audio-config.json \
  --mode native --output runs/my-audio-package.json
python -m gigacompass.submissions check runs/my-audio-package.json
python -m gigacompass.submissions import runs/my-audio-package.json
```

Use the actual model ID and mode. Disclose backend delegation, audio edits, reuse, retries and scoring differences. The local import is pending. A reviewer can recompute aggregates but cannot authenticate an imported model identity from hashes alone. Follow the [result PR process](review.md) after checking privacy and redistribution rights.

## Profile IDs and aliases

```sh
gigacompass list providers
gigacompass list providers --task s2s
gigacompass list models --details --task s2s
gigacompass plan --benchmark fdb-v3 --model gpt-live-1-sol-low
```

Unfiltered lists show the global registry. A task filter requires at least one compatible benchmark runner. Use `plan` for a particular benchmark and configuration. Listing checks declared capabilities offline. It cannot confirm service access.

A model manifest can add a top-level array such as `"aliases": ["gpt-live-1-sol-low"]`. Use the published service version or a short backend and effort suffix when the same service has several profiles. IDs and aliases must be unique across model manifests. The CLI resolves aliases before planning or running, so a second spelling does not create a second profile or change the request fingerprint. Existing commands still accept the canonical ID.

For example, `gpt-live-1-sol-low` selects `gpt-live-1` and `gpt-live-1-astra-medium` selects `gpt-live-astra-medium`. Both request the same front end. See [Sol](../configs/models/gpt-live-1.yaml) and [Astra](../configs/models/gpt-live-astra-medium.yaml) for the current backend parameters. Published scores use [per-group settings](../results/s2s/snapshots/2027-01-01/configuration-matrix.csv). The [GPT-Realtime-2 profile](../configs/models/gpt-realtime-2.yaml) sets `parameters.reasoning_effort` to `high`. This parameter applies to the model directly. The adapter sends it as `session.reasoning.effort` and rejects a conflicting echo. For a different profile use a new ID and set `low`, `medium` or `high`. Omit the field to leave the service setting unspecified. The default voice is marin. The published τ-Voice 1.0 run used alloy.
