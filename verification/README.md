# Verify the parity circuit

From the repository root, run the verifier with Python 3.10 or later and NumPy installed.

```sh
python verification/verify_circuit.py
```

The default run checks every placement of zero through five initialized ancillas among one through five data qubits, plus two seven-ancilla examples. The expected result is 18,176 fine-grained branches across 919 layouts.

The program represents a logical input basis by the columns of an embedding matrix and applies the physical Clifford gates to all columns at once. For each layout, it enumerates the meter projection and the probe readout, extracts the data Kraus matrix for that branch, and checks the sign and magnitude predicted by the [construction](../science/construction.md#instrument-identity). The zero-ancilla case projects the endpoint between the two CNOT ladders. Equality of the full Kraus matrices tests coherence and implies equality of the corresponding action when an arbitrary reference is present.

The calculation uses floating-point arithmetic to compare the matrices at small sizes. The [circuit identity](../science/construction.md) establishes exactness for every size. The [causal and rank argument](../science/converse.md) establishes the lower bound.
