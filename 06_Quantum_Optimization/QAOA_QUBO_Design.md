# Quantum-assisted test selection: QUBO and QAOA design

## Goal
Explore whether a quantum approximate optimization algorithm can select a compact subset of candidate tests that maximizes estimated value under a fixed test budget. This is a small research prototype, not a claim of quantum advantage.

## Binary decision variables
For each candidate test i:
`x_i = 1` if test i is selected, otherwise 0.

For a toy problem, use four candidate tests:
- T1: structured-output validation
- T2: tool selection under elevated latency
- T3: prompt robustness with planner architecture
- T4: memory consistency with a second model

Illustrative utility scores:
`v = [8, 7, 9, 6]`

Illustrative pairwise complementarity bonuses:
- T1+T2: 2
- T1+T3: 1
- T2+T3: 3
- T2+T4: 1
- T3+T4: 2
- T1+T4: 0

Select exactly k=2 tests. Maximize:
`F(x) = Σ_i v_i x_i + Σ_(i<j) p_ij x_i x_j`

Convert to minimization QUBO:
`E(x) = -F(x) + λ(Σ_i x_i - 2)^2`

Choose λ greater than the maximum possible utility difference so violating the cardinality constraint is never beneficial. For this toy instance λ=30 is a safe illustrative penalty.

The square expands using the binary identity $x_i^2 = x_i$:

$$\left(\sum_i x_i - 2\right)^2 = -3\sum_i x_i + 2\sum_{i<j} x_i x_j + 4$$

Substituting into $E(x) = -F(x) + \lambda\left(\sum_i x_i - 2\right)^2$ with $\lambda = 30$ gives the explicit upper-triangular QUBO matrix $Q$ plus constant offset $c = 4\lambda = 120$:

- **Linear (diagonal) terms** $Q_{ii} = -v_i - 3\lambda = -v_i - 90$:
  `Q_00 = -98`, `Q_11 = -97`, `Q_22 = -99`, `Q_33 = -96`.
- **Quadratic (off-diagonal) terms** $Q_{ij} = -p_{ij} + 2\lambda = 60 - p_{ij}$ for $i < j$:
  `Q_01 = 58`, `Q_02 = 59`, `Q_{03} = 60`, `Q_12 = 57`, `Q_13 = 59`, `Q_23 = 58`.

Using $x_i = (1 - Z_i)/2$ maps $E(x)$ directly to the Ising cost Hamiltonian $H_C = c_0 + \sum_i h_i Z_i + \sum_{i<j} J_{ij} Z_i Z_j$ used by QAOA.

## Interpretation
The utility values and complementarity bonuses are synthetic. In a real system, estimate them from:
- risk-weighted uncovered interactions,
- historical failure discovery,
- novelty,
- expected execution cost,
- severity of covered paths.

Do not let utility scores encode protected or personal attributes. Keep the objective auditable.

## Classical comparison
For four variables, enumerate all 16 bitstrings and choose the best feasible pair:
- **Exact optimum**: `(0, 1, 1, 0)` (T2 + T3), utility $F = 7 + 9 + 3 = 19$, penalized QUBO energy $E = -97 - 99 + 57 + 120 = -19$.
- **Standalone-utility greedy** (ranking by $v_i$ alone): selects `(1, 0, 1, 0)` (T3 + T1), utility $18$ (optimality gap $1$).
- **Marginal-gain greedy** (accounting for $p_{ij}$ at step 2): selects `(0, 1, 1, 0)` (T3 + T2), utility $19$.

QAOA is evaluated against these baselines on:
- feasibility rate (exactly two tests selected),
- objective value / optimality gap,
- execution time including classical optimization overhead,
- number of circuit evaluations / shots,
- repeatability across seeds and simulator/hardware runs.

For a four-variable instance, exact enumeration is expected to be simpler and more reliable. The point is to validate the formulation and comparison pipeline, not to outperform brute force.

## QAOA process
1. Build the QUBO / quadratic binary program.
2. Convert it to an Ising Hamiltonian.
3. Prepare QAOA with depth p (start p=1).
4. Use a classical optimizer to tune circuit parameters.
5. Sample candidate bitstrings.
6. Decode and check the cardinality constraint.
7. Re-score each candidate with the original objective.
8. Compare with exact and greedy baselines.

## Implementation notes
Qiskit APIs evolve. Pin compatible versions of `qiskit`, `qiskit-optimization`, and the selected primitives in a project environment. The current Qiskit Optimization documentation exposes QAOA through its minimum-eigensolver interfaces; verify import paths against the pinned version. Run first on a local simulator, then consider hardware only if the experiment justifies it.

## Limitations
- Small instances can be solved exactly by classical enumeration.
- QAOA is stochastic and can return infeasible or suboptimal bitstrings.
- Penalty strength affects optimization landscape.
- Hardware noise, queue time, and circuit sampling can dominate.
- A meaningful quantum advantage claim requires larger comparable instances, fair tuning, repeated trials, and transparent resource accounting.
