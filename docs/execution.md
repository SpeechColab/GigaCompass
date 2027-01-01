# Running prepared trials

Use `python -m gigacompass.collection` from a trusted installation. Keep manifests,
model responses and private tool state outside Git. Each selected row is one trial.
Always choose one transport. `--simulate` uses the development fixtures.
`--rehearse` takes the execution path with local service events. Neither loads
credentials. `--live` sends the specified inputs to a service and may incur costs.
Only use it with authorized inputs, a reviewed protocol and an approved budget.

## Recorded user and tool environments

~~~sh
python -m gigacompass.collection fixture tau-voice runs/tool-input
python -m gigacompass.collection run tau-voice --model qwen-audio-3.1-live \
  --rehearse --data runs/tool-input/manifest.jsonl --limit 1 --run runs/tool-check
~~~

For service use prepare a separate, authorized manifest and a fresh output
directory. Use `--live` in place of `--rehearse`. Generated records are rejected.
For `tau-voice`, `tau2-bench` and `async-voice-bench` use the [episode inputs](episodes.md)
and the additional fields below. Inspect the generated fixture for a complete example.

* Provide `fields.system_prompt`, public `fields.tools` function schemas, and
  `fields.turns` with distinct `turn_id` and one `audio_index` per recording.
  Optional `user_text` is an authorized transcript for later turns only.
  Task descriptions alone cannot substitute for user audio.
* Pin `scenario.version`, a unique `scenario.trial_id` and `scenario.initial`.
  Provide reviewed `scenario.transitions`. Each contains `function`, exact JSON
  `args`, a public `output` object and private state `updates`. Optional `requires`
  conditions match the current private state. Multiple matching rules fail.
  Unmatched calls receive an error. The provider receives no state or reward key.
* For AsyncVoice use `delay_turns` to deliver a callback at a later turn. The
  model receives a pending ticket immediately. Outstanding work cannot pass.
  Regrading replays saved calls and checks outputs, state digests and event order.
* Each user recording opens a new speech session. The prompt carries previous
  generated replies, authorized user text and tool results. Call IDs are scoped
  to that session. Each row resets state. Supply one row per trial and keep
  different revisions separate. Stop after the first failed session.
* Use [collection grading](collection.md) with independent, versioned judgments.
  This recorded-user protocol does not run an upstream user simulator or perform
  external actions. Its local transitions and turn-based callback delays need
  independent comparison with the original environment before comparing scores.

## Persistent audio and independent tracks

Use the fixture and rehearsal commands above with the desired benchmark and
fresh directories. A prepared non-synthetic manifest can use the same command
with `--live`. No model is contacted in rehearsal. The transport must supply
assistant PCM or transcripts. Inspect the per-segment timeline before grading.

| Task | Execution rule |
| --- | --- |
| AudioMC | Stream the user recordings on one connection. The service owns context. Reference assistant turns are never inserted. |
| DuplexLedger | Follow stage order on one connection through interruption and memory QA. Preserve fixed waits and wait for requested speaker output or silence. |
| HumDial | Each interaction or clean recording gets a fresh connection. Preserve the manifest's role order. |
| Duplex-MPE | Mix the preamble and speaker recordings at the given offsets before opening the session. Missing offsets use sequential playback. |

For the persistent route `persistent-pcm-v1` the audio clock advances in 20 ms
frames. Fixed waits round up to a frame. Nonzero output PCM is an activity proxy.
A speaking trigger uses the scheduled duration of contiguous returned PCM.
Silence requires 500 ms without a new transcript or scheduled playback. This
heuristic is not a calibrated voice activity detector. Each dialogue and memory
turn has a bounded reply wait (`fields.reply_timeout_ms`, default 10000).
Unmet conditions stop the trial. Output received after the next input starts
belongs to that next window. Overlapping speech and real latency need separate
inspection. The sent PCM digest covers the entire session, including waits.

Use the [input guide](episodes.md) for field names and caveats. For real audio
verify timing and split rules before comparing results. Collection does not
automatically certify a historical evaluator or apply a leaderboard policy.

## Single-turn inventories and scoring

Run `python -m gigacompass.inventory voicebench --data MANIFEST --reference-counts`
on a staged manifest. The same flag is available for `speech-fc`. Omit it for a
sample or the other QA tasks. The command checks identifiers, subset counts and
tool multiplicity offline. It does not verify WAV bytes or provenance. Use the
[staging and media checks](staging.md) separately.

SpeechFC has 1,914 rows in five subsets. Preserve repeated function names and
parallel argument lists. Compare the legacy membership score and distinct matching
score separately. VoiceBench uses AlpacaEval Full (636), CommonEval (200),
MMSU (3,074), OpenBookQA (455), SD-QA (553), IFEval (345) and AdvBench (520).
The [assessment API](collection.md#regrade-a-private-collection-locally) reports
the QA-5 percentage alongside the 0–1 metric and the actual selected counts.
The two 1–5 ratings are divided by five before averaging with three accuracies.
Incomplete groups must remain visible. IFEval and refusal are separate metrics.

## MultiTalkBench session policy

Omit segment settings for one continuous meeting. To split an authorized
recording, supply `fields.segment_ends_ms` as strictly increasing integer
**interior** boundaries and `fields.carry_transcript` as a boolean. The final
segment always ends at the last sample. With `true`, append only preceding
model transcripts to the next session's instructions. Missing handoff text
stops collection. With `false`, each segment starts independently. Keep
single, segmented and history runs in separate directories. Regrading checks
boundaries, prompt and segment hashes. Never switch modes silently after an
error. The meeting is still scored once. Report role retries separately.

## Rehearse all execution paths

From a trusted checkout run `python scripts/check_execution.py routes.csv`
with a new output filename. The test clears environment variables, blocks
outgoing connections and DNS, and uses generated data with synthetic replies
and grades. It exercises 20 audio benchmarks across ten profiles. Check the
200 profile simulations separately using the [verification guide](verification.md).
These checks cover the execution flow. Service availability, model quality and
agreement with published scores require separate verification.
