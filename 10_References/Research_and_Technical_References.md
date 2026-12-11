# Research and technical references

The following are foundational references for the design. Verify versions and API details when implementing.

## Combinatorial testing and DoCE
1. NIST, **Combinatorial Methods for Trust and Assurance / ACTS publications** — overview of combinatorial testing, empirical interaction testing, and IPOG references:
   https://csrc.nist.gov/projects/automated-combinatorial-testing-for-software/fundamental-background-papers
2. Lei et al., **IPOG/IPOG-D: Efficient Test Generation for Multi-way Combinatorial Testing** (2007):
   https://www.nist.gov/publications/ipogipog-d-efficient-test-generation-multi-way-combinatorial-testing
3. Kuhn, Wallace, Gallo, **Software Fault Interactions and Implications for Software Testing** (2004), IEEE TSE, DOI: 10.1109/TSE.2004.24.
4. NIST ACTS publications and papers:
   https://csrc.nist.gov/Projects/automated-combinatorial-testing-for-software/acts-library/papers

## Quantum optimization
5. IBM Quantum Platform Documentation, **Quantum Approximate Optimization Algorithm (QAOA)** tutorial:
   https://quantum.cloud.ibm.com/docs/tutorials/quantum-approximate-optimization-algorithm
6. Qiskit Optimization, **Minimum Eigen Optimizer** and QUBO-to-Ising conversion:
   https://qiskit-community.github.io/qiskit-optimization/tutorials/03_minimum_eigen_optimizer.html
7. Qiskit Optimization API, **QAOA**:
   https://qiskit-community.github.io/qiskit-optimization/stubs/qiskit_optimization.minimum_eigensolvers.QAOA.html

## Implementation note
The package deliberately separates stable mathematical formulations from version-sensitive library code. Pin package versions, consult the matching official docs, and include exact environment metadata in experiment reports.
