"""Check the collection matrix in a temporary directory using synthetic input only."""
import argparse
import csv
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from gigacompass.profiles import service_ids
from gigacompass import episodes, interactions
from gigacompass.collection import TOOLS, fixture, grade, run
from gigacompass.datasets import encode
from gigacompass.manifests import discover, read
from gigacompass.planning import matrix
from gigacompass.submissions import export
from gigacompass.trials import runners


def require(ok):
    if not ok:
        raise RuntimeError("Unexpected simulation, provenance or grading result")


def check_one(registry, model, name, root):
    folder = root / name
    if not folder.exists():
        fixture(name, folder)
    data, dest = folder / "manifest.jsonl", folder / model
    obs, = run(name, data, dest, model, 1, simulated=True)
    require("error" not in obs and obs["tracks"])
    if name not in episodes.PROGRAMS:
        require(len(obs["tracks"]) == 1 + int(name == "fdb-v1-5"))
    else:
        require(all(t.get("transcript") and t["trace"] for t in obs["tracks"]))
    grades = None
    if name not in TOOLS:
        require(grade(data, dest)["coverage"]["missing"] == 1)
        first = runners()[name].example(name)[1][0].copy()
        for key in ("tracks", "turns", "mode", "actions", "state", "events"):
            first.pop(key, None)
        first.update(observation_sha256=obs["observation_sha256"],
                     judge=dict(model="fixture", version="1", rubric="example"))
        grades = dest / "synthetic-grades.jsonl"
        grades.write_text(encode(first), encoding="utf-8")
    report = grade(data, dest, grades)
    require(report["simulated"] and report["coverage"]["valid"] == 1)
    package = export(report, registry, model, read(dest / "settings.json"))
    require(package["origin"] == "simulation" and not package["eligible_for_leaderboard"])
    if name in interactions.TASKS:
        require(obs["tracks"][0]["calls"] and any(e["kind"] == "callback" for t in obs["tracks"]
                                                 for e in t["effects"]["events"]))
    return len(obs["tracks"]), package["origin"], package["review_status"], package["eligible_for_leaderboard"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    rows, tested, sessions = [], 0, 0
    with TemporaryDirectory() as tmp, patch.dict(os.environ, {}, clear=True), \
            patch("socket.socket.connect", side_effect=AssertionError("No sockets")), \
            patch("socket.getaddrinfo", side_effect=AssertionError("No DNS")):
        registry = discover()
        for model in service_ids(registry):
            for spec in matrix(registry, "s2s", model=model)["plans"]:
                name, plan = spec["benchmark"], spec["collection"]
                count, origin, status, eligible = 0, "", "", ""
                if plan["simulation"]:
                    count, origin, status, eligible = check_one(registry, model, name, Path(tmp))
                    sessions += count
                    tested += 1
                rows.append([model, name, spec["trial_protocol"], "simulated" if count else "unsupported",
                             count, plan["judgment"], plan["live"], plan["transport"],
                             origin, status, eligible])
    with args.output.open("x", newline="", encoding="utf-8") as f:
        table = csv.writer(f)
        table.writerow(["model", "benchmark", "trial", "collection", "sessions", "scoring", "live_plan", "transport",
                        "origin", "review_status", "eligible_for_leaderboard"])
        table.writerows(rows)
    print(f"Verified {tested}/{len(rows)} collection combinations in {sessions} synthetic requests")


if __name__ == "__main__":
    main()
