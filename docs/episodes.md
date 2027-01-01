# Offline episode adapters

These offline examples use `python -m gigacompass.collection` for simulation. See [execution](execution.md) for separate service routes. Before
creating an adapter, verify the selected protocol. Each audio request traverses the selected provider's simulated
handshake, audio frames, response parser and close path. A scripted transcript is
returned for each turn. No score is read by a provider. Every observation retains
its model and configuration hashes, selected inputs and local request timeline.

~~~sh
python -m gigacompass.collection fixture audio-mc runs/audio-demo
python -m gigacompass.collection run audio-mc --data runs/audio-demo/manifest.jsonl \
  --model qwen-audio-3.1-live --simulate --limit 1 --run runs/conversation
~~~

For offline grading supply the observation digest and judge revision as in
[collection](collection.md). Copy the ID from the actual observation. A missing
judgment leaves coverage incomplete. Never use the synthetic response as a service
measurement. Review `scripts/check_collection.py` for the local test judgments.

| Task | Inputs and behavior | Evidence still required |
| --- | --- | --- |
| AudioMC | Ordered turns with `audio_file`, `index` starting at one and SHA256. Carry generated assistant text and user waveform hashes. Never reuse the recorded reference assistant text. | Persistent audio context, real ASR and independent rubric votes |
| HumDial | `fields.audio_roles` marks interaction and optional clean audio. Each track has separate state. | Live interruption timing, scene eligibility and bilingual judgments |
| Duplex-MPE | Preamble at `fields.preamble_audio_index`, then turns with `turn_index`, speaker and audio index. Explicit `start_ms` offsets overlap signed mono PCM at 16 kHz with clipping. An omitted offset appends a clip. | Confirm the original timeline, trigger and scoring windows |
| DuplexLedger | Test rows only. Read `fields.stages` in order, retain waits, side talk and injections, run memory QA in the same logical history. | Real assistant state transitions, recovery and window timings |

Each logical conversation can use several simulated transports. Their history is
assembled explicitly between turns. Wait-for-state actions are logged, with only
fixed waits advancing the local clock. Adaptive event timing and persistent remote
sessions require independent validation. No live capability is inferred from this test.

## Scripted tools

Use the same two commands above with the desired task ID and fresh directories.
For `tau2-bench` use `--limit 3` to exercise airline, retail and telecom.
Each conversation starts with an empty history. Supply ordered audio inputs
and reference them by `audio_index` in `fields.turns`. Give each turn a unique
`turn_id`.

* `tau-voice` uses `fields.domain` and `tau2-bench` uses `groups.domain`.
  Recorded user audio is required even when a task description is available.
  Pin the trial ID in `id`. One row represents one trial. Environment state is
  private. Only a domain-specific local operation is offered. Identical tickets
  have one effect and conflicting retries fail. No external side effects occur.
* `async-voice-bench` accepts `now`, `weekday`, `user_city` and `currency` from
  `fields.agent_context`. A ticket dispatched after a turn completes after the
  next turn. Later requests see prior events. Unresolved work cannot pass.
* `local-tool-sandbox-v1` is a deterministic plumbing test. It parses the scripted
  model call, applies an allowlisted change, and records dispatch, callbacks
  and state hashes. Regrading replays those calls. Never put `actions`, `state`
  or `events` in a judgment. Supply the independent success or reward fields
  described in [trial replay](trials.md). Tool events alone do not prove success.

The official environments, user simulators, timing and judge
versions remain unverified. No speech is synthesized from reference task text.
