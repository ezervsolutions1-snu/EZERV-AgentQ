# 7. Qiskit and quantum-assisted test selection

## Experimental status
The research idea is to rank/select a diverse subset of test cases under a time budget. Qiskit provides tools for quantum optimization and quantum-kernel machine learning, but library availability does not establish quantum advantage.

## Formulate the task
For each test case define execution cost, risk/priority, feature coverage, historical failure signal and dependencies. Optimize weighted coverage/risk reduction subject to a time budget.

## Classical baselines first
Implement greedy weighted set cover, integer/constraint optimization (for example OR-Tools), diversity ranking and historical-failure prioritization.

## Quantum options
- **Optimization formulation:** encode binary test selection and constraints as QUBO or a supported equivalent, then evaluate using Qiskit optimization tooling.
- **Quantum-kernel classifier:** if labeled historical runs exist, derive fixed-length features and compare a classical SVM with Qiskit QSVC. This is a classification experiment, not itself a scheduler.

## Experimental protocol
Create synthetic/anonymized data; split by time/project to avoid leakage; build classical baselines; implement quantum feature map or optimization formulation; start with a simulator; record backend, shots, seed, circuit depth, qubit count and runtime; compare quality, coverage, budget use and end-to-end time across repeated seeds.

## Go/no-go
Proceed only if repeatable, statistically defensible improvement exists on a meaningful metric without unacceptable overhead. Keep the quantum adapter optional/offline. Never claim speedup without rigorous comparison; never put Qiskit on the ordinary test-run critical path.
