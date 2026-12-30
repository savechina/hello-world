"""Replay the proposed drawing separately from the encoding of the real data."""
import calendar
import re
import unittest
from collections import Counter
from fractions import Fraction
from itertools import pairwise

from recheck_coin_tosses import fixed_starts, group, transitions
from test_path_checks import LANGS, page, solutions


class Records(unittest.TestCase):
    def test_same_shelf_can_reverse_the_comparison(self):
        # First three columns of Table 2, before any rounding.
        actual = ((31, 7, 10), (10, 32, 40), (4, 31, 56))
        published = [r[2] for r in actual]
        self.assertEqual(sum(published), 106)
        self.assertEqual(sum(map(sum, actual)), 249-7-21)
        self.assertEqual([round(100*r[2]/sum(r)) for r in actual], [21, 49, 62])
        for lang in LANGS:
            body = page(lang, 'glossary')
            self.assertNotRegex(body, r'routinely publish failed predictions|发表失败的记录.*常见')
            prompt, first, rest = solutions(body.split('{#journal-shelf}')[1])
            _, key, project = solutions(rest)
            self.assertRegex(prompt, r'(?s)221.*106.*10.*40.*56.*115')
            self.assertNotRegex(prompt+first, r'10/48|56/91')
            lines = [list(map(int, re.findall(r'\d+', line))) for line in key.splitlines()
                     if line.startswith('| ') and re.search(r'\d', line)]
            self.assertEqual(lines, [[*r, sum(r)] for r in actual])
            self.assertRegex(key, r'10/48.*21%.*56/91.*62%')
            self.assertRegex(project, '失败.*取消|failure.*cancellation')
            cases = [list(map(int, re.findall(r'\d+', part)))
                     for part in first.split('\n\n') if part.strip()]
            self.assertEqual(len(cases), 2)
            for line, greater in zip(cases, [False, True], strict=True):
                a, b, c = line[:3]
                self.assertEqual(a+b+c, 115)
                self.assertIn(10+a, line)
                self.assertIn(56+c, line)
                self.assertEqual(Fraction(10, 10+a)>Fraction(56, 56+c), greater)

    def test_four_cells_allow_506_runs(self):
        # Spell out every successive face of each run, including its start.
        long_run = 't' + 't' * 89250 + 'ht' * 86086 + 'h' + 'h' * 88829
        runs = [long_run] + ['th'] * 505
        table = Counter(a+b for run in runs for a, b in pairwise(run))
        self.assertEqual(table, Counter(hh=88829, ht=86086, th=86592, tt=89250))
        self.assertEqual(table.total(), 350757)
        self.assertEqual(table['hh'] + table['th'], 175421)
        self.assertEqual(table['hh'] + table['tt'], 178079)
        self.assertEqual(table['th'] - table['ht'], len(runs))
        self.assertTrue(all(seq[0] == 't' and seq[-1] == 'h' for seq in runs))
        for lang in LANGS:
            task, first, tail = solutions(page(lang, 'glossary').split('{#coin-table}')[1])
            self.assertRegex(task, r'88,829.*86,086\s*\|\s*\n.*86,592.*89,250')
            self.assertNotIn('506', task)
            self.assertIn('86,592 − 86,086 = 506', first)
            task, second, tail = solutions(tail)
            self.assertNotIn('505', first + task)
            self.assertIn('1 + 505 = 506', second)
            _, third, _ = solutions(tail)
            self.assertIn('1,525', third)
            self.assertIn('https://osf.io/g4dqw/', third)

    def test_different_people_or_coins_can_reuse_a_group_number(self):
        header = dict(person='a', coin='c', dataset='one', sequence_id='3')
        other = dict(header, person='b', coin='d')
        fixed = [dict(header, start='t', sequence=s) for s in ('t', 'x', 'h')]
        self.assertEqual(fixed_starts(fixed + [dict(other, sequence='th')]),
                         ({group(header): Counter(tt=1, th=1)}, 1))
        with self.assertRaisesRegex(ValueError, 'starting face'):
            fixed_starts(fixed + [dict(header, start='h', sequence='h')])
        rows = [dict(base, toss_start=a, toss_end=b, toss_id=i) for base, a, b, i in
                [(header, 't', 't', 1), (header, 't', 'h', 1),
                 (other, 'h', 't', 1), (other, 't', 'h', 2)]]
        totals = [dict(base, heads_heads=0, tails_heads=1, N_start_heads_up=h,
                       N_start_tails_up=t) for base, h, t in [(header, 0, 2), (other, 1, 1)]]
        self.assertEqual(transitions(rows, totals),
                         (Counter(tt=1, th=2, ht=1), 2, fixed_starts(fixed)[0]))
        for field in (dict(toss_start='h'), dict(toss_id=3), dict(person='a')):
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, 'Broken'):
                transitions(rows[:-1] + [dict(rows[-1], **field)], totals)
        for bad in (totals[:1], totals + totals[:1], [dict(totals[0], tails_heads=0)] + totals[1:]):
            with self.assertRaisesRegex(ValueError, 'Missing|differ'):
                transitions(rows, bad)

    def test_one_best_total_allows_more_than_one_calendar(self):
        target = Fraction('0.2422') * 400
        self.assertEqual(target, Fraction('96.88'))
        best = min(abs(days-target) for days in range(401))
        self.assertEqual([days for days in range(401) if abs(days-target) == best], [97])
        self.assertEqual(100-target, Fraction('3.12'))
        accepted = {y for y in range(2001, 2401) if calendar.isleap(y)}
        self.assertEqual(set(range(2004, 2401, 4))-accepted, {2100, 2200, 2300})
        alternate = (accepted - {2400}) | {2300}
        self.assertEqual(len(accepted), 97)
        self.assertEqual(len(alternate), 97)
        self.assertNotEqual(accepted, alternate)
        self.assertEqual(365 + Fraction(len(accepted), 400), Fraction('365.2425'))
        for lang in LANGS:
            task, first, rest = solutions(page(lang, 'glossary').split('{#leap-day}')[1])
            self.assertIn('365.2422', task)
            self.assertNotIn('96.88', task)
            self.assertIn('0.2422 × 400 = 96.88', first)
            question, answer, _ = solutions(rest)
            self.assertNotIn('2300', first + question)
            self.assertRegex(answer, r'2100.*2200.*2300.*2400.*365\.2425')
            self.assertIn('https://aa.usno.navy.mil/faq/leap_years', answer)
