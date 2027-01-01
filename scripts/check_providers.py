"""Run the installed or source provider diagnostics with real network access blocked."""
import os
from pathlib import Path
import sys
import unittest
from unittest.mock import patch


def main():
    root = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(root))
    loader = unittest.TestLoader()
    suite = unittest.TestSuite(loader.discover(str(root / "tests"), pattern=pattern)
                               for pattern in ("test_live.py", "test_duplex.py", "test_workflow.py"))
    if not suite.countTestCases():
        raise RuntimeError("Provider tests missing")
    with patch.dict(os.environ, {}, clear=True), \
            patch("socket.socket.connect", side_effect=AssertionError("No outbound sockets")), \
            patch("socket.getaddrinfo", side_effect=AssertionError("No DNS")):
        result = unittest.TextTestRunner(verbosity=2).run(suite)
    return int(not result.wasSuccessful())


if __name__ == "__main__":
    raise SystemExit(main())
