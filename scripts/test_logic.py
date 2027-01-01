"""Exhaust finite cases in the logic chapter. Unlimited claims still need proofs."""
from itertools import product
import unittest

from test_calculus import chapter


def implies(p, q):
    return not p or q


def failures(form):
    """Return valuations with true premises and false conclusion."""
    return [(p, q) for p, q in product((False, True), repeat=2)
            if implies(p, q) and not form(p, q)]


class LogicTests(unittest.TestCase):
    def test_bilingual_conditional_tables(self):
        for lang, words in [('zh', ('假', '真')), ('en', ('False', 'True'))]:
            page = chapter(lang, 9)
            rows = [line for line in page.splitlines() if line.startswith(tuple('| '+w+' |' for w in words))]
            expected = ['| '+' | '.join(words[v] for v in (p, q, implies(p, q)))+' |'
                        for p, q in product((True, False), repeat=2)]
            self.assertEqual(rows, expected)
            self.assertIn(r'(P \to Q) \land P \ \vdash\ Q', page)
            self.assertIn(r'P \to Q,\ \neg P\ \nvdash\ \neg Q', page)
        self.assertEqual(failures(lambda p, q: implies(p, q)), [])
        self.assertEqual(failures(lambda p, q: implies(not q, not p)), [])
        self.assertEqual(failures(lambda p, q: implies(q, p)), [(False, True)])
        self.assertEqual(failures(lambda p, q: implies(not p, not q)), [(False, True)])

    def test_omitted_light_changes_the_claim(self):
        rows = [bits for bits in product((True, False), repeat=4) if all(bits[:3])]
        self.assertEqual(len(rows), 2)
        self.assertEqual({all(bits) for bits in rows}, {False, True})
        self.assertEqual({all(bits[:3]) for bits in rows}, {True})

    def test_permission_and_pickup(self):
        # Eligibility presupposes registration. Even enforce pickup => eligibility.
        eligible = set()
        collected = set()
        for registered, allowed, picked in product((True, False), repeat=3):
            if not (registered and implies(allowed, registered) and implies(picked, allowed)):
                continue
            eligible.add(allowed)
            if implies(registered, allowed):
                collected.add(picked)
        self.assertEqual(eligible, {True, False})
        self.assertEqual(collected, {True, False})

    def test_corrected_range_regression(self):
        for lang in ('zh','en'):
            page = chapter(lang, 9)
            for formula in ('ab-(a+b)=(a-1)(b-1)-1', '41\\times41', '41\\times43'):
                self.assertIn(formula, page)
        for a, b in product(range(1, 51), repeat=2):
            self.assertEqual(a*b-a-b, (a-1)*(b-1)-1)
            self.assertEqual(a*b > a+b, min(a,b) >= 2 and (a,b) != (2,2))
        for n in [40,41]:
            self.assertEqual(n*n+n+41, 41*(41 if n == 40 else 43))
