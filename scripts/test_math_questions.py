"""Check the 55 chapter questions and 12 stage questions per language."""
import re
import unittest
from math import log2
from statistics import mean
from test_calculus import chapter


def sections(text, lang, number):
    zh = lang == 'zh'
    heading = '## 自己重新发明' if zh else '## Reinvent It Yourself'
    reference = '参考要点' if zh else 'Reference points'
    before, main = text.split(heading+'\n')
    count = 2 if number <= 3 else 5 if number <= 11 else 3
    yield main, reference, count
    if number == 5:
        stage = '### 综合自查' if zh else '### Comprehensive Self-Check'
        yield before.split(stage+'\n')[1], '核对五道自查题' if zh else 'Check the five questions', 5
    if number == 14:
        stage = '### 七个问题测完整条路径' if zh else '### Comprehensive self-check'
        yield before.split(stage+'\n')[1], reference, 7


class MathQuestions(unittest.TestCase):
    def test_the_first_attempt_can_precede_the_method_checklist(self):
        for n, zh, en in [(7, r'2\pi r', r'2\pi r'),
                          (8, '长对正', 'length aligns'),
                          (12, '0.001', '0.001'),
                          (13, '窄条求和', 'narrow strips')]:
            for lang, clue in [('zh', zh), ('en', en)]:
                preview, = re.findall(
                    r'^## (?:你会学到什么|What you will learn)\n(.*?)^## ',
                    chapter(lang, n), re.M | re.S | re.I)
                goal, checklist = preview.split('<details><summary>')
                title, rest = checklist.split('</summary>')
                methods, tail = rest.split('</details>')
                self.assertTrue(goal.strip() and title and methods.strip())
                self.assertNotIn(clue, goal + title + tail)
                self.assertIn(clue, methods)

    def check_section(self, text, title, count):
        questions, start, rest = text.partition('<details')
        self.assertTrue(start)
        self.assertRegex(rest, r'^>\s*<summary>'+title+r'</summary>')
        key, end, _ = rest.partition('</details>')
        self.assertTrue(end)
        self.assertNotIn('<details', key)
        for block in (questions, key):
            entries = re.findall(r'^(?:- (?:第 |Question ))?(\d+)(?:\. | 题：|: )(.+)$',
                                 block, re.M)
            self.assertEqual([int(i) for i, _ in entries], list(range(1, count+1)))
            self.assertEqual(len(set(s.strip() for _, s in entries)), count)
        for _, answer in entries:
            self.assertNotIn(answer.strip(), questions)
        return key

    def test_ordered_keys(self):
        for lang in ('zh', 'en'):
            total = 0
            for number in range(1, 15):
                with self.subTest(lang=lang, number=number):
                    for args in sections(chapter(lang, number), lang, number):
                        self.check_section(*args)
                        total += args[2]
            self.assertEqual(total, 67)

    def test_stage_drift(self):
        text, title, count = list(sections(chapter('zh', 5), 'zh', 5))[1]
        for broken in (text.replace('<details>', '<details open>'),
                       text.replace('3. 倍数', '2. 倍数'),
                       text.replace('4. 两个三角形', '两个三角形')):
            with self.assertRaises(AssertionError):
                self.check_section(broken, title, count)

    def test_alternative_predictions(self):
        for lang in ('zh', 'en'):
            def key(n, stage=0):
                return self.check_section(*list(sections(chapter(lang, n), lang, n))[stage])
            for days in (1, 2):
                self.assertIn(str(10 + days), key(3))
            self.assertIn(str(2**20 // 2**10), key(5, 1))
            self.assertIn(f'{log2(3):.3f}', key(14, 1))
            for n in (4, 10, 100):
                heights = [2+12*i/n for i in range(1, n+1)]
                self.assertIn(f'{heights[0]:g}', key(13))
                self.assertIn(f'{4*mean(heights):g}', key(13))

    def test_counterexamples_in_final_review(self):
        # Duration, initial speed and final speed. Each segment is linear.
        constant = [(10, 200, 200)]
        ramp = [(10, 0, 400)]
        last_minute = [(9, 300, 100), (1, 100, 300)]
        for trip in (constant, ramp, last_minute):
            self.assertEqual(sum(t for t, _, _ in trip), 10)
            self.assertEqual(sum(t*mean((u, v)) for t, u, v in trip), 2000)
        self.assertEqual(mean(last_minute[-1][1:]), constant[0][-1])
        self.assertEqual(len({trip[-1][-1] for trip in (constant, ramp, last_minute)}), 3)
        for lang in ('zh', 'en'):
            text = chapter(lang, 14)
            for expression in ('10×400÷2=2{,}000', '(100+300)÷2=200', '200×9=1{,}800'):
                self.assertIn(expression, text)
            self.assertIn('(b^2-4ac)/(4a^2)', text)
