# 1. Scope and requirements

## User story
As a development team, we want to research the architecture and technologies required for AgentQ so that we can create a model-independent AI agent and IoT testing platform.

## Goal
A common platform that accepts test plans, selects a strategy, runs deterministic and agent-assisted tests across browser/API/IoT targets, collects evidence, evaluates outcomes and generates reproducible reports.

## Functional requirements
- Version test suites and cases.
- Select cloud or local LLMs through configuration.
- Run LangGraph, CrewAI and custom Python agents through adapters.
- Execute browser tests, API tests and MQTT/IoT simulations.
- Capture correlated events, traces, metrics and artifacts.
- Produce canonical JSON and human-readable reports.
- Support timeouts, bounded retries, cancellation and budgets.
- Experiment with optional test-case ranking.

## Non-functional requirements
Portability, extensibility, reproducibility, privacy, secret redaction, reliability, traceability and cost control.

## Non-goals for MVP
Model training, unrestricted autonomous access, production-device control, replacing PyTest/Playwright, or requiring quantum hardware.

## Users
QA engineers, AI engineers, IoT engineers and developers investigating failures.

## Completion definition
The architecture, comparison, integration contracts, evaluation framework and local environment are documented. This does not imply implementation completion.
