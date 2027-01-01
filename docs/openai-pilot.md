# Check collection and replay with two OpenAI audio profiles

[Collection](collection.md) · [Staging](staging.md) · [Scoring](trials.md) · [Providers](duplex-providers.md)

Choose two distinct cases from the same benchmark. Use the same input manifest
for `gpt-live-1` and `gpt-realtime-2`. For example, a VoiceBench check can use
one MMSU question and one OpenBookQA question. The checker compares saved
observations and grades against a local replay. Passing the check does not
establish model accuracy or eligibility for the published leaderboard.

## Collect and replay two cases

Stage a two-line manifest with real audio you may send to the provider.
Keep the manifest, media and run folders private. Supply `OPENAI_API_KEY`
through your secret manager. The sample below uses SpeechFC, whose strict
tool matching runs locally. The two live commands can incur charges.
Multi-turn tasks may require several sessions per case. Set account limits
before running them.

```sh
set -eu
data=data/speech-fc/pilot/trial/manifest.jsonl
runs=runs/pilot/speech-fc
for model in gpt-live-1 gpt-realtime-2
do
  python3 -m gigacompass.collection run speech-fc --model "$model" \
    --data "$data" --limit 2 --live --run "$runs/$model"
  python3 -m gigacompass.collection grade --data "$data" \
    --run "$runs/$model" --output "$runs/$model/initial-report.json"
done
python3 scripts/check_openai_pilot.py speech-fc --data "$data" --runs "$runs"
```

For a task with external grades, save each model's [bound judgments](collection.md)
in `<model>/review/judgments.jsonl`. Give the grade command
`--judgments "$runs/$model/review/judgments.jsonl"` and write the final report
to `"$runs/$model/review/report.json"`. Use the benchmark's rubric.
The checker runs offline. It validates the live collection flags, the two input
IDs, media, model settings, observation bindings, coverage and saved report
against a fresh replay. It does not authenticate service logs or call the judge again.

## Interpret the results

- For single-turn QA, document the transcript and reference judgment. For FDB v3, distinguish strict tool matching from semantic matching. Report a conditional metric with no eligible attempts as unavailable.
- Replaying recorded user turns with local tools or callbacks checks the interaction path. It cannot validate a full interactive simulator.
- For MultiTalkBench, report the duration of any excerpts. For DuplexLedger, document the wait strategy between turns. A short diagnostic cannot establish full-session timing, memory or interruption performance.
