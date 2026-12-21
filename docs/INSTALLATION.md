# Installation

## Codex

Copy the canonical `agents/` directory and the native `.codex/agents/` directory into the trusted project. Preserve the matching Markdown source, discovery copy, and TOML definition for every role.

Select exactly one primary role for a new task:

- `overseer_no_orchestrator` for one-agent execution without a Looper phase;
- `overseer` for multi-agent Overseer Loop;
- `overseer_no_orchestrator_looper` for one-agent execution with internal Looper decisions.

For Overseer Loop, also make `looper`, `final_analyzer`, `architecture_reviewer`, and the selected specialist roles available. The two single-agent modes must not dispatch subagents.

Start a new Codex session, select the intended primary role, and provide the complete user request. Run a small task to verify that the host loads the selected role and exposes the expected tools. This is a host check; this repository does not claim that every Codex version loads roles identically.

## Manual use

A platform without native role discovery can load the selected Markdown prompt directly. Use one primary prompt only. For Overseer Loop, invoke specialist workers and closing reviewers according to the prompts. The single-agent modes must remain single-agent.

## OpenCode and other platforms

OpenCode runtime compatibility is not verified by this repository. Treat the files as portable prompt material and build a platform-specific adapter if needed. Verify permissions, provider selection, tools, worker execution, and the complete review path before claiming compatibility.

## Updating

When a role changes, update its canonical Markdown source, matching Codex discovery copy, and native TOML in the same change. Run `python scripts/validate.py` from the repository root. Static validation does not replace a real client/runtime test.
