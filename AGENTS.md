# Overseer Repository Guide

Overseer is a provider-neutral set of agent instructions, Codex role definitions, documentation, examples, and a static validation utility. It does not require a hosted service, a database, or an application-specific integration, and it does not ship an executable runner or hidden dispatcher.

## Execution modes

Select exactly one primary role for each task:

- `overseer_no_orchestrator`: one agent performs implementation, verification, finalization, and architecture review; it does not launch workers or reviewers.
- `overseer` (Overseer Loop): the multi-agent coordinator. It coordinates specialist workers, runs the Integration Gate, invokes independent `final_analyzer` and `architecture_reviewer` roles, then invokes read-only `looper`.
- `overseer_no_orchestrator_looper`: one agent performs all work and runs finalization, architecture review, and Looper decisions internally; it does not launch other agents.

These modes are alternatives, not nested managers. Do not start multiple primary modes for the same task. The single-agent modes must disclose that their internal reviews are self-reviews, not independent approvals.

## Overseer Loop operating model

The `overseer` role is the only manager in multi-agent mode. It receives the user's request, preserves one Task Contract, classifies scope and risk, decomposes independent work, assigns bounded roles, tracks dependencies and failures, and owns integration and final status.

The closing path is:

`OVERSEER -> WORKERS -> INTEGRATION GATE -> FINAL_ANALYZER -> ARCHITECTURE_REVIEWER -> LOOPER`

`final_analyzer` independently compares the original request, Overseer report, and actual work product and returns `PASS` or `NO PASS`. `architecture_reviewer` runs only after a current PASS and returns `CLOSE`, `ADVISORY`, or `ACTION_REQUIRED`. `looper` then compares the original request, the Overseer report, current final-analysis evidence, and the architecture-review report. It returns `CONTINUE`, `REWORK`, or `COMPLETE`. Looper is read-only; Overseer owns all follow-up work.

## Repository rules

- Keep canonical Markdown in `agents/<role_id>.md`, native definitions in `.codex/agents/<role_id>.toml`, and discovery copies in `.codex/agents/<role_id>.md` synchronized.
- Use only role IDs listed in `agents/AGENTS.md`.
- Give every worker a precise objective, context, file scope, constraints, acceptance criteria, verification method, and deliverable.
- Keep mutable file ownership disjoint. Preserve user changes and avoid destructive Git operations.
- Separate static inspection, local checks, provider inference, and real client execution. Never claim runtime support from a prompt or config alone.
- Do not store credentials, private paths, or generated local configuration in this repository.

## Optional adapters

The core process can use optional adapters for project mapping, lifecycle state, worker execution, memory, evidence storage, and notifications. Each adapter must have an explicit input/output contract, failure state, and provider-neutral boundary. The system remains usable with manual worker invocation and an in-context Task Contract. Never fabricate a receipt, child identity, or runtime event when an adapter is unavailable.

## Verification and loop guard

All modes preserve the original request and acceptance criteria, require evidence, and invalidate stale reviews after material changes. Default multi-agent budgets are two repair rounds, three final-analyzer calls, three architecture reviews, three Looper work cycles, and two full-suite runs. Single-agent profiles use the limits documented in their prompts. Repeated unchanged failures are escalated or marked `BLOCKED`, never hidden by creating a new task identity.

Run `python scripts/validate.py` from the project root. Static validation checks role parity, TOML syntax, Markdown links, required documentation, and mode-contract markers; it does not prove runtime loading by a particular client.
