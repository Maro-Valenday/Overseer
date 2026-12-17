## ❤️ Support Me

- 💜 [Support on Boosty](https://boosty.to/n1cklann_st)
- 💛 [Donate via DonationAlerts](https://www.donationalerts.com/r/n1cklann)
 
 # Overseer

Overseer is a reusable, policy-driven coordination pack for AI-agent work. It gives one coordinating agent a clear lifecycle, task contract, worker boundaries, evidence rules, and independent closing reviews.

The repository contains:

- Markdown role profiles in agents/.
- Native Codex role definitions in .codex/agents/.
- Architecture and integration guidance in docs/.
- Small task-contract and adapter examples in examples/.
- A provider-neutral design that can be connected to a project's own runner, memory, map, or lifecycle service.

Overseer is intentionally an instruction and configuration pack. It does not ship an executable agent runner, model gateway, memory database, or service.

## Coordination model

The coordinator owns decomposition, dependency ordering, worker prompts, recovery, and the integration gate.

~~~
RECEIVED -> CLASSIFIED -> PLANNED -> RUNNING -> VERIFYING -> COMPLETED
                              |          |          |
                              +-> BLOCKED / FAILED / ESCALATED / CANCELLED
~~~

A completed task requires the following evidence chain:

~~~
Overseer -> Workers -> Integration Gate -> Final Analyzer -> Architecture Reviewer
~~~

final_analyzer independently compares the original request, the coordinator report, and the actual work product. It returns PASS or NO PASS. A NO PASS requires bounded rework and another review. After a current PASS, architecture_reviewer checks integration and closure and returns CLOSE, ADVISORY, or ACTION_REQUIRED.

Loop guards keep the process finite: two repair rounds, three final-analyzer calls, three architecture-review calls, and two full-suite runs by default.

## Quick start with Codex

1. Copy agents/ and .codex/agents/ into the trusted project where you want the roles available.
2. Keep the matching Markdown profile and native TOML definition for every role.
3. Start work with the overseer role and provide the full user request.
4. Give workers a bounded file scope and acceptance criteria.
5. Run the integration gate, then dispatch final_analyzer, followed by architecture_reviewer after PASS.

See [Installation](docs/INSTALLATION.md), [Architecture](docs/ARCHITECTURE.md), [Agent authoring](docs/AGENT_AUTHORING.md), and [Provenance](docs/PROVENANCE.md).

## Other platforms

The files are plain Markdown plus TOML and can be adapted to other agent platforms. OpenCode compatibility has not been runtime-tested by this project; use the platform's own adapter and verify the complete session, worker, permission, and execution path before relying on it. Optional integrations are described in [Integrations](docs/INTEGRATIONS.md).

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md). Changes to a core role must keep the Markdown and native TOML definitions aligned and must include evidence for the acceptance behavior they affect.

## License

This project is released under the MIT License. See [LICENSE](LICENSE).
