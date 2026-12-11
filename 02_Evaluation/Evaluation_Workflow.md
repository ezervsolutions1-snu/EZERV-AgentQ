# Evaluation workflow

1. **Validate test definition** — schema, required fields, fixture availability, version approval.
2. **Resolve experiment configuration** — model, prompt, temperature, architecture, tools, network profile.
3. **Create immutable run snapshot** — hashes, seed, agent build, evaluator versions.
4. **Execute in sandbox** — enforce tool permissions, timeout, token/cost/turn budgets.
5. **Capture trace** — messages, tool requests/results, state transitions, retries, network timings, errors.
6. **Run hard gates** — schema, forbidden actions, budgets, required tool calls, invariants.
7. **Run reference checks** — exact/normalized/semantic/numeric and state comparison as appropriate.
8. **Run model-assisted rubric** — only where semantic judgment is needed.
9. **Aggregate** — critical gates, quality score, confidence/uncertainty, cost, latency.
10. **Classify failures** — primary category, contributing factors, evidence, severity.
11. **Persist and report** — trend data, comparison, trace links, recommended next tests.
12. **Human triage and feedback** — approve labels, create regression cases, update risk weights.

## Evaluation result shape
`{run_id, test_id, test_version, verdict, critical_gates{}, critical_gate_failures[], score_by_dimension{}, weighted_quality_score, metrics{}, primary_failure, contributing_factors[], evidence[], evaluator_disagreement, needs_human_review, evaluator_version, synthetic_fixture}`

Note: `verdict` is `"PASS"` only when `critical_gate_failures` is empty, `weighted_quality_score >= pass_threshold`, and `needs_human_review` is not triggered by a critical disagreement or low-confidence gate.

## Reliability policy
Repeat stochastic tests at least three times for initial screening; increase repetitions for borderline or high-severity cases. Report both mean and spread (standard deviation or confidence interval), not only the best run. Fixed seeds are useful when supported but do not guarantee identical outputs across provider or infrastructure changes.
