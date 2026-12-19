"""H002 follow-up. Direct amplitude check of all weight-three Pauli strings."""
import csv
import sys
from itertools import combinations, product

from .rings import CASES, N, amplitudes, cycle_edges


def expectation_sum(state, sites, axes):
    """Exact numerator for the real equal-magnitude sign vectors in H002.

    A Y flips its bit and multiplies by i times the Z sign. Odd Y counts
    have zero expectation on any real vector by antisymmetry.
    """
    ny = axes.count("Y")
    if ny % 2:
        return 0
    flip = sum(1 << q for q, axis in zip(sites, axes) if axis in "XY")
    phase = sum(1 << q for q, axis in zip(sites, axes) if axis in "YZ")
    total = 0
    for bits, sign in enumerate(state):
        term = sign * state[bits ^ flip]
        total += -term if (bits & phase).bit_count() % 2 else term
    return -total if ny == 2 else total


def scan(state):
    for sites in combinations(range(N), 3):
        for axes in product("XYZ", repeat=3):
            yield sites, "".join(axes), expectation_sum(state, sites, axes)


def write_report(stream):
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(["case", "site_a", "site_b", "site_c", "axes", "expectation"])
    for name, width in CASES.items():
        state = amplitudes(cycle_edges(width))
        for sites, axes, numerator in scan(state):
            if numerator:
                if abs(numerator) != len(state):
                    raise ValueError("Unexpected nonzero, nondeterministic expectation")
                writer.writerow([name, *(q + 1 for q in sites), axes, numerator // len(state)])


if __name__ == "__main__":
    write_report(sys.stdout)
