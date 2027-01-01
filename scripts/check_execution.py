"""Rehearse every collection route without credentials, DNS or network sockets."""
import argparse
import csv
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from gigacompass.profiles import service_ids
from gigacompass import collection
from gigacompass.datasets import encode
from gigacompass.manifests import discover
from gigacompass.trials import runners


def check(name, model, root):
    folder = root / name
    if not folder.exists():
        collection.fixture(name, folder)
    data, dest = folder / "manifest.jsonl", folder / model
    obs, = collection.run(name, data, dest, model, 1, simulated=True, rehearse=True)
    if obs.get("error") or not obs["tracks"]:
        raise RuntimeError(f"Failed rehearsal of {name} with {model}")
    labels = None
    if name not in collection.TOOLS:
        if collection.grade(data, dest)["coverage"]["missing"] != 1:
            raise RuntimeError("Unjudged response received credit")
        first = runners()[name].example(name)[1][0].copy()
        for key in ("tracks", "turns", "mode", "actions", "state", "events"):
            first.pop(key, None)
        first.update(observation_sha256=obs["observation_sha256"],
                     judge=dict(model="fixture", version="1", rubric="example"))
        labels = dest / "synthetic-grades.jsonl"
        labels.write_text(encode(first), encoding="utf-8")
    report = collection.grade(data, dest, labels)
    settings = report["collection"]
    if (not report["simulated"] or not settings["rehearsal"] or settings["eligible_for_leaderboard"]
            or settings["execution"] != collection.route(name) or report["coverage"]["valid"] != 1
            or report["model"] != model):
        raise RuntimeError(f"Failed provenance or regrading for {name} with {model}")
    return [name, model, settings["provider"], settings["execution"], len(obs["tracks"]),
            report["coverage"]["valid"], True, False]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    rows = []
    with TemporaryDirectory() as tmp, patch.dict(os.environ, {}, clear=True), \
            patch("socket.socket.connect", side_effect=AssertionError("No sockets")), \
            patch("socket.getaddrinfo", side_effect=AssertionError("No DNS")):
        registered = {spec["id"] for spec in discover().entries("benchmark", "s2s")}
        if registered != set(collection.SUPPORTED):
            raise RuntimeError("Registered benchmarks and collection routes disagree")
        for name in collection.SUPPORTED:
            rows.extend(check(name, model, Path(tmp)) for model in service_ids())
            print(f"Rehearsed {name}", flush=True)
    if len({(r[0], r[1], r[2]) for r in rows}) != len(rows):
        raise RuntimeError("Duplicate route")
    with args.output.open("x", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["benchmark", "model", "provider", "execution", "tracks", "valid",
                         "simulated", "eligible_for_leaderboard"])
        writer.writerows(rows)
    print(f"Verified {len(rows)} rehearsals. No service requests.")


if __name__ == "__main__":
    main()
