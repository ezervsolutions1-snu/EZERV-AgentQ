# End-to-end AgentQ sample workflow: input to report

## Scenario
Evaluate a customer-support agent that must look up an order and provide its delivery status. The test suite includes normal, delayed-tool, malformed-tool-response, and wrong-tool-choice variants.

## Workflow
1. Product owner selects a test suite and target agent build.
2. Experiment designer selects factor levels: model A/B, prompt baseline/structured, temperature 0/0.7, architecture single/planner-executor, latency 50/500 ms.
3. Test selector generates a constrained pairwise suite, then adds critical regression tests.
4. Scheduler creates immutable run snapshots and queues repetitions.
5. Sandbox supplies synthetic order fixtures and mocked tools.
6. Agent runs under time, token, tool-call, and permission limits.
7. Trace collector records model messages, tool requests/results, retries, and timing.
8. Evaluators run hard rules, reference checks, then model-assisted rubric.
9. Aggregator computes pass rate, critical failures, p50/p95 latency, cost, and run variance.
10. Failure classifier groups failures by category and likely contributing factors.
11. Dashboard presents comparison, trace drill-down, and recommended next tests.
12. Product owner reviews critical failures and promotes confirmed failures into regression tests.

## Example report interpretation
If the structured prompt improves JSON validity but increases latency, the report should show both effects. If planner-executor improves tool selection only under high latency but adds cost, this is an architecture × latency interaction. Do not collapse these outcomes into one opaque "best agent" score.

## Required artifacts per experiment
- design matrix and selector configuration (`09_Data/experiment_factor_matrix.csv`)
- test-case version IDs and fixture hashes
- agent/model/prompt/tool versions
- raw trace and evaluator outputs ([sample_run.json](file:///c:/Users/vragh/OneDrive/Desktop/AgentQ_Testing_Optimization_Engine/07_End_to_End_Workflow/sample_run.json))
- aggregated metrics, confidence intervals, failure labels, and reproducibility manifest ([sample_experiment_report.json](file:///c:/Users/vragh/OneDrive/Desktop/AgentQ_Testing_Optimization_Engine/07_End_to_End_Workflow/sample_experiment_report.json))
