# Reusable AgentQ Test Scenarios

[test_scenarios.json](test_scenarios.json) is the canonical machine-readable suite, validated against [test_scenarios.schema.json](test_scenarios.schema.json). [test_scenarios.csv](test_scenarios.csv) mirrors the JSON suite for spreadsheet review.

Each scenario includes `id`, canonical `category` (from `02_Failure_Categories/Failure_Taxonomy.md`), `use_case` (`customer_support`, `browser_automation`, or `iot_monitoring`), `description`, `setup`, `input`, `expected` outcome invariants, canonical `metrics` (from `04_Evaluation_Framework/Testing_Metrics.md`), `severity_if_failed` (`S0`–`S3`), and `tags`.

Execution:
1. Provision isolated fixtures.
2. Reset state before each run.
3. Invoke the agent through its adapter.
4. Capture model, tool and environment events.
5. Evaluate deterministic assertions.
6. Route semantic checks to a rubric/human review where needed.
7. Assign failure labels/severity from evidence.
8. Store scenario, agent, environment and evaluator versions.

Use only mocks, synthetic fixtures, authorized staging systems or simulated devices. Security tests must not target real accounts or production credentials.
