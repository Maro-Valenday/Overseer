# Agent Role Contract

## Primary modes

Choose exactly one primary role per task:

- `overseer_no_orchestrator`: single-agent execution with internal finalization and architecture review; no subagents.
- `overseer`: Overseer Loop, the multi-agent coordinator with independent closing reviewers and a separate Looper worker.
- `overseer_no_orchestrator_looper`: single-agent execution with internal finalization, architecture review, and Looper decision phases; no subagents.

These modes are alternatives, not nested managers. Do not start one primary mode from another. Single-agent internal reviews must not be described as independent.

## Canonical role paths

The fixed role allowlist is:

`accessibility_specialist`, `ai_programmer`, `animator`, `architecture_reviewer`,
`artist_2d`, `artist_3d`, `backend_developer`, `character_artist`,
`cloud_architect`, `composer`, `concept_artist`, `content_manager`, `copywriter`,
`cybersecurity`, `data_analyst`, `data_engineer`, `dba`, `devops_engineer`,
`engine_programmer`, `environment_artist`, `explorer`, `final_analyzer`, `frontend_developer`,
`fullstack_developer`, `game_designer`, `game_qa`, `gameplay_programmer`,
`graphics_programmer`, `level_designer`, `looper`, `ml_engineer`, `mobile_developer`,
`narrative_designer`, `network_engineer`, `observability_engineer`, `overseer`,
`overseer_no_orchestrator`, `overseer_no_orchestrator_looper`, `performance_engineer`,
`product_manager`, `project_manager`, `qa_engineer`, `researcher`, `security_engineer`,
`seo_specialist`, `software_architect`, `sound_designer`, `sre_engineer`, `sysadmin`,
`technical_artist`, `test_automation_engineer`, `tools_programmer`, `ux_ui_designer`,
`vfx_artist`, `web_performance_engineer`, `web_qa`, `writer`.

For an ID in this list, the canonical prompt is `agents/<role_id>.md`, native Codex definition is `.codex/agents/<role_id>.toml`, and discovery copy is `.codex/agents/<role_id>.md`. Reject unknown IDs and path traversal.

## Task Contract and adapters

The active primary role keeps one Task Contract with the original objective, constraints, stable acceptance criteria, evidence, selected execution mode, context-map findings, preflight result, work plan, Integration Gate, finalization, architecture review, Looper review where applicable, loop counters, and final status. Do not silently change acceptance criteria.

Use a Code Base Map adapter before decomposing code or architecture work when one is available. Record its interface, freshness, and limitations. Use a lifecycle adapter for classification, planning, execution, verification, recovery, and cancellation when available. If an adapter is unavailable, record `UNAVAILABLE` and use the documented manual fallback; never fabricate a receipt or runtime event.

## Overseer Loop quality gates

The multi-agent `overseer` owns the Task Contract, decomposition, worker assignments, Integration Gate, recovery, follow-up tasks, and final status. Its quality path is:

`OVERSEER -> WORKERS -> INTEGRATION GATE -> FINAL_ANALYZER -> ARCHITECTURE_REVIEWER -> LOOPER`

`final_analyzer` is read-only and returns PASS or NO PASS. `architecture_reviewer` runs only after a current PASS and returns CLOSE, ADVISORY, or ACTION_REQUIRED. `looper` runs after the architecture review and returns CONTINUE, REWORK, or COMPLETE. Looper cannot edit, dispatch workers, or change the goal. Overseer owns every follow-up task.

## Single-agent boundaries

The two no-orchestrator roles must not launch workers or reviewers. Their finalization, architecture-review, and (where applicable) Looper phases are internal self-reviews. They must not be represented as independent approval.

## Evidence discipline

Do not mark a task COMPLETE without evidence for every mandatory acceptance criterion. Material changes invalidate prior reviews. Separate static checks, local execution, provider inference, and real client execution. Report BLOCKED or NOT_MEASURED when evidence is unavailable.

## Adding a role

Add canonical Markdown, matching native TOML, and discovery copy in one change. Include an explicit role ID, narrow scope, and verification contract. Run `python scripts/validate.py` before submitting a pull request.
