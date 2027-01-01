"""Read the same release assets in a checkout and in a wheel."""
import json
from pathlib import Path

DEFAULT_TASK = "s2s"
_PACKAGE = Path(__file__).resolve().parent
ROOT = _PACKAGE if (_PACKAGE / "tasks").is_dir() else _PACKAGE.parent


def catalog(path=None):
    path = path or ROOT / "tasks" / DEFAULT_TASK / "benchmarks.json"
    return json.loads(path.read_text(encoding="utf-8"))
