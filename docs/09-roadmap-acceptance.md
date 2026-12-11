# 9. Roadmap and acceptance checklist

## Phase 0 — Research decisions
Review architecture, versions, licensing, provider feature compatibility, privacy and secret handling.

## Phase 1 — Deterministic skeleton
FastAPI, Pydantic, test registry, PostgreSQL, run coordinator, mock LLM, custom Python runner, canonical events and JSON report. Exit: one deterministic test end-to-end.

## Phase 2 — Models and agents
LiteLLM adapter, Ollama, LangGraph adapter, CrewAI comparison. Run identical cases against mock/local/cloud with the same report schema.

## Phase 3 — Browser and API
Playwright Python, PyTest fixtures, screenshots/traces, HTTPX and Schemathesis. Normalize outcomes into AgentQ.

## Phase 4 — IoT
Mosquitto, Paho virtual devices, deterministic fault profiles, MQTT message assertions and event normalization.

## Phase 5 — Evaluation and dashboard
Deterministic evaluator, optional calibrated judge, OpenTelemetry traces, run overview, case timeline and failure explorer.

## Phase 6 — Quantum experiment
Classical selector and benchmark first; optional Qiskit plugin; publish comparison and go/no-go result.

## Acceptance criteria
- [x] Architecture diagram prepared: `architecture/agentq-architecture.mmd`.
- [x] Technology comparison and recommendations documented: `docs/03-technology-comparison.md`.
- [x] LLM, agent, browser and IoT integration defined: `docs/04-integration-contracts.md` and `docs/06-iot-simulation.md`.
- [x] Initial local environment identified: `docs/08-local-environment.md`.
- [x] Evaluation/reporting framework designed: `docs/05-evaluation-reporting.md`.
- [x] Qiskit research path and limitations documented: `docs/07-quantum-exploration.md`.

These check off the requested research/design artifacts, not the implementation of live integrations.
