"""Rehearse the lending prototype with paper records, independent of a live AI."""
import re
import unittest
from fractions import Fraction
from itertools import permutations

import yaml

from test_path_checks import page, solutions
from validate_book import frontmatter_parts, frontier_question_count


def service(lang, slug, anchor):
    text = page(lang, 'craft/' + slug)
    marker = '{#' + anchor + '}'
    if text.count(marker) != 1:
        raise ValueError('missing or repeated ' + anchor)
    return re.split(r'^#{1,3} ', text.split(marker)[1], maxsplit=1, flags=re.M)[0]


class ProductTeam(unittest.TestCase):
    def test_outcome_and_exclusion_are_not_the_same_measure(self):
        # Every requester either took one trip or stayed home.
        # Among trips made, every requester either collected the kit or left empty.
        before, after = (10, 10, 7), (10, 6, 6)
        def outcomes(row):
            users, trips, pickups = row
            return trips - pickups, users - trips, Fraction(pickups, users)
        self.assertEqual([outcomes(x) for x in (before, after)],
                         [(3, 0, Fraction(7,10)), (0, 4, Fraction(6,10))])
        for lang in ('zh', 'en'):
            question, answer, follow = solutions(service(lang, '01-choosing-problems', 'wasted-journey'))
            self.assertNotRegex(question, '7/10|6/10')
            for value in ['7/10', '6/10', '6/6']:
                self.assertIn(value, answer)
            self.assertIn('02-design-and-abstraction.md#one-ticket', follow)

    def test_two_desks_can_both_read_free_before_either_marks_the_sheet(self):
        # All orderings where each operator checks before writing.
        schedules = [s for s in permutations('aAbB') if
                     s.index('a') < s.index('A') and s.index('b') < s.index('B')]
        def offers(s, shared):
            seen, sent = {}, []
            for event in s:
                if event.islower():
                    seen[event] = not sent
                elif (not sent if shared else seen[event.lower()]):
                    sent.append(event)
            return sent
        self.assertEqual(len(schedules), 6)
        self.assertEqual(sum(len(offers(s,False)) > 1 for s in schedules), 4)
        self.assertTrue(all(len(offers(s,True)) == 1 for s in schedules))
        for lang in ('zh','en'):
            task, answer, tail = solutions(service(lang, '02-design-and-abstraction','one-ticket'))
            self.assertIn('P7', task)
            self.assertNotRegex(task, '电话查空，柜台查空|Phone desk reads free, counter reads free')
            self.assertRegex(answer, '查.*查.*写.*写|read.*read.*write.*write')
            self.assertRegex(tail,'取消|cancel')
            self.assertIn('08-tools-and-ai.md#service-team', tail)

    def test_equal_numbers_of_replies_can_conceal_a_broken_promise(self):
        # One physical token for a specific machine and evening, no automatic waitlist.
        def replay(events):
            held = None
            for event in events:
                if event.startswith('+') and held is None:
                    held = event[1:]
                elif event.startswith('-') and held == event[1:]:
                    held = None
            return held
        for a,b in permutations(('R17','R18')):
            self.assertEqual(replay(['+' + a, '+' + b, '-' + b]), a)
            self.assertEqual(replay(['+' + a, '-' + a, '+' + b, '-' + a]), b)
        for lang in ('zh','en'):
            t = page(lang, 'craft/08-tools-and-ai')
            meta = yaml.safe_load(frontmatter_parts(t)[0])
            self.assertEqual(meta['models'], ['function-allocation','automation-bias'])
            text = service(lang, '08-tools-and-ai', 'service-team')
            task, sample, rest = solutions(text)
            self.assertIn('P7',task)
            self.assertRegex(task, '先.*写|[Ww]rite')
            self.assertRegex(sample, '模拟|simulated')
            self.assertIn('R17',text)
            self.assertIn('R18',text)
            retry = t.split('### ', 2)[-1].split('## ', 1)[0]
            challenge, correction, _ = solutions(retry)
            self.assertRegex(challenge, r'R17.*R18.*R17')
            self.assertRegex(correction, '本人取消|verified cancellation by the holder')
            self.assertRegex(correction, '暂停确认|pause confirmation|suspend confirmation|stop confirming')
            self.assertIn('learning_path.md#second-site',t)
            self.assertRegex(t, '两个不同的书号|two (?:different|distinct) (?:book )?codes')
            self.assertIn('craft/08-tools-and-ai.md#service-team',page(lang,'learning_path'))
            self.assertIn('function-allocation-',page(lang,'mental_models'))
            self.assertIn('08-tools-and-ai.md',page(lang,'craft/frontier'))

    def test_product_concepts_are_not_sales(self):
        # Published study, Table 2 col. 1. Both teams use the solo/no-AI baseline.
        for lang in ('zh','en'):
            study = service(lang, 'frontier','product-study')
            prompt, answer, _ = solutions(study)
            self.assertIn('0.392', prompt)
            self.assertIn('0.245', prompt)
            self.assertNotIn('0.147',prompt)
            for s in ['0.147','0.242','791','776','550']:
                self.assertIn(s, study)
            x, y, gap = re.search(r'(0\.\d+) − (0\.\d+) = (0\.\d+)', answer).groups()
            self.assertEqual(Fraction(x) - Fraction(y), Fraction(gap))
            self.assertRegex(answer, '销量|[Ss]ales')
            self.assertIn('10.1287/orsc.2025.20702',page(lang,'craft/frontier'))

    def test_copies_and_actual_capacity(self):
        # Budget is minutes per shift, common cost in person-minutes and
        # successful pickups, not a revenue or adoption forecast.
        self.assertEqual([(busy // minutes, busy % minutes)
                          for busy, minutes in ((60, 6), (60, 4))], [(10,0),(15,0)])
        self.assertEqual(divmod(60-18, 4), (10, 2))
        self.assertEqual([n for n in range(1,11) if 18+4*n < 6*n], [10])
        for lang in ('zh','en'):
            lp = page(lang,'learning_path')
            part = lp.split('{#second-site}')[1].split('\n### ')[0]
            self.assertIn('60 ÷ 6 = 10',part)
            self.assertIn('60 ÷ 4 = 15',part)
            self.assertNotIn('42 ÷ 4 = 10 ',part)
            self.assertNotIn('(60 − 18) ÷ 4 = 10 ',part)
            self.assertRegex(part, '白跑|wasted trip')
            self.assertRegex(part,'收回|切回|撤回|withdraw|switch back')

    def test_practice_headings_cannot_substitute_for_a_frontier_question(self):
        for lang, title in [('zh','前沿学术问题'), ('en','Frontier Academic Questions')]:
            practice = '\n## Practice\n### A\n### B\n'
            self.assertEqual(frontier_question_count(page(lang, 'craft/frontier'), title), 3)
            for n in (0, 1, 2, 3, 4):
                part = f'## {title}\n' + '### Q\n#### Worked example\n' * n
                self.assertEqual(frontier_question_count(part + practice, title), n)
                self.assertEqual(frontier_question_count(part + practice + part, title), 0)
