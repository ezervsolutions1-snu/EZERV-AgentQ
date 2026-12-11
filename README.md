# AgentQ — Research & Architecture Package

**Purpose:** Define a model-independent AI agent and IoT testing platform. Research baseline: December 11, 2026.

## Start here
1. `docs/01-scope.md` — user story, goals and requirements.
2. `docs/02-architecture.md` — architecture and data flow.
3. `architecture/agentq-architecture.mmd` — editable Mermaid diagram (rendered in `architecture/agentq-architecture.md`).
4. `docs/03-technology-comparison.md` — comparisons and recommendations.
5. `docs/04-integration-contracts.md` — common interfaces and event schema.
6. `docs/05-evaluation-reporting.md` — evaluation, metrics and reports.
7. `docs/06-iot-simulation.md` — MQTT and virtual devices.
8. `docs/07-quantum-exploration.md` — Qiskit research track.
9. `docs/08-local-environment.md` — local setup.
10. `docs/09-roadmap-acceptance.md` — phased build and acceptance checklist.
11. `references/research-sources.md` — official documentation links.

## Recommended MVP stack
Python + FastAPI + Pydantic + PyTest + LangGraph + LiteLLM + Ollama + Playwright Python + HTTPX + Schemathesis + Mosquitto + Paho MQTT + PostgreSQL + OpenTelemetry.

CrewAI should be evaluated through a separate adapter prototype. Qiskit remains an optional offline experiment; no quantum speedup is assumed.

## Design rules
- AgentQ owns canonical contracts; adapters translate framework/provider-specific types.
- Prefer deterministic assertions and schemas over LLM judges.
- Persist run/case/trace identifiers, versions, parameters, evidence and artifacts.
- Redact secrets and sensitive payloads.
- Use deterministic virtual devices and fixed seeds.
- Quantum selection must never be a critical-path dependency.

**Important:** This is a research/design package, not a claim that the platform has already been implemented or benchmarked.
