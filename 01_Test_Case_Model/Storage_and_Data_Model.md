# Storage model: prompts, expected outcomes, and evaluation rules

## Logical entities

1. **TestCase** — stable identity and descriptive metadata.
2. **TestCaseVersion** — immutable prompt, context, expected outcome, evaluator configuration, and budget.
3. **PromptTemplate** — parameterized messages with template version and content hash.
4. **Fixture** — synthetic documents, API responses, tool catalog, memory snapshot, or IoT telemetry.
5. **Experiment** — factor matrix, selector method, budget, and hypothesis.
6. **ExperimentRun** — one test/configuration/repetition execution.
7. **TraceEvent** — ordered model, tool, state, network, and agent events.
8. **EvaluationResult** — per-rule scores, aggregate score, pass/fail, rationale, and evidence pointers.
9. **Artifact** — report, trace export, prompt snapshot, or dashboard snapshot.

10. **Evaluator** — versioned rule, reference, or model-assisted judge configuration and calibration reference.

## Recommended relational layout

- `test_cases(test_id PK, title, category, owner, lifecycle_state)`
- `test_case_versions(version_id PK, test_id FK, version, prompt_id FK, fixture_id FK, schema_json, content_hash, approved_at)`
- `prompt_templates(prompt_id PK, version, template_json, content_hash)`
- `fixtures(fixture_id PK, fixture_type, payload_json, content_hash)`
- `evaluators(evaluator_id PK, version, method, input_contract_json, rubric_json, threshold, calibration_set_version, owner)`
- `experiments(experiment_id PK, name, hypothesis, design_json, budget_json, status)`
- `experiment_runs(run_id PK, experiment_id FK, test_version_id FK, agent_build, config_json, repetition, seed, measured_network_latency_ms, started_at, ended_at, status)`
- `trace_events(event_id PK, run_id FK, sequence_no, event_type, timestamp, payload_json)`
- `evaluation_results(result_id PK, run_id FK, evaluator_id FK, evaluator_version, score, passed, details_json)`
- `artifacts(artifact_id PK, run_id FK, artifact_type, uri, checksum)`

## Storage rules
- Store canonical structured fields as JSON/JSONB; index identifiers, categories, lifecycle state, run status, model, and timestamps.
- Store large traces and raw artifacts in object storage; keep immutable URI + checksum in the database.
- Store prompt and fixture snapshots with every run. Never rely only on a mutable template pointer.
- Hash prompt, test version, fixture, agent code/container, evaluator, and configuration.
- Keep secrets out of test payloads. Use secret references in the execution environment, with redaction before persistence.
- Apply retention policies and access controls to traces because tool inputs/outputs may contain sensitive information.
- Use UTC timestamps and a unique idempotency key for run creation.

## Minimum run record
`run_id, test_id, test_version, agent_build, model_provider, model_name, model_version, prompt_hash, temperature, architecture, toolset_version, network_profile, configured_network_latency_ms, measured_network_latency_ms, seed, repetition, start/end time, status, token_usage, tool_calls, cost_estimate, trace_uri, evaluator_version, score, pass/fail`.

## Why immutable snapshots matter
If a prompt, expected answer, tool schema, or evaluator changes after a run, the original result must still be reproducible. A run should point to immutable snapshots, not mutable "latest" records.
