# From Pauli kickback to a live-row instrument

Daniel Gottesman's *An Introduction to Quantum Error Correction and Fault-Tolerant Quantum Computation*, [arXiv:0904.2557v1](https://arxiv.org/abs/0904.2557v1), provides the common educational anchor. Read §2.3 for parity readout without resolving the individual components, §3.4 for logical operators modulo stabilizers, and §4.4 for controlled-Pauli kickback and distributed cat measurements.

In §2.3, follow the two-qubit $`ZZ`$ measurement branch. The same ancilla outcome can arise from different data strings in one parity sector. Derive the projector that leaves their superposition coherent. Then use §4.4 to split the controlled observable among several probes. In the [sparse construction](../science/construction.md), each probe controls a whole block. The probe sweeps and their inverses return all displaced wires to their original sites.

The [exact live-row result](../science/coherent-row-depth.md) uses a CNOT computation, one parity projection, and its inverse. Compare it to the [staggered logical readout](https://github.com/GoGoKo699/Quantum-Logical-Y-Readout/blob/main/science/staggered-row-readout.md), where Bell measurements consume the encoded patch and yield cross-row classical constraints. Compare the two output specifications before transferring a depth bound.

Use the [30 milestones](MILESTONES.md) to work through the layout law and the [Watrous bridge](WATROUS_BRIDGE.md) for the Choi and distinguishability arguments.
