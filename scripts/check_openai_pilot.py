"""Replay a two-case, two-model OpenAI audio pilot without making service calls."""
import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from gigacompass.collection import SUPPORTED, grade, require
from gigacompass.manifests import read

MODELS = ("gpt-live-1", "gpt-realtime-2")


def check(benchmark, data, runs):
    """Verify both models against the same exact input and any saved judgments."""
    rows = [json.loads(line) for line in data.read_text(encoding="utf-8").splitlines()]
    require(len(rows) == 2 and len({row["id"] for row in rows}) == 2, "Expected two distinct cases")
    reports = {}
    for model in MODELS:
        folder = runs / model
        settings = read(folder / "settings.json")
        require(settings["benchmark"] == benchmark and settings["model"] == model
                and settings["limit"] == 2 and settings["simulated"] is False
                and settings["rehearsal"] is False, "Expected a live two-case collection")
        judgments = folder / "review" / "judgments.jsonl"
        saved = folder / "review" / "report.json" if judgments.exists() else folder / "initial-report.json"
        report = grade(data, folder, judgments if judgments.exists() else None)
        require(report["coverage"] == dict(planned=2, valid=2, missing=0, errors=0, excluded=0),
                f"Incomplete grading for {model}")
        require(report["eligible_for_leaderboard"] is False, "Unexpected publication status")
        original = read(saved)
        require(all(original[key] == value for key, value in json.loads(json.dumps(report)).items()),
                f"Saved report differs from replay for {model}")
        reports[model] = report
    return reports


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("benchmark", choices=SUPPORTED)
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--runs", type=Path, required=True)
    args = parser.parse_args()
    reports = check(args.benchmark, args.data, args.runs)
    print(json.dumps({model: report["coverage"] for model, report in reports.items()}))


if __name__ == "__main__":
    main()
