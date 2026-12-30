"""Editorial checks must distinguish indexed material from a Lean run."""
from pathlib import Path
import unittest

from check_proofs import check_index, inspect_axioms, theorem_names


class ProofChecks(unittest.TestCase):
    file = Path('Lamps.lean')
    code = 'namespace Lamps\ntheorem test : True := by trivial\nend Lamps\n'
    index = '| Lamps | test | M09.start | 第四盏可不亮 | 其余三盏已试过 |\n'
    report = "'Lamps.test' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
    names = ['Lamps.test']

    def test_explicit_names(self):
        self.assertEqual(theorem_names(self.file, self.code), self.names)
        for old, new in [('Lamps', 'Boxes'), ('end Lamps', ''), ('theorem', 'lemma'),
                         ('test', 'test : True := by trivial\ntheorem test'),
                         ('end', ' theorem hidden : True := by trivial\nend')]:
            with self.subTest(new=new), self.assertRaises(ValueError):
                theorem_names(self.file, self.code.replace(old, new))

    def test_review_shortcuts_rejected(self):
        for marker in ['sorry', 'admit', 'native_decide', 'sorryAx', 'unsafe', 'axiom',
                       'trivial\n#print axioms Lamps.test']:
            with self.subTest(marker=marker), self.assertRaises(ValueError):
                theorem_names(self.file, self.code.replace('trivial', marker))

    def test_exact_axiom_report(self):
        inspect_axioms(self.report, self.names)
        inspect_axioms("'Lamps.test' does not depend on any axioms\n", self.names)
        for bad in ['', self.report * 2, self.report.replace('test', 'other'),
                    self.report.replace('propext', 'sorryAx'),
                    self.report.replace('Quot.sound', 'extra.assumption'),
                    self.report.replace(']', '')]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                inspect_axioms(bad, self.names)

    def test_missing_claim_or_scope(self):
        check_index({self.file: self.names}, self.index, {'M09.start'})
        for bad in ['', self.index * 2, self.index.replace('test', 'other'),
                    self.index.replace('M09.start', 'M09.unknown'),
                    self.index.replace('M09.start', 'M09.start M09.start'),
                    self.index.replace('其余三盏已试过', ''),
                    self.index.replace('其余三盏已试过', '第四盏可不亮')]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                check_index({self.file: self.names}, bad, {'M09.start'})
        with self.assertRaises(ValueError):
            check_index({self.file: self.names, Path('copy')/self.file: self.names},
                        self.index, {'M09.start'})
