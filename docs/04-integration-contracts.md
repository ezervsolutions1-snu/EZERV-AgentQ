# 4. Integration contracts

## Principle
AgentQ core communicates only through platform-owned interfaces. Provider and framework objects terminate at adapter boundaries.

## LLMProvider
- Signature: `complete(request: LLMRequest) -> LLMResult`
- `LLMRequest`: `model_ref`, `messages` (`role`, `content`, optional `tool_call_id` and `name`), optional `tools` (JSON-schema definitions), `parameters`, `run_id`, `case_id`, optional `trace_id`.
- `LLMResult`: normalized `text` or `tool_calls`, `provider`, `model`, `usage`, `latency_ms`, `finish_reason`.
- Required behaviors: bounded timeout, bounded transient retry, secret/header redaction, `api_base` routing for local endpoints (such as Ollama), and typed errors (`LLMTimeoutError`, `LLMTransientError`, `UnsupportedFeatureError`, `LLMProviderError`).

## AgentRunner
- Signature: `run(case_spec: dict[str, Any], context: AgentRunContext) -> AgentRunResult`
- Wraps LangGraph, CrewAI or custom Python code, enforces step/time/token budgets from `context`, and emits canonical lifecycle events.

## Target adapters
- `BrowserDriver`: `navigate(url)`, `click(selector)`, `fill(selector, value)`, `assert_visible(selector)`, `capture_artifacts(out_dir) -> list[ArtifactRef]`, `close()`. For TypeScript Playwright suites, a subprocess wrapper (`PlaywrightTsAdapter`) executes `npx playwright test --reporter=json` and normalizes results, traces and screenshots into `AgentQEvent` and `ArtifactRef`.
- `ApiDriver`: `request(method, path, **kwargs) -> ApiResponse`, `validate_schema(response, schema)`, `capture_metadata(response)` (with auth headers/tokens redacted).
- `MqttDriver`: `connect(host, port)`, `publish(topic, payload, qos=0, retain=False)`, `subscribe(topic, qos=0)`, `wait_for_message(topic, timeout_s)`, `disconnect()`.
- `VirtualDevice`: `start()`, `stop()`, `publish_telemetry()`, `handle_command(topic, payload)`, `inject_fault(fault_profile)`.

## Canonical event envelope

```json
{
  "event_id": "uuid",
  "event_type": "llm.request.completed",
  "timestamp": "ISO-8601",
  "run_id": "uuid",
  "case_id": "case-001",
  "trace_id": "otel-trace-id",
  "component": "llm-adapter",
  "status": "ok",
  "duration_ms": 420,
  "attributes": {"provider": "local", "model": "configured-alias"},
  "evidence_refs": []
}
```

Event types include `run.started`, `case.completed`, `agent.step.completed`, `llm.request.failed`, `tool.invoked`, `browser.action`, `api.request`, `mqtt.message` and `evaluation.completed`.

## Suggested data model
`projects`, `test_suites`, `test_cases`, `runs`, `case_runs`, `events`, `evaluations`, `artifacts`. Use foreign keys and indexes on run/case/trace IDs and timestamps. Store large screenshots/videos outside PostgreSQL.

## API sketch
- `POST /api/v1/suites`
- `GET /api/v1/suites/{suite_id}`
- `POST /api/v1/runs`
- `GET /api/v1/runs/{run_id}`
- `GET /api/v1/runs/{run_id}/events`
- `GET /api/v1/runs/{run_id}/report`
- `POST /api/v1/runs/{run_id}/cancel`

## Model-independence test
Run the same versioned cases against a mock provider, local model and cloud model by changing configuration only. Test normalized output, tool-call behavior, task success, latency and usage.

## Security
Never persist API keys. Redact authorization headers, cookies and sensitive payloads. Use isolated browser contexts, test accounts, tool allowlists, explicit approval for destructive actions and run-level time/action/token budgets.
