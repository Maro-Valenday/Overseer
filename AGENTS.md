# Overseer Repository Guide

Overseer is a provider-neutral system for coordinating teams of AI agents. This
repository contains role prompts, native Codex definitions, documentation and a
static validation utility. It does not require a hosted service, a database or
an application specific integration.

## Operating model

The `overseer` role is the only manager. It receives the user's request,
classifies it, builds one Task Contract, decomposes independent work, assigns
existing roles and owns integration. Worker agents execute only their assigned
scope. They do not create other agents or change the goal.

The required quality path is:

`OVERSEER -> WORKERS -> INTEGRATION GATE -> FINAL_ANALYZER -> ARCHITECTURE_REVIEWER`

`final_analyzer` is an independent, read-only acceptance gate and returns
`PASS` or `NO PASS`. `architecture_reviewer` is an independent, read-only
closure gate called only after a current `PASS`; it returns `CLOSE`, `ADVISORY`
or `ACTION_REQUIRED`.

## Repository rules

- Keep the canonical Markdown role in `agents/<role_id>.md` and its native
  definition in `.codex/agents/<role_id>.toml` synchronized.
- Keep `.codex/agents/<role_id>.md` as the discovery copy of the canonical
  prompt. The validator checks all three representations.
- Use only the role IDs listed in `agents/AGENTS.md`.
- Assign every worker a precise objective, context, file scope, constraints,
  acceptance criteria, verification method and expected deliverable.
- Keep mutable file ownership disjoint. Preserve user changes and avoid
  destructive Git operations.
- Treat static inspection, local checks, provider inference and real client
  execution as separate evidence levels. Do not claim runtime support from a
  prompt or configuration file alone.
- Do not store credentials, private paths or generated local configuration in
  this repository.

## Optional adapters

The core process can use adapters for memory, code mapping, lifecycle state,
worker execution and notifications. Each adapter is optional and must have an
explicit contract, a failure state and a provider-neutral implementation
boundary. The system remains usable with a simple in-process task record and
manual worker invocation.

## Verification and loop guard

Before a task is closed, the coordinator records the Task Contract, checks the
combined result in the Integration Gate and obtains fresh independent reviews.
The default finite budgets are two repair rounds, three final analyzer calls,
three architecture reviews and two full test-suite runs. A repeated unchanged
failure is escalated or marked `BLOCKED`; it is never hidden by creating a new
task identity.

Run the repository validator from the project root:

```text
python scripts/validate.py
```

The validator checks role parity, TOML syntax, Markdown links, required public
files and prohibited private or provider-specific coupling. Runtime loading by
a particular client still requires a real client check.
