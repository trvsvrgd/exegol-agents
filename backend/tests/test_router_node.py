from pathlib import Path

from app.nodes import router_node as router_module


class _FakeResponse:
    content = (
        '{"intent":"implement","task_description":"Apply requested code changes.","rationale":""}'
    )


class _FakeChatOllama:
    def __init__(self, *args, **kwargs) -> None:
        pass

    def invoke(self, messages):  # noqa: ANN001
        return _FakeResponse()


def test_router_uses_latest_user_text_for_memory_lookup(monkeypatch) -> None:
    captured: dict[str, str] = {}

    def _fake_retrieve(query: str, k: int = 5) -> str:
        captured["query"] = query
        captured["k"] = str(k)
        return ""

    monkeypatch.setattr(router_module, "ChatOllama", _FakeChatOllama)
    monkeypatch.setattr(router_module, "retrieve_relevant", _fake_retrieve)
    monkeypatch.setattr(router_module, "WORKSPACE_PLAN_PATH", Path("/tmp/does-not-exist.md"))

    state = {"messages": [{"role": "user", "content": "Please refactor the drift endpoint."}]}
    result = router_module.router_node(state)

    assert captured["query"] == "Please refactor the drift endpoint."
    assert captured["k"] == "5"
    assert result["routed_intent"] == "implement"


def test_router_continues_when_memory_lookup_fails(monkeypatch) -> None:
    def _failing_retrieve(_query: str, k: int = 5) -> str:  # noqa: ARG001
        raise RuntimeError("vector store unavailable")

    monkeypatch.setattr(router_module, "ChatOllama", _FakeChatOllama)
    monkeypatch.setattr(router_module, "retrieve_relevant", _failing_retrieve)
    monkeypatch.setattr(router_module, "WORKSPACE_PLAN_PATH", Path("/tmp/does-not-exist.md"))

    state = {"messages": [{"role": "user", "content": "Inspect the backend flow."}]}
    result = router_module.router_node(state)

    assert result["status"] == "routed"
    assert result["routed_intent"] == "implement"
