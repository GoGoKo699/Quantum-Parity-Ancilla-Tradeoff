# Lower bounds from rank and light cones

Let $`P=Z^{\otimes n}`$ on the designated data sites and $`\Pi_b=(I+(-1)^b P)/2`$. The ideal instrument reports $`b`$ and returns $`\Pi_b\rho\Pi_b`$ in that outcome block. The depth bound below uses $`T`$ nearest-neighbor two-qubit layers on every branch. Single-site operations do not increase this count. The [model](model.md) also accounts for single-site and readout layers in total quantum depth.

**Theorem.** Let $`g`$ be the length of the longest consecutive run of data sites on the path. If

```math
g>8T+1,
```

then any protocol returning a bit on every run and using local unitaries with adaptive single-site projective measurement and reset has half-diamond error at least $`1/2`$. The same statement holds whenever each fine-grained single-site Kraus operator is rank one or proportional to a unitary. Under arbitrary single-site qubit instruments, the same depth condition rules out exact implementation.

The depth bound allows unrestricted classical processing, including adaptive gate locations and final corrections. All nonzero outcomes contribute to the implemented channel.

## Fix a fine-grained branch

Resolve all Kraus indices of the on-site operations and all classical random choices. Once this full record is fixed, the adaptive circuit has a definite sequence of operators. If an ancillary site is traced out at the end, insert product-basis bras at that site in the fine-grained description. Each bra can be represented by a rank-one operator that leaves a fixed pure output at that site. These extra indices need never be physically measured. They give a Kraus decomposition of the same output channel.

Write $`A`$ for the resulting operator from input data to output data in one nonzero branch. The initial product ancillas are supplied by an isometry $`V`$, and the final fixed ancillary outputs can be dropped. If $`M`$ is the branch's product of physical operators, including the final local bras represented as rank-one operators, then

```math
E:=A^\dagger A=V^\dagger M^\dagger M V.
```

Both the rank of $`A`$ and the spatial dependence of $`E`$ matter. The first detects loss of quantum information. The second determines which input sites can influence the fine-grained record.

## Forward propagation bounds rank loss

Run the fixed branch on the maximally mixed data state, of dimension $`d=2^n`$, with the initialized ancillas. Start a marked set at the initialized ancillary sites. At each nearest-neighbor layer, extend the marked set across every gate that meets it. When a rank-one operation falls outside the marked set, mark its site as a new starting point. This spreads each mark at most one edge per layer. A single-site operation on an already marked site adds no starting point.

For rank-one operations and scalar multiples of unitaries, the unnormalized conditional state is an identity tensor factor on the unmarked sites. Initially this holds by the input choice. A unitary acting entirely outside the marked set preserves that identity factor. A unitary crossing the set boundary can affect only the newly marked site. A rank-one operation outside the marked set replaces one rank-two identity factor by rank one. Consequently each new starting point halves the rank at that instant. Subsequent branch operators cannot increase rank. With at least two such points,

```math
\operatorname{rank}(A)\le d/4.
```

For arbitrary one-qubit instruments, every nonzero fine-grained operator is rank one or invertible. Replace the identity-factor statement by a range statement. The conditional state's range factors as a subspace on the marked sites tensored with the entire Hilbert space of the unmarked sites. An invertible operator on an unmarked site preserves that full factor. A rank-one operation there again halves the dimension. The same bound on $`\operatorname{rank}(A)`$ therefore holds for arbitrary single-site qubit instruments.

## Backward propagation locates the branch effect

Propagate the output identity backward through the fixed branch by $`F\mapsto K^\dagger F K`$ at each operation $`K`$. For the projective and reset model, include every rank-one operation as a starting point for a backward cone. An operation proportional to a unitary preserves an identity factor on sites outside the cone. A two-qubit unitary can propagate existing support across its edge, and a rank-one operation can add support at its own site. Thus $`M^\dagger M`$ is an identity tensor factor at every site outside the union of backward cones from rank-one operations.

In the arbitrary single-site model, the same propagation bounds where the *range* of $`M^\dagger M`$ fails to factor as the full Hilbert space. For positive $`F`$,

```math
\operatorname{im}(K^\dagger F K)
=\operatorname{im}(K^\dagger F^{1/2})
=K^\dagger\operatorname{im}(F).
```

An invertible on-site operator preserves a full site factor. Compressing the initial ancillas also preserves a full factor at an uncovered data site, since $`\operatorname{im}(V^\dagger F V)=V^\dagger\operatorname{im}(F)`$ and $`V^\dagger`$ acts trivially on that data site.

Each rank-one operation is also in a forward cone from an initialized site or a newly marked starting point, possibly its own. If there is at most one new starting point, then each backward cone reaches only sites within graph distance $`2T`$ of an initialized site or that extra point. One factor of $`T`$ comes from the forward path to the operation, and the other from the backward path to the input.

Within a data run of length $`g`$, initialized sites lie beyond its ends. Their radius-$`2T`$ balls cover at most $`4T`$ sites of the run. One extra ball covers at most $`4T+1`$ more. Since $`g>8T+1`$, some data site is uncovered. Call it $`j`$. The projective and reset model then has $`E=I_j\otimes E_{\bar j}`$, hence

```math
\operatorname{Tr}(P E)=0,
\qquad
\operatorname{Tr}(\Pi_b E)=\tfrac12\operatorname{Tr}(E)
\quad (b=0,1).
```

For arbitrary single-site instruments, $`\operatorname{im}(E)`$ factors as $`\mathbb C^2_j`$ tensored with a nonzero subspace of the remaining sites.

## A witness for half-diamond error

Apply the implemented instrument to one half of a normalized maximally entangled data-reference state. Use the Hilbert–Schmidt vectorization $`\operatorname{vec}`$ in that basis. In classical outcome block $`b`$, the ideal output lies on the unit ray

```math
v_b=\frac{\operatorname{vec}(\Pi_b)}{\sqrt{d/2}}.
```

A fine-grained branch with operator $`A`$ and reported bit $`b`$ occurs with probability $`\lVert A\rVert_F^2/d`$ and contributes the normalized vector $`\operatorname{vec}(A)/\lVert A\rVert_F`$. Its acceptance by the ray test is

```math
\frac{|\operatorname{Tr}(\Pi_b A)|^2}{(d/2)\lVert A\rVert_F^2}.
```

**At least two new starting points.** Use the trace and operator norm inequality, then Cauchy–Schwarz on the singular values of $`A`$:

```math
|\operatorname{Tr}(\Pi_b A)|
\le \lVert A\rVert_1
\le \sqrt{\operatorname{rank}(A)}\,\lVert A\rVert_F.
```

Thus acceptance is at most $`(d/4)/(d/2)=1/2`$.

**At most one new starting point.** The uncovered site gives $`\lVert A\Pi_b\rVert_F^2=\operatorname{Tr}(\Pi_b E)=\lVert A\rVert_F^2/2`$. Hilbert–Schmidt Cauchy–Schwarz gives

```math
|\operatorname{Tr}(\Pi_b A)|^2
=|\operatorname{Tr}(\Pi_b A\Pi_b)|^2
\le (d/2)\lVert A\Pi_b\rVert_F^2
= (d/2)\lVert A\rVert_F^2/2.
```

Average over fine-grained branches and use the test that projects onto $`v_b`$ in each reported block. The test accepts with probability one on the ideal output and with probability at most $`1/2`$ on the actual output. Its acceptance gap lower-bounds trace distance for this input and thereby lower-bounds half the diamond norm by $`1/2`$.

## Exactness under arbitrary single-site instruments

An exact implementation has a rank-one Choi matrix in each classical block. Each fine-grained branch in block $`b`$ contributes a positive rank-one Choi matrix, so every nonzero $`A`$ in that block must be proportional to $`\Pi_b`$. Its rank is then $`d/2`$. This excludes branches with at least two new starting points. With at most one, the range of $`E`$ contains the full tensor factor at the uncovered data site $`j`$. A parity sector has no such factor. On states in either eigenbasis component on the remaining qubits, changing the local $`Z_j`$ eigenvalue changes the joint parity. Thus $`E`$ cannot be proportional to $`\Pi_b`$.

The exact argument uses support subspaces. Invertible weak-measurement operators can change the eigenvalues of $`E`$ on a full factor, so the equality of its parity-sector traces used in the half-diamond argument is unavailable in this wider model.

## Coverage on a general graph

The same proof applies to any graph with one qubit per vertex and disjoint edge gates in each layer. Exact implementation, or half-diamond error below $`1/2`$ in the projective and reset model, requires that the radius-$`2T`$ balls about all the initialized sites together with at most one additional radius-$`2T`$ ball cover all data vertices. The path estimate follows by counting covered sites inside the longest data run. The [path construction](construction.md) establishes matching order there. The [consequences](consequences.md) discuss what the depth and error claims imply for placement.

### Refinement from the first new starting point

The additional ball can have radius $`T`$. Suppose the smaller balls leave a data vertex uncovered for every choice of the additional center. For a branch with a new starting point, let $`B`$ map the input data to the whole device immediately after the first such rank-one operation. Let $`Q`$ be the support projector of $`B^\dagger B`$. Its rank is at most $`d/2`$ by the forward argument. In the backward argument for this prefix, all earlier rank-one operations are in forward cones of initialized sites. Their backward cones reach at most distance $`2T`$ from those initial sites. The first new starting point contributes only its own backward cone, of radius at most $`T`$. Thus $`Q`$ has a full tensor factor at some uncovered data site. This uses the range argument and holds even for arbitrary one-qubit Kraus operators in the prefix.

Every descendant branch factors through $`B`$, so its final operator satisfies $`A=AQ`$. The full tensor factor gives $`\operatorname{Tr}(\Pi_b Q)=\operatorname{rank}(Q)/2`$. Hence

```math
|\operatorname{Tr}(\Pi_b A)|^2
= |\operatorname{Tr}(Q\Pi_b A)|^2
\le \lVert \Pi_b Q\rVert_F^2\lVert A\rVert_F^2
\le (d/4)\lVert A\rVert_F^2.
```

This bounds Choi test acceptance by $`1/2`$ regardless of later operations on that branch. For a branch with zero new starting points, the effect or its support has a full factor outside the initialized-site balls, and the earlier arguments apply. On a path the refined sufficient condition for the converse is $`g>6T+1`$. With zero initialized sites it is $`n>2T+1`$.
