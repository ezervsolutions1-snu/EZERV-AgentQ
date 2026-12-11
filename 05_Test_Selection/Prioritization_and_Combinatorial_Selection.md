# Test prioritization and combinatorial selection

## Prioritization dimensions
1. Severity: consequence if the behavior fails.
2. Likelihood: observed or estimated failure probability.
3. Exposure: how often the feature/path is used.
4. Novelty: new model, prompt, tool, architecture, or code path.
5. Coverage gain: uncovered factor interactions or failure categories.
6. Cost: expected tokens, tool calls, wall time, and provider expense.
7. Flakiness: uncertainty from unstable infrastructure or stochastic output.

Use a transparent score and retain the component values for audit. Avoid hiding decisions inside a single opaque ML score.

## Combinatorial selection
If there are k factors with multiple levels, full factorial size is the product of their level counts. A t-way covering array ensures every allowed combination of levels for every set of t factors appears in at least one test row.

- Strength 2: good default for broad screening.
- Strength 3: targeted for high-risk interactions.
- Strength 4+: use selectively where safety/security or prior evidence justifies cost.

Apply constraints before generation (e.g. an architecture only supports certain models). Measure achieved coverage over valid combinations, not impossible combinations.

## Adaptive selection loop
After each batch:
1. Update failure probabilities and coverage gaps.
2. Increase priority for newly observed failure signatures and nearby configurations.
3. Add regression tests for confirmed failures.
4. Select next batch under remaining budget.
5. Preserve a holdout set so adaptive selection does not overfit the evaluated suite.

## Stop conditions
Stop when budget is reached, target coverage is met, marginal information gain falls below threshold, or a critical failure requires investigation. Critical failures should trigger a pause and triage rather than blind continuation.
