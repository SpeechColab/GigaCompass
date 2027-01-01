# SpeechFCEval · Spoken function calling

[Published results](../results/s2s/snapshots/2027-01-01/benchmarks/speech-fc.md) · [Dataset, schema and evaluator references](https://huggingface.co/datasets/FunAudioLLM/SpeechFCEval/blob/main/README.md)

## Prepare an evaluation

Use the five subsets in the upstream release. Check that the manifest matches this inventory before reproducing the 1,914-item run.

| Subset | Examples | Audio |
| --- | ---: | --- |
| BFCL Single | 578 | English synthetic |
| BFCL Parallel | 372 | English synthetic |
| SmartInteract | 668 | Chinese synthetic |
| ACEBench Single | 208 | Chinese human |
| ACEBench Parallel | 88 | Chinese human |

1. Preserve sample IDs, audio bytes, pauses, tool schemas and system instructions. Record the playback mode and endpointing settings.
2. Request one model response per example. Keep the original response and parse structured calls or serialized tool output. Do not perform the requested actions.
3. Use the appropriate upstream subset evaluator to check functions and arguments. Record parse failures, timeouts and retry policy. For parallel calls, preserve the full set of requested calls.
4. Count correct examples across the five subsets and divide by the full evaluated count. Record each subset's numerator and denominator. An equal average of five percentages would change the contribution of differently sized subsets.

The [MOSS profile](../results/s2s/snapshots/2027-01-01/configurations/speech-fc/moss-live.md) reports **74.86% on 1,905/1,914 items (99.53% coverage) with 9 technical skips**. The supplementary table separates per-subset accuracy and micro-averaged tool-call metrics.

## Check the adjusted GPT-Live-1 result offline

```sh
python3 scripts/review.py speech-fc
```

The snapshot notes report 1,197 correct results out of 1,914, or **62.54%**. The run includes 460 repeated parallel items. Pauses were shortened for 313 examples. See the [configuration page](../results/s2s/snapshots/2027-01-01/configurations/speech-fc/gpt-live-1.md) for the input adjustment.

The command verifies the aggregate arithmetic against the matrix. The original model outputs and example-level labels are not distributed here, so it does not independently rejudge individual calls.
