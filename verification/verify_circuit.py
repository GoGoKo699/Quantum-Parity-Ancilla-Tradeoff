"""Check the routed parity circuit by enumerating its Kraus matrices."""

from itertools import combinations

import numpy as np


ABSOLUTE_TOLERANCE = 1e-14


def check_layout(data_count: int, clean_sites: tuple[int, ...]) -> int:
    """Return the number of fine outcomes checked on one initialized layout."""
    size = data_count + len(clean_sites)
    data_sites = sorted(set(range(size)) - set(clean_sites))
    basis = np.arange(1 << size)
    input_basis = np.arange(1 << data_count)
    encoded = sum(((input_basis >> j) & 1) << site for j, site in enumerate(data_sites))

    # Each column holds the full-register output for one computational input.
    amplitudes = np.zeros((len(basis), len(input_basis)))
    amplitudes[encoded, input_basis] = 1

    def swap(matrix, left, right):
        differing_bits = ((basis >> left) ^ (basis >> right)) & 1
        return matrix[basis ^ (differing_bits * ((1 << left) | (1 << right)))]

    def cnot(matrix, control, target):
        return matrix[basis ^ (((basis >> control) & 1) << target)]

    def cz(matrix, control, target):
        sign = 1 - 2 * (((basis >> control) & (basis >> target)) & 1)
        return matrix * sign[:, None]

    def hadamard(matrix, site):
        low = basis & ~(1 << site)
        high = low | (1 << site)
        sign = 1 - 2 * ((basis >> site) & 1)
        return (matrix[low] + sign[:, None] * matrix[high]) / np.sqrt(2)

    def route_cnot(matrix, control, target):
        step = 1 if target > control else -1
        swaps = [(site, site + step) for site in range(control, target - step, step)]
        for left, right in swaps:
            matrix = swap(matrix, left, right)
        matrix = cnot(matrix, target - step, target)
        for left, right in reversed(swaps):
            matrix = swap(matrix, left, right)
        return matrix

    def basis_bits(report, sites):
        return sum(((report >> j) & 1) << site for j, site in enumerate(sites))

    def assert_parity_branch(actual, parity, coefficient=1):
        diagonal = [value.bit_count() % 2 == parity for value in range(len(input_basis))]
        np.testing.assert_allclose(
            actual, coefficient * np.diag(diagonal), rtol=0, atol=ABSOLUTE_TOLERANCE
        )

    if not clean_sites:
        for site in reversed(data_sites[1:]):
            amplitudes = cnot(amplitudes, site, site - 1)
        for parity in (0, 1):
            branch = amplitudes * ((basis & 1) == parity)[:, None]
            for site in data_sites[1:]:
                branch = cnot(branch, site, site - 1)
            assert_parity_branch(branch, parity)
        return 2

    probes = clean_sites[::2]
    meters = clean_sites[1 : 2 * len(probes) - 1 : 2]
    blocks = [[] for _ in probes]
    for site in data_sites:
        owner = min(range(len(probes)), key=lambda j: abs(probes[j] - site))
        blocks[owner].append(site)

    for probe in probes:
        amplitudes = hadamard(amplitudes, probe)
    for j, meter in enumerate(meters):
        amplitudes = route_cnot(amplitudes, probes[j], meter)
    for j, meter in enumerate(meters):
        amplitudes = route_cnot(amplitudes, probes[j + 1], meter)

    meter_mask = sum(1 << site for site in meters)
    branch_count = 0
    for meter_report in range(1 << len(meters)):
        offsets = [0]
        for j in range(len(meters)):
            offsets.append(offsets[-1] ^ ((meter_report >> j) & 1))

        meter_bits = basis_bits(meter_report, meters)
        branch = amplitudes * ((basis & meter_mask) == meter_bits)[:, None]
        for probe, block in zip(probes, blocks):
            for step, endpoint in ((-1, min([probe, *block])), (1, max([probe, *block]))):
                swaps = [(site, site + step) for site in range(probe, endpoint, step)]
                for left, right in swaps:
                    if right in block:
                        branch = cz(branch, left, right)
                    branch = swap(branch, left, right)
                for left, right in reversed(swaps):
                    branch = swap(branch, left, right)
        for probe in probes:
            branch = hadamard(branch, probe)

        # These data-only corrections commute with probe readout.
        for offset, block in zip(offsets, blocks):
            if offset:
                for site in block:
                    branch = branch * (1 - 2 * ((basis >> site) & 1))[:, None]

        for probe_report in range(1 << len(probes)):
            output_rows = encoded | meter_bits | basis_bits(probe_report, probes)
            parity = probe_report.bit_count() % 2
            phase = sum(((probe_report >> j) & 1) * offset for j, offset in enumerate(offsets))
            coefficient = (-1) ** phase / (1 << len(meters))
            assert_parity_branch(branch[output_rows], parity, coefficient)
            branch_count += 1
    return branch_count


def main() -> None:
    layout_count = branch_count = 0
    for data_count in range(1, 6):
        for clean_count in range(6):
            for clean_sites in combinations(range(data_count + clean_count), clean_count):
                branch_count += check_layout(data_count, clean_sites)
                layout_count += 1

    seven_ancilla_layouts = ((0, 1, 2, 3, 4, 5, 6), (0, 1, 2, 3, 5, 7, 9))
    for clean_sites in seven_ancilla_layouts:
        branch_count += check_layout(3, clean_sites)
        layout_count += 1
    print(f"Verified {branch_count:,} fine-grained Kraus branches across {layout_count:,} layouts.")


if __name__ == "__main__":
    main()
