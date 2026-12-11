# 2. Reference architecture

AgentQ has three planes:

1. **Control plane:** FastAPI, test-plan registry, scheduler, run coordinator, policy and configuration.
2. **Execution plane:** agent adapters, model provider adapter, browser/API/IoT adapters.
3. **Evidence plane:** canonical events, OpenTelemetry traces/metrics, PostgreSQL records, artifacts and reports.

## Components
- **FastAPI:** create suites, launch runs, inspect status and retrieve reports.
- **Pydantic contracts:** validate test plans, events and results.
- **Run coordinator:** creates run IDs, schedules cases, enforces timeouts/budgets and handles cancellation.
- **AgentRunner:** wraps LangGraph, CrewAI or custom Python.
- **LLMProvider:** normalizes model requests/responses; LiteLLM is the initial adapter.
- **BrowserDriver:** Playwright Python.
- **ApiDriver:** HTTPX and Schemathesis.
- **MqttDriver / VirtualDevice:** Paho MQTT clients and deterministic simulated devices.
- **Evaluation engine:** deterministic assertions first; optional semantic judge second.
- **Evidence store:** PostgreSQL metadata/events; local files for screenshots, traces and payload artifacts.
- **Report builder:** JSON, HTML and JUnit XML exports.

## Execution flow
1. User submits a versioned test plan.
2. API validates and persists it.
3. Coordinator creates a run and resolves model/framework/tool configuration.
4. Agent and test adapters execute cases.
5. Adapters emit events sharing `run_id`, `case_id` and `trace_id`.
6. Evaluation checks expected results and attaches evidence.
7. Report builder aggregates results and exposes them through the API.

## Decisions
LangGraph first for controlled stateful workflows; custom Python as deterministic baseline; CrewAI as comparative adapter. LiteLLM behind an AgentQ-owned interface. PyTest is the runner. Playwright Python is the default browser adapter. Mosquitto/Paho power local IoT tests. PostgreSQL stores metadata; OpenTelemetry standardizes telemetry.

## Failure isolation
Use bounded timeouts, process/container isolation for risky suites, tool allowlists, explicit approval for destructive actions, and no unrestricted shell or production credentials for agents.
