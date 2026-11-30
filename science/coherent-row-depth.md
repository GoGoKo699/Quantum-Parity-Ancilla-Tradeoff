# Coherent parity on a folded row

Take one row of the rotated patch after the fixed transpose-pair Clifford layer and its local basis changes. In the resulting basis the row parity is the product of its $`Z`$ operators. This section asks for the instrument that reports that parity and returns all data qubits to their original row sites. The row has odd length $`d=2m+1\ge 3`$ and its native interaction graph is the open path. During the instrument, the allowed two-qubit gates use disjoint nearest-neighbor edges of that path. There are no initialized ancillary sites and the transpose couplers are idle. All spectator qubits are outside the circuit and can be included in an arbitrary reference, even when they start entangled with the row.

Write $`P=Z_0\cdots Z_{d-1}`$ and $`\Pi_b=(I+(-1)^bP)/2`$. On an arbitrary row state $`\rho`$ with reference $`R`$, the target outcome block is

```math
(\Pi_b\otimes I_R)\rho(\Pi_b\otimes I_R).
```

Classical records are perfect and available for immediate feedforward. One-site gates, readout, reset, and adaptive choices are available. The depth below counts only two-qubit layers after the fold, with disjoint quantum operations in each layer. For exactness the lower bound allows any finite-outcome one-site instrument with one-qubit output.

**Result.** The exact row parity instrument requires and attains $`d+1`$ two-qubit layers. With projective readout and reset, or more generally with rank-one or scalar-unitary fine-grained one-site Kraus operators, any circuit using fewer than $`d+1`$ such layers has half-diamond error at least $`1/2`$.

## Construction

Use site $`m`$ as the center. In parallel, run an inward CNOT sweep on sites $`0,\ldots,m-1`$ toward $`m-1`$ and on sites $`m+1,\ldots,2m`$ toward $`m+1`$. Each arm uses $`m-1`$ layers and both sweeps leave the center untouched. Apply the two CNOTs from these arm endpoints into the center in separate layers. The resulting unitary $`V`$ satisfies $`V^\dagger Z_mV=P`$ because the center bit is the XOR of all the original row bits in the computational basis.

Measure $`Z_m`$ with its eigenstate retained and undo $`V`$. The outcome operator is

```math
V^\dagger\frac{I+(-1)^b Z_m}{2}V=\Pi_b.
```

The circuit uses $`m+1`$ two-qubit layers before measurement and another $`m+1`$ after it, one measurement layer, and $`2(d-1)`$ CNOT gates overall. The operator identity holds on any reference extension.

## Lower bound

Fix a nonzero fine-grained branch and its reported bit $`b`$, resolving any adaptive choices. Let $`A`$ be its Kraus operator on the row and $`N=2^d`$ its input dimension. An exact instrument has a rank-one Choi block for each reported bit. Positivity implies that its nonzero branch operators are proportional to $`\Pi_b`$. Such a branch has rank $`N/2`$, so at least one of its one-site Kraus operators is rank one. All preceding operations are invertible. Consequently, the prefix $`B`$ ending at the first rank-one operator has rank $`N/2`$. Every descendant factors through $`B`$, so $`\ker B\subseteq \ker A`$. Equality of ranks gives $`\ker B=\ker A`$, and the support projector of $`B^\dagger B`$ is $`\Pi_b`$.

The range of the first rank-one operator's effect has a full one-qubit factor at every other site. In propagating that range backward through earlier operations, an invertible one-site operator preserves a full factor. A two-qubit gate can remove a full factor only when its edge touches the current support. The support of $`B^\dagger B`$ therefore has a full factor outside the backward gate cone of the first rank-one site. This follows from $`\operatorname{im}(K^\dagger F K)=K^\dagger\operatorname{im}(F)`$ for positive $`F`$. A parity sector has no full factor on any row site, since changing that site's computational bit changes the parity at fixed values of the other bits. Thus all row sites, including the two endpoints, must lie in the first-event backward cone.

A backward cone through $`t\ge 1`$ two-qubit layers starts from a single site. Its first reverse matching layer reaches at most a pair of adjacent sites, and each subsequent layer extends the reach by at most one edge. Its diameter is at most $`2t-1`$. With zero two-qubit layers the cone is a singleton. The row endpoints are at distance $`2m`$, so the prefix must contain at least $`\lceil(2m+1)/2\rceil=m+1`$ two-qubit layers. Apply the same argument to the adjoint of the fixed branch, $`A^\dagger\propto\Pi_b`$. The last rank-one operator in the forward branch becomes the first in the reversed product, forcing at least $`m+1`$ two-qubit layers after the last event. The prefix and suffix use disjoint layers. In any layer containing both a one-site event and disjoint two-qubit gates, the gates commute with the event and may be assigned wholly to one side. If the first and last rank-one events share a layer, its disjoint gates are assigned once. The total is at least $`2(m+1)=d+1`$.

## Half-diamond witness

Apply the instrument to half of a normalized maximally entangled row-reference state. At reported outcome $`b`$, test the ideal normalized Choi vector $`\mathrm{vec}(\Pi_b)/\sqrt{N/2}`$. For a nonzero fine-grained branch its acceptance is

```math
\frac{|\mathrm{Tr}(\Pi_bA)|^2}{(N/2)\lVert A\rVert_F^2}.
```

Consider a branch with a rank-one operation and fewer than $`d+1`$ two-qubit layers. Either the first-event prefix or the last-event reversed suffix misses a row endpoint in its cone. For the short prefix, let $`Q`$ be the support projector of $`B^\dagger B`$. It has rank $`N/2`$ and a full factor at the missed endpoint. Thus $`\mathrm{Tr}(\Pi_bQ)=\mathrm{rank}(Q)/2=N/4`$, and $`A=AQ`$ gives

```math
|\mathrm{Tr}(\Pi_b A)|^2
=|\mathrm{Tr}(Q\Pi_b A)|^2
\le \lVert \Pi_b Q\rVert_F^2\lVert A\rVert_F^2
=\frac N4\lVert A\rVert_F^2.
```

The short reversed suffix yields the same bound with $`A^\dagger`$, whose overlap is the complex conjugate of the one for $`A`$. A branch without a rank-one operation is proportional to a unitary $`U`$ in the projective/reset or rank-one/scalar-unitary model. Since $`|\mathrm{Tr}(\Pi_bU)|\le N/2`$ and $`\lVert U\rVert_F^2=N`$, its acceptance is also at most $`1/2`$. Averaging over all branches bounds the implemented instrument's acceptance by $`1/2`$. The ideal instrument passes with probability one. The acceptance gap lower-bounds the trace distance on this input, and therefore the half-diamond error.

## Relation to terminal logical Y readout

A Bell block resolves both $`ZZ`$ and $`XX`$. Even if its quantum output were retained, forgetting the second sign would dephase states inside each $`ZZ`$ sector. For example, it takes $`|00\rangle`$ to an equal mixture of $`|00\rangle`$ and $`|11\rangle`$, while the Lüders $`ZZ`$ instrument fixes the input. The second sign is exactly the extra observable that supplies cross-row checks in terminal encoded readout.

The terminal staggered readout measures a fixed set of Bell and single-site Pauli observables after the fold. Starting from the encoded patch, it uses constraints across rows and reports a classical logical $`Y`$ decision. This row theorem applies to the arbitrary-input instrument with the physical row and its within-sector coherence returned. Its bound concerns coherent processing along a single native row path. The earlier transpose layer, the interpretation on the codespace, and the staggered readout's terminal report-fault analysis each have their own hypotheses and resource accounting.

[Quantum-Logical-Y-Readout](https://github.com/GoGoKo699/Quantum-Logical-Y-Readout/blob/main/science/staggered-row-readout.md) gives the threshold proof and a finite verifier for the terminal circuit.
