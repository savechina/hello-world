import re
import unittest
from legacy import ROOT


class Migration(unittest.TestCase):
    def test_original_reading_routes_require_a_real_link_in_the_right_body(self):
        from check_candidate import check_old_links, main_destinations
        texts = {'zh/old.md': '[first](chapter.md) [again](chapter.md) [case](chapter.md#new)'}
        moves = {'zh/chapter.html': {'targets': ['zh/a.html', 'zh/b.html'],
                                      'routes': {'new': 'zh/c.html#exercise'}},
                 'zh/old.html': {'targets': ['zh/b.html']}}
        links = {'zh/a.html': set(), 'zh/c.html': set(), 'zh/b.html': {'zh/a.html', 'zh/c.html'}}
        self.assertEqual(check_old_links(texts, links, moves), {'linked': 2})
        for dest in ('a', 'c'):
            # The overlap at b, a sidebar link, and a language switch do not count.
            page = ('<nav><a href="a.html"></a></nav><main><a href="b.html#self"></a>'
                    f'<a href="../en/c.html"></a><a href="{dest}.html#case"></a></main>')
            links['zh/b.html'] = main_destinations('zh/b.html', page)
            with self.assertRaisesRegex(ValueError, 'restore reading link'):
                check_old_links(texts, links, moves)

    def test_two_old_chapters_can_share_one_page(self):
        from check_candidate import check_old_links
        texts = {'en/path/a.md': '[next](b.md) `[sample](c.md)`'}
        moves = {'en/path/b.html': {'targets': ['en/path/a.html']}}
        self.assertEqual(check_old_links(texts, {'en/path/a.html': set()}, moves), {'same page': 1})

    def test_both_halves_of_each_original_discovery_need_a_location(self):
        from review_passages import bind_discoveries
        q = dict(id='q', page='zh/q.md', original='> **停下来想一想**：怎么量？', links=['M.ask'])
        a = dict(id='a', page='zh/q.md', original='**你刚才发现了什么**：试两次。', links=['M.check'])
        targets = {'zh/M.ask': dict(blocks=[(1, q['original'])]),
                   'zh/M.check': dict(blocks=[(6, a['original'])])}
        self.assertEqual(bind_discoveries([q, a], targets), {'zh/q.md': 1})
        self.assertEqual((q['exact'], q['insight'], a['exact']), (('M.ask', 1), 'a', ('M.check', 6)))
        for rows in ([q], [a], [q, q, a], [q, {**a, 'page':'zh/other.md'}],
                     [q, {**a, 'links':['M.ask']}], [q, {**a, 'original':a['original']+'再想。'}]):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                bind_discoveries(rows, targets)
        targets['zh/M.check']['blocks'].append((7, a['original']))
        with self.assertRaisesRegex(ValueError, 'locate original discovery'):
            bind_discoveries([q, a], targets)

    def test_retained_example_must_be_in_linked_scope_on_routed_page(self):
        from review_passages import retained_location
        row = dict(id='zh/old.md:L82', page='zh/old.md', original='换电池',
                   target='zh/new.html#test', links=['P02.print', 'P02.lamp'])
        entry = dict(page='zh/new.md', blocks=[(4, '换电池')])
        targets = {'zh/P02.print': dict(page='zh/new.md', blocks=[(2, '校刊')]),
                   'zh/P02.lamp': entry}
        self.assertEqual(retained_location(row, targets), ('P02.lamp', 4))
        for change in (dict(links=['P02.print']), dict(target='zh/other.html#test'),
                       dict(page='en/old.md'), dict(original='电池')):
            with self.subTest(change=change), self.assertRaisesRegex(ValueError, 'linked scope'):
                retained_location({**row, **change}, targets)
        entry['blocks'] = [(9, '> 换电池')]
        self.assertEqual(retained_location(row, targets), ('P02.lamp', 9))

    def test_repeated_leads_follow_their_own_formula(self):
        from review_passages import bind_passages
        def example(line, text):
            return dict(id=f'zh/a.md:L{line}', page='zh/a.md', original=text, match='repeated',
                        links=['M.x'], target='zh/a.html#example')
        rows = [example(i,t) for i,t in enumerate(['因此', '$$a$$', '因此', '$$b$$'], 1)]
        target = dict(page='zh/a.md', blocks=[(1,'因此'), (2,'$$b$$'), (3,'因此'), (4,'$$a$$')])
        self.assertEqual(bind_passages(rows, {'zh/M.x':target}), {'retained':4})
        self.assertEqual([r['retained'][1] for r in rows], [3,4,1,2])
        for blocks in [[(1,'因此'), (2,'$$b$$'), (4,'$$a$$')],
                       [(1,'因此'), (2,'$$a$$'), (3,'因此'), (4,'$$a$$')]]:
            with self.subTest(blocks=blocks), self.assertRaisesRegex(ValueError,'linked scope'):
                bind_passages(rows, {'zh/M.x':dict(page='zh/a.md',blocks=blocks)})

    def test_one_paragraph_cannot_be_retained_twice(self):
        from review_passages import bind_passages
        one = dict(id='en/a.md:L1', page='en/a.md', target='en/b.html#top',
                   original='Do the test.', match='repeated', links=['M.test'])
        target = dict(page='en/b.md', blocks=[(1,one['original'])])
        alt = dict(page='en/b.md', blocks=[(1,one['original']), (2,'Write it down.')])
        with self.assertRaisesRegex(ValueError,'same retained paragraph'):
            bind_passages([one,dict(one,id='en/a.md:L3',links=['M.test2'])],
                          {'en/M.test':target, 'en/M.test2':alt})
        with self.assertRaisesRegex(ValueError,'linked scope'):
            bind_passages([one], {'en/M.test':dict(target, blocks=[(1,'A different test.')])})

    def test_disclosures_point_to_answers_without_counting_the_controls_as_answers(self):
        from review_passages import bind_passages
        a = dict(id='en/a.md:L1',page='en/a.md',match='markup',original='<details>\n<summary>A</summary>')
        b = dict(id='en/a.md:L2',page='en/a.md',match='fragment',original='Try.',revision={'scope':'M.x'})
        c = dict(a,id='en/a.md:L3',original='</details>')
        rule = dict(a,id='en/a.md:L4',original='---')
        rows = [dict(r) for r in (a,b,c,rule)]
        self.assertEqual(bind_passages(rows, {}), {'structure':3,'revised':1})
        self.assertEqual(rows[0]['contents'],[b['id']])
        self.assertEqual(rows[2]['partner'],a['id'])
        for broken in [[a,c], [c], [a,b], [a,b,dict(c,page='zh/a.md')], [a,a], [dict(a,original='answer')]]:
            with self.subTest(rows=broken), self.assertRaises(ValueError):
                bind_passages([dict(r) for r in broken], {})

    def test_rewrite_cannot_point_to_a_heading_only(self):
        from review_passages import bind_rewrites
        row = dict(id='zh/q.md:L1',page='zh/q.md',links=['M.a'])
        note = dict(original=row['id'],scope='M.a',blocks='1',round='review',reason='try')
        with self.assertRaisesRegex(ValueError,'needs prose'):
            bind_rewrites([row],{'zh/M.a':dict(page='zh/r.md',blocks=[(1,'## 练习')])},[note])

    def test_revision_returns_to_same_language_and_scope(self):
        from review_passages import bind_rewrites
        origin = dict(id='en/p.md:L5', page='en/p.md', links=['E.example'])
        targets = {lang+'/E.example': dict(page=lang+'/new.md', blocks=[(1, lang), (2, 'task')])
                   for lang in ('zh', 'en')}
        edit = dict(original=origin['id'], scope='E.example', blocks='1-2',
                    reason='ask before giving a rule', round='discovery')
        row = origin.copy()
        bind_rewrites([row], targets, [edit])
        self.assertEqual(row['revision']['blocks'], [(1, 'en'), (2, 'task')])
        for broken in [dict(scope='wrong'), dict(blocks='1-3'), dict(reason=' '), dict(original='stale')]:
            with self.assertRaises(ValueError):
                bind_rewrites([origin.copy()], targets, [{**edit, **broken}])
        for duplicate in [row, dict(origin, note='verbatim')]:
            with self.assertRaises(ValueError):
                bind_rewrites([duplicate], targets, [edit])

    def test_review_link_must_not_land_on_the_title(self):
        from check_candidate import check_review_links
        from pathlib import Path
        from tempfile import TemporaryDirectory
        with TemporaryDirectory() as tmp:
            base = Path(tmp)/'en'
            markup = []
            for path in ('math', 'philosophy', 'society', 'life', 'craft', 'nature'):
                (base/path).mkdir(parents=True)
                markup.append('<h3 id="stage-review-and-remediation">Review</h3>')
                for n, slug, label in [('05', 'stage-review', 'Stage review'),
                                       ('14' if path == 'math' else '09',
                                        'comprehensive-review-1', 'Comprehensive review')]:
                    url = f'{path}/{n}-example.html'
                    markup.append(f'<a href="{url}#{slug}">{label}</a>')
                    (base/url).write_text('<h1 id="comprehensive-review">Comprehensive Review</h1>'
                                          f'<h2 id="{slug}">{label}</h2>')
            target = base/'learning_path.html'
            html = ''.join(markup)
            target.write_text(html)
            check_review_links(Path(tmp), 'en')
            target.write_text(html.replace('#comprehensive-review-1', '#comprehensive-review', 1))
            with self.assertRaisesRegex(ValueError, 'exercise heading'):
                check_review_links(Path(tmp), 'en')

    def test_editorial_table_matches_legacy_routes(self):
        import json
        routes = json.loads((ROOT/'legacy.json').read_text())
        rows = (ROOT/'review/sections.md').read_text().splitlines()
        seen = set()
        for row in rows:
            if not row.startswith('| ['):
                continue
            original, = re.findall(r'\]\(\.\./old/m1/src/([^)]+)\)', row)
            destination, = re.findall(r'\]\(\.\./src/([^)]+)\)', row)
            self.assertNotIn(original, seen)
            seen.add(original)
            page, fragment = original.replace('.md#', '.html#').split('#')
            self.assertEqual(routes[page]['routes'][fragment],
                             destination.replace('.md#', '.html#'), original)
        self.assertEqual(len(seen), 141)

    def test_retrieval_topics(self):
        topics = {
            'life': ['07', '03', '01', '04', '05'],
            'nature': ['01', '02', '02', '06', '07'],
            'philosophy': ['01', '03', '04', '../craft/03', '08'],
            'craft': ['01', '02', '03', '04', '05'],
            'society': ['01', '02', '03', '04', '05'],
        }
        for lang, title in (('zh','三个检索钩子'), ('en','Three retrieval hooks')):
            for domain, chapters in topics.items():
                page, = (ROOT/'src'/lang/domain).glob('05-*.md')
                text = page.read_text()
                section = text.split('### '+title+'\n')
                self.assertEqual(len(section), 2, page)
                body = section[1].split('\n## ')[0]
                prompts, mastery = body.split('\n### ', 2)[:2]
                self.assertNotIn('](', prompts)
                self.assertEqual(re.findall(r'^(\d)\. .+', prompts, re.M), list('12345'), page)
                key, rest = mastery.split('</details>')
                self.assertEqual(key.count('<details><summary>'), 1)
                heading, visible = key.partition('<details>')[0].strip().split('\n\n', 1)
                self.assertEqual(heading, '掌握标准' if lang == 'zh' else 'Mastery criteria')
                self.assertTrue(visible.strip() and '<' not in visible, page)
                self.assertFalse(rest.strip())
                if domain == 'nature':
                    self.assertNotRegex(prompts, '八个点|七步|eight dots|seven steps')
                    self.assertRegex(key, '七步至少需要八个点|Seven steps need at least eight dots')
                    self.assertRegex(key, '删掉绕回来的那一段|cutting out the loop')
                answers = re.findall(r'^(\d)\. \[[^]]+\]\(([^)-]+)-[^)]+\.md\)[^\S\n]+(.+)$', key, re.M)
                self.assertEqual([(i, route) for i, route, _ in answers],
                                 list(zip('12345', chapters, strict=True)), page)
                for link in re.findall(r'\]\(([^)]+)\)', body):
                    path, sep, anchor = link.partition('#')
                    target = page.parent / path
                    self.assertTrue(target.is_file(), link)
                    if sep:
                        self.assertTrue(anchor, link)
                        self.assertEqual(target.read_text().count(f'id="{anchor}"'), 1, link)

    def test_recovery_steps(self):
        for lang, title, progress in [('zh','阶段复习与补救','进度清单'),
                                     ('en','Stage review and remediation','Progress checklist')]:
            text = (ROOT/'src'/lang/'learning_path.md').read_text()
            for key in (title, progress):
                self.assertEqual(text.count('### '+key+'\n'), 6)
            for part in text.split('### '+title+'\n')[2:]:
                body = part.split('### '+progress)[0]
                for n in ('05','09'):
                    self.assertRegex(body, r'\]\([a-z]+/'+n+r'-.*?\.md#')

    def test_preserve_live_page_ids(self):
        from retained import check_page
        check_page('<h2 id="old">A</h2>', ['old'], {})
        for text in ('<a href="#old">A</a>', '<h2 id="old">A</h2>'*2,
                     '<a id="old"></a><h2 id="unrelated">B</h2>'):
            with self.assertRaises(ValueError):
                check_page(text, ['old'], {'old':'new'})

    def test_published_bookmarks_can_share_a_target_or_select_a_repeated_title(self):
        from retained import restore_published
        html = '<h3 id="route">Overview</h3><h3 id="route-1">Next</h3>'
        routes = {'十四章总览':'route', '前置链':'route', '计划':'route-1'}
        fixed = restore_published(html, routes)
        self.assertEqual(restore_published(fixed, routes), fixed)
        first, second, _ = fixed.split('</h3>')
        self.assertIn('id="前置链"', first)
        self.assertIn('id="十四章总览"', first)
        self.assertIn('id="计划"', second)
        for invalid in [html + '<i id="计划"></i>', html * 2, first, fixed.replace('id="计划"', 'id="前置链"')]:
            with self.assertRaises(ValueError):
                restore_published(invalid, routes)
        with self.assertRaisesRegex(ValueError, 'inside'):
            restore_published(fixed, {**routes, '计划':'route'})

    def test_evidence_before_answers(self):
        for i,lang in enumerate(('zh','en')):
            def read(domain, number):
                path, = (ROOT/'src'/lang/domain).glob(number+'-*.md')
                return path.read_text()
            memory = read('craft', '03')
            first, second = [('打开文件之前','再打开文稿'), ('Before opening the file','Now open the draft')][i]
            self.assertLess(memory.index(first), memory.index(second))
            decision = read('life','07')
            for phrase in ['20:40', '20:50', '20:52', '20:48']:
                self.assertIn(phrase, decision)
            self.assertLess(decision.index('20:50'), decision.index('20:52'))
            self.assertIn('4 + 3 + 3 = 10',read('philosophy','01'))

    def test_each_source_block_has_a_destination(self):
        from passage_map import inventory
        from collections import Counter
        pages = Counter()
        ids = set()
        for row in inventory():
            self.assertNotIn(row['id'], ids)
            ids.add(row['id'])
            pages[row['page']] += 1
            self.assertTrue(row['target'].startswith(row['page'][:3]))
            self.assertIn('#', row['target'])
        self.assertEqual(len(pages),138)

    def test_original_passages_in_context(self):
        from passage_map import inventory
        import json
        rows = {r['id']: r for r in inventory()}
        ledger = json.loads((ROOT/'review/reused.json').read_text())
        chapters = {f'{p.parent.name}/{p.name[:2]}'
                    for p in (ROOT/'old/m1/src/zh').glob('*/[0-9][0-9]-*.md')}
        self.assertEqual({item['source'] for item in ledger}, chapters)
        used = set()
        for item in ledger:
            for lang in ('zh','en'):
                entry = item[lang]
                text = (ROOT/'src'/entry['destination']).read_text()
                self.assertTrue(entry['destination'].startswith(lang+'/'))
                section = text.split('\n### '+entry['heading']+'\n')[1].split('\n##')[0]
                self.assertTrue(entry['blocks'])
                for key in entry['blocks']:
                    self.assertNotIn(key, used)
                    used.add(key)
                    self.assertTrue(key.startswith(lang+'/'+item['source']+'-'))
                    self.assertEqual(rows[key]['target'].split('#')[0],entry['destination'][:-3]+'.html')
                    _, found, section = section.partition(rows[key]['original'])
                    self.assertTrue(found, key)

    def test_misconception_routes(self):
        import json
        routes = json.loads((ROOT/'legacy.json').read_text())
        table = (ROOT/'review/misconceptions.md').read_text()
        seen = []
        for row in table.splitlines():
            if not row.startswith('| ['):
                continue
            original, zh, en = re.findall(r'\]\(([^)]+)\)', row)
            seen.append(original)
            for lang, path in [('zh',zh),('en',en)]:
                old = original.split('/src/zh/')[1].split('#')[0]
                key = '常见误区' if lang == 'zh' else 'common-misconceptions'
                self.assertEqual(routes[lang+'/'+old[:-3]+'.html']['routes'][key],
                                 path.removeprefix('../src/').replace('.md#','.html#'))
        self.assertEqual(len(set(seen)), 40)

    def test_search_preserves_language_and_distinguishes_fragments(self):
        from review_passages import locate
        first = 'The distance travelled is never negative in this example.'
        second = 'The net displacement can be negative even on a short trip.'
        texts = {'en/a.html': {'here': '## Intro\n'+first, 'elsewhere': '## Trip\n'+second},
                 'zh/a.html': {'here': '## 题目\n'+first+' '+second}}
        rows = [dict(page='en/a.md', target='en/a.html#here', original=x,
                     semantic_review='OPEN') for x in
                [first, second, first+' '+second, '---', 'The change is −3.']]
        locate(rows, texts)
        self.assertEqual([r['match'] for r in rows],
                         ['section', 'whole', 'fragment', 'markup', 'unresolved'])
        self.assertEqual(rows[2]['alternatives'], ['en/a.html#elsewhere'])
        self.assertTrue(all(r['semantic_review']=='OPEN' for r in rows))
