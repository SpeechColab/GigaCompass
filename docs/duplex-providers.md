# Duplex model diagnostics

[Provider interface](providers.md) · [One-record FDB v3 setup](../tasks/s2s/benchmarks/fdb-v3/README.md) · [Configurations](../configs/models)

[Checkpointed simulation and rescoring](offline-runs.md)

## Verify without credentials

From the source checkout, run the following command with Python 3.10 or later.

```sh
python3 scripts/check_providers.py
```

This suite clears the environment, blocks DNS and outgoing socket connections, and supplies synthetic audio and local service events. It covers the existing Qwen Live route and the nine additional profile registrations below. To check two OpenAI audio profiles with your own authorized data, follow the [two-case guide](openai-pilot.md). The tests cannot establish service availability, account access, actual response timing or score reproducibility.

| Model ID for `--model` | Service profile | Input → output (kHz) | Environment for a future live check |
| --- | --- | --- | --- |
| `qwen-audio-3.1-realtime-plus` | [Bailian Realtime](https://help.aliyun.com/en/model-studio/audio-realtime-websocket-access), Beijing workspace | 16 → 24 | `DASHSCOPE_API_KEY`, `BAILIAN_WORKSPACE_ID` |
| `qwen-audio-3.1-realtime-flash` | Same protocol with the Flash model ID | 16 → 24 | `DASHSCOPE_API_KEY`, `BAILIAN_WORKSPACE_ID` |
| `gpt-live-1` | [Live](https://developers.openai.com/api/reference/resources/live/primary-websocket), [Responses delegation](https://developers.openai.com/api/docs/guides/live-delegation) to `gpt-6.1-sol` | 24 → 24 | `OPENAI_API_KEY` |
| [`gpt-live-astra-medium`](../configs/models/gpt-live-astra-medium.yaml) | Same `gpt-live-1` speech session with `gpt-6-astra` and medium effort | 24 → 24 | `OPENAI_API_KEY` |
| [`gpt-live-1.2-astra-high`](../configs/models/gpt-live-1.2-astra-high.yaml) | `gpt-live-1.2` with Responses delegation to `gpt-6.3-astra` at high effort | 24 → 24 | `OPENAI_API_KEY` |
| `gpt-realtime-2` | [Realtime](https://developers.openai.com/api/docs/guides/realtime-conversations), native function calls | 24 → 24 | `OPENAI_API_KEY` |
| `seeduplex` | [SeedDuplex](https://docs.volcengine.com/docs/6561/2549778?lang=zh) `1.2.6.1`, direct by default | 16 → 24 | `VOLCENGINE_SPEECH_API_KEY` |
| `doubao-seed-realtime-1.0` | [Doubao Seed Realtime 1.0](https://docs.volcengine.com/docs/doubao-voice/seedrealtime?lang=zh) `1.3.0.0`, direct tool calls | 16 → 24 | `VOLCENGINE_SPEECH_API_KEY` |
| `moss-live` | [MOSS Live](https://platform.moss.cn/docs/reference/moss-live/) `moss-live-1.1-2026-12-03`, session-scoped memory, server delegation | 16 → 48 | `MOSS_API_KEY` |

Use the default direct connection for the SeedDuplex scores on [VoiceBench (QA-5, IFEval, AdvBench)](../results/s2s/snapshots/2027-01-01/configurations/voicebench/seeduplex.md), [BBA](../results/s2s/snapshots/2027-01-01/configurations/bba/seeduplex.md) and [AudioMC](../results/s2s/snapshots/2027-01-01/configurations/audio-mc/seeduplex.md). These five groups use no reasoning backend. Transcription and judging are separate scoring steps.

SeedDuplex alone accepts `--delegate`. This exposes a reasoning tool and requires `ARK_API_KEY` for [Ark Responses](https://docs.volcengine.com/docs/ark/responses-api-tool-calling?lang=en) with `doubao-seed-2-1-pro-260915`. The backend receives the question, instructions and tools. This diagnostic simulates tool outputs and performs no external tool actions. Direct and delegated results must be tracked separately.

## Doubao Seed Realtime 1.0

The [model](../configs/models/doubao-seed-realtime-1.0.yaml) uses the [Doubao provider](../configs/providers/doubao-seed-realtime/provider.yaml) at `wss://openspeech.bytedance.com/api/v3/realtime`. The client sends the speech key in `X-Api-Key` and requests `1.3.0.0` with voice `zh_female_vv_jupiter_bigtts`. It sends 16 kHz PCM16 in 20 ms frames and receives 24 kHz PCM16. When the server omits its version, record only the requested version.

Doubao uses native function calls. The adapter returns one local tool result per distinct `call_id` and lets the server continue the turn. A `response.canceled` event signals an interruption. This profile uses neither `--delegate` nor an Ark key. Check [judge and transcription requirements](s2s-runner.md) separately for each benchmark.

## Inspect a plan locally

```sh
python3 -m gigacompass plan --benchmark fdb-v3 --model gpt-realtime-2 --revision pilot --sample-rate 24000
python3 -m gigacompass plan --benchmark fdb-v3 --model seeduplex --delegate --revision pilot --sample-rate 16000
```

Planning checks variable names, dependencies, input rate and the local dataset cache. Missing requirements can produce a nonzero exit. Keep credentials in the runtime environment. Blank values and `****` are treated as missing.

Only run `evaluate` with explicit authorization for paid calls. Follow the FDB setup, substitute the model ID, set the same input rate in Hz for preparation, planning and evaluation, and use `--limit 1` and a new run name. Each new adapter streams PCM16 in 20 ms chunks followed by five seconds of silence. The diagnostic records the requested model and any reported version, handshake, frame count, timing and termination evidence. A missing reported model remains unknown. An incompatible reported model fails the check.

The local verdict compares tool names and arguments as a multiset against the reference. It has no leaderboard eligibility. The probe cannot establish full-corpus quality, semantic equivalence, interruption accuracy or production latency.
