"""Check the example inside each referenced section, not merely its filename."""
import re
import unittest
from test_path_checks import page
from check_teaching import project_briefs
from check_evidence import ROOT, LANGS


# Source domain, chapter, evidence expected in the linked section in each language.
CASES = [
    ('math', 'math/09', ('三盏不同的灯', '确实装了四盏'), ('three distinct lights', 'held four lights')),
    ('math', 'math/11', '失效提示', 'failure warning'),
    ('math', 'math/11', '30.5', '30.5'),
    ('society', 'society/06', '交易成本', 'transaction costs'),
    ('society', 'society/07', '七点半', '7:30'),
    ('society', 'society/05', '乙室扣 12 分', '4 and 12 points'),
    ('life', 'craft/03', '模拟调火', 'mime adjusting'),
    ('craft', 'craft/08', ('P7', 'R17', 'R18'), ('P7', 'R17', 'R18')),
    ('craft', 'life/02', ('摊开', '合起来', '读完'), ('open', 'closed', 'completions')),
    ('craft', 'life/02', ('调弦', '意愿'), ('tune', 'intention')),
    ('craft', 'nature/06', ('同桌', '广播'), ('sit together', 'broadcast')),
    ('craft', 'craft/08', '甲、甲、乙', 'A, A and B'),
    ('craft', 'craft/09', '蓝夹板', 'blue clipboard'),
    ('philosophy', 'philosophy/04', '750 − 680 = 70', '750 − 680 = 70'),
    ('philosophy', 'philosophy/03', '80 ÷ 500 = 16%', '80 ÷ 500 = 16%'),
    ('philosophy', 'philosophy/02', ('数传球','192 人中约有 54%'), ('count passes', '54% of 192 observers')),
    ('nature', 'nature/04', '3/8', '3/8'),
    ('nature', 'nature/04', ('亲代','40 × 1/2 = 20'), ('Parents','40 × 1/2 = 20')),
    ('nature', 'nature/06', ('1 × 2 ÷ 10 = 0.2','速度是原来的两倍'),
     ('1 × 2 ÷ 10 = 0.2','predicted speed doubles')),
]


class CrossReferences(unittest.TestCase):
    def test_frontier_example_sections(self):
        for index, lang in enumerate(LANGS):
            for domain in sorted({case[0] for case in CASES}):
                text = page(lang, domain+'/frontier')
                self.assertNotRegex(text, r'(?i)第 *[0-9]+ *章|chapter +[0-9]+\b')
                actual = re.findall(r'\]\(([^)]*?\d\d-[^)]*?\.md)(?:#([^)]*))?\)', text)
                expected = [row for row in CASES if row[0] == domain]
                self.assertEqual(len(actual), len(expected), domain)
                for (file, fragment), (_, prefix, zh, en) in zip(actual, expected, strict=True):
                    root = ROOT/'src'/lang
                    chapter = (root/domain/file).resolve()
                    self.assertTrue(chapter.relative_to(root).as_posix().startswith(prefix+'-'))
                    self.assertTrue(fragment, file)
                    # Find the example before the next heading. The browser checks the actual id.
                    parts = re.split(r'(?m)^#{2,4} ', chapter.read_text())[1:]
                    def normalized(title):
                        return ''.join(c for c in title.lower() if c.isalnum())
                    def matches_id(heading):
                        explicit = re.search(r'\{#([^}]+)\}$', heading)
                        if explicit:
                            return explicit[1] == fragment
                        return normalized(heading) == normalized(fragment)
                    matches = [part for part in parts if matches_id(part.splitlines()[0])]
                    self.assertEqual(len(matches), 1, fragment)
                    evidence = (zh, en)[index]
                    for phrase in (evidence,) if isinstance(evidence, str) else evidence:
                        self.assertIn(phrase, matches[0], fragment)

    def test_kernel_routes(self):
        for lang in LANGS:
            kernel = page(lang,'world_logic')
            prompts = [s for s in kernel.splitlines() if s.startswith('- [ ] ')]
            self.assertEqual(len(prompts), 34)
            for prompt in prompts:
                self.assertRegex(prompt, r'\]\([a-z_]+\.md#[^)]+\)$')
            self.assertEqual(kernel.count('](math/frontier.md)'), 1)
            self.assertNotIn('](glossary.md)', kernel)
            scenario = '场景scenario' if lang == 'zh' else 'scenario'
            self.assertIn('](glossary.md#'+scenario+')', kernel)
            heading = '### 场景（Scenario）' if lang == 'zh' else '### Scenario'
            definition = page(lang, 'glossary').split(heading)[1].split('\n### ')[0]
            for phrase in (('向内生长', '向外创造', '安顿日常', '排练') if lang == 'zh'
                           else ('Self-inward', 'Work-outward', 'Life-settle', 'rehearsal')):
                self.assertIn(phrase, definition)
            for domain in ('math','philosophy','life','craft','nature','society'):
                self.assertEqual(kernel.count(']('+domain+'/frontier.md)'), 1)
            self.assertIn('learning_path.md#'+('四种入口模式' if lang=='zh' else 'four-entry-modes'), kernel)
            self.assertEqual(kernel.count('world_logic.md#'+('六条路径作为镜片' if lang=='zh' else 'six-paths-as-lenses')),2)

    def test_kernel_distinctions(self):
        for lang in LANGS:
            kernel = page(lang,'world_logic')
            self.assertIn('八十年' if lang == 'zh' else '80-year',kernel)
            prompts = [s for s in kernel.splitlines() if s.startswith('- [ ] ')]
            for number, model in [(5,'feedback-loops'), (11,'natural-selection'),
                                  (15,'collective-action'), (19,'information-diffusion'),
                                  (29,'causal-inference'), (30,'scale-thinking'),
                                  (31,'map-is-not-territory')]:
                self.assertIn(f'mental_models.md#{model}-',prompts[number - 1])

    def test_return_to_project_briefs(self):
        for lang in LANGS:
            briefs = project_briefs(page(lang, 'independent_capability'))
            self.assertEqual(len(briefs),6)
            for brief, domain in zip(briefs, ('math','philosophy','nature','society','life','craft'), strict=True):
                link, = re.findall(r'\]\(([^)]+\.md)#(?:路径实践项目|path-practice-project)\)',brief)
                self.assertTrue(link.startswith(domain+('/14-' if domain=='math' else '/09-')))
                target = page(lang,link[:-3])
                fragment = brief.splitlines()[0].lower().replace('：','').replace(':','').replace(' ','-')
                self.assertIn('../independent_capability.md#'+fragment+')',target)

    def test_fare_transfer(self):
        for lang in LANGS:
            text = page(lang,'math/frontier')
            extra = 8 - 3
            fare = 13 + extra * 2.5
            self.assertIn(f'8 − 3 = {extra}',text)
            self.assertIn(f'13 + {extra*2.5} = {fare}',text)
            self.assertIn(f'30.5 − {fare} = {30.5-fare:g}', text)

    def test_society_frontier_denominators(self):
        from fractions import Fraction
        for lang in LANGS:
            text = page(lang, 'society/frontier')
            self.assertIn(f'82 ÷ 104', text)
            self.assertIn(f'{82 / 104:.0%}', text)
            self.assertIn('2021', text)
            self.assertIn(f'{float(Fraction(46-32,100)):.2f}', text)
            key = '核对两份收入记录' if lang == 'zh' else 'Check the two income records'
            before, rest = text.split(f'<details><summary>{key}</summary>')
            answer = rest.split('</details>', 1)[0]
            for lo, hi in ((4,8), (2,10)):
                mean = f'({lo} + {hi}) ÷ 2 = {(lo+hi)//2}'
                self.assertNotIn(mean, before)
                self.assertIn(mean, answer)
                self.assertIn(f'{hi} − {lo} = {hi-lo}', answer)


class FrontierReplays(unittest.TestCase):
    def test_diffusion_question_reverses_with_a_single_observation(self):
        # (eventual sharers, minutes until the second share)
        false = [(20, 2)] * 3 + [(4, 6)]
        true = [(20, 2)] + [(4, 6)] * 3
        altered = [(20, 1)] + true[1:]

        def mean(rows, final_size=None):
            waits = [w for n, w in rows if final_size is None or n == final_size]
            return sum(waits) / len(waits)

        self.assertEqual([mean(g) for g in (false, true, altered)], [3, 5, 4.75])
        for n in (20, 4):
            self.assertEqual(mean(true, n), mean(false, n))
        self.assertLess(mean(altered, 20), mean(false, 20))
        self.assertGreater(mean(altered), mean(false))
        for lang in LANGS:
            label = '核对两种比法' if lang == 'zh' else 'Check the two comparisons'
            before, rest = page(lang, 'society/frontier').split(f'<details><summary>{label}</summary>')
            sep = '、' if lang == 'zh' else ', '
            for group in (false, true):
                values = [str(wait) for _, wait in group]
                self.assertIn(sep.join(values) if lang == 'zh' else
                              sep.join(values[:-1]) + ' and ' + values[-1], before)
            key, after = rest.split('</details>', 1)
            self.assertRegex(key, r'平均 3 分钟|average of 3')
            self.assertRegex(key, r'平均 5 分钟|average of 5')
            self.assertRegex(key, r'其中一条真消息|a true story')
            # Give the reader a second attempt before showing the changed mean.
            self.assertNotIn('4.75', before + key)
            replay = '核对只改一条消息的试算' if lang == 'zh' else 'Check one possible change'
            check = after.split(f'<details><summary>{replay}</summary>')[1].split('</details>', 1)[0]
            self.assertIn('(1 + 6 + 6 + 6) ÷ 4 = 4.75', check)
            self.assertRegex(check, r'仍是 3 分钟|still took only 3 minutes')
            self.assertIn('https://pubmed.ncbi.nlm.nih.gov/34750252/', after)

    def test_philosophy_trial_outcomes_use_different_pupils(self):
        # First report pp. 17 and 20 (PDF pp. 19 and 22). The CAT pre-test
        # had two cohorts. Only the older cohort contributed to Table 5.
        for lang in LANGS:
            body = page(lang, 'philosophy/frontier').split('id="whose-scores"')[1].split('\n## ')[0]
            prompt, detail = body.split('<details>', 1)
            reply, later = detail.split('</details>', 1)
            self.assertIn('3,159', prompt)
            self.assertIn('EEF_Project_Report_PhilosophyForChildren.pdf#page=19', prompt)
            self.assertIn('EEF_Project_Report_PhilosophyForChildren.pdf#page=22', prompt)
            self.assertNotIn('1,529', prompt)
            self.assertRegex(reply, rf'772\s*[+＋]\s*757\s*[=＝]\s*{772 + 757:,}')
            self.assertRegex(reply, '入组时读五年级.*六年级末|Year 5 at the start.*end of Year 6')
            self.assertRegex(reply, '都退出|dropped out')
            # Second report Table 14. A null-compatible interval is not
            # evidence that the true effect is exactly zero.
            self.assertIn('Philosophy_for_Children_report_-_final_-_pdf.pdf#page=38', later)
            self.assertRegex(later, '过去六年.*免费校餐|free school meals.*previous six years')
            self.assertRegex(later, r'0[.]02.*−0[.]09.*0[.]13')
            self.assertRegex(later, '区间跨过零|spans zero')
            self.assertRegex(later, '不能断定效果恰好是零|leaves open effects other than zero')

    def test_correction_relative_drop_and_percentage_points(self):
        # Artificial groups for checking the unit in the corrigendum, not the sample.
        size, baseline, drop = 200, 100, 19
        relative = baseline * (100-drop) // 100
        absolute = baseline - size * drop // 100
        self.assertNotEqual(relative, absolute)
        for lang in LANGS:
            question, before_key = page(lang, 'philosophy/frontier').split('<details>', 1)
            key = before_key.split('</details>', 1)[0]
            self.assertRegex(question, r'19%.*19 (?:个)?(?:百分点|percentage points).*200.*100')
            self.assertIn('10.1177/0956797620930211', question)
            for term in (str(relative), f'{relative/size:.1%}',
                         f'{(baseline-relative)*100/size:.1f}', f'{absolute/size:.0%}', str(absolute)):
                self.assertIn(term, key)
                self.assertNotIn(term, question.split('2020')[-1])

    def test_replication_denominators_and_field_conditions(self):
        # Reconstruct table 1 by row. The hundred-card game has different counts.
        groups = [(7, 31), (13, 27), (7, 24), (8, 15)]
        n, d = map(sum, zip(*groups))
        self.assertEqual((n,d),(35,97))
        for lang in LANGS:
            text = page(lang, 'philosophy/frontier')
            label = ('核对两次除法的分母', 'Check the denominators in the two divisions')[lang == 'en']
            first, rest = text.split('<details><summary>'+label+'</summary>', 1)
            solved, rest = rest.split('</details>',1)
            self.assertNotIn(f'{n} ÷ {d}', first)
            for term in (f'{n} ÷ {d}',f'{n/d:.1%}', '39 ÷ 100 = 39%', '0.05'):
                self.assertIn(term, solved)
            self.assertIn('36 + 39 = 75', rest)
            self.assertRegex(first, '12 .*14|12 .*两周')
            self.assertIn('290', first)
            self.assertRegex(text,'同一份课堂记录|same classroom record')

    def test_denominators_and_comparisons(self):
        # These figures are invented tasks. The article results are reviewed separately.
        for lang in LANGS:
            for domain, title, expected in [
                    ('philosophy', ('核对两份名单','Compare the lists'), ('36 + 39', '75')),
                    ('craft', ('核对两个分母','Check both denominators'), ('8/10', '6/6', '6/10', '10/10')),
                    ('life', ('核对备用名额','Check the backup place'), ('20', '40', '60')),
                    ('math', ('检查等号','Check the equality'), ('2 + 2', '3 + 1')),
                    ('nature', ('核对雨天','Check the rainy days'), ('4/10', '40%')),
                    ('society', ('核对现金占比','Check the cash share'), ('100/200', '50/100', '50%'))]:
                with self.subTest(lang=lang, domain=domain):
                    t = page(lang, domain+'/frontier')
                    marker = '<details><summary>'+title[lang=='en']+'</summary>'
                    self.assertEqual(t.count(marker),1)
                    answer = t.split(marker)[1].split('</details>',1)[0]
                    for term in expected:
                        self.assertIn(term, answer)

    def test_life_frontier_costs_and_incomplete_ratings(self):
        for lang in LANGS:
            text = page(lang, 'life/frontier')
            opening, choice, tennis, time, outcomes, seven, retry = text.split('<details>')
            self.assertIn('23 + 1 = 24', tennis.split('</details>')[0])
            self.assertIn('7 ÷ 14 = 50%', time.split('</details>')[0])
            self.assertRegex(seven, r'7 × 8 = 56')
            self.assertRegex(seven, r'两分到十分|from two to ten')
            self.assertIn('7 × 8 + 3 × 2 = 56 + 6 = 62', retry.split('</details>')[0])
            self.assertNotIn('56 ÷ 10', outcomes)
            for n, cost in ((6, 20), (2, 60)):
                self.assertEqual(n*cost, 120)
                step = f'{n} × {cost} = {n*cost}'
                self.assertIn(step, choice.split('</details>')[0])
                self.assertNotIn(step, opening)
            self.assertIn(f'20 + 60 = {20+60}', choice)
            floor = min((8*8 + a + b)/10 for a in range(11) for b in range(11))
            self.assertGreater(floor, 6)
            self.assertIn(f'(8 × 8 + 2 × 0) ÷ 10 = {floor}', outcomes)
            self.assertNotIn(str(floor), choice + tennis + time)
            self.assertRegex(choice, '估计值仍为正|estimate was still positive')
            self.assertRegex(choice, '还缺哪一组|which group would you need to add')

    def test_club_missing_replies(self):
        from itertools import product

        # Scores in the example are integers. The guarantee uses only the lower bound.
        signs = set()
        for scores in product(range(11), repeat=3):
            change = 7 * 8 + sum(scores) - 10 * 6
            signs.add((change > 0) - (change < 0))
            self.assertEqual(change > 0, sum(scores) > 4)
        self.assertEqual(signs, {-1, 0, 1})
        for floor, needed in [(0, 8), (2, 7)]:
            for replies in range(11):
                minimum = replies * 8 + (10 - replies) * floor
                self.assertEqual(minimum > 10 * 6, replies >= needed)
        for lang in LANGS:
            text = page(lang, 'life/frontier')
            prompt, key, retry = text.rsplit('<details>', 2)
            self.assertRegex(prompt, r'回了七份|seven replies')
            self.assertNotIn('56 ÷ 10 = 5.6', prompt)
            for formula in ('56 + 6 = 62', '6 × 8 + 4 × 2 = 48 + 8 = 56'):
                self.assertNotIn(formula, prompt + key)
                self.assertIn(formula, retry.split('</details>')[0])
            for formula in ('10 × 6 = 60', '7 × 8 = 56', '56 ÷ 10 = 5.6',
                            '(56 + 3 × 2) ÷ 10 = 6.2', '8 × 8 = 64'):
                self.assertIn(formula, key.split('</details>')[0])

    def test_attendance_waits_and_time_spent_drawing(self):
        for lang in LANGS:
            text = page(lang, 'life/09-comprehensive-review')
            rows = re.findall(r'\b\d+(?:[、,] *\d+){4}', text)
            waits = [list(map(int, re.split('[、,]', row))) for row in rows]
            self.assertEqual([sum(row) for row in waits], [40, 40])
            self.assertEqual({row.index(max(row)) for row in waits}, {0, 4})
            for weeks, difference in ((1, -10), (2, 0), (3, 10)):
                once = weeks * 25 - 20
                always = weeks * (25 - 10)
                self.assertEqual(once - always, difference)
            self.assertIn('5 + 25 = 30', text)
            self.assertIn('15 + 15 = 30', text)
            self.assertIn('75 − 10 = 65', page(lang, 'life/07-life-strategy-under-uncertainty'))

    def test_overlap_is_not_identified(self):
        # Construct 100 hypothetical items. No claim about actual paired study results.
        a = set(range(36))
        for start, both in [(0,36),(36,0)]:
            b = set(range(start,start+39))
            self.assertEqual((len(a&b),len(a|b)), (both,75-both))
