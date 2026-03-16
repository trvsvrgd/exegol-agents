import asyncio

from app import main


def _end_event_line(thread_id: str) -> str:
    return (
        f"2026-03-16 00:00:00 | INFO | thread_id={thread_id} | "
        "node=coder event=end duration_sec=0.25 tool_calls=2\n"
    )


def test_get_drift_returns_default_payload_when_log_missing(monkeypatch, tmp_path) -> None:
    monkeypatch.setattr(main, "LOG_PATH", tmp_path / "missing.log")

    result = asyncio.run(main.get_drift())

    assert result["entries_analyzed"] == 0
    assert result["error"] == "exegol.log not found"
    assert result["redundant_tool_usage"]["max_tool_calls_in_run"] == 0


def test_get_drift_processes_only_recent_10000_lines(monkeypatch, tmp_path) -> None:
    log_path = tmp_path / "exegol.log"
    log_path.write_text(
        "".join(_end_event_line(f"thread-{i}") for i in range(10050)),
        encoding="utf-8",
    )
    monkeypatch.setattr(main, "LOG_PATH", log_path)

    result = asyncio.run(main.get_drift())

    assert result["entries_analyzed"] == 10000
    assert result["reasoning_coherence"]["total_sessions"] == 10000
