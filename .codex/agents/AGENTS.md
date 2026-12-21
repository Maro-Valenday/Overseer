# Agent Role Contract

Select exactly one primary role for each task:
- `overseer_no_orchestrator`: one agent performs all work and both internal closing reviews.
- `overseer`: multi-agent Overseer Loop; workers → Integration Gate → Final Analyzer → Architecture Reviewer → Looper.
- `overseer_no_orchestrator_looper`: one agent performs all work and runs Looper logic internally.

The single-agent modes must not launch subagents and must disclose that their finalization and architecture reviews are not independent. In Overseer Loop, only `overseer` coordinates workers. `final_analyzer`, `architecture_reviewer`, and `looper` are read-only reviewers. Looper returns CONTINUE, REWORK, or COMPLETE; Overseer owns all follow-up work.

Keep this discovery guidance synchronized with repository `AGENTS.md` and `agents/AGENTS.md`. Do not add provider-specific requirements here.
