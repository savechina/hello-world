"""Regression checks on the book-desk example, separate from the pilot."""
import json
import re
import unittest
from datetime import date, timedelta
from fractions import Fraction
from itertools import product
from xml.etree import ElementTree

from check_evidence import ROOT, LANGS
from check_teaching import claim_issues


class CraftContext(unittest.TestCase):
    def test_both_seats_must_point_to_the_same_door(self):
        for lang in LANGS:
            page = (ROOT/'src'/lang/'learning_path.md').read_text()
            start, rest = page.split('id="table-sign">')
            self.assertIn('](#table-sign)', start)
            brief, question, drawing, finish = rest.split(
                'id="practice-c1"')[0].split('<details class="solution">', 3)
            self.assertRegex(brief, '想看到什么|What would you look for')
            self.assertRegex(question, '面对面|face each other')
            self.assertNotIn('table-sign-', brief + question)
            figure = f'table-sign-{lang}.svg'
            self.assertIn(figure, drawing.split('</details>', 1)[0])
            self.assertRegex(finish.split('</details>', 1)[0], '红点也跟着转|dot on one end')
            svg = ElementTree.parse(ROOT/'src/images'/figure).getroot()
            by_id = {e.get('id'): e for e in svg.iter() if 'id' in e.attrib}
            self.assertEqual(by_id['fold'].get('d'), 'M2 174H598')
            self.assertEqual(by_id['far'].text, by_id['near'].text)
            self.assertIsNone(by_id['near'].get('transform'))
            self.assertEqual(by_id['far'].get('transform'), 'rotate(180 300 174)')
            # The point of each polygon faces the door at x=600. At the far
            # seat increasing x is to the viewer's left.
            for name, sign in [('lower', 1), ('upper', -1)]:
                shaft, y, neck, tip, mid = map(int, re.match(
                    r'M(\d+) (\d+)H(\d+)V\d+L(\d+) (\d+)', by_id[name].get('d')).groups())
                self.assertLess(shaft, neck)
                self.assertLess(neck, tip)
                self.assertGreater((y - 174) * sign, 0)
                self.assertGreater((mid - 174) * sign, 0)

    def test_proof_calendar_counts_dates_not_visits(self):
        # Synthetic records. The published date ranges do not supply observations.
        start = date(2022, 6, 24)
        last = date(2022, 7, 8)
        days = [start + timedelta(days=i) for i in range((last - start).days + 1)]
        self.assertEqual(days[13], date(2022, 7, 7))
        self.assertEqual(len(days), 15)
        first = days[:9] + [days[0]]
        second = days[:9] + [last]

        def count(log, end):
            return len({d for d in log if start <= d <= end})

        self.assertEqual([(count(log, days[13]), count(log, last))
                          for log in (first, second)], [(9, 9), (9, 10)])
        for used in product((False, True), repeat=len(days)):
            log = [d for d, checked in zip(days, used) if checked]
            changes = (count(log, days[13]) >= 10) != (count(log, last) >= 10)
            self.assertEqual(changes, sum(used[:14]) == 9 and used[14])

        for lang in LANGS:
            source = (ROOT/'src'/lang/'craft/frontier.md').read_text()
            sheet, trial, key, study = source.split('id="proof-calendar"')[1].split('<details>', 3)
            self.assertNotIn('30 − 24', sheet + trial)
            self.assertIn('7 + 2 = 9', key)
            self.assertIn('没交先空着' if lang == 'zh' else 'slip is missing', key)
            self.assertIn('四天确认没看' if lang == 'zh' else 'four confirmed days', key)
            self.assertIn('https://osf.io/xg8m7/', study.split('</details>')[0])

    def test_one_project_from_first_draft_to_handoff(self):
        for lang in LANGS:
            root = ROOT/'src'/lang
            guide = (root/'learning_path.md').read_text()
            before, exercise = guide.split('{#craft-desk}')
            self.assertIn('](#craft-desk)', before)
            form, plan = exercise.split('<details class="extension" id="craft-desk-plan">')
            self.assertEqual(form.count('| ______ |'), 6)
            self.assertIn('自己演练' if lang == 'zh' else 'self-test', form)
            plan, follow_up = plan.split('</details>', 1)
            chapters = sorted((root/'craft').glob('[0-9][0-9]-*.md'))
            self.assertEqual(len(chapters), 9)
            self.assertEqual(re.findall(r'\]\((craft/[^)]+\.md)\)', plan),
                             [p.relative_to(root).as_posix() for p in chapters])
            self.assertIn('自己的事' if lang == 'zh' else 'your own project',
                          follow_up.partition('```mermaid')[0])
            for n in (1, 9):
                self.assertIn('](../learning_path.md#craft-desk)', chapters[n-1].read_text())

    def test_counts_alone_and_competing_sign_layouts(self):
        for lang in LANGS:
            root = ROOT/'src'/lang/'craft'
            one = next(root.glob('01-*.md')).read_text()
            two = next(root.glob('02-*.md')).read_text()
            zh = lang == 'zh'
            pitfall = '两行都写了 17' if zh else 'write 17 twice'
            prompt = '临时书号 17 和 71' if zh else 'card marked 17'
            problem, rest = one.split(prompt)
            before, trial = rest.split('<details>', 1)
            self.assertNotIn(pitfall, problem + before)
            self.assertIn(pitfall, trial.split('</details>')[0])
            rival = '地图也只在岔路挂一张' if zh else 'a single map at the fork'
            control = '分别计时' if zh else 'time them'
            self.assertLess(two.index(rival), two.index(control))
            self.assertIn('侧门' if zh else 'side entrance', two)

    def test_registration_precedes_irreversible_drop(self):
        # The deliberately failed first version in chapter 9 must remain possible.
        for lang in LANGS:
            def chapter(n):
                path, = (ROOT/'src'/lang/'craft').glob(f'{n:02}-*.md')
                return path.read_text()

            zh = lang == 'zh'
            self.assertIn('箱子锁着' if zh else 'locked bin', chapter(1))
            self.assertIn('核完才让读者投书' if zh else 'before they drop the book', chapter(3))
            self.assertIn('先登记书号，再投入二号箱' if zh else 'Log the code first, then use bin 2', chapter(5))
            draft = chapter(9).split('第二版写“' if zh else 'Version two reads “', 1)[1].split('”', 1)[0]
            drop = draft.index('借来的书进二号箱' if zh else 'Put the loan in bin two')
            for field in (('封底书号', '日期', '夹回原位') if zh else
                          ('back-cover code', 'the date', 'clip the sheet back')):
                self.assertLess(draft.index(field), drop)
            self.assertIn('赠书进一号箱' if zh else 'the donation in bin one', draft)
            checks = (('先问来人', '只抄借书', '值班员对照封底', '对不上先别投', '填日期') if zh else
                      ('Ask which book', 'Copy only', 'Check it against', 'stop', 'enter the date'))
            positions = [draft.index(action) for action in checks] + [drop]
            self.assertEqual(positions, sorted(positions))

    def test_a_successful_drop_can_hide_a_bad_rule(self):
        for lang in LANGS:
            root = ROOT/'src'/lang
            zh = lang == 'zh'
            materials = '当作第二册书' if zh else 'stand for a second book'
            setup = (root/'learning_path.md').read_text().split('{#craft-desk}')[1]
            self.assertIn(materials, setup.split('|', 1)[0])
            prompt, answer = setup.split('id="desk-swap">')[1].split('id="desk-swap-check">')
            self.assertIn('如实回答' if zh else 'answer honestly', prompt)
            self.assertNotIn('17 | 17 |', prompt)
            answer = answer.split('</details>', 1)[0]
            rows = [[int(x) for x in line.strip('|').split('|')]
                    for line in answer.splitlines() if re.match(r'^\| \d+', line)]
            self.assertEqual({r[0] for r in rows}, {17, 71})
            self.assertEqual([r[1] for r in rows], [17, 17])
            for actual, _, logged, donated in rows:
                self.assertEqual(actual, logged)
                self.assertEqual({logged, donated}, {17, 71})
            self.assertIn('分开记' if zh else 'Record those separately', answer)

    def test_printed_questions_distinguish_records_within_the_stated_limits(self):
        for lang in LANGS:
            zh = lang == 'zh'
            root = ROOT/'src'/lang
            guide = (root/'learning_path.md').read_text()
            self.assertIn('](../learning_path.md#desk-questions)', (root/'math/04-logarithms.md').read_text())
            prompt, answer = guide.split('id="desk-questions">')[1].split('id="desk-questions-check">')
            self.assertNotIn('| 17 |', prompt)
            key, remainder = answer.split('</details>', 1)
            yes, no = ('是', '否') if zh else ('Yes', 'No')
            fields = [[c.strip() for c in line.strip('|').split('|')]
                      for line in key.splitlines() if line.startswith('| ')]
            _, first, second = fields[0]
            groups = [set(map(int, re.findall(r'\d+', heading))) for heading in (first, second)]
            codes = [int(row[0]) for row in fields[1:]]
            self.assertEqual(codes, [17, 71, 23, 32])
            pairs = [row[1:] for row in fields[1:]]
            self.assertEqual(pairs, [[yes if code in group else no for group in groups] for code in codes])
            self.assertEqual(len(set(map(tuple, pairs))), 4)
            challenge, check = remainder.split('id="desk-fifth">')[1].split('id="desk-fifth-check">')
            self.assertIn('45', challenge)
            self.assertNotIn('2 × 2', challenge)
            work, more = check.split('<details class="solution">', 1)
            self.assertIn('2 × 2 = 4', work)
            self.assertIn('32 和 45' if zh else '32 and 45', work)
            self.assertIn('17', work)
            self.assertIn('四题' if zh else 'Four questions', more.split('</details>', 1)[0])

    def test_rehearsal_can_recover_the_book_and_recreate_the_view(self):
        for lang in LANGS:
            path, = (ROOT/'src'/lang/'craft').glob('05-*.md')
            text = path.read_text()
            zh = lang == 'zh'
            start = '图书馆还有六分钟开门' if zh else 'Six minutes to opening'
            setup, solution = text.split(start, 1)[1].split('<details>', 1)
            for field in (('模拟箱', '书和手的位置', '开盖角度', '两张卡的位置') if zh else
                          ('mock bin', 'hand, book', 'lid angle', 'both card positions')):
                self.assertIn(field, setup)
            self.assertIn('先按图摆好书和手' if zh else 'same viewpoint, grip', solution)

    def test_no_answer_does_not_count_as_a_fast_success(self):
        for lang in LANGS:
            path, = (ROOT/'src'/lang/'craft').glob('06-*.md')
            paragraph, = [p for p in path.read_text().split('\n\n') if '1.8' in p]
            zh = lang == 'zh'
            for pair in (('十八秒', 'eighteen seconds'), ('零秒', 'zero seconds'),
                         ('七秒', 'seven seconds'), ('未报', 'no answer')):
                self.assertIn(pair[0 if zh else 1], paragraph)
            self.assertLess(paragraph.index('零秒' if zh else 'zero seconds'), paragraph.index('1.8'))

    def test_two_different_corrections_to_the_log(self):
        for lang in LANGS:
            zh = lang == 'zh'
            path, = (ROOT/'src'/lang/'craft').glob('08-*.md')
            body = path.read_text()
            first = '核对更正前后的两种统计' if zh else 'Check two counts after the correction'
            second = '核对换表以后的图注' if zh else 'Check the caption for the new log'
            first_prompt, rest = body.split(f'<details><summary>{first}</summary>')
            answer, rest = rest.split('</details>', 1)
            second_prompt, rest = rest.split(f'<details><summary>{second}</summary>')
            retry = rest.split('</details>', 1)[0]
            self.assertIn('续借' if zh else 'renewal', first_prompt)
            self.assertIn('甲、乙、乙' if zh else 'A, B, B', second_prompt)
            # Keep a constant number of returns while changing the number of distinct codes.
            for codes, renewal, text, result in (
                ('AAB', 2, answer, '两行，一种代号' if zh else 'Two rows, one code'),
                ('ABB', 1, retry, '从一种变成两种' if zh else 'from one to two'),
            ):
                returns = codes[:renewal]+codes[renewal+1:]
                self.assertEqual(len(returns), 2)
                self.assertEqual(len(set(returns)), 1 if codes == 'AAB' else 2)
                self.assertIn(result, text)
                self.assertNotIn(result, second_prompt)

    def test_four_groups_separate_versions_and_folders(self):
        for lang in LANGS:
            folder = ROOT/'src'/lang/'craft'
            word_study = next(folder.glob('03-*.md')).read_text()
            self.assertIn('id="four-groups"', word_study)
            delivery = next(folder.glob('07-*.md')).read_text()
            key = '](03-learning-and-mastery.md#four-groups)'
            trial, = [i for i in delivery.split('\n\n') if key in i]
            self.assertRegex(trial, '只写目录和只写版本号|folder-only and version-only')
            self.assertRegex(delivery, '同一份批准记录|Everyone gets identical files, the approval log')
            self.assertRegex(delivery, '目录名不含版本号|Folder names omit versions')

    def test_reported_denominator_remains_open(self):
        # Ordinary one-way ANOVA. A discrepancy in the author manuscript is
        # not an erratum. Treat the printed F as exact only for this check.
        participants = 73 - 4
        groups = 3
        within = participants - groups
        printed = 68
        self.assertEqual((groups - 1, within, participants - 1), (2, 66, 68))
        self.assertNotEqual(printed + groups, participants)
        # Upper-tail area of F(2, m). Integer exponents here allow exact arithmetic.
        def tail(m):
            return (1 + 2 * Fraction('4.67') / m) ** (-m // 2)

        self.assertNotEqual(tail(within), tail(printed))
        for m, expected in [(within, '0.012680'), (printed, '0.012577')]:
            self.assertEqual(round(tail(m), 6), Fraction(expected))
            self.assertEqual(round(tail(m), 3), Fraction('0.013'))
        rows = json.loads((ROOT/'review/sources.json').read_text())
        check = next(r['reader'] for r in rows if r['id'] == 'C09.rating')
        for lang in LANGS:
            question, key = check[lang]
            self.assertNotIn('66', question)
            for term in ('69 − 3', 'F(2, 68)', 'F(1, 66)'):
                self.assertIn(term, key)
            self.assertRegex(key, '待查|unresolved')

    def test_changing_only_the_denominator_does_not_reconcile_the_effect_size(self):
        # Include ties at both ends of the possible F interval. For fixed
        # positive df the ratio increases with F, so the endpoints suffice.
        for x, d, m, shown in [('4.67',2,68,'0.12'), ('4.67',2,66,'0.12'),
                               ('7.46',1,66,'0.10'), ('6.41',1,66,'0.09')]:
            for half_unit in (Fraction(-1,200), Fraction(1,200)):
                f = Fraction(x) + half_unit
                eta = d*f / (d*f + m)
                self.assertLess(abs(eta - Fraction(shown)), Fraction(1,200))
                if d == 2:
                    self.assertLess(eta, Fraction(1,8))
                    self.assertLess(14*f, m)
        self.assertEqual(14*Fraction('4.675'), Fraction('65.45'))

    def test_task_related_distraction_is_a_rating(self):
        for lang in LANGS:
            path, = (ROOT/'src'/lang/'craft').glob('09-*.md')
            paragraph, = [p for p in path.read_text().split('\n\n') if '1.77' in p]
            for value in ('73', '69', '1.82', '3.00'):
                self.assertIn(value, paragraph)
            self.assertLess(paragraph.index('73'), paragraph.index('69'))
            self.assertIn('四人' if lang == 'zh' else 'Four guessed', paragraph)
            self.assertIn('一到七分' if lang == 'zh' else 'one to seven', paragraph)
            self.assertIn('评分不是走神次数' if lang == 'zh' else 'Ratings are not lapse counts', paragraph)

    def test_context_sources_and_limits(self):
        ids = {'C01.diamond', 'C02.beck', 'C02.people', 'C04.inertia', 'C04.tablet',
               'C04.rhetoric', 'C05.apollo', 'C06.dots'}
        rows = [r for r in json.loads((ROOT/'review/sources.json').read_text()) if r['id'] in ids]
        self.assertEqual(claim_issues(rows, ids), [])
        for row in rows:
            self.assertIn('limits', row)
