# Agent authoring

## Execution modes

The primary modes are `overseer_no_orchestrator`, `overseer` (Overseer Loop), and `overseer_no_orchestrator_looper`. Keep them mutually exclusive. Single-agent modes must explicitly prohibit subagent delegation and disclose that internal closing reviews are not independent.

## Add a worker role

1. Choose a stable lowercase identifier.
2. Add `agents/<id>.md` with a narrow mission, scope discipline, and verification-oriented deliverable.
3. Add `.codex/agents/<id>.toml` with the same name, description, and developer instructions.
4. Add an identical discovery copy at `.codex/agents/<id>.md`.
5. Keep the role subordinate to Overseer Loop; workers and reviewers must not launch subagents.
6. Add the role to the fixed allowlist in `agents/AGENTS.md`.

A worker prompt should state its role, objective, context, exact scope, out-of-scope areas, requirements, constraints, acceptance criteria, verification method, and expected deliverable.

## Change a core role

Core roles include all three primary Overseer modes, `looper`, `final_analyzer`, and `architecture_reviewer`.

- Preserve mutually exclusive primary modes.
- Keep single-agent modes truly single-agent.
- Keep final analysis and architecture review read-only in Overseer Loop.
- Allow architecture review only after a current final-analyzer PASS.
- Run Looper only after current final-analysis and architecture-review evidence.
- Keep CONTINUE / REWORK / COMPLETE semantics and finite loop guards explicit.
- Update canonical Markdown, discovery copy, and native TOML together.

## Prompt quality

Prefer concrete verbs and file or component boundaries. Separate observed evidence from assumptions. Do not promise runtime support that the host has not tested. Avoid vendor-specific requirements in reusable role prompts; integrations belong behind adapters.
