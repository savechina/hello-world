"""Recheck bilingual applications and independent variants in the math path."""
from fractions import Fraction
from itertools import pairwise, product
from math import exp, log
import unittest
import xml.etree.ElementTree as ET

from test_calculus import chapter
from check_teaching import ROOT


class FlipRecords(unittest.TestCase):
    def test_each_pair_and_the_moving_margin(self):
        old = [0]
        for n in range(1, 11):
            pairs = [(d+1, d-1) for d in old]
            for d, (a, b) in zip(old, pairs, strict=True):
                self.assertEqual(a*a+b*b, 2*(d*d+1))
            old = [d for pair in pairs for d in pair]
            # Count histories, including repeated scores. Check the deviation
            # independently from the head count, not by reading the proof.
            misses = [abs(Fraction(r.count(1), n) - Fraction(1, 2))
                      for r in product((1, -1), repeat=n)]
            self.assertEqual(sorted(misses), sorted(Fraction(abs(d), 2*n) for d in old))
            if n % 2:
                self.assertEqual(min(misses), Fraction(1, 2*n))
                self.assertTrue(all(x > Fraction(1, 4*n) for x in misses))
            else:
                self.assertIn(0, misses)
            if n in (2, 3):
                self.assertEqual(sum(x > Fraction(1, 10) for x in misses), {2: 2, 3: 8}[n])
            if n in (3, 4):
                self.assertEqual(sum(x > Fraction(1, 5) for x in misses), {3: 2, 4: 10}[n])
        self.assertLess(Fraction(19, 202), Fraction(1, 10))
        self.assertGreater(Fraction(21, 202), Fraction(1, 10))

    def test_cards_before_algebra_and_changed_rule_after_limit(self):
        for lang in ('zh', 'en'):
            cards = chapter(lang, 1).split('id="score-cards"', 1)[1]
            start, change = cards.split(r'$$\lim_{n\to\infty}', 1)
            steps = start.split('</details>')
            self.assertEqual(len(steps), 7)
            question, first = steps[0].split('<details>')
            self.assertIn('正正、正反、反正、反反' if lang == 'zh' else 'HH, HT, TH and TT', question)
            self.assertNotRegex(question, '平方|squar')
            self.assertIn('(9+1)÷2=5', first)
            self.assertIn('d^2+1', steps[1])
            self.assertIn('2ab+2ac+2bc', steps[2])
            for pos, n, width, cap in ((3, 100, 20, 4), (4, 400, 80, 16), (4, 2500, 500, 100)):
                self.assertEqual(Fraction(n, width**2), Fraction(1, cap))
                self.assertIn(f'{n:,}', steps[pos])
                self.assertIn(f'{width**2:,}', steps[pos])
            self.assertRegex(steps[5], r'(?s)60\.6.*<details>.*19.*21.*2H-n.*q\\le')
            task, key = change.split('<details>', 1)
            self.assertIn('1/(4n)', task)
            self.assertNotIn('1/(2n)', task)
            self.assertIn('1/(2n)', key.split('</details>', 1)[0])


class AngleEvidence(unittest.TestCase):
    def test_same_reading_opposite_verdicts(self):
        # Hundredths of a centimetre. Include the lower tie, exclude the upper.
        def possibilities(step):
            return {d for d in range(4900, 5101)
                    if (d + step//2)//step * step == 5000}
        allowed = set(range(4980, 5021))
        self.assertIn(4960, possibilities(100) - allowed)
        self.assertIn(5010, possibilities(100) & allowed)
        self.assertEqual(possibilities(10), set(range(4995, 5005)))
        self.assertLess(possibilities(10), allowed)
        self.assertIn(5001, possibilities(10))
        self.assertGreater(5001**2, 3000**2 + 4000**2)
        for lang in ('zh', 'en'):
            text = chapter(lang, 6)
            question, answer = text.split('id="ruler-call"')[1].split('<details>', 1)
            self.assertIn('49.8', question)
            self.assertIn('50.2', question)
            for value in ('49.6', '50.1', '49.95', '50.05', '50.01'):
                self.assertNotIn(value, question)
                self.assertIn(value, answer.split('</details>')[0])

    def test_trace_an_independent_length(self):
        # Fix the first tip at (6,0). Use rational points on the radius-8 circle.
        for x, y in [(0, 8), (Fraction(24, 5), Fraction(32, 5))]:
            self.assertEqual(x*x + y*y, 8**2)
            self.assertEqual((x-6)**2 + y*y == 10**2, x == 0)
            self.assertEqual((x-6)**2 + y*y < 10**2, x > 0)
        for lang in ('zh', 'en'):
            text = chapter(lang, 6).split('id="two-proofs"')[1]
            prompt, solution = text.split('<details>', 1)
            self.assertEqual(prompt.count('100'), 2)
            self.assertIn('甲算完' if lang == 'zh' else 'from A', prompt)
            clue = '锐角' if lang == 'zh' else 'acute'
            self.assertNotIn(clue, prompt)
            self.assertIn(clue, solution.split('</details>')[0])


class LampClaims(unittest.TestCase):
    def test_four_lamps_distinguish_two_scopes(self):
        disagreements = []
        for record in product([False, True], repeat=4):
            at_least_one = any(record)
            not_every = not all(record)
            self.assertEqual(at_least_one, not all(not x for x in record))
            if at_least_one != not_every:
                disagreements.append(record)
            if all(record[:3]):
                self.assertEqual(all(record), record[3])
        self.assertEqual(disagreements, [(False,)*4, (True,)*4])
        for lang in ('zh', 'en'):
            chapter_text = chapter(lang, 9)
            for section, clue in [('one-light', '四盏都没亮' if lang == 'zh' else 'all four dark'),
                                  ('two-certificates', 'D 待查' if lang == 'zh' else 'D still to check')]:
                prompt, answer = chapter_text.split('id="'+section+'"')[1].split('<details>', 1)
                self.assertNotIn(clue, prompt)
                self.assertIn(clue, answer.split('</details>')[0])


class Functions(unittest.TestCase):
    def test_waiting_fee_experiment_in_tenths(self):
        possible = []
        for minutes in range(1, 21):
            per_minute, flat = 305 + 5*minutes, 355
            passing = lambda prediction: set(range(prediction-20, prediction+21))
            both = passing(per_minute) & passing(flat)
            if not both:
                possible.append(minutes)
            if minutes == 18:
                self.assertEqual(both, {375})
            if minutes == 1:
                self.assertNotIn(332, passing(per_minute) | passing(flat))
        self.assertEqual(possible, [1,19,20])
        for lang in ('zh', 'en'):
            text = chapter(lang, 11).split('id="choose-receipt"')[1]
            task, hint, key = text.split('<details>', 2)
            self.assertNotIn('37.5', task)
            self.assertIn('37.5', hint)
            self.assertNotIn('33.2', hint)
            self.assertIn('33.2', key.split('</details>')[0])

    def test_geometry_tasks_are_not_original_problems(self):
        # Number of empty boxes on each double strip. Every remaining empty
        # box must go on a distinct single strip. There are forty available.
        possible = set()
        for pairs in product(range(3), repeat=5):
            singles = 8 - sum(pairs)
            if singles < 0:
                continue
            whole = 40 - singles + pairs.count(0)
            self.assertEqual(whole, 37 + pairs.count(2))
            possible.add(whole)
        self.assertEqual(possible, set(range(37, 42)))
        # Transcribed from Fig. 8, using the AG2 key. Independently compare
        # the aggregate against Table 4 and the accompanying prose.
        note = (ROOT/'review/frontier-questions.md').read_text().split('## 一道原题占几个格子')[1]
        table = note.split('|---|---|\n', 1)[1].split('\n\n', 1)[0]
        rows = {key.strip(): codes.split() for _, key, codes, _ in
                (line.split('|') for line in table.splitlines())}
        ids = [n for used in rows.values() for n in used]
        self.assertEqual((len(set(ids)), len(ids)), (45, 45))
        self.assertEqual(len(rows['未尝试']), 6)
        self.assertEqual(set(rows['尝试未解']), {'2018-6', '2023-6'})
        both = len(rows['DD']) + len(rows['D✓']) + len(rows['✓✓'])
        self.assertEqual(both, 5)
        self.assertEqual(2*len(rows['DD']) + len(rows['D✓']) + len(rows['D']), 16)
        self.assertEqual(both * 2 + len(rows['D']) + len(rows['✓']), 42)
        self.assertEqual(both + len(rows['D']) + len(rows['✓']), 37)
        for lang in ('zh','en'):
            text = (ROOT/'src'/lang/'math/frontier.md').read_text()
            sections = text.split('id="geometry-sheet"')[1].split('\n## ')[0].split('</details>')
            self.assertEqual(len(sections), 5)
            prompt, tasks, actual, function = (s.split('</summary>')[1] for s in sections[:4])
            self.assertRegex(sections[0], r'42/50.*30/30.*72')
            self.assertIn('2502.03544v3#page=15', prompt)
            self.assertNotIn('50 − 45', sections[1].split('<details>')[0])
            for line in ('50 − 45 = 5','50 − 42 = 8','45 − 8 = 37','45 − 4 = 41'):
                self.assertIn(line, tasks)
            self.assertIn('2502.03544v3#page=14', sections[2])
            self.assertRegex(actual, r'(?s)37.*39')
            self.assertIn('3 × 3 × 2 = 18', function)
            self.assertNotIn('GNoME', function)

    def test_exam_and_practice_have_different_denominators(self):
        gap, exam, practice = (Fraction(n, 1000) for n in (54, 321, 284))
        self.assertEqual(round(100*gap/exam), 17)
        self.assertEqual(round(100*gap/practice), 19)
        for lang in ('zh', 'en'):
            text = (ROOT/'src'/lang/'math/frontier.md').read_text()
            before, rest = text.split('id="two-sheets"')[1].split('<details>', 1)
            key = rest.split('</details>', 1)[0]
            for n in (gap, exam, practice):
                self.assertIn(str(float(n)), before)
            for baseline in (exam, practice):
                formula = f'0.054 ÷ {float(baseline)} ≈ {float(gap/baseline):.3f}'
                self.assertNotIn(formula, before)
                self.assertIn(formula, key)
            self.assertIn(f'0.054 × 100 = {float(100*gap)}', key)
            self.assertIn('frontier.md#two-sheets', chapter(lang, 14))
            self.assertRegex(text, '数学与统计的只有 3 项|3 of the 69 fall under mathematics and statistics')

    def test_target_angle_can_change_which_positions_work(self):
        diagram = ET.parse(ROOT/'src/images/triangle-cut.svg')
        def points(side):
            return [tuple(map(float, p.split(','))) for p in
                    diagram.find(f'.//*[@id="{side}"]').get('points').split()]
        a, b, d = points('left')
        aa, dd, c = points('right')
        self.assertEqual((a, d), (aa, dd))
        self.assertTrue(b[0] < d[0] < c[0] and b[1] == d[1] == c[1] > a[1])
        # Enumerate nondegenerate triangles and interior cuts on a five-degree
        # grid. The real-valued implication is proved in Mathematics.lean.
        tests = {(70, 60, 50): 35, (60, 60, 60): 90, (80, 55, 45): 40}
        for top in range(10, 175, 5):
            for b in range(5, 180-top, 5):
                c = 180-top-b
                for x in range(5, top, 5):
                    y = top-x
                    p, q = 180-b-x, 180-c-y
                    hits = ({x, p, b} & {y, q, c}) - {top, b, c}
                    expected = ({x} if x == y else set()) | ({90} if p == q else set())
                    self.assertEqual(hits, expected - {top, b, c})
                    if tests.get((top, b, c)) in hits:
                        del tests[top, b, c]
        self.assertFalse(tests)
        for lang in ('zh', 'en'):
            text = (ROOT/'src'/lang/'math/frontier.md').read_text()
            prompt, proof, right, retry = text.split('id="one-cut"')[1].split('<details>', 3)
            self.assertIn('triangle-cut.svg', prompt)
            self.assertNotIn('180° − 40° = 140°', prompt)
            self.assertIn('40° + 40° = 80°', proof)
            self.assertIn('180° − 60° − 30° = 90°', right)
            self.assertIn('60° − 35° = 25°', retry.split('</details>', 1)[0])

    def test_logarithm_two_predictions_before_check(self):
        for a, b, same in ((2, 2, True), (3, 2, False)):
            expected = 2**a * 2**b
            self.assertEqual(2**(a+b), expected)
            self.assertEqual(2**(a*b) == expected, same)
        for lang in ('zh', 'en'):
            start = '### 倍数相乘' if lang == 'zh' else '### When factors multiply'
            text = chapter(lang, 4).split(start)[1]
            prompt, answer = text.split('**你刚才发现了什么**' if lang == 'zh'
                                        else '**What did you just discover?**', 1)
            self.assertIn('2 × 2', prompt)
            self.assertNotIn('3 × 2', prompt)
            self.assertIn('3 × 2', answer)
            self.assertLess(answer.index('3 × 2'), answer.index(r'\log_b(xy)'))

    def test_flag_corner_and_cloth(self):
        self.assertEqual(6*8//2, 6+8+10)
        self.assertEqual(24//12, 2)
        self.assertEqual(24//6, 4)
        self.assertNotEqual((3+1)*(2-1), 3*2)
        for lang in ('zh', 'en'):
            self.assertNotIn('Scales Perimeter by k and Area by', chapter(lang, 5))
            text = chapter(lang, 10)
            self.assertIn('x^2+3x+3x+9', text)
            self.assertIn('2x^2=0', text)
            self.assertIn('2 ÷ (4/3)', chapter(lang, 11))
            self.assertIn('600/(3v)=(600/v)/3', chapter(lang, 11))
        for x in range(-9, 10):
            self.assertEqual(x*x + 6*x == 7, (x+3)**2 == 16)
            self.assertEqual(x*x + 6*x == 7, x in (1, -7))
            self.assertEqual(x*x == -x*x, x == 0)

    def test_inverse_directions(self):
        for language in ('zh', 'en'):
            section = chapter(language, 11)
            lines = [line for line in section.splitlines() if line.startswith('| $')]
            self.assertEqual(len(lines), 3)
            grid = [[int(n.strip().replace('−', '-')) for n in row.split('|')[2:-1]]
                    for row in lines]
            x = grid[0]
            self.assertEqual(x, [-3, -2, -1, 1, 2, 3])
            for line, row, k in zip(lines[1:], grid[1:], [6, -6], strict=True):
                self.assertIn(f'${k}/x$', line)
                self.assertEqual(row, [Fraction(k, a) for a in x])
                for (u, first), (v, second) in pairwise(zip(x, row)):
                    if u*v > 0:
                        self.assertEqual(second-first, Fraction(k*(u-v), u*v))
                        self.assertEqual(second > first, k < 0)
            self.assertIn('k/v-k/u=k(u-v)/(uv)', section)
            self.assertIn('$k<0$ 时每一支都递增' if language == 'zh'
                          else 'increases for $k<0$', section)

    def test_meter_at_start_breakpoint_and_holdout(self):
        def fare(distance, wait=0, booked=False):
            return 13 + Fraction(5, 2)*max(0, distance-3) + Fraction(wait, 2) + 2*booked
        self.assertEqual([fare(x) for x in (0, 2, 3, 4, 8, 10)], [13, 13, 13, 15.5, 25.5, 30.5])
        self.assertEqual(fare(10, 10), 35.5)
        self.assertEqual((fare(5, 6), fare(5, 6, True)), (21, 23))
        for language in ('zh', 'en'):
            body = chapter(language, 11)
            self.assertIn(r'13 & 0\le x\le 3\\ 13+2.5(x-3) & x>3', body)
            self.assertIn(r'13+2.5\times(5-3)=18', body)
            self.assertIn(r'0.5\times6=3', body)
            self.assertIn('$f(x)+0.5w$', body)
            self.assertIn('30.5', body)

    def test_two_cooling_rules(self):
        k = log(2)/10
        for t, fixed_drop, gap_model in [(0,40,40), (10,30,30), (20,20,25), (30,10,22.5)]:
            self.assertEqual(40-t, fixed_drop)
            self.assertAlmostEqual(20+20*exp(-k*t), gap_model)
        for language in ('zh', 'en'):
            body = chapter(language, 11)
            self.assertIn(r'20(1/2)^{t/10}', body)
            self.assertIn(r'$(\ln 2)/10$', body)
            self.assertIn(r'T(t)=T_{\text{env}}+(T_0-T_{\text{env}})\,e^{-kt}', body)
            self.assertIn('$20+20/8=22.5$', body)

    def test_error_bound_before_choosing_when_to_measure(self):
        midpoint = 20 + 20*exp(-log(2)/2)
        self.assertLess(abs(34.6-midpoint), 0.5)
        self.assertLess(abs(34.6-35), 0.5)
        self.assertLess(midpoint, 20 + 20*0.708)
        self.assertLess(34.16+0.4, 35-0.4)
        self.assertLess(20+0.5, 22)
        self.assertGreater(25-0.5, 22)
        for lang in ('zh', 'en'):
            prompt, rest = chapter(lang, 11).split('0.4 °C', 1)[1].split('<details>', 1)
            self.assertNotIn('34.56', prompt)
            answer = rest.split('</details>', 1)[0]
            for value in ('0.708^2=0.501264', '34.16', '34.56', '20.5', '24.5', '22 °C'):
                self.assertIn(value, answer)

    def test_choice_of_piece_in_single_cut(self):
        other, target = 90-40, 40
        left = (target, 60, 180-target-60)
        right = (other, 30, 180-other-30)
        self.assertEqual(left[-1]+right[-1], 180)
        self.assertIn(target, left)
        self.assertNotIn(target, right)
        initial = (80, 55, 45)
        self.assertEqual(sum(initial), 180)
        self.assertNotIn(target, initial)
        # The original condition excludes triangles already containing the target.
        for shift, admissible in ((7, True), (5, False)):
            variant = (initial[0], initial[1]+shift, initial[2]-shift)
            self.assertEqual(sum(variant), 180)
            self.assertEqual(target not in variant, admissible)
            self.assertEqual(variant[0]//2, target)
        first, second = [(initial[0]//2, q, 180-initial[0]//2-q) for q in initial[1:]]
        self.assertTrue(all(target in piece for piece in (first, second)))
        self.assertEqual(first[2]+second[2], 180)
        for lang in ('zh', 'en'):
            body = (ROOT/'src'/lang/'math/frontier.md').read_text()
            for a, b, result in (left, right, first, second):
                self.assertIn(f'180°-{a}°-{b}°={result}°', body)
            self.assertIn('MulanWins', body)
            self.assertIn('增加 7°' if lang == 'zh' else 'Add 7°', body)
            self.assertIn('只增加 5°' if lang == 'zh' else 'add only 5°', body)
            self.assertIn('不能保证立刻' if lang == 'zh' else 'fails to guarantee immediate', body)
