## ❤️ Support Me

- 💜 [Support on Boosty](https://boosty.to/n1cklann_st)
- 💛 [Donate via DonationAlerts](https://www.donationalerts.com/r/n1cklann)

# Overseer

Overseer is a reusable, provider-neutral instruction and configuration pack for agent-driven work. It offers three selectable execution modes with different trade-offs between delegation, independent review, and single-agent autonomy.

The repository contains Markdown role profiles in `agents/`, native Codex definitions and discovery copies in `.codex/agents/`, guidance in `docs/`, task-contract examples in `examples/`, and a dependency-free static validator in `scripts/validate.py`.

Overseer is an instruction and configuration pack. It does not ship an executable agent runner, model gateway, memory database, or service. The host platform must load roles and provide tools and agent execution.

## Execution modes

Choose exactly one primary role for a task:

| Mode | Primary role | Execution model | Closing path |
| --- | --- | --- | --- |
| **No Orchestrator** | `overseer_no_orchestrator` | One Overseer does implementation, verification, finalization, and architecture review. No worker agents. | Internal finalization audit → internal architecture review |
| **Overseer Loop** | `overseer` | Overseer coordinates specialist workers and integrates their results. | Final Analyzer → Architecture Reviewer → separate Looper worker |
| **Overseer No Orchestrator Looper** | `overseer_no_orchestrator_looper` | One Overseer performs all work and runs the Looper decision logic itself. No worker agents. | Internal finalization audit → internal architecture review → internal Looper phase |

The two single-agent modes perform distinct finalization and architecture-review passes, but those passes are **not independent reviewers**. Their reports must say so. Use Overseer Loop when independent review agents and delegated specialist work are important.

### Looper decisions

The separate `looper` role is used only by Overseer Loop. It receives the original user request, the Overseer report, current final-analysis evidence, and the architecture-review report.

- `CONTINUE` — propose one bounded, useful, in-scope task.
- `REWORK` — identify exactly what Overseer missed or what must be corrected.
- `COMPLETE` — confirm all required work is evidenced and no useful in-scope work remains.

Looper is read-only. It does not implement, dispatch workers, change the goal, or invent optional work to keep the loop alive. Overseer owns all follow-up work. Each new work cycle requires fresh integration and closing reviews.

All modes use finite repair and verification budgets. An exhausted budget produces a truthful `BLOCKED` result, never a fabricated completion.

## Quick start with Codex

1. Copy `agents/` and `.codex/agents/` into the trusted project where roles should be available.
2. Keep the canonical Markdown role, its Codex discovery copy, and its native TOML definition synchronized.
3. Select exactly one primary role: `overseer_no_orchestrator`, `overseer`, or `overseer_no_orchestrator_looper`.
4. For Overseer Loop, ensure `looper`, `final_analyzer`, `architecture_reviewer`, and the selected specialist roles are available.
5. Start a new session and provide the complete user request.
6. Verify real role loading and tool execution in the target client before relying on the setup.

See [Execution modes](docs/EXECUTION_MODES.md), [Installation](docs/INSTALLATION.md), [Architecture](docs/ARCHITECTURE.md), [Agent authoring](docs/AGENT_AUTHORING.md), and [Provenance](docs/PROVENANCE.md).

## Other platforms

The files are plain Markdown plus TOML and can be adapted to other agent platforms. OpenCode compatibility has not been runtime-tested by this project. Use the platform's own adapter and verify the complete session, worker, permission, and execution path before claiming compatibility. Optional integrations are described in [Integrations](docs/INTEGRATIONS.md).

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md). Changes to a core role must keep the Markdown source, Codex discovery copy, and native TOML definition aligned. Run `python scripts/validate.py` before submitting changes.

## License

This project is released under the MIT License. See [LICENSE](LICENSE).
