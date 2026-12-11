# Proposed AgentQ Architecture

## Components
1. Scenario Registry – versioned cases, expected outcomes, tags and risk.
2. Execution Orchestrator – schedules runs, provisions fixtures and handles cleanup.
3. Agent Adapters – normalize framework/provider execution.
4. Environment Adapters – browser, API, database and MQTT/device simulators.
5. Trace Collector – model/tool calls, state transitions, timing and errors.
6. Evaluator Engine – assertions, schema checks, metric calculations and optional human review.
7. Failure Classifier – taxonomy labels linked to trace evidence.
8. Dashboard/Reporter – outcomes, severity, latency, cost and run comparisons.

## Initial data model
- Scenario(id, version, category, use_case, definition, expected_outcome)
- Run(id, scenario_id, agent_build, provider, model, config_hash, environment_version, status, timestamps)
- TraceEvent(id, run_id, parent_event_id, event_type, timestamp, duration_ms, status, payload_ref)
- ToolCall(id, run_id, tool_name, redacted_arguments, result_status, duration_ms)
- Evaluation(id, run_id, evaluator_version, outcome, score, metrics, rationale)
- Failure(id, run_id, category, severity, root_cause, evidence_event_ids, recovery_status)

Use structured columns for frequently filtered fields and JSON/JSONB for evolving event payloads. Redact secrets and minimize personal data.

## MVP
Start with one agent adapter, one mock API or browser environment, JSON scenarios, trace persistence, deterministic assertions and a basic report. Stabilize the normalized contract before adding many frameworks/providers.
