# Application Personas

*Note for Agent: Every persona listed here MUST have at least one corresponding capability mapped in `USER_STORIES.md`. If a new role is discovered during development, define it here immediately.*

## 1. Developer

- **Description**: Technical user who drives agent workflows via the Control dashboard. Submits prompts, approves or edits plans before the Coder runs, and monitors execution. Primary consumer of the Run button, plan viewer, and activity feed.
- **Goals**: Needs to implement tasks autonomously with local Ollama; retain control over high-stakes code changes; see real-time execution status and plan content.
- **Pain Points**: Uncertainty about service readiness (backend/Ollama/Docker); lack of visibility into what the agent will execute before approval; unclear error messaging when dependencies are down.
- **SOC 2 Access Level**: Read/Write in local dev. Full access to Control dashboard (chat, plan, approval). No production deployment or multi-tenant access in current phase.

## 2. Agent Manager

- **Description**: Operational owner responsible for the agent fleet. Uses the Manager dashboard to view agents, their skills and utilization, monitor behavioral drift, and apply coaching corrections. Can start/stop agents to control platform activity.
- **Goals**: Needs visibility into fleet composition and drift metrics; ability to correct drifted behavior via SOP feedback; control over which agents are active.
- **Pain Points**: Difficulty tracking which agents are performing well; lack of feedback loop when agents produce suboptimal outputs; no centralized control to disable problematic agents.
- **SOC 2 Access Level**: Read/Write for agent registry and coaching. Dashboard access to Manager views (Overview, Agents, Drift). Evaluator safeguard (max retries) can auto-disable agents on repeated failure.

## 3. Reviewer

- **Description**: Human who validates PRs via video demonstration. Approves only when the demo video is viewable and proves the claimed capabilities. May overlap with Developer or Agent Manager.
- **Goals**: Needs to validate functionality without line-by-line code review; fast-forwardable showcase to confirm behavior.
- **Pain Points**: PRs without demos; inaccessible or broken video links.
- **SOC 2 Access Level**: Same as Developer/Agent Manager depending on context. Approval gate: no merge until video viewable and capabilities proven.
