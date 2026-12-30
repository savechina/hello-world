"""Recalculate the quantities printed in the Nature migration examples."""
from collections import Counter
from fractions import Fraction
import json
from math import sqrt
import re
import unittest
import xml.etree.ElementTree as ET

from check_teaching import ROOT, claim_issues
from recheck_forks import EXPECTED, recount
from recheck_stripes import audit


def pair(n):
    for language in ('zh', 'en'):
        path, = (ROOT/'src'/language/'nature').glob(f'{n:02}-*.md')
        yield path.read_text()


class NatureContext(unittest.TestCase):
    def test_stripe_graph_counts_and_proportions_can_disagree(self):
        data = [
            (2017, 758, 48, 98, 904, '0.9404466501'),
            (2018, 144, 9, 3, 156, '0.06535947712'),
            (2019, 450, 42, 47, 539, '0.9146341463'),
        ]
        rows = [dict(location='FH', year=str(y), host='A', striped=str(s),
                     unstriped=str(u), melanistic=str(m), intermediate='0',
                     total=str(total), proportion_striped_no_mel=p)
                for y, s, u, m, total, p in data]
        summary, differences, fh = audit(rows)
        self.assertEqual(summary['match'], 2)
        self.assertEqual(summary['total differences'], 0)
        self.assertEqual(differences, [(3, 'FH', 2018, 'A', 144, 153, data[1][5], 156, 156)])
        self.assertGreater(Fraction(144, 153), Fraction(758, 806))
        self.assertLess(Fraction(450, 492), Fraction(144, 153))
        for lang in ('zh', 'en'):
            text = (ROOT/'src'/lang/'nature/frontier.md').read_text()
            prompt, submission, conclusion = text.split('id="stripe-check"')[1].split('<details>', 2)
            key = conclusion.split('</details>', 1)[0]
            for year, (s, u, m) in fh.items():
                self.assertIn(f'| {year} | {s} | {u} | {m} |', prompt)
                value = f'{s/(s+u):.2%}'
                self.assertNotIn(value, prompt + submission)
                self.assertIn(f'{s} ÷ {s+u} ≈ {value}', key)
            self.assertNotIn(data[1][5], prompt)
            self.assertIn(data[1][5], submission)
            self.assertIn(f'{float(data[1][5]):.2%}', submission)
            self.assertIn(f'144 ÷ 156 ≈ {144/156:.2%}', key)

    def test_zero_missing_and_inconsistent_totals_are_distinct(self):
        r = dict(location='test', year='2018', host='A', striped='0', unstriped='0',
                 melanistic='2', intermediate='0', total='2', proportion_striped_no_mel='')
        zero = r | dict(unstriped='4', total='6', proportion_striped_no_mel='0')
        results, exceptions, _ = audit([r, zero, zero | dict(total='5')])
        self.assertEqual(results['match'], 2)
        self.assertEqual(results['undefined'], 1)
        self.assertEqual(results['total differences'], 1)
        self.assertEqual(results['share differences'], 0)
        self.assertEqual([line[0] for line in exceptions], [4])

    def test_empty_trip_separate_from_two_wrong_turns(self):
        base = dict(D='open', E='allowed', J=7)
        sample = [base, base | dict(M=0, N=0), base | dict(M=1, N=1, J=6),
                  base | dict(M=1, N=0, D='confined'), base | dict(M=0, N=1, E='removed')]
        self.assertEqual(recount(sample), {'allowed': [0, 0, 0, 1, 1], 'removed': [0, 0, 1, 0, 0]})
        with self.assertRaisesRegex(ValueError, 'partial'):
            recount([base | dict(M=1)])

    def test_fork_choices_have_to_match_by_trip(self):
        def attainable(n, a, b):
            # Arrange b ticks in every consecutive position, intersect with the first a.
            return {len(set(range(a)) & set(range(start, start + b)))
                    for start in range(n - b + 1)}

        self.assertEqual(attainable(75, 35, 50), set(range(10, 36)))
        self.assertEqual(attainable(10, 8, 7), {5, 6, 7})
        rates = []
        for group in ('allowed', 'removed'):
            both, first, second, neither, missing = EXPECTED[group]
            n = both + first + second + neither
            self.assertEqual(both + first, 35)
            self.assertEqual((n, n + missing, both + second), (75, 80, 50) if
                             group == 'allowed' else (69, 75, 51))
            rates.append(Fraction(both, n))
        self.assertEqual(rates, [Fraction(32, 100), Fraction(1, 3)])
        for lang, chapter in zip(('zh', 'en'), pair(2), strict=True):
            self.assertIn('](frontier.md#both-forks)', chapter)
            book = (ROOT/'src'/lang/'nature/frontier.md').read_text()
            prompt, first, next_try, final = book.split('id="both-forks">')[1].split('<details>')
            self.assertNotIn('35 − 24', prompt)
            self.assertIn('35 − 25 = 10', first)
            self.assertIn('75 − 24 − 11 − 26 = 14', first)
            self.assertNotIn('24 ÷ 75', prompt + first)
            self.assertIn('24 ÷ 75 = 32%', next_try)
            self.assertIn('23 ÷ 69 = 1/3', next_try)
            self.assertIn('learning_path.md#desk-swap', next_try)
            self.assertNotIn('8 − (10 − 7) = 5', next_try)
            self.assertIn('8 − (10 − 7) = 5', final)

    def test_domino_gap_includes_both_ends_of_the_top_edge(self):
        diagram = ET.parse(ROOT/'src/images/domino-gap.svg')

        def point(key, x='cx', y='cy'):
            attrs = diagram.find(f".//*[@id='{key}']").attrib
            return int(attrs[x]), int(attrs[y])

        left, top = point('start', 'x', 'y')
        width, height = point('start', 'width', 'height')
        self.assertEqual(5 * width, height)
        self.assertEqual(point('flat', 'width', 'height'), (height, width))
        self.assertEqual(point('flat', 'x', 'y'), (left + width, top + height - width))
        right, floor = left + width + height, top + height
        self.assertEqual(point('next', 'x', 'y'), (right, top))
        self.assertEqual(point('A'), (right, floor))
        self.assertEqual(point('B'), (right, floor - width))
        self.assertEqual(diagram.find(".//*[@id='sweep']").get('d'),
                         f'M{left + width} {top}A{height} {height} 0 0 1 {right} {floor}')
        # A horizontal force acts at the height of its contact, in cm.
        self.assertEqual([Fraction((floor-point(k)[1])*10, height) for k in 'AB'], [0, 2])
        for text in pair(6):
            prompt, answer = text.split('domino-gap.svg)')
            answer = answer.split('</details>', 1)[0]
            self.assertRegex(prompt.split('<details>')[-1], r'核对顶面|Check both corners')
            self.assertRegex(answer, r'力臂在 A 点为零|zero lever arm at floor level A')
            self.assertRegex(answer, r'B 点却有 2 厘米|2 cm at B')

    def test_gap_for_a_new_test_separates_predictions_before_measuring(self):
        # Both proposed rules are calibrated from rows 1 and 2. Row 3 is never a holdout.
        v1, v2 = 66.4, 77
        base = round((v1 + v2 / sqrt(2)) / 2, 1)
        self.assertEqual(base, 60.4)
        estimates = []
        for gap in (1.5, 2.5):
            linear = v1 + (gap-1)*(v2-v1)
            root = base*sqrt(gap)
            estimates.append([round(x, 1) for x in (linear, root, abs(root-linear))])
        self.assertEqual(estimates, [[71.7, 74.0, 2.3], [82.3, 95.5, 13.2]])
        for lang in ('zh', 'en'):
            text = (ROOT/'src'/lang/'nature/frontier.md').read_text()
            prompt, rest = text.split('id="choose-gap"></a>')[1].split('<details>', 1)
            answer, task = rest.split('</details>', 1)
            self.assertIn('66.4+54.4', prompt)
            for values in estimates:
                for value in values:
                    self.assertNotIn(str(value), prompt)
                    self.assertIn(str(value), answer)
            self.assertIn('误差也差不多' if lang == 'zh' else 'similar errors', prompt)
            self.assertIn('第八张停了' if lang == 'zh' else 'stopped at tile eight', task)

    def test_domino_table_prediction_before_revealing_record(self):
        first, second, actual = Fraction('66.4'), 77, 93
        linear = second + (second - first)
        scaled = first * Fraction('1.73')
        self.assertEqual(actual - linear, Fraction('5.4'))
        self.assertEqual(round(scaled - actual), 22)
        for lang, cue in [('zh', '打开表 4 的第三行'), ('en', 'Uncover the third row of Table IV')]:
            text = (ROOT/'src'/lang/'nature/frontier.md').read_text()
            problem, answer = text.split('<details><summary>'+cue+'</summary>')
            answer = answer.split('</details>')[0]
            self.assertRegex(problem, r'(?s)66\.4.*77.*1\.73')
            self.assertNotRegex(problem, r'\b93 ?(?:厘米|cm)')
            self.assertRegex(answer, r'(?s)93.*10\.6.*87\.6.*5\.4.*1\.73.*115.*22')
            self.assertRegex(answer, r'拟合时已经看过第三行|fit already used row three')

    def test_valve_switch_and_clock(self):
        for text in pair(1):
            for start, setting, clock in ((5,1,False),(5,4,False),(4,4,True),(4,4,False)):
                volume = start
                for t in range(3):
                    switch = (t >= 2) if clock else (volume >= 7)
                    inflow = setting if switch else 3
                    end = volume + inflow - 2
                    if start == 5 or t == 2:
                        self.assertIn(f'{volume} + {inflow} − 2 = {end}', text)
                    volume = end

    def test_ice_budget(self):
        for text in pair(3):
            latent = 334000 // 1000
            self.assertIn(f'334,000 ÷ 1,000 = {latent}', text)
            melted, excess = divmod(3340,latent)
            self.assertEqual(excess, 0)
            self.assertIn(f'3,340 ÷ {latent} = {melted}', text)
            self.assertIn(f'50 − {melted} = {50-melted}', text)
            self.assertIn(f'20,040 − {50*latent:,} = {20040-50*latent:,}', text)

    def test_carbon_flows(self):
        for text in pair(5):
            chart, = re.findall(r'```mermaid\nflowchart TD\n(.*?)```', text, re.S)
            arrows = re.findall(r'^\s*([ATL])(?:\[.*?\])? -->\|(\d+)\| ([ATLR])',chart,re.M)
            self.assertCountEqual(arrows, [('A','12','T'),('T','4','A'),('T','5','L'),
                                           ('L','6','A'),('L','1','R')])
            balances = Counter()
            for origin, quantity, dest in arrows:
                balances[origin] -= int(quantity)
                balances[dest] += int(quantity)
            self.assertEqual((balances['T'],balances['L']),(3,-2))
            net = balances['T'] + balances['L']
            self.assertIn(f'12 − 4 − 6 − 1 = {net}', text)
            self.assertEqual(net, -balances['A']-balances['R'])

    def test_one_set_of_sightings_allows_different_numbers_of_visitors(self):
        for body in pair(9):
            blocks = body.split('\n\n')
            i, = [n for n, b in enumerate(blocks) if b.startswith('>') and
                  re.search('12、6、12|12, 6, 12', b)]
            before = tuple(map(int, re.findall('[0-9]+', blocks[i])))
            self.assertEqual(before, (12, 6, 12))
            numbers = list(map(int, re.findall('[0-9]+', blocks[i+1])))
            self.assertEqual(len(numbers), 12)
            changes = set()
            for start in (0, 6):
                visits, missed = numbers[start:start+3], numbers[start+3:start+6]
                self.assertEqual(tuple(x-y for x, y in zip(visits, missed)), before)
                changes.add(visits[-1] - visits[0])
            self.assertEqual(changes, {0, -4})
            self.assertRegex(blocks[i], '每只最多记一次|Assume no repeats')
            self.assertRegex(' '.join(blocks[i+2:]), '放下刚才不重复计数的假设|Drop the assumption of no repeats')

    def test_moth_denominator_and_annual_reversal(self):
        # Cook et al., table 2. Observed, outside the model parentheses.
        available = [(706,101), (731,82), (751,53), (763,58), (774,34), (797,14)]
        releases = sum(map(sum, available))
        self.assertEqual(releases, 4864)
        from source_notes import index
        row, = [r for r in index()['N04'] if r['id'] == 'N04.moth']
        self.assertEqual(row['url'], 'https://pmc.ncbi.nlm.nih.gov/articles/PMC3391436/')
        for lang, body in zip(('zh', 'en'), pair(4), strict=True):
            prompt, answer = row['reader'][lang]
            self.assertIn(f'{releases:,}', body)
            self.assertIn('约 26%' if lang == 'zh' else 'about 26% of the missing', body)
            for year, missing in ((2002, (162,31)), (2006, (145,6))):
                self.assertIn(str(year), prompt)
                typical, dark = rates = [Fraction(m, n) for m, n in
                                         zip(missing, available[year-2002], strict=True)]
                self.assertEqual(dark > typical, year == 2002)
                for i, value in enumerate(rates):
                    self.assertIn(f"{missing[i]}/{available[year-2002][i]}", answer)
                    pct = f'{float(value):.1%}'
                    self.assertNotIn(pct, prompt)
                    self.assertIn(pct, answer)

    def test_camera_and_meter(self):
        for text in pair(4):
            self.assertIn('9/12',text)
            self.assertEqual(Fraction(9,12),Fraction(30,40))
            self.assertEqual(Fraction(9+1,12+1+7),Fraction(10,20))
        for text in pair(7):
            self.assertIn(f'20 + 2 = {20+2}', text)
            self.assertIn(f'20 × 1.2 = {20*Fraction(6,5)}', text)
            # Repeating the same experiment does not separate these two models.
            samples = [12]*3
            for size in (3, 4):
                self.assertIn(f'{sum(samples)} ÷ {size} = {sum(samples)//size}', text)
                samples.append(12)
            self.assertRegex(text, '测量误差|measurement error')
            self.assertIn('12 − 10 = +2', text)
            self.assertLess(text.index('36 ÷ 3 = 12'), text.index('12 − 10 = +2'))
            self.assertRegex(text, '每列写一种可能的差错|possible error per column')
            self.assertRegex(text, '先各自填，再对照|record judgments separately before comparing')
            self.assertNotIn('前九次', text)

    def test_source_context(self):
        keys = {'N01.sign','N03.latent','N05.tree','N07.offset','N08.stable','N08.ridge','N08.ice'}
        rows = [r for r in json.loads((ROOT/'review/sources.json').read_text()) if r['id'] in keys]
        self.assertEqual(claim_issues(rows, keys), [])
        self.assertTrue(all('limits' in row for row in rows))

    def test_missing_balance_and_switch(self):
        # Which measurements could distinguish the two one-condition changes?
        base, stuck, stopped = (1,2),(3,2),(1,0)
        self.assertEqual([8+i-o for i,o in (base,stuck,stopped)],[7,9,9])
        self.assertNotEqual(stuck[0],stopped[0])
        for text in pair(1):
            self.assertIn('0.75',text)
            for t in (10,20):
                vol = 10 + t*Fraction(5,4)
                self.assertIn(f'10 + 1.25 × {t} = {float(vol):g}',text)
            self.assertRegex(text,'开度不变|fixed opening')
            self.assertRegex(text,'第四分钟的两种可能|two possible fourth minutes')

    def test_book_log_is_a_record_not_the_event(self):
        counted = 9
        recorded = 10 + 3*(5-6)
        self.assertEqual(counted-recorded,2)
        for donations, duplicates in [(2,0),(0,2)]:
            self.assertEqual(10+15+donations-(18-duplicates),counted)
        self.assertTrue(all(5-n>=1 for n in range(5)))
        self.assertEqual(3-4,-1)
        for text in pair(1):
            q = re.split(r'\*\*(?:再试一次|Try again)\*\*',text)[1].split('<details>')[0]
            self.assertRegex(q,'账上|log shows')
            self.assertIn(f'10 − 3 = {recorded}',text)
            self.assertIn(f'{counted} − {recorded} = {counted-recorded}',text)

    def test_energy_capacity_and_signed_work(self):
        required = 50*334
        remaining = 20040-required
        capacity = 100*Fraction(42,10)
        self.assertEqual(round(remaining/capacity),8)
        self.assertEqual(round(remaining/(capacity/2)),16)
        # The 15 J to the base cancel when the two systems are added.
        for work in (0,8,-8):
            self.assertEqual((60-15+work)+15,60+work)
        for text in pair(3):
            guess, solution = text.split('核对最后升温的是多少水' if '核对' in text else 'Check how much water warms up')
            self.assertNotIn('3,340 ÷ 420',guess)
            self.assertIn(f'{remaining:,} ÷ {int(capacity)} ≈ {round(remaining/capacity)}',solution)
            self.assertIn(f'45 + 15 = {45+15}',text)
            self.assertIn(f'45 + 8 = {45+8}',text)
            self.assertIn(f'45 − 8 = {45-8}',text)
            self.assertIn(f'3 − 2 = {3-2}',text)
            self.assertIn('152 − 150 = 2',text)

    def test_height_is_not_a_speed(self):
        tiles = [5*Fraction(3,2)**i for i in range(9)]
        self.assertEqual(tiles[:3],[5,7.5,11.25])
        self.assertEqual(round(tiles[-1]),128)
        for text in pair(3):
            self.assertIn(r'5 \times 1.5^8 \approx 128',text)
            self.assertRegex(text,'牌的厚度|tile thickness')
            self.assertRegex(text,'角速度的大小|Angular speed')

    def test_more_dark_beetles_with_fewer_copies(self):
        def count(group):
            return sum('A' in g for g in group), sum(g.count('A') for g in group)
        before = 'AA AA aa aa'.split()
        after = 'Aa Aa Aa aa'.split()
        self.assertEqual(count(before),(2,4))
        self.assertEqual(count(after),(3,3))
        self.assertEqual((10*3,10),(10+20,10))
        for text in pair(4):
            prompt, answer = re.split('核对照片背后的拷贝数|Check the copies behind the photo',text)
            self.assertRegex(prompt,'AA[、,] ?AA[、,] ?aa(?:、| and )aa')
            pattern = 'Aa[、,] ?Aa[、,] ?Aa[、,] ?aa'
            self.assertNotRegex(prompt,pattern)
            self.assertRegex(answer, pattern)
            self.assertIn('10 + 20 = 30',prompt)
            for dark, total in [(2,10),(2+6,10+6),(2+6,10+6+4)]:
                self.assertIn(f'{dark}/{total}',answer)

    def test_boundary_moved_and_gas_converted(self):
        trees = 12-4-5
        for internal, expected in ((5,1), (0,-4)):
            export = 5-internal
            floor = internal-6-1
            net = trees + floor
            self.assertEqual(net,12-4-6-1-export)
            self.assertEqual(net,expected)
        for text in pair(5):
            self.assertIn(f'44 × 12/44 = {44*Fraction(12,12+2*16)}',text)
            self.assertIn('3 − 7 = −4', text)
            self.assertIn('15 − 10 = 5', text)
            self.assertIn('−10 + 6 + 4 = 0', text)
            self.assertRegex(text, '若还漏了一群鱼|if a group of fish')
            self.assertRegex(text, '其他流量不变|all other flows fixed')

    def test_hare_predictions_are_conditional(self):
        baseline, predator, food = 1, 2, 3
        gains = predator-baseline, food-baseline
        for text in pair(5):
            prompt, reply = re.split('核对两项改变合在一起的结果|Check the two changes together', text)
            self.assertNotRegex(prompt, '十一倍|eleven times')
            self.assertIn(f'1 + 1 + 2 = {baseline + sum(gains)}', reply)
            self.assertIn(f'2 × 3 = {food*predator}', reply)
            self.assertRegex(reply, '十一倍|eleven times')

    def test_messenger_and_intervals(self):
        from itertools import combinations
        groups = [range(1,5),range(5,9)]
        edges = [(0,1),(0,5)] + [edge for group in groups for edge in combinations(group,2)]
        def reach(start):
            people = {start}
            for _ in range(2):
                recipients = {v for edge in edges if people.intersection(edge) for v in edge}
                people.update(recipients)
            return people-{start}
        self.assertEqual(len(reach(0)),8)
        self.assertEqual(reach(1),{0,2,3,4,5})
        for text in pair(6):
            self.assertIn('10 − 1 − 4 = 5',text)
            self.assertRegex(text,'两轮就能传遍八人|reaches all eight in two rounds')
            self.assertIn(f'2 + 3 + 3 = {len(reach(0))}', text)
            self.assertIn(f'4 + 1 = {len(reach(1))}', text)
            q, key = re.split(r'\*\*(?:换个条件|Try a new case)\*\*',text)[1].split('<details>',1)
            for width, gap in [(2,18),(1,9)]:
                pitch = width+gap
                distance = (10-1)*pitch
                self.assertNotIn(f'{width} + {gap} = {pitch}',q)
                self.assertIn(f'{width} + {gap} = {pitch}',key)
                self.assertIn(f'9 × {pitch} = {distance}',key)
                self.assertIn(f'{distance} ÷ 4 = {distance/4:g}',key)

    def test_two_squares_and_a_control(self):
        from xml.etree import ElementTree
        shapes = []
        for variant in ('surround','common'):
            stem = 'grey-'+variant+'.svg'
            svg = ElementTree.parse(ROOT/'src/images'/stem).getroot()
            rect = list(svg)
            self.assertEqual(len(rect),4)
            self.assertTrue(all(r.tag.endswith('}rect') for r in rect))
            self.assertEqual(rect[0].get('fill') == rect[1].get('fill'),variant=='common')
            self.assertEqual([r.get('fill') for r in rect[2:]],['#808080']*2)
            shapes.append([r.attrib for r in rect[2:]])
            for text in pair(7):
                prompt, key = re.split('核对图中的两块灰色|Check the two grey squares',text)
                self.assertIn(stem, prompt if variant == 'surround' else key)
                self.assertNotIn('128',prompt)
                self.assertIn('128', key.split('</details>',1)[0])
        self.assertEqual(shapes[0],shapes[1])

    def test_fresh_observations_can_reverse_a_fit(self):
        training, future = (6,8,10), (6,6,6)
        def errors(trips):
            return {p:sum(abs(p-t) for t in trips) for p in (7,8,9)}
        self.assertEqual(errors(training),{7:5,8:4,9:5})
        # The same three total times leave two different waiting histories.
        for walk, wait in ((5, 1), (6, 0)):
            self.assertEqual((walk + wait,) * 3, future)
        for text in pair(7):
            prompt, key = re.split('用新记录复查改过的预测|Check the revised forecast on fresh trips',text)
            self.assertRegex(prompt, '知道等了多久吗|How long did you wait')
            self.assertRegex(key.split('</details>', 1)[0],
                             '走五分钟等一分钟，走六分钟不停|walked five minutes and waited one, or walked six minutes without stopping')
            for guess, total in errors(future).items():
                self.assertIn(f'3 × {guess-6} = {total}',key)
            for speed in (60,40):
                self.assertIn(f'600 ÷ {speed} = {600//speed}', text)
            self.assertIn('3 × 5 = 15',text)

    def test_sliding_bead_has_no_spare_kinetic_energy_at_equality(self):
        # A zero balance is not a proof of a finite-time crossing.
        height = 3
        for text in pair(8):
            self.assertRegex(text, '只滑不转|sliding without rotation')
            self.assertIn(f'{height} − 2 = {height-2}', text)
            self.assertRegex(text, '恰有 3 焦耳动能[^\n]+不能断言会翻过去|Exactly 3 joules[^\n]+cannot guarantee a crossing')
            # First subtract potential energy on the smooth track, then
            # compare the rough track where 3 J are lost to internal energy.
            self.assertEqual(text.count(f'5 − {height} = {5-height}'), 2)

    def test_when_one_water_level_measurement_can_separate_two_accounts(self):
        from source_notes import index
        note, = [item for item in index()['N08'] if item['id'] == 'N08.delay']
        # The limit is on one observed gap, not separately on two gauges.
        gaps = [Fraction(16, 2**week) for week in range(6)]
        self.assertEqual(gaps[:3], [16, 8, 4])
        fixed = gaps[2]
        self.assertEqual(fixed - 1, gaps[3] + 1)
        self.assertLess(gaps[4] + 1, Fraction(5, 2))
        self.assertLess(Fraction(5, 2), fixed - 1)
        for lang in ('zh', 'en'):
            prompt, answer = note['reader'][lang]
            self.assertRegex(prompt, '16、8、4|16 to 8 to 4')
            self.assertNotIn('2.5', prompt)
            self.assertRegex(answer, '3 到 5 和 0 到 2|3 to 5 and 0 to 2')
            self.assertIn('2.5', answer)
            self.assertIn(str(float(gaps[5])), answer)

    def test_two_directions_and_removing_the_feedback(self):
        def step(dial, card, reduction, threshold=4):
            return (dial - reduction * card) <= threshold

        def stationary(dial, reduction):
            return [card for card in (False, True) if step(dial,card,reduction) == card]

        for reduction, both in [(2, [5,6]), (1, [5]), (0, [])]:
            self.assertEqual([d for d in range(3,8) if len(stationary(d,reduction)) == 2], both)
        card = True
        log = []
        for level in (3,4,5,6,7,6,5,4,3):
            card = step(level, card, 2)
            log.append(card)
        self.assertEqual(log,[True]*4 + [False]*3 + [True]*2)
        # One possible redesign. Move the threshold alone and retest
        # both histories at the same dial setting, keeping the one-point rule.
        for start in (True, False):
            card = start
            for _ in range(3):
                card = step(6, card, 1, threshold=5)
                self.assertEqual(card, start)
        for text in pair(8):
            self.assertRegex(text, '从有卡和没卡各试三轮|three rounds from each start')
            for heading, trials in [('核对来回两趟|Check both trips', [(7,2),(5,2)]),
                                    ('核对只减一的规则|Check the one-point rule', [(5,1),(6,1)])]:
                earlier, key = re.split(heading,text)
                for dial, subtract in trials:
                    expression = f'{dial} − {subtract} = {dial-subtract}'
                    self.assertNotIn(expression, earlier)
                    self.assertIn(expression, key.split('</details>',1)[0])
            prompt, key = re.split('再试一次|Try again',text)[-1].split('<details>',1)
            self.assertNotIn('16 ÷ 2',prompt)
            self.assertIn(f'16 ÷ 2 = {16//2}',key)
            self.assertRegex(text, r'高于 0\.20 毫克|exceeded 0\.20 milligrams')
            self.assertRegex(text, r'低于每升 0\.10 毫克|below 0\.10 milligrams')

    def test_two_seating_starts_and_an_independent_edge_count(self):
        seats = {(r,c) for r in range(5) for c in range(6)}
        neighbors = {(r,c): seats & {(r-1,c),(r+1,c),(r,c-1),(r,c+1)} for r,c in seats}
        degrees = Counter(map(len,neighbors.values()))
        self.assertEqual(degrees, {2:4,3:14,4:12})
        edge_count = sum(map(len,neighbors.values()))//2
        self.assertEqual(edge_count,5*5+6*4)
        for text in pair(9):
            prompt, key = re.split('核对座位和连线|Check seats and edges',text)
            self.assertNotIn('98 ÷ 2',prompt)
            self.assertIn(f'{len(seats)} − 4 − 14 = {degrees[4]}',key)
            self.assertIn(f'{2*edge_count} ÷ 2 = {edge_count}',key)
            self.assertIn(f'5 × 5 + 6 × 4 = {edge_count}',key)
            for start in ((0,2),(2,2)):
                first = neighbors[start]
                second = set().union(*(neighbors[s] for s in first)) - first - {start}
                reached = {start} | first | second
                self.assertIn(f'1 + {len(first)} + {len(second)} = {len(reached)}',key)
            self.assertIn('0.6',text)
            self.assertIn('0.8',text)

    def test_feedback_strength_and_delay_can_reverse_the_lead(self):
        def counts(strength, delay):
            previous, current = 0, 1
            result = []
            for _ in range(5):
                removal = strength * (previous if delay else current)
                previous, current = current, 2 * current - removal
                result.append(current)
            return result

        full = counts(1, False)
        half = counts(Fraction(1, 2), False)
        late = counts(1, True)
        self.assertEqual(full, [1]*5)
        self.assertEqual(half, [Fraction(3, 2)**n for n in range(1, 6)])
        self.assertEqual(late, [2, 3, 4, 5, 6])
        self.assertLess(half[2], late[2])
        self.assertGreater(half[4], late[4])
        for lang in ('zh', 'en'):
            text = (ROOT/'src'/lang/'nature/frontier.md').read_text()
            before, key = re.split('核对每轮开头和结尾的数|Check the opening and closing counts', text)
            key = key.split('</details>', 1)[0]
            self.assertNotIn('3.375', before)
            self.assertIn(f'1 × 2 − 1 = {full[0]}', key)
            self.assertIn(f'4.5 − 1.125 = {float(half[2])}', key)
            self.assertIn(f'3 × 2 − 2 = {late[2]}', key)
            self.assertRegex(key, '再算两轮|two more rounds')

    def test_brier_uses_the_matching_date(self):
        outcomes = [(1,0),(0,1)]
        forecasts = [(Fraction(p,10),Fraction(10-p,10)) for p in (8,2,5)]
        def score(f, obs):
            return sum((p-x)**2 for p,x in zip(f,obs,strict=True))/len(obs)
        self.assertEqual({sum(f) for f in forecasts},{1})
        first, swapped = [[score(f,obs) for f in forecasts] for obs in outcomes]
        self.assertEqual(swapped, [first[1],first[0],first[2]])
        self.assertEqual(first,[Fraction(i,100) for i in (4,64,25)])
        for lang in ('zh','en'):
            text = (ROOT/'src'/lang/'nature/frontier.md').read_text()
            task, key = re.split('核对两天的降雨预报|Check the two rain forecasts',text)
            for result in first:
                self.assertNotIn(f'= {float(result)}',task)
                self.assertIn(f'= {float(result)}',key.split('</details>',1)[0])
