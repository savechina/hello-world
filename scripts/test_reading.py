"""An editorial scope may cover multiple claims, never the other language by inference."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from check_reading import (check_attempts, check_repeated_prose, check_destinations, check_guides, check_note,
                           check_early_counts, refresh_queues,
                           select, inspect, datasets, readings, READINGS, ROOT, check_coverage)
from compare_editions import (archive, early_locations, previous, samples,
                              discovery_pairs, trace_discoveries)


class ReadingChecks(unittest.TestCase):
    def test_earlier_comparison_counts_are_language_specific(self):
        pages = {'zh/C01': {1: {'kind': 'label'}, 2: {'kind': 'exact'}},
                 'en/C01': {1: {'kind': 'label'}, 2: {'kind': 'edited'}}}
        table = ('| 中文 | 1 | 0 | 1 | 2 |\n| 英文 | 0 | 1 | 1 | 2 |\n'
                 '| 合计 | 1 | 1 | 2 | 4 |\n')
        check_early_counts(table, pages)
        for bad in (table.replace('中文', '英文'), table.replace('1 | 1 | 2 | 4', '2 | 0 | 2 | 4'),
                    table.replace('0 | 1 | 1', '1 | 0 | 1')):
            with self.assertRaises(ValueError):
                check_early_counts(bad, pages)

    def test_incomplete_rebuild_does_not_replace_the_previous_queues(self):
        with TemporaryDirectory() as folder:
            build = Path(folder)
            def emit(rows):
                rows({'text': '新句', 'assertion_review': 'OPEN'})
                return 2
            def fail(rows):
                emit(rows)
                raise ValueError('missing excerpt')
            self.assertEqual(refresh_queues(build, emit, [{'page': 'zh/一.md'}]), 2)
            first = {p.name: p.read_text() for p in build.iterdir()}
            self.assertEqual(json.loads(first['reading.jsonl'])['page'], 'zh/一.md')
            self.assertEqual(json.loads(first['assertions.jsonl'])['assertion_review'], 'OPEN')
            with self.assertRaisesRegex(ValueError, 'missing excerpt'):
                refresh_queues(build, fail, [])
            self.assertEqual(first, {p.name: p.read_text() for p in build.iterdir()})

    def test_rewrite_notes_use_registered_topics(self):
        topics = {'learning_path.keep', 'Nfr.stress', 'C03.break'}
        check_note('第3块纸板另见 C03.break。Nfr.stress 和 learning_path.keep', topics, '')
        for note in ('原题留在第 68 块。', '第51块另查交易', '见Nfr.stres。',
                     '补充在 C03.brake', '另见 learning_path.kept'):
            with self.subTest(note=note), self.assertRaisesRegex(ValueError, 'rewritten.tsv:9'):
                check_note(note, topics, 'rewritten.tsv:9 ')

    def test_continuity_cannot_invent_or_drop_an_origin(self):
        ledger = (ROOT/'review/continuity.md').read_text()
        links = {}
        register = readings(datasets(), links)
        parsed = samples(ledger, register, links)
        self.assertEqual(len(parsed), 74)
        self.assertEqual(parsed['M12']['prior'], {'zh':[85,92], 'en':[91,98]})
        line = next(row for row in ledger.splitlines() if '[M12]' in row)
        for wrong in ['', line+'\n'+line, line.replace('OM12.expand', '另设'),
                      line.replace('M12.bound', 'M13.tagged'), line.replace('85,92', '92,85')]:
            with self.subTest(wrong=wrong), self.assertRaises(ValueError):
                samples(ledger.replace(line, wrong), register, links)
        with self.assertRaisesRegex(ValueError, 'unexpected origin'):
            samples(ledger.replace('另设 → C01.desk', 'OC01.frame → C01.desk'), register, links)

    def test_early_pages_cover_both_exercises_and_cross_chapter_moves(self):
        links, prior = {}, {}
        data = datasets()
        register = readings(data, links, prior)
        choices = samples((ROOT/'review/continuity.md').read_text(), register, links)
        files = archive()
        early = previous(files, choices)
        found = early_locations(prior, early, choices, files)
        table = (READINGS/'README.md').read_text()
        check_coverage(table, data, links, prior, early)
        for name in ['math.md', 'guides.md', '合计', '组是另作补充', '组还要跨页']:
            with self.subTest(name=name), self.assertRaisesRegex(ValueError, 'README.md'):
                check_coverage(table.replace(name, 'missing'), data, links, prior, early)
        # Moving one topic from "added" into the earlier edition changes no
        # page, block or topic totals in the table.
        extra = next(k for k, v in prior.items() if v == '-' and
                     all(k not in destinations for destinations in links.values()))
        with self.assertRaisesRegex(ValueError, '只登记了早期候选稿'):
            check_coverage(table, data, links, {**prior, extra:'1'}, early)
        self.assertEqual(sum(map(len, early.values())), 10906)
        self.assertEqual(found['zh']['C02.purpose']['C04'], [15])
        self.assertEqual(found['en']['C02.purpose']['C04'], [16])
        self.assertEqual(found['en']['independent_capability.paper'], {})
        cases = [
            ('C01.desk', '-', 'unlocated'),
            ('C02.purpose', '30-40 C10:15', 'ambiguous'),
            ('C02.purpose', '30-40 C04:15 C04:15', 'ambiguous'),
            ('C02.purpose', '30-40 C04:15/500', 'endpoints'),
            ('M12.R1', '85,87-90/91', 'question and answer'),
            ('M12.R2', prior['M12.R1'], 'question and answer'),
            ('N01.R1', '61-68', 'question and answer'),
        ]
        for k, value, message in cases:
            with self.subTest(k=k, value=value), self.assertRaisesRegex(ValueError, message):
                early_locations({**prior, k:value}, early, choices, files)

    def test_discovery_pairs_and_reviewed_exceptions(self):
        data = datasets()
        links, prior = {}, {}
        ledger = readings(data, links, prior)
        files = archive()
        choices = samples((ROOT/'review/continuity.md').read_text(), ledger, links)
        early = previous(files, choices)
        locations = early_locations(prior, early, choices, files)
        pages = {}
        for page in early:
            lang, code = page.split('/')
            groups = ledger[code][lang]
            index = {}
            for n, scopes in sorted(groups.items()):
                for k in scopes:
                    if k != 'label':
                        index.setdefault(k, []).append(n)
            pages[page] = dict(blocks=data[code][lang][1], index=index)
        rows = trace_discoveries(pages, early, locations)
        self.assertEqual(len(rows), 118)
        for lang in ('zh/', 'en/'):
            self.assertEqual(rows[lang+'P01'][2]['scopes'], ['P01.speech', 'P01.tasks'])
            self.assertEqual(rows[lang+'P05'][0]['now'], rows[lang+'P05'][1]['now'])
            self.assertEqual(rows[lang+'L03'][1]['scopes'], ['L03.stress'])
            self.assertEqual(rows[lang+'L07'][1]['scopes'], ['L07.cost'])
            self.assertEqual(rows[lang+'L09'][1]['now'], [16, 17])
            self.assertEqual(rows[lang+'S09'][1]['scopes'], ['S09.claim'])
            moved, = [r for r in rows[lang+'C08'] if r['target'] != 'C08']
            self.assertEqual(moved['target'], 'Cfr')
            self.assertEqual(moved['scopes'], ['Cfr.badge'])
            self.assertIn(tuple(moved['now']), discovery_pairs(lang+'Cfr', pages[lang+'Cfr']['blocks']))
        # The old error still covered every early block, but via the wrong paragraph.
        locations['en']['L07.cost']['L07'].remove(15)
        locations['en']['L07.timing']['L07'].append(15)
        with self.assertRaisesRegex(ValueError, 'check discovery links'):
            trace_discoveries(pages, early, locations)
        with self.assertRaisesRegex(ValueError, 'discovery order'):
            discovery_pairs('zh/M01', {1:'**你刚才发现了什么**：后', 2:'> **停下来想一想**：先'})

    def test_exercise_review_is_required_for_each_language(self):
        data = datasets()
        found = readings(data)
        ledger = (ROOT/'review/attempts.md').read_text()
        self.assertEqual(check_attempts(ledger, data, found), 118)
        row = next(line for line in ledger.splitlines() if line.startswith('| [M01 en]'))
        fields = row.split(' | ')
        for replacement in ['', row+'\n'+row, row.replace(fields[2], ' '),
                            row.replace('en/math/', 'zh/math/'), row.replace('PASS', 'HOLD'),
                            row.replace('error detection', 'near application'),
                            row.replace('#reinvent-it-yourself', '#knowledge-check'),
                            row.replace(fields[5], '[M01.R1](reading/math.md)'),
                            row.replace(fields[5], '[N02.wave](reading/nature.md)')]:
            with self.subTest(row=replacement), self.assertRaises(ValueError):
                check_attempts(ledger.replace(row, replacement), data, found)
        for positions in found['M01']['en'].values():
            positions.pop('M01.R2', None)
        with self.assertRaisesRegex(ValueError, 'missing lesson or exercises'):
            check_attempts(ledger, data, found)

    def test_reviewed_guide_snapshot(self):
        manifest = json.loads((READINGS/'guides.json').read_text())
        check_guides(manifest, ROOT/'src')
        manifest['en/faq.md'] = 'stale'
        with self.assertRaisesRegex(ValueError, 'en/faq.md'):
            check_guides(manifest, ROOT/'src')
        del manifest['en/faq.md']
        with self.assertRaisesRegex(ValueError, 'every guide'):
            check_guides(manifest, ROOT/'src')

    def test_no_inferred_destinations_from_editorial_prose(self):
        ledger = (READINGS/'craft.md').read_text()
        data = datasets()
        row, = [line for line in ledger.splitlines() if line.startswith('| OC01.frame |')]
        columns = row.split('|')
        for value in ['', 'OC01.frame', 'unspecified', 'L07.score L07.score']:
            columns[-2] = ' ' + value + ' '
            broken = ledger.replace(row, '|'.join(columns))
            self.assertNotEqual(ledger, broken)
            with self.subTest(value=value), self.assertRaises(ValueError):
                inspect(broken, data)

    def test_both_languages_need_each_destination(self):
        links = {}
        found = readings(datasets(), links)
        self.assertCountEqual(links['OC01.frame'],
                              ['L07.score', 'C03.draft', 'L07.proof', 'L07.start'])
        self.assertEqual(links['Omental_models.reverse'], ['mental_models.box'])
        self.assertIn('S06.stock', links['OS04.delivery'])
        for block in found['C03']['en'].values():
            block.pop('C03.draft', None)
        with self.assertRaisesRegex(ValueError, 'en OC01.frame missing destination C03.draft'):
            check_destinations(found, links)

    def test_consecutive_paste_after_merging(self):
        for sentence in ['三和四的和是七，积是十二。', 'Three and four have product twelve.']:
            with self.assertRaisesRegex(ValueError, 'blocks 66 and 67'):
                check_repeated_prose('example.md', {66: sentence, 67: ' '+sentence.replace(' ', '\n')})
            check_repeated_prose('example.md', {66: sentence, 67: '## Check', 68: sentence})

    def test_ranges_use_actual_block_positions(self):
        self.assertEqual(select('2-5,8', {2, 3, 5, 8}), {2, 3, 5, 8})
        for wrong in ['3-2', '1-8', '2-7', '2,2', '2-3,3', '2:', 'all']:
            with self.subTest(wrong=wrong), self.assertRaises(ValueError):
                select(wrong, {2, 3, 5, 8})

    def test_both_keys_and_both_locations(self):
        ledger = (READINGS/'craft.md').read_text()
        data = datasets()
        result = inspect(ledger, data)
        # Use the chapter's own question and answer boundaries. A new worked
        # example above this section changes both locations equally.
        zh, en = (data['C01'][lang][1] for lang in ('zh', 'en'))
        first, = [i for i, p in zh.items() if p.startswith('**换个条件**')]
        second, = [i for i, p in en.items() if p.startswith('**Try again**')]
        last = max(i for i in en if i > second and not en[i].startswith('**Thinking moves'))
        end = max(i for i in zh if first < i < second)
        self.assertIn('C01.R1', result['C01']['zh'][first])
        self.assertIn('C01.R2', result['C01']['en'][last])
        a, b = f'{first}-{end}', f'{second}-{last}'
        for bad in [ledger.replace('C01.R2 |', 'C01.R1 |'),
                    ledger.replace('C01.R1 | '+a, f'C01.R1 | {a}/{first}-{end-1}'),
                    ledger.replace('C01.R2 | '+b, f'C01.R2 | {second}-{last-1}'),
                    ledger.replace('C01.R1 | '+a, 'C01.R1 | '+b),
                    ledger.replace('en/craft/01-', 'en/craft/02-'),
                    ledger.replace('OC01.frame | 25-42/25-40', 'OC01.frame | 25-42/25-35')]:
            self.assertNotEqual(ledger, bad)
            with self.assertRaises(ValueError):
                inspect(bad, data)
