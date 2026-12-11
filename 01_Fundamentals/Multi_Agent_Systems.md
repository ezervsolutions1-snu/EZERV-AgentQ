# Multi-Agent Systems

Common patterns include supervisor-worker delegation, sequential handoffs, parallel specialists, debate/review and shared workspaces.

## Failure modes
- Ambiguous ownership causes duplicated or omitted work.
- Agents produce conflicting conclusions.
- Handoffs lose task constraints or evidence.
- Delegation loops waste time and tokens.
- An early error propagates through downstream agents.
- Concurrent shared-memory writes conflict.
- Delegated agents receive excessive permissions.
- Coordination increases latency and cost.
- Repeated claims create false consensus.

Capture parent/child run IDs, roles, delegated tasks, handoff inputs/outputs, shared-state changes and timestamps. Test conflicting workers, unavailable workers, timeouts, duplicate delegation, malformed handoffs and budget exhaustion. Compare against a single-agent baseline under matched task and cost conditions; more agents do not automatically mean better reliability.
