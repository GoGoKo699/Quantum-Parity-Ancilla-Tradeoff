# Related work

## Adaptive circuits and the dense limit

Friedman, Yin, Hong and Lucas bound the propagation speed of usable quantum information when an adaptive protocol measures a limited number of local regions. The bound applies with instantaneous classical communication. Their measurement-region resource is available directly in that model. In the present model the circuit may measure any data site, including sites far from initialized ancillas. The converse derives an effective restriction through the rank needed to return the Lüders quantum output. [Friedman et al., arXiv:2206.09929](https://arxiv.org/abs/2206.09929)

Bäumer and Woerner compile CNOT ladders, fanout and remote CNOT into constant-depth circuits on an alternating line of system and initialized qubits. A parity-computing ladder followed by readout and its inverse gives the dense-ancilla endpoint of the present task. Moflic and Paler obtain constant-depth Pauli exponentials with linear ancilla count and nearest-neighbor two-body Pauli interactions. The sparse construction here uses established ingredients: a cat prepared from local parity checks, phase kickback from cat probes, and reversible swaps. The contribution is their explicit use for every placement, together with the matching placement-dependent converse. [Bäumer and Woerner, Section II](https://arxiv.org/abs/2408.03064) · [Moflic and Paler](https://doi.org/10.1038/s41534-026-01226-x)

## Parity at a distance

Cao and Lin use the same Lüders requirement to benchmark a measurement on two distant data endpoints, with intermediate qubits available for routing and protected readout. Their analysis charges depth for reliability under independently flipped report bits. Its perfect-report circuit uses a shared Bell pair. The present problem is the joint parity of data distributed throughout the device. The unknown data states between probes are restored after routing and contribute to the returned projected state. The lower bound remains at perfect report reliability. [Cao and Lin, arXiv:2611.20069, Supplement S1](https://arxiv.org/abs/2611.20069)

## Stabilizer extraction and cut capacity

Delfosse, Beverland and Tremblay prove cut-based depth lower bounds for Clifford circuits measuring commuting Pauli operators. Chu derives an intrinsic stabilizer-group cut cost and an exact adaptive lower bound using the Schmidt rank of each vectorized syndrome projector across the cut. For a single full-support Pauli on a path, each nontrivial data cut has one crossing check. Such a cut can require a gate without registering a long interval that has no initialized ancilla. Here the rank resource is the full input-to-output matrix rank of a trajectory, and the spatial resource is the coverage of its measurement cones. [Delfosse, Beverland and Tremblay, Theorem 1](https://arxiv.org/abs/2109.14599) · [Chu, Theorem 3.5](https://arxiv.org/abs/2609.39705)

[Quantum Local Syndrome Compression](https://github.com/GoGoKo699/Quantum-Local-Syndrome-Compression) uses local stabilizer products and routed meters to recover a toric code syndrome under sparse faults. The fixed circuit analysis there counts terminal pointers and relies on the sparse-error input model. The present purity and rank argument applies to fully arbitrary quantum inputs and adaptive reset. [Pinned circuit analysis](https://github.com/GoGoKo699/Quantum-Local-Syndrome-Compression/blob/a16366fbd11ae717fd009392eee122caf5848f1c/science/circuits.md)

## Terminal logical readout after the fold

[Quantum-Logical-Y-Readout](https://github.com/GoGoKo699/Quantum-Logical-Y-Readout) uses staggered Bell measurements to obtain cross-row syndrome information from an encoded patch after the ordinary transpose fold. The circuit consumes the patch and reports a classical logical sign. The [Bell-block comparison](../science/coherent-row-depth.md#relation-to-terminal-logical-y-readout) shows that even if the measured qubits were returned and the extra Bell outcome discarded, the measurement would still disturb states inside a parity sector.

## Measurement and distance

Watrous supplies the language of completely positive maps, Choi operators, and channel discrimination. The Choi test in the converse uses those standard representations to check both preservation of the selected quantum sector and the classical parity label. [Watrous, Chapters 2–3](https://cs.uwaterloo.ca/~watrous/TQI/)

See the [bibliography](references.bib) for citation details.
