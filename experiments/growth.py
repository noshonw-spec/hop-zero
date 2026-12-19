"""H001. Infer finite-scale volume growth from neighbor queries alone."""
import csv
import sys
from math import log2, prod

CASES = {
    "ring": (65,),
    "square": (65, 65),
    "cube": (65, 65, 65),
    "thin": (65, 65, 5),
    "saturated": (5,),
}
RADII = (1, 2, 4, 8, 16, 32)


def periodic_grid(shape):
    """Return a neighbor oracle. Only the generator knows the axes."""
    if not shape or any(width < 3 for width in shape):
        raise ValueError("Each periodic axis needs at least three positions")
    strides = [prod(shape[:i]) for i in range(len(shape))]

    def neighbors(node):
        for stride, width in zip(strides, shape):
            coordinate = (node // stride) % width
            for step in (-1, 1):
                delta = (coordinate + step) % width - coordinate
                yield node + delta * stride

    return neighbors


def volumes(neighbors, start, radius):
    """Breadth-first search. Node labels need only equality and hashing."""
    if radius < 0:
        raise ValueError("Radius cannot be negative")
    seen = {start}
    frontier = {start}
    counts = [1]
    for _ in range(radius):
        frontier = {v for u in frontier for v in neighbors(u)} - seen
        seen.update(frontier)
        counts.append(len(seen))
    return counts


def write_report(stream):
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(["case", "radius", "volume", "dimension_from_half_radius"])
    for name, shape in CASES.items():
        counts = volumes(periodic_grid(shape), 0, max(RADII))
        for r in RADII:
            estimate = "" if r == 1 else f"{log2(counts[r] / counts[r // 2]):.6f}"
            writer.writerow([name, r, counts[r], estimate])


if __name__ == "__main__":
    write_report(sys.stdout)
