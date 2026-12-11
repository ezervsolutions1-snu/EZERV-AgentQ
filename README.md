# AgentQ – AI Agent Failure Research

This package defines a research and evaluation foundation for a model-independent platform that identifies, measures and explains failures in AI agents and AI-enabled IoT workflows.

## Acceptance criteria coverage
- Three practical use cases: customer support, browser automation and IoT monitoring.
- Failure taxonomy: model, planning, memory, tools, security, multi-agent, browser/API and IoT.
- Metrics and evaluation methods: task completion, accuracy, latency, cost, robustness and repeatability.
- Reusable scenario suite: JSON and CSV test cases.

## Contents
- `01_Fundamentals/`: LLMs, agent architecture, planning, memory, tools and multi-agent systems.
- `02_Failure_Categories/`: failure taxonomy and detailed failure modes.
- `03_Use_Cases/`: three practical application workflows.
- `04_Evaluation_Framework/`: metrics, evaluation methods, reproducibility and proposed architecture.
- `05_Test_Scenarios/`: machine-readable test suite and execution guide.
- `06_References/`: papers and technical documentation.

## Recommended AgentQ design
Keep the system under test separate from the test platform. Use adapters for different agent frameworks/providers; normalize runs into traces containing model calls, tool calls, state transitions, timestamps, errors, token usage and final outcomes. Evaluate observable postconditions, not merely fluent final text.

## Suggested MVP order
1. Define scenario and normalized trace schemas.
2. Implement one agent adapter and one mock API environment.
3. Add deterministic assertions and a JSON scenario runner.
4. Capture traces and calculate metrics.
5. Add browser and IoT simulators, fault injection and regression reports.
6. Add more model/framework adapters and human review.

All included scenarios are intended for synthetic fixtures, mocks, staging systems or simulated devices. Do not run tests against systems without authorization or connect experimental agents to uncontrolled actuators.
