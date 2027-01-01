# AudioMC · Audio MultiChallenge

[Six-field input](#standard-input) · [JSONL](../../../../examples/audio-mc/manifest.jsonl) · [Run and replay](../../../../docs/s2s-runner.md) · [Simulation](../../../../examples/audio-mc/output/README.md) · [Package](../../../../examples/audio-mc/output/package.json) · `bench=audio-mc`

[简体中文](README_zh-CN.md) · [Catalog](../../README.md) · [2027-01-01 results](../../../../results/s2s/snapshots/2027-01-01/benchmarks/audio-mc.md) · [Model settings and protocols](../../../../results/s2s/records/audio-mc/v5.json)

AudioMC tests whether a spoken dialogue system remembers information and sound cues, follows earlier instructions, stays consistent and handles self-corrections.

## 1. Data sources

Obtain Scale AI's [English recordings and rubrics](https://huggingface.co/datasets/ScaleAI/audiomc) and [audio-cue IDs](https://huggingface.co/datasets/ScaleAI/audiomc/tree/main/metadata). The [paper](https://arxiv.org/html/2512.14865v1) describes 452 conversations, 47 speakers and 1,712 rubric items. Keep original audio and responses outside Git.

## 2. Versions

- Upstream reference for this guide: [dataset revision 90ea110](https://huggingface.co/datasets/ScaleAI/audiomc/tree/90ea11040fd05f41cf433b90f97ada45d847c500). Record the actual revision and file hashes for a new run.
- [Dialogue replay](../../../../gigacompass/benchmarks/conversations.py) uses `audio-mc-local-replay-v1`. The [historical protocol](../../../../results/s2s/records/audio-mc/v5.json) lists a candidate 452-dialogue inventory. The historical dataset and scorer revisions need confirmation from the archived manifest, judge code and invocation.

## 3. Sample selection

[seeduplex-1.2.6.1](../../../../results/s2s/snapshots/2027-01-01/configurations/audio-mc/seeduplex.md) received the reference dialogue history as text and the final user turn as audio. The model answered directly without delegation. All 452 conversations contribute to the score. The 42 audio-cue cases and 451 cases with complete history are diagnostic subsets.

Use one row per full conversation, in manifest order. The [moss-live-1.1-2026-12-03 breakdown](../../../../results/s2s/snapshots/2027-01-01/configurations/audio-mc/moss-live.md#subsets) covers 132 Inference Memory, 120 Instruction Retention, 83 Self-Coherence and 117 Voice Editing conversations. The 42 audio-cue examples in the [inventory](../../benchmarks.json) are included in the 452. Do not append them as a fifth axis.

Keep attempted, scored and excluded IDs. GPT-Live-1 scored 450/452, GPT-Realtime-2 scored 449/452, and MOSS-Live scored 452/452. Recover the missing IDs and failure reasons before comparing these subsets.

## 4. Preprocessing

<a name="standard-input"></a>

### Standard input for one-command runs

[JSONL · 2 synthetic cases](../../../../examples/audio-mc/manifest.jsonl)

For your own authorized recordings, create `data/s2s/audio-mc/manifest.jsonl` in UTF-8. Write one object per line with exactly these six fields. Resolve audio paths relative to the manifest or `--audio-root`. Replace demo paths and omit or recompute the audio hashes.

| Field | How to fill it |
| --- | --- |
| `id` | Unique nonempty string per case. Use separate IDs for paired conditions. |
| `media` | List the conversation clips in turn order. The demo has two turns. |
| `fields` | Use `system_prompt` for the model instructions. Keep answers in `target`. |
| `target` | Supply `rubrics` as a list of checks for the final answer in context. |
| `groups` | Set `axis` to the evaluated skill and `audio_cue` to a boolean indicating whether an audio cue is present. |
| `metadata` | The demo sets `synthetic=true`. For your own data record its source and revision. |

<details>
<summary>First complete record, formatted for reading</summary>

```json
{
  "fields": {"system_prompt": "Listen and reply to the user."},
  "groups": {"audio_cue": true, "axis": "memory"},
  "id": "a",
  "media": [
    {
      "path": "tone-0.wav",
      "sha256": "dc59b27f6f1041a8e868032a0ea0fcc55fba33e7d70fc96f62196b7bd7e914ce"
    },
    {
      "path": "tone-1.wav",
      "sha256": "6dea2ddcf5f3504412bd5632d1d53ea72f19e9c846f0abb5f551023daf68fd65"
    }
  ],
  "metadata": {"synthetic": true},
  "target": {"rubrics": ["first", "second"]}
}
```

</details>

Run from the repository root after installation. Choose a new output directory. The template writes both the manifest and synthetic audio for offline use.

```sh
gigacompass template audio-mc --output data/s2s/audio-mc-demo
gigacompass validate-data audio-mc --data data/s2s/audio-mc-demo
gigacompass run audio-mc --model gpt-live-1 --data data/s2s/audio-mc-demo --simulate --all --run-id demo
```

Inspect the [simulated cases](../../../../examples/audio-mc/output/README.md) and [summary](../../../../examples/audio-mc/output/aggregation/summary.json). Run these commands on the newly generated local directory. Simulations stay local. See the [community PR steps](../../../../README.md#submit) for measured results.

```sh
ID=$(gigacompass export --run runs/s2s/audio-mc/gpt-live-1/demo)
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

### Source data and other workflows

Convert source columns to UTF-8 JSONL at `data/audio-mc/data.jsonl`. Retain each unique `id`, `axis`, boolean `audio_cue` and nonempty `rubrics`. Append each populated user turn to `turns` with consecutive `index` starting at 1, relative WAV `audio_file` and `sha256`. [Trial replay](../../../../gigacompass/trials.py) accepts unhashed AudioMC turns. [Collection](../../../../gigacompass/collection.py) requires hashes.

Preserve speech repairs, pauses and background sounds. Store prior reference transcripts separately for fixed-context grading. Record decoding, channel mixing and resampling. Collection converts waveforms to mono PCM16 before service rate conversion. Do not replace recordings with transcripts.

## 5. Prompts

The [upstream judge template and history builder](https://huggingface.co/datasets/ScaleAI/audiomc/blob/90ea11040fd05f41cf433b90f97ada45d847c500/README.md) use `openai/o4-mini` to assess the final answer once per rubric. Preserve the explanation and convert each `criteria_met` verdict to a boolean in rubric order.

The local `trial` plugin receives an empty prompt, current WAV and prior generated assistant text. `collection` reads `fields.system_prompt`, defaulting to an empty string. Record the actual system prompt, history policy, transcript source and judge template version. The snapshot does not establish these for every model.

## 6. Inference settings

- [Service collection](../../../../docs/execution.md#persistent-audio-and-independent-tracks) uses `persistent-pcm-v1`, one connection per dialogue. Stream user turns in order. The service owns the history. [Playback](../../../../gigacompass/timeline.py) uses 20 ms frames, a 500 ms quiet interval and a default `fields.reply_timeout_ms` of 10,000. Service errors stop the batch without automatic retries.
- For a local plugin implement `generate(request)` and `assess(turns, rubrics, cue)`. Return text for each turn. Start fresh history per dialogue. Keep rubrics on the evaluation side.
- [moss-live-1.1-2026-12-03](../../../../results/s2s/snapshots/2027-01-01/configurations/audio-mc/moss-live.md) used server mode and revision `1.1-2026-12-03`. Compare the model IDs, audio settings, decoding parameters, transcription and judge versions in the [configuration matrix](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) and linked pages.

## 7. Scoring

Supply one result per dialogue in `grades.jsonl`. For example:

```json
{"id":"example","turns":[{"index":1,"text":"first reply"},{"index":2,"text":"final reply"}],"checks":[true,false]}
```

The [scorer](../../../../gigacompass/benchmarks/conversations.py) gives this dialogue 0 for Average Pass Rate (APR) and 0.5 for Average Rubric Score (ARS). APR averages whether each dialogue passes **all** checks. ARS averages the fraction passed **within each dialogue**. Every valid dialogue has equal weight. The report includes axis counts and the number of valid cue examples.

Missing predictions, service errors and incomplete turn or check counts reduce coverage. Bad turn indexes or non-boolean votes fail validation. A complete all-false judgment is a valid zero. [Snapshot rows 18–19](../../../../results/s2s/snapshots/2027-01-01/benchmarks/audio-mc.md) store percentages. Their unrounded mean contributes one third of Instruction Following. Axis, cue and complete-history breakdowns are diagnostic.

## 8. Differences from upstream

The [paper's fixed-context evaluation](https://arxiv.org/html/2512.14865v1) supplies identical previous user recordings and assistant text to all models and scores the final reply. GigaCompass dialogue replay uses generated replies for earlier turns and reads external assessments. It does not run the official judge. Compare runs only after aligning history, transcription, judge, cue selection and valid IDs. GigaCompass combines APR and ARS into one group score.

## 9. Offline verification

Install from the project root with Python 3.10+ and `python -m pip install -e .`. The two synthetic dialogues need no model or dataset. Expect `coverage.valid=2`, `metrics.apr=0.5`, `metrics.ars=0.75` and `metrics.cues=1`.

```sh
gigacompass trial audio-mc --example
```

With prepared files:

```sh
gigacompass trial audio-mc --data data/audio-mc/data.jsonl --check-data
gigacompass trial audio-mc --data data/audio-mc/data.jsonl --predictions grades.jsonl --output report.json
```

Use a new output path. Incomplete coverage returns exit code 1 after writing the report. For a trusted adapter, replace `--predictions grades.jsonl` with `--provider trusted_module:Adapter`. [Collection judgments](../../../../docs/collection.md#collect-and-regrade) additionally require the observation digest and judge metadata. Replay and simulation do not enter the leaderboard.

## Sample coverage and failure handling

Average overall APR and ARS. Retain scored failures. Use each measure's eligible conversations or turns. Diagnostic axes overlap and cannot be added.

Count a retry of the same item once per planned trial. A valid wrong answer stays in the denominator. Score refusals and silence under the benchmark rule. Distinguish transport errors, service filters and failed judgments from graded answers. Use documented exclusions only. A missing count does not establish zero or full coverage.

[Configuration matrix](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) · [Scoring protocols](../../../../results/s2s/snapshots/2027-01-01/protocols/README.md#sample-coverage-and-failure-handling)
