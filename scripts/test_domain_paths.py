"""Keep the six reading routes aligned with reviewed choices and reachable cases."""
from fractions import Fraction
import json
import re
import unittest

import yaml

from check_evidence import LANGS, ROOT
from check_review import PATHS, check_score
from study_map import open_bookmarks
from validate_book import frontmatter_parts


class DomainPaths(unittest.TestCase):
    def test_each_prerequisite_has_a_reviewed_use_and_leads_to_the_last_case(self):
        review = (ROOT/'review/domains.md').read_text()
        rows = [line.split(' | ') for line in review.splitlines()
                if re.match(r'^\| \[[MCPLSN]\d\d\]', line)]
        self.assertEqual(len(rows), 59)
        self.assertEqual(len({r[4] for r in rows}), 59)
        table = {r[0][3:6]:r for r in rows}
        self.assertEqual(len(table), len(rows))
        teaching = 0
        for prefix, path in PATHS.items():
            last = 14 if path == 'math' else 9
            needed = {prefix+f'{last:02}'}
            for n in reversed(range(1, last+1)):
                code = prefix+f'{n:02}'
                self.assertIn(code, needed, 'no route to the final case from '+code)
                links, refs, model, rival, attempt = table[code]
                self.assertTrue(model and rival and attempt and model != rival)
                expected = [] if n == 1 else refs.split()
                self.assertEqual(len(set(expected)), len(expected))
                needed.update(expected)
                for lang in LANGS:
                    chapter, = (ROOT/'src'/lang/path).glob(f'{n:02}-*.md')
                    self.assertIn('](../src/'+lang+'/'+path+'/'+chapter.name+')', links)
                    meta = yaml.safe_load(frontmatter_parts(chapter.read_text())[0])
                    self.assertEqual([prefix+link[:2] for link in meta['prerequisites']], expected)
                    self.assertIn('`'+meta['models'][0]+'`', model)
                if n < last:
                    teaching += 1
        self.assertEqual(teaching, 53)

    def test_routes_give_direct_entries_to_every_chapter_in_two_languages(self):
        for path in PATHS.values():
            paths = []
            for lang in LANGS:
                guide = (ROOT/'src'/lang/'learning_path.md').read_text()
                marker = path+'-route'
                self.assertEqual(guide.count('](#'+marker+')'), 1)
                self.assertIn(marker, open_bookmarks(guide))
                # Reader-facing routes above the chapter table, not the table itself.
                route = guide.split('{#'+marker+'}', 1)[1].split('\n|', 1)[0]
                linked = re.findall(r'\]\(('+path+r'/\d\d-[-a-z0-9]+\.md)(?:#[^)]*)?\)', route)
                chapters = sorted(p.relative_to(ROOT/'src'/lang).as_posix()
                                  for p in (ROOT/'src'/lang/path).glob('[0-9][0-9]-*.md'))
                self.assertEqual(sorted(set(linked)), chapters)
                paths.append(linked)
            self.assertEqual(*paths)

    def test_graph_models_match_the_disciplines(self):
        for lang in LANGS:
            for path in PATHS.values():
                base = ROOT/'src'/lang/path
                graph = json.loads((base/'graph.json').read_text())
                nodes = {n['id']: n for n in graph['nodes']}
                for p in base.glob('[0-9][0-9]-*.md'):
                    meta = yaml.safe_load(frontmatter_parts(p.read_text())[0])
                    for identifier in meta['models']:
                        self.assertEqual(nodes[identifier]['type'], 'mental_model', p.name)

    def test_change_rate_and_amount_are_checked_at_different_scales(self):
        # Origin h=0 at the middle reading. The extra term vanishes on
        # the observed grid but contributes to the instantaneous rate.
        def position(k, h):
            return (2*(2+h)+1)**2 + k*h*(h*h-1)
        for k, velocity, later in [(4, 16, '34.5'), (0, 20, '36'), (-4, 24, '37.5')]:
            self.assertEqual([position(k,h) for h in [-1,0,1]], [9,25,49])
            self.assertEqual(position(k,Fraction(1,2)), Fraction(later))
            for h in map(Fraction, ['-1','-0.1','-0.01','0.01','0.1','1']):
                self.assertEqual((position(k,h)-25)/h, velocity+4*h+k*h*h)
        for lang in LANGS:
            guide = (ROOT/'src'/lang/'learning_path.md').read_text()
            section = guide.split('{#math-trial}', 1)[1].split('#speed-card)', 1)[0]
            prompt, example = section.split('<details>', 1)
            self.assertRegex(prompt, r'9.*25.*49.*16.*24')
            self.assertNotIn('20 + 4h', prompt)
            first, retry = example.split('id="curve-check"', 1)
            self.assertRegex(first, r'\(27\.04 − 25\) ÷ 0\.1 = 20\.4')
            self.assertIn('20 + 4h', first)
            self.assertNotIn('4h(h² − 1)', first)
            for step in ['4 × 0.5', '34.5', '37.5', '20 − 4 = 16', '20 + 4 = 24']:
                self.assertIn(step, retry)

    def test_design_a_comparison_before_explaining_assignment(self):
        for lang, problem, decision, explanation in (
            ('zh', '二十名志愿者', '抽签', '反复抽签分组'),
            ('en', 'Twenty people volunteer', 'Draw lots', 'Random assignment balances'),
        ):
            chapter, = (ROOT/'src'/lang/'philosophy').glob('03-*.md')
            body = frontmatter_parts(chapter.read_text())[1]
            self.assertLess(body.index(problem), body.index(decision))
            self.assertLess(body.index(decision), body.index(explanation))
            self.assertNotIn('对照组' if lang == 'zh' else 'control group',
                             body[:body.index(problem)])

    def test_slots_are_not_distinct_teams_and_unbooked_slots_cannot_be_cancelled(self):
        # Same bookings and attendance as the case, opposite conclusions about reach.
        for before, after in [('AAAABBBB', 'ABCDEF'), ('ABCDEFGH', 'AAAAAA')]:
            self.assertEqual((len(before), len(after)), (8, 6))
            self.assertEqual(len(set(before)) < len(set(after)), before == 'AAAABBBB')
        for lang, units, unused, action, reach in (
            ('zh', '八段有人来打球', '四段根本没人订', '开场时使用', '不同队伍'),
            ('en', 'eight slots were used', 'four slots were never booked',
             'take unbooked slots', 'distinct teams'),
        ):
            guide = (ROOT/'src'/lang/'learning_path.md').read_text()
            section = guide.split('{#society-trial}', 1)[1].split('</details>', 1)[0]
            prompt, answer = section.split('<details>', 1)
            self.assertIn(units, prompt)
            for item in ('8/10', '6/6', unused, action, reach):
                self.assertNotIn(item, prompt)
                self.assertIn(item, answer)

    def test_group_chat_delivery_is_checked_before_the_absence_trial(self):
        for lang, receipt, recipient, trial in (
            ('zh', '谁漏收了', '下一步交给谁', '只看备忘录找获准的图'),
            ('en', 'who missed the memo', 'name the next recipient', 'find the approved chart unaided'),
        ):
            chapter, = (ROOT/'src'/lang/'craft').glob('07-*.md')
            body = frontmatter_parts(chapter.read_text())[1]
            self.assertLess(body.index(receipt), body.index(recipient))
            self.assertLess(body.index(recipient), body.index(trial))

    def test_changed_craft_model_has_its_own_bilingual_trial(self):
        # The historical four scans question does not test delegation.
        review = (ROOT/'review/domains.md').read_text()
        trial = review.split('id="function-allocation-trial"', 1)[1].split('\n## ', 1)[0]
        prompt, key = trial.split('<details>', 1)
        self.assertIn('周日没变', prompt)
        self.assertIn('Only Saturday', prompt)
        self.assertIn('题面没说周日在哪一厅', key)
        self.assertIn('which the question never names', key)
        record, = re.findall(r'`C08 function-allocation ([^`]+)`', key)
        check_score(record, 'C08 function allocation')
        for count in (2, 8):
            manual, assisted = 4*count, 12+2*count
            self.assertIn(f'{manual} 分钟' if count == 2 else f'{manual} 和', key)
            self.assertIn(f'= {assisted} 分钟', key)
            self.assertRegex(key, rf'{manual}(?: minutes)? with {assisted}\b')
        self.assertEqual(4*6, 12+2*6)
        self.assertEqual(4*8, 12+2*8+4)

    def test_support_and_frontier_checks_have_a_route_back_to_both_texts(self):
        review = (ROOT/'review/domains.md').read_text()
        # 59 chapter pairs, six frontier pairs, nine support pairs.
        for lang in LANGS:
            paths = set(re.findall(r'\]\(\.\./src/'+lang+r'/([-\w/]+\.md)(?:#[-\w]+)?\)', review))
            root = ROOT/'src'/lang
            self.assertEqual(paths, {f.relative_to(root).as_posix() for f in root.rglob('*.md')})
            self.assertEqual(len(paths), 74)
