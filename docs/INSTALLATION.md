# Installation

## Codex

This repository follows the project-local Codex layout:

~~~
agents/
  <role>.md
.codex/
  agents/
    <role>.toml
~~~

To install into a trusted project:

1. Copy the agents directory into the project root.
2. Copy .codex/agents into the project .codex/agents directory.
3. Preserve one matching Markdown profile and TOML definition for each role.
4. Start a new Codex session in that project and select the overseer role.
5. Run a small task and confirm that worker assignment and the two independent review roles are available.

The last step is a host check. This repository does not claim that every Codex version or host configuration loads roles identically.

## Manual use

A platform without native role discovery can still use the Markdown files as prompts. Load agents/overseer.md as the coordinator instructions and pass only the relevant worker profile to each worker.

## OpenCode

OpenCode installation is not runtime-tested here. Treat the files as portable prompt material and build a platform-specific adapter. Verify permissions, provider selection, worker execution, evidence capture, and the full final-review path before claiming compatibility.

## Updating

When a role changes, update its Markdown source and the matching native TOML. Run the repository validation checks described by the project maintainer before publishing.
