# Learning the parity-depth result

Start with one question. How quickly can local gates measure the parity of a line of unknown qubits while keeping the state inside the observed parity sector? The circuit uses the spacing of initialized ancillas. The converse explains why adaptive readout alone cannot remove the cost of a long gap.

The common educational anchor is Daniel Gottesman's [*An Introduction to Quantum Error Correction and Fault-Tolerant Quantum Computation*](https://arxiv.org/abs/0904.2557v1). Read §§2.3 and 4.4 for projective parity readout, controlled-Pauli kickback, and cat-state measurements. The [Gottesman bridge](GOTTESMAN_BRIDGE.md) connects these to sparse placement and the folded-row comparison. The [Watrous bridge](WATROUS_BRIDGE.md) supplies the channel and Choi-operator background for the converse.

| Start here | Scientific path |
| --- | --- |
| [M01–M12](MILESTONES.md#m01-path-slots-and-live-data) | Build the parity instrument from tensor factors, measurement records, local operations, and reference-assisted error. |
| [M13–M21](MILESTONES.md#m13-the-circuit-without-helpers) | Implement the instrument with and without clean ancillas, then account for layout, gate routing, and classical control. |
| [M22–M28](MILESTONES.md#m22-forward-propagation-on-a-fixed-record) | Follow the rank and propagation arguments, the half-diamond witness, and the exact result with general one-site instruments. |
| [M29–M30](MILESTONES.md#m29-verification-and-scope-of-the-comparison) | Connect the code checks and prior work to the full result and its assumptions. |

For direct reading, see the [model](../science/model.md), [circuit](../science/construction.md), [converse](../science/converse.md), and [resource interpretation](../science/consequences.md). The [numerical verification](../verification/README.md) checks the fine-grained instrument on finite layouts.
