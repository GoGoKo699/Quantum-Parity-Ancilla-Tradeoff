# Quantum Parity Ancilla Tradeoff

**How much does ancilla placement matter when a circuit measures the parity of live quantum data?** On a nearest-neighbor line, the longest stretch of data without an initialized ancilla determines the optimal quantum depth.

The task is to return one Pauli parity bit and the corresponding projected quantum state, preserving coherence inside the selected sector and correlations with any external reference. The input can be an arbitrary state of all the data qubits.

| Available layout | Optimal quantum depth |
| --- | --- |
| Fixed placement, longest data-only run $`g`$ | $`\Theta(g+1)`$ |
| Best placement of $`a`$ initialized ancillas among $`n`$ data qubits | $`\Theta(1+n/(a+1))`$ |

The [circuit](science/construction.md) prepares a cat state across sparse ancilla probes, sweeps each probe over its assigned data block, and combines the probe readouts. It needs $`O(n+a)`$ nearest-neighbor gates, two measurement rounds with ancillas, and one round without ancillas. The final classical processing computes XORs and delivers single-qubit corrections. The quantum-depth bound treats classical communication as instantaneous.

The [converse](science/converse.md) allows adaptive measurement and reset of the data themselves. A rank-one measurement outside the influence of initialized or previously measured qubits halves the branch’s rank. At depth $`T`$, if $`g>8T+1`$, every branch either loses too much rank or leaves part of the parity invisible to its outcome. With projective readout and reset, this forces at least $`1/2`$ half-diamond error. The exact converse also permits arbitrary single-qubit instruments.

## Exact depth without row ancillas

For an odd row of length $`d`$, [coherent parity on a folded row](science/coherent-row-depth.md) takes exactly $`d+1`$ nearest-neighbor two-qubit layers when the circuit must return arbitrary data on the row.

In related work, [Quantum-Logical-Y-Readout](https://github.com/GoGoKo699/Quantum-Logical-Y-Readout) uses one extra staggered row layer after the same fold to recover a logical sign from an encoded patch by terminal measurement. Its cross-row syndrome relies on the codespace and the final measurement record. The [Bell-block comparison](science/coherent-row-depth.md#relation-to-terminal-logical-y-readout) shows why those measurements disturb states inside a fixed parity sector.

## Read the science

| Question | Where to start |
| --- | --- |
| What must the measurement return, and what resources does it need? | [Model and depth law](science/model.md) |
| How does the circuit use widely spaced ancillas? | [Construction and resource accounting](science/construction.md) |
| Why does measuring the data mid-circuit fail to remove the spacing cost? | [Causal and rank converse](science/converse.md) |
| What changes with layout, classical latency or several checks? | [Consequences](science/consequences.md) |
| Which ingredients and bounds come from earlier work? | [Related work](references/RELATED_WORK.md) |

## Learn the project

The [study route](learning/README.md) uses Daniel Gottesman’s review to connect parity kickback and cat measurements to the circuit. John Watrous’s *The Theory of Quantum Information* (2018) supplies the Choi-operator and channel-discrimination tools for the converse. Follow the [30 milestones](learning/MILESTONES.md), or use the [reading guide](llms.txt) to go directly to a specific argument.

## Reproduce the finite checks

Run the [verification suite](verification/README.md) from the repository root. It checks complete Kraus matrices for 18,176 circuit branches across 919 layouts, including cases with several probes and cases with zero ancillas. The science pages establish the general depth bounds.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
