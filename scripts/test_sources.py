"""Keep external evidence connected to an actual passage and to its return link."""
import re
from unittest import TestCase
from unittest.mock import patch

import yaml

from check_candidate import ROOT, check_extra_notes, check_published_notes
from source_notes import (CODES, SUPPLEMENTS, binding, extra_notes, further_reading, index,
                          practice_note, reading_index, reference, render_notes, split_entry)
from validate_book import evidence_label_near_source, frontmatter_parts


class SourceNotes(TestCase):
    URL = "https://example.org/a"

    def setUp(self):
        self.book = f"A. Writer (2012). Work. ({self.URL})"
        self.data = {"lang": "en", "path": "math", "order": 1,
                     "sources": [self.book, "General reading"]}
        self.case = [{"id": "M01." + s, "anchors": [s, s], "source": self.URL,
                      "reader": {"kind": "fact", "zh": ["哪一项？", "看第一列。"],
                                 "en": ["Which item?", s]},
                      "url": self.URL} for s in ("alpha", "beta")]

    def render(self, body):
        with patch('source_notes.index', return_value={"M01": self.case}):
            return render_notes(body, self.data)

    def test_same_source_returns_to_each_correct_use(self):
        page = self.render("alpha\n\nbeta")
        self.assertIn('Further reading</h3><ul><li>General reading</li>', page)
        self.assertEqual(split_entry(self.book)[1], self.URL)
        with patch('check_candidate.index', return_value={"M01": self.case}):
            self.assertEqual(check_published_notes(page, self.data, 'alpha\n\nbeta'), 2)
            for broken in [page.replace("1-1-2", "1-1-1"), page.replace(self.URL, self.URL+"x"),
                           page.replace("General reading</li>", "").replace("</h3><ul><li>", "</h3><ul>"),
                           page.replace("return-cite", "missing", 1)]:
                with self.subTest(page=broken), self.assertRaises(ValueError):
                    check_published_notes(broken, self.data, 'alpha\n\nbeta')

    def test_two_claims_in_one_paragraph_share_their_source_not_their_checks(self):
        self.case[1].update(source='A. Writer', url=self.URL+'#page=4')
        body = 'alpha and beta'
        page = self.render(body)
        with patch('check_candidate.index', return_value={'M01': self.case}):
            self.assertEqual(check_published_notes(page, self.data, body), 1)
            # A second mention in a different paragraph still needs its own return.
            with self.assertRaises(ValueError):
                check_published_notes(page, self.data, 'alpha\n\nbeta')
            with self.assertRaises(ValueError):
                check_published_notes(page.replace('#page=4', '#page=2'), self.data, body)
            with self.assertRaises(ValueError):
                check_published_notes(page.replace(practice_note(self.case[1], 1), ''), self.data, body)

    def test_two_correct_return_links_swapped_in_the_text_fail(self):
        page = self.render('alpha\n\nbeta')
        first, second = re.findall(r'<a class="cite".*?</a>', page)
        bad = page.replace(first, '@first@').replace(second, first).replace('@first@', second)
        with patch('check_candidate.index', return_value={'M01': self.case}):
            with self.assertRaises(ValueError):
                check_published_notes(bad, self.data, 'alpha\n\nbeta')

    def test_partial_or_duplicate_bindings(self):
        for bib in [[], [self.book, self.book], [self.book.replace("/a", "/another")]]:
            with self.assertRaises(ValueError):
                binding(self.case[0], bib)
        for body in ("alpha", "alpha\n\nalpha\n\nbeta"):
            with self.assertRaises(ValueError):
                self.render(body)

    def test_alternative_texts_keep_their_own_destination_and_role(self):
        for language, lang in enumerate(('zh', 'en')):
            seen = set()
            for code, rows in index().items():
                if not re.fullmatch('[A-Z][0-9]{2}', code):
                    continue
                folder = next(p for p, letter in CODES.items() if letter == code[0])
                path, = (ROOT / 'src' / lang / folder).glob(code[1:] + '-*.md')
                bib = yaml.safe_load(frontmatter_parts(path.read_text(encoding='utf-8'))[0])['sources']
                groups = {}
                for row in rows:
                    groups.setdefault(binding(row, bib), []).append(row)
                for entry, group in groups.items():
                    label = reference(entry, language, group)
                    primary = split_entry(entry)[1] or group[0]['url']
                    for row in group:
                        if row['url'] == primary:
                            continue
                        key = row['id']
                        seen.add(key)
                        self.assertIn(f'href="{row["url"]}">{SUPPLEMENTS[key][language]}</a>', label)
                        if key == 'S06.equity':
                            self.assertIn('ifrs.org/', label)
                            self.assertIn(('订阅', 'subscription')[language], label)
                            self.assertIn('aasb.gov.au/conceptual-framework-dec-2021#para_4-63', label)
                        if key == 'P06.straw':
                            self.assertIn(('第 9 章小结', 'Chapter 9 summary')[language], label)
            self.assertEqual(seen, set(SUPPLEMENTS))

    def test_suggestions_are_bilingual_and_cannot_replace_an_existing_url(self):
        row = dict(work=self.book, url=self.URL, label=['原文', 'Text'],
                   questions={'M01': ['哪一页？', 'Which page?']})
        self.assertEqual(len(reading_index([row])), 2)
        for invalid in [[row, row], [dict(row, url=self.URL + 'x')],
                        [dict(row, url='javascript:void(0)', work='Other')],
                        [dict(row, questions={'M01': ['哪一页？']})],
                        [dict(row, label=['原文', ''])]]:
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                reading_index(invalid)

    def test_suggestion_keeps_its_own_link_and_question_outside_the_numbered_list(self):
        record = dict(work='A & B', url=self.URL + '2', label=['目录', 'Contents'],
                      questions={'M01': ['多少？', 'Is 1 < 2?']})
        self.data['sources'][-1] = record['work']
        with patch('source_notes.further_reading', return_value=reading_index([record])), \
                patch('check_candidate.index', return_value={'M01': self.case}):
            page = self.render('alpha\n\nbeta')
            item = '<a class="further-link" href="https://example.org/a2">A &amp; B · Contents</a>'
            self.assertIn(item + '<br>Is 1 &lt; 2?', page.partition('</ol>')[2])
            self.assertEqual(check_published_notes(page, self.data, 'alpha\n\nbeta'), 2)
            for broken in [page.replace('/a2"', '/a"'), page.replace('1 &lt;', '3 &lt;'),
                           page.replace('A &amp; B', 'B'), page.replace(item, item + item)]:
                with self.subTest(broken=broken), self.assertRaises(ValueError):
                    check_published_notes(broken, self.data, 'alpha\n\nbeta')

    def test_every_unassigned_entry_has_one_reading_question_in_its_own_chapter(self):
        readings = further_reading()
        expected = set()
        for lang, mark in [('zh', '？'), ('en', '?')]:
            prompts, extras = [], []
            for domain, prefix in CODES.items():
                folder = ROOT / 'src' / lang / domain
                for page in [*folder.glob('[0-9][0-9]-*.md'), folder / 'frontier.md']:
                    body = page.read_text(encoding='utf-8')
                    bib = yaml.safe_load(frontmatter_parts(body)[0])['sources']
                    code = prefix + page.name[:2]
                    used = {binding(row, bib) for row in index()[code]}
                    for title in bib:
                        if title in used:
                            continue
                        if code.endswith('fr'):
                            # Frontiers already have a hand-written reading list in the text.
                            author = title.split(',')[0].split()[-1]
                            matches = [s for s in body.splitlines() if s.startswith('- ')
                                       and author in s and s.endswith(mark)
                                       and re.search(r'\]\(https://\S+\) .+', s)]
                            self.assertEqual(len(matches), 1, (lang, code, title))
                            extras.append(matches[0])
                        else:
                            key = (code, lang, title)
                            expected.add(key)
                            prompts.append(readings[key][2])
            self.assertEqual((len(prompts), len(set(prompts)), len(set(extras))), (64, 64, 6))
        self.assertEqual(expected, readings.keys())

    def test_private_checks_and_an_open_answer_never_leak_into_a_note(self):
        row = self.case[0]
        row.update(check='private check', boundary='private limit', reader={
            'kind': 'derivation', 'zh': ['比较什么？', '原价。'],
            'en': ['Does 1 < 2?', 'Compare the prices of A & B.']})
        page = self.render('alpha\n\nbeta')
        self.assertIn('1 &lt; 2?', page)
        self.assertIn('A &amp; B', page)
        self.assertNotIn('private', page)
        self.assertNotIn('原价', page)
        with patch('check_candidate.index', return_value={'M01': self.case}):
            check_published_notes(page, self.data, 'alpha\n\nbeta')
            for changed in [page.replace('<details ', '<details open '),
                            page.replace('prices', 'quantities'), page.replace('1 &lt;', '1 &gt;')]:
                with self.assertRaises(ValueError):
                    check_published_notes(changed, self.data, 'alpha\n\nbeta')
        for k, value in [('zh', ['只有答案。']), ('kind', 'all true'), ('en', ['No', 'Yes'])]:
            with self.subTest(k=k), self.assertRaises(ValueError):
                practice_note(dict(row, reader=dict(row['reader'], **{k: value})), 1)

    def test_trading_two_source_answers_is_an_error_even_when_the_links_work(self):
        other = self.URL + '2'
        self.data['sources'].append('Other paper. ' + other)
        self.case[1].update(url=other, source=other)
        for row, answer in zip(self.case, ['one', 'two']):
            row.update(reader={'kind': 'fact', 'zh': ['几人？', '查原文。'], 'en': ['How many?', answer]})
        page = self.render('alpha\n\nbeta')
        with patch('check_candidate.index', return_value={'M01': self.case}):
            check_published_notes(page, self.data, 'alpha\n\nbeta')
            switched = page.replace('>one ', '>tmp ').replace('>two ', '>one ').replace('>tmp ', '>two ')
            with self.assertRaises(ValueError):
                check_published_notes(switched, self.data, 'alpha\n\nbeta')

    def test_capital_letters_do_not_create_sources(self):
        body = "A hypothesis to test. Try one case and compare."
        self.assertFalse(evidence_label_near_source(body, "en", [self.book]))
        for url, expected in [(self.URL, True), (self.URL + "longer", False)]:
            self.assertEqual(evidence_label_near_source(body + f" [read]({url})", "en",
                                                       ["Writer. " + self.URL]), expected)
        self.assertTrue(evidence_label_near_source("假说。按[方法](https://example.org/a)试做。",
                                                   "zh", ["Writer. " + self.URL]))

    def test_support_questions_are_localized_closed_and_do_not_multiply(self):
        with patch('source_notes.index', return_value={'faq': self.case, 'Mfr': self.case}):
            for path in ('en/faq.md', 'en/math/frontier.md'):
                built = extra_notes(path, 'Topic')
                self.assertEqual(built.count('<details class="source-check">'), 2)
                self.assertNotIn('哪一项', built)
                self.assertNotIn(' open', built)
                self.assertEqual(built, extra_notes(path, built))
                actual = '<main>' + built + '</main>'
                self.assertEqual(check_extra_notes(path, actual), 2)
                for corrupted in [actual.replace('href="', 'href="wrong', 1),
                                  actual.replace('alpha', 'beta'),
                                  actual.replace('<details ', '<details open ', 1),
                                  actual.replace('</main>', built + '</main>')]:
                    with self.subTest(path=path), self.assertRaises(ValueError):
                        check_extra_notes(path, corrupted)
                self.assertEqual(extra_notes('en/math/01-probability.md', 'Topic'), 'Topic')
            self.case[0]['url'] = 'broken'
            with self.assertRaises(ValueError):
                extra_notes('zh/faq.md', 'Topic')
        del self.case[0]['reader']
        with self.assertRaises(ValueError):
            self.render('alpha\n\nbeta')
