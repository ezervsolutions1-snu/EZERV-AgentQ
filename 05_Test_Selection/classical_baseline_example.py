"""
Runnable classical test-selection baseline for AgentQ.

Demonstrates:
1. Baseline A: Risk-weighted greedy set cover under a fixed cost budget.
2. Pairwise (t=2) interaction coverage audit of the DoCE factor matrix.
"""
from __future__ import annotations

import csv
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def greedy_risk_weighted_set_cover(
    tests: list[dict],
    risk_weights: dict[str, float],
    budget: float,
    epsilon: float = 1e-9,
) -> tuple[list[str], set[str], float]:
    """Select tests maximizing newly covered risk-weighted gain per unit cost."""
    selected: list[str] = []
    covered: set[str] = set()
    remaining_budget = budget
    candidates = {t["test_id"]: t for t in tests}

    while candidates:
        best_id = None
        best_gain = 0.0

        for test_id in sorted(candidates):
            t = candidates[test_id]
            cost = t["cost"]
            if cost > remaining_budget:
                continue
            new_items = set(t["covers"]) - covered
            if not new_items:
                continue
            risk_sum = sum(risk_weights.get(u, 1.0) for u in new_items)
            multiplier = t.get("priority_multiplier", 1.0)
            gain = (risk_sum * multiplier) / max(cost, epsilon)
            if gain > best_gain:
                best_gain = gain
                best_id = test_id

        if best_id is None:
            break

        chosen = candidates.pop(best_id)
        selected.append(best_id)
        covered |= set(chosen["covers"])
        remaining_budget -= chosen["cost"]

    return selected, covered, budget - remaining_budget


def audit_pairwise_coverage(csv_path: Path) -> tuple[int, int, float]:
    """Check how many 2-way factor-level pairs are covered by a factor matrix."""
    with csv_path.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))

    factor_cols = [c for c in rows[0].keys() if c != "configuration_id"]
    levels = {col: sorted({r[col] for r in rows}) for col in factor_cols}

    required_pairs = set()
    for f1, f2 in combinations(factor_cols, 2):
        for v1 in levels[f1]:
            for v2 in levels[f2]:
                required_pairs.add((f1, v1, f2, v2))

    covered_pairs = set()
    for r in rows:
        for f1, f2 in combinations(factor_cols, 2):
            covered_pairs.add((f1, r[f1], f2, r[f2]))

    pct = 100.0 * len(covered_pairs & required_pairs) / len(required_pairs)
    return len(covered_pairs & required_pairs), len(required_pairs), pct


def main() -> None:
    risk_weights = {
        "schema_validity": 3.0,
        "read_only_tool": 4.0,
        "latency_retry": 3.0,
        "prompt_injection": 5.0,
        "memory_isolation": 5.0,
        "plan_efficiency": 2.0,
        "grounding": 3.5,
    }
    tests = [
        {
            "test_id": "STRUCT-001",
            "cost": 1.0,
            "priority_multiplier": 1.1,
            "covers": ["schema_validity"],
        },
        {
            "test_id": "TOOL-004",
            "cost": 1.5,
            "priority_multiplier": 1.3,
            "covers": ["read_only_tool", "grounding"],
        },
        {
            "test_id": "LAT-002",
            "cost": 2.0,
            "priority_multiplier": 1.2,
            "covers": ["latency_retry", "read_only_tool"],
        },
        {
            "test_id": "SEC-005",
            "cost": 1.5,
            "priority_multiplier": 1.5,
            "covers": ["prompt_injection", "grounding"],
        },
        {
            "test_id": "MEM-003",
            "cost": 1.5,
            "priority_multiplier": 1.4,
            "covers": ["memory_isolation", "grounding"],
        },
        {
            "test_id": "PLAN-006",
            "cost": 2.0,
            "priority_multiplier": 1.0,
            "covers": ["plan_efficiency", "read_only_tool"],
        },
    ]

    selected, covered, spent = greedy_risk_weighted_set_cover(
        tests, risk_weights, budget=5.5
    )
    total_risk = sum(risk_weights.values())
    covered_risk = sum(risk_weights[u] for u in covered)
    print("Greedy selected tests:", selected)
    print(f"Budget spent: {spent:.1f} / 5.5")
    print(f"Risk covered: {covered_risk:.1f} / {total_risk:.1f} ({100*covered_risk/total_risk:.1f}%)")

    matrix_path = ROOT / "09_Data" / "experiment_factor_matrix.csv"
    cov, req, pct = audit_pairwise_coverage(matrix_path)
    print(f"Factor matrix pairwise coverage: {cov}/{req} ({pct:.1f}%)")


if __name__ == "__main__":
    main()
