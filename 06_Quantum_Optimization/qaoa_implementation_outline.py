"""
Toy QUBO & QAOA test-selection runner for AgentQ.

Loads 06_Quantum_Optimization/QUBO_Toy_Instance.json, computes:
1. Exact brute-force enumeration over all 16 bitstrings.
2. Standalone-utility and marginal-gain greedy baselines.
3. Explicit QUBO matrix Q and Ising Hamiltonian H_C.
4. QAOA p=1 optimization:
   - Uses Qiskit Optimization (QuadraticProgramToQubo + QAOA + MinimumEigenOptimizer)
     when `qiskit` and `qiskit_optimization` are installed.
   - Falls back to an exact dependency-free p=1 QAOA statevector simulator so
     the formulation can always be verified end-to-end.
"""
from __future__ import annotations

import cmath
import json
import math
from itertools import product
from pathlib import Path

INSTANCE_PATH = Path(__file__).resolve().parent / "QUBO_Toy_Instance.json"


def load_instance(path: Path = INSTANCE_PATH) -> tuple[list[str], list[float], dict[tuple[int, int], float], int, float]:
    data = json.loads(path.read_text(encoding="utf-8"))
    names = data["variables"]
    utility = [float(v) for v in data["utility"]]
    bonus = {
        (i, j): float(data["pairwise_bonus"][f"T{i+1}_T{j+1}"])
        for i in range(len(names))
        for j in range(i + 1, len(names))
    }
    return names, utility, bonus, int(data["cardinality"]), float(data["penalty_lambda"])


def objective_value(bits: tuple[int, ...], utility: list[float], bonus: dict[tuple[int, int], float]) -> float:
    score = sum(utility[i] * bits[i] for i in range(len(utility)))
    score += sum(w * bits[i] * bits[j] for (i, j), w in bonus.items())
    return score


def qubo_energy(
    bits: tuple[int, ...],
    utility: list[float],
    bonus: dict[tuple[int, int], float],
    k: int,
    penalty: float,
) -> float:
    return -objective_value(bits, utility, bonus) + penalty * (sum(bits) - k) ** 2


def build_qubo_and_ising(
    utility: list[float],
    bonus: dict[tuple[int, int], float],
    k: int,
    penalty: float,
) -> tuple[dict[tuple[int, int], float], float, float, list[float], dict[tuple[int, int], float]]:
    """Expand E(x) = -F(x) + penalty * (sum(x) - k)^2 into QUBO Q + const and Ising H_C."""
    n = len(utility)
    qubo: dict[tuple[int, int], float] = {}
    for i in range(n):
        qubo[(i, i)] = -utility[i] + penalty * (1 - 2 * k)
    for (i, j), w in bonus.items():
        qubo[(i, j)] = -w + 2.0 * penalty
    qubo_const = penalty * (k ** 2)

    # Substitute x_i = (1 - z_i) / 2 into sum Q_ii x_i + sum_{i<j} Q_ij x_i x_j + qubo_const
    ising_const = qubo_const
    h = [0.0] * n
    J: dict[tuple[int, int], float] = {}
    for i in range(n):
        ising_const += 0.5 * qubo[(i, i)]
        h[i] += -0.5 * qubo[(i, i)]
    for (i, j), qij in qubo.items():
        if i < j:
            ising_const += 0.25 * qij
            h[i] += -0.25 * qij
            h[j] += -0.25 * qij
            J[(i, j)] = 0.25 * qij
    return qubo, qubo_const, ising_const, h, J


def greedy_standalone(utility: list[float], bonus: dict[tuple[int, int], float], k: int) -> tuple[float, tuple[int, ...]]:
    chosen = sorted(range(len(utility)), key=lambda i: (-utility[i], i))[:k]
    bits = tuple(1 if i in chosen else 0 for i in range(len(utility)))
    return objective_value(bits, utility, bonus), bits


def greedy_marginal(utility: list[float], bonus: dict[tuple[int, int], float], k: int) -> tuple[float, tuple[int, ...]]:
    n = len(utility)
    selected: list[int] = []
    for _ in range(k):
        best_i = max(
            (i for i in range(n) if i not in selected),
            key=lambda i: (
                utility[i] + sum(bonus.get((min(i, j), max(i, j)), 0.0) for j in selected),
                -i,
            ),
        )
        selected.append(best_i)
    bits = tuple(1 if i in selected else 0 for i in range(n))
    return objective_value(bits, utility, bonus), bits


def exact_qaoa_p1_reference(
    energies: list[float], n: int
) -> tuple[float, float, float, dict[tuple[int, ...], float]]:
    """Dependency-free exact p=1 QAOA statevector grid search over (gamma, beta)."""
    dim = 1 << n
    init_amp = 1.0 / math.sqrt(dim)

    def simulate(gamma: float, beta: float) -> tuple[float, list[float]]:
        state = [init_amp * cmath.exp(-1j * gamma * energies[idx]) for idx in range(dim)]
        c, s = math.cos(beta), -1j * math.sin(beta)
        for q in range(n):
            bit = 1 << (n - 1 - q)
            for idx in range(dim):
                if not (idx & bit):
                    a0, a1 = state[idx], state[idx | bit]
                    state[idx] = c * a0 + s * a1
                    state[idx | bit] = s * a0 + c * a1
        probs = [abs(amp) ** 2 for amp in state]
        exp_val = sum(p * e for p, e in zip(probs, energies))
        return exp_val, probs

    best = (float("inf"), 0.0, 0.0, [])
    for gi in range(1, 40):
        gamma = math.pi * gi / 40.0
        for bi in range(1, 40):
            beta = 0.5 * math.pi * bi / 40.0
            exp_val, probs = simulate(gamma, beta)
            if exp_val < best[0]:
                best = (exp_val, gamma, beta, probs)

    exp_val, gamma, beta, probs = best
    prob_map = {
        tuple((idx >> (n - 1 - q)) & 1 for q in range(n)): probs[idx]
        for idx in range(dim)
    }
    return exp_val, gamma, beta, prob_map


def try_qiskit_qaoa(
    utility: list[float],
    bonus: dict[tuple[int, int], float],
    k: int,
    penalty: float,
) -> bool:
    try:
        from qiskit.primitives import StatevectorSampler  # pyright: ignore[reportMissingImports]
        from qiskit_optimization import QuadraticProgram  # pyright: ignore[reportMissingImports]
        from qiskit_optimization.algorithms import MinimumEigenOptimizer  # pyright: ignore[reportMissingImports]
        from qiskit_optimization.converters import QuadraticProgramToQubo  # pyright: ignore[reportMissingImports]
        from qiskit_optimization.minimum_eigensolvers import QAOA  # pyright: ignore[reportMissingImports]
        from qiskit_optimization.optimizers import COBYLA  # pyright: ignore[reportMissingImports]
    except ImportError:
        return False

    qp = QuadraticProgram("agentq_test_selection")
    for i in range(len(utility)):
        qp.binary_var(name=f"x{i}")
    linear = {f"x{i}": -utility[i] for i in range(len(utility))}
    quadratic = {(f"x{i}", f"x{j}"): -w for (i, j), w in bonus.items()}
    qp.minimize(linear=linear, quadratic=quadratic)
    qp.linear_constraint(
        linear={f"x{i}": 1 for i in range(len(utility))},
        sense="==",
        rhs=k,
        name="select_exactly_k",
    )

    qubo = QuadraticProgramToQubo(penalty=penalty).convert(qp)
    qaoa = QAOA(sampler=StatevectorSampler(seed=42), optimizer=COBYLA(maxiter=100), reps=1)
    result = MinimumEigenOptimizer(qaoa).solve(qubo)
    print("Qiskit QAOA solution:", tuple(int(v) for v in result.x), "QUBO fval:", result.fval)
    return True


def main() -> None:
    names, utility, bonus, k, penalty = load_instance()
    n = len(names)

    all_bits = list(product([0, 1], repeat=n))
    feasible = [(objective_value(b, utility, bonus), b) for b in all_bits if sum(b) == k]
    exact_val, exact_bits = max(feasible)
    energies = [qubo_energy(b, utility, bonus, k, penalty) for b in all_bits]
    best_energy, best_energy_bits = min(zip(energies, all_bits))

    print(f"Exact classical optimum: value={exact_val:.1f}, bits={exact_bits}")
    print(f"Best penalized QUBO bitstring: energy={best_energy:.1f}, bits={best_energy_bits}")
    print(f"Standalone-utility greedy: value={greedy_standalone(utility, bonus, k)[0]:.1f}, bits={greedy_standalone(utility, bonus, k)[1]}")
    print(f"Marginal-gain greedy:      value={greedy_marginal(utility, bonus, k)[0]:.1f}, bits={greedy_marginal(utility, bonus, k)[1]}")

    _, _, ising_const, h, J = build_qubo_and_ising(utility, bonus, k, penalty)
    for b, e in zip(all_bits, energies):
        z = [1 - 2 * bit for bit in b]
        e_ising = ising_const + sum(h[i] * z[i] for i in range(n)) + sum(J[(i, j)] * z[i] * z[j] for (i, j) in J)
        assert math.isclose(e, e_ising, abs_tol=1e-9), f"Mismatch at {b}: {e} vs {e_ising}"
    print(f"Ising Hamiltonian verified across all {len(all_bits)} states (const={ising_const:.2f}).")

    if not try_qiskit_qaoa(utility, bonus, k, penalty):
        exp_val, gamma, beta, prob_map = exact_qaoa_p1_reference(energies, n)
        top_bits, top_prob = max(prob_map.items(), key=lambda kv: kv[1])
        feasible_prob = sum(p for b, p in prob_map.items() if sum(b) == k)
        print("Qiskit Optimization not installed; ran exact p=1 QAOA statevector reference:")
        print(f"  Best (gamma={gamma:.3f}, beta={beta:.3f}) -> <H_C>={exp_val:.3f}")
        print(f"  Most probable bitstring: {top_bits} (prob={top_prob:.3f}, feasible_prob={feasible_prob:.3f})")


if __name__ == "__main__":
    main()
