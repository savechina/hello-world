import json
import unittest

from check_evidence import REVIEW, LANGS, check_keys, identifiers, inventory, sources


class EvidenceTests(unittest.TestCase):
    def test_same_endpoints_allow_two_rises(self):
        from source_notes import index
        row, = [r for r in index()['M10'] if r['id'] == 'M10.velocity']
        speed = (20 + 10) / 2
        full = speed * 1
        first, second = speed * 0.5, 10 * 0.5
        self.assertNotEqual(full, first + second)
        for lang in LANGS:
            question, answer = row['reader'][lang]
            for value in (1, 20, 10, full):
                self.assertIn(f'{value:g}', question)
            self.assertNotIn(str(first + second), question)
            self.assertIn(f'(20 + 10) ÷ 2 = {speed:g}', answer)
            self.assertIn(f'15 × 0.5 = {first:g}', answer)
            self.assertIn(f'10 × 0.5 = {second:g}', answer)
            self.assertIn(str(first + second), answer)

    def test_reported_measure_and_author_goal_stay_separate_from_transfer(self):
        from source_notes import index
        recall = next(row for row in index()['C03'] if row['id'] == 'C03.interruption')
        baths = next(row for row in index()['P08'] if row['id'] == 'P08.baths')
        for i, lang in enumerate(LANGS):
            for record, slug, phrase in [
                (recall, 'craft/03-learning-and-mastery.md', ['停顿前', 'before a pause']),
                (baths, 'philosophy/08-stoicism-and-practical-wisdom.md', ['合乎自然', 'in accord with nature'])
            ]:
                passage, = [p for p in (REVIEW.parent / 'src' / lang / slug).read_text().splitlines()
                            if record['anchors'][i] in p]
                self.assertLess(passage.index(phrase[i]), passage.index(record['limits'][i]))
            self.assertRegex(recall['reader'][lang][1], r'两项|Two came before')
            self.assertRegex(baths['reader'][lang][1], r'本章另出|our examples')

    def test_ant_mill_compares_the_abstract_with_the_original_observation(self):
        from source_notes import index
        rows = {row['id']: row for row in index()['N02']}
        record = rows['N02.mill']
        self.assertIn('abstract', record['source'])
        self.assertEqual(record['url'], 'https://archive.org/download/uniquecasecircuno12schn/'
                         'uniquecasecircuno12schn.pdf#page=12')
        for lang, time, amount, stop in [('zh', '不到 12 小时', '约 30 厘米', '已停止绕圈'),
                                         ('en', 'under 12 hours', 'about 30 cm', 'Circling had stopped')]:
            path = REVIEW.parent / 'src' / lang / 'nature/02-complexity-and-emergence.md'
            body = path.read_text()
            self.assertIn('eurekamag.com/research/029/824/029824092.php', body)
            for fact in (time, amount, '1936', '1944'):
                self.assertIn(fact, body)
            self.assertNotRegex(body, r'超过 30 厘米|more than 30 cm|最后全部死亡|all died')
            self.assertIn(stop, rows['N02.catalogue']['reader'][lang][1])
            comparison = record['reader'][lang][1]
            self.assertIn('12', comparison)
            self.assertIn('24', comparison)
            self.assertRegex(comparison, '大于号|greater-than sign')

    def setUp(self):
        self.table = (REVIEW/'checks.md').read_text()
        self.slugs = json.loads((REVIEW/'edition.json').read_text())
        self.sheets = {(k,l):(REVIEW/f'{k}-{l}.md').read_text()
                       for l in LANGS for k in ('answers','retry')}

    def test_wrong_key_link_and_duplicate(self):
        for bad in [self.table.replace('answers-en.md#','answers-zh.md#',1),
                    self.table.replace('C09.R2','C08.R2'), self.table.rstrip().rsplit('\n',1)[0]]:
            with self.assertRaises(ValueError):
                check_keys(bad, self.slugs, self.sheets)

    def test_missing_rival(self):
        row, = (line for line in self.table.splitlines() if line.startswith('| M01.R2 |'))
        prefix, rival, end = row.rsplit('|', 2)
        self.assertTrue(rival.strip())
        changed = self.table.replace(row, prefix + '| |' + end, 1)
        self.assertNotEqual(changed, self.table)
        with self.assertRaisesRegex(ValueError, r'rival M01\.R2'):
            check_keys(changed, self.slugs, self.sheets)

    def test_stale_translation(self):
        for lang in LANGS:
            with self.assertRaisesRegex(ValueError, 'key'):
                check_keys(self.table, self.slugs, {**self.sheets, ('answers',lang):''})

    def test_inference_limits(self):
        rows = json.loads((REVIEW/'sources.json').read_text())
        record = next(r for r in rows if r['id'] == 'C03.transfer')
        limits = record.pop('limits')
        with self.assertRaisesRegex(ValueError, 'missing inference limits C03.transfer'):
            sources(rows)
        for bad in ([], [limits[0], ''], [limits[0], record['anchors'][1]],
                    ['两者都要从记忆中提取信息', limits[1]], limits[::-1]):
            record['limits'] = bad
            with self.subTest(bad=bad), self.assertRaisesRegex(ValueError, 'C03.transfer'):
                sources(rows)

    def test_growth_reviews_cannot_trade_sources(self):
        rows = json.loads((REVIEW/'sources.json').read_text())
        quality = next(r for r in rows if r['id'] == 'C03.quality')
        target = next(r for r in rows if r['id'] == 'C03.target')
        for key in ('source', 'url'):
            quality[key], target[key] = target[key], quality[key]
        with self.assertRaisesRegex(ValueError, 'wrong review for C03'):
            sources(rows)

    def test_financial_claims_need_their_own_limits(self):
        rows = json.loads((REVIEW/'sources.json').read_text())
        for key in ('S06.trade', 'S06.credit', 'S06.gold', 'S08.shares', 'S08.funding',
                  'S06.risk', 'S08.cycle', 'S08.cash', 'S08.inquiry'):
            record = next(r for r in rows if r['id'] == key)
            limits = record.pop('limits')
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, 'missing inference limits '+key):
                sources(rows)
            record['limits'] = limits

    def test_media_inference_limits(self):
        rows = json.loads((REVIEW/'sources.json').read_text())
        for key in ('S07.print', 'S07.lateral', 'S07.sharing', 'S07.bits'):
            record = next(r for r in rows if r['id'] == key)
            limits = record.pop('limits')
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, 'missing inference limits '+key):
                sources(rows)
            record['limits'] = limits

    def test_external_records(self):
        rows = json.loads((REVIEW/'sources.json').read_text())
        sources(rows)
        next(r for r in rows if r['id'] == 'C03')['anchors'][0] = 'missing Chinese passage'
        with self.assertRaisesRegex(ValueError, 'C03'):
            sources(rows)

    def test_all_claims_bind_two_questions_to_their_source(self):
        from check_evidence import source_digests
        rows = json.loads((REVIEW/'sources.json').read_text())
        pairs = {r['id']: r for r in rows}
        left, right = pairs['M01.frequency'], pairs['M01.weak']
        self.assertEqual(len(source_digests(rows)), 73)
        missing = left.pop('reader')
        with self.assertRaisesRegex(ValueError, 'type M01.frequency'):
            sources(rows)
        left['reader'] = missing
        for lang in LANGS:
            first, second = left['reader'][lang], right['reader'][lang]
            left['reader'][lang] = second
            with self.assertRaisesRegex(ValueError, 'duplicate ' + lang):
                sources(rows)
            left['reader'][lang] = [first[0], second[1]]
            with self.assertRaisesRegex(ValueError, 'recheck.*M01'):
                sources(rows)
            left['reader'][lang] = first
        for which in ('world_logic.mix', 'Nfr.tiles', 'M02.fisher'):
            with self.subTest(which=which), self.assertRaisesRegex(ValueError, 'recheck'):
                sources([r for r in rows if r['id'] != which])

    def test_scope(self):
        units = list(inventory())
        for lang in LANGS:
            original = [u for u in units if u['lang']==lang and u['kind']=='preservation']
            self.assertEqual(len(original),69)
            self.assertTrue(all(all(t.startswith(lang+'/') for t in u['targets']) for u in original))
            self.assertTrue(any(u['page']==lang+'/world_logic.md' and u['kind']=='passage'
                                for u in units))
        self.assertEqual(identifiers('https://doi.org/10.1002/ejsp.674'),
                         identifiers('Lally DOI 10.1002/ejsp.674.'))


class CitationDifferenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import csv
        from check_evidence import check_differences
        cls.records = json.loads((REVIEW/'sources.json').read_text())
        cls.check = staticmethod(check_differences)
        cls.units = list(inventory())
        with (REVIEW/'citations.tsv').open(newline='') as ledger:
            cls.rows = list(csv.DictReader(ledger, delimiter='\t'))

    def test_missing_or_repeated_occurrence(self):
        for rows in (self.rows[1:], self.rows + self.rows[:1]):
            with self.assertRaisesRegex(ValueError, 'inventory drift'):
                self.check(rows, self.units, self.records)

    def test_original_title_is_matched_in_its_own_language(self):
        differing = [r for r in self.rows if r.get('old_source_en')]
        self.assertTrue(differing)
        self.check(self.rows, self.units, self.records)
        changed = [dict(r, old_source_en='') for r in self.rows]
        with self.assertRaisesRegex(ValueError, 'inventory drift'):
            self.check(changed, self.units, self.records)

    def test_missing_english_source(self):
        row = next(r for r in self.rows if r['group'] == 'restored')
        units = [u for u in self.units if not (u['kind'] == 'citation' and
                 u['page'] == 'en/'+row['candidate'] and u['source'] == row['current_source'])]
        with self.assertRaisesRegex(ValueError, 'missing citation'):
            self.check(self.rows, units, self.records)

    def test_different_paper_cannot_count_as_restoration(self):
        rows = [dict(r, group='restored') if r['group'] == 'related' else r for r in self.rows]
        with self.assertRaisesRegex(ValueError, 'restored identifier'):
            self.check(rows, self.units, self.records)

    def test_no_restoration_without_evidence(self):
        with self.assertRaisesRegex(ValueError, 'missing restoration record'):
            self.check(self.rows, self.units, [])

    def test_wrong_section_and_missing_reason(self):
        for field in ('zh', 'en', 'reason'):
            changed = [dict(self.rows[0], **{field: ''}), *self.rows[1:]]
            with self.assertRaisesRegex(ValueError, 'topic|disposition'):
                self.check(changed, self.units, self.records)

    def test_related_source_is_not_retained(self):
        rows = [dict(r, action='retain') if r['group'] == 'related' else r for r in self.rows]
        with self.assertRaisesRegex(ValueError, 'inconsistent disposition'):
            self.check(rows, self.units, self.records)

    def test_exact_book_reference_elsewhere_is_insufficient(self):
        from check_evidence import check_exact, ledger_rows
        rows = ledger_rows('exact-citations.tsv')
        with self.assertRaisesRegex(ValueError, 'exact citation destination'):
            check_exact([dict(rows[0], destination='life/frontier.md'), *rows[1:]], self.units)
        with self.assertRaisesRegex(ValueError, 'missing exact'):
            check_exact(rows[1:], self.units)
