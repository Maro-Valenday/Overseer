# Execution Modes

Choose exactly one primary role for a task. The modes are alternatives, not layers of one another.

## No Orchestrator

Primary role: `overseer_no_orchestrator`

One Overseer performs assessment, planning, implementation, integration, verification, finalization, and architecture review. It does not launch workers or reviewer agents.

Finalization and architecture review are separate self-review phases. They are useful quality checks, but they are not independent opinions and must never be reported as such.

Use this when low coordination overhead and single-agent autonomy matter more than independent review.

## Overseer Loop

Primary role: `overseer`

This is the multi-agent mode. Overseer delegates bounded work to specialist workers, integrates their results, and runs the closing chain:

`Workers → Integration Gate → Final Analyzer → Architecture Reviewer → Looper`

Looper receives the original user request, the Overseer report, current final-analysis evidence, and the architecture-review report. It returns one of:

- `CONTINUE`: propose one useful, bounded, in-scope next task.
- `REWORK`: identify a concrete omission or defect and tell Overseer exactly what must be resumed.
- `COMPLETE`: all required work has evidence, current reviews are acceptable, and no useful in-scope work remains.

Looper is read-only. It does not edit, start workers, or change the goal. Overseer owns the next task and all execution. After CONTINUE or REWORK, the full closing chain must be repeated on the updated state.

## Overseer No Orchestrator Looper

Primary role: `overseer_no_orchestrator_looper`

One Overseer performs everything, including implementation, finalization, architecture review, and Looper decision logic. It does not launch workers or reviewers. The Looper stage internally compares the original request, the Overseer's actual work report, and its architecture-review report, then chooses CONTINUE, REWORK, or COMPLETE.

As with No Orchestrator, those phases are self-reviews and not independent agents. The report must disclose this.

## Shared rules

All modes preserve the original request and acceptance criteria, require evidence, invalidate stale reviews after material changes, and use finite repair and verification budgets. No mode may invent out-of-scope work or continue just to keep the loop alive. If a real blocker or budget limit prevents completion, report BLOCKED rather than claiming success.

This repository contains prompts and configuration only. Runtime loading and tool availability must be verified in the target client.
