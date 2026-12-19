"""H002. Exact partial traces and Pauli XZZ expectations for graph states."""
import json
import sys
from itertools import combinations

N = 10
CASES = {"one_ring": 10, "two_rings": 5}


def cycle_edges(width):
    """Partition ten zero-based sites into cycles of the given width."""
    if width < 3 or N % width:
        raise ValueError("Cycle length must divide ten and be at least three")
    for i in range(N):
        yield i, i - i % width + (i + 1) % width


def amplitudes(edges):
    """Signs of the real amplitudes, omitting a common factor 1/sqrt(2**N)."""
    masks = [(1 << i) | (1 << j) for i, j in edges]
    return [(-1) ** sum((bits & mask) == mask for mask in masks)
            for bits in range(1 << N)]


def pair_matrix(state, i, j):
    """Return 2**N times the reduced matrix in order 00, 01, 10, 11."""
    first, second = 1 << i, 1 << j
    both = first | second
    matrix = [[0] * 4 for _ in range(4)]
    for env in range(len(state)):
        if env & both:
            continue
        block = [state[env | mask] for mask in (0, second, first, both)]
        for row, a in enumerate(block):
            for col, b in enumerate(block):
                matrix[row][col] += a * b
    return matrix


def xzz_sum(state, x, z1, z2):
    """Return 2**N times the expectation. X flips a bit, Z contributes a sign."""
    flip = 1 << x
    total = 0
    for bits, amplitude in enumerate(state):
        sign = -1 if ((bits >> z1) ^ (bits >> z2)) & 1 else 1
        total += amplitude * state[bits ^ flip] * sign
    return total


def analyze(width):
    state = amplitudes(cycle_edges(width))
    mixed = [[len(state) // 4 if i == j else 0 for j in range(4)] for i in range(4)]
    pairs = [pair_matrix(state, i, j) for i, j in combinations(range(N), 2)]
    triples = {}
    for x in range(N):
        others = [v for v in range(N) if v != x]
        for a, b in combinations(others, 2):
            triples[x + 1, a + 1, b + 1] = xzz_sum(state, x, a, b)
    return {
        "pairs_checked": len(pairs),
        "maximally_mixed_pairs": pairs.count(mixed),
        "triples_checked": len(triples),
        "even_probability_X1_Z2_Z10": (len(state) + triples[1, 2, 10]) / (2 * len(state)),
        "deterministic_even_XZZ": [list(k) for k, v in triples.items() if v == len(state)],
        "other_nonzero_XZZ": [list(k) for k, v in triples.items() if v not in (0, len(state))],
    }


def write_report(stream):
    json.dump({name: analyze(width) for name, width in CASES.items()}, stream, indent=2)
    stream.write("\n")


if __name__ == "__main__":
    write_report(sys.stdout)
