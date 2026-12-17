# Architecture

## Scope

Overseer is a coordination contract implemented through role instructions and native agent definitions. The repository does not include a daemon or a hidden dispatcher. A host platform is responsible for starting agents and providing tools.

## Roles and boundaries

overseer is the only managing role. It:

1. reads the request and defines a Task Contract;
2. classifies risk and complexity;
3. obtains project context through a host-provided map or repository inspection;
4. decomposes work into independent packages with explicit ownership;
5. assigns workers and tracks dependencies;
6. integrates results and runs the Integration Gate;
7. invokes the independent closing roles.

Workers execute only their assigned scopes. final_analyzer and architecture_reviewer are read-only and never launch other agents.

## Task Contract

A contract stays in the coordinator's active context. It records:

- objective and constraints;
- stable acceptance criteria and evidence;
- context-map source and limitations;
- preflight result from the host lifecycle adapter;
- work packages, owners, dependencies, and status;
- Integration Gate findings;
- final analysis and architecture review;
- loop-guard counters and final status.

The contract can be represented as YAML, JSON, or host-native state. The example in examples/basic-task-contract.yml is illustrative.

## Lifecycle

The normal path is:

RECEIVED -> CLASSIFIED -> PLANNED -> RUNNING -> VERIFYING -> COMPLETED

BLOCKED records a missing dependency or evidence. FAILED records an execution failure. ESCALATED requests human or higher-level intervention. CANCELLED records an explicit stop. These states are terminal for the current attempt unless the host creates a bounded recovery transition.

## Evidence and closure

The Integration Gate checks scope ownership, interfaces, registration, tests, and the absence of incomplete stubs. It must run before every final analysis.

The final analyzer audits the exact current state and returns only PASS or NO PASS. Any material change invalidates an earlier result. Architecture review is allowed only after a current PASS and may close the task, record non-blocking advice, or request targeted rework.

## Loop guard

Default limits are finite and configurable by the host:

- 2 repair rounds;
- 3 final-analyzer calls;
- 3 architecture-review calls;
- 2 full test-suite runs.

Do not repeat an unchanged check. When a limit is exhausted, record BLOCKED with the evidence and stop the cycle.
