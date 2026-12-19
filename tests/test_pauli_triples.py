"""Check the extended scan against Fable's stabilizer counts and H002."""
import io
import unittest
from collections import Counter
from pathlib import Path

from experiments import pauli_triples as pauli
from experiments import rings


class PauliTriples(unittest.TestCase):
    def test_all_patterns(self):
        for width, expected, xyy in [(10, {"XZZ": 10}, 0), (5, {"XZZ": 10, "XYY": 10}, 1)]:
            with self.subTest(width=width):
                state = rings.amplitudes(rings.cycle_edges(width))
                values = {(s, a): n for s, a, n in pauli.scan(state)}
                self.assertEqual(len(values), 3240)
                self.assertEqual(set(values.values()), {0, len(state)})
                certain = Counter("".join(sorted(a)) for (_, a), n in values.items() if n)
                self.assertEqual(certain, expected)
                self.assertEqual(values[(0, 2, 3), "XYY"], xyy * len(state))
                for (sites, axes), numerator in values.items():
                    if sorted(axes) == list("XZZ"):
                        x = sites[axes.index("X")]
                        z = [q for q in sites if q != x]
                        self.assertEqual(numerator, rings.xzz_sum(state, x, *z))

    def test_signed_controls(self):
        # Three-node chain. The product of its three generators is -YXY.
        state = rings.amplitudes([(0, 1), (1, 2)])
        self.assertEqual(pauli.expectation_sum(state, (0, 1, 2), "YXY"), -len(state))
        self.assertEqual(pauli.expectation_sum(state, (0, 1, 2), "YXX"), 0)

    def test_archive(self):
        output = io.StringIO()
        pauli.write_report(output)
        archived = Path(__file__).resolve().parents[1] / "experiments/results/H002-pauli.csv"
        self.assertEqual(output.getvalue().encode(), archived.read_bytes())
