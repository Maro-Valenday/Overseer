# Integrations

Overseer is designed around optional host adapters. The core roles remain usable when an adapter is absent; the coordinator must record the limitation instead of fabricating evidence.

## Adapter boundaries

| Capability | Adapter responsibility | Minimum evidence |
| --- | --- | --- |
| Project context map | Return relevant files, symbols, dependencies, and tests | A recorded response from the host map |
| Lifecycle state | Persist bounded state transitions and recovery outcomes | A response identifying the transition |
| Worker runner | Start the selected role with its exact prompt and scope | Child identity and lifecycle result |
| Memory | Search and optionally save durable project facts | Provider response and provenance |
| Evidence store | Keep artifacts, logs, and hashes available to reviewers | Artifact identifiers and integrity checks |

Any provider can implement these boundaries. The coordinator should state the provider and version in the task report when known.

## Failure behavior

If an adapter is unavailable, mark the affected criterion BLOCKED or NOT_MEASURED. Do not replace a real execution result with a prompt claim, synthetic receipt, or copied status.

## OpenCode

No OpenCode runtime path is bundled or verified. A contributor building an adapter should test the complete session, provider, permission, tool, worker, and review chain and document the exact host version.
