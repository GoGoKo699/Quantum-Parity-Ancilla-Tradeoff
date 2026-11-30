# Parity measurement with sparsely placed ancillas

The circuit measures $`P=Z^{\otimes n}`$ on the designated data sites of an open path. For an arbitrary input, including data entangled with a reference, the circuit returns a bit $`b`$ and applies the unnormalized map $`\rho\mapsto\Pi_b\rho\Pi_b`$, where $`\Pi_b=(I+(-1)^bP)/2`$. Every run returns an outcome, and the output data occupy their original sites. Local Clifford basis changes before and after the circuit give the same instrument for any full-support Pauli string. The [model](model.md) specifies what counts toward depth and the [converse](converse.md) gives its lower bound.

## No initialized ancilla

With $`a=0`$, compute parity onto the leftmost data qubit. Apply CNOT from site $`i`$ to $`i-1`$ in order from $`i=n`$ down to $`i=2`$. For the resulting unitary $`V`$, the endpoint observable satisfies $`V^\dagger Z_1 V=P`$. Measure $`Z_1`$ with its eigenstate retained and reverse the ladder. The operator on the data at outcome $`b`$ is

```math
V^\dagger\frac{I+(-1)^b Z_1}{2}V=\Pi_b.
```

This uses $`2(n-1)`$ two-qubit gates, one single-qubit measurement, and depth $`2n-1`$ when measurement counts as a layer. It also works for $`n=1`$, when both ladders are empty.

## Prepare probes at the available sites

For $`a\geq1`$, list the initialized sites as $`c_1\lt\cdots\lt c_a`$. Use $`k=\lceil a/2\rceil`$ probes $`p_j=c_{2j-1}`$. Use $`m_j=c_{2j}`$ as a meter between probes $`p_j`$ and $`p_{j+1}`$ for $`1\leq j\leq k-1`$. The last initialized site is unused if $`a`$ is even. Prepare the probes in $`\lvert+\rangle`$ and meters in $`\lvert0\rangle`$.

Route a CNOT from each of the two neighboring probes into each meter. To implement a routed CNOT, swap the control along the path until it is adjacent to the target, apply the CNOT, and reverse the swaps. This is exactly the CNOT on the two designated wires tensored with the identity on the crossed wires. The identity holds even when the crossed wires contain arbitrary data correlated with the probe or the reference. Run all routes from left probes to their right meters in parallel, then all routes from right probes to their left meters in parallel. The intervals within each round are disjoint. Measure the meters in the computational basis, obtaining bits $`e_j`$. This round is empty when $`k=1`$.

The meter circuit maps a computational string $`z`$ of the probes to a meter string with entries $`z_j\oplus z_{j+1}`$ and leaves $`z`$ unchanged. Each observed string $`e`$ therefore has two preimages, $`x`$ and its bitwise complement $`\overline{x}`$. They have equal amplitudes because the probe input was $`\lvert+\rangle^{\otimes k}`$. We use the representative defined by $`x_1=0`$ and $`x_{j+1}=x_j\oplus e_j`$. The unnormalized probe state at this meter outcome is

```math
2^{-k/2}\bigl(\lvert x\rangle+\lvert\overline{x}\rangle\bigr).
```

## Couple each probe to its block

Assign each physical site to its nearest probe along the path, breaking ties toward the left. This gives disjoint contiguous intervals, each containing its own probe. Let $`P_j`$ be the product of $`Z`$ on the data in the interval of $`p_j`$, with $`P_j=I`$ when the interval contains no data. In particular, $`P=\prod_j P_j`$.

To apply controlled-$`P_j`$, sweep the probe from its home site toward the farthest assigned data site on the left. At each step, apply CZ if the next site contains data, then swap the probe one site in that direction. On reaching the farthest data site, undo the swaps in reverse order. Repeat the sweep to the right. Skip a sweep with no data in its direction. On an outward sweep each data wire is visited once, and the reverse swaps return all displaced wires, including any crossed meter, to their original sites. Conjugating each CZ by the wire permutations before and after its application shows that its logical control is always $`p_j`$ and its target is the designated data wire. The complete sweep implements controlled-$`P_j`$. The disjoint intervals allow all blocks to run together.

Measure every probe in the $`X`$ basis, with bit $`y_j=0`$ for the positive eigenvalue and $`y_j=1`$ for the negative one. Report $`b=\bigoplus_j y_j`$. Apply $`P_x=\prod_j P_j^{x_j}`$ to the data. The correction consists of parallel on-site $`Z`$ gates, selected by the meter prefix parities. No gate before the final correction depends on the measurement records.

## Instrument identity

For fixed outcomes $`e,y`$, each probe basis component $`\lvert z\rangle`$ applies $`P_z=\prod_j P_j^{z_j}`$. Its overlap with the $`X`$-basis outcome is $`2^{-k/2}(-1)^{z\cdot y}`$, where the inner product is binary. The raw data Kraus operator is therefore

```math
K_{e,y}=2^{-k}\left[(-1)^{x\cdot y}P_x+(-1)^{\overline{x}\cdot y}P_{\overline{x}}\right].
```

Using $`P_{\overline{x}}=P_xP`$, $`P_x^2=I`$, and $`(-1)^{\overline{x}\cdot y}=(-1)^{x\cdot y+b}`$ gives the corrected operator

```math
P_xK_{e,y}=2^{-(k-1)}(-1)^{x\cdot y}\Pi_b.
```

There are $`2^{k-1}`$ possible meter strings and $`2^{k-1}`$ probe readout strings of each parity. The maps for all fine outcomes with the same $`b`$ sum to $`\rho\mapsto\Pi_b\rho\Pi_b`$. Each corrected branch is a scalar multiple of the same projector, so a retained copy of its fine record also carries no information about the input within a parity sector.

For example, in the layout `D D A D A D D A D`, use positions 3 and 8 as probes and position 5 as the meter. The first probe controls the parity of data sites 1, 2, and 4. The second controls the parity of sites 6, 7, and 9. When the meter reports 1, its probe state is proportional to $`\lvert01\rangle+\lvert10\rangle`$. The final correction applies $`Z`$ to the second block. The parity of the two probe readouts is the reported bit for the full six-qubit data register.

## Resource accounting

Let $`g`$ be the largest consecutive run of data sites. Consecutive initialized sites are at most $`g+1`$ edges apart. Each probe-to-meter route therefore uses at most $`g+1`$ edges. Consecutive probes are separated by at most $`2(g+1)`$ edges, and the path endpoints lie at distance at most $`2g+1`$ from their nearest probe. It follows that each sweep uses $`O(g+1)`$ layers. All preparation, measurement and correction stages add a constant number of quantum layers. A SWAP can be compiled into three nearest-neighbor CNOT gates if needed, and CZ into a CNOT and single-qubit Hadamards.

The sums of route lengths and sweep lengths are each $`O(n+a)`$, since the routes in each direction and the probe intervals are disjoint. Thus the circuit uses $`O(n+a)`$ nearest-neighbor two-qubit gates and $`2k-1`$ single-qubit measurements in at most two measurement rounds. The initial placement and a left-to-right traversal of the path suffice to produce a gate schedule. The final classical computation uses $`O(k)`$ XOR operations for the prefix parities and output parity. A tree prefix scan and parity reduction take $`O(\log(k+1))`$ bounded-fan-in depth with nonlocal classical connections. Distribution of the correction bits can use $`O(n+a)`$ work and $`O(\log(n+a+1))`$ depth including the scan. A controller limited to nearest-neighbor classical links can incur linear aggregation or delivery time. The quantum-depth claim counts quantum operation layers and reports classical processing separately.

If the placement can be chosen, partition the $`n`$ data sites among the $`a+1`$ gaps before, between, and after the ancillas. The maximum gap is minimized by distributing the data as evenly as possible, giving $`g=\lceil n/(a+1)\rceil`$. The corresponding quantum depth is $`O(1+n/(a+1))`$. The [finite verification](../verification/README.md) evaluates all fine branch operators for small instances and includes highly uneven placements.
