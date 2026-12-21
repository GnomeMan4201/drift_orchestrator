import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location(
    "record_run_env", Path(__file__).resolve().parents[1] / "tools" / "record_run_env.py"
)
record_run_env = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(record_run_env)


def _fake_fetch(url, timeout=10.0):
    if url.endswith("/api/version"):
        return {"version": "0.0.test"}
    if url.endswith("/api/tags"):
        return {
            "models": [
                {"name": "qwen2.5:3b", "digest": "sha256:aaa", "size": 1},
                {"name": "mistral:latest", "digest": "sha256:bbb", "size": 2},
            ]
        }
    raise AssertionError(url)


def test_collect_records_version_digests_and_missing(monkeypatch):
    monkeypatch.setenv("GATEWAY_SEED", "7")
    monkeypatch.delenv("GATEWAY_TEMPERATURE", raising=False)
    rec = record_run_env.collect("http://ollama.invalid/", fetch=_fake_fetch)

    assert rec["ollama_version"] == "0.0.test"
    assert rec["ollama_host"] == "http://ollama.invalid"
    assert rec["models"]["qwen2.5:3b"]["digest"] == "sha256:aaa"
    assert rec["models"]["mistral"]["digest"] == "sha256:bbb"
    assert rec["models"]["phi3:mini"] == {"digest": None, "missing": True}
    assert rec["gateway_sampling"] == {"GATEWAY_SEED": "7", "GATEWAY_TEMPERATURE": None}
