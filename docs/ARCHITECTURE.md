# Architecture

## Scope

Overseer is an instruction and configuration pack made of role prompts and native agent definitions. The host platform starts agents and provides tools. The repository does not include a daemon or hidden dispatcher.

## Execution modes

Exactly one primary role is selected for each task:

| Mode | Primary role | Work execution | Closing reviews |
| --- | --- | --- | --- |
| No Orchestrator | `overseer_no_orchestrator` | One agent performs planning, implementation, integration, and verification. No delegation. | Internal finalization audit, then internal architecture review. Not independent. |
| Overseer Loop | `overseer` | Coordinator delegates scoped work to specialist workers and owns integration. | Independent Final Analyzer → Architecture Reviewer → read-only Looper. |
| Overseer No Orchestrator Looper | `overseer_no_orchestrator_looper` | One agent performs all work and all decision phases. No delegation. | Internal finalization audit → internal architecture review → internal Looper decision. Not independent. |

The three primary roles are alternatives. They must not be launched from one another.

## Overseer Loop role boundaries

The `overseer` coordinator owns the Task Contract, classification, dependency ordering, worker prompts, integration, retries, recovery, follow-up tasks, and final status. Workers execute only assigned scopes. `final_analyzer` independently checks the original request, report, and actual work product and returns PASS or NO PASS. `architecture_reviewer` runs only after a current PASS and returns CLOSE, ADVISORY, or ACTION_REQUIRED.

After those reviews, the separate read-only `looper` receives the original user request, Overseer report, final-analysis evidence, architecture-review report, and current work-product evidence. It returns:
- CONTINUE: propose a bounded next task grounded in the user's scope.
- REWORK: identify exactly what was missed or must be corrected.
- COMPLETE: all mandatory work is evidenced and no useful in-scope work remains.

Looper does not implement, dispatch agents, or change the goal. Overseer owns every follow-up task. Every material change requires fresh integration and closing reviews. Optional advisory work outside scope does not block completion.

## Single-agent role boundaries

Both single-agent modes prohibit all subagent delegation. The same agent performs implementation and closing phases. No Orchestrator runs a finalization audit and architecture review. No Orchestrator Looper adds a Looper decision phase that compares the original request, its work report, and its architecture-review report.

These phases must be explicit and evidence-based, but they are self-reviews, not independent reviewer results. Reports must say so and must not imitate external approval.

## Task Contract

A single task record remains active throughout the lifecycle. It records:
- original objective and constraints;
- selected execution mode;
- stable acceptance criteria and evidence;
- relevant project context and adapter limitations;
- work packages and owners (or self-owned execution);
- Integration Gate findings;
- finalization and architecture-review decisions;
- Looper decisions, proposed next tasks, and loop counters;
- final status.

The contract may be represented as YAML, JSON, or host-native state. The example in `examples/basic-task-contract.yml` is illustrative.

## Lifecycle and loop control

The normal lifecycle is RECEIVED → CLASSIFIED → PLANNED → RUNNING → VERIFYING → COMPLETED. BLOCKED records a missing dependency or evidence; FAILED records an execution failure; ESCALATED requests human intervention; CANCELLED records an explicit stop.

Default budgets are two repair rounds and two full-suite runs. Overseer Loop and the single-agent Looper mode allow at most three Looper work cycles. Do not repeat unchanged checks or create new task identities to evade a limit. Exhaustion produces BLOCKED with remaining work and evidence.

## Evidence and closure

The Integration Gate checks ownership, interfaces, registration, tests, and incomplete stubs before closing review. A review applies only to the exact state it inspected. Material changes invalidate earlier verdicts.

Prompts, config files, and provider inference do not prove real client execution. The host platform and actual runtime path must be checked separately.
