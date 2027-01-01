# VoiceBench · Spoken QA and auxiliary subsets

[Published results](../results/s2s/snapshots/2027-01-01/benchmarks/voicebench.md) · [Upstream repository](https://github.com/MatthewCYM/VoiceBench) · [Dataset](https://huggingface.co/datasets/hlt-lab/voicebench)

## Prepare an evaluation

1. Pin the upstream code and data revisions. The inventory uses `alpacaeval_full` with 636 prompts. The smaller `alpacaeval` split has 199. Confirm the exact split of any historical run before treating it as comparable.
2. Use the same input audio for each provider. Keep the sample ID, prompt, model revision, output channel, and any transcription model. Save provider failures separately from incorrect responses.
3. Follow the [upstream inference and evaluation instructions](https://github.com/MatthewCYM/VoiceBench#readme). Record the judge version and prompt for open answers. Preserve individual SD-QA diagnostics alongside the selected accuracy.
4. Enter the two GPT scores on their original scale and the three accuracies on 0–100. Retain the five IFEval rows and AdvBench refusal rate in their respective capabilities.

## Reproduce the QA-5 summary offline

QA-5 is an S2S leaderboard selection. It uses AlpacaEval and CommonEval GPT Score × 20, plus MMSU, OpenBookQA and SD-QA accuracy. Divide the sum by five. All five inputs are required.

Row 9 is a diagnostic mean. Add the five QA scores on the 0–100 scale, IFEval Final Score × 100 (row 32) and AdvBench refusal rate × 100 (row 193), then divide by seven. This mean adds no weight to the leaderboard.

Run the following command from the repository root to recompute all ten five-input means. The published components give 90.33 for gpt-live-1.2 (astra, high), 88.91 for gpt-live-1 (astra, medium) and 88.23 for Doubao.

```sh
python3 scripts/review.py voicebench
```

Expected examples include QwenAudio 3.1 Live at 87.70 and QwenAudio 3.1 Realtime Plus at 89.66. The script uses unrounded inputs. IFEval and AdvBench remain visible in the benchmark table and separate in the capability view. The aggregate row enters Intelligence once.
