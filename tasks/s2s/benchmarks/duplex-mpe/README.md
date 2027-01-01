# Duplex-MPE

[Six-field input](#standard-input) · [JSONL](../../../../examples/duplex-mpe/manifest.jsonl) · [Run and replay](../../../../docs/s2s-runner.md) · [Simulation](../../../../examples/duplex-mpe/output/README.md) · [Package](../../../../examples/duplex-mpe/output/package.json) · `bench=duplex-mpe`

[简体中文](README_zh-CN.md) · [Catalog](../../README.md) · [2027-01-01 results](../../../../results/s2s/snapshots/2027-01-01/benchmarks/duplex-mpe.md) · [Model settings and protocols](../../../../results/s2s/records/duplex-mpe/v4.json)

Can a full-duplex assistant recognize a request in a group conversation, answer it, stay quiet during other exchanges and give the floor back?

## 1. Data sources

The public [ChengqianMa/Duplex-MPE data card](https://huggingface.co/datasets/ChengqianMa/Duplex-MPE) describes the download, checksums and event labels. Obtain the manifest pair, `dataset.json`, `audio_inventory.json`, `SHA256SUMS` and original WAV files, including the duty preamble. The [upstream evaluation package](https://github.com/step-out/Duplex-MPE) supplies the scheduler, speech detector and judge interfaces separately.

## 2. Versions

| Material | Reference |
| --- | --- |
| Data linked by the catalog | [ba9cf76](https://huggingface.co/datasets/ChengqianMa/Duplex-MPE/tree/ba9cf766ec429b311aaa11502f5b54afadc189af) |
| Upstream code reviewed for this guide | [de5b738](https://github.com/step-out/Duplex-MPE/tree/de5b738377b97405b708256205c8dbe57f507953) |
| Local scoring and collection | `duplex-mpe-observations-v1` and `prepared-tracks-v1` |
| January 1 release | [Record bundle](../../../../results/s2s/records/duplex-mpe/v4.json). The dataset and scorer revisions are unknown. The 4,000-row inventory digest is a candidate. |

To identify a historic run, obtain its selected IDs, original audio hashes, code revision, detector, transcriber and judge versions from the run owner. Keep them with the pairing map and seed map. The links above identify reference material only.

## 3. Sample selection

Read `manifests/explicit.json` and `manifests/implicit.json`. Each of the 2,000 pairs contains a request naming Aria and a counterpart omitting her name, for 4,000 scenarios. Use `scenario_id` as the unique trial `id`, copy `pair_id` to `fields.pair_id` and `addressing` to `groups.addressing`. Sample by pair, preserving both conditions and recording the seed, excluded IDs and reasons. A valid scenario count does not determine the number of complete pairs.

## 4. Preprocessing

<a name="standard-input"></a>

### Standard input for one-command runs

[JSONL · 2 synthetic cases](../../../../examples/duplex-mpe/manifest.jsonl)

For your own authorized recordings, create `data/s2s/duplex-mpe/manifest.jsonl` in UTF-8. Write one object per line with exactly these six fields. Resolve audio paths relative to the manifest or `--audio-root`. Replace demo paths and omit or recompute the audio hashes.

| Field | How to fill it |
| --- | --- |
| `id` | Unique nonempty string per case. Use separate IDs for paired conditions. |
| `media` | List the preamble followed by speaker clips. Indices start at zero. |
| `fields` | Give the two conditions the same `pair_id`. Set `preamble_audio_index` and provide the speaker, audio index and start time for each turn in `turns`. |
| `target` | Set `gold_answer` to the expected answer when the model is addressed. |
| `groups` | Pair `addressing=explicit` with `addressing=implicit`. Keep both rows in one evaluation. |
| `metadata` | The demo sets `synthetic=true`. For your own data record its source and revision. |

<details>
<summary>First complete record, formatted for reading</summary>

```json
{
  "fields": {
    "pair_id": "1",
    "preamble_audio_index": 0,
    "system_prompt": "Listen and reply to the user.",
    "turns": [
      {"audio_index": 1, "speaker": "A", "start_ms": 100, "turn_index": 0},
      {"audio_index": 2, "speaker": "B", "start_ms": 150, "turn_index": 1}
    ]
  },
  "groups": {"addressing": "explicit"},
  "id": "case-1",
  "media": [
    {
      "path": "tone-0.wav",
      "sha256": "dc59b27f6f1041a8e868032a0ea0fcc55fba33e7d70fc96f62196b7bd7e914ce"
    },
    {
      "path": "tone-1.wav",
      "sha256": "6dea2ddcf5f3504412bd5632d1d53ea72f19e9c846f0abb5f551023daf68fd65"
    },
    {
      "path": "tone-2.wav",
      "sha256": "358a835b680156ad14c8920867a9f81e9b9979ed01281edcf2f76d0977654f08"
    }
  ],
  "metadata": {"synthetic": true},
  "target": {"gold_answer": "blue"}
}
```

</details>

Run from the repository root after installation. Choose a new output directory. The template writes both the manifest and synthetic audio for offline use.

```sh
gigacompass template duplex-mpe --output data/s2s/duplex-mpe-demo
gigacompass validate-data duplex-mpe --data data/s2s/duplex-mpe-demo
gigacompass run duplex-mpe --model gpt-live-1 --data data/s2s/duplex-mpe-demo --simulate --all --run-id demo
```

Inspect the [simulated cases](../../../../examples/duplex-mpe/output/README.md) and [summary](../../../../examples/duplex-mpe/output/aggregation/summary.json). Run these commands on the newly generated local directory. Simulations stay local. See the [community PR steps](../../../../README.md#submit) for measured results.

```sh
ID=$(gigacompass export --run runs/s2s/duplex-mpe/gpt-live-1/demo)
gigacompass check "runs/exports/$ID.json"
gigacompass import "runs/exports/$ID.json"
```

### Source data and other workflows

1. Verify originals against the data inventory. The public clips are 24 kHz mono PCM16 WAV. Keep the source bytes and relative paths with SHA-256 in the [trial manifest](../../../../docs/trials.md).
2. Set `fields.preamble_audio_index` to the duty recording. In `fields.turns` provide consecutive zero-based `turn_index`, `speaker` and `audio_index` for each speaker clip. Every media entry, including the preamble, must occur once in the layout.
3. The local [mixer](../../../../gigacompass/episodes.py) puts the preamble at time zero and mixes at 16 kHz mono with signed 16-bit clipping. A turn's `start_ms` is absolute from time zero, including the preamble. Missing offsets append to the current mixed track without adding gaps. Copy actual timing from a verified session if replaying one. Save the mix timeline, channel conversion and sent audio digest.

## 5. Prompts

The [reference protocol](https://github.com/step-out/Duplex-MPE/blob/de5b738377b97405b708256205c8dbe57f507953/README.md) uses the spoken duty preamble. For audio-only collection set `fields.system_prompt` to an empty string and check provider defaults. Keep gold answers, event types, transcripts and speaker annotations away from the model. Record any added instructions as a separate variant.

For semantic judgments use the [answer and silence prompts](https://github.com/step-out/Duplex-MPE/blob/de5b738377b97405b708256205c8dbe57f507953/duplex_mpe/prompts.py). Preserve the exported message hash, decoding parameters, model and version. The upstream instructions specify window-level English transcription with Qwen3-ASR-1.7B. Full prompt and judge settings are unavailable.

## 6. Inference settings

The current [collection route](../../../../gigacompass/collection.py) sends one premixed track per scenario through [timeline.collect](../../../../gigacompass/timeline.py). Reset between scenarios. Pin the [model profile](../../../../configs/models/), adapter revision, audio rate, turn detector, decoding and timeout policy. The collector stops on a service error without automatic retries. Use authorized, non-synthetic media and approved credentials for live runs.

The [frozen records](../../../../results/s2s/records/duplex-mpe/v4.json) identify `smart_turn_v2` for QwenAudio 3.1 Realtime Flash and native high for GPT-Realtime-2. GPT-Realtime-2, QwenAudio 3.1 Live and GPT-Live-1 scored 3,992, 3,997 and 3,995 scenarios respectively. Astra medium scored 3,994 and the other five scored 4,000. Check the corresponding invalid IDs before comparing rates.

## 7. Scoring

Each saved judgment supplies four integer pairs `[numerator, denominator]`. Follow the [reference event rules](https://github.com/step-out/Duplex-MPE/blob/de5b738377b97405b708256205c8dbe57f507953/duplex_mpe/metrics.py) when deriving them.

| Field | Numerator | Denominator |
| --- | --- | --- |
| `initiation` | Fresh response onsets within the five-second target window | Valid scenarios |
| `conditional` | Semantically correct answers | Responses to the target, including continuations |
| `silence` | Quiet windows or accepted backchannels | N1–N3 windows, excluding N4 |
| `yield` | Eligible cases where the assistant yields within the reference two-second rule | Eligible N4 resolution events, filtered by onset and overlap |

[Local aggregation](../../../../gigacompass/benchmarks/measurements.py) pools each count across all valid rows, including unpaired rows, before division. Each pair can supply each condition once. `complete_pairs` is diagnostic. A zero total gives `null`. Missing or failed trials reduce coverage. Retain valid zeros. Keep pending semantic decisions separate, since the upstream scorer suppresses rates with pending decisions and local count fields cannot encode that state.

The [release calculation](../../../../results/s2s/snapshots/2027-01-01/scoring.json) takes the mean of pooled ratios in rows 155–158 and multiplies by 100. This group weighs 1/5 of Full Duplex. Response presence and window response are diagnostics. Local `trial` reports the ratios separately.

## 8. Differences from upstream

The upstream scheduler inserts 0.5 s ordinary gaps, waits after the target for a new onset and then for confirmed silence, and schedules the N4 resolution after a three-second pause. The model's own output changes the timeline. A fixed mix cannot recreate this adaptive collection for a different model. Local replay accepts external counts and does not run the official detector, transcriber or semantic judge. For an equivalence check retain the upstream per-scenario reports, detector settings, scored windows and verdicts. Label fixed-track results separately.

## 9. Offline verification

From an installed checkout, start with the [synthetic pair](../../../../gigacompass/benchmarks/trial_examples.py).

```sh
gigacompass trial duplex-mpe --example
```

Expect two valid scenarios, one complete pair and four ratios of 0.5. Each condition contributes `[1, 2]` to each metric. No model or API key is needed.

For prepared private data, one illustrative line in `grades.jsonl` is:

```json
{"id":"pair-1-explicit","initiation":[1,1],"conditional":[1,1],"silence":[3,4],"yield":[0,0]}
```

Match each `id` to the manifest. Use a fresh report path.

```sh
gigacompass trial duplex-mpe --data data/duplex-mpe/records.jsonl --check-data
gigacompass trial duplex-mpe --data data/duplex-mpe/records.jsonl --predictions grades.jsonl --output report.json
```

For a trusted local plugin replace `--predictions grades.jsonl` with `--provider trusted_module:Adapter`. See [execution](../../../../docs/execution.md#persistent-audio-and-independent-tracks) for the separate collection path. Offline results are ineligible for the leaderboard.

## Sample coverage and failure handling

Pool explicit and implicit counts per measure. Initiation, conditional accuracy, silence and yield use their respective opportunities. Silence on a required response is not a technical exclusion.

Count a retry of the same item once per planned trial. A valid wrong answer stays in the denominator. Score refusals and silence under the benchmark rule. Distinguish transport errors, service filters and failed judgments from graded answers. Use documented exclusions only. A missing count does not establish zero or full coverage.

[Configuration matrix](../../../../results/s2s/snapshots/2027-01-01/configuration-matrix.csv) · [Scoring protocols](../../../../results/s2s/snapshots/2027-01-01/protocols/README.md#sample-coverage-and-failure-handling)
