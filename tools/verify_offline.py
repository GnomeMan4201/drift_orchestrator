"""Run the focused local contract suite without starting a model service."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
TEST_FILES = (
    "tests/test_audit.py",
    "tests/test_policy.py",
    "tests/test_controlplane_invariants.py",
    "tests/test_pyflakes_baseline.py",
    "tests/test_gateway_adapter.py",
)


def main() -> int:
    return subprocess.run(
        [sys.executable, "-m", "pytest", "-q", *TEST_FILES],
        cwd=ROOT,
        check=False,
    ).returncode


if __name__ == "__main__":
    raise SystemExit(main())
