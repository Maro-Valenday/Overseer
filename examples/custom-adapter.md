# Custom adapter outline

An adapter connects a host service to one optional Overseer capability. Keep the interface narrow and return evidence that reviewers can inspect.

~~~
ContextMap.lookup(query, scope) -> {
  components: [...],
  dependencies: [...],
  tests: [...],
  limitations: [...]
}

Lifecycle.transition(task_id, from, to, evidence) -> {
  accepted: true|false,
  state: "...",
  event_id: "host-generated identifier"
}

WorkerRunner.start(role_id, prompt, scope) -> {
  child_id: "...",
  status: "RUNNING|FAILED|BLOCKED",
  artifacts: [...]
}
~~~

These names are illustrative boundaries, not a required API. An implementation must document its host, authentication, failure behavior, and evidence provenance. If a call cannot be observed, the coordinator records the criterion as unverified.
