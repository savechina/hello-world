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

    def test_chapter_specific_action_stays_out_of_the_graph_criterion(self):
        # A recognized closing instruction sentence may add an action after the
        # confidence cue. Only the case and its key reach the graph criterion.
        from check_reconstruction import application_criterion
        for lang, label, key, case, hints, expected in (
            ('zh', '换个条件', '核对与重试', '海报加印前要看哪条记录？',
             ('先独立作答，圈出最拿不准的一步。',
              '先独立作答，圈出最拿不准的一步，写出哪份记录能证明到达率。',
              '先独立作答，圈出最拿不准的一步，并写出哪份记录能证明到达率。'),
             '海报加印前要看哪条记录？ 看尝试人数和到达人数。'),
            ('en', 'Try a new case', 'Check and retry',
             'Which record comes before reprinting a poster?',
             ('Answer unaided, mark the least certain step.',
              'Answer unaided, mark the least certain step, and write which record proves the arrival rate.'),
             'Which record comes before reprinting a poster? Attempts and arrivals.')):
            answer = ('看尝试人数和到达人数。' if lang == 'zh' else 'Attempts and arrivals.')
            tail = f'<details><summary>{key}</summary>{answer}</details>'
            retry = '再试一次' if lang == 'zh' else 'Try again'
            for hint in hints:
                text = f'**{label}**　{case}{hint}\n\n{tail}\n\n**{retry}**　x'
                self.assertEqual(application_criterion(text, lang, 'craft/08-x.md'), expected)
            # A premise or question added after the cue must not vanish from
            # the comparison: an unrecognized tail raises instead of stripping.
            bad_tails = (
                ('先独立作答，圈出最拿不准的一步，写出理由。海报其实已经加印了。',
                 '先独立作答，圈出最拿不准的一步，写出理由。海报真的该加印吗？',
                 '先独立作答，圈出最拿不准的一步，海报其实已经加印了。')
                if lang == 'zh' else
                ('Answer unaided, mark the least certain step, and write a reason. The poster was already reprinted.',
                 'Answer unaided, mark the least certain step, and write a reason. Should the poster be reprinted?',
                 'Answer unaided, mark the least certain step, the poster was already reprinted.')
            )
            for bad in bad_tails:
                with self.subTest(lang=lang, bad=bad), self.assertRaises(ValueError):
                    application_criterion(
                        f'**{label}**　{case}{bad}\n\n{tail}\n\n**{retry}**　x',
                        lang, 'craft/08-x.md')
            with self.assertRaises(ValueError):
                application_criterion(f'**{label}**　{hints[0]}\n\n{tail}', lang, 'craft/08-x.md')
