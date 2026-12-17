# Agent Role Contract

The active primary role is `overseer`. It is the only manager. All other roles
are subordinate specialists and must not launch subagents or change the global
goal.

## Canonical role paths

The fixed role allowlist is:

`accessibility_specialist`, `ai_programmer`, `animator`, `architecture_reviewer`,
`artist_2d`, `artist_3d`, `backend_developer`, `character_artist`,
`cloud_architect`, `composer`, `concept_artist`, `content_manager`, `copywriter`,
`cybersecurity`, `data_analyst`, `data_engineer`, `dba`, `devops_engineer`,
`engine_programmer`, `environment_artist`, `explorer`, `final_analyzer`,
`frontend_developer`, `fullstack_developer`, `game_designer`, `game_qa`,
`gameplay_programmer`, `graphics_programmer`, `level_designer`, `ml_engineer`,
`mobile_developer`, `narrative_designer`, `network_engineer`,
`observability_engineer`, `overseer`, `performance_engineer`, `product_manager`,
`project_manager`, `qa_engineer`, `researcher`, `security_engineer`,
`seo_specialist`, `software_architect`, `sound_designer`, `sre_engineer`,
`sysadmin`, `technical_artist`, `test_automation_engineer`, `tools_programmer`,
`ux_ui_designer`, `vfx_artist`, `web_performance_engineer`, `web_qa`, `writer`.

For an ID in this list, the canonical prompt is
`agents/<role_id>.md` and the native Codex definition is
`.codex/agents/<role_id>.toml`. The discovery copy is
`.codex/agents/<role_id>.md`. Reject unknown IDs and path traversal.

## Coordination contract

The coordinator keeps one Task Contract with the original objective,
constraints, acceptance criteria, Code Base Map evidence (when applicable),
preflight result, work plan, Integration Gate, final analysis, architecture
review, loop counters and final status. Do not silently change an acceptance
criterion after work starts.

Use a Code Base Map adapter before decomposing code or architecture work when
one is available. Record the actual interface, freshness and limitations. Use a
lifecycle adapter for classification, planning, execution, verification,
recovery and cancellation when one is available. If an adapter is unavailable,
record `UNAVAILABLE` and use the documented manual fallback; never fabricate a
receipt or runtime event.

## Quality gates

The final analyzer receives the verbatim user request, the coordinator report,
criteria, actual work-product state, diff summary, verification evidence and
known limitations. It is read-only and must return exactly `PASS` or `NO PASS`
with concrete findings. A `NO PASS` requires targeted correction and a fresh
review.

The architecture reviewer runs only after a current final analyzer `PASS`. It
is read-only and returns `CLOSE`, `ADVISORY` or `ACTION_REQUIRED`. Any material
change invalidates both reviews.

## Evidence discipline

Separate static checks, unit or integration checks, provider inference and real
client execution. A configuration file or prompt is not proof that a runtime
path executed. Report `PASS`, `FAIL`, `BLOCKED`, `INCONCLUSIVE`,
`NOT_MEASURED` and `UNATTRIBUTED` honestly.

## Adding a role

Add the canonical Markdown prompt, matching native TOML and discovery copy in a
single change. Include an explicit role ID, narrow scope and verification
contract. Run `python scripts/validate.py` before submitting a pull request.
