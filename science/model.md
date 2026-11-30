# Model and depth law

## The parity instrument

Let $`n\ge 1`$ data qubits occupy designated vertices of an open path. Their joint state can be arbitrary, including entanglement with an untouched reference. There are $`a\ge 0`$ additional qubits on the remaining vertices, initialized in known one-qubit pure states without preshared entanglement. Here $`g\ge 1`$ is the length of the longest consecutive sequence of data vertices, counting initial and terminal runs.

Write $`P=Z_1\cdots Z_n`$ and $`\Pi_b=(I+(-1)^bP)/2`$. The output is the data on their original sites and one classical bit.

```math
\mathcal L_P(\rho)=\sum_{b=0}^1 |b\rangle\langle b| \otimes \Pi_b\rho\Pi_b.
```

At outcome $`b`$, the projector fixes every state supported on that eigenspace, including entanglement with the reference. Any full-support Pauli string reduces to this case by single-qubit Clifford conjugations. Measuring the individual $`Z_j`$ and keeping their parity has the same output probabilities, while its dephasing of basis states changes the quantum output.

## Circuit and error model

Each site holds one qubit throughout the computation. A slot may hold different logical qubits as the circuit progresses. A quantum layer uses disjoint operations. The two-qubit gates are nearest-neighbor unitaries. Single-qubit unitaries, single-site projective readout, single-site reset and adaptive choices are available. A reset acts on an existing site. For the exact converse, one can also allow a general finite-outcome quantum instrument with a one-qubit input and one-qubit output at a site. Its fine-grained Kraus matrices are $`2\times2`$ and each nonzero matrix has rank one or two. Any ancilla outputs can be discarded at the end. The result includes the classical parity label and all runs.

Classical records are perfect. The controller may use them immediately throughout the device. Quantum depth counts gate and measurement layers. In the lower bound $`T`$ can be the number of two-qubit gate layers on a worst-case branch, since each establishes at most one lattice step of causal reach. The resource account separately gives classical XOR and correction-delivery costs. The model supplies only single-site measurement, the designated device sites, and separable initial ancillas.

For a physical implementation $`\mathcal E`$, define

```math
\Delta(\mathcal E)=\tfrac12\lVert\mathcal E-\mathcal L_P\rVert_\diamond .
```

The diamond norm tests the classical bit and returned quantum register together on arbitrary reference extensions. Each parity projector on the $`2^n`$-dimensional data has rank $`2^{n-1}`$.

## Main theorem

For every fixed placement, a nearest-neighbor Clifford circuit with at most two measurement rounds implements $`\mathcal L_P`$ exactly in quantum depth $`O(g+1)`$. It uses $`O(n+a)`$ two-qubit gates. If $`a=0`$, a CNOT ladder with a parity measurement and its reverse give depth $`O(n)`$.

Conversely, if $`g>8T+1`$, a circuit with arbitrary nearest-neighbor unitary gates and at most $`T`$ two-qubit layers has the following limitations.

- With projective single-site readout and reset, its half-diamond error is at least $`1/2`$.
- Even with arbitrary single-qubit instruments, it cannot implement $`\mathcal L_P`$ exactly.

Thus exact quantum depth is $`\Theta(g+1)`$ at every placement. The same order holds at every error below $`1/2`$ in the projective-readout model. A nontrivial instrument requires at least one quantum layer, including for a single data site. See the [construction](construction.md) and [converse](converse.md).
