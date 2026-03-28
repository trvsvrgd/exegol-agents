# Tier Structure

This document describes the two-tier hierarchy: Exegol platform development (Tier 1) and managed repositories (Tier 2).

## Tier 1: Exegol Platform Development

**Owner**: You + AI (vibing). Edits to markdown artifacts fuel Exegol app evolution over time.

**Artifacts** (control the Exegol app):

| Artifact | Purpose |
|----------|---------|
| `TECH_SPEC.md` | Architecture, flow, stack |
| `PLAN.md` | Roadmap, task ledger, verification evidence |
| `PERSONAS.md` | Developer, Agent Manager, Reviewer roles |
| `AGENT_RULES` / `AGENTS.md` | Document-First workflow, PR protocol, service commands |
| `USER_STORIES.md` | Capability list (first-person); source of truth |

**Scope**: The Exegol orchestrator itself (FastAPI, LangGraph, Next.js, MCP sandbox).

---

## Tier 2: Managed Repositories

**Owner**: Exegol (as agent). Exegol accomplishes similar functionality to you, but for individual code repositories.

**Per-repo artifacts**:

| Artifact | Purpose |
|----------|---------|
| Architecture | Tech spec for that repo |
| Plan | Roadmap / task list for that repo |
| Personas | User roles for that repo |
| Rules | Workflow, conventions |

**Additional detail**: Agents running on the platform. `workspace/` (or cloned repos) is the target for agent operations.

---

## Flow

```
Tier 1: You + AI  -->  Markdown  -->  Exegol App
                                        |
Tier 2: Exegol App  -->  Agent Manager  -->  Repo A, Repo B, ...
                              |
                         Each repo: Arch, Plan, Personas, Rules + Agents
```

## Mapping to This Repo

- **Tier 1** applies to `exegol-agents` root: `PLAN.md`, `TECH_SPEC.md`, `PERSONAS.md`, `AGENTS.md`, `USER_STORIES.md`.
- **Tier 2** applies when Exegol targets `workspace/` or external repos: each gets the same artifact structure plus agent execution context.
