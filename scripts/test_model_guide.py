"""Keep the lookup page usable with the example hidden, and routed back to the model."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
import json
import re
import unittest

import yaml

from check_evidence import ROOT, LANGS
from test_path_checks import page, solutions
from validate_book import build_zh_model_names, frontmatter_parts


def examples(lang):
    return re.findall(r"^### (.+?) \{#([^}]+)\}\n(.*?)(?=^#{1,3} |\Z)",
                      page(lang, 'mental_models'), re.M | re.S)


class Guide(unittest.TestCase):
    def test_assignment_not_just_the_completion_totals(self):
        # Keep all distinct ID sets, including sets that yield the same score.
        old = (1,1,1,0,0,1,1,0,0,0)
        hands = list(combinations(range(10), 5))
        totals = Counter(sum(old[i] for i in hand) for hand in hands)
        self.assertEqual([totals[i] for i in range(6)], [1,25,100,100,25,1])
        gaps = Counter()
        movable = set()
        new = (0,1,1,1,0,1,1,0,0,0)
        self.assertEqual(sum(new), sum(old))
        self.assertEqual(old[5:], new[5:])
        for hand in hands:
            score = sum(old[i] for i in hand)
            gaps[2*score-sum(old)] += 1
            movable.add(score + sum(new[i] for i in range(10) if i not in hand))
        self.assertNotIn(0, gaps)
        self.assertEqual(sum(n for d,n in gaps.items() if d>0),126)
        self.assertEqual(Fraction(gaps[-5]+gaps[5],len(hands)), Fraction(1,126))
        self.assertEqual(movable,{4,5,6})
        for lang in LANGS:
            self.assertIn('mental_models.md#shuffle-ten',page(lang, 'world_logic'))
            text = page(lang,'mental_models').split('id="shuffle-ten">')[1]
            task, first, rest = solutions(text)
            self.assertNotRegex(task, '一半|one-in-two|1/126')
            self.assertRegex(first, '一半|one-in-two')
            ask, count, rest = solutions(rest)
            self.assertNotRegex(ask, '252|1/126')
            self.assertIn('30,240 ÷ 120 = 252',count)
            self.assertIn('2 ÷ 252 = 1/126', count)
            self.assertIn('tests.pdf#page=3', count)
            _, change, _ = solutions(rest)
            self.assertRegex(change, '六个圈.*四个|makes six.*four finish')

    def test_distinguish_what_changes_from_what_is_recorded(self):
        for lang in LANGS:
            guide = page(lang, 'mental_models')
            self.assertRegex(guide, '遗传漂变|genetic drift')
            self.assertRegex(guide, '漏看会改动记录|change the counts even if the population stays')
            self.assertRegex(guide, '一栏记仪器读数|one for the meter reading')
            self.assertRegex(guide, '周围背景也会影响纸看起来有多浅|can affect perceived lightness')
            self.assertRegex(guide, '两次都觉得一样，也记下来|record even a judgment of no difference')

    def test_every_completion_of_the_two_column_sheet(self):
        # Only the actual first attempt of each of these ten pupils was seen.
        recorded = (1, 1, 1, 0, 0), (1, 1, 0, 0, 0)
        changes = set()
        protected = set()
        for hidden in product((0, 1), repeat=10):
            old = recorded[0] + hidden[5:]
            new = hidden[:5] + recorded[1]
            gain = sum(new) - sum(old)
            changes.add(gain)
            if all(a <= b for a, b in zip(old, new)):
                protected.add(gain)
        self.assertEqual(changes, set(range(-6, 5)))
        self.assertEqual(protected, set(range(5)))
        for lang in LANGS:
            guide = page(lang, 'mental_models')
            self.assertIn('mental_models.md#one-try', page(lang, 'learning_path'))
            models, lab = guide.split('{#one-try}')
            self.assertIn('](#one-try)', models)
            task, clue, rest = solutions(lab)
            self.assertRegex(task, r'(?s)钢笔.*铅笔|ink.*pencil')
            self.assertNotRegex(task + clue, '反事实|counterfactual|2 [+] 5|3 [+] 5')
            _, extremes, rest = solutions(rest)
            self.assertIn('7 − 3 = 4', extremes)
            self.assertIn('8 − 2 = 6', extremes)
            self.assertIn('反事实' if lang == 'zh' else 'counterfactual', extremes)
            condition, restriction, rest = solutions(rest)
            self.assertNotRegex(condition, '额外假定|extra assumption')
            self.assertRegex(restriction, '额外假定|extra assumption')
            order, compare, _ = solutions(rest)
            self.assertRegex(order, r'(?s)甲校.*乙校|School A.*School B')
            self.assertIn('learning_path.md#small-deck', compare)
            self.assertRegex(compare, '没拼完的也算|Count unfinished attempts')

    def test_models_and_routes(self):
        names = build_zh_model_names(ROOT)
        self.assertEqual(len(names), 49)
        for lang in LANGS:
            home, tags = {}, defaultdict(set)
            for graph in sorted((ROOT/'src'/lang).glob('*/graph.json')):
                folder = graph.parent.name
                for node in json.loads(graph.read_text())['nodes']:
                    if node['type'] == 'mental_model':
                        self.assertNotIn(node['id'], home)
                        home[node['id']] = folder+'/'+node['chapter']
                for chapter in graph.parent.glob('[0-9][0-9]-*.md'):
                    for model in yaml.safe_load(frontmatter_parts(chapter.read_text())[0])['models']:
                        tags[model].add(folder+'/'+chapter.name)
            self.assertEqual(set(names), set(tags))
            self.assertEqual(set(tags), set(home))
            visited, questions = set(), set()
            guide = page(lang,'mental_models')
            for title, anchor, section in examples(lang):
                model, = [k for k in tags if anchor.startswith(k+'-')]
                self.assertNotIn(model, visited)
                visited.add(model)
                if lang == 'zh':
                    self.assertEqual(names[model], title)
                self.assertNotIn(chr(96), title)
                self.assertIn('](#'+anchor+')', guide)
                task, key, after = solutions(section)
                self.assertFalse(after.strip())
                self.assertIn('？' if lang == 'zh' else '?', task)
                self.assertNotIn(task, questions)
                questions.add(task)
                self.assertIn(']('+home[model], key, model)
                if model == 'incentives':
                    self.assertIn(']('+home[model]+'#', key)
                if home[model].startswith('math/'):
                    row, = [r for r in guide.splitlines() if '](#'+anchor+')' in r and '](math/' in r]
                    for target in tags[model]:
                        self.assertIn(']('+target+')', row)
            self.assertEqual(visited, set(tags))

    def test_difference_quotient_and_integral(self):
        steps = (Fraction(1), Fraction(1,10), Fraction(-1,10))
        self.assertEqual([((3+h)**2-9)/h for h in steps], [7, Fraction(61,10), Fraction(59,10)])
        for lang in LANGS:
            section, = [ex for _, h, ex in examples(lang) if h.startswith('marginal-thinking-')]
            task, key, _ = solutions(section)
            self.assertIn('0.1', task)
            self.assertNotIn('6.1', task)
            self.assertRegex(' '.join(key.split()), r'9.61.*6\.1.*3h.*3h.*h².*6h.*h².*12-calculus.*13-calculus')
            self.assertIn('起始量' if lang == 'zh' else 'initial value', key)

    def test_read_the_log_before_the_claim(self):
        for lang in LANGS:
            section, = [ex for _, h, ex in examples(lang) if h.startswith('automation-bias-')]
            task, key, _ = solutions(section)
            self.assertIn('甲、甲、乙' if lang == 'zh' else 'A, A and B', task)
            claim = '三个人还了书' if lang == 'zh' else 'Three people returned books today'
            self.assertNotIn(claim, task)
            self.assertIn(claim, key)
