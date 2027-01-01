"""Independent finite checks of the examples in Philosophy 03 and Nature 04."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import unittest

SRC = Path(__file__).resolve().parents[1] / "old/m1/src"


def reach(edges, start, rounds):
    informed = {start}
    totals = [1]
    for _ in range(rounds):
        # Newly informed people wait until the next round to send.
        informed = informed.union(*(edge for edge in edges if informed.intersection(edge)))
        totals.append(len(informed))
    return totals


class ReasoningExamples(unittest.TestCase):
    def test_counts_and_conditional_groups(self):
        self.assertGreater(Fraction(8, 10), Fraction(18, 90))
        self.assertLess(Fraction(8, 26), Fraction(18, 26))
        self.assertGreater(Fraction(8, 11), Fraction(3, 11))
        self.assertLess(Fraction(2, 25), Fraction(1, 10))
        for lang in ("zh", "en"):
            page = (SRC / lang / "philosophy/03-cognitive-biases.md").read_text()
            for token in ("8/10", "18/90", "8/26", "18/26", "8/11", "2/25 = 8%", "25%", "45%"):
                self.assertIn(token, page)

    def test_seating_grid(self):
        seats = [(r, c) for r in range(5) for c in range(6)]
        edges = [{a, b} for a, b in combinations(seats, 2)
                 if abs(a[0]-b[0]) + abs(a[1]-b[1]) == 1]
        self.assertEqual(Counter(v for edge in edges for v in edge).most_common(1)[0][1], 4)
        degrees = Counter(v for edge in edges for v in edge)
        self.assertEqual(Counter(degrees.values()), {2: 4, 3: 14, 4: 12})
        self.assertEqual(reach(edges, (0, 2), 1), [1, 4])
        self.assertEqual(reach(edges, (2, 2), 1), [1, 5])

    def test_six_node_networks(self):
        ring = [{i, (i+1) % 6} for i in range(6)]
        triangles = [{a, b} for a, b in combinations(range(6), 2) if a//3 == b//3]
        for graph, expected in [(ring, [1, 3, 5, 6]), (triangles, [1, 3, 3, 3])]:
            self.assertEqual(Counter(v for edge in graph for v in edge), dict.fromkeys(range(6), 2))
            for start in range(6):
                self.assertEqual(reach(graph, start, 3), expected)
        for remaining_bridge in ({0, 3}, {1, 4}):
            for start in range(6):
                self.assertEqual(reach(triangles + [remaining_bridge], start, 3)[-1], 6)
