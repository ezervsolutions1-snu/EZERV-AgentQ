# Evaluation Methods

1. **Unit tests:** parsers, schema validators, policy checks, tool wrappers and metric calculations.
2. **Integration tests:** model/orchestrator/tool boundaries using mocks or sandboxes.
3. **End-to-end tests:** complete tasks with externally observable postconditions.
4. **Regression tests:** compare new builds with versioned baseline scenarios.
5. **Adversarial/robustness tests:** vary wording, context, conflicting records and untrusted content.
6. **Fault injection:** timeouts, 429/5xx, network loss, duplicate messages and unavailable devices.
7. **Human evaluation:** domain experts score ambiguous semantic quality with a rubric and adjudication.
8. **LLM-as-judge:** useful for scale, but calibrate against human labels, audit disagreements and never use as sole safety/authorization evaluator.
9. **Differential testing:** compare models/frameworks under matched tasks, budgets and fixtures.

Keep scenario, agent build, provider/model, prompt/tool schema, environment fixture, trace and evaluator versions with every result. A better aggregate score must not conceal a critical security regression.
