"""Regression anchors for reviewed distinctions, not a semantic truth test."""
import unittest
from collections import Counter
from decimal import Decimal, ROUND_HALF_UP

from check_evidence import ROOT, LANGS


class SupportEvidenceTests(unittest.TestCase):
    def test_first_mean_and_actual_effect_stay_separate(self):
        # Check every feasible total by making one score as small as possible.
        for pupils, line in [(2, 161), (3, 261)]:
            for total in range(100 * pupils + 1):
                least = max(0, total - 100 * (pupils - 1))
                self.assertEqual(least > 60, total >= line)

        for lang in LANGS:
            intro = (ROOT/'src'/lang/'introduction.md').read_text()
            _, exercise = intro.split('id="mean-line"')
            opening, hint, two, three, method, _ = exercise.split('<details>', 5)
            self.assertNotRegex(opening + hint, '80[.]5|161')
            self.assertRegex(two, r'60 \+ 100 = 160')
            self.assertIn('161 ÷ 2 = 80.5', two)
            self.assertIn('261 ÷ 3 = 87', three)
            self.assertIn('65', method)
            self.assertIn('75', method)
            self.assertIn('learning_path.md#try-it', intro)

    def test_headline_requires_a_display_rule_and_a_distinguishing_test(self):
        # The displayed integer is not the raw mean. Compute exact scores
        # on the tenths grid, with half points rounding up in both rules.
        def final(a, b):
            return (a + b + 10) // 20

        def first(a, b):
            return final(((a + 5) // 10) * 10, ((b + 5) // 10) * 10)

        self.assertEqual({s for s in range(2001) if (s + 10) // 20 == 60},
                         set(range(1190, 1210)))
        for step, possible in [(1, {0, 1, 2}), (10, {1, 2})]:
            scores = range(0, 1001, step)
            outcomes = {int(a >= 600) + int(b >= 600) for a in scores for b in scores
                        if final(a, b) == 60}
            self.assertEqual(outcomes, possible)
        self.assertTrue(all(first(a, a) == final(a, a) for a in range(1001)))
        self.assertEqual((final(594, 595), first(594, 595)), (59, 60))
        for lang in LANGS:
            root = ROOT/'src'/lang
            task = (root/'faq.md').read_text().split('{#rounded-mean}')[1].split('\n## ')[0]
            self.assertIn('](faq.md#rounded-mean)', (root/'independent_capability.md').read_text())
            self.assertIn('](independent_capability.md#', task)
            ask, check, reply, after, design, run, log, hint, filled = task.split('<details>')
            self.assertNotRegex(ask, r'round to|四舍五入|59[.]')
            self.assertRegex(check, r'(?s)120.*59[.]6')
            self.assertRegex(reply, '整数分|whole points')
            self.assertIn('59.5', after)
            self.assertRegex(design, '两种算法|two rules')
            self.assertNotIn('59.4', check + reply + after + design)
            self.assertRegex(run, r'(?s)59[.]4.*118[.]9.*59[.]45.*59[.]5.*60.*0[.]1')
            self.assertNotRegex(log, r'118|119|178|59[.]4')
            self.assertRegex(hint, r'(?s)119.*118[.]8.*178[.]5')
            self.assertNotIn('178.8', hint)
            self.assertRegex(filled, r'(?s)178[.]8.*59[.]6.*178[.]5.*59[.]5')

    def test_direction_depends_on_the_number_of_scores(self):
        # Compute displays using decimal arithmetic, independently of the
        # integer quotients in Applied.lean. Cache all possible pair means.
        def nearest(x):
            return int(x.to_integral_value(rounding=ROUND_HALF_UP))

        each = [nearest(Decimal(n) / 10) for n in range(1001)]
        final = [nearest(Decimal(n) / 20) for n in range(2001)]
        differences = Counter(final[10 * (a + b)] - final[i + j]
                              for i, a in enumerate(each) for j, b in enumerate(each))
        self.assertEqual(differences, {0: 726501, 1: 275500})
        for scores in [(594, 594, 600), (592, 593, 600)]:
            self.assertEqual(nearest(Decimal(sum(scores)) / 30), 60)
            self.assertEqual(nearest(Decimal(sum(each[s] for s in scores)) / 3), 59)

    def test_source_story_reaches_the_prompt_in_each_path(self):
        tasks = dict(math='two-sheets', nature='stripe-check', philosophy='same-290',
                     society='four-views', life='score-sheet', craft='proof-calendar')
        for lang in LANGS:
            root = ROOT/'src'/lang
            self.assertIn('learning_path.md#fact-desk', (root/'independent_capability.md').read_text())
            paths = (root/'learning_path.md').read_text()
            before, handoff = paths.split('{#fact-desk}')
            self.assertIn('](#fact-desk)', before)
            task = handoff.split('id="beginner-table"')[0]
            for path, anchor in tasks.items():
                self.assertIn(f']({path}/frontier.md#{anchor})', task)
                page = (root/path/'frontier.md').read_text()
                before, after = page.split(f'id="{anchor}"')
                self.assertEqual(before.count('<details'), before.count('</details>'))
                prompt = after.split('<details>', 1)[0]
                self.assertIn('<details>', after)
                if path == 'society':
                    self.assertRegex(prompt, '整条帖先记一次|once for the post as a whole')
                    self.assertRegex(prompt, '每张看过的图片|each photo seen')
                if path == 'philosophy':
                    self.assertRegex(prompt, '各占一行|one row for each')
                if path == 'math':
                    self.assertNotRegex(prompt, r'17%|0[.]168')
                    self.assertRegex(prompt, r'考试时，三组都不用|All three groups sat the exam without')
            self.assertIn('还没人复核' if lang == 'zh' else 'awaiting a second reader', task)

    def check_pair(self, page, *pairs):
        for index, lang in enumerate(LANGS):
            text = (ROOT/'src'/lang/(page+'.md')).read_text()
            for pair in pairs:
                with self.subTest(page=page, lang=lang, anchor=pair[index]):
                    self.assertIn(pair[index], text)

    def test_guide_source_is_with_its_claim_in_both_languages(self):
        import json
        from check_teaching import claim_issues
        sources = json.loads((ROOT/'review/sources.json').read_text())
        row = next(e for e in sources if e['id'] == 'introduction.effect')
        self.assertEqual(claim_issues([row], set()), [])
        for replacement, reason in [
                (dict(source='another reference'), 'detached guide source'),
                (dict(anchors=[row['anchors'][0], 'Six heads in ten tosses']), 'detached guide source en'),
                (dict(limits=[row['limits'][0], 'Six heads in ten tosses']), 'detached inference limit en'),
                (dict(anchors=[row['anchors'][0]]), 'invalid bilingual anchors'),
                (dict(id='missing.effect'), 'unknown evidence page')]:
            messages = claim_issues([{**row, **replacement}], set())
            self.assertIn(reason, ' '.join(messages))

    def test_initial_selection_and_new_map_test_stay_distinct(self):
        for lang, count, title, model, corner, field in (
                ('zh', '34 期随想', '第 35 期', '一宽一窄', '拐个急弯', '哪一段你走过'),
                ('en', '34 issues', 'Issue 35', 'two strips', 'turn sharply', 'which parts you walked')):
            text = (ROOT/'src'/lang/'about-hello.md').read_text()
            dates = [count, title, '2026/07/26/weekly-notes-35.html', model, corner, field]
            places = [text.index(part) for part in dates]
            self.assertEqual(places, sorted(places))

    def test_other_answer_in_the_same_list_is_not_evidence(self):
        import json
        from check_teaching import claim_issues
        sources = json.loads((ROOT/'review/sources.json').read_text())
        salt = next(e for e in sources if e['id'] == 'learning_path.salt')
        other = next(e for e in sources if e['id'] == 'learning_path.medium')
        stale = {**salt, 'url': other['url'], 'source': other['url']}
        self.assertIn('detached guide source zh', ' '.join(claim_issues([stale], set())))
        self.assertIn('detached guide source en', ' '.join(claim_issues([stale], set())))

    def test_probability_and_observation(self):
        self.check_pair('introduction', ('两种结果机会相同', 'only outcomes and equally likely'),
                        ('十次里有六次正面', 'Six heads in ten tosses'))
        self.check_pair('faq', ('365.25 天', '365.25 days'))
        self.check_pair('glossary', ('恰好是二分之一', 'exactly one half'),
                        ('加速度', 'acceleration'), ('米每二次方秒', 'meters per second squared'),
                        ('不能按证据多少排成一条升级路线', 'not successive ranks'),
                        ('一条假说预测错了', 'A failed prediction alone'))

    def test_limits_of_inference(self):
        self.check_pair('independent_capability',
                        ('结论本身仍有可能成立', 'conclusion could still be true'),
                        ('一次少见的结果', 'A rare outcome'),
                        ('还不能断定活动无效', 'does not show the program had no effect'),
                        ('前提全真、结论却为假', 'premises true while making its conclusion false'),
                        ('覆盖所有允许的情况', 'covering every permitted case'))
        self.check_pair('about-hello', ('自然、社会、人生和创造', 'Nature, Society, Life or Craft'),
                        ('哪一步需要提示', 'where you still need a hint'))
