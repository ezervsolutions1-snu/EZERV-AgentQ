# 3. Technology comparison and recommendations

## Agent orchestration

| Option | Strengths | Trade-offs | Recommendation |
|---|---|---|---|
| LangGraph | Explicit graph/state; deterministic and agentic steps; persistence/checkpoints; resumable workflows and human-in-the-loop | More low-level design work | Primary adapter |
| CrewAI | Agent/role/task/crew abstractions; Flows for stateful orchestration | More opinionated; normalize framework-specific concepts | Comparative prototype |
| Custom Python | Transparent, few dependencies; ideal deterministic baseline | Team owns state, retries, routing and lifecycle | Keep as baseline/escape hatch |

## LLM integration

| Option | Strengths | Caveats | Recommendation |
|---|---|---|---|
| Direct SDKs | Native provider features | Duplicated integration and error handling | Use only for special provider features |
| LiteLLM | Common OpenAI-format interface across many cloud and local providers | Feature parity varies; test tools, JSON mode, streaming and embeddings per provider | Initial gateway adapter |
| Ollama | Simple local model execution/API | Quality and speed depend on hardware/model; tool support varies | Developer local inference |
| vLLM | Shared inference serving for suitable GPU infrastructure | Operational/GPU complexity | Later shared server |

## Browser automation

| Option | Strengths | Recommendation |
|---|---|---|
| Playwright Python + PyTest | Python-native; recommended PyTest plugin; browser context isolation and multi-browser support | Default platform adapter |
| Playwright TypeScript + Playwright Test | Native TS ecosystem, runner, parallelism, tracing and HTML reports | Use when target app/team is TypeScript-centric |

Playwright supports Chromium, Firefox and WebKit. Preserve screenshots, traces, console errors and network metadata. When Playwright TypeScript is used for a TS-centric app, run it behind an AgentQ subprocess adapter that passes run/case metadata via environment/CLI flags and ingests Playwright's JSON/JUnit report and trace/screenshot files into the Evidence plane.

## API and test frameworks
- **PyTest:** primary test runner; fixtures and parametrization.
- **HTTPX:** direct sync/async API checks; foundation for FastAPI TestClient.
- **Schemathesis:** property-based API tests generated from OpenAPI/GraphQL schemas.
- **Pydantic/JSON Schema:** validate AgentQ contracts and structured model outputs.

Do not build a replacement test runner; orchestrate PyTest and normalize its results.

## IoT
- **Mosquitto:** local MQTT broker; supports MQTT 5.0, 3.1.1 and 3.1.
- **Paho MQTT Python:** client for publish/subscribe testing.
- **Virtual devices:** Python simulator with fixed seeds, declarative profiles and injectable faults.

## Observability and reporting
OpenTelemetry for traces/metrics; PostgreSQL for run metadata and JSON event payloads; local artifact folder for MVP; JSON as canonical report, plus HTML/JUnit XML/CSV exports.

## Version, license and compatibility review
Before locking the MVP environment, capture an explicit compatibility lockfile (`uv.lock` or `pip-compile` output) and verify three areas:
- **Licensing:** Core Python stack components (FastAPI, Pydantic, PyTest, HTTPX, Playwright, LangGraph, LiteLLM, Schemathesis, OpenTelemetry, Qiskit) use permissive open-source licenses (MIT, Apache-2.0, BSD), while Eclipse Mosquitto and Eclipse Paho use EPL-2.0 / EDL-1.0 and PostgreSQL uses the PostgreSQL License. Confirm any added provider SDKs or plugins against organization policy.
- **Provider feature parity:** Validate each configured model against a capability matrix (tool/function calling, structured JSON schema output, streaming, token-usage reporting, and local Ollama `api_base` support) before running agentic suites.
- **Python runtime alignment:** Pin a single minor Python line (`>=3.11,<3.13` recommended initially, checking `crewai` and `qiskit` wheel availability on Windows/WSL2/Linux) before adding optional extras.

## Final recommendation
MVP: Python, FastAPI, Pydantic, PyTest, LangGraph, LiteLLM, Ollama, Playwright Python, HTTPX, Schemathesis, Mosquitto, Paho, PostgreSQL and OpenTelemetry.

Defer production CrewAI adapter, vLLM, distributed workers and quantum selection until the baseline works and measurements justify them.
