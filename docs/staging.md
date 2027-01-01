# Stage selected local data

Download only the splits you intend to evaluate from the sources listed in the
[benchmark guides](../tasks/s2s/benchmarks). Obtain permission for restricted
audio separately. This importer runs locally and uses no credentials. Place the
authorized files under `data/` or specify independent source folders. The Git
repository contains neither the corpus nor the generated cache.

## Smoke test with no external data

~~~sh
python -m gigacompass.collection fixture speech-fc runs/raw
python -m gigacompass.staging speech-fc --revision demo \
  --source sample runs/raw/manifest.jsonl runs/raw
python -m gigacompass trial speech-fc --check-data \
  --data data/speech-fc/demo/trial/manifest.jsonl
~~~

Expect one selected item and one media file. This generated fixture is offline only.
For actual data use a new `--revision`, the true release ID if available, and the
right split labels. The command will never overwrite a previous destination.
Use `--data-root` to change the cache root. A complete import writes four items.

| File | Contents |
| --- | --- |
| `source.json` | Revision, protocol, recipe, source hashes, selection limit and counts |
| `selection.jsonl` | Source ID, source record position, sample digest, normalized digest and presence of source checksums |
| `manifest.jsonl` | Private trial records with relative media paths |
| `media/` | One copy per file digest and extension, without conversion |

Each `--source` takes a split name, a JSONL manifest and a media root in that
order. The importer expects the [trial schema](trials.md). It also accepts
SpeechFC's public row format, the AdvBench `index` and `audio_path` format,
and dialogue rows with per-turn audio files. Supply prepared, correctly selected
manifests for the other tasks. The importer does not infer the official test split
or construct missing upstream environments. It checks supplied hashes and records
whether each checksum came from the source. A computed hash alone does not
establish the origin of a file. Keep original manifests for provenance.

## Multiple VoiceBench subsets

~~~sh
python -m gigacompass.staging voicebench --revision local-v1 \
  --source alpacaeval_full data/raw/alpacaeval_full/records.jsonl data/raw/alpacaeval_full \
  --source commoneval data/raw/commoneval/records.jsonl data/raw/commoneval \
  --source advbench data/raw/advbench/data.jsonl data/raw/advbench \
  --prompt-file data/raw/system.txt --per-source-limit 1
~~~

Supply the exact system prompt file for records missing their system prompt.
An intentionally empty file means no instruction. An existing record prompt
wins. Interleaved text requires a custom adapter. With a limit, selection is a
prefix **per source**, in command order. Without the limit all rows are selected.
The ID prefix makes equal local IDs in different subsets distinct. Use the new
IDs for judgments. Keep the mapping private. To compute QA-5 supply all five
required splits. IFEval and AdvBench are separate measurements.

Supported VoiceBench split IDs are `alpacaeval_full`, `commoneval`, `mmsu`,
`openbookqa`, `sd-qa`, `ifeval` and `advbench`. OAB uses `reasoning_qa`,
`trivia_qa`, `web_questions`, `llama_questions` and `alpaca_eval`. OAB4 excludes
the last split. Specify the directory containing `audio/` as the media root when
the manifest and recordings are in different directories. Preserve playback
order when importing paired audio. Use the resulting manifest with [collection](collection.md)
or [offline replay](trials.md).
