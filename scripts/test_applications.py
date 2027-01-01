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
        for lang, cues in {
            'zh': ('圈出最拿不准的一步。', '标出把握程度。', '写下理由，标出把握程度。', '写下理由和把握程度。',
                   '先在每题旁标“有把握”或“还拿不准”，核对时圈出第一处不同的地方。'),
            'en': ('Mark the least certain step.', 'Rate your confidence.',
                   'Write a plan and mark your confidence.', 'State your confidence.',
                   'Mark each answer “confident” or “unsure.” When you check, circle the first difference.'),
        }.items():
            for cue in cues:
                check_confidence(cue, lang)
            with self.assertRaises(ValueError):
                check_confidence('Choose one.', lang)
        for lang, bad in (
            ('zh', ('标"有把握"。', '再逐个标“有把握”。', '每个答案都标有把握。')),
            ('en', ('Mark each answer "confident".', 'Mark each answer “confident”.',
                    'Mark every answer confident.')),
        ):
            for cue in bad:
                with self.subTest(lang=lang, cue=cue), self.assertRaises(ValueError):
                    check_confidence(cue, lang)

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

    def test_natural_cue_at_end_stays_out_of_the_graph_criterion(self):
        from check_reconstruction import application_criterion
        for lang, label, key, case, action, answer, expected in (
            ('zh', '换个条件', '核对与重试', '海报加印前要看哪条记录？',
             '遮住解答，先写出要查的到访与到达记录，再标出最有把握的一步。',
             '看尝试人数和到达人数。',
             '海报加印前要看哪条记录？ 看尝试人数和到达人数。'),
            ('en', 'Try a new case', 'Check and retry',
             'Which record comes before reprinting a poster?',
             'Cover the answer, write which records show attempts and arrivals, then mark the step you feel least sure about.',
             'Attempts and arrivals.',
             'Which record comes before reprinting a poster? Attempts and arrivals.'),
        ):
            tail = f'<details><summary>{key}</summary>{answer}</details>'
            retry = '再试一次' if lang == 'zh' else 'Try again'
            text = f'**{label}**　{case}{action}\n\n{tail}\n\n**{retry}**　x'
            self.assertEqual(application_criterion(text, lang, 'craft/08-x.md'), expected)

    def test_premise_before_confidence_cue_is_not_stripped_from_p02(self):
        from check_reconstruction import application_criterion, first_attempt
        for lang, phrase in (
            ('zh', '标签脱落了，圈出最拿不准的一步。'),
            ('en', 'The label fell off, so mark the least certain step.'),
        ):
            path, = (ROOT/'src'/lang/'philosophy').glob('02-*md')
            text = path.read_text()
            question, _ = first_attempt(text, lang, 'philosophy/'+path.name)
            original = application_criterion(text, lang, 'philosophy/'+path.name)
            separator = ' ' if lang == 'en' else ''
            mutated = text.replace(question, question.rstrip() + separator + phrase)
            self.assertNotEqual(mutated, text)
            with self.subTest(lang=lang), self.assertRaises(ValueError):
                application_criterion(mutated, lang, 'philosophy/'+path.name)
            self.assertNotIn('标签脱落了' if lang == 'zh' else 'The label fell off', original)

    def test_added_premise_inside_p02_final_sentence_is_not_stripped(self):
        import re
        from check_reconstruction import application_criterion, first_attempt
        for lang, phrase, extra_sentence in (
            ('zh', '，假设标签已经脱落', '标签已经脱落。'),
            ('en', ', assuming the label fell off', 'The label fell off.'),
        ):
            path, = (ROOT/'src'/lang/'philosophy').glob('02-*md')
            text = path.read_text()
            question, _ = first_attempt(text, lang, 'philosophy/'+path.name)
            final = re.findall(r'[^。！？.!?\n]+[。！？.!?]', question)[-1].strip()
            self.assertEqual(text.count(final), 1)
            original = application_criterion(text, lang, 'philosophy/'+path.name)
            self.assertNotIn(phrase.strip('，, '), original)
            mutated = text.replace(final, final[:-1] + phrase + final[-1])
            with self.subTest(lang=lang), self.assertRaises(ValueError):
                application_criterion(mutated, lang, 'philosophy/'+path.name)
            extra = text.replace(final, final + extra_sentence)
            with self.subTest(lang=lang, extra=True), self.assertRaises(ValueError):
                application_criterion(extra, lang, 'philosophy/'+path.name)
