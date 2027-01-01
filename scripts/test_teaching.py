"""Regression cases for the editorial harness. No network or reader data."""
from datetime import date, timedelta
import hashlib
import unittest
from check_teaching import (ROOT, CARD, inspect_chapter, frontier_issues, misconception_issues,
                            project_briefs, project_issues)


class TeachingTests(unittest.TestCase):
    def setUp(self):
        self.page = (ROOT/'src/zh/craft/frontier.md').read_text()
        self.record = dict(days=90, sha256=hashlib.sha256(self.page.encode()).hexdigest())
        self.stamp = date.fromisoformat(self.page.split('as_of: ')[1].splitlines()[0].strip("'\""))

    def test_missing_or_late_material(self):
        for lang, steps in CARD.items():
            p = next((ROOT/'src'/lang/'craft').glob('03-*.md'))
            slug = 'craft/'+p.name
            text = p.read_text()
            self.assertEqual(inspect_chapter(lang, slug, text, {}), [])
            for step in steps:
                changed = text.replace(step, '', 1) + '\n' + step
                self.assertIn('show the ordered return card before recall',
                              inspect_chapter(lang, slug, changed, {}))

    def test_repeated_teaching_elements(self):
        seen = {}
        p = next((ROOT/'src/zh/nature').glob('06-*.md'))
        self.assertFalse(inspect_chapter('zh', 'nature/06', p.read_text(), seen))
        self.assertEqual(len(inspect_chapter('zh', 'nature/07', p.read_text(), seen)), 3)

    def test_misconception_must_reach_the_reader_in_each_language(self):
        for lang, title in [('en', 'More transmissions always reach more people.'),
                            ('zh', '传得多就一定覆盖得广。')]:
            text = next((ROOT/'src'/lang/'nature').glob('06-*.md')).read_text()
            self.assertEqual(misconception_issues(lang, text), [])
            # Moving the same words to a later section should not satisfy the check.
            without = text.replace('“'+title+'”', 'A second copy of the example.')
            self.assertTrue(misconception_issues(lang, without + '\n\n' + title))

    def test_two_traps_need_separate_replies_and_may_include_math(self):
        text = ('---\nmisconceptions: [pi r squared is a length, A chord follows the arc]\n---\n'
                '## Common misconceptions\n\n**$\\pi r^2$ is a length**\n\n'
                'Check the units.\n\nA chord follows the arc.\n\nUse a taut thread.')
        self.assertEqual(misconception_issues('en', text), [])
        for reply in ('Check the units.', 'Use a taut thread.'):
            self.assertIn('missing reply', misconception_issues('en', text.replace(reply, ''))[0])

    def test_review_window(self):
        self.assertFalse(frontier_issues(self.page, self.record, self.stamp+timedelta(days=90)))
        for offset in (-1, 91):
            self.assertTrue(frontier_issues(self.page, self.record, self.stamp+timedelta(days=offset)))

    def test_changed_frontier(self):
        self.assertIn('reassess frontier claims and sources',
                      frontier_issues(self.page+' changed', self.record, self.stamp))

    def test_a_later_exercise_cannot_supply_a_missing_project_component(self):
        text = '## Projects\n#### One\nTry it.\n#### Two\nMake it.'
        for heading in ['# ', '## ', '### ']:
            self.assertEqual(project_briefs(text + '\n' + heading + 'More\nReview this.'),
                             ['One\nTry it.', 'Two\nMake it.'])

    def test_project_is_actionable_before_review_in_both_languages(self):
        for lang in CARD:
            base = ROOT/'src'/lang
            briefs = project_briefs((base/'independent_capability.md').read_text())
            page = next((base/'craft').glob('09-*.md')).read_text()
            label = '成功标准' if lang == 'zh' else 'Success criteria'
            table = '路径实践项目' if lang == 'zh' else 'Path Practice Project'
            review = '综合复习' if lang == 'zh' else 'Comprehensive review'
            case = '向外创造' if lang == 'zh' else 'Work-outward'
            self.assertFalse(project_issues(lang, 'craft', page, briefs[5]))
            self.assertTrue(project_issues(lang, 'craft', page, briefs[0]))
            start = page.index('## '+table+'\n')
            end = page.index('## '+review+'\n')
            for changed in [page.replace('| '+label+' |', '| '+table+' |'),
                            page.replace(case, 'other'),
                            page[:start]+page[end:]+page[start:end],
                            page.replace('| '+label+' |', '| extra | row |\n| '+label+' |', 1)]:
                self.assertNotEqual(page, changed)
                self.assertTrue(project_issues(lang, 'craft', changed, briefs[5]))

    def test_lost_claim_anchor_and_missing_boundary(self):
        import json
        from check_teaching import claim_issues
        rows = json.loads((ROOT/'review/claims.json').read_text())
        self.assertEqual(claim_issues(rows), [])
        rows[0]['anchors'][1] = 'gone from the English chapter'
        rows[1]['boundary'] = ''
        self.assertEqual(len(claim_issues(rows)), 2)

    def test_task_goal_is_more_than_a_topic(self):
        from validate_book import ZH_APEX_PROMISE_RE, EN_APEX_PROMISE_RE
        for pattern, task, topic in (
            (ZH_APEX_PROMISE_RE, '比较两组的起点，说明差距。', '这一节介绍概率。'),
            (EN_APEX_PROMISE_RE, 'Compare the two groups.', 'An introduction to probability.'),
        ):
            self.assertRegex(task, pattern)
            self.assertNotRegex(topic, pattern)

    def test_inline_math_commands(self):
        # KaTeX can interpret an accidental second backslash as a line break.
        import re
        for p in (ROOT/'src').glob('*/*/[0-9][0-9]-*.md'):
            for formula in re.findall(r'(?<!\$)\$([^$\n]+)\$(?!\$)', p.read_text()):
                self.assertNotRegex(formula, r'\\\\[A-Za-z]', str(p))
