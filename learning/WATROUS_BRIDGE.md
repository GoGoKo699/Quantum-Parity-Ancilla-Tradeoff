# From Watrous to nondestructive parity readout

A line of qubits holds unknown quantum data. The circuit must return one bit, the sign of a product of local Pauli operators, and leave the state coherent within the observed parity sector. The available initialized sites determine how quickly this can happen.

For supplementary channel-theoretic reading, use John Watrous, *The Theory of Quantum Information*, Cambridge University Press, 2018. Section numbers below follow the author's January 2018 manuscript, which accompanies the book published in April 2018. The author provides the full manuscript and separate chapter PDFs. [Author's manuscript index](https://cs.uwaterloo.ca/~watrous/TQI/) · [Publisher's contents](https://assets.cambridge.org/97811071/80567/toc/9781107180567_toc.pdf)

Watrous develops the linear-operator, instrument, and channel-discrimination tools. The [circuit](../science/construction.md) develops the probe-and-meter schedule, and the [converse](../science/converse.md) connects the preservation of unknown data to the propagation of branch effects along the path.

## Targeted reading

| Reading | Use in this project |
| --- | --- |
| [§§ 1.1.1–1.1.3 · Operators, tensor products, and norms](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) | Multiply local Paulis to form a parity observable. Use tensor factors to find untouched sites and singular values to bound overlap with a lower-rank branch. |
| [§§ 2.1.1–2.1.3 · Registers, states, and purifications](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | Treat unknown data and their external reference as a joint state. Distinguish the product initialization on helper sites from the maximally mixed input used to track branch support. |
| [§§ 2.2.1–2.2.2 · Channels and their representations](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | Compose local operations and follow a fixed measurement record. Use a branch's vectorized Kraus operator in the Choi representation. |
| [§§ 2.3.1–2.3.2 · Measurements and instruments](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | Connect the classical statistics of an effect with its conditioned quantum output. Equation (2.258) includes the retained quantum state as well as the classical register. |
| [§ 3.1.1 and §§ 3.3.1–3.3.3 · State and channel discrimination](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) | Convert the difference in a single witness probability on a reference-assisted input into a lower bound on half the diamond norm. |

## Notation in the project

| Watrous's framework | Project object | Meaning |
| --- | --- | --- |
| Input and output spaces of a mapping | The data register and the returned classical bit | The circuit also acts on initialized helper sites. The target channel takes only data as its input and returns only data and the parity bit. |
| An operator for one term in a Kraus representation | $`A`$ for a refined branch | A branch gives the unnormalized returned state $`A\rho A^\dagger`$ and has effect $`A^\dagger A`$. Fine records reported as the same parity are summed as completely positive maps. |
| A measurement effect and an instrument map | $`\Pi_b`$ and $`\rho\mapsto\Pi_b\rho\Pi_b`$ | The effect gives the probability through its trace pairing with the input. The map also specifies the quantum state retained on the branch. |
| Unnormalized Choi representation $`J(\Phi)`$ | The output on a normalized maximally entangled input | For data dimension $`d=2^n`$, dividing $`J(\Phi)`$ by $`d`$ gives the output state on the returned register and the reference. On a single branch the Choi contribution is the outer product of the vectorized $`A`$, divided by $`d`$. |
| Completely bounded trace norm $`\lVert\cdot\rVert_\diamond`$ | Half-diamond error | The project uses half this norm for the difference between the actual and target instruments. A witness probability gap on a single input is a lower bound on that error. |

## A two-data-qubit example

Place one initialized probe between the two data qubits. Write $`P=Z_1Z_2`$. Prepare the probe in $`\lvert+\rangle`$ and apply a controlled Z between the probe and each neighboring data qubit. On an arbitrary data-reference input vector $`\lvert\psi\rangle`$, with $`P`$ acting only on the data, the state becomes

```math
\frac{\lvert0\rangle\lvert\psi\rangle+\lvert1\rangle P\lvert\psi\rangle}{\sqrt{2}}.
```

An X-basis probe measurement with eigenvalue $`(-1)^b`$ applies $`\Pi_b=(I+(-1)^b P)/2`$ to the data. For the even superposition of $`\lvert00\rangle`$ and $`\lvert11\rangle`$, the outcome is certainly even and the superposition is retained. Individual Z readouts would record which component was present and remove its coherence with the other component.

The [multi-probe circuit](../science/construction.md) generalizes this coherent control. Meter outcomes select two complementary probe strings. The probes couple to separate data blocks. Their X outcomes give the sign of the full Pauli, and the meter record determines a blockwise Pauli correction.

## From branch operators to a depth lower bound

First fix a refined record. This fixes the sequence of gates chosen by classical control. Starting from maximally mixed data, a rank-one operation beyond the region already reached by prior events halves the rank of the remaining branch. Starting from the output identity and working backward, only sites touched by measurement effects and their backward cones contribute to the record-dependent effect. The path geometry connects the two arguments. A short branch with at most one new rank-halving event misses a data site, while branches with two or more such events lose too much rank.

The ideal output block for a given parity has a rank-one Choi operator, although its physical parity projector has matrix rank $`d/2`$. Every branch with too little surviving rank has small overlap with that ray. A branch that misses one parity factor instead has equal effect weight in the two parity sectors, which also limits its overlap. A single witness checks both kinds of branch and therefore tests the complete adaptive instrument. [Depth converse](../science/converse.md)

The quantitative witness uses unitary and rank-one single-site primitives. For exact implementation, the proof can track full tensor factors in support subspaces through arbitrary single-site Kraus operators. Invertible operators preserve a full factor outside the affected region even when they change its weights. The exact and quantitative statements have distinct assumptions. [Model and claims](../science/model.md) · [Depth converse](../science/converse.md)

Continue with the [milestone map](MILESTONES.md) for the complete route from parity projectors to the fixed-layout depth theorem.
