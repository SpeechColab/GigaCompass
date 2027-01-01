"""Exercise the public CLI for every supported one-command pair, without any credentials."""
from contextlib import redirect_stderr, redirect_stdout
import argparse
import csv
import json
import io
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from gigacompass.profiles import service_ids
from gigacompass.__main__ import main
from gigacompass.catalog import ROOT
from gigacompass.collection import require
from gigacompass.run_submission import records
from gigacompass.manifests import discover, read
from gigacompass.preview import capabilities
from gigacompass.runner import RUNNERS


def cli(*args):
    with redirect_stdout(io.StringIO()) as output:
        require(main(list(map(str, args))) == 0, "Failed " + str(args))
    return output.getvalue().strip()


def check_submission(root, folder, result):
    path = folder / "package.json"
    ident = cli("export", "--run", folder, "--output", path)
    require(cli("check", path) == ident, "Inconsistent export ID")
    inbox = root / "pending"
    imported = Path(cli("import", path, "--inbox", inbox))
    require(imported == inbox / (ident + ".json") and imported.read_bytes() == path.read_bytes(),
            "Import changed the package")
    package = read(path)
    require(package["origin"] == "simulation" and package["review_status"] == "pending" and
            not package["eligible_for_leaderboard"] and package["coverage"]["valid"] == result["planned"],
            "Incorrect simulation or coverage labels")
    with redirect_stderr(io.StringIO()) as err:
        try:
            main(["check", str(path), "--for-pr"])
        except SystemExit as exc:
            require(exc.code == 2 and "local only" in err.getvalue(), "Unexpected PR rejection")
        else:
            raise AssertionError("PR preflight accepted a simulation")


def example(name, folder, result, refresh):
    # The source is always the fresh, network-blocked CLI simulation in this process.
    public = ROOT / "examples" / name / "output"
    if refresh:
        require(result["simulated"] and all(r["metadata"]["synthetic"] for r in records(folder / "samples.jsonl")),
                "Only synthetic examples may be published")
        for rel in ("samples.jsonl", "observations.jsonl", "judgments.jsonl", "scores.jsonl",
                    "config.json", "package.json", "aggregation/summary.json", "aggregation/metrics.csv",
                    "aggregation/subsets.csv", "aggregation/report.md", "aggregation/exclusions.csv"):
            dest = public / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            if rel.endswith(".json"):
                dest.write_text(json.dumps(read(folder / rel), ensure_ascii=False, indent=2, sort_keys=True)
                                + "\n", encoding="utf-8")
            else:
                dest.write_bytes((folder / rel).read_bytes())
    require(read(public / "config.json") == read(folder / "config.json"), "Changed demo settings for " + name)
    require(records(public / "samples.jsonl") == records(folder / "samples.jsonl"), "Changed samples for " + name)
    if name != "fdb-v3":  # The FDB v3 test handles its variable first-call timing separately.
        require(read(public / "aggregation/summary.json") == result, "Changed demo metrics for " + name)
        require(records(public / "scores.jsonl") == records(folder / "scores.jsonl"), "Changed scores for " + name)


def check(root, refresh=False, matrix=None):
    verified = []
    registry = discover(task="s2s")
    for name in sorted(RUNNERS):
        data = root / "data" / name
        cli("template", name, "--output", data)
        cli("validate-data", name, "--data", data)
        available = service_ids(registry, capabilities(name))
        excluded = sorted(set(service_ids(registry)) - set(available))
        if excluded:
            print(name, "lacks required capabilities", capabilities(name), excluded)
        for model in available:
            folder = root / "runs" / "s2s" / name / model / "demo"
            cli("run", name, "--model", model, "--data", data, "--runs-root", root / "runs",
                "--all", "--simulate", "--run-id", "demo")
            summary = folder / "aggregation/summary.json"
            result = read(summary)
            require(result["coverage"] == 1 and result["simulated"] and not result["eligible_for_leaderboard"],
                    "Incomplete simulation")
            cli("aggregate", "--run", folder)
            require(read(summary) == result, "Offline aggregation changed the result")
            check_submission(root, folder, result)
            if model == "gpt-live-1":
                example(name, folder, result, refresh)
            profile = read(folder / "config.json")["profile"]
            effective = profile["effective"]
            delegation = effective["parameters"].get("delegation", {})
            verified.append(dict(benchmark=name, profile=model, provider=effective["provider"],
                                 service_model=effective["model"], backend=delegation.get("backend"),
                                 reasoning_effort=effective["parameters"].get(
                                     "reasoning_effort", delegation.get("reasoning_effort")),
                                 cases=result["planned"],
                                 coverage=result["coverage"], mode="simulation", aggregation="passed",
                                 export_check_import="passed", pr="rejected", profile_sha256=profile["profile_sha256"]))
        print("Verified", name, len(available), flush=True)
    require(verified, "No simulation pairs discovered")
    if matrix:
        with matrix.open("x", newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(verified[0]))
            writer.writeheader()
            writer.writerows(verified)
    print("Verified", len(verified), "simulations, aggregations, exports, checks, imports and simulation PR rejections")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh-examples", action="store_true",
                        help="replace published demo files using fresh gpt-live-1 simulations")
    parser.add_argument("--matrix", type=Path, help="Write verified one-command pairs to a new CSV")
    args = parser.parse_args()
    with TemporaryDirectory() as tmp, patch.dict(os.environ, {}, clear=True), \
            patch("socket.socket.connect", side_effect=AssertionError("No network")), \
            patch("socket.getaddrinfo", side_effect=AssertionError("No DNS")):
        check(Path(tmp), args.refresh_examples, args.matrix)
