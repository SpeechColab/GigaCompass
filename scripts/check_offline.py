"""Run on a trusted checkout. All model services are simulated and pip indexes are disabled."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--matrix", type=Path, help="Save a new per-combination test CSV")
    parser.add_argument("--runner-matrix", type=Path, help="Save the one-command simulation CSV")
    args = parser.parse_args()
    env = {k: os.environ[k] for k in ("PATH", "SYSTEMROOT", "TEMP", "TMP", "LANG", "LC_ALL") if k in os.environ}
    with TemporaryDirectory() as tmp:
        folder = Path(tmp)
        env.update(HOME=tmp, PYTHONNOUSERSITE="1", PYTHONDONTWRITEBYTECODE="1", PIP_NO_INDEX="1",
                   PIP_CONFIG_FILE=os.devnull, PIP_DISABLE_PIP_VERSION_CHECK="1", PYTHONUTF8="1")

        def run(*args):
            subprocess.run([sys.executable, "-B", *args], cwd=ROOT, env=env, check=True)

        run("-m", "gigacompass", "validate")
        run("scripts/build.py", "--check")
        run("-m", "unittest", "discover", "-s", "tests")
        run("scripts/check_providers.py")
        run("scripts/check_contributions.py")
        run("scripts/check_workflows.py", str(folder / "suite"))
        run("scripts/check_collection.py", str(args.matrix.resolve() if args.matrix else folder / "matrix.csv"))
        run("scripts/check_runners.py", "--matrix",
            str(args.runner_matrix.resolve() if args.runner_matrix else folder / "runner.csv"))
        run("-m", "gigacompass.candidate", "--output", str(folder / "review"))
        run("scripts/check_install.py")
        print("Trusted checkout verified. No publication or service validation.")


if __name__ == "__main__":
    main()
