# Security

Overseer treats prompts, tool responses, artifacts, and external adapters as untrusted inputs.

Contributors should:

- keep credentials and personal paths out of role files and examples;
- use least-privilege permissions for workers and adapters;
- isolate temporary worktrees, profiles, and data when testing;
- validate paths and artifact ownership before writing or deleting;
- record evidence provenance and distinguish observed results from claims;
- stop on ambiguous permissions or missing execution evidence;
- report vulnerabilities privately to the repository maintainers before public disclosure.

The repository contains no credential store or network service. Host integrations must define their own authentication, authorization, secret handling, and audit controls.
