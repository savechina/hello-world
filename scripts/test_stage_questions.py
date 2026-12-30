"""Non-math stage questions, independent of the two chapter applications."""
from fractions import Fraction
import re
import unittest

from check_evidence import LANGS, ROOT

PATHS = ('craft', 'life', 'nature', 'philosophy', 'society')


def stage(lang, domain, n):
    directory = ROOT / 'src' / lang / domain
    page, = directory.glob(f'{n:02}-*.md')
    return page.read_text()


def items(text, lang, n):
    zh = lang == 'zh'
    title = ('阶段复习' if zh else 'Stage review') if n == 5 else (
        '综合复习' if zh else 'Comprehensive review')
    summary = '核对与补救' if zh else 'Check and return'
    _, section = text.split('## '+title+'\n')
    block = re.split(r'^## ', section, maxsplit=1, flags=re.M)[0]
    # A later H3 may carry a separate preview and its own closed solution.
    marker = f'<details><summary>{summary}</summary>'
    if block.count(marker) != 1:
        raise ValueError('missing or repeated stage key')
    main = re.split(r'^### ', block, maxsplit=1, flags=re.M)[0]
    prompt, rest = main.split(marker)
    key, tail = rest.split('</details>')
    if '<details' in prompt + key + tail:
        raise ValueError('unexpected disclosure inside stage questions')
    questions = re.findall(r'^- (.+)$', prompt, re.M)
    answers = re.findall(r'^- [^\n]*?\]\(([^)]+)\) · (.+)$', key, re.M)
    if len(questions) != n-1 or len(answers) != n-1:
        raise ValueError('incomplete stage')
    return [(q.strip(), path, answer.strip())
            for q, (path, answer) in zip(questions, answers, strict=True)]


class StageTests(unittest.TestCase):
    def check_domain(self, lang, domain, texts):
        seen = set()
        links = []
        for n, text in zip((5, 9), texts, strict=True):
            directory = ROOT/'src'/lang/domain
            for i, (question, link, answer) in enumerate(items(text, lang, n), 1):
                page, = directory.glob(f'{i:02}-*.md')
                self.assertEqual(link, page.name)
                self.assertTrue(question and answer)
                self.assertNotIn(answer, question)
                for part in (question, answer):
                    normalized = re.sub(r'[\W_]+', '', part.casefold())
                    self.assertTrue(normalized)
                    self.assertNotIn(normalized, seen)
                    seen.add(normalized)
                links.append(link)
        return links

    def test_bilingual_order_and_distinct_cases(self):
        for domain in PATHS:
            with self.subTest(domain=domain):
                links = [self.check_domain(lang, domain, [stage(lang, domain, n) for n in (5, 9)])
                         for lang in LANGS]
                self.assertEqual(*links)

    def test_repeated_case_and_wrong_chapter(self):
        first, final = [stage('en', 'life', n) for n in (5, 9)]
        q, link, answer = items(final, 'en', 9)[0]
        earlier, _, key = items(first, 'en', 5)[0]
        for broken in (final.replace(q, earlier), final.replace(link, '02-other.md'),
                       final.replace(answer, key), final.replace('<details>', '<details open>')):
            with self.assertRaises((AssertionError, ValueError)):
                self.check_domain('en', 'life', [first, broken])

    def test_preview_cannot_replace_or_complete_the_stage_key(self):
        for lang in LANGS:
            text = stage(lang, 'society', 5)
            summary = '核对与补救' if lang == 'zh' else 'Check and return'
            marker = f'<details><summary>{summary}</summary>'
            first, rest = text.split(marker)
            self.assertEqual(len(items(text, lang, 5)), 4)
            for broken in (first + rest, first + marker + rest.replace('</details>', '', 1),
                           first + marker + marker + rest, first + marker + '<details>' + rest):
                with self.assertRaises(ValueError):
                    items(broken, lang, 5)

    def test_selected_calculations(self):
        for lang in LANGS:
            def solution(domain, i):
                return items(stage(lang, domain, 9), lang, 9)[i-1][2]
            self.assertIn(f'{10/15:.0%}', solution('nature', 4))
            self.assertIn(str(100*10//2), solution('philosophy', 7))
            for debt in (0, 64):
                stake = 80 - debt
                loss = stake - (72 - debt)
                self.assertIn(f'{loss}/{stake} = {loss/stake:.0%}', solution('society', 8))
            growth = stage(lang, 'math', 3)
            self.assertNotIn('Understanding Financial Accounts', growth)
            self.assertIn(f'{float(Fraction(101,100)**365):.1f}', growth)
            self.assertIn(str(float(1+365*Fraction(1,100))), growth)
            value = float(100*Fraction(107,100)**10)
            self.assertTrue(180 < value < 200)
            self.assertIn(f'{value:.2f}', (ROOT/'src'/lang/'values.md').read_text())
