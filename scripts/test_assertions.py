"""A citation beside a worked example cannot verify all its individual steps."""
import unittest

from assertions import cue_positions, excerpt, fragments, inspect_units, review_units, route_index, spans


class AssertionChecks(unittest.TestCase):
    def test_exact_figure_belongs_to_the_step_in_each_language(self):
        key = 'Mfr.figure'
        url = 'https://example.org/proof(v3).pdf#page=14'
        link = dict(at=1, zh='图', en='Figure', url=url, why='Check page 14')
        expected = {key: dict(url='https://example.org/abstract', inline=[link],
                              trace={l:[dict(role='reported', block=4)] for l in ('zh', 'en')})}
        def pair(lang):
            row = dict(code='Mfr', edition='merged', lang=lang, block=4, merged=['Mfr.first'])
            return [dict(row, text='See the figures.', cues={'anchors':[key], 'limits':[key]}),
                    dict(row, text=f"[{link[lang]}]({url})", cues={},
                         related=[dict(id=key, step=1, role='reported')])]
        a, b = pair('en')
        zh = pair('zh')
        inspect_units(zh + [a, b], expected)
        for change in ('', b['text'].replace('14', '15'), b['text'].replace('Figure', 'Table'),
                       b['text']*2):
            with self.subTest(change=change), self.assertRaisesRegex(ValueError, 'inline source'):
                inspect_units(zh + [a, dict(b, text=change)], expected)
        with self.assertRaisesRegex(ValueError, 'unbound'):
            inspect_units(zh + [dict(a, text=b['text']), dict(b, text=a['text'])], expected)
        with self.assertRaisesRegex(ValueError, 'alternate destination'):
            inspect_units(zh + [a, b], {key: dict(expected[key], inline=[dict(link, why='')])})

    def test_further_reading_needs_parity_and_cannot_rescue_a_link_in_prose(self):
        row = dict(edition='merged', code='world_logic', block=5, merged=['world_logic.return'],
                   text='- [Paper](https://example.org)', reading_list=True, cues={})
        a, b = dict(row, lang='zh'), dict(row, lang='en')
        inspect_units([a, b], {})
        with self.assertRaisesRegex(ValueError, 'unpaired further'):
            inspect_units([a, dict(b, code='Pfr')], {})
        with self.assertRaisesRegex(ValueError, 'unbound'):
            inspect_units([a, b, dict(a, reading_list=False)], {})

    def test_exact_words_need_the_right_block_even_within_a_reviewed_group(self):
        wording = 'The endpoints bound all the sums in this particular example.'
        shared = dict(text=wording, lang='en', cues={}, merged=['M13.a', 'M13.b'])
        now = dict(shared, edition='merged', code='M13', block=42)
        hit = dict(kind='revised', scope='M13.a', now=[33, 34])
        old = dict(shared, edition='original', code='OM13', block=94, to_blocks=hit)
        with self.assertRaisesRegex(ValueError, 'OM13:94'):
            inspect_units([old, now], {})
        hit['also'] = [dict(scope='M13.b', now=[42])]
        inspect_units([old, now], {})
        incoming = route_index({'original': {'en/OM13': {94: hit}}})
        self.assertEqual(incoming['en', 'M13', 42], [dict(edition='original', code='OM13',
                         block=94, scope='M13.b', kind='additional')])
        self.assertNotIn(('zh', 'M13', 42), incoming)

    def test_preserved_sentence_must_be_reachable_from_each_edition(self):
        common = dict(lang='zh', text='多出的两元五角来自第一年利息的百分之五。', cues={})
        old = dict(common, edition='original', code='OS02', block=94,
                   merged=['S08.terms', 'S08.compound'])
        early = dict(common, edition='early', code='S08', block=66, merged=['S08.compound'])
        now = dict(common, edition='merged', code='S08', block=89, merged=['S08.compound'])
        inspect_units([old, early, now], {})
        for origin in (old, early):
            with self.subTest(origin=origin['edition']), self.assertRaisesRegex(
                    ValueError, origin['edition'] + r' zh/.+ → S08:89'):
                inspect_units([{**origin, 'merged':['S08.terms']}, now], {})

    def test_repeated_or_translated_text_does_not_select_a_unique_destination(self):
        text = 'A new reader should try the instructions without help.'
        old = dict(lang='en', text=text, cues={}, edition='original', code='OL05',
                   block=100, merged=['L05.note'])
        now = dict(old, edition='merged', code='L05', block=69, merged=['L05.feedback'])
        with self.assertRaisesRegex(ValueError, 'original en/OL05:100'):
            inspect_units([now, old], {})
        inspect_units([old, now, dict(now, block=75)], {})
        inspect_units([old, now, dict(old, block=88)], {})
        inspect_units([old, dict(now, lang='zh')], {})
        inspect_units([old, dict(now, text=text.replace('without', 'with'))], {})

    def check_breaks(self, expected):
        body = ''.join(expected)
        self.assertEqual([body[a:b] for a, b in spans(body)], expected)

    def test_linked_titles_and_worksheet_questions_keep_their_destinations(self):
        self.check_breaks(['[用棋子试一次。](learning_path.md#queue-board) ', '换个地方。'])
        self.check_breaks(['- [What is missing?](a.md) ', 'Check the denominator.'])
        self.check_breaks(['[Q. Li et al. Which count?](https://a.test/2(1)) ', 'Follow up.'])
        self.check_breaks(['Look up [X. Y. A question? Part 2](b.md) in the index. ', 'Next.'])
        self.check_breaks(['引用[哪里出了错？](err.md)，请附上页码。', '再读。'])
        self.check_breaks(['**[Turn over.](cards.md)** ', 'Try again.'])
        self.check_breaks(['[每张卡](cards.md)有几面？', '[再查。](check.md)'])

    def test_decimal_formula_link_and_question(self):
        self.check_breaks(['1. At 9.8 m/s, $v(t)=9.8t$. ', 'Compare [a report](https://a.test/3.1(a)). ',
                           'Why?\n', '2. Ask Dr. Z. Smith.'])
        self.check_breaks(['观察有没有变化？', '他答“差 1.25。”', '只看[原记录](https://a.test/1.1)还不够。'])
        self.check_breaks(['First [point](../page.md#where). ', 'Second!'])
        self.check_breaks(['Start with Table I. ', 'Page 247 has another count. ',
                           'Check group A. ', 'Then consult A. Smith.'])
        self.check_breaks(['**Your estimate?** ', 'A thermometer reads 21 °C. ', 'Try again.'])
        self.check_breaks(['先想一想。', '**看清了吗？**', '选一个。'])
        self.check_breaks(['**Try it.** ', '![A diagram. What changed?](../img/a.svg)'])
        self.check_breaks([r'$$a. b$$'])
        self.check_breaks(['| 这项变了吗？ | 是。 |\n', '| 再查。 | 1.23 |'])
        self.check_breaks(['\x60\x60\x60mermaid\ngraph LR\n A --> B\n\x60\x60\x60'])

    def test_timeline_events_and_nonadjacent_prose_keep_their_own_sources(self):
        lines = ['\x60\x60\x60mermaid\n', 'timeline\n', ' title Short History\n',
                 '  1654 : Letters\n', '  1657 : Huygens : Games.\n',
                 '  1763 : Bayes\n', '\x60\x60\x60']
        self.check_breaks(lines)
        row = dict(id='M01.huygens', anchors=['惠更斯','Huygens'], limits=['1657','1657'])
        self.assertEqual(excerpt(row, ''.join(lines), 1), '1657 : Huygens : Games.')
        parts = list(fragments(''.join(lines), [row], 'en'))
        self.assertEqual([p[2] for p in parts if p[3]], [lines[4]])
        body = '先查表。1657 年有一本新书。下一本谈的是别的问题。惠更斯写了前一本。'
        self.assertEqual(excerpt(row, body, 0), '1657 年有一本新书。\n[…]\n惠更斯写了前一本。')
        self.assertEqual(''.join(p[2] for p in fragments(body, [row], 'zh')), body)

    def test_hours_quotations_and_inline_markers_keep_their_scope(self):
        self.check_breaks(['在《为什么建模？》里读到一段话。', '明天也要等吗？'])
        self.check_breaks(['试读《几点出发？》？', '换一个问题。'])
        self.check_breaks(['From 6 a.m. to noon. ', 'By 9 p.m. ', 'Next day.'])
        self.check_breaks(['At 4:30 p.m. the magazine editor called. ', 'Check tomorrow.'])
        self.check_breaks(['Link “Is eight late?” to the rule. ', 'Test both.'])
        self.check_breaks(['When you ask "Who?", wait. ', 'He said “Why?” ', 'They left.'])
        self.check_breaks(['我问“谁来接班？”，却一直没收到回信。', '再问一次。'])
        self.check_breaks(['*图里有两个面。*', '另画一面。'])
        self.check_breaks(['<span id="desk">**Two books?**</span> ', 'Try a card.'])
        self.check_breaks(['<span id="trial">First.</span> ', 'Next.'])
        self.check_breaks(['<span id="trial">第一轮。</span>', '再来。'])

    def test_diagram_labels_and_litres_are_not_author_initials(self):
        self.check_breaks(['10% in A and 50% in B. ', 'The alert rates differ.'])
        self.check_breaks(['Start from O. ', 'Draw a radius to P. ', 'Try a second one.'])
        self.check_breaks(['Use plan A. ', 'A tank holds 3 L. ', 'Net inflow changes.'])
        self.check_breaks(['See R. A. Radford. ', 'A. Smith cited the U.S. Army.'])
        self.check_breaks(['- Awang, L. A., Yusop, F. D., et al.'])

    def test_do_not_extend_evidence_to_other_claims_or_other_answer(self):
        body = '一次检测。十人中五人。只算当天。\n另一次也只算当天。'
        row = {'id':'N02.abc', 'anchors':['十人','ten'], 'limits':['只算当天','one day']}
        pieces = list(fragments(body, [row], 'zh'))
        self.assertEqual([p[3] for p in pieces],
                         [{}, {'anchors':['N02.abc']}, {'limits':['N02.abc']}, {}])
        self.assertEqual(excerpt(row, body, 0), '十人中五人。只算当天。')
        with self.assertRaisesRegex(ValueError, 'N02.abc'):
            list(fragments(body, [row], 'en'))

    def test_date_must_be_in_the_text_not_just_a_filename_or_attribute(self):
        body = '<span id="2022">[2022](https://example.org/review-2022)</span> 回顾。'
        start = body.index('[2022]') + 1
        self.assertEqual(cue_positions(body, '2022'), [(start, start+4)])
        self.assertFalse(cue_positions(body.replace('[2022]', '[年度]'), '2022'))
        self.assertFalse(cue_positions('See [a list](archive(2022).md).', '2022'))
        self.assertTrue(cue_positions('Check [2022](a.md) as well.', '[2022](a.md) as well.'))
        self.assertFalse(cue_positions('### 历年 {#2022}', '2022'))
        tags = '<span id="2022"></span>'
        self.assertFalse(cue_positions(tags + 'Next', tags))
        self.assertEqual(cue_positions(tags + 'Next', tags + 'N'), [(0, len(tags)+1)])

    def test_related_step_is_not_a_citation_or_a_verdict_on_the_previous_text(self):
        data = {code:{'en': ('en/page', {1:'First. Next.', 2:'Here only.'})}
                for code in ('C02', 'OC02')}
        groups = {code:{'en':{n:[code+'.why'] for n in (1, 2)}} for code in data}
        entry = dict(id='C02.a', position={'en':2}, anchors=['','Here'], limits=['','only'],
                     trace={'en':[dict(block=1, start=7, end=11, role='application')]})
        rows = list(review_units(data, groups, {'OC02.why':['C02.why']}, {'C02.why':'-'},
                                 {'C02.a':entry}, {'en/C02':data['C02']['en'][1]}, {}))
        marked, = [r for r in rows if r['related']]
        self.assertEqual(marked['text'], 'Next.')
        self.assertEqual(marked['edition'], 'merged')
        self.assertEqual(marked['related'], [{'id':'C02.a', 'step':1, 'role':'application'}])
        self.assertEqual(marked['cues'], {})
        self.assertEqual(marked['assertion_review'], 'OPEN')

    def test_cell_roles_keep_offsets_without_splitting_the_history_row(self):
        fact, question = '1844 | Morse', 'Did he understand?'
        text = f'| Date | Event | Unknown |\n|---|---|---|\n| {fact} | {question} |'
        data = {'S07': {'en': ('en/history', {1:text})}}
        groups = {'S07': {'en': {1:['S07.dates']}}}
        steps = [dict(unit='cells', role=role, block=1, start=text.index(cue),
                      end=text.index(cue)+len(cue))
                 for role,cue in [('reported',fact), ('limit',question)]]
        record = dict(id='S07.x', position={'en':1}, anchors=['',fact],
                      limits=['',question], trace={'en':steps})
        rows = list(review_units(data, groups, {}, {'S07.dates':'-'}, {'S07.x':record},
                                 {'en/S07':{1:text}}, {}))
        row, = [r for r in rows if r['related']]
        self.assertEqual(row['text'], f'| {fact} | {question} |')
        self.assertEqual([(r['role'],text[r['start']:r['end']]) for r in row['related']],
                         [('reported',fact), ('limit',question)])
        self.assertEqual(row['independent'], 'OPEN')

    def test_bilingual_steps_can_span_different_numbers_of_sentences(self):
        key = 'M13.sum'
        cue = {'anchors':[key], 'limits':[key]}
        step = dict(id=key, role='calculation', step=1)
        def row(lang, n, *, cues=cue, current=step):
            return dict(edition='merged', code='M13', lang=lang, text='review',
                        block=n, merged=['M13.sum'], cues=cues, related=[current])
        expected = {key:dict(trace={lang:[dict(role='calculation', block=n)]
                                   for lang, n in [('zh',3), ('en',5)]})}
        pieces = [row('zh',3), row('en',5), row('en',5,cues={})]
        inspect_units(pieces, expected)
        for change in (dict(related=[]), dict(block=6), dict(related=[dict(step, step=2)]),
                       dict(related=[dict(step, role='reported')])):
            with self.subTest(change=change), self.assertRaisesRegex(ValueError, 'exported reasoning'):
                inspect_units([pieces[0] | change, *pieces[1:]], expected)

    def test_repeated_text_insertions_and_cross_page_early_split(self):
        data = {'C02':{}, 'C04':{}, 'OC04':{}}
        loc = {}
        readings = {k:{} for k in data}
        for lang in ('zh', 'en'):
            for code in data:
                data[code][lang] = (lang+'/'+code, {2:'Step. Step.'})
                readings[code][lang] = {2:{code+'.why':()}}
            loc[lang] = {'C02.why':{'C04':[2]}}
        prev = {lang+'/'+code:{2:'Step.'} for lang in ('zh', 'en') for code in ('C02', 'C04')}
        args = (data, readings, {'OC04.why':['C02.why']}, {'C02.why':'C04:2','C04.why':'-'}, {}, prev, loc)
        old = list(review_units(*args))
        counts, total = inspect_units(old, {})
        self.assertEqual(total, 10)
        self.assertEqual(counts['merged', 'zh'], 4)
        self.assertEqual(len({r['id'] for r in old}), len(old))
        self.assertTrue(all(r['independent'] == r['assertion_review'] == 'OPEN' for r in old))
        self.assertIn(['C02.why'], [r['merged'] for r in old if r['edition']=='early'])
        data['C04']['zh'][1][1] = 'Extra sentence.'
        readings['C04']['zh'][1] = {'C04.why': ()}
        new = list(review_units(*args))
        self.assertEqual(len(new), len(old)+1)
        self.assertTrue({r['id'] for r in old} < {r['id'] for r in new})
        with self.assertRaisesRegex(ValueError, 'incomplete'):
            inspect_units(old, {'unexpected'})

