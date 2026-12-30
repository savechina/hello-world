"""Run trusted copies of the two C06 examples. The manuscript stays data."""
import inspect
from itertools import product
import re
import unittest

from check_evidence import LANGS, ROOT


def repeat_rows(codes):
    seen = set()
    out = []
    rows = enumerate(
        codes, 1
    )
    for n, code in rows:
        if code in seen:
            out.append(n)
        seen.add(code)
    return out


def first_alerts(codes):
    seen = set()
    sent = set()
    out = []
    rows = enumerate(
        codes, 1
    )
    for n, code in rows:
        if code in sent:
            continue
        if code in seen:
            out.append(n)
            sent.add(code)
        seen.add(code)
    return out


class BookCodes(unittest.TestCase):
    def test_same_programs_and_calls_in_both_languages(self):
        expected = [
            inspect.getsource(repeat_rows) + 'test = ["17", "71",\n        "17", "17"]\nprint(repeat_rows(test))',
            inspect.getsource(first_alerts) + 'test = ["17", "71",\n        "17", "17", "71"]\nprint(first_alerts(test))',
        ]
        for lang in LANGS:
            desk = ROOT / 'src' / lang / 'craft'
            start = (desk / '03-learning-and-mastery.md').read_text()
            self.assertIn('](06-quality-and-taste.md#repeat-rows)', start)
            task = (desk / '06-quality-and-taste.md').read_text().split('{#repeat-rows}')[1].split('\n## ')[0]
            self.assertEqual(re.findall(r'```python\n(.+?)\n```', task, re.S), expected)
            self.assertIn('](08-tools-and-ai.md)', task)
            self.assertIn('](../faq.md#talk-log)', task)
            self.assertIn('`continue`', task)
            self.assertIn('`help(enumerate)`', task)
            self.assertIn('`start=0`', task)
            self.assertIn('`[2, 3]`', task)
            for stage, code, output in zip(task.split('<details>')[1:], expected, ['[3, 4]', '[3, 5]'], strict=True):
                answer = stage.split('</details>')[0]
                self.assertIn(code, answer)
                self.assertIn(output, answer)

    def test_count_earlier_rows_independently(self):
        # Count over a prefix, without maintaining either slip.
        for length in range(7):
            for sheet in product(('17', '71', '017'), repeat=length):
                earlier = [sheet[:i].count(code) for i, code in enumerate(sheet)]
                self.assertEqual(repeat_rows(sheet), [i for i, n in enumerate(earlier, 1) if n > 0], sheet)
                self.assertEqual(first_alerts(sheet), [i for i, n in enumerate(earlier, 1) if n == 1], sheet)

    def test_records_that_distinguish_faults(self):
        def adjacent(codes):
            return [i for i, (a, b) in enumerate(zip(codes, codes[1:]), 2) if a == b]

        for pair in product(('17', '71', '017'), repeat=2):
            self.assertEqual(adjacent(pair), repeat_rows(pair))
        batch = ['17', '71', '17', '17', '71']
        self.assertEqual(adjacent(batch[:3]), [])
        self.assertEqual(repeat_rows(batch[:3]), [3])
        self.assertEqual(repeat_rows(batch[:4]), [3, 4])
        offset = [i for i, code in enumerate(batch[:4]) if code in batch[:i]]
        self.assertEqual(offset, [2, 3])
        self.assertEqual(repeat_rows(batch), [3, 4, 5])
        self.assertEqual(first_alerts(batch), [3, 5])
        self.assertEqual(first_alerts(batch)[:1], [3])
        padded = ['017', '17', '017']
        self.assertEqual(first_alerts(padded), [3])
        self.assertEqual(first_alerts(list(map(int, padded))), [2])

    def test_no_shorter_batch_separates_all_three(self):
        # Any sheet of at most four rows can be relabelled with four codes.
        for length in range(5):
            for sheet in product('abcd', repeat=length):
                all_flags = tuple(repeat_rows(sheet))
                per_code = tuple(first_alerts(sheet))
                self.assertLess(len({all_flags, per_code, all_flags[:1]}), 3)

    def test_listener_counts_and_questions_under_every_labelling(self):
        # Two attend the first talk, two the next, one each thereafter.
        # Up to n different listeners can be renamed using n symbols.
        for n in (5, 6):
            answers = set()
            for rows in product(range(n), repeat=n):
                if rows[0] == rows[1] or rows[2] == rows[3]:
                    continue
                if len(first_alerts(rows)) != 1:
                    continue
                talks = [set(rows[:2]), set(rows[2:4]), *({c} for c in rows[4:])]
                actual = len(set(rows))
                self.assertEqual(n - len(repeat_rows(rows)), actual)
                answers.add(actual)
                if n == 5:
                    attended_both = rows[4] in talks[0] & talks[1]
                    self.assertEqual(3 if attended_both else 4, actual)
                else:
                    all_four = set.intersection(*talks)
                    any_three = any(sum(c in talk for talk in talks) >= 3 for c in set(rows))
                    self.assertEqual(3 if all_four else 4 if any_three else 5, actual)
                    self.assertEqual(5 if not any_three else 3 if all_four else 4, actual)
            self.assertEqual(answers, set(range(3, n)))

    def test_an_earlier_visit_is_an_insufficient_question(self):
        for sheet, people in [('ABBCB', 3), ('ABCDB', 4)]:
            self.assertIn(sheet[4], sheet[:4])
            self.assertEqual(len(first_alerts(sheet)), 1)
            self.assertEqual(len(set(sheet)), people)
        self.assertEqual([len(set('ABBC' + ending)) for ending in ('BB', 'BD', 'DE')], [3, 4, 5])
        # A new alias can change the number of codes without adding a person.
        self.assertEqual(first_alerts('ABBCD'), first_alerts('ABBCB'))
        self.assertNotEqual(repeat_rows('ABBCD'), repeat_rows('ABBCB'))
