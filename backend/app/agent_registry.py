"""
Registry of graph agents (nodes) for start/stop and safeguard failure state.
Persisted to a JSON file so enabled state survives server restart.
"""

import json
import threading
from pathlib import Path

# Node IDs that correspond to "agents" the user can enable/disable
AGENT_IDS = ["router", "approval", "coder", "evaluator", "explorer"]

# Human-readable names and descriptions (Star Wars / Exegol theme)
AGENT_META: dict[str, dict[str, str | list[str]]] = {
    "router": {
        "name": "Router",
        "description": "Assesses intent and routes to implement, plan-only, or explore.",
        "skills": ["Intent classification", "Task routing", "Ollama inference"],
    },
    "approval": {
        "name": "Approval (HITL)",
        "description": "Human-in-the-loop checkpoint before the Coder executes.",
        "skills": ["Plan review", "Approve / reject / edit", "State interrupt"],
    },
    "coder": {
        "name": "Coder",
        "description": "Implements tasks in the sandbox using MCP tools.",
        "skills": ["Code generation", "Sandbox execution", "File and run tools"],
    },
    "evaluator": {
        "name": "Evaluator",
        "description": "Reviews Coder output against the plan; triggers retries on failure.",
        "skills": ["Output evaluation", "Structured feedback", "Retry loop"],
    },
    "explorer": {
        "name": "Explorer",
        "description": "Read-only codebase exploration and search.",
        "skills": ["Read-only MCP", "Search and list", "Ollama inference"],
    },
}

_DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "agent_registry.json"
_lock = threading.Lock()
_enabled: dict[str, bool] = {aid: True for aid in AGENT_IDS}
_failures: dict[str, str] = {}  # node_id -> message (safeguard or error)


def _load() -> None:
    global _enabled, _failures
    if not _DATA_PATH.exists():
        return
    try:
        raw = _DATA_PATH.read_text(encoding="utf-8")
        data = json.loads(raw)
        for aid in AGENT_IDS:
            if aid in data.get("enabled", {}):
                _enabled[aid] = bool(data["enabled"][aid])
        # failures are not persisted; they clear on restart
    except (json.JSONDecodeError, OSError):
        pass


def _save() -> None:
    _DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    _DATA_PATH.write_text(
        json.dumps({"enabled": _enabled}, indent=2),
        encoding="utf-8",
    )


def is_enabled(node_id: str) -> bool:
    with _lock:
        _load()
        return _enabled.get(node_id, True)


def set_enabled(node_id: str, enabled: bool) -> None:
    if node_id not in AGENT_IDS:
        raise ValueError(f"Unknown agent: {node_id}")
    with _lock:
        _load()
        _enabled[node_id] = enabled
        if enabled:
            _failures.pop(node_id, None)
        _save()


def record_safeguard_failure(node_id: str, message: str) -> None:
    """Record that a safeguard triggered (e.g. evaluator max retries). Optionally auto-disable."""
    with _lock:
        _load()
        _failures[node_id] = message
        # Auto-disable so the agent is "stopped" until the user re-enables
        _enabled[node_id] = False
        _save()


def clear_failure(node_id: str) -> None:
    with _lock:
        _failures.pop(node_id, None)


def get_failure(node_id: str) -> str | None:
    with _lock:
        return _failures.get(node_id)


def get_agents(drift_data: dict | None = None) -> list[dict]:
    """
    Return list of agent dicts for the Manager UI: id, name, description, skills,
    enabled, status (idle | running | failed), failure_message, utilization from drift.
    """
    with _lock:
        _load()
    latency = (drift_data or {}).get("latency_by_node") or {}
    token_usage = (drift_data or {}).get("token_usage_by_node") or {}
    agents = []
    for aid in AGENT_IDS:
        meta = AGENT_META.get(aid, {})
        failure = _failures.get(aid)
        status = "failed" if failure else "idle"
        utilization = {
            "run_count": latency.get(aid, {}).get("count", 0),
            "avg_latency_sec": latency.get(aid, {}).get("avg_sec"),
            "avg_tokens": token_usage.get(aid, {}).get("avg_tokens"),
            "total_tokens": token_usage.get(aid, {}).get("total_tokens"),
        }
        agents.append({
            "id": aid,
            "name": meta.get("name", aid),
            "description": meta.get("description", ""),
            "skills": meta.get("skills", []),
            "enabled": _enabled.get(aid, True),
            "status": status,
            "failure_message": failure,
            "utilization": utilization,
        })
    return agents


class AgentDisabledError(Exception):
    """Raised when execution would run a node that the user has disabled."""

    def __init__(self, node_id: str):
        self.node_id = node_id
        super().__init__(f"Agent '{node_id}' is disabled. Enable it in the Manager to run.")


# Load once at import
_load()
