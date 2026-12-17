# Agent authoring

## Add a worker role

1. Choose a stable lowercase identifier.
2. Add agents/<id>.md with a short mission, scope discipline, and a verification-oriented deliverable.
3. Add .codex/agents/<id>.toml with the same name, description, and developer instructions.
4. Keep the role subordinate to overseer; workers must not launch subagents.
5. Add the role to the appropriate specialist list in the host project's governance file.

A worker prompt should state its role, objective, context, exact scope, out-of-scope areas, requirements, constraints, acceptance criteria, verification method, and expected deliverable.

## Change a core role

Core roles are overseer, final_analyzer, and architecture_reviewer.

- Preserve the single-manager boundary.
- Keep final analysis read-only and independent from workers.
- Allow architecture review only after a current final-analyzer PASS.
- Keep finite loop guards and evidence requirements explicit.
- Update the corresponding native TOML in the same change.

## Prompt quality

Prefer concrete verbs and file or component boundaries. Separate observed evidence from assumptions. Do not promise runtime support that the host has not tested. Avoid vendor-specific requirements in reusable role prompts; integrations belong behind adapters.
