"""Recompute the book's illustrations independently of the cited definitions."""
from decimal import Decimal
from fractions import Fraction
from itertools import product
import json
import re
from math import comb
import unittest

from check_evidence import ROOT, REVIEW, sources
from recheck_table_tennis import TABLE, change, summarize
from validate_book import frontmatter_parts


def bodies(prefix):
    for lang in ('zh', 'en'):
        page, = (ROOT/'src'/lang).glob(prefix+'-*.md')
        yield frontmatter_parts(page.read_text())[1]


def count(n, k):
    return sum(comb(n, i) for i in range(k, n + 1))


class ReaderAnswerTests(unittest.TestCase):
    """Recompute examples printed with the sources, in both languages."""

    @classmethod
    def setUpClass(cls):
        cls.records = {r['id']: r for r in json.loads((REVIEW/'sources.json').read_text())}

    def answers(self, key):
        for lang in ('zh', 'en'):
            yield self.records[key]['reader'][lang][1]

    def test_unseen_roster_reverses_the_inference(self):
        # Keep the same selected students in both worlds.
        selected = (8, 2)
        for rejected, direction in [((2, 8), 1), ((10, 0), -1)]:
            totals = [a + b for a, b in zip(selected, rejected)]
            rates = [Fraction(a, total) for a, total in zip(selected, totals)]
            self.assertGreater(direction * (rates[0] - rates[1]), 0)
            for answer in self.answers('P09.mindware'):
                for n, total in zip(selected, totals):
                    self.assertIn(f'{n}/{total}', answer)

    def test_a_correct_degree_sum_can_hide_a_wrong_endpoint(self):
        def counts(edges):
            return [sum(v in e for e in edges) for v in range(1, 5)]

        fixed = [(1, 2), (1, 3), (2, 3)]
        right = counts(fixed + [(2, 4)])
        wrong = counts(fixed + [(1, 4)])
        self.assertEqual(sorted(right), sorted(wrong))
        self.assertEqual(sum(right), 2 * (len(fixed) + 1))
        self.assertNotEqual(right.index(max(right)), wrong.index(max(wrong)))
        for lang, key, separator in [('zh', '沿每条线查两头', '、'),
                                     ('en', 'Follow each line to both ends', ', ')]:
            body = (ROOT / 'src' / lang / 'nature/frontier.md').read_text()
            before, rest = body.split(f'<details><summary>{key}</summary>')
            after, end, _ = rest.partition('</details>')
            self.assertTrue(end)
            for values in (right, wrong):
                sequence = separator.join(map(str, values))
                self.assertNotIn(sequence, before)
                self.assertIn(sequence, after)

    def test_three_frequencies_do_not_select_a_tail_model(self):
        # Both candidate rules must pass through all three given points.
        points = {10: 8, 20: 2, 40: Fraction(1, 2)}
        total = 7200
        obs = {d: total * pct // 100 for d, pct in points.items()}
        products = {d*d*n for d, n in obs.items()}
        self.assertEqual(products, {57600})
        inverse = Fraction(products.pop(), 30**2)
        midpoint = Fraction(obs[20] + obs[40], 2)
        self.assertEqual((inverse, midpoint), (64, 90))
        for lang in ('zh', 'en'):
            prompt, answer = self.records['N06.degree']['reader'][lang]
            self.assertIn('7,200', prompt)
            self.assertNotIn('57,600', prompt)
            for n in list(obs.values()) + [inverse, midpoint]:
                self.assertRegex(answer, rf'(?<![\d,]){n}(?!\d)')
            self.assertIn('144 × 20²', answer)
            self.assertIn('(144 + 36)', answer)
        for body in bodies('nature/06'):
            self.assertRegex(body, r'10. ?20. ?40.*8%. ?2%. ?0\.5%')

    def test_three_independent_guesses_are_not_the_published_trial(self):
        # Place the right answer differently in each trial to avoid relying on its label.
        target = (0, 1, 2)
        guesses = list(product(range(3), repeat=3))
        hits = [sum(a == b for a, b in zip(g, target)) for g in guesses]
        self.assertEqual((hits.count(2), hits.count(3)), (6, 1))
        chance = Fraction(sum(score >= 2 for score in hits), len(guesses))
        for answer in self.answers('P03.match'):
            self.assertIn(str(chance), answer)
            self.assertIn('38.5', answer)
            self.assertIn(f'{116 / 3:.2f}', answer)
        for body in bodies('philosophy/03'):
            before, rest = re.split(
                r'<details><summary>(?:核对两种预期和实际结果|Check both expectations against the result)</summary>',
                body)
            after = rest.split('</details>', 1)[0]
            self.assertIn('116', before)
            for figure in ('38.5', '58.5', f'{116 / 3:.2f}', f'116 ÷ 2 = {116 // 2}', '40'):
                self.assertNotIn(figure, before)
                self.assertIn(figure, after)

    def test_compare_testing_while_holding_restudy_policy_fixed(self):
        # Rounded week-later figures. Conditions are indexed by whether a
        # previously recalled pair stayed in study and in testing, in that order.
        matrix = {(True, True): 80, (True, False): 36,
                  (False, True): 80, (False, False): 33}
        for lang in ('zh', 'en'):
            query, key = self.records['C03']['reader'][lang]
            self.assertIn('mashua', query)
            self.assertNotIn('%', query)
            self.assertIn('boat', key)
            percentages = [int(p) for p in re.findall(r'(\d+)%', key)]
            self.assertEqual(percentages, list(matrix.values()))
            self.assertEqual(key.count('约 80%' if lang == 'zh' else 'about 80%'), 2)
            self.assertRegex(key, '没人提示的值班|shift without prompts')
        self.assertEqual([matrix[study, True] - matrix[study, False]
                          for study in (True, False)], [44, 47])

    def test_interrupted_task_measures_keep_their_denominators(self):
        for lang, (resume, recall) in enumerate([('续做率', '平均回忆数'),
                                                ('resumption', 'mean numbers')]):
            q, answer = self.records['C03.resume']['reader'][('zh', 'en')[lang]]
            self.assertIn('67%', q)
            self.assertNotIn('0.99', q)
            first, second = answer.split(('另看', 'A separate analysis')[lang])
            for fact in ('21', '67%', resume):
                self.assertIn(fact, first)
            for fact in ('38', '0.99', recall):
                self.assertIn(fact, second)

    def test_tangent_does_not_price_an_extra_unit(self):
        for step in [Decimal('0.01'), Decimal('-0.01'), Decimal(1)]:
            rate = ((3 + step)**2 - 3**2) / step
            self.assertEqual(rate - 6, step)
            if step == 1:
                for answer in self.answers('M12.marginal'):
                    self.assertRegex(answer, rf'9\D+16\D+{rate}\D')
                    for expression in ('6h + h²', '6 + h', 'h = 1'):
                        self.assertIn(expression, answer)
            else:
                for answer in self.answers('M12.limit'):
                    self.assertIn(str(rate), answer)
        for body in bodies('math/12'):
            prompt, table, rule = re.split(
                '<details><summary>(?:核对两行读数|Check both rows|核对推导和条件|Derivation and assumptions)</summary>',
                body)
            exercise = re.split(r'(?m)^## (?:实例|Examples)\s*$', prompt)[-1]
            self.assertIn('22.05', exercise)
            self.assertIn('0.001', exercise)
            for size in ('0.01', '0.001'):
                step = Decimal(size)
                speed = (5 * (2 + step)**2 - 20) / step
                self.assertNotIn(str(speed), exercise)
                self.assertIn(str(speed), table.partition('</details>')[0])
            self.assertIn('gt', rule.partition('</details>')[0])

    def test_trade_is_in_the_same_units(self):
        for answer in self.answers('S01.trade'):
            for cloth, wine in [(90, 80), (100, 120)]:
                self.assertIn(f'{cloth} ÷ {wine} = {Fraction(cloth, wine)}', answer)
        self.assertGreater(Fraction(90, 80), Fraction(100, 120))

    def test_overlapping_tasks_and_matching_totals(self):
        base, changed = (6, 8), (5, 9)
        self.assertEqual(sum(base), sum(changed))
        earlier, later = (max(pair) + 4 for pair in [base, changed])
        self.assertLess(earlier, later)
        for answer in self.answers('C07.path'):
            self.assertIn(str(earlier), answer)
            self.assertIn(str(later), answer)
        found, actual = {1, 3}, {1, 2}
        self.assertEqual(len(found), len(actual))
        self.assertEqual((actual - found, found - actual), ({2}, {3}))
        for answer in self.answers('C06.watch'):
            self.assertRegex(answer, '逐颗|individual')

    def test_second_turn_must_be_earned(self):
        sure, draw = (4, 4), (10, 0)
        def play(one, two):
            return [x + (y if x >= 4 else 0) for x, y in product(one, two)]

        choices = [play(x, y) for x, y in product((sure, draw), repeat=2)]
        means = [Fraction(sum(xs), len(xs)) for xs in choices]
        self.assertEqual(means, [8, 9, 7, Fraction(15, 2)])
        self.assertEqual([min(xs) for xs in choices], [8, 4, 0, 0])
        for answer in self.answers('P07.back'):
            self.assertIn(f'4 + 5 = {means[1]}', answer)
            self.assertIn(f'5 + 5 ÷ 2 = {float(means[3])}', answer)

    def test_title_release_and_recall_period_are_distinct(self):
        link = 'https://www.federalreserve.gov/data/documents/sloos-202310-fullreport.pdf'
        self.assertEqual(self.records['S08.survey']['url'], link)
        for body, answer in zip(bodies('society/08'), self.answers('S08.survey'), strict=True):
            for text in (body, answer):
                self.assertRegex(text, '11 月 6 日|November 6')
                self.assertRegex(text, '第三季度|third quarter')
            self.assertRegex(body, '10 月调查|October 2023 survey')
            self.assertRegex(answer, '十月|October')
        self.assertRegex((REVIEW/'early-sources.md').read_text(), r'\| S08-2 \| S08.survey \|')

    def test_change_the_denominator_before_naming_the_group(self):
        for answer in self.answers('L02'):
            self.assertIn(f'96 − 82 = {96 - 82}', answer)
        for answer in self.answers('L05.design'):
            self.assertRegex(answer, rf'300 (?:÷ 5 = |people by five per team to get ){300 // 5}')
        for answer in self.answers('Lfr.table'):
            self.assertIn(f'29 + 28 = {29 + 28}', answer)
        for answer in self.answers('learning_path.chains'):
            self.assertIn('217', answer)
            self.assertIn(str(Decimal('5.2') + 1), answer)

    def test_awake_time_share_is_not_hours_with_a_partner(self):
        self.assertLess(Fraction(15, 2) / 16, Fraction(7, 14))
        for lang, answer in zip(('zh', 'en'), self.answers('Lfr.couples'), strict=True):
            frontier = (ROOT/'src'/lang/'life/frontier.md').read_text()
            self.assertNotIn('47 对老年夫妻', frontier)
            self.assertRegex(answer, '43 对已婚|43 were married')
            self.assertRegex(frontier, '清醒的时间|time awake')
            self.assertRegex(frontier, '证据还不够明确|trend was uncertain')
            self.assertRegex(frontier, '7 ÷ 14 = 50%.*7[.]5')
            self.assertIn('7.6', answer)

    def test_ice_margin_is_smaller_than_the_tabulated_uncertainty_scale(self):
        grams, heat = 50, Decimal(16675)
        kg = Decimal(grams) / 1000
        needed = Decimal('333.427') * grams
        scale = 200 * kg
        margin = heat - needed
        self.assertLess(0, margin)
        self.assertLess(margin, scale)
        self.assertEqual(heat / grams, Decimal('333.5'))
        for body, note in zip(bodies('nature/03'), self.answers('N03.margin'), strict=True):
            first, answer = body.split(f'{heat:,}', 1)[1].split('<details>', 1)
            self.assertNotIn('333.427', first)
            self.assertIn('Feistel_and_Wagner_2006.pdf#page=25', answer.split('</details>')[0])
            self.assertIn(f'50 × 333.427 = {needed:,.2f}', note)
            self.assertIn(f'{heat:,} − {needed:,.2f} = {margin:.2f}', note)
            self.assertIn(f'200 × 0.05 = {int(scale)}', note)
            self.assertRegex(note, '标准不确定度|standard uncertainty')
            self.assertRegex(note, '邻近条件|nearby conditions')

    def test_last_possible_bus_does_not_allow_boarding_time(self):
        leave = 8 * 60 + 30 - 20
        walk = leave - 5
        def time(minutes):
            return '%d:%02d' % divmod(minutes, 60)

        for body in bodies('life/05'):
            start = re.split(r'(?m)^1\. (?:最迟八点半要到|Arrive by 8:30)', body)[1]
            prompt, solution = start.split('<details>', 1)
            answer = solution.split('\n2. ', 1)[0]
            for clock in ('八点十分|' + time(leave), '八点零五分|' + time(walk),
                          '八点零三分|' + time(walk - 2)):
                self.assertNotRegex(prompt, clock)
                self.assertRegex(answer, clock)
            self.assertRegex(answer, '上车|board')


class OpenTextTests(unittest.TestCase):
    def test_table_two_scores_are_counts_of_responses(self):
        # Biber pp. 1150-1151. A shared denominator is not a shared item.
        separate, overlapping = (52, 46, 53), (37, 27, 24)
        first, last = (Fraction(sum(row), 55*3) for row in (separate, overlapping))
        self.assertEqual((round(first*100), round(last*100)), (92, 53))
        self.assertEqual(round((first-last)*1000), 382)
        totals = set()
        for i in range(6):
            # Move a miss from the last five names to a pupil who missed
            # the second question. No pupil misses the same item twice.
            names = [*range(i), *range(9+i, 14)]
            misses = [set(names[:3]), set(range(9)), set(names[3:])]
            self.assertEqual(tuple(55-len(s) for s in misses), separate)
            totals.add(55-len(set.union(*misses)))
        self.assertEqual(totals, set(range(41, 47)))
        for body in bodies('math/05'):
            markers = re.split(r'<summary>(?:每次只挪一个记号|Move one mark)</summary>', body)
            self.assertEqual(len(markers), 2)
            demo = markers[1].split('</details>')[0]
            self.assertEqual(list(map(int, re.findall(r'\d+', demo)))[-10:],
                             [1,9,10,12,13,14,10,14,1,5])

    def test_death_records_and_a_map_can_share_an_error(self):
        # Graunt, ch. XI.4–7. Distinguish deaths per family from the fraction
        # of families with at least one death and keep his rounding visible.
        self.assertEqual(round(13_000 / Fraction(3, 11)), 47_667)
        self.assertEqual(48_000 * 8, 384_000)
        self.assertEqual(round(Fraction(13_000, 3_200)) * 11_880, 47_520)
        by_family = [2, 1] + [0] * 9
        self.assertEqual(sum(by_family), 3)
        self.assertEqual(sum(bool(n) for n in by_family), 2)
        deaths = sum(by_family)
        total = deaths + 3
        self.assertEqual(total / Fraction(deaths, len(by_family)), 22)
        self.assertEqual(len(by_family) / Fraction(deaths, total), 22)
        self.assertEqual(len(by_family) + 33, 44)
        for outside in (11, 33):
            # Keep the same two death counts and the known inside count.
            self.assertEqual(outside >= 12, len(by_family) + outside == 44)
            self.assertEqual(Fraction(3, outside), Fraction(3 if outside == 11 else 1, 11))
        for body in bodies('math/02'):
            self.assertRegex(body, r'13,000 ÷ 3 × 11.*47,667.*48,000.*384,000')
            self.assertRegex(body, r'11,880.*3,200.*47,520')
            prompt, solution = body.split('id="two-towns"', 1)[1].split('<details>', 1)
            self.assertRegex(prompt, r'11 户|eleven families')
            self.assertRegex(prompt, r'两座|two towns')
            self.assertNotRegex(prompt, r'22|33|44|第十二|twelfth')
            key = solution.split('</details>', 1)[0]
            self.assertRegex(key, r'(?s)22.*22.*11\s*[+＋]\s*33\s*[=＝]\s*44')
            self.assertRegex(key, r'第十二户|twelfth family')

    def test_openstax_guide_tracks_current_claims_and_exact_sections(self):
        records = json.loads((REVIEW/'sources.json').read_text())
        expected = {r['id']: r['url'] for r in records
                    if r['url'].startswith('https://openstax.org/books/')}
        seen, pages = {}, set()
        for row in (REVIEW/'openstax.md').read_text().splitlines():
            if not row.startswith('| ') or row.startswith('| 位置 |'):
                continue
            ids, source, support, trial = row.strip('|').split('|')
            url = re.fullmatch(r'\[[^\]]+\]\((https://openstax\.org/books/[^)]+)\)',
                               source.strip()).group(1)
            self.assertNotIn(url, pages)
            pages.add(url)
            self.assertTrue(support.strip() and trial.strip())
            for key in ids.strip().split('、'):
                self.assertNotIn(key, seen)
                seen[key] = url
        self.assertEqual(seen, expected)
        self.assertIn(f'列出 {len(seen)} 个位置可自行核对的步骤',
                      (REVIEW.parent/'REVIEW.md').read_text())
        self.assertIn(f'中 {len(seen)} 个引用位置', (REVIEW/'openstax.md').read_text())
        self.assertIn(f'现有 {len(seen)} 个引用位置对应的 {len(pages)} 页',
                      (REVIEW/'workflow.md').read_text())
        for key in ('N06.torque', 'learning_path.torque'):
            self.assertTrue(seen[key].endswith('/10-6-torque'))
        self.assertTrue(seen['P05.testimony'].endswith('/7-3-justification'))
        self.assertEqual(seen['P02.sound'], seen['M09.sound'])

    def test_rounded_latent_heats_straddle_the_same_input(self):
        heat, grams = 16675, 50
        need = [grams * value for value in (333, 334)]
        self.assertEqual([heat - x for x in need], [25, -25])
        for body in bodies('nature/03'):
            prompt, rest = body.split(f'{heat:,}', 1)[1].split('<details>', 1)
            answer = rest.split('</details>', 1)[0]
            for amount in need:
                self.assertNotIn(f'{amount:,}', prompt)
                self.assertIn(f'{amount:,}', answer)
            self.assertRegex(prompt, '/1-5-phase-changes')
            self.assertRegex(prompt, '/11-3-phase-change-and-latent-heat')
            self.assertRegex(answer, '差 25|25 short')
            self.assertRegex(answer, '多出 25|25 to spare')
            self.assertRegex(answer, '误差范围|error bounds')

    def test_paper_schedule_separates_true_premises_from_validity(self):
        days = list(product([False, True], repeat=2))  # print, online
        self.assertEqual([(p, o) for p, o in days if (p or o) and not p],
                         [(False, True)])
        counterexamples = [(p, o) for p, o in days if (p or o) and o and p]
        self.assertEqual(counterexamples, [(True, True)])
        for body in bodies('philosophy/02'):
            exercise = re.split('请替编辑部排一份日程|Can you schedule a day', body)[1]
            prompt, rest = exercise.split('<details>', 1)
            answer = rest.split('</details>', 1)[0]
            self.assertNotRegex(prompt, '八点|at eight')
            self.assertRegex(answer, '八点发电子版，九点发纸版|online edition at eight.*print edition at nine')
            self.assertRegex(answer, '结论却错了|conclusion is false')

    def test_weekend_weights_and_shared_minutes(self):
        weekends = [(10, 6), (6, 10)]
        self.assertEqual({(a+b)/2 for a, b in weekends}, {8})
        for body in bodies('life/06'):
            for a, b in weekends:
                weighted = a + 2*b
                self.assertIn(f'{a} + {b} + {b} = {weighted}', body)
                self.assertIn(f'{weighted/3:.2f}', body)
            self.assertRegex(body, '两份都符合原话|Both fit')
        for body in bodies('life/09'):
            plan = 4 * 15
            actual = sum([15, 5, 10, 10])
            gap = plan - actual
            for expression in (f'4 × 15 = {plan}', f'15 + 5 + 10 + 10 = {actual}',
                               f'{plan} − {actual} = {gap}', f'{gap}/{plan}', str(Fraction(gap, plan))):
                self.assertIn(expression, body)
            self.assertRegex(body, '没来那天|day you missed')

    def test_which_daily_rates_can_guarantee_a_lead(self):
        """Check the examples as exact fractions. The all-days argument is in Mathematics.lean."""
        score = slow = floor = varied = Fraction(1)
        start, rates = [], []
        for day in range(1, 81):
            gain = (2 - score) / 2
            rates.append(gain / score)
            score += gain
            start.append(score)
            slow += Fraction(1, 2)
            self.assertEqual(2 + day - slow, 1 + Fraction(day, 2))
            self.assertEqual(2 - score, Fraction(1, 2**day))
            floor *= Fraction(11, 10)
            varied *= Fraction(11 if day % 2 else 12, 10)
            self.assertLessEqual(floor, varied)
        self.assertEqual(start[:3], [Fraction(3, 2), Fraction(7, 4), Fraction(15, 8)])
        self.assertEqual(rates[:2], [Fraction(1, 2), Fraction(1, 6)])
        self.assertGreater(min(rates), 0)
        self.assertGreater(floor, 82)
        for body, ask, first, last in zip(bodies('math/03'),
                ('永远追不上的规则', 'leaves you behind forever'),
                ('每天加半分就行', 'Add half a point a day'),
                ('让另一个人也从 1 分起', 'Start a third player')):
            sequence = body.split(ask, 1)[1].split('\n### ', 1)[0]
            lead, hint, simple, gap, bound = sequence.split('<details>')
            self.assertNotIn('1.875', lead + hint + simple)
            self.assertIn(first, simple)
            self.assertIn('1/3', simple)
            self.assertIn('1.875', gap)
            self.assertIn('1/6', gap)
            self.assertIn(last, bound)
            # Both follow-ups must remain available without reading any worked solution.
            self.assertRegex(simple.split('</details>')[1], r'重开一局|Start over')
            self.assertIn('10%', gap.split('</details>')[1])
            self.assertNotIn('1.875', gap.split('</details>')[1])

    def test_diary_compounding_and_opportunities(self):
        gain, loss = Decimal('1.01'), Decimal('0.99')
        days = (2, 3, 7, 30, 365)
        expected = [format(100 * gain**n, '.4f' if n == 3 else '.2f') for n in days]
        expected += [format(gain**365, '.2f'), format(100 * loss**365, '.2f')]
        for body in bodies('life/02'):
            prompt, rest = body.split('<details>', 1)
            answer, limits = rest.split('</details>', 1)
            for value in expected:
                self.assertNotIn(value, prompt)
                self.assertIn(value, answer)
            self.assertRegex(limits, '满分就是一百|ceiling of 100')
            for started, free in ((3, 4), (4, 6)):
                numerator = Fraction(started, free) * 12
                self.assertIn(f'{started}/{free} = {numerator}/12', limits)

    def test_passing_mix_can_hide_two_unimproved_rates(self):
        long = (3, 5)
        totals = [(3, 10), (6, 30)]
        shorts = [(m-long[0], n-long[1]) for m, n in totals]
        self.assertGreater(Fraction(*totals[0]), Fraction(*totals[1]))
        self.assertLess(Fraction(*shorts[0]), Fraction(*shorts[1]))
        for body in bodies('life/04'):
            prompt, rest = body.split('<details>', 1)
            answer = rest.split('</details>', 1)[0]
            self.assertRegex(prompt, '各有五次长传，都失误三次|five long passes with three misses')
            for (m, n), (u, v) in zip(totals, shorts):
                self.assertIn(f'{n} − {long[1]} = {v}', answer)
                self.assertIn(f'{m} − {long[0]} = {u}', answer)
            for m, n in (shorts[1], long):
                step = f'{m} ÷ {n} = {m/n:.0%}'
                self.assertNotIn(step, prompt)
                self.assertIn(step, answer)
            self.assertIn(f'46 + 2 = {46 + 2}', prompt)
            self.assertIn(f'8 − 6 = {8 - 6}', rest)

    def test_iceberg_direction_of_condition(self):
        for body in bodies('life/03'):
            prompt, rest = body.split('<details>', 1)
            answer = rest.split('</details>', 1)[0]
            counts = re.findall(r'(?m)^\| [^|]+ \| (\d+) \| (\d+) \|$', prompt)
            self.assertEqual(counts, [('4', '3'), ('6', '0')])
            changed, both = map(int, counts[0])
            unchanged, other_slaps = map(int, counts[1])
            self.assertEqual(changed + unchanged, 10)
            self.assertRegex(prompt, '只有改要求.*只要改要求|only when requirements changed.*whenever requirements changed')
            slaps = both + other_slaps
            for denominator in (slaps, changed):
                expression = f'{both} ÷ {denominator} = {both/denominator:.0%}'
                self.assertNotIn(expression, prompt)
                self.assertIn(expression, answer)
            self.assertEqual(changed - both, 1)
            self.assertRegex(answer, '推翻乙|refutes B')

    def test_radio_handoff_before_worked_card(self):
        gaps, minutes, slot, play = 3, 5, 15, 12
        self.assertLess(minutes, play)
        self.assertLess(slot - play, 4)
        for body in bodies('craft/09'):
            prompt, rest = body.split('<details>', 1)
            example, followup = rest.split('</details>', 1)
            self.assertNotIn('A17', prompt)
            self.assertIn(f'{gaps} × {minutes} = {gaps*minutes}', example)
            self.assertIn(f'{slot} − {play} = {slot-play}', example)
            self.assertRegex(example, 'A17.*A71.*(撤掉批准表|remove the log)')
            self.assertRegex(example, '停播|hold the broadcast')
            self.assertRegex(followup, 'AI.*(独立记录|independent record)')

    def test_trial_and_fallback_depend_on_deadlines(self):
        borrow, purchase, sale = 30, 80, 70
        start, last_bus = 40, 50
        for body in bodies('life/07'):
            for before, after in [(purchase, sale), (borrow, purchase-sale), (purchase, borrow)]:
                self.assertIn(f'{before} − {after} = {before-after}', body)
            example = body.split(f'20:{start}', 1)[1].split('\n###', 1)[0]
            self.assertIn(f'20:{last_bus}', example)
            for walk in [12, 8]:
                self.assertIn(f'20:{start+walk}', example)
            self.assertGreater(start + 8 + 3, last_bus)
            self.assertRegex(example, '三分钟的拖堂|three-minute overrun')
            answer = body.rsplit('<details>', 1)[1]
            self.assertRegex(answer, '自动承诺一年|binds you for a year')
            self.assertRegex(answer, '只多付一天|one day’s fee')

    def test_energy_and_team_comparisons(self):
        for body, title in zip(bodies('life/07'), ('核对两个早晨的记录', 'Check the two mornings'), strict=True):
            marker = f'<details><summary>{title}</summary>'
            self.assertEqual(body.count(marker), 1)
            answer = body.split(marker)[1].split('</details>', 1)[0]
            misses = [10 - found for found in (6, 9)]
            for found, missed in zip((6, 9), misses):
                self.assertIn(f'10 − {found} = {missed}', answer)
            self.assertIn(f'{misses[0]} − {misses[1]} = {misses[0]-misses[1]}', answer)
        for body in bodies('life/05'):
            prompt, answer = body.split('<details>')[1:3]
            prompt = prompt.split('</details>', 1)[1]
            answer = answer.split('</details>', 1)[0]
            self.assertRegex(prompt, r'前五轮.*后五轮|rounds 1 to 5.*rounds 6 to 10')
            self.assertRegex(prompt, '能让同一队拿两奖吗|one team both prizes')
            self.assertNotRegex(prompt, r'仍比甲低|two points behind|7 分升到 10 分|7 to 10')
            for start, finish in ((8, 9), (4, 7)):
                self.assertIn(f'{finish} − {start} = {finish-start}', answer)
            self.assertRegex(answer, '7 分升到 10 分|7 to 10')

    def test_subjective_sleepiness_and_sustained_attention_are_separate(self):
        for body in bodies('life/07'):
            report, = (p for p in body.split('\n\n') if 'PMC4763363' in p and '56 ' in p)
            self.assertRegex(report, '困倦自评分先升后趋稳|sleepiness ratings rose then levelled off')
            self.assertRegex(report, '超过半秒的次数却还在增加|over half a second kept rising')
            self.assertRegex(report, '别为了比较而少睡|Never cut sleep')

    def test_score_sheet_uses_best_two_and_checks_changes_independently(self):
        # Invented attempts. One missing attempt, one serving hit and a tie.
        row = dict.fromkeys('FGHIJKLMNOPQRSTUVWXYZ', 0)
        row.update(F=3, G=8, H=4, I=1, J=4, K='-', O=1, P=13.5,
                   Q=13, R=14, AA=13.5, AB=0, AH=7)
        self.assertEqual(change(row), 0)
        for col in ('P', 'AA', 'AB'):
            with self.assertRaisesRegex(ValueError, 'totals'):
                change(row | {col: 10})
        with self.assertRaisesRegex(ValueError, 'two attempts'):
            change(row | {'J': '-'})
        self.assertEqual(summarize([-1, 0, .5, 20, 20.5]), (1, 1, 2, 1, 40))

    def test_table_tennis_tie_changes_the_count_but_not_the_mean(self):
        for lang, body in zip(('zh', 'en'), bodies('life/04'), strict=True):
            self.assertIn('](frontier.md#score-sheet)', body)
            frontier = (ROOT/'src'/lang/'life/frontier.md').read_text()
            group, key = frontier.split('id="score-sheet">', 1)[1].split('<details>', 1)
            key = key.split('</details>', 1)[0]
            self.assertIn('https://osf.io/vmnz6/', group)
            self.assertNotRegex(group, '5 [+] 18 = 23|30[.]52|97[.]47')
            rows = [tuple(map(float, re.findall(r'\d+(?:\.\d+)?', line)))
                    for line in group.splitlines() if re.match(r'^\| [^|]+\| \d', line)]
            self.assertEqual(rows, list(TABLE.values()))
            for down, tie, small, large, gain in TABLE.values():
                count = down + tie + small + large
                self.assertIn(f'{small} + {large} = {small + large}', key)
                self.assertIn(f'{gain} ÷ {count} ≈ {gain / count:.2f}', key)
            self.assertIn('23 + 1 = 24', key)
            self.assertRegex(key, '还不知道作者当时怎样数的|cannot tell us how the authors counted')

    def test_free_minutes_need_a_continuous_slot(self):
        for lang, link in [('zh','哪条提醒值得打断你'), ('en','which-alert-is-worth-an-interruption')]:
            chapter, = (ROOT/'src'/lang/'craft').glob('08-*.md')
            self.assertIn('frontier.md#'+link, chapter.read_text())
            body = (chapter.parent/'frontier.md').read_text()
            for gaps in (6, 4):
                self.assertIn(f'{gaps} × 5 = {gaps*5}', body)

    def test_handoff_elapsed_and_labour(self):
        drawing, layout = 6, 8
        solo = drawing + layout
        parallel = max(drawing, layout)
        for body in bodies('craft/07'):
            prompt, after = body.split('<details>', 1)
            answer = after.split('</details>', 1)[0]
            for check in (4, 7):
                finish = parallel + check
                equation = f'{parallel} + {check} = {finish}'
                self.assertNotIn(equation, prompt)
                self.assertIn(equation, answer)
                self.assertEqual(finish < solo, check == 4)
            self.assertIn(f'{drawing} + {layout} + 2 × 4 = {solo + 2 * 4}', answer)

    def test_relay_handover_time(self):
        speakers, minutes, budget = 3, 4, 10
        speaking = speakers * minutes
        handovers = (speakers - 1) * Fraction(1, 2)
        for body in bodies('craft/07'):
            key = body.split('<details>')[2].split('</details>')[0]
            self.assertIn(f'{speakers} × {minutes} = {speaking}', key)
            self.assertIn(f'{speakers-1} × 0.5 = {handovers}', key)
            self.assertIn(f'{speaking} + {handovers} − {budget} = {speaking+handovers-budget}', key)

    def test_proofreading_unread_pages(self):
        total = 20
        for body in bodies('craft/03'):
            label = '核对交稿时还剩多少错字' if '核对交稿' in body else 'Check the errors left at handoff'
            prompt, answer = body.split(f'<details><summary>{label}</summary>')
            solution = answer.split('</details>', 1)[0]
            self.assertNotIn('20 − 11 = 9', prompt)
            self.assertIn(f'{total} − 4 = {total - 4}', solution)
            reached, missed = 12, 1
            caught = reached - missed
            remaining = total - reached + missed
            self.assertIn(f'{reached} − {missed} = {caught}', solution)
            self.assertIn(f'{total} − {caught} = {remaining}', solution)
            self.assertGreater(remaining, 4)

    def test_gain_precedes_overtaking(self):
        balance = Fraction(100)
        gains = []
        for day in range(1, 4):
            gains.append(balance / 10)
            balance += gains[-1]
        self.assertEqual([g > 12 for g in gains], [False, False, True])
        rival = 100 + day * 12
        self.assertEqual(rival - balance, Fraction(29, 10))
        first_lead = next(t for t in range(21) if 2**t > 1 + 100*t)
        self.assertEqual(first_lead, 10)
        for body in bodies('math/03'):
            prompt, rest = re.split(
                r'<details><summary>(?:核对每天新增的量|Check the daily gains)</summary>', body)
            answer, later = rest.split('</details>', 1)
            self.assertNotIn('133.1', prompt)
            for value in (gains[-1], balance, rival - balance):
                self.assertIn(f'{float(value):.1f}', answer)
            self.assertIn(str(rival), answer)
            for day in (9, first_lead, 20):
                self.assertIn(f'| {day} | {1 + 100*day} | {2**day} |', later)

    def test_growth_of_the_whole_and_the_rate_per_hundred(self):
        per_hundred = [10 - 2*(k-1) for k in range(1, 7)]
        total = [k*r for k, r in enumerate(per_hundred, 1)]
        self.assertEqual(total, [10, 16, 18, 16, 10, 0])
        for body in bodies('math/03'):
            task, key = re.split(
                r'<details><summary>(?:把每百人的速度|Go from the rate per hundred)', body)
            self.assertNotIn('2 × 8', task)
            self.assertRegex(key.split('</details>', 1)[0], r'2 × 8.*16.*100\s*[+＋]\s*5 × 100.*600')

    def test_partial_pond_is_not_an_elapsed_time(self):
        area = Fraction(47, 16*16)
        self.assertEqual(f'{float(area):.1%}', '18.4%')
        for body in bodies('math/03'):
            pond = body.split('id="pond-clock"', 1)[1]
            task, answer = pond.split('<details>', 1)
            self.assertRegex(task, r'16.*16.*47')
            self.assertNotRegex(task, r'41%|50%|67%|18\.4%')
            self.assertRegex(answer.split('</details>', 1)[0],
                             r'47 ÷ 256.*18\.4%.*50%.*67%.*41%.*50%')

    def test_unaided_comparison_after_library(self):
        for body in bodies('philosophy/09'):
            prompt, rest = body.split('</details>', 1)[1].split('<details>', 1)
            answer = rest.split('</details>', 1)[0]
            self.assertRegex(prompt, '没人提醒|without a hint')
            self.assertRegex(answer, '落选者|rejected applicants')
            self.assertRegex(answer, '体能|initial fitness')
            self.assertRegex(answer, '珀金斯|Perkins')

    def test_library_reply_before_cues(self):
        for body in bodies('philosophy/09'):
            prompt, rest = body.split('<details>', 1)
            answer, later = rest.split('</details>', 1)
            self.assertIn('AI', prompt)
            self.assertNotIn('90%', prompt)
            self.assertRegex(later, '停下来想一想|Stop and Think')
            totals = []
            for done, correct in ((20, 18), (30, 24)):
                self.assertIn(f'{correct} ÷ {done} = {correct/done:.0%}', answer)
                left, wrong = 40 - done, done - correct
                self.assertIn(f'{left} + {wrong} × 2 = {left + wrong*2}', answer)
                self.assertIn(str(left + wrong*3), answer)
                totals.append((left + wrong*2, left + wrong*3))
            self.assertGreater(totals[0][0], totals[1][0])
            self.assertLess(totals[0][1], totals[1][1])

    def test_fair_coin_tails(self):
        cases = count(100, 70)
        p = Fraction(cases, 2**100)
        for body in bodies('math/01'):
            for number in (str(cases), str(2**100), f'{float(p):.8f}', f'{float(2*p):.7f}',
                           f'{2*count(100,60)/2**100:.2%}', f'{count(10,7)/2**10:.1%}'):
                self.assertIn(number, body.replace(r'\%', '%'))

    def test_receipts_and_refinancing(self):
        principal, interest = 10, 2
        gaps = [max(0, principal + interest - cash) for cash in (12, 5, 1)]
        self.assertEqual(gaps, [0, 7, 11])
        for zh, body in zip((True, False), bodies('society/08'), strict=True):
            self.assertIn(f'还缺 {gaps[1]} 元' if zh else f'gap of {gaps[1]}', body)
            self.assertIn(f'共缺 {gaps[2]} 元' if zh else f'{gaps[2]} in total', body)
            self.assertIn(f'{gaps[1]} 元存款' if zh else f'{gaps[1]} in savings', body)
        for zh, body in zip((True, False), bodies('society/06'), strict=True):
            self.assertIn(f'多了 {108-103} 元' if zh else f'{108-103} more in interest', body)
            self.assertIn(f'少收了 {103-90} 元' if zh else f'{103-90} less', body)

    def test_approval_mix_changes_the_total(self):
        for body in bodies('society/08'):
            label = '核对两组申请' if '核对两组申请' in body else 'Check the two groups of applications'
            prompt, rest = body.split(f'<details><summary>{label}</summary>')
            answer = rest.split('</details>', 1)[0]
            records = re.findall(r'(?m)^\| [^|]+ \| (\d+) / (\d+) \| (\d+) / (\d+) \|$', answer)
            self.assertEqual(len(records), 2)
            overall = []
            for record in records:
                a, n, b, k = map(int, record)
                self.assertEqual((Fraction(a,n), Fraction(b,k)), (Fraction(4,5), Fraction(2,5)))
                self.assertEqual(n + k, 20)
                self.assertIn(f'{a} + {b} = {a+b}', answer)
                overall.append(a+b)
                self.assertIn(f'{a+b} ÷ {n+k} = {(a+b)/(n+k):.0%}', answer)
            self.assertEqual(overall, [12, 10])
            self.assertNotRegex(prompt, '8 / 10|6 / 15')
            self.assertRegex(answer, '不能证明门槛没变|cannot prove the rules stayed')

    def test_diffusion_has_an_alternative_route(self):
        for body in bodies('society/07'):
            prompt, rest = body.split('核对播音稿的时间' if '播音稿' in body else 'Check the script’s timestamp')
            answer = rest.split('</details>', 1)[0]
            self.assertRegex(prompt, '另一种可能|another possible route')
            self.assertNotRegex(prompt, '七点半|7:30')
            self.assertRegex(answer, '七点半|7:30')
            self.assertRegex(answer, '只有校报改过|changed only in the paper')

    def test_ticket_entropy_and_question_cost(self):
        from math import log2
        tickets = 'AABC'
        probabilities = [tickets.count(label)/len(tickets) for label in set(tickets)]
        entropy = -sum(p * log2(p) for p in probabilities)
        def cost(first):
            return sum(1 if label == first else 2 for label in tickets)/len(tickets)
        self.assertEqual((entropy, cost('A'), cost('B')), (1.5, 1.5, 1.75))
        for zh, body in zip((True, False), bodies('society/07'), strict=True):
            self.assertIn('一点五比特' if zh else f'{entropy} bits', body)
            self.assertIn(str(cost('B')), body)

    def test_reopening_rule(self):
        def readings(reopen):
            volume, inflow = 5, 3
            out = []
            for minute in range(1, 7):
                volume += inflow - 2
                out.append(volume)
                if minute == 3:
                    inflow = 1
                if reopen and volume == 6 and inflow == 1:
                    inflow = 3
            return out
        low, switched = readings(False), readings(True)
        self.assertEqual(low[:5], switched[:5])
        self.assertEqual((low[-1], switched[-1]), (5, 7))
        for body in bodies('nature/01'):
            for trace in (low, switched):
                self.assertIn(', '.join(map(str, trace[-3:])), body.replace('、', ', '))

    def test_car_update_order(self):
        cars = set(range(1, 6))
        spaces = set(range(1, 7))
        def update(occupied, order):
            result = occupied.copy()
            for car in order:
                dest = car % 6 + 1
                if dest not in occupied:
                    result.remove(car)
                    result.add(dest)
            return result
        parallel = update(cars, cars)
        self.assertEqual(spaces - parallel, {5})
        self.assertEqual(spaces - update(parallel, parallel), {4})
        sequential = cars.copy()
        for car in range(5, 0, -1):
            sequential = update(sequential, [car])
        self.assertEqual(spaces - sequential, {1})
        switched = cars.copy()
        for car in (4,5,3,2,1):
            switched = update(switched,[car])
        self.assertEqual(switched,parallel)
        for zh, body in zip((True, False), bodies('nature/02'), strict=True):
            worked, retry = body.split('**再试一次**' if zh else '**Try again**')
            order = '四、五、三、二、一' if zh else 'four, five, three, two and one'
            self.assertIn('空位从第六格一路退到第一格' if zh else 'gap travels from six to one', worked)
            self.assertNotIn(order, worked)
            prompt, key = retry.split('<details>')
            self.assertIn(order, prompt)
            self.assertIn('五号格空着' if zh else 'Space five ends empty', key)
            for expected in ('1 + 3 = 4','1, 2, 4','1, 3, 5','2, 4, 6'):
                self.assertIn(expected, worked.replace('、', ', '))

    def test_bridge_parity(self):
        edges = ['AB', 'AB', 'AC', 'AC', 'AD', 'BD', 'CD']
        degrees = [sum(v in edge for edge in edges) for v in 'ABCD']
        self.assertEqual(sum(degrees), 2 * len(edges))
        self.assertGreater(sum(n % 2 for n in degrees), 2)
        for body in bodies('nature/06'):
            self.assertIn(', '.join(map(str, degrees)), body.replace('、', ', '))

    def test_route_learning_needs_a_comparison(self):
        for body in bodies('nature/02'):
            before, after = body.split('2016 年的后续实验' if '第七次' in body else 'In a 2016 follow-up')
            self.assertRegex(before, '第一处岔路|the first fork')
            self.assertRegex(before, '不能解释那群行军蚁|does not explain why the army ants')
            self.assertRegex(after, '两组都可能|Both groups may have learned')

    def test_clear_gap_versus_pitch(self):
        height, thickness, reading = 10, 2, 11
        self.assertLess(reading - thickness, height)
        self.assertGreater(reading, height)
        for body in bodies('nature/06'):
            prompt, answer = body.split('核对尺子的两个端点' if '净空隙' in body else 'Check the ruler endpoints')
            self.assertRegex(prompt, '底边都不滑|Neither base slips')
            self.assertIn(f'{reading} − {thickness} = {reading - thickness}', answer)
            self.assertRegex(answer, '滑动|sliding')

    def test_trip_forecasts_and_refit(self):
        for body in bodies('nature/07'):
            prompt, rest = body.split('核对接下来三次行程' if '三次行程' in body else 'Check the next three trips')
            answer = rest.split('</details>', 1)[0]
            trips = [int(x) for x in re.findall(r'[0-9]+', answer)[:3]]
            self.assertEqual(trips, [6, 8, 10])
            for prediction in (5 + 4, 5 + 2, 8):
                errors = [abs(prediction - trip) for trip in trips]
                total = ' + '.join(map(str, errors)) + f' = {sum(errors)}'
                self.assertNotIn(total, prompt)
                self.assertIn(total, answer)
            self.assertRegex(answer, '没用来定规则|unused when setting the rules')

    def test_similar_domino_rows(self):
        from math import sqrt
        lengths = [Fraction(d*s, h) for d, s, h in [(1, 2, 10), (4, 8, 40)]]
        self.assertEqual(0.5 * sqrt(lengths[1]/lengths[0]), 1)
        for body in bodies('nature/06'):
            for length in lengths:
                self.assertIn('= '+str(float(length)), body)
            self.assertIn(r'v \approx C\sqrt{gds/h}', body)

    def test_visible_colours_leave_copy_counts_open(self):
        from itertools import product
        records = product(('aa', 'Aa', 'AA'), repeat=4)
        copies = {sum(g.count('A') for g in row) for row in records
                  if sum('A' in g for g in row) == 3}
        self.assertEqual(copies, {3, 4, 5, 6})
        for body in bodies('nature/04'):
            for bound in (min(copies), max(copies)):
                self.assertIn(f'{bound}/8', body)

    def test_garden_allocation(self):
        def total(east, rates=(6, 2)):
            return east * rates[0] + (4 - east) * rates[1]
        before, after, balanced = map(total, (3, 1, 2))
        self.assertEqual(Fraction(before-after, before), Fraction(2, 5))
        self.assertEqual(total(2, (5, 3)), balanced)
        for body in bodies('nature/09'):
            for expr, value in [('3 × 6 + 2', before), ('6 + 3 × 2', after),
                                ('2 × 6 + 2 × 2', balanced)]:
                self.assertIn(f'{expr} = {value}', body)
            self.assertIn('8 ÷ 20 = 40%', body)

    def test_error_can_rise(self):
        def outside(n):
            return Fraction(sum(comb(n, i) for i in range(n+1)
                                if abs(Fraction(i, n)-Fraction(1, 2)) > Fraction(1, 10)), 2**n)
        self.assertEqual((outside(2), outside(3)), (Fraction(1, 2), 1))

    def test_denominators(self):
        genes = ['AA', 'Aa', 'Aa', 'aa']
        trait = Fraction(sum('A' in pair for pair in genes), len(genes))
        copies = ''.join(genes)
        allele = Fraction(copies.count('A'), len(copies))
        for body in bodies('nature/04'):
            self.assertIn(str(trait), body)
            self.assertIn(f"{copies.count('A')}/{len(copies)}={allele}",
                          body.replace(' ', '').replace('＝', '='))

    def test_misdirected_reference(self):
        rows = json.loads((REVIEW/'sources.json').read_text())
        row = next(r for r in rows if r['id'] == 'M01.tails')
        row['url'] = next(r['url'] for r in rows if r['id'] == 'C03.memory')
        with self.assertRaisesRegex(ValueError, 'source mismatch'):
            sources(rows)

    def test_galton_table_keeps_the_discrepancy_visible(self):
        # Galton (1886), pp. 247–248, Table I. These margins describe the same cases.
        evidence = json.loads((REVIEW/'sources.json').read_text())
        source, = [row for row in evidence if row['id'] == 'M02.height']
        for lang, body in zip(('zh', 'en'), bodies('math/02'), strict=True):
            text = body.split('1.08', 1)[1]
            task, rest = text.split('<details>', 1)
            gaps, rest = rest.split('</details>', 1)
            marks = [Decimal(x) for x in re.findall(r'\d+\.\d+', task)]
            a, b, c, d = marks[-4:]
            self.assertEqual([a, b, c, d], list(map(Decimal, ('70.5', '65.5', '69.5', '66.7'))))
            self.assertTrue(b < d < c < a)
            self.assertNotIn('2.8', task)
            self.assertIn(f'{a} − {b} = {(a-b).normalize()}', gaps)
            self.assertIn(f'{c} − {d} = {c-d}', gaps)
            self.assertIn(source['limits'][int(lang == 'en')], gaps)
            task, answer = rest.split('<details>', 1)
            self.assertIn('930', task)
            self.assertNotIn('928', task)
            def numbers(text):
                return [int(x) for x in re.findall(r'\d+', text)]

            rows = numbers(task.split('930')[1])
            self.assertEqual(rows, [4, 19, 43, 68, 183, 219, 211, 78, 66, 23, 14])
            cols = [5, 7, 32, 59, 48, 117, 138, 120, 167, 99, 64, 41, 17, 14]
            self.assertEqual(numbers(source['reader'][lang][1].split('928')[0])[-14:], cols)
            self.assertEqual(sum(cols), sum(rows))
            self.assertEqual(930 - sum(rows), 2)
            caption = answer.split('</details>')[0]
            self.assertIn(f'{sum(rows[:5])} + {sum(rows[5:])} = {sum(cols)}', caption)
            self.assertIn('205', caption)

    def test_changed_outflow_compares_the_same_times(self):
        for body in bodies('nature/01'):
            task, answer = body.split('0.75', 1)[1].split('<details>', 1)
            self.assertNotIn('22.5', task)
            answer = answer.split('</details>')[0]
            for t in (10, 20):
                before = 10 + (2 - 1.5) * t
                after = 10 + (2 - 0.75) * t
                self.assertIn(f'10 + 1.25 × {t} = {after:g}', answer)
                self.assertIn(f'{after:g} − {before:g} = {0.75*t:g}', answer)

    def test_equal_summaries_different_pass_counts(self):
        from statistics import mean, pvariance
        for scores, failures in [([50, 50, 65, 65, 95, 95], 2), ([50, 50, 55, 85, 85, 95], 3)]:
            self.assertEqual((mean(scores), max(scores)-min(scores), pvariance(scores)), (70, 45, 350))
            self.assertEqual(sum(x < 60 for x in scores), failures)
            for body in bodies('math/02'):
                self.assertIn(', '.join(map(str, scores)), body.replace('、', ', '))
                self.assertIn(str(pvariance(scores)), body)

    def test_building_two_distributions_and_a_repeat_bound(self):
        from itertools import product
        a = [65, 65, 95]
        b = [2 * (sum(a) // 3) - x for x in a]
        self.assertEqual(sorted(b), [55, 85, 85])
        for subset in (a, b):
            self.assertEqual(sum((x - 70)**2 for x in subset), 675)
        self.assertEqual([sum(x < 70 for x in subset + [50, 50, 95]) for subset in (a, b)], [4, 3])
        # Only the score values can change the counts. Include every endpoint
        # and a representative of each gap and both outside intervals.
        scores = sorted(set(a + b + [50]))
        between = [Fraction(x + y, 2) for x, y in zip(scores, scores[1:])]
        for mark in [0, *scores, *between, 100]:
            first, second = (sum(x < mark for x in s + [50, 50, 95]) for s in (a, b))
            self.assertEqual(first > second, 65 < mark <= 85, mark)
        for body, condition in zip(bodies('math/02'), ('高于 65 又不超过 85',
                                                       'greater than 65 and at most 85'), strict=True):
            self.assertIn(condition, body)
        repeats = {row: sum(x > 4 for x in row) for row in product(range(10), repeat=3) if sum(row) == 9}
        self.assertEqual((repeats[0, 4, 5], repeats[3, 3, 3], max(repeats.values())), (1, 0, 1))
        for body in bodies('math/02'):
            self.assertIn('0, 4, 5', body.replace('、', ', '))
            self.assertEqual(body.count('675'), 2)

    def test_screening_table(self):
        for body in bodies('math/02'):
            rows = [tuple(int(s.strip().replace(',', '')) for s in line.split('|')[2:-1])
                    for line in body.splitlines() if line.startswith(('| 患病 |', '| 未患病 |', '| 合计 |', '| Present |', '| Absent |', '| Total |'))]
            positive, negative, total = rows
            self.assertEqual(positive, (99, 1, 100))
            self.assertEqual(negative, (999, 98901, 99900))
            self.assertEqual(total, tuple(x+y for x, y in zip(positive, negative)))
            self.assertEqual(total[-1], 100000)
            self.assertEqual(positive[0]+negative[1], 99000)
            self.assertEqual(990+98010, 99000)
            self.assertIn('98,010', body)
            self.assertIn('11/20', body)
            self.assertIn('55%', body)

    def test_screening_denominators(self):
        for cases, percentage in [(100, 9), (1000, 50)]:
            true = cases * Fraction(99, 100)
            false = (100000-cases) * Fraction(1, 100)
            self.assertEqual(round(100*true/(true+false)), percentage)
            for body in bodies('math/02'):
                counts = body.replace(',', '').replace(' ', '').replace('＝', '=')
                self.assertIn(f'{cases}×99%={true}', counts)
                self.assertIn(f'{100000-cases}×1%={false}', counts)
                self.assertIn(f'{percentage}%', counts)


class JudgmentTests(unittest.TestCase):
    def test_jacket_errors(self):
        low, high, sale = 650, 850, 680
        midpoint = (low + high) // 2
        for body in bodies('philosophy/04'):
            title = '核对估价和成交价' if '夹克' in body else 'Check estimates against the sale'
            start, folded = body.split(f'<details><summary>{title}</summary>')
            prompt = start.rsplit('\n### ', 1)[-1]
            solution, _ = folded.split('</details>', 1)
            self.assertNotIn(str(sale), prompt)
            for value in (low, high, midpoint):
                self.assertIn(str(value), prompt)
                self.assertIn(f'{max(value, sale)} − {min(value, sale)} = {abs(value - sale)}',
                              solution)
            self.assertIn('只看照片' if '夹克' in prompt else 'photos alone', solution)


class PracticeTests(unittest.TestCase):
    def test_corrected_domain_variance(self):
        # Corrigendum table 1, domain rows, corrected correlations.
        records = {r['id']: r for r in json.loads((REVIEW/'sources.json').read_text())}
        self.assertEqual(records['C04.correction']['url'], 'https://doi.org/10.1177/0956797618769891')
        music, education = (f'{r**2:.0%}' for r in (.48, .22))
        for text in bodies('craft/04'):
            paragraph, = (s for s in text.split('\n\n') if '2018' in s and '%' in s)
            self.assertIn(music, paragraph)
            self.assertIn(education, paragraph)
            self.assertNotIn('21%', paragraph)
            self.assertNotIn('4%', paragraph)

    def test_transfer_uses_fresh_readers(self):
        for text in bodies('craft/04'):
            prompt, answer = text.split('<details>', 1)
            answer = answer.split('</details>', 1)[0]
            self.assertRegex(prompt, '另十位没看过前文|ten fresh readers')
            for wrong in (4, 3):
                self.assertIn(f'{wrong} ÷ 10 = {wrong / 10:.0%}', answer)
            self.assertRegex(answer, '10 个百分点|10 percentage points')


class EvidenceReasoningTests(unittest.TestCase):
    def test_school_population_countermodels(self):
        totals = {80 + more for more in range(401)}
        matching = [t for t in totals if Fraction(t, 500) == Fraction(80, 100)]
        self.assertEqual(matching, [400])
        for text in bodies('philosophy/03'):
            before, result = text.split('核对两份全校名单' if '校刊调查' in text else 'Check two school lists')
            answer, after = result.split('</details>', 1)
            for total in (min(totals), matching[0]):
                equation = f'{total} ÷ 500 = {total / 500:.0%}'
                self.assertNotIn(equation, before)
                self.assertIn(equation, answer)
            self.assertIn(f'80 + {matching[0]-80} = {matching[0]}', answer)
            self.assertRegex(after, '负整数|Negative integers')

    def test_static_path_has_six_schedules(self):
        from itertools import permutations
        outcomes = []
        for order in permutations([(0, 1), (1, 2), (2, 3)]):
            informed = {0}
            for pair in order:
                if informed.intersection(pair):
                    informed.update(pair)
            outcomes.append(3 in informed)
        self.assertEqual(outcomes, [True] + [False]*5)
        for lang in ('zh', 'en'):
            text = (ROOT/'src'/lang/'nature/frontier.md').read_text()
            title = '核对三次见面的顺序' if lang == 'zh' else 'Check the order of three meetings'
            marker = f'<details><summary>{title}</summary>'
            self.assertEqual(text.count(marker), 1)
            prompt, rest = text.split(marker)
            self.assertRegex(prompt, '每一对只见一次|neighbouring pair meets once')
            answer = rest.split('</details>', 1)[0]
            self.assertIn('1, 2, 2, 1', answer.replace('、', ', '))
            self.assertRegex(answer, '倒过来|Reverse the order')

    def test_frontier_limit_must_stay_with_claim(self):
        rows = json.loads((REVIEW/'sources.json').read_text())
        next(row for row in rows if row['id'] == 'Pfr.audit')['limits'][1] = 'AlphaProof'
        with self.assertRaisesRegex(ValueError, 'Pfr.audit detached inference limit en'):
            sources(rows)

    def test_expected_hits_with_two_base_rates(self):
        for text in bodies('philosophy/03'):
            problem, solution = re.split(
                r'<details><summary>(?:核对两叠报告|Check the two sets of reports)</summary>', text)
            problem = problem.rsplit('</details>', 1)[-1]
            self.assertIn('1,000', problem)
            solution = solution.split('</details>', 1)[0]
            for real in (100, 200):
                hits = real * Fraction(80, 100)
                false = (1000 - real) * Fraction(5, 100)
                share = hits / (hits + false)
                self.assertIn(f'{hits} ÷ {hits + false} = {share * 100}%', solution)
                self.assertIn(f'{(1000 - real) // 100} × 5 = {false}', solution)

    def test_clock_offset_and_counterexample(self):
        for text in bodies('philosophy/03'):
            prompt, solution = re.split(
                r'<details><summary>(?:核对两只钟|Check the two clocks)</summary>', text)
            prompt = prompt.rsplit('</details>', 1)[-1]
            solution = solution.split('</details>', 1)[0]
            self.assertRegex(prompt, '快四分钟|four minutes fast')
            self.assertRegex(solution, '等了八分钟|eight minutes')
            self.assertRegex(solution, '等了十二分钟|waits twelve minutes')
            self.assertRegex(solution, '平均等待时间|average wait')
