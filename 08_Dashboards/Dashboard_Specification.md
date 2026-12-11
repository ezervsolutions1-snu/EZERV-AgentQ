# AgentQ dashboard specification

## Dashboard 1 — Experiment overview
Audience: product owner, engineering lead.
- KPI cards: runs completed, pass rate, critical failure count, total cost, p50/p95 latency.
- Trend charts: pass rate and latency by build/model over time.
- Filters: date range, experiment, test category, model, prompt version, architecture, environment.
- Status breakdown: queued, running, passed, failed, needs review, infrastructure error.

## Dashboard 2 — Model and configuration comparison
- Side-by-side table by model/prompt/temperature/architecture.
- Correctness, groundedness, schema validity, tool-selection accuracy.
- p50/p95 latency, tokens, cost per run and cost per successful task.
- Confidence intervals and number of repetitions.
- Highlight statistically and practically meaningful differences; show sample size.

## Dashboard 3 — Failure analysis
- Pareto chart of failure categories.
- Heatmap: factor level × failure category.
- Interaction plots for selected DoCE factors.
- Failure timeline and common trace signatures.
- Drill-down to input, expected behavior, tool trace, evaluator evidence, and fixture.
- Filter critical failures and newly introduced regressions.

## Dashboard 4 — Test selection and coverage
- Required factor-level and t-way interaction coverage.
- Selected vs unselected tests, reason selected, estimated cost.
- Coverage gained per test and remaining coverage gaps.
- Compare random, greedy, covering-array, and QAOA selectors.
- QAOA panel must display feasibility, objective value, optimality gap, runtime, and shots.

## Dashboard 5 — Reproducibility and run health
- Configuration hashes, agent build, provider/model version, evaluator version.
- Repetition spread, flaky-test rate, infrastructure error rate.
- Missing artifacts, unpinned dependencies, and environment drift warnings.

## Interaction design
Clicking any aggregate metric filters the run table. Clicking a failed run opens a trace detail page with chronological events and evaluator evidence. Export CSV/JSON and a signed report manifest. Use role-based access and redact secrets in every view.

## Visual principles
- Always show denominator and sample count beside percentages.
- Distinguish agent failures from infrastructure failures.
- Do not rank models on a single metric without showing trade-offs.
- Label synthetic/demo data clearly.

## Data-to-dashboard field mapping
| Dashboard element | Source entity & fields (`Storage_and_Data_Model.md` / `Evaluation_Workflow.md`) |
|---|---|
| Run status & latency KPIs | `experiment_runs` (`status`, `started_at`, `ended_at`, `measured_network_latency_ms`) |
| Pass rate & quality breakdown | `evaluation_results` (`passed`, `critical_gate_failures[]`, `score_by_dimension{}`, `weighted_quality_score`, `needs_human_review`) |
| Factor/model comparisons | `experiment_runs.config_json` (`model`, `prompt`, `temperature`, `architecture`, `network_profile`) + `repetition` |
| Failure Pareto & trace drill-down | `evaluation_results` (`primary_failure`, `contributing_factors[]`, `evidence[]`) + `trace_events` (`sequence_no`, `event_type`, `payload_json`) |
| Selector & QAOA comparison | `experiments.design_json`, `05_Test_Selection/`, `06_Quantum_Optimization/` (feasibility, objective, optimality gap, shots, runtime) |
| Reproducibility & drift checks | `test_case_versions.content_hash`, `prompt_templates.content_hash`, `experiment_runs.agent_build`, `evaluation_results.evaluator_version` |
