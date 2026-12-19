"""Protocol checks and comparisons with independent counting arguments."""
import csv
import io
import json
import unittest
from itertools import combinations
from math import comb
from pathlib import Path

from experiments import growth, rings

RESULTS = Path(__file__).resolve().parents[1] / "experiments" / "results"


def lattice(d, r):
    if r < 0:
        return 0
    return sum(comb(d, k) * 2**k * comb(r, k) for k in range(d + 1))


class Growth(unittest.TestCase):
    def test_all_wide_counts(self):
        for d in (1, 2, 3):
            with self.subTest(d=d):
                counts = growth.volumes(growth.periodic_grid((65,) * d), 0, 32)
                self.assertEqual(counts, [lattice(d, r) for r in range(33)])

    def test_thin_counts_by_slices(self):
        counts = growth.volumes(growth.periodic_grid((65, 65, 5)), 0, 32)
        for r, count in enumerate(counts):
            self.assertEqual(count, sum(lattice(2, r - s) for s in [0, 1, 1, 2, 2]))

    def test_relabel_and_saturate(self):
        nodes = list("wazkf")
        oracle = growth.periodic_grid((5,))
        def opaque(label):
            return (nodes[j] for j in oracle(nodes.index(label)))
        self.assertEqual(growth.volumes(opaque, "f", 6), [1, 3, 5, 5, 5, 5, 5])

    def test_disconnected(self):
        edges = {"x": ["y"], "y": ["x"], "z": []}
        self.assertEqual(growth.volumes(edges.get, "x", 3), [1, 2, 2, 2])

    def test_report_and_predictions(self):
        stream = io.StringIO()
        growth.write_report(stream)
        self.assertEqual(stream.getvalue().encode(), (RESULTS / "H001.csv").read_bytes())
        expected = {"ring": 1, "square": 2, "cube": 3, "thin": 2, "saturated": 0}
        rows = list(csv.DictReader(io.StringIO(stream.getvalue())))
        self.assertEqual(len(rows), 30)
        for name, target in expected.items():
            group = [row for row in rows if row["case"] == name]
            self.assertEqual([int(row["radius"]) for row in group], [1, 2, 4, 8, 16, 32])
            estimate = float(group[-1]["dimension_from_half_radius"])
            self.assertAlmostEqual(estimate, target, delta=0.15 if target else 0)


class GraphStates(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        stream = io.StringIO()
        rings.write_report(stream)
        cls.output = stream.getvalue()
        cls.reports = json.loads(cls.output)

    def test_report(self):
        self.assertEqual(self.output.encode(), (RESULTS / "H002.json").read_bytes())
        self.assertEqual(set(self.reports), {"one_ring", "two_rings"})

    def test_mixed_pairs(self):
        for result in self.reports.values():
            self.assertEqual(result["pairs_checked"], 45)
            self.assertEqual(result["maximally_mixed_pairs"], 45)

    def test_non_mixed_control(self):
        # An isolated edge prepares (|00> + |01> + |10> - |11>)/2 on its endpoints.
        state = rings.amplitudes([(0, 1)])
        signs = (1, 1, 1, -1)
        self.assertEqual(rings.pair_matrix(state, 0, 1),
                         [[256 * x * y for y in signs] for x in signs])

    def test_even_parity(self):
        self.assertEqual(self.reports["one_ring"]["even_probability_X1_Z2_Z10"], 1)
        self.assertEqual(self.reports["two_rings"]["even_probability_X1_Z2_Z10"], 0.5)

    def test_neighborhoods(self):
        for name, cycles in [("one_ring", [range(1, 11)]),
                             ("two_rings", [range(1, 6), range(6, 11)])]:
            expected = []
            for cycle in cycles:
                for i, x in enumerate(cycle):
                    left, right = cycle[i - 1], cycle[(i + 1) % len(cycle)]
                    expected.append([x, min(left, right), max(left, right)])
            result = self.reports[name]
            self.assertEqual(result["triples_checked"], 360)
            self.assertEqual(result["deterministic_even_XZZ"], expected)
            self.assertEqual(result["other_nonzero_XZZ"], [])

    def test_all_pairs_by_independent_cut_rank_criterion(self):
        # Over GF(2) two rows have rank two iff nonzero and distinct.
        # Construct adjacency from explicit cycles without using the simulator.
        for cycles in [[range(10)], [range(5), range(5, 10)]]:
            graph = {i: set() for i in range(10)}
            for cycle in cycles:
                for a, b in zip(cycle, list(cycle[1:]) + [cycle[0]]):
                    graph[a].add(b)
                    graph[b].add(a)
            for a, b in combinations(graph, 2):
                rows = [graph[i] - {a, b} for i in (a, b)]
                self.assertTrue(all(rows))
                self.assertNotEqual(*rows)
