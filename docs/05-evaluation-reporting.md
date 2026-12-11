# 5. Evaluation and reporting

## Evaluation layers
1. Contract correctness: parseability, required fields, schema validity.
2. Functional correctness: browser state, API response, MQTT/device expectation.
3. Task success: explicit objective and acceptance assertions.
4. Agent behavior: tool choice, valid arguments, bounded steps, recovery.
5. Reliability: completion, retry, timeout and flaky rates.
6. Performance: total and per-step latency.
7. Cost/resources: token usage/provider cost if available, CPU/RAM and local throughput.
8. Observability completeness: correlated spans/events/artifacts.

## Oracle priority
Use deterministic assertions and invariants first, schema checks second, domain rules third, differential tests and human review where needed. LLM-as-a-judge is assistive, not the sole source of truth.

## Metrics
- Case pass rate = passed / executed.
- Task success rate = successful tasks / completed tasks.
- Tool-call validity = schema-valid calls / all calls.
- Recovery rate = injected recoverable failures followed by successful recovery / recoverable injected failures.
- P50/P95 latency.
- Flake rate across controlled repeats.
- Trace completeness.
- API contract violation rate.
- MQTT expected-message delivery ratio.

Always report sample size, denominator, environment and time window.

## LLM judge controls
Persist rubric version, judge model/provider, parameters, evidence supplied, structured scores, rationale and deterministic checks. Calibrate against human-labeled examples and sample for review. A judge can be confidently wrong.

## Failure taxonomy
`MODEL_OUTPUT`, `MODEL_TRANSPORT`, `AGENT_PLANNING`, `TOOL_SELECTION`, `TOOL_EXECUTION`, `BROWSER_ASSERTION`, `API_CONTRACT`, `IOT_MESSAGE`, `ENVIRONMENT`, `EVALUATION`, `UNKNOWN`.

## Report schema
Canonical JSON should include schema version, run ID, suite/version, status, timestamps, duration, environment, framework/provider/model config, case totals, metrics, failures, per-case results, trace refs and artifact refs.

## Dashboard views
Run overview; case timeline; failure explorer; provider/model comparison; IoT topic timeline; reliability trends.

## Link to the supplied AI Observability presentation
The presentation distinguishes LLM observability from agentic AI observability and proposes correlating model inputs/outputs, agent interactions, tool calls, traces and performance metrics. AgentQ adopts this correlation idea but links each observation to a test case, expected result, evaluation and reproducible artifact.

The presentation reports LumiMAS results on seven CrewAI/LangGraph applications: 75.0% average detection accuracy, 75.4% average F1 and about 0.057 seconds average detection time. These are figures reported by the supplied slides, not independently validated here and not AgentQ benchmarks. The slides also identify retraining needs and limited task-verification coverage. Keep deterministic task verification separate from anomaly detection.
