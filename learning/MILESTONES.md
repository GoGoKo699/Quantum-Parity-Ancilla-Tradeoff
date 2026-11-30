# Project understanding map

The route has **12 background and preliminaries milestones** and **18 narrative and innovation milestones**. The first phase connects parity, instruments, and local gates to the physical depth question. The second follows the routed circuit, the two parts of the converse, and their common layout law. The [Gottesman bridge](GOTTESMAN_BRIDGE.md) gives the shared measurement foundations. The [Watrous bridge](WATROUS_BRIDGE.md) supplies the channel-theoretic background.

| Range | Understanding built |
| --- | --- |
| [M01](#m01-path-slots-and-live-data)–[M05](#m05-classical-labels-and-adaptive-paths) | Live data, parity projectors, and adaptive instruments |
| [M06](#m06-reference-systems-and-choi-operators)–[M12](#m12-the-complete-operational-question) | Reference-assisted witnesses, local operations, and the hardware contract |
| [M13](#m13-the-circuit-without-helpers)–[M21](#m21-a-layout-that-reaches-the-width-and-depth-law) | The circuit, its exact output, and its fixed-layout and adjustable-layout costs |
| [M22](#m22-forward-propagation-on-a-fixed-record)–[M28](#m28-the-half-error-benchmark) | The rank and propagation constraints, the low-error bound, and the exact extension |
| [M29](#m29-verification-and-scope-of-the-comparison)–[M30](#m30-the-complete-fixed-layout-result) | Evidence, attribution, and the full scientific conclusion |

## Phase I · Background and preliminaries

### M01 Path slots and live data

**Central question.** What is physically present before the circuit starts?

**Understanding target.** Identify the one-qubit sites on an open path, the arbitrary input on the data sites, and the product initialization on the helper sites.

**Prerequisites.** This is the opening milestone.

**Conceptual connection.** External reference correlations live with the data. Only the specified initialized sites can be used as clean workspace at the start.

**Source pointers.** [Model and claims](../science/model.md) · [Watrous §§ 2.1.1–2.1.3](WATROUS_BRIDGE.md#targeted-reading)

### M02 Pauli parity and its eigenspaces

**Central question.** Why does one bit describe a property of a large register?

**Understanding target.** Relate the eigenvalue of the product of local Pauli operators to a parity bit and construct the two orthogonal projectors.

**Prerequisites.** [M01](#m01-path-slots-and-live-data).

**Conceptual connection.** For computational-basis states the product of local Z signs equals the XOR of all local bits. Each sector has half of the data dimension.

**Source pointers.** [Model and claims](../science/model.md) · [Watrous §§ 1.1.1–1.1.2](WATROUS_BRIDGE.md#targeted-reading)

### M03 Effects and conditioned data

**Central question.** What must a nondestructive parity measurement return?

**Understanding target.** Distinguish the probability of an outcome from the full unnormalized quantum state returned at that outcome.

**Prerequisites.** [M02](#m02-pauli-parity-and-its-eigenspaces).

**Conceptual connection.** On an even-parity superposition of 00 and 11 the projective instrument retains their coherence. Reading both bits and forgetting the individual outcomes erases it.

**Source pointers.** [Model and claims](../science/model.md) · [Watrous §§ 2.3.1–2.3.2](WATROUS_BRIDGE.md#targeted-reading)

### M04 Kraus operators and branch effects

**Central question.** How does one refined measurement record describe both its probability and its data update?

**Understanding target.** Interpret a branch operator, its positive effect, and the composition of two successive operators on the same record.

**Prerequisites.** [M03](#m03-effects-and-conditioned-data).

**Conceptual connection.** The effect determines the record probability. The branch operator also carries the output information used by the circuit and the lower bound.

**Source pointers.** [Model and claims](../science/model.md) · [Watrous §§ 2.2.2 and 2.3.2](WATROUS_BRIDGE.md#targeted-reading)

### M05 Classical labels and adaptive paths

**Central question.** How can one reported parity outcome collect many different fine records?

**Understanding target.** Follow a fixed record through conditional gates and form an outcome map by summing the corresponding completely positive maps.

**Prerequisites.** [M04](#m04-kraus-operators-and-branch-effects).

**Conceptual connection.** Branches are added as operations after the measurement record is discarded. Adding their amplitudes would describe a different experiment.

**Source pointers.** [Model and claims](../science/model.md) · [Watrous §§ 2.2.1–2.2.2 and 2.3.2](WATROUS_BRIDGE.md#targeted-reading)

### M06 Reference systems and Choi operators

**Central question.** How can a single reference-assisted input test a complete instrument?

**Understanding target.** Express a branch's normalized-input Choi contribution through vectorization and identify the input-dimension normalization.

**Prerequisites.** [M01](#m01-path-slots-and-live-data), [M04](#m04-kraus-operators-and-branch-effects), [M05](#m05-classical-labels-and-adaptive-paths).

**Conceptual connection.** The reference half of a maximally entangled state can detect lost coherence between basis states that share the same parity.

**Source pointers.** [Depth converse](../science/converse.md) · [Watrous §§ 2.1.3 and 2.2.2](WATROUS_BRIDGE.md#targeted-reading)

### M07 Two uses of rank

**Central question.** How can a rank-one Choi operator describe a high-rank parity projection?

**Understanding target.** Distinguish the matrix rank of a branch operator from the rank of its outer product as a Choi contribution.

**Prerequisites.** [M02](#m02-pauli-parity-and-its-eigenspaces), [M06](#m06-reference-systems-and-choi-operators).

**Conceptual connection.** The ideal Choi block is a pure ray, while the operator representing it preserves half of the original Hilbert space.

**Source pointers.** [Depth converse](../science/converse.md) · [Watrous §§ 1.1.1–1.1.3 and 2.2.2](WATROUS_BRIDGE.md#targeted-reading)

### M08 Half-diamond error and witnesses

**Central question.** What does a visible error of one half mean for the full channel?

**Understanding target.** Use a reference-assisted input and a single output effect to lower-bound half the diamond norm between instruments.

**Prerequisites.** [M06](#m06-reference-systems-and-choi-operators).

**Conceptual connection.** A bounded difference of measurement probabilities certifies a channel error even if the corresponding input and witness are difficult to realize in a lab.

**Source pointers.** [Depth converse](../science/converse.md) · [Watrous §§ 3.1.1 and 3.3.1–3.3.3](WATROUS_BRIDGE.md#targeted-reading)

### M09 Propagation in circuit layers

**Central question.** How far can a nearest-neighbor gate move quantum dependence?

**Understanding target.** Track one site forward and backward through a sequence of disjoint layers on the path.

**Prerequisites.** [M01](#m01-path-slots-and-live-data).

**Conceptual connection.** Classical control can select distant gates. Fixing the record for a branch leaves a circuit in which each two-site gate crosses just one edge.

**Source pointers.** [Model and claims](../science/model.md) · [Watrous §§ 2.2.1–2.2.2](WATROUS_BRIDGE.md#targeted-reading)

### M10 Local gates and readout bases

**Central question.** Which elementary operations implement parity accumulation and phase control?

**Understanding target.** Follow controlled NOT, controlled Z, SWAP, and Hadamard on their relevant basis states, and relate Hadamard followed by Z readout to X readout.

**Prerequisites.** [M02](#m02-pauli-parity-and-its-eigenspaces), [M09](#m09-propagation-in-circuit-layers).

**Conceptual connection.** SWAPs can move a control temporarily and then restore intervening unknown data. Applying a controlled phase during the route gives a coherent action on that data.

**Source pointers.** [Circuit and proof](../science/construction.md) · [Watrous §§ 2.2.1 and 2.3.2](WATROUS_BRIDGE.md#targeted-reading)

### M11 A cat state as a distributed control

**Central question.** What makes a superposition of a bit string and its complement useful?

**Understanding target.** Trace how controlled local Paulis act on the two components of a cat state, and how X readouts interfere with a sign determined by the XOR.

**Prerequisites.** [M02](#m02-pauli-parity-and-its-eigenspaces), [M10](#m10-local-gates-and-readout-bases).

**Conceptual connection.** A test of adjacent probe parities determines their relative computational-basis bits while retaining the joint coherence between complement strings.

**Source pointers.** [Circuit and proof](../science/construction.md) · [Watrous §§ 1.1.2 and 2.3.2](WATROUS_BRIDGE.md#targeted-reading)

### M12 The complete operational question

**Central question.** Which resources and guarantees belong in the same theorem?

**Understanding target.** State the parity instrument, preserved data, fixed initialized sites, admissible local operations, and separate quantum-depth and classical-processing costs.

**Prerequisites.** [M03](#m03-effects-and-conditioned-data), [M05](#m05-classical-labels-and-adaptive-paths), [M08](#m08-half-diamond-error-and-witnesses), [M09](#m09-propagation-in-circuit-layers), [M11](#m11-a-cat-state-as-a-distributed-control).

**Conceptual connection.** The complete model asks how placement changes depth when every data site must be returned and all reports are accepted.

**Source pointers.** [Model and claims](../science/model.md) · [Watrous §§ 2.2–2.3 and 3.3](WATROUS_BRIDGE.md#targeted-reading)

## Phase II · Narrative and innovation

### M13 The circuit without helpers

**Central question.** How can an unknown data qubit temporarily hold the result without sacrificing its other information?

**Understanding target.** Compute the chain parity onto a data endpoint with a CNOT ladder, measure that site, and reverse the ladder.

**Prerequisites.** [M03](#m03-effects-and-conditioned-data), [M10](#m10-local-gates-and-readout-bases), [M12](#m12-the-complete-operational-question).

**Conceptual connection.** The reversal conjugates the single-site projectors to the full parity projectors and restores the remaining data coordinates.

**Source pointers.** [Circuit and proof](../science/construction.md) · [Watrous §§ 2.3.2](WATROUS_BRIDGE.md#targeted-reading)

### M14 Alternating probes and meters

**Central question.** How does a fixed set of initialized sites supply distributed controls?

**Understanding target.** Assign alternate sites in the ordered list of initialized positions as probes, and use the initialized site between consecutive probes as a meter.

**Prerequisites.** [M01](#m01-path-slots-and-live-data), [M11](#m11-a-cat-state-as-a-distributed-control), [M12](#m12-the-complete-operational-question).

**Conceptual connection.** The longest data-only gap bounds separations of successive initialized sites, including for irregular or clustered layouts.

**Source pointers.** [Circuit and proof](../science/construction.md) · [Watrous §§ 2.1.1–2.1.2](WATROUS_BRIDGE.md#targeted-reading)

### M15 Routed checks on the probes

**Central question.** How can a meter collect two distant control bits without retaining the contents of the route?

**Understanding target.** Follow SWAPs, one adjacent controlled NOT, and reversed SWAPs to see that only the selected probe and meter participate in the net gate.

**Prerequisites.** [M10](#m10-local-gates-and-readout-bases), [M14](#m14-alternating-probes-and-meters).

**Conceptual connection.** All left-endpoint routes can run in parallel, followed by all right-endpoint routes. A measurement on each meter then checks relative probe parity.

**Source pointers.** [Circuit and proof](../science/construction.md) · [Watrous §§ 2.2.1 and 2.3.2](WATROUS_BRIDGE.md#targeted-reading)

### M16 The two strings compatible with the meter bits

**Central question.** What state remains after every edge meter reports its outcome?

**Understanding target.** Recover the representative probe string by prefix XOR and identify the corresponding complement and their equal amplitudes.

**Prerequisites.** [M11](#m11-a-cat-state-as-a-distributed-control), [M15](#m15-routed-checks-on-the-probes).

**Conceptual connection.** The connected probe chain has one remaining binary degree of freedom. That degree of freedom becomes the coherent global control.

**Source pointers.** [Circuit and proof](../science/construction.md) · [Watrous §§ 2.3.2](WATROUS_BRIDGE.md#targeted-reading)

### M17 Parallel controlled parity on data blocks

**Central question.** How does one cat probe act on all its assigned data?

**Understanding target.** Use a forward control sweep with local controlled Z gates and restore the physical assignment with the reversing SWAPs.

**Prerequisites.** [M10](#m10-local-gates-and-readout-bases), [M14](#m14-alternating-probes-and-meters), [M16](#m16-the-two-strings-compatible-with-the-meter-bits).

**Conceptual connection.** Contiguous blocks around probes keep sweeps disjoint. The two cat components consequently apply operations whose ratio is the full parity Pauli.

**Source pointers.** [Circuit and proof](../science/construction.md) · [Watrous §§ 2.2.1](WATROUS_BRIDGE.md#targeted-reading)

### M18 Interference and the data correction

**Central question.** How do individual probe outcomes become one parity bit?

**Understanding target.** Combine X-readout signs, identify the report-dependent product of block Paulis, and use prefix bits to compute its local correction.

**Prerequisites.** [M11](#m11-a-cat-state-as-a-distributed-control), [M16](#m16-the-two-strings-compatible-with-the-meter-bits), [M17](#m17-parallel-controlled-parity-on-data-blocks).

**Conceptual connection.** The XOR of probe readouts selects the sign between identity and the full Pauli. The meter record determines the reversible block byproduct.

**Source pointers.** [Circuit and proof](../science/construction.md) · [Watrous §§ 2.3.2](WATROUS_BRIDGE.md#targeted-reading)

### M19 Exactness on every refined record

**Central question.** What operator remains after applying the correction?

**Understanding target.** Show that the corrected branch is a scalar times the ideal parity projector and use the sum of squared scalars to recover the ideal reported map.

**Prerequisites.** [M04](#m04-kraus-operators-and-branch-effects), [M05](#m05-classical-labels-and-adaptive-paths), [M18](#m18-interference-and-the-data-correction).

**Conceptual connection.** Since the equality is on the full branch operator, it applies to arbitrary input superpositions and reference correlations.

**Source pointers.** [Circuit and proof](../science/construction.md) · [Watrous §§ 2.2.2 and 2.3.2](WATROUS_BRIDGE.md#targeted-reading)

### M20 The depth of the fixed-layout schedule

**Central question.** Where does the longest gap enter the circuit cost?

**Understanding target.** Bound path lengths, block spans, count of parallel measurement rounds, and the cost of delivering classical corrections.

**Prerequisites.** [M14](#m14-alternating-probes-and-meters), [M15](#m15-routed-checks-on-the-probes), [M17](#m17-parallel-controlled-parity-on-data-blocks), [M19](#m19-exactness-on-every-refined-record).

**Conceptual connection.** Nearest-neighbor routing is charged in the quantum depth. The final classical prefixes and parity have a separate depth that depends on the classical network.

**Source pointers.** [Circuit and proof](../science/construction.md) · [Resource interpretation](../science/consequences.md) · [Watrous §§ 2.2.1](WATROUS_BRIDGE.md#targeted-reading)

### M21 A layout that reaches the width and depth law

**Central question.** How should initialized sites be spaced when their locations are a design choice?

**Understanding target.** Split data across the gaps before, between, and after initialized sites to attain the smallest possible maximum gap.

**Prerequisites.** [M12](#m12-the-complete-operational-question), [M20](#m20-the-depth-of-the-fixed-layout-schedule).

**Conceptual connection.** The gap sum is the number of data sites. Nearly equal gap lengths yield the best depth order for the stated number of initialized sites.

**Source pointers.** [Resource interpretation](../science/consequences.md) · [Watrous §§ 1.2.2](WATROUS_BRIDGE.md#targeted-reading)

### M22 Forward propagation on a fixed record

**Central question.** Which sites can differ from untouched maximally mixed input along one branch?

**Understanding target.** Start with maximally mixed data and track where clean initialization and rank-one outcomes can restrict physical degrees of freedom.

**Prerequisites.** [M05](#m05-classical-labels-and-adaptive-paths), [M07](#m07-two-uses-of-rank), [M09](#m09-propagation-in-circuit-layers).

**Conceptual connection.** For unitary and rank-one operations, the conditional operator has an identity factor outside the tracked forward region. Beginning a new forward region on a previously untouched site has a cost in surviving rank.

**Source pointers.** [Depth converse](../science/converse.md) · [Watrous §§ 2.1.2 and 2.2.2](WATROUS_BRIDGE.md#targeted-reading)

### M23 The rank cost of distant measurements

**Central question.** Why can many rank-one data measurements defeat the goal of preserving the data?

**Understanding target.** Derive the factor of two in rank reduction when a fresh rank-one operator meets an unrestricted qubit, and use rank monotonicity on a fixed branch.

**Prerequisites.** [M04](#m04-kraus-operators-and-branch-effects), [M07](#m07-two-uses-of-rank), [M22](#m22-forward-propagation-on-a-fixed-record).

**Conceptual connection.** Two rank halvings leave a branch whose rank is at most half that of the ideal outcome-sector projector.

**Source pointers.** [Depth converse](../science/converse.md) · [Watrous §§ 1.1.1–1.1.3 and 2.2.2](WATROUS_BRIDGE.md#targeted-reading)

### M24 Backward propagation of branch effects

**Central question.** Which input sites can affect a record's probability?

**Understanding target.** Propagate its effect back from the identity and collect the backward cones of rank-one outcomes and final helper disposal.

**Prerequisites.** [M04](#m04-kraus-operators-and-branch-effects), [M09](#m09-propagation-in-circuit-layers), [M22](#m22-forward-propagation-on-a-fixed-record).

**Conceptual connection.** A measured site inside a forward cone can depend only on a bounded-radius region near the origin of that cone, after running the influence back to input time.

**Source pointers.** [Depth converse](../science/converse.md) · [Watrous §§ 2.2.2 and 2.3.2](WATROUS_BRIDGE.md#targeted-reading)

### M25 The uncovered site in the longest run

**Central question.** Why does clustering initialized sites leave a lower bound even if there are many of them?

**Understanding target.** Count the coverage entering a data-only run from its two ends and the coverage available from one new measurement origin.

**Prerequisites.** [M09](#m09-propagation-in-circuit-layers), [M23](#m23-the-rank-cost-of-distant-measurements), [M24](#m24-backward-propagation-of-branch-effects).

**Conceptual connection.** The converse first bounds coverage by graph-distance balls. On a path, a run longer than eight times the entangling-layer depth plus one exceeds that coverage, so the effect on a branch with at most one extra rank-halving event misses a live parity factor.

**Source pointers.** [Depth converse](../science/converse.md) · [Watrous §§ 1.1.2](WATROUS_BRIDGE.md#targeted-reading)

### M26 One witness for every adaptive branch

**Central question.** How do lost rank and an untouched data site lead to the same instrument error?

**Understanding target.** Use the labeled ideal Choi support as a single test, bounding the overlap of high-rank-loss branches by their surviving rank and other branches by their parity-sector weight.

**Prerequisites.** [M06](#m06-reference-systems-and-choi-operators), [M08](#m08-half-diamond-error-and-witnesses), [M23](#m23-the-rank-cost-of-distant-measurements), [M25](#m25-the-uncovered-site-in-the-longest-run).

**Conceptual connection.** The witness accepts the ideal output with certainty and each normalized physical branch with probability at most one half. Averaging cannot improve that probability.

**Source pointers.** [Depth converse](../science/converse.md) · [Watrous §§ 1.1.3 and 3.3.1–3.3.3](WATROUS_BRIDGE.md#targeted-reading)

### M27 Exactness with general one-site instruments

**Central question.** What survives when a single-site measurement has invertible Kraus matrices?

**Understanding target.** Use full tensor factors of support subspaces in place of identity density factors, and identify the rank-one Choi condition imposed by exactness.

**Prerequisites.** [M07](#m07-two-uses-of-rank), [M22](#m22-forward-propagation-on-a-fixed-record), [M24](#m24-backward-propagation-of-branch-effects), [M25](#m25-the-uncovered-site-in-the-longest-run).

**Conceptual connection.** Invertible one-site maps may change conditional weights outside the tracked region. Support propagation still excludes an exact projector on an uncovered parity site.

**Source pointers.** [Depth converse](../science/converse.md) · [Watrous §§ 2.2.2 and 2.3.2](WATROUS_BRIDGE.md#targeted-reading)

### M28 The half-error benchmark

**Central question.** What can a shallow circuit achieve even when it cannot produce a reliable parity report?

**Understanding target.** Analyze random application of the full Pauli followed by an independent fair classical bit, and compute the instrument error from orthogonal parity sectors.

**Prerequisites.** [M03](#m03-effects-and-conditioned-data), [M08](#m08-half-diamond-error-and-witnesses), [M26](#m26-one-witness-for-every-adaptive-branch).

**Conceptual connection.** The quantum output is correctly dephased across the two sectors. The missing association between the output bit and the retained sector accounts for exactly one half of error.

**Source pointers.** [Depth converse](../science/converse.md) · [Resource interpretation](../science/consequences.md) · [Watrous §§ 2.3.2 and 3.1.1](WATROUS_BRIDGE.md#targeted-reading)

### M29 Verification and scope of the comparison

**Central question.** What do the finite checks and neighboring results establish?

**Understanding target.** Interpret equality of refined branch matrices as a check of the compiled circuit on the tested layouts, and locate the analytical statements responsible for the scaling.

**Prerequisites.** [M19](#m19-exactness-on-every-refined-record), [M20](#m20-the-depth-of-the-fixed-layout-schedule), [M26](#m26-one-witness-for-every-adaptive-branch), [M27](#m27-exactness-with-general-one-site-instruments).

**Conceptual connection.** The dense-ancilla endpoint and parity readout between two retained endpoints each share ingredients with the circuit. The fixed-layout question preserves the unknown data throughout the measured run.

**Source pointers.** [Resource interpretation](../science/consequences.md) · [Numerical check](../verification/README.md)

### M30 The complete fixed-layout result

**Central question.** How do the control circuit and the converse identify initialized-site spacing as the resource?

**Understanding target.** Synthesize the exact fixed-layout depth and optimized-placement laws, identify the separate low-error assumptions, and state the scope of the classical-depth accounting.

**Prerequisites.** [M12](#m12-the-complete-operational-question), [M21](#m21-a-layout-that-reaches-the-width-and-depth-law), [M26](#m26-one-witness-for-every-adaptive-branch), [M27](#m27-exactness-with-general-one-site-instruments), [M28](#m28-the-half-error-benchmark), [M29](#m29-verification-and-scope-of-the-comparison).

**Conceptual connection.** The constructive circuit routes bounded-length interactions. For a single odd row with no initialized sites, use the first and last rank-one events to obtain the exact two-qubit-layer count. Explain why the destructive folded-patch decision has a different input and output. [Exact row depth](../science/coherent-row-depth.md) · [Gottesman §4.4](GOTTESMAN_BRIDGE.md)

**Source pointers.** [Model and claims](../science/model.md) · [Circuit and proof](../science/construction.md) · [Depth converse](../science/converse.md) · [Resource interpretation](../science/consequences.md) · [Watrous §§ 2.2–2.3 and 3.3](WATROUS_BRIDGE.md#targeted-reading)
