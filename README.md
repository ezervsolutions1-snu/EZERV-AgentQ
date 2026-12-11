# AgentQ — Intelligent Testing & Optimization Engine

A research and design package for an engine that automatically evaluates AI agents under varied configurations, selects informative experiments, and produces actionable reports.

## Scope and status
This package completes the requested **design and research deliverables**. It is not a deployed testing platform and does not claim that experiments have been executed against a production agent. The included scenarios and data are illustrative fixtures intended to be adapted and run.

## Acceptance-criteria traceability

| Acceptance criterion | Deliverable |
|---|---|
| Test-case structure and evaluation workflow documented | `01_Test_Case_Model/`, `02_Evaluation/`, `07_End_to_End_Workflow/` |
| DoCE experimental plan prepared | `04_DoCE/DoCE_Experimental_Plan.md` |
| Classical test-selection baseline identified | `05_Test_Selection/Classical_Baseline.md` |
| Quantum-assisted optimization problem defined | `06_Quantum_Optimization/QAOA_QUBO_Design.md` and sample data |
| Sample AI-agent workflow from input to report | `07_End_to_End_Workflow/Sample_Workflow.md`, `sample_run.json`, and `sample_experiment_report.json` |
| Dashboards designed | `08_Dashboards/Dashboard_Specification.md` |

## Folder map
- `01_Test_Case_Model/` — reusable schema, storage model, example test.
- `02_Evaluation/` — rule-based, reference-based, and model-assisted evaluation.
- `03_Experiment_Factors/` — factors, levels, constraints, outcomes.
- `04_DoCE/` — screening, fractional factorial, interaction analysis, follow-up plan.
- `05_Test_Selection/` — prioritization, covering arrays, classical greedy baseline, runnable example.
- `06_Quantum_Optimization/` — QUBO formulation, toy instance, Qiskit/statevector runner.
- `07_End_to_End_Workflow/` — input-to-report workflow, sample trace, and aggregated report.
- `08_Dashboards/` — dashboard pages, charts, filters, drill-downs.
- `09_Data/` — JSON/CSV test fixtures and factor matrix.
- `10_References/` — foundational technical references.

## Recommended implementation order
1. Implement test-case schema, versioning, and storage.
2. Build deterministic rule-based evaluators and run logging.
3. Add reference-based metrics and model-assisted judging with calibration.
4. Implement full-factorial/covering-array generation and the greedy baseline.
5. Add experiment orchestration, repeat runs, and result aggregation.
6. Build dashboards and report export.
7. Add the QUBO/QAOA experiment behind an optional research adapter.
8. Compare all selectors on identical candidate pools and budgets.

## Important evaluation safeguards
- Keep agent execution separate from scoring.
- Treat model-assisted scores as evidence, not ground truth.
- Record model/provider/version, prompt hash, tool versions, seed, timestamps, and environment.
- Use fixed test fixtures for regression and separate holdout cases for evaluation.
- Never let an agent under test grade itself.
- Do not expose secrets or real personal data in test prompts or logs.
