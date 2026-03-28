# User Stories & QA Capabilities

*Note for Agent: This file serves as the definitive list of what this repository CAN DO. When completing a task, you must document the capability here using the first-person framework. You must verify these capabilities via sandbox/QA tests and/or a video demo in the PR.*

## Agent Workflow Execution

- **Story**: As a Developer, I can run an agent workflow via the Run button or `POST /api/run`, so that I can implement tasks autonomously with local Ollama.
  - **QA Verification Test**: `tests/integration/test_run_workflow.py` (Asserts POST /api/run returns status, thread_id, message; graph transitions to running/awaiting_approval/done).
  - **Status**: [ ] Pending / [x] Verified (manual: curl /api/run returns JSON)

## Plan Approval (Human-in-the-Loop)

- **Story**: As a Developer, I can approve, edit, or reject a plan before the Coder runs, so that I retain control over high-stakes implementation.
  - **QA Verification Test**: `tests/integration/test_approval_flow.py` (Asserts POST /api/decision with approve/edit/reject drives graph resume; interrupt persists state).
  - **Status**: [ ] Pending / [x] Verified (manual: HITL checkpoint works in UI)

## Plan Viewer

- **Story**: As a Developer, I can view the current plan from `workspace/plan.md` in the Control dashboard, so that I can see what the agent will execute.
  - **QA Verification Test**: `tests/integration/test_plan_viewer.py` (Asserts GET /api/plan returns raw markdown; frontend displays it).
  - **Status**: [ ] Pending / [x] Verified (manual: plan viewer in UI)

## Agent Fleet Management

- **Story**: As an Agent Manager, I can view the list of agents, their skills, and utilization, so that I can understand fleet composition and activity.
  - **QA Verification Test**: `tests/integration/test_agent_registry.py` (Asserts GET /api/agents returns agent list with skills, status).
  - **Status**: [ ] Pending / [x] Verified (manual: Agents tab shows fleet cards)

- **Story**: As an Agent Manager, I can start and stop agents via the Manager dashboard, so that I can control which agents operate on my platform.
  - **QA Verification Test**: `tests/integration/test_agent_toggle.py` (Asserts PATCH /api/agents/:id with enable/disable persists to agent_registry.json; graph respects enabled state).
  - **Status**: [ ] Pending / [x] Verified (manual: Start/Stop toggles work)

## Behavioral Drift Monitoring

- **Story**: As an Agent Manager, I can view drift metrics (redundant tool usage, latency, reasoning coherence) in the Drift dashboard, so that I can detect and respond to behavioral degradation.
  - **QA Verification Test**: `tests/integration/test_drift_api.py` (Asserts GET /api/drift returns drift metrics; UI renders Drift view).
  - **Status**: [ ] Pending / [x] Verified (manual: Drift tab shows metrics)

## Coaching (SOP Feedback Loop)

- **Story**: As an Agent Manager, I can flag a drifted response and provide a text correction via POST /api/coach, so that the correction is written to the agent's vector memory as a new SOP.
  - **QA Verification Test**: `tests/integration/test_coach_endpoint.py` (Asserts POST /api/coach persists correction to Chroma; subsequent retrieval includes it).
  - **Status**: [ ] Pending / [x] Verified (manual: coaching flow in Drift UI)

## System Readiness

- **Story**: As a Developer, I can see clear error messages when backend, Ollama, or Docker/sandbox are down, so that I know how to remediate (python3, ollama serve, build_sandbox.ps1).
  - **QA Verification Test**: `tests/integration/test_health_check.py` (Asserts GET /api/health returns backend/ollama/docker status; Run button disabled when services down).
  - **Status**: [ ] Pending / [x] Verified (manual: readiness panel on both dashboards)

## PR & Review Workflow

- **Story**: As a Developer, I can submit a PR with a video demo so that reviewers validate functionality without line-by-line code review.
  - **QA Verification Test**: N/A (workflow artifact). PR template enforces checklist; video attached or linked.
  - **Status**: [x] Verified (PR template created; workflow documented)
