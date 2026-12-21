from gateway_adapter import RouteRequest, health, route


def test_gateway_route_contract(monkeypatch):
    monkeypatch.setattr("gateway_adapter.call_ollama", lambda prompt, model: "model-output")

    result = route(RouteRequest(prompt="probe", drift_score=0.25, tier="fast"))

    assert result.response == "model-output"
    assert result.tier == "fast"
    assert result.drift_score == 0.25
    assert result.model
    assert result.request_id
    assert result.latency_ms >= 0


def test_gateway_health_contract():
    result = health()
    assert result["status"] == "ok"
    assert result["ollama"].startswith("http")
    assert result["model"]


def test_sampling_options_default_sends_nothing(monkeypatch):
    from gateway_adapter import sampling_options

    monkeypatch.delenv("GATEWAY_SEED", raising=False)
    monkeypatch.delenv("GATEWAY_TEMPERATURE", raising=False)
    assert sampling_options() == {}
    assert health()["options"] == {}


def test_sampling_options_pinned(monkeypatch):
    import gateway_adapter

    monkeypatch.setenv("GATEWAY_SEED", "42")
    monkeypatch.setenv("GATEWAY_TEMPERATURE", "0")
    assert gateway_adapter.sampling_options() == {"seed": 42, "temperature": 0.0}

    sent = {}

    class FakeResponse:
        def raise_for_status(self):
            pass

        def json(self):
            return {"message": {"content": "ok"}}

    class FakeClient:
        def __init__(self, *a, **k):
            pass

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            return False

        def post(self, url, json):
            sent.update(json)
            return FakeResponse()

    monkeypatch.setattr(gateway_adapter.httpx, "Client", FakeClient)
    assert gateway_adapter.call_ollama("probe", "qwen2.5:3b") == "ok"
    assert sent["options"] == {"seed": 42, "temperature": 0.0}
