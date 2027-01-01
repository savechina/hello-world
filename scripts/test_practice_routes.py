"""Keep practice links reciprocal even when a task moved across paths."""
import re
import struct
import unittest

from check_candidate import card_returns, check_bookmarks, check_chapter_exits
from study_map import SRC, add_practice_links, open_bookmarks, pair_bookmarks, path_shortcuts, practice_links


class PracticeRoutes(unittest.TestCase):
    def test_shared_bookmarks_exclude_solutions_generated_ids_and_missing_partners(self):
        sample = ('## Section\n## Test {#fixed}\n<a id="topic"></a>\n'
                  '<details class="practice" id="test"><summary>Try</summary>\n'
                  '<details class="solution" id="key"><span id="secret">42</span></details>\n'
                  '</details>\n<details class="extension" id="hint">Hint</details>\n'
                  '\x60\x60\x60html\n<a id="sample"></a>\n\x60\x60\x60\n')
        self.assertEqual(open_bookmarks(sample), {'fixed':'bookmark','topic':'bookmark','test':'question'})
        self.assertNotIn('topic', open_bookmarks(sample+'<span id="topic"></span>'))
        a, b = {'content':sample}, {'content':sample.replace('topic', 'other')}
        pages = {k:(d, open_bookmarks(d['content'])) for k, d in [('zh/a',a), ('en/a',b)]}
        pair_bookmarks(pages)
        pair_bookmarks(pages)
        for chapter in a, b:
            self.assertEqual(chapter['content'].count('data-paired-bookmarks="fixed test"'), 1)
        markup = a['content'].replace('## Test {#fixed}', '<h2 id="fixed">Test</h2>')
        check_bookmarks('zh/a', sample, markup)
        for broken in [markup.replace('fixed test','fixed key'), markup.replace('id="test"',''),
                       markup.replace('<h2', '<details><h2').replace('</h2>', '</h2></details>'),
                       markup.replace('class="practice"', 'class="solution"'), markup+'<a id="fixed"></a>']:
            with self.assertRaisesRegex(ValueError, 'bilingual target'):
                check_bookmarks('zh/a', sample, broken)

    def test_the_neutral_page_keeps_both_directories_and_starts_with_the_same_decision(self):
        text = (SRC/'README.md').read_text()
        opening = text.split('class="book-start"')[0]
        self.assertEqual(opening.count('60'), 2)
        self.assertEqual(opening.count('70'), 2)
        self.assertNotRegex(opening, '90|50')
        page = text.split('class="book-directory"')[1].split('</nav>')[0]
        for lang in ('zh', 'en'):
            guides = {f.name for f in (SRC/lang).glob('*.md')}
            first = {f.relative_to(SRC/lang).as_posix() for f in (SRC/lang).glob('*/01-*.md')}
            self.assertEqual(len(guides), 9)
            self.assertEqual(len(first), 6)
            self.assertCountEqual(re.findall(r'\]\('+lang+r'/([^)]+)\)', page), guides|first)
            for target in ('introduction.md#one-card', 'learning_path.md#tank-shift',
                           'nature/frontier.md#choose-gap', 'learning_path.md#picture-desk'):
                self.assertIn(']('+lang+'/'+target+')', text)

    def test_playground_pairwise_ambiguity_and_handout(self):
        paper = (SRC.parent/'review/magazine.html').read_text()
        for lang in ('zh', 'en'):
            text = (SRC / lang / 'learning_path.md').read_text()
            brief, rest = text.split('id="picture-desk">')[1].split('id="picture-files">', 1)
            prompt = brief.split('<details', 1)[0]
            self.assertIn('](#picture-files)', prompt)
            self.assertNotRegex(prompt, r'10:2[247]|(?:图|file |card )[ABC]\b')
            folder = rest.split('</details>')[0]
            self.assertIn('](#picture-desk)', folder)
            self.assertNotRegex(folder, '第二稿|原图|draft two|original')
            files = re.findall(r'<figure>(.*?)</figure>', folder)
            self.assertEqual(len(files), 3)
            two, full = set(), set()
            for letter, fig, minute in zip('ABC', files, [24,22,27], strict=True):
                url = 'images/field-'+letter.lower()+'.png'
                self.assertIn(f'href="../{url}"', fig)
                self.assertIn(f'src="../{url}"', fig)
                self.assertEqual(paper.count('src="../src/'+url+'"'), 2)
                header = (SRC/url).read_bytes()[:24]
                self.assertEqual(header[:8], b'\x89PNG\r\n\x1a\n')
                width, height = struct.unpack('>II', header[16:24])
                self.assertIn(f'{letter}　10:{minute}<br>{width} × {height}', fig)
                if (width, height) == (1200, 800):
                    full.add(letter)
                if re.search('另一人|another', fig):
                    two.add(letter)
            self.assertEqual((two, full, two & full), (set('AB'), set('BC'), {'B'}))
            self.assertIn('D', brief)
            self.assertIn('E', brief)

    def test_shortcuts_on_both_learning_paths(self):
        for lang in ('zh', 'en'):
            page = (SRC / lang / 'learning_path.md').read_text()
            out = path_shortcuts(lang, page)
            self.assertEqual(path_shortcuts(lang, out), out)
            self.assertEqual(out.count('class="path-shortcuts"'), 7)
            self.assertEqual(out.count('href="#study-paths"'), 6)
            craft = '创造' if lang == 'zh' else 'Craft'
            with self.assertRaisesRegex(ValueError, 'one heading'):
                path_shortcuts(lang, page.replace('## ' + craft + '\n', '## Other\n'))
            prompt = out.split('id="craft-day">')[1].split('id="craft-retry">')[0]
            self.assertEqual(re.findall(r'\]\(#(practice-c\d+)\)', prompt),
                             [f'practice-c{i}' for i in range(1, 9)])

    def test_reverse_mapping_uses_subject_rather_than_order(self):
        for lang in ('zh', 'en'):
            mapping = practice_links(lang)
            self.assertEqual(len(set(anchor for group in mapping.values() for anchor, _ in group)), 40)
            for key, expected in (
                ('philosophy/03-evidence-and-science.md', ['practice-p2', 'practice-p7']),
                ('life/02-motivation-goals-and-habits.md', ['practice-c7']),
                ('nature/08-tipping-points-and-stability.md', ['practice-n6']),
            ):
                self.assertEqual([name for name, _ in mapping[key]], expected)

    def test_before_sources_only_once(self):
        body = 'Answer\n\n<section class="chapter-sources"></section>'
        page = 'zh/philosophy/01-problem-framing.md'
        out = add_practice_links(page, body)
        self.assertEqual(out, add_practice_links(page, out))
        self.assertLess(out.index('practice-p1'), out.index('chapter-sources'))
        self.assertEqual(out.count('practice-p1'), 1)
        self.assertEqual(body, add_practice_links('zh/philosophy/frontier.md', body))

    def test_exercise_title_is_text_and_return_link_belongs_in_answer(self):
        block = ('<details class="practice" id="practice-{}"><summary>Try opening a window</summary>'
                 '<ol></ol><details class="solution"><summary>Check</summary>'
                 '<p>Read again · <a href="nature/01.html#test">Air</a></p></details></details>')
        page = ''.join(block.format(i) for i in range(40))
        self.assertEqual(len(card_returns(page)), 40)
        for damaged in [page.replace('practice-0"', 'practice-1"'),
                        page.replace('class="solution">', 'class="solution" open>', 1),
                        page.replace('Read again · ', '', 1)]:
            with self.assertRaises(ValueError):
                card_returns(damaged)

    def test_wrong_checklist_or_duplicate_link(self):
        link = '<a href="../learning_path.html#life">Life</a>'
        start = '<nav class="chapter-practice">'
        for body in (link+link, link.replace('#life', '#missing')):
            with self.assertRaises(ValueError):
                check_chapter_exits(start+body+'</nav>', 'life/01-example.md', '<h2 id="life">')
