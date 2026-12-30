"""R1 negative fixtures and selected model checks, independent of learner data."""
import unittest
from fractions import Fraction
import json

from check_evidence import REVIEW, check_applications
from check_reconstruction import first_attempt, ROOT


class Applications(unittest.TestCase):
    def test_missing_ledger_row_and_crossed_link(self):
        slugs = json.loads((REVIEW/'edition.json').read_text())
        table = '\n'.join((REVIEW/name).read_text() for name in ('math-evidence.md','applications.md'))
        check_applications(table, slugs)
        for wrong in (table.replace('N09.R1]', 'N09]'),
                      table.replace('N08.R1]', 'N09.R1]'),
                      table.replace('../src/en/craft/01-', '../src/en/craft/02-')):
            with self.assertRaises(ValueError):
                check_applications(wrong, slugs)

    def test_stage_review_cannot_mask_missing_application(self):
        for lang in ('zh','en'):
            path, = (ROOT/'src'/lang/'nature').glob('05-*md')
            text = path.read_text()
            key = '核对与重试' if lang == 'zh' else 'Check and retry'
            marker = f'<details><summary>{key}</summary>'
            self.assertGreater(text.count('<details>'), 2)
            question, answer = first_attempt(text, lang, 'nature/'+path.name)
            for bad in (text.replace(marker,'<details open><summary>'+key+'</summary>'),
                        text.replace(answer,''), text.replace(question,answer)):
                with self.assertRaises(ValueError):
                    first_attempt(bad, lang, 'nature/'+path.name)

    def test_html_open_answer(self):
        html = ('<p><strong>Try a new case</strong> Question</p>'
                '<details><summary>Check and retry</summary><p>Answer</p></details>'
                '<p><strong>Try again</strong> Retry</p>')
        first_attempt(html, 'en', 'life/01-example.md', html=True)
        with self.assertRaises(ValueError):
            first_attempt(html.replace('<details>', '<details open>'), 'en',
                          'life/01-example.md', html=True)

    def test_domino_gap_count(self):
        # Compare the worked eleven-tile case with the ten-tile application.
        for count, expected in ((11, (50,25)), (10, (45,Fraction(45,2)))):
            speeds = tuple(Fraction((count-1)*step,4) for step in (20,10))
            self.assertEqual(speeds, expected)
        for lang in ('zh','en'):
            p, = (ROOT/'src'/lang/'nature').glob('06-*md')
            _, answer = first_attempt(p.read_text(),lang,'nature/'+p.name)
            for value in ('180','90','45','22.5'):
                self.assertIn(value, answer)

    def test_valve_delay(self):
        for delay, expected in ((0,[5,6,7,6,5]),(1,[5,6,7,8,7])):
            levels = [5]
            switch = None
            for minute in range(4):
                if levels[-1] >= 7 and switch is None:
                    switch = minute+delay
                inlet = 1 if switch is not None and minute >= switch else 3
                levels.append(levels[-1]+inlet-2)
            self.assertEqual(levels,expected)

    def test_follow_up_may_explain_more_than_one_step(self):
        from check_reconstruction import rendered_retry
        html = ('<p><strong>Try again</strong> Which field?</p>\n'
                '<details><summary>Check the second attempt</summary>\n'
                '<p>Keep the first number.</p>\n<p>Change only the second.</p>\n</details>')
        rendered_retry(html, 'en')
        foot = '<section class="chapter-sources"><details class="source-check">Why?</details></section>'
        rendered_retry(html + foot, 'en')
        with self.assertRaises(ValueError):
            rendered_retry(html.partition('<details>')[0] + foot, 'en')
        with self.assertRaises(ValueError):
            rendered_retry(html + '<details>Unrelated key</details>' + foot, 'en')
        for broken in (html.replace('<details>', '<details open>'),
                       html.replace('Which field?', ''),
                       html + html,
                       html.replace('</p>\n<p>', '</p></details><p>'),
                       html.replace('Keep the first number.', '  '),
                       html.replace('<p>Change only the second.</p>\n</details>',
                                    '<details><p>Change only the second.</p></details></details>')):
            with self.subTest(broken=broken), self.assertRaises(ValueError):
                rendered_retry(broken, 'en')

    def test_prompt_needs_an_uncertainty_judgment_before_the_key(self):
        from check_reconstruction import check_confidence
        for lang, cue in [('zh','圈出最拿不准的一步。'),('en','Mark the least certain step.')]:
            check_confidence(cue, lang)
            with self.assertRaises(ValueError):
                check_confidence('Choose one.', lang)
