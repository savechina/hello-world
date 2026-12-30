"""Exercise differences that page-wide text search cannot distinguish."""
import unittest

from early_passages import bind_splits, check_destinations, trace, verbatim


class EarlyPassages(unittest.TestCase):
    def setUp(self):
        self.early = {}
        self.pages = {}
        self.locs = {}
        for lang in ('zh', 'en'):
            self.early[lang+'/A'] = {1: '# Intro', 2: 'same', 3: 'formerly'}
            self.pages[lang+'/B'] = dict(
                blocks={1: '# A title', 2: 'now', 3: 'same', 4: 'unrelated'},
                index={'B.g': [1, 2, 3], 'B.h': [4]})
            self.locs[lang] = {'B.g': {'A': [1, 2, 3]}, 'B.h': {}}

    def run_case(self, lines):
        return trace(self.early, self.pages, self.locs,
                     ['page\tearly\tscope\tcurrent\treason']+lines)

    def test_additional_destination_needs_own_prose_in_both_languages(self):
        meta = ['source\tbefore\tscope\tnow\treason']
        row = 'A\t3\tB.h\t4\t补回后半段的求和与选点。'
        data = {'B': {l: ('B.md', {2:'text', 3:'# Title', 4:'math'}) for l in self.locs}}
        table = {'B': {l: {2:{'B.g'}, 3:{'B.h'}, 4:{'B.h'}} for l in self.locs}}
        allowed = {(l+'/A', i): scopes for l in self.locs for i, scopes in
                   [(2, {'B.g'}), (3, {'B.g','B.h'})]}

        def apply(lines):
            hits = self.run_case(['A\t3\tB.g\t2\t补回原文中缺失的假设。'])
            bind_splits(hits, table, data, allowed, original=False, ledger=meta+lines)
            return hits

        self.assertEqual(apply([row])['zh/A'][3]['also'][0]['now'], [4])
        for case in [[], [row, row], [row.replace('B.h\t4','B.g\t2')],
                     [row.replace('B.h\t4','B.h\t3')], [row.replace('B.h\t4','B.h\t2')],
                     [row.replace('3\tB.h\t4','3/-\tB.h\t4/-')]]:
            with self.subTest(case=case), self.assertRaises(ValueError):
                apply(case)

    def test_deleting_a_whole_pages_explanations_is_detected(self):
        for lang in self.locs:
            self.early[lang+'/C'] = {1:'another draft'}
            self.locs[lang]['B.h']['C'] = [1]
        with self.assertRaisesRegex(ValueError, r'read changed early blocks \w+/C \[1\]'):
            self.run_case(['A\t3\tB.g\t2\t重新查了没有说明的条件。'])

    def test_both_languages_and_moved_example(self):
        result = self.run_case(['A\t3\tB.g\t2\t重新查了没有说明的条件。'])
        for page in result.values():
            self.assertEqual(page[1], dict(kind='label'))
            self.assertEqual(page[2], dict(kind='exact', now=[3], scope='B.g'))
            self.assertEqual(page[3]['now'], [2])

    def test_missing_or_repeated_explanations(self):
        line = 'A\t3\tB.g\t2\t重新查了没有说明的条件。'
        for edit in ([], [line, line], [line.replace('3\tB.g\t2', '3/-\tB.g\t2/-')],
                     [line.replace('3\tB.g', '2,3\tB.g')], [line.rsplit('\t', 1)[0]+'\t']):
            with self.subTest(edit=edit), self.assertRaises(ValueError):
                self.run_case(edit)

    def test_cannot_target_only_a_heading_or_another_scope(self):
        for target in ('1', '4', '1-4', '2/4', '2/-', '2/2/2'):
            with self.subTest(target=target), self.assertRaises(ValueError):
                self.run_case([f'A\t3\tB.g\t{target}\t重新查了没有说明的条件。'])

    def test_repeated_introduction_does_not_stand_for_another_formula(self):
        data = {'zh/A': {1:'thus', 2:'$$a$$', 3:'thus', 4:'$$b$$'}}
        scopes = {'zh': {'A.b': {'A': [1, 2, 3, 4]}}}
        page = {'zh/A': dict(blocks={1:'thus', 2:'$$b$$'}, index={'A.b':[1, 2]})}
        result = verbatim(data, page, scopes)['zh/A']
        self.assertEqual(result[1]['kind'], 'changed')
        self.assertEqual(result[3]['now'], [1])
        data['zh/A'][3] = data['zh/A'][4] = 'twice'
        page['zh/A']['blocks'][1] = 'twice'
        result = verbatim(data, page, scopes)['zh/A']
        self.assertEqual(result[3]['kind'], 'exact')
        self.assertEqual(result[4]['kind'], 'changed')

    def test_link_may_move_to_another_paragraph_on_the_same_page(self):
        old = {'zh/A': {1: '[计时](../life/07.md#旧)', 2: '[记录](../life/07.md)'}}
        pages = {'zh/A': dict(blocks={3: '[复查](../life/./07.md#新)'})}
        self.assertEqual(check_destinations(old, pages), {'zh': 1})

    def test_same_label_another_language_or_code_sample_cannot_restore_a_route(self):
        old = {'zh/A': {2: '[协作](07.md)'}}
        pages = {'en/A': dict(blocks={1: '[Team](07.md)'}),
                 'zh/B': dict(blocks={2: '[协作](07.md)'}),
                 'zh/A': dict(blocks={2: '[协作](01.md)'})}
        for wrong in ('`[协作](07.md)`', '![协作](07.md)', '[协作](https://example.com/07.md)'):
            pages['zh/A']['blocks'][3] = wrong
            with self.subTest(wrong=wrong), self.assertRaisesRegex(ValueError, 'zh/A.*#2 → 07.md'):
                check_destinations(old, pages)
