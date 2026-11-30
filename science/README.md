# Scientific account

A classical parity bit is easy to obtain by measuring every data qubit individually. In a quantum computation, the same operation generally destroys information needed after the measurement. The task here is an instrument on arbitrary data: it reports the joint parity and preserves everything inside the selected parity subspace.

1. [Model and theorem](model.md) specifies the instrument, device, depth and accuracy.
2. [Construction](construction.md) compiles the exact instrument into a nearest-neighbor adaptive circuit on any given placement.
3. [Converse](converse.md) proves a layout-specific causal lower bound for exact circuits and a constant-error lower bound for projective readout and reset.
4. [Consequences](consequences.md) derives the optimized placement law, the shallow error benchmark and a necessary coverage condition for simultaneous checks.

5. [Coherent parity on a folded row](coherent-row-depth.md) gives the exact ancilla-free depth for an odd row and contrasts it with terminal encoded readout.

[Related work](../references/RELATED_WORK.md) explains how the result relates to dense-ancilla dynamic circuits, remote parity and stabilizer extraction. [Verification](../verification/README.md) gives the finite circuit check.
