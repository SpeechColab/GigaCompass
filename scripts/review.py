"""Recompute selected published aggregates without inference or network access."""
import argparse
from math import isclose
from statistics import mean

if __package__:
    from . import build, snapshot
else:
    import build
    import snapshot


def review(benchmark):
    folder = build.FROZEN
    labels = snapshot.read(folder / "selections.json")["models"]
    metrics = snapshot.rows(folder, "metrics.csv")
    if benchmark == "voicebench":
        rows = {(r["Subset"], r["Metric"]): r for r in metrics if r["Benchmark"] == "VoiceBench"}
        components = [rows[k] for k in (("AlpacaEval", "GPT Score"), ("CommonEval", "GPT Score"),
                                        ("MMSU", "Accuracy"), ("OpenBookQA", "Accuracy"),
                                        ("SD-QA", "Accuracy"))]
        overall, = [r for r in rows.values() if r["Role"] == "Main Value"]
        for model in labels:
            if any(not row[model] for row in components):
                print(model, "— incomplete subset data, aggregate not checked")
                continue
            value = mean(float(row[model]) * (20 if row["Scale"] == "1–5" else 1)
                         for row in components)
            build.require(isclose(value, float(overall[model])), f"QA-5 mismatch for {model}")
            print(model, f"{value:.2f}")
    elif benchmark == "speech-fc":
        row, = [r for r in metrics if r["Benchmark"] == "SpeechFC" and r["Role"] == "Main Value"]
        model, = [name for name, mid in labels.items() if mid == "gpt-live-1"]
        # The contract example records this profile's numerator and denominator.
        example = snapshot.read(build.ROOT / "examples/contracts/speech-fc.json")
        metric, = example["runs"][0]["metrics"]
        value = 100 * metric["numerator"] / metric["denominator"]
        build.require(isclose(value, float(row[model])), f"SpeechFC mismatch for {model}")
        print(model, f"{value:.2f}%")
    else:
        raise ValueError("Unknown benchmark")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("benchmark", choices=["voicebench", "speech-fc"])
    review(parser.parse_args().benchmark)
