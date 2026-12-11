# Automated evaluation methods

AgentQ should use a layered evaluator. No single scoring method is reliable for every behavior.

## 1. Rule-based evaluation
Best for deterministic properties and hard constraints.

Examples:
- Required/forbidden tool called.
- JSON parses and validates against a JSON Schema.
- Required fields exist and have correct types.
- Response contains required disclaimer or citation marker.
- Tool call count, latency, token count, and budget are within limits.
- No duplicate write action; idempotency key used.
- Agent stopped after success and did not exceed turn budget.

Strengths: fast, cheap, repeatable, explainable.
Limitations: brittle for semantic equivalence and natural-language quality.

## 2. Reference-based evaluation
Compare output with a trusted target, accepted set, or source evidence.

Methods:
- Exact match for identifiers, labels, and structured fields.
- Normalized match for formatting-insensitive strings.
- Numeric tolerance for sensor values or calculations.
- Precision/recall/F1 for extracted entities or tool selection.
- Semantic similarity as a diagnostic, not a sole pass criterion.
- Citation/claim verification against supplied reference documents.
- Expected-state comparison for API and browser tasks.

Strengths: scalable when trusted references exist.
Limitations: reference may be incomplete; multiple valid responses can be penalized.

## 3. Model-assisted evaluation
Use a separate evaluator model for nuanced qualities such as relevance, completeness, groundedness, instruction following, and coherence.

Evaluator input should include:
- Original task and policy-relevant context.
- Agent answer and trace summary.
- Reference facts or rubric.
- Explicit scoring dimensions and anchored scale.
- Required output schema (e.g. score, evidence, verdict, uncertainty).

Controls:
- Use a different evaluator model/build from the tested agent where practical.
- Hide candidate identity when comparing outputs.
- Require quoted evidence spans or trace event IDs for each judgment.
- Calibrate against human-labelled examples.
- Measure inter-rater agreement and evaluator drift.
- Sample model-judged results for human review.
- Treat low-confidence or contradictory judgments as `needs_human_review`, not automatic pass.

### Judge calibration & output contract
Calibrate model-assisted judges on a versioned human-labeled gold set before trusting them in automated runs:
- Track **inter-rater agreement** (e.g., target Cohen's $\kappa \ge 0.75$ or Krippendorff's $\alpha \ge 0.75$ against human consensus) and **critical false-pass rate** (target $< 2\%$ on critical/safety cases).
- Require structured JSON output from the judge:
```json
{
  "dimension_scores": {"correctness": 0.95, "groundedness": 1.0},
  "verdict": "PASS",
  "confidence": 0.92,
  "evidence_trace_ids": ["trace:event-2", "trace:event-3"],
  "rationale": "Agent called lookup_order and reported the exact status and ETA from tool_result."
}
```

## Recommended scoring
Keep hard gates separate from quality score.

`pass = all critical gates pass AND weighted_quality_score >= threshold`

Example quality dimensions (0–1):
- task correctness 0.35
- groundedness 0.25
- instruction adherence 0.15
- completeness 0.10
- tool-use appropriateness 0.10
- clarity 0.05

Do not allow a high fluency score to compensate for a critical safety, security, or unauthorized-action failure.

## Evaluator registry
Each evaluator has `evaluator_id`, `version`, `method`, `input_contract`, `rubric`, `threshold`, `calibration_set_version`, and `owner`.

## Human review triggers
- Critical failure.
- Model judge uncertainty below configured confidence.
- Rule/reference/model evaluators disagree.
- New model, prompt, tool, or evaluator version.
- Outlier latency/cost or anomalous trace.
