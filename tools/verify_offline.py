"""Run the complete repository pytest suite without starting a model service."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]



def main() -> int:
    return subprocess.run(
        [sys.executable, "-m", "pytest", "-q"],
        cwd=ROOT,
        check=False,
    ).returncode


if __name__ == "__main__":
    raise SystemExit(main())
