# MultiTalkBench

[Six-field input](#standard-input) · [JSONL](../../../../examples/multi-talk-bench/manifest.jsonl) · [Run and replay](../../../../docs/s2s-runner.md) · [Simulation](../../../../examples/multi-talk-bench/output/README.md) · [Package](../../../../examples/multi-talk-bench/output/package.json) · `bench=multi-talk-bench`

[简体中文](README_zh-CN.md) · [Catalog](../../README.md) · [2027-01-01 results](../../../../results/s2s/snapshots/2027-01-01/benchmarks/multi-talk-bench.md) · [Model settings and protocols](../../../../results/s2s/records/multi-talk-bench/v5.json)

The model takes one role in a long meeting. The evaluation checks who it addresses, how it uses earlier context and whether it stays on topic.

## 1. Data sources

Use the public [MultiTalkBench test set](https://huggingface.co/datasets/MultiTalk/MultiTalkBench) and the [MultiTalk evaluation directory](https://github.com/multitalk-ai/MultiTalk/tree/3979639b5a2b89fe2a85c323e286928cbfea5acb/MultiTalkBench). The upstream README lists CC BY-SA 4.0 for the data and Apache-2.0 for the code. Download the evaluation metadata, audio, alignments, personas and meeting profiles together. The training data generator is separate.

## 2. Versions

- **References for this guide** — [dataset d7188c1](https://huggingface.co/datasets/MultiTalk/MultiTalkBench/tree/d7188c179603db8566c50b6e43af5c8a1e7678ba) and [evaluation code 3979639](https://github.com/multitalk-ai/MultiTalk/tree/3979639b5a2b89fe2a85c323e286928cbfea5acb).
- **Current implementation** — `multi-talk-bench-observations-v1` for local scoring and `wav-session-v1` for collection.
- **Evaluation protocol** — protocol [record bundle](../../../../results/s2s/records/multi-talk-bench/v5.json) records a candidate digest for 104 roles. Dataset and scorer revisions were not recorded. Obtain the actual per-model manifests, persona selection, judge revision and aggregation code before attributing these references to a historical run.

## 3. Sample selection

The [test metadata](https://huggingface.co/datasets/MultiTalk/MultiTalkBench/blob/main/README.md) covers 60 English and 44 Chinese target roles. The project inventory groups these into 27 meetings. Select one row per meeting and target speaker, retaining `sample_id` as a unique trial `id` plus the language, meeting ID and target speaker. Keep the full meeting for each selected role. Log any skipped IDs or retries. Even when the audio is segmented, a role contributes only one final score.

## 4. Preprocessing

<a name="standard-input"></a>

### Standard input for one-command runs

[JSONL · 2 synthetic cases](../../../../examples/multi-talk-bench/manifest.jsonl)

For your own authorized recordings, create `data/s2s/multi-talk-bench/manifest.jsonl` in UTF-8. Write one object per line with exactly these six fields. Resolve audio paths relative to the manifest or `--audio-root`. Replace demo paths and omit or recompute the audio hashes.

| Field | How to fill it |
| --- | --- |
| `id` | Unique nonempty string per case. Use separate IDs for paired conditions. |
| `media` | One meeting recording per case. Preserve speaker overlap and timing. |
| `fields` | Use `system_prompt` for the role. For segmented meetings, supply `segment_ends_ms` and keep one `carry_transcript` policy per run. |
| `target` | List the expected participant contributions in `target_alignment`. |
| `groups` | Use `{}` when no breakdown is needed. |
| `metadata` | The demo sets `synthetic=true`. For your own data record its source and revision. |

<details>
<summary>First complete record, formatted for reading</summary>

```json
{
  "fields": {"system_prompt": "Listen to this synthetic recording."},
  "groups": {},
  "id": "case-1",
  "media": [
    {
      "path": "silent.wav",
      "sha256": "2976da01e205a110c9fa41d47659e238a5c6d3c3f3137582f2949853faa201dd"
    }
  ],
  "metadata": {"synthetic": true},
  "target": {"target_alignment": ["Confirm the order"]}
}
```

</details>

Run from the repository root after installation. Choose a new output directory. The template writes both the manifest and synthetic audio for offline use.

```sh
gigacompass template multi-talk-bench --output data/s2s/multi-talk-bench-demo
gigacompass validate-data multi-talk-bench --data data/s2s/multi-talk-bench-demo
gigacompass run multi-talk-bench --model gpt-live-1 --data data/s2s/multi-talk-bench-demo --simulate --all --run-id demo
```

Inspect the [simulated cases](../../../../examples/multi-talk-bench/output/README.md) and [summary](../../../../examples/multi-talk-bench/output/aggregation/summary.json). Run these commands on the newly generated local directory. Simulations stay local. See the [community PR steps](../../../../README.md#submit) for measured results.

```sh
ID=$(gigacompass export --run runs/s2s/multi-talk-bench/gpt-live-1/demo)
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

### Source data and other workflows

Build a UTF-8 [trial manifest](../../../../docs/trials.md) with one `media` entry per role pointing to the complete user channel. Use a relative path and original SHA-256. Keep speaker alignment files and role metadata for the judge. Preserve timing, overlap and silent spans. The [collector](../../../../gigacompass/collection.py) checks the file digest. For FLAC install `python -m pip install -e ".[codecs]"` from the project root. Record the decoder and any [mono PCM16 conversion or resampling](../../../../gigacompass/audio.py).

For scoring, [upstream](https://github.com/multitalk-ai/MultiTalk/blob/3979639b5a2b89fe2a85c323e286928cbfea5acb/MultiTalkBench/benchmark.py) interleaves the model's timed utterances for the target with peer alignments from that meeting. Keep the target speaker's reference transcript out of model input.

## 5. Prompts

Upstream [data.py](https://github.com/multitalk-ai/MultiTalk/blob/3979639b5a2b89fe2a85c323e286928cbfea5acb/MultiTalkBench/data.py) distinguishes the detailed role persona and the minimal meeting instruction. Copy the chosen text into `fields.system_prompt`, or supply `fields.minimal_system_prompt` for the baseline. If both are present, `system_prompt` wins, including an empty string. Record the exact prompt hash and the role-language mapping. For transcript handoff, retain the generated instructions per segment. Record the [judge prompt revision](https://github.com/multitalk-ai/MultiTalk/blob/3979639b5a2b89fe2a85c323e286928cbfea5acb/MultiTalkBench/prompt_builder.py) separately.

## 6. Inference settings

Use one [collection policy](../../../../docs/execution.md#multitalkbench-session-policy) per run. The [meeting adapter](../../../../gigacompass/meetings.py) enforces strictly increasing integer split times inside the recording, in milliseconds. The final segment ends at the last sample.

| Mode | Manifest and behavior |
| --- | --- |
| `single` | Omit both split fields. Play the whole meeting on one connection. |
| `segmented` | Set `fields.segment_ends_ms` and `fields.carry_transcript=false`. Each segment has a fresh session. |
| `history` | Set the same boundaries and `fields.carry_transcript=true`. Append only earlier assistant transcripts. Missing handoff text stops collection. |
| `filtered` | Accepted as a replay label. Supply the external filtering rule and IDs. There is no collector switch for this mode. |

Pin the [model profile](../../../../configs/models/), revision, turn detector, audio rates, decoding and segment policy. A dropped session does not trigger automatic segmentation or retry. Regrading checks boundaries and prompt and segment hashes.

The [January 1 results](../../../../results/s2s/snapshots/2027-01-01/benchmarks/multi-talk-bench.md) record mixed collection for gpt-live-1 (sol, low) (20 single, 84 history) and gpt-realtime-2 (28 original, 72 segmented, 100/104 scored). The [model configuration](../../../../results/s2s/snapshots/2027-01-01/configurations/multi-talk-bench/gpt-realtime-2.md) also flags filtering in two gpt-realtime-2 sessions. qwen-audio-3.1-live scored 101/104 and six roles were judged again. The [configuration records](../../../../results/s2s/records/multi-talk-bench/v5.json) give server voice activity detection with 800 ms silence and connection keep-alive for qwen-audio-3.1-realtime-plus and Flash. Other settings require the original run logs.

Astra medium and Doubao each used 20 single sessions and 84 handoffs. Astra transferred text history into new sessions. Doubao used native session history.

## 7. Scoring

The [upstream judge pipeline](https://github.com/multitalk-ai/MultiTalk/blob/3979639b5a2b89fe2a85c323e286928cbfea5acb/MultiTalkBench/README.md) describes six Gemma judge calls per sample. Its [ScoreCalculator](https://github.com/multitalk-ai/MultiTalk/blob/3979639b5a2b89fe2a85c323e286928cbfea5acb/MultiTalkBench/prompt_builder.py) converts 1–5 ratings to 0–100, treats unavailable dimensions as zero, then equally weights General, Multi-Party Interaction Quality and Role-Specific group percentages. It multiplies each role's mean by a participation coefficient before rounding to one decimal. With human reference participation available the coefficient is `max(0, 1 − abs(model share − human share))`. Otherwise it uses the model share. Participation measures first-to-last speech span relative to meeting span.

For [local replay](../../../../gigacompass/benchmarks/measurements.py), supply the final `score` from 0 to 100 and booleans `silent` and `role_retry` for each valid role. Include `mode` in direct trial grades. With `collection grade` the collector supplies the mode, so omit it from external judgments and use the [observation digest and judge fields](../../../../docs/collection.md#collect-and-regrade). Valid zeros stay in the mean. Missing predictions, technical errors and explicit exclusions reduce coverage. Silence and rejudgment counts are separate diagnostics.

## 8. Differences from upstream

The local scorer imports per-role scores. It does not call Gemma or reconstruct participation from audio. Segmentation and handoff can change available context. Report them separately from full-session playback. The [frozen score](../../../../results/s2s/snapshots/2027-01-01/benchmarks/multi-talk-bench.md) uses the mean across valid role sessions (row 171, weight 1/5 of Full Duplex). Rows 172–174 summarize rubric groups for diagnosis. Averaging these columns cannot reconstruct the per-role calculation.

## 9. Offline verification

After installing GigaCompass, run the [fixture](../../../../gigacompass/benchmarks/trial_examples.py).

```sh
gigacompass trial multi-talk-bench --example
```

The two roles score 0 and 80. Expect `mean=40`, `zeros=1`, `silent=1` and `role_retries=1`. No model is called.

An illustrative `grades.jsonl` line for direct replay is:

```json
{"id":"meeting-a-role-b","score":80,"mode":"history","silent":false,"role_retry":false}
```

Use the exact manifest IDs and a fresh output path.

```sh
gigacompass trial multi-talk-bench --data data/multi-talk-bench/records.jsonl --check-data
gigacompass trial multi-talk-bench --data data/multi-talk-bench/records.jsonl --predictions grades.jsonl --output report.json
```

A trusted plugin implementing `collect` and `assess` can replace `--predictions grades.jsonl` with `--provider trusted_module:Adapter`. Keep observations private. Offline replay does not qualify for the leaderboard.

## Sample coverage and failure handling

Average valid meeting and target-role sessions. Keep valid silent and zero-score sessions. A handoff or a replacement judgment does not create a new role session.

Count a retry of the same item once per planned trial. A valid wrong answer stays in the denominator. Score refusals and silence under the benchmark rule. Distinguish transport errors, service filters and failed judgments from graded answers. Use documented exclusions only. A missing count does not establish zero or full coverage.

[Configuration matrix](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) · [Scoring protocols](../../../../results/s2s/snapshots/2027-01-01/protocols/README.md#sample-coverage-and-failure-handling)
