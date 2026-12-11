# Design of Experiments (DoCE) plan for AgentQ

## Objective
Identify which controllable factors materially affect agent correctness, failure rate, latency, and cost, and detect important interactions without running the full Cartesian product for every test case.

## Research question and hypotheses
**RQ:** Which combinations of model, prompt, temperature, architecture, and network latency most strongly influence task success and operational efficiency?

Example hypotheses:
- H1: Prompt format affects structured-output validity.
- H2: Architecture and latency interact to affect completion time and timeout rate.
- H3: Model and temperature interact to affect answer correctness/variance.
- H4: Longer context increases latency and cost, potentially changing model ranking.

## Stage A — factor screening
Start with five two-level factors (32 full-factorial combinations):
- **A (`model`)**: `Model-A` (-1) / `Model-B` (+1)
- **B (`prompt`)**: `baseline` (-1) / `structured` (+1)
- **C (`temperature`)**: `0.0` (-1) / `0.7` (+1)
- **D (`architecture`)**: `single` (-1) / `planner_executor` (+1)
- **E (`latency_ms`)**: `50` (-1) / `500` (+1)

Use a **Resolution V $2^{5-1}$ half-fraction (16 runs)** for initial screening (stored in `09_Data/experiment_factor_matrix.csv`):
- **Generator relation**: $E = A \cdot B \cdot C \cdot D$ (using coded $\{-1, +1\}$ levels)
- **Defining relation**: $I = ABCDE$
- **Alias structure**:
  - Main effects are aliased only with 4-factor interactions: $A = BCDE$, $B = ACDE$, $C = ABDE$, $D = ABCE$, $E = ABCD$.
  - All 10 two-factor interactions are aliased only with 3-factor interactions: $AB = CDE$, $AC = BDE$, $AD = BCE$, $AE = BCD$, $BC = ADE$, $BD = ACE$, $BE = ACD$, $CD = ABE$, $CE = ABD$, $DE = ABC$.
  - Assuming 3-factor and higher interactions are negligible, all 5 main effects and all 10 two-factor interactions are independently estimable in 16 runs (half the cost of the 32-run full factorial).

For a small pilot, run each design point on a balanced subset of representative test cases and repeat stochastic cases 3 times. This is a screening study, not a final performance claim. Note: when exploring continuous numeric factors over broader ranges in deterministic or simulated setups, space-filling computer-experiment designs (such as Latin Hypercube Sampling) can complement fractional factorials.

## Stage B — interaction follow-up
Promote factors with meaningful main effects or plausible mechanisms. Test targeted two-factor interactions:
- model × prompt
- model × temperature
- prompt × architecture
- architecture × latency
- latency × tool reliability

Use a full 2^k factorial for a small subset, or a strength-2 covering array for broad configuration coverage. Increase to strength 3 for high-risk subsystems or where prior failures suggest three-way interactions.

## Stage C — optimization / response surface
For numeric factors (e.g. temperature, latency, context size), explore intermediate levels after screening. Use a response-surface design (e.g. central composite or Box-Behnken where assumptions fit) to model curvature. Do not treat categorical factors as continuous.

## Responses
Primary:
- task completion rate
- critical failure rate
- correctness / groundedness score

Secondary:
- schema-validity rate
- correct-tool-selection rate
- p50/p95 latency
- token and monetary cost per successful task
- retries and tool calls per task
- run-to-run variance
- evaluator disagreement rate

## Analysis
- Estimate main effects and pre-specified interactions.
- Use logistic regression for pass/fail; linear/robust models for continuous outcomes where assumptions are reasonable.
- Include test-case identity as a blocking/random effect when pooling across cases.
- Plot interaction plots and residual diagnostics.
- Report effect sizes and uncertainty intervals, not only p-values.
- Correct for multiple comparisons when exploring many effects.
- Separate exploratory discovery from confirmatory validation on holdout cases.

## Operational controls
Randomize run order; block by provider/time window; use identical fixtures; pin all versions; capture actual latency; record failed infrastructure runs separately from agent failures. Predefine exclusion criteria and repeat policy.

## Deliverables
1. Factor/level registry and constraints.
2. Machine-readable design matrix.
3. Pre-registered hypotheses and response definitions.
4. Run logs with configuration hashes.
5. Main-effect and interaction report.
6. Follow-up design recommendation.

## Decision rule
Promote a factor or interaction when it has (a) practically meaningful effect size, (b) repeatable direction across representative cases, and (c) plausible trace-level explanation. A statistically detectable but operationally trivial effect should not automatically drive product decisions.
