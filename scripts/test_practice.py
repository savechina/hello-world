"""Boundaries of the local practice sheets and the actual questions they contain."""
import unittest
from pathlib import Path

from check_candidate import check_formulas
from check_reconstruction import ROOT, first_attempt, retry
from practice import application, sheet


class Practice(unittest.TestCase):
    def test_only_math_application_key(self):
        example = ('<p><strong>Try a new case</strong> A?</p>'
                   '<details><summary>Reference points</summary>'
                   '<ol><li>old item</li></ol><p><strong>Check and retry</strong> First.</p>'
                   '<p>Second.</p></details><p><strong>Try again</strong>')
        question, answer = application(example, 'en', 'math/10-test.md')
        self.assertEqual(question, '<p>A?</p>')
        self.assertEqual(answer, '<p>First.</p><p>Second.</p>')
        with self.assertRaisesRegex(ValueError, 'isolate'):
            application(example.replace('Check and retry', 'Other'), 'en', 'math/10-test.md')

    def test_calculus_does_not_prime_the_method(self):
        sample = ('<h2><a>自己重新发明</a></h2><p>导语</p><ol><li>术语</li><li>公式</li>'
                  '<li>问题</li></ol><details><summary>参考要点</summary><ol>'
                  '<li>甲</li><li>乙</li><li><p>解答</p><p>换题</p></li></ol>'
                  '</details><p><strong>再试一次</strong>')
        self.assertEqual(application(sample, 'zh', 'math/12-test.md'),
                         ('<p>问题</p>', '<p>解答</p><p>换题</p>'))
        with self.assertRaisesRegex(ValueError, 'warm-ups'):
            application(sample.replace('<li>公式</li>', ''), 'zh', 'math/12-test.md')

    def test_questions_have_no_answer_or_topic_in_file(self):
        template = Path(__file__).with_name('practice.html').read_text()
        rows = [('math/03-example.md', 'ABC', 'DEF', 'solution1', 'solution2', 'topic.html')]
        for lang in ('zh', 'en'):
            for kind in ('first', 'retry'):
                html = sheet(template, rows, lang, kind, 'local.css')
                self.assertIn('ABC' if kind == 'first' else 'DEF', html)
                self.assertNotIn('DEF' if kind == 'first' else 'ABC', html)
                self.assertNotRegex(html, 'math/|topic.html|solution[12]|<script')
            keys = sheet(template, rows, lang, 'keys', 'local.css')
            self.assertEqual(keys.count('<details>'), 2)
            self.assertNotIn('<details open', keys)
            self.assertIn('solution1', keys)
            self.assertIn('solution2', keys)

    def test_accessible_formula_pair(self):
        example = ('<span class="katex"><span class="katex-mathml"><math xmlns="x">'
                   '<annotation encoding="application/x-tex">x</annotation></math></span>'
                   '<span class="katex-html" aria-hidden="true">x</span></span>')
        self.assertEqual(check_formulas(example, 'test'), 1)
        for loss in ['katex-mathml', '<math ', 'application/x-tex', 'aria-hidden="true"']:
            with self.assertRaisesRegex(ValueError, 'MathML'):
                check_formulas(example.replace(loss, ''), 'test')

    def test_retry_premises_survive_detachment(self):
        for lang in ('zh', 'en'):
            def pair(path):
                file, = (ROOT/'src'/lang).glob(path+'-*.md')
                return retry(file.read_text(), lang)
            zh = lang == 'zh'
            q, a = pair('philosophy/05')
            for value in (('十五', '十二', '八成') if zh else ('fifteen', 'Twelve', '80 percent')):
                self.assertIn(value, q)
            self.assertIn(f'12 ÷ 16 = {100*12//16}%', a)
            q, a = pair('math/02')
            self.assertRegex(q, '超过四张就要重印|Repeat a batch .*more than four')
            self.assertEqual(max(sum(n > 4 for n in (x, y, 9-x-y))
                                 for x in range(10) for y in range(10-x)), 1)
            q, a = pair('math/08')
            self.assertRegex(q, '实物尺寸|actual dimensions')
            self.assertRegex(q, '图上量得|unknown scale')
            self.assertIn(f'8 × 4 × 6 = {4*2*3*2**3}', a)
            q, _ = pair('society/07')
            self.assertRegex(q, '合计有多少人|How many distinct readers')
            p, = (ROOT/'src'/lang/'society').glob('04-*.md')
            for text in (first_attempt(p.read_text(), lang, 'society/'+p.name)[0],
                         retry(p.read_text(), lang)[0]):
                self.assertRegex(text, '时间固定|steady rate')
