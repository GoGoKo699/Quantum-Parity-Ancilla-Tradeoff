# Layout, accuracy and several checks

## Choosing the layout

The $`a`$ initialized qubits split the data into $`a+1`$ runs, including empty ones. Their lengths sum to $`n`$, so the longest run has at least $`\lceil n/(a+1)\rceil`$ sites. Distributing the data as evenly as possible between the ancillas attains this value. Combining [achievability](construction.md) and the [converse](converse.md), the optimized quantum depth is

```math
D_{\min}(n,a)=\Theta\!\left(1+\frac{n}{a+1}\right).
```

For example, $`\lfloor\sqrt n\rfloor`$ well-spaced ancillas give depth $`\Theta(\sqrt n)`$. The same number in a single central cluster leaves two data runs of order $`n`$ and still requires depth $`\Theta(n)`$. The fixed-layout theorem captures this difference at identical qubit counts.

## Why the error breakpoint is one half

A depth-one quantum procedure meets error $`1/2`$. Draw one shared fair coin to apply either $`I`$ or the product Pauli $`P`$ on the data, and report a second independent fair bit. This implements the parity dephasing of the data and appends an independent bit. On an arbitrary data-reference input, put $`A=\Pi_0\rho\Pi_0`$ and $`B=\Pi_1\rho\Pi_1`$, with identities on the reference understood. The two reported blocks of the difference from the ideal output are $`(A-B)/2`$ and $`(B-A)/2`$. Since $`A`$ and $`B`$ are positive on orthogonal supports, the half trace distance is

```math
\tfrac12\|A-B\|_1=\tfrac12(\operatorname{Tr} A+\operatorname{Tr} B)=\tfrac12.
```

In the regime $`g>8T+1`$, the converse proves that a depth-$`T`$ projective-readout circuit cannot exceed this accuracy. Dephasing the two sectors takes one layer. Measuring all the data qubits instead yields the parity bit in one round and destroys coherence inside each sector.

## A necessary coverage condition for several commuting checks

Take $`k\ge1`$ independent commuting Pauli observables, where independence means that no nonempty product is proportional to identity. Their simultaneous Lüders projectors have rank $`d/2^k`$ on $`d=2^n`$ data dimensions. In the projective-readout [converse](converse.md), $`k+1`$ newly seeded measurement locations reduce a branch’s rank to at most $`d/2^{k+1}`$. Its normalized Choi overlap with any exact syndrome branch is then at most $`1/2`$.

For branches with at most $`k`$ new seeds, backpropagated effects are confined to the radius-$`2T`$ neighborhoods of the initialized sites and those seeds. If any uncovered data site belongs to a check, the effect has equal trace in that check’s two sectors. The joint projector is contained in one sector of the check, so the squared Choi overlap with that joint projector is again at most $`1/2`$. Consequently error below $`1/2`$ requires that the union of check supports be coverable with the initialized sites and at most $`k`$ additional radius-$`2T`$ centers. On a line this gives an $`\Omega(n/(a+k))`$ depth bound when the checks jointly touch every data site, counting at least one quantum layer. This is a necessary condition. A simultaneous circuit for general overlapping checks also needs compatible routing and scheduling.

## Physical scope

The result counts circuit depth under ideal quantum operations and noiseless reports. The cat check results require prefix XORs, followed by local Pauli corrections, and the probe results require a final parity reduction. Their classical latency depends on the controller architecture. With a single output site and classical communications constrained to nearest-neighbor hops on the same line, the output bit itself has a linear worst-case causal radius. The theorem gives no threshold under local gate or readout noise. The constant-error lower bound for general weak single-site instruments remains open.
