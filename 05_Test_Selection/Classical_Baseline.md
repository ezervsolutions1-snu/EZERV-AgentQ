# Classical test-selection baseline

## Baseline A: risk-weighted greedy set cover
Use this as the first implementation because it is transparent, fast, and easy to benchmark.

Inputs:
- Candidate tests `T`.
- Universe `U` of required coverage items (factor-level pairs, failure modes, tools, or interaction tuples).
- `cover(t)` subset of U exercised by test t.
- `risk(u)` importance weight.
- `cost(t)` estimated execution cost (must be $> 0$).
- `priority_multiplier(t)` optional scalar weight (defaults to `1.0`; e.g., `1.0 + alpha * p_fail(t) + beta * novelty(t)` where `p_fail(t)` is historical failure probability and `novelty(t)` indicates a newly changed component).

At each step choose the test maximizing:

`gain(t) = sum(risk(u) for newly covered u in cover(t)) * priority_multiplier(t) / max(cost(t), epsilon)`

Stop when coverage target is reached or budget is exhausted. Use deterministic tie-breaking by test ID. See [classical_baseline_example.py](file:///c:/Users/vragh/OneDrive/Desktop/AgentQ_Testing_Optimization_Engine/05_Test_Selection/classical_baseline_example.py) for a runnable reference implementation.

Strengths: explainable and low compute.
Weaknesses: greedy may miss globally better combinations; result depends on coverage representation and risk weights.

## Baseline B: pairwise / t-way covering arrays
Use a covering-array generator such as NIST ACTS or a compatible IPOG implementation to cover all pairs (strength 2), then selected triples (strength 3) for high-risk factors. Covering arrays target interaction coverage while avoiding full Cartesian enumeration. NIST documents the IPOG family and its use for t-way combinations.

## Baseline C: historical-failure prioritization
Rank tests using:
`priority = severity × failure_likelihood × novelty × coverage_gain / estimated_cost`

Calibrate weights on labelled historical runs; do not claim probabilities are calibrated until validated.

## Benchmark protocol
Compare selectors on the same candidate pool and fixed budget:
- Random selection
- Greedy risk-weighted set cover
- Pairwise covering-array suite
- Historical-risk ranking
- QAOA/QUBO selector (research variant)

Report:
- percentage of required interactions covered
- number of tests executed
- unique failure modes discovered
- critical failures discovered
- total runtime and cost
- stability across repeated selector runs

## Recommendation
Ship greedy + pairwise generation as the classical production baseline. Keep random selection as a sanity baseline and QAOA as an optional research experiment. Never replace a reliable classical selector solely because a quantum optimizer returns a different selection.
