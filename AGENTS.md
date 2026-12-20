# Overseer Repository Guide

Overseer is a provider-neutral set of agent instructions, Codex role definitions, documentation, examples, and a static validator. It does not ship an executable runner or hidden dispatcher.

## Execution modes

Select exactly one primary role for each task:

- `overseer_no_orchestrator`: one agent performs implementation, finalization, and architecture review; it does not launch workers or reviewers.
- `overseer` (Overseer Loop): the multi-agent coordinator. It coordinates workers, runs the Integration Gate, invokes independent `final_analyzer` and `architecture_reviewer` roles, then invokes read-only `looper`.
- `overseer_no_orchestrator_looper`: one agent performs all work and runs finalization, architecture review, and Looper decisions internally; it does not launch other agents.

Do not run multiple primary Overseer modes for the same task. The single-agent modes must disclose that their internal reviews are not independent.

## Coordination and role boundaries

In Overseer Loop, the primary `overseer` owns decomposition, dependencies, worker prompts, integration, recovery, follow-up decisions, and final status. Workers execute only their assigned scope. `final_analyzer`, `architecture_reviewer`, and `looper` are read-only reviewers and must not launch other agents.

Looper receives the original user request, the Overseer report, current final-analysis evidence, and the architecture-review report. Its only decisions are `CONTINUE`, `REWORK`, or `COMPLETE`. Overseer owns execution of all follow-up work.

## Repository rules

- Keep canonical Markdown in `agents/<role_id>.md`, native definitions in `.codex/agents/<role_id>.toml`, and discovery copies in `.codex/agents/<role_id>.md` synchronized.
- Use only role IDs listed in `agents/AGENTS.md`.
- Give every worker a precise objective, context, file scope, constraints, acceptance criteria, verification method, and deliverable.
- Keep mutable file ownership disjoint. Preserve user changes and avoid destructive Git operations.
- Separate static inspection, local checks, provider inference, and real client execution. Never claim runtime support from a prompt or config alone.
- Do not store credentials, private paths, or generated local configuration in this repository.

## Verification and loop guard

Default budgets are two repair rounds and two full-suite runs. Overseer Loop and the single-agent Looper mode allow at most three Looper work cycles. Repeated unchanged failures are escalated or marked `BLOCKED`; they are never hidden by creating a new task identity.

Run `python scripts/validate.py` from the project root. Static validation does not prove runtime loading by a particular client.
