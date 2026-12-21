"""Record the inference environment for a fresh drift_orchestrator rerun.

Queries the local Ollama API for its version and the exact digests of the
reference models, and records the gateway sampling pins, so a rerun can be
compared against another rerun (or reported honestly) without guessing.

Usage:
    python tools/record_run_env.py                      # prints JSON
    python tools/record_run_env.py --out results/run_env.json

Only standard library; talks to OLLAMA_HOST (default http://127.0.0.1:11434).
"""
from __future__ import annotations

import argparse
import json
import os
import platform
import subprocess
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REFERENCE_MODELS = ("qwen2.5:3b", "mistral", "phi3:mini")


def _get_json(url: str, timeout: float = 10.0) -> dict:
    with urllib.request.urlopen(url, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _normalize(name: str) -> str:
    return name if ":" in name else f"{name}:latest"


def _git_commit() -> str | None:
    try:
        out = subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True, check=True
        )
        return out.stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def collect(host: str, models: tuple[str, ...] = REFERENCE_MODELS, fetch=_get_json) -> dict:
    host = host.rstrip("/")
    version = fetch(f"{host}/api/version").get("version")
    installed = {
        _normalize(m.get("name", "")): {"digest": m.get("digest"), "size": m.get("size")}
        for m in fetch(f"{host}/api/tags").get("models", [])
    }
    model_records = {}
    for model in models:
        entry = installed.get(_normalize(model))
        model_records[model] = entry if entry else {"digest": None, "missing": True}
    return {
        "recorded_at": datetime.now(timezone.utc).isoformat(),
        "repository_commit": _git_commit(),
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "ollama_host": host,
        "ollama_version": version,
        "models": model_records,
        "gateway_sampling": {
            "GATEWAY_SEED": os.getenv("GATEWAY_SEED") or None,
            "GATEWAY_TEMPERATURE": os.getenv("GATEWAY_TEMPERATURE") or None,
        },
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--host", default=os.getenv("OLLAMA_HOST", "http://127.0.0.1:11434"))
    parser.add_argument("--out", type=Path, default=None)
    args = parser.parse_args(argv)
    record = collect(args.host)
    text = json.dumps(record, indent=2, sort_keys=True) + "\n"
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text, encoding="utf-8")
    sys.stdout.write(text)
    missing = [m for m, r in record["models"].items() if r.get("missing")]
    if missing:
        sys.stderr.write(f"warning: reference models not installed: {', '.join(missing)}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
