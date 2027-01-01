"""Do not count a citation as proof of correctness or a migration decision."""
from copy import deepcopy
import unittest

from attributions import bibliography, check_timelines, evidence_index, inspect, locate, trace_context
from check_evidence import REVIEW
from check_reading import datasets, readings


class AttributionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data, cls.links = datasets(), {}
        cls.found = readings(cls.data, cls.links)
        cls.old = bibliography(cls.data)
        cls.items = evidence_index(cls.data, cls.found)
        cls.ledger = (REVIEW / 'attributions.md').read_text()

    def check(self, ledger):
        return inspect(ledger, self.data, self.links, self.old, self.items)

    def test_trace_rejects_ambiguous_target_missing_translation_or_unknown_role(self):
        claim = dict(id='Nfr.chain', trace=[dict(zh='一次观测', en='one reading', role='reported')])
        rows = {1:'First try. Just one reading.', 8:'## Sources', 9:'one reading'}
        step, = trace_context(claim, 'en', rows)
        self.assertEqual((step['block'], step['text']), (1, 'Just one reading.'))
        for extra in ({1:'## one reading'}, {3:'one reading'}, {1:'one reading plus one reading'}):
            with self.assertRaisesRegex(ValueError, 'Nfr.chain'):
                trace_context(claim, 'en', rows | extra)
        for step in (dict(en='one reading', role='reported'),
                     dict(en='one reading', zh='一次观测', role='verified')):
            with self.assertRaisesRegex(ValueError, 'Nfr.chain'):
                trace_context(dict(id=claim['id'], trace=[step]), 'en', rows)

    def test_citations_cannot_lose_their_steps_or_double_count_one_sentence(self):
        rows = {1:'A test of an idea.'}
        for trace in ({}, {'trace': []}):
            with self.subTest(trace=trace), self.assertRaisesRegex(ValueError, 'empty trace'):
                trace_context(dict(id='Nfr.test', **trace), 'en', rows)
        steps = [dict(zh='检验', en='test', role='reported'),
                 dict(zh='想法', en='idea', role='application')]
        with self.assertRaisesRegex(ValueError, 'repeated reasoning step'):
            trace_context(dict(id='Nfr.test', trace=steps), 'en', rows)

    def test_a_longer_excerpt_cannot_reuse_a_claim_as_a_separate_step(self):
        rows = {1: 'One score. The reported mean. Our example.'}
        first = dict(zh='成绩和平均分', en='score. The reported', role='reported')
        other = dict(zh='试题', en='example', role='application')
        for phrase in ('mean', 'mean. Our example'):
            second = dict(other, en=phrase)
            for steps in ([first, second], [second, first]):
                with self.subTest(steps=steps), self.assertRaisesRegex(ValueError, 'repeated reasoning step'):
                    trace_context(dict(id='M02.test', trace=steps), 'en', rows)
        steps = trace_context(dict(id='M02.test', trace=[first, other]), 'en', rows)
        self.assertEqual([s['text'] for s in steps], ['One score. The reported mean.', 'Our example.'])

    def test_translations_must_use_the_same_topic_for_each_step(self):
        record = dict(id='S08.test', anchors=['计息', 'interest'], limits=['按年', 'annual'],
                      check='check', url='https://example.org', boundary='scope',
                      trace=[dict(zh='换序', en='reorder', role='calculation')])
        data = {'S08': {'zh': ('zh/page', {4:'按年计息', 5:'换序计算'}),
                        'en': ('en/page', {4:'annual interest', 7:'reorder the calculation'})}}
        found = {'S08': {'zh': {4:{'S08.terms':1}, 5:{'S08.formula':1}},
                         'en': {4:{'S08.terms':1}, 7:{'S08.formula':1}}}}
        item = locate(record, data, found)
        self.assertEqual(item['scope'], 'S08.terms')
        self.assertEqual(item['trace']['en'][0]['scope'], 'S08.formula')
        for wrong in ({'S08.compound':1}, {'label':1}):
            found['S08']['en'][7] = wrong
            with self.subTest(topic=wrong), self.assertRaisesRegex(ValueError, 'step 1 unaligned topics'):
                locate(record, data, found)

    def test_evidence_can_require_more_than_the_paragraph_with_the_link(self):
        for lang in ('zh', 'en'):
            chain = self.items['L02.median']['trace'][lang]
            self.assertLess(chain[0]['block'], self.items['L02.median']['position'][lang])
            self.assertIn('39', ''.join(step['text'] for step in chain if step['role']=='reported'))
            self.assertIn('84', ''.join(step['text'] for step in chain if step['role']=='limit'))
            trade = self.items['S04']['trace'][lang]
            self.assertTrue(any(step['role']=='application' and '29' in step['text'] for step in trade))

    def test_history_table_separates_the_fact_and_our_followup(self):
        for lang in ('zh', 'en'):
            trace = self.items['S07.telegraph']['trace'][lang]
            self.assertEqual([step['role'] for step in trace], ['reported', 'application'])
            self.assertIn('1844', trace[0]['text'])
            self.assertNotRegex(trace[0]['text'], '[？?]')
            self.assertRegex(trace[1]['text'], '数纸带|Count the tapes')
            cells = self.items['S06.jiaozi']['trace'][lang]
            self.assertEqual([step['role'] for step in cells], ['reported', 'limit'])

    def test_table_cues_must_cover_complete_cells_in_the_same_row(self):
        text = ('| Date | Evidence | Open |\n|---|---|---|\n'
                '| 1844 | Send [note](a.md) | Understood? |\n'
                '| 1876 | A \\| B | Present? |')
        def lookup(first, second):
            record = dict(id='S07.x', trace=[
                dict(role='reported', unit='cells', en=first, zh='甲'),
                dict(role='limit', unit='cells', en=second, zh='乙')])
            return trace_context(record, 'en', {2:text})
        cue = '1844 | Send [note](a.md)'
        self.assertEqual(lookup(cue, 'Understood?')[0]['text'], cue)
        self.assertEqual(lookup('1876 | A \\| B', 'Present?')[1]['text'], 'Present?')
        for a,b in [(cue, 'Present?'), (cue[1:], 'Understood?'), ('1844', 'Understood?'),
                    ('B', 'Present?'), ('Date | Evidence', 'Open'), (cue, 'Understood')]:
            with self.assertRaisesRegex(ValueError, 'S07.x'):
                lookup(a,b)

    def test_shared_timeline_date_is_not_shared_evidence(self):
        for lang, author1, author2 in [('zh', '罗瑟', '图灵'), ('en', 'Rosser', 'Turing')]:
            first = self.items['M09.incomplete']['trace'][lang][0]
            second, = self.items['M09.machine']['trace'][lang]
            self.assertIn(author1, first['text'])
            self.assertNotIn(author2, first['text'])
            self.assertIn(author2, second['text'])
            self.assertNotIn(author1, second['text'])
            self.assertEqual(first['block'], second['block'])
            self.assertEqual(first['date'], second['date'])
            self.assertLess(first['end'], second['start'])
            line = self.data['M09'][lang][1][first['block']]
            for item in first, second:
                self.assertEqual(line[item['date_start']:item['date_end']], item['date'])
                self.assertEqual(line[item['start']:item['end']], item['text'])

    def test_new_dates_and_each_half_of_a_shared_date_need_sources(self):
        for code, key in (('M06', 'M06.date'), ('M06', 'M06.text'), ('M09', 'M09.names'),
                          ('M09', 'M09.mohists'), ('M08', 'M08.cad'), ('M07', 'M07.ratio')):
            records = dict(self.items)
            del records[key]
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, 'missing source'):
                check_timelines({code:self.data[code]}, records)
        data = deepcopy({'S01':self.data['S01']})
        units = data['S01']['en'][1]
        n, = [n for n, t in units.items() if '\ntimeline\n' in t]
        units[n] = units[n].rstrip(chr(96)) + '    2001 : Another book\n' + chr(96)*3
        with self.assertRaisesRegex(ValueError, 'Another book'):
            check_timelines(data, self.items)

    def test_date_sharing_does_not_make_two_claims_interchangeable(self):
        keys = ['M09.names', 'M09.mohists']
        records = dict(self.items)
        first, second = [deepcopy(records[k]) for k in keys]
        a, b = [item['trace']['en'] for item in (first, second)]
        a[0], b[0] = b[0], a[0]
        records.update(zip(keys, [first, second]))
        with self.assertRaisesRegex(ValueError, 'unaligned timeline'):
            check_timelines({'M09':self.data['M09']}, records)

    def test_clock_examples_are_not_dated_findings(self):
        check_timelines({c:self.data[c] for c in ('N01', 'P01')}, {})
        data = deepcopy({'P01':self.data['P01']})
        units = data['P01']['zh'][1]
        n, = [n for n, t in units.items() if '\ntimeline\n' in t]
        units[n] = units[n].replace('第4分钟', '1999')
        with self.assertRaisesRegex(ValueError, '1999'):
            check_timelines(data, {})

    def test_full_timeline_line_still_required_with_a_selected_part(self):
        event = 'Late 17th century :  Newton  :  Leibniz'
        body = '~~~mermaid\ntimeline\n    '+event+'\n~~~'
        body = body.replace('~~~', chr(96)*3)
        def lookup(part, cue=event, text=body):
            step = dict(role='reported', unit='event', part=part, en=cue, zh='牛顿')
            return trace_context(dict(id='M12.x', trace=[step]), 'en', {1:text})
        step, = lookup(2)
        self.assertEqual(step['text'], 'Leibniz')
        self.assertEqual(body[step['date_start']:step['date_end']], 'Late 17th century')
        self.assertEqual(body[step['start']:step['end']], 'Leibniz')
        for part in (None, 0, 3, '2', True, -1):
            with self.assertRaisesRegex(ValueError, 'M12.x'):
                lookup(part)
        for cue in (event.split(' :')[0], 'Newton', 'Leibniz', '17th century :  Newton  :  Leibniz'):
            with self.assertRaisesRegex(ValueError, 'M12.x'):
                lookup(1, cue)
        for label in ('title Late 17th century', 'undated', 'title'):
            with self.assertRaisesRegex(ValueError, 'M12.x'):
                lookup(1, event.replace('Late 17th century', label),
                       body.replace('Late 17th century', label))

    def test_timeline_dates_cannot_migrate_to_prose_or_other_code(self):
        event = '2009 : Publication'
        text = '```mermaid\ntimeline\n    2001 : Article\n    '+event+'\n```'
        def lookup(cue, body):
            step = dict(role='reported', unit='event', en=cue, zh='出版')
            return trace_context(dict(id='L01.x', trace=[step]), 'en', {1:body})
        self.assertEqual(lookup(event, text)[0]['text'], event)
        for cue, body in [('2009', text), (event, event), (event, text.replace('timeline','graph TD')),
                          (event, text.replace('mermaid', 'text')), (event, text[:-3])]:
            with self.assertRaisesRegex(ValueError, 'L01.x'):
                lookup(cue, body)
        for lang in ('zh', 'en'):
            step, = self.items['L01.immunity']['trace'][lang]
            self.assertIn('2009', step['text'])
            self.assertNotIn('2001', step['text'])

    def test_short_and_complete_quotations_point_to_the_same_words(self):
        for name, item in self.items.items():
            for i, lang in enumerate(('zh', 'en')):
                page = self.data[name.split('.')[0]][lang][1]
                full = page[item['position'][lang]]
                short = item['excerpt'][lang]
                self.assertTrue(all(s in full for s in short.split('\n[…]\n')), name)
                for kind, text in [('full', full), ('short', short)]:
                    pair = item['cues'][lang][kind]
                    self.assertEqual([text[a:b] for a, b in pair],
                                     [item['anchors'][i], item['limits'][i]], (name, lang, kind))
        for lang in ('zh', 'en'):
            self.assertNotIn('1763', self.items['M01.huygens']['excerpt'][lang])
            self.assertNotIn('GNoME', self.items['Mfr.geometry']['excerpt'][lang])
            self.assertNotIn('GNoME', self.items['Mfr.search']['excerpt'][lang])
            self.assertNotIn('Bastounis', self.items['Pfr.alpha']['excerpt'][lang])
            self.assertNotIn('10733', self.items['glossary.theory']['excerpt'][lang])

    def test_preserve_languages_separately(self):
        rows = self.check(self.ledger)
        self.assertEqual(len(rows), 183)
        self.assertIn('周髀', rows['M06-1']['original']['zh'])
        self.assertIn('Zhou Bi', rows['M06-1']['original']['en'])
        self.assertEqual(rows['N06-4']['action'], 'omit')
        self.assertNotEqual(rows['N06-4']['original'], rows['N06-4']['work'])
        self.assertEqual(rows['P07-4']['code'], 'P02')
        self.assertIn('P02.argument', rows['P07-4']['items'])

    def test_mindware_example_leads_back_to_the_book_and_author_interview(self):
        row = self.check(self.ledger)['P04-2']
        self.assertEqual(row['code'], 'C04')
        self.assertEqual(row['items'], ['C04.purposeful', 'C04.guidance'])
        for lang in ('zh', 'en'):
            self.assertIn('Peak: Secrets from the New Science of Expertise', row['work'][lang])
        self.assertIn('an-interview-with-anders-ericsson-robert-pool', self.items['C04.purposeful']['url'])
        self.assertNotEqual(self.items['C04.guidance']['url'], self.items['C04.purposeful']['url'])

    def test_missing_repeated_foreign_or_repointed_rows_fail(self):
        line = next(s for s in self.ledger.splitlines() if s.startswith('| [M01-1]'))
        for other in ('', line+'\n'+line, line.replace('OM01.limit', 'OM02.history'),
                      line.replace('M01.bound', 'M01.weak'), line.replace('原条目', '修订'),
                      line.replace('en/math/', 'zh/math/'), line.replace('Snell', 'Smith'),
                      line.replace('https://', 'https://other.invalid/'),
                      line.replace('[M01.proof]', '[M01.weak]')):
            with self.subTest(changed=other), self.assertRaises(ValueError):
                self.check(self.ledger.replace(line, other))

    def test_timeline_is_fallback_and_bibliography_is_never_prose(self):
        data = {'Mfr': {'zh': ('zh/page', {4:'text limit', 5:'## 来源', 6:'text limit'}),
                        'en': ('en/page', {3:'text limit', 6:'## Sources', 8:'text limit'})}}
        found = {'Mfr': {'zh': {4:{'Mfr.x':1}}, 'en': {3:{'Mfr.x':1}}}}
        fact = dict(id='Mfr.fact', anchors=['text']*2, limits=['limit']*2,
                    trace=[dict(zh='text', en='text', role='reported')],
                    url='https://example.org', check='source', boundary='scope')
        self.assertEqual(locate(fact, data, found)['position'], {'zh':4, 'en':3})
        data['Mfr']['en'][1][3] = 'text'
        with self.assertRaisesRegex(ValueError, 'en/page'):
            locate(fact, data, found)
        pos = self.items['M07.ratio']['position']['zh']
        self.assertFalse(self.data['M07']['zh'][1][pos].startswith('```'))
        pos = self.items['M12.kepler']['position']['en']
        self.assertTrue(self.data['M12']['en'][1][pos].startswith('```mermaid'))

    def test_each_language_must_justify_the_same_scope(self):
        data = {'M01': {l: (l+'/page', {8:'text limit'}) for l in ('en','zh')}}
        found = {'M01': {'zh': {8:{'M01.one':1}}, 'en': {8:{'M01.two':1}}}}
        row = dict(id='M01.fact', anchors=['text']*2, limits=['limit']*2,
                   trace=[dict(zh='text', en='text', role='reported')])
        with self.assertRaisesRegex(ValueError, 'unaligned'):
            locate(row, data, found)
        duplicate = deepcopy(data)
        duplicate['M01']['en'][1][15] = 'text limit'
        with self.assertRaisesRegex(ValueError, 'ambiguous'):
            locate(row, duplicate, found)

