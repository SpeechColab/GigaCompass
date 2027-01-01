"""Create a fresh synthetic run matrix using the public CLI."""
import argparse
from contextlib import redirect_stdout
from io import StringIO
import json
import os
from pathlib import Path
import sys
from unittest.mock import patch


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path, help="new local directory for fixtures and runs")
    folder = parser.parse_args().destination.resolve()
    folder.mkdir(parents=True, exist_ok=False)
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from gigacompass.__main__ import main as cli
    from gigacompass.profiles import service_ids

    def invoke(*args):
        output = StringIO()
        with redirect_stdout(output):
            rc = cli([*args, "--runs-root", str(folder / "runs")])
        if rc:
            raise RuntimeError(output.getvalue())
        return output.getvalue()

    matrix = []
    with patch.dict(os.environ, {}, clear=True), \
            patch("socket.socket.connect", side_effect=AssertionError("No sockets")), \
            patch("socket.getaddrinfo", side_effect=AssertionError("No DNS")):
        for i, model in enumerate(service_ids()):
            run = f"sample-{i+1}"
            args = ["--example"] if not i else ["--offline"]
            result = json.loads(invoke("evaluate", "--benchmark", "fdb-v3", "--simulate", "--model",
                                       model, "--run", run, "--data-root", str(folder / "data"), *args))
            invoke("verify", "--run", run)
            invoke("report", "--run", run)
            counts = result["overall"]
            if (counts["valid"], counts["zero"], counts["correct"], counts["attempts"]) != (2, 1, 1, 2):
                raise RuntimeError(f"Unexpected diagnostic results for {model}")
            if result["eligible_for_leaderboard"] or not result["simulated"]:
                raise RuntimeError("Expected local diagnostics")
            matrix.append(result)
            print(model, "verified")
    (folder / "matrix.json").write_text(json.dumps(matrix, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
