"""Recompute the numbers actually printed in the M12/M13 tables and chart."""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import re
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


def rows(text):
    return [[cell.strip() for cell in line.strip('|').split('|')]
            for line in text.splitlines() if re.match(r'^\|\s*\d', line)]


def numbers(cell):
    return [Q(v) for v in re.findall(r'[+-]?\d+(?:\.\d+)?', cell)]


def chapter(lang, n):
    path, = (ROOT/'src'/lang/'math').glob(f'{n:02}-*.md')
    return path.read_text()


class CalculusTests(unittest.TestCase):
    def test_tank_shift_recovers_the_rate_and_keeps_the_initial_amount_separate(self):
        volume = lambda t: 5 + t*t
        for start in (Q(2), Q(3), Q(7, 3)):
            for h in map(Q, ('0.1', '-0.1', '0.01', '-0.01')):
                change = volume(start + h) - volume(start)
                self.assertEqual(change, 2*start*h + h*h)
                self.assertEqual(abs(change / h - 2*start), abs(h))
            self.assertEqual(volume(start), 5 + start*(2*start)/2)
        for lang in ('zh','en'):
            page = (ROOT/'src'/lang/'learning_path.md').read_text()
            story = page.split('data-question id="tank-shift"')[1].split('id="meter-retry"')[0]
            prompt, after = story.split('<details class="solution">', 1)
            self.assertIn('$5+t^2$', prompt)
            self.assertNotRegex(prompt, r'0\.01|6h|14\.61|6\.1')
            for value in ('13.41','14.61','0.59','0.61','5.9','6.1','0.01','6h+h^2','2t+h',
                          '5+16=21','5+2+4+12=23','5+2+4+4+(4+8)÷2=21','21.5','22.5'):
                self.assertIn(value, after)
            self.assertIn('tank-readings.svg', after)

    def test_tank_checklist_against_the_drawn_rates(self):
        chart = ET.parse(ROOT/'src/images/tank-readings.svg')
        def curve(label):
            plot = chart.find(f".//{{*}}g[@id='run-{label}']")
            coords = plot.find('{*}polyline').get('points')
            self.assertEqual(plot.find('{*}polygon').get('points'), coords+' 208,0')
            return [(Q(x)/52, -Q(y)/15) for x,y in (p.split(',') for p in coords.split())]
        def rate(points, t):
            return next(y+(w-y)*(t-x)/(z-x)
                        for (x,y),(z,w) in zip(points,points[1:]) if x <= t <= z)
        for label, observed, total in [('A',2,21), ('B',4,23), ('C',4,21)]:
            points = curve(label)
            self.assertEqual([rate(points,t) for t in (0,1,2,4)], [0,observed,4,8])
            self.assertTrue(all(x < z and y <= w for (x,y),(z,w) in zip(points,points[1:])))
            amount = 5 + sum((z-x)*(w+y)/2 for (x,y),(z,w) in zip(points,points[1:]))
            self.assertEqual(amount, total)
            diagram = chart.find(f".//{{*}}g[@id='run-{label}']")
            self.assertIn('= '+str(amount)+' L', ''.join(diagram.itertext()))
        def verdict(reading):
            return 'yes' if reading-Q(1,2) >= 22 else 'no' if reading+Q(1,2) < 22 else 'check'
        self.assertEqual([verdict(Q(x)) for x in ('21.49','21.5','22','22.49','22.5')],
                         ['no', 'check','check','check','yes'])

    def test_program_the_pump_after_a_missed_first_minute(self):
        def tank(b, c):
            rates = [0,b,4,c,8]
            return 5 + sum(Q(s+t,2) for s,t in zip(rates,rates[1:]))
        choices = {(b,c) for b in range(5) for c in range(4,9) if tank(b,c) == 22}
        self.assertEqual(choices, {(1,8), (2,7), (3,6), (4,5)})
        # The printed exercise allows fractional settings too.
        self.assertEqual(tank(Q('2.5'),Q('6.5')), 22)
        self.assertLess(tank(0,8), 22)
        for lang, sep in [('zh','、'),('en',', ')]:
            page = (ROOT/'src'/lang/'learning_path.md').read_text()
            task = page.split('data-question id="tank-shift"')[1].split('id="meter-retry"')[0]
            for b,c in ((2,7),(4,5)):
                self.assertIn(sep.join(map(str,[0,b,4,c,8])), task)
            self.assertIn('13+b+c',task)
            self.assertIn('$c=9$',task)

    def test_narrower_records_exclude_a_trip_without_identifying_the_finish(self):
        area = lambda left, right, width: (left+right) * Q(width) / 2
        self.assertEqual(area(0, 400, 10), 2000)
        self.assertEqual(area(360, 400, 1), 380)
        self.assertEqual(area(300, 100, 9), 1800)
        halfway = 1800 + area(100, 200, '0.5')
        self.assertEqual(halfway, 1875)
        self.assertEqual(Q('9.5')*200 - halfway, 25)
        for mid, finish in ((250, 300), (300, 200), (350, 100)):
            further = area(200, mid, '0.25') + area(mid, finish, '0.25')
            self.assertEqual(further, 125)
            self.assertEqual(halfway + further, 2000)
            self.assertEqual(mid, Q(800-finish, 2))
        self.assertLess(Q(800-900, 2), 0)
        self.assertEqual(area(200,350,'0.1') + area(350,100,'0.4'), Q('117.5'))
        for i in range(1, 50):
            width = Q(i,100)
            self.assertEqual(area(200,300,width)+area(300,200,Q(1,2)-width), 125)
        for lang in ('zh', 'en'):
            text = chapter(lang, 14).split('id="last-minute"')[1].split('\n## ')[0]
            task, trial, extra, change, recipe, moved = text.split('<details>')
            self.assertNotIn('380', task)
            self.assertIn('(360+400)÷2×1=380', trial)
            self.assertNotIn('=75', trial)
            self.assertIn('(100+200)÷2×0.5=75', extra)
            self.assertNotIn('=125', extra)
            self.assertIn('250×0.5=125', change)
            self.assertNotIn('350', change)
            for expression in ('(200+350)÷2×0.25=68.75', '(350+100)÷2×0.25=56.25',
                               '(200+m)/8+(m+v)/8=125', '2m+v=800', 'm=-50'):
                self.assertIn(expression, recipe)
            self.assertNotIn('117.5', recipe)
            self.assertRegex(moved, r'275×0.1=27.5.*225×0.4=90.*117.5.*250.*125')

    def test_speed_card_exposes_only_the_selected_readings(self):
        for lang in ('zh', 'en'):
            self.assertIn('../learning_path.md#speed-card', chapter(lang, 12))
            page = (ROOT/'src'/lang/'learning_path.md').read_text()
            prompt, choices = page.split('<span id="speed-card">')[1].split('id="photo-model">')
            self.assertNotIn('$D(u)', prompt)
            task, _ = choices.split('\n</details>\n\n</details>', 1)
            task += '\n</details>'
            folds = re.findall(r'<details class="extension" id="speed-(\w+)">(.*?)</details>',
                               task, re.S)
            self.assertEqual([key for key, _ in folds],
                             ['wide', 'near', 'hint', 'check', 'falsify', 'handoff'])
            visible = re.sub(r'<details [^>]*id="speed-[^>]*>.*?</details>', '', task, flags=re.S)
            self.assertIn('$D(u)=b+vu+au^2$', visible)
            self.assertNotRegex(visible, r'0\.8|6\.625|11\.875|7\.5|16-4|12-6')
            parts = dict(folds)
            for key, expected in [('wide', [4,16]), ('near', [6,12])]:
                self.assertEqual(numbers(parts[key].split('</summary>')[1]), expected)
            check = parts['check']
            self.assertIn('$(16-4)÷2=6$', check)
            self.assertIn('$(12-6)÷1=6$', check)
            self.assertIn('$(6.8-5.2)÷2=0.8$', check)
            for row, speed in zip(rows(check), [Q('5.2'), Q('6.8')], strict=True):
                half = speed / 2
                raw = [9 - half, 9 + half]
                self.assertEqual([numbers(cell)[-1] for cell in row], [speed, half, *raw])
                self.assertEqual([int(x + Q(1,2)) for x in raw], [6,12])
            for n in ('6.25', '6.625', '12.25', '11.875', '(y-x)(5+y+x)', '5-1-1=3'):
                self.assertIn(n, parts['falsify'])
            for n in ('$(23-8)÷2=7.5$', '$18+10u$', '$16+12u+4u^2$', '(y-x)(12+4(y+x))', '12-8=4'):
                self.assertIn(n, parts['handoff'])

    def test_one_extra_photo_and_one_wrong_timestamp(self):
        def pictures(f, times):
            return [int(f(u) + Q(1,2)) for u in times]

        def first(u):
            return 9 + 6*u + u*u

        def second(u):
            return 9 + 5*u + u*u + u**3

        for f in (first, second):
            self.assertEqual([f(u) for u in (-1, 0, 1)], [4, 9, 16])
        halves = [-Q(1,2), Q(1,2)]
        self.assertEqual(pictures(first, halves), [6,12])
        self.assertEqual(pictures(second, halves), [7,12])
        for b, v, a in ((18,10,0), (16,12,4)):
            self.assertEqual([b + v*u + a*u*u for u in (-1, Q(1,2))], [8,23])
        self.assertGreater(12 - 10, 2*Q('0.6'))

    def test_overlapping_answers_need_a_second_interval(self):
        def meter(t):
            return Q('0.6') + t**2

        start = Q(3)
        matches = []
        for step in (Q('0.1'), Q('0.2')):
            final = meter(start + step)
            distance = final - meter(start)
            self.assertEqual(meter(step) == distance, meter(0) == 2 * start * step)
            self.assertEqual(distance / step, 6 + step)
            if meter(step) == distance:
                matches.append(step)
        self.assertEqual(matches, [Q('0.1')])
        for lang in ('zh', 'en'):
            self.assertIn('../learning_path.md#meter-retry', chapter(lang, 12))
            guide = (ROOT/'src'/lang/'learning_path.md').read_text()
            exercise = guide.split('<span id="meter-retry">', 1)[1]
            question, check = exercise.split('<details class="extension" id="meter-check">')
            self.assertIn('$R(t)=0.6+t^2$', question)
            self.assertIn('$h=0.1$', question)
            self.assertNotRegex(question, r'0\.2|0\.61|0\.64|1\.24|6h')
            check = check.split('</details>', 1)[0]
            for step in (Q('0.1'), Q('0.2')):
                final = meter(start + step)
                self.assertIn(f'0.6+{float(step)}^2={float(meter(step))}$', check)
                calculation = f'{float(final)}-{float(meter(start))}={float(final-meter(start))}$'
                self.assertIn(calculation, check)
            self.assertIn('$6h=0.6$', check)
            self.assertIn(r'$h(6+h)\div h=6+h$', check)

    def test_duration_and_second_reading_are_different_inputs(self):
        start, h = Q(3), Q(1, 10)
        first = h**2
        delta = (start + h)**2 - start**2
        self.assertNotEqual(first, delta)
        self.assertEqual(delta / h, 2 * start + h)
        # At constant speed the shortcut works only with the correct zero.
        speed = 6
        for initial in (0, 4):
            def meter(t):
                return initial + speed * t
            actual = meter(start + h) - meter(start)
            self.assertEqual(meter(h) - actual, initial)
        for lang, marker in [('zh', '把两段路画在同一条时间轴上'),
                             ('en', 'Compare the two intervals on one time line')]:
            before, answer = chapter(lang, 12).split('<details><summary>' + marker + '</summary>')
            question = before.rstrip().split('\n')[-1]
            self.assertIn('$f(0.1)$', question)
            self.assertNotIn('0.61', question)
            answer = answer.split('</details>', 1)[0]
            for value, step in ((first, '0.1^2='), (delta, '9.61-9='),
                                (delta / h, '0.61÷0.1='), (speed * h, '6×0.1=')):
                self.assertIn(step + str(float(value)) + '$', answer)
            self.assertIn('$f(x+h)=9.61$', answer)
            self.assertIn('$6+h$', answer)
            self.assertIn('$4.6-4=0.6$', answer)

    def test_end_intervals_use_the_original_flow_ceiling(self):
        for lang in ('zh', 'en'):
            ceiling_line, = [p for p in chapter(lang, 13).splitlines()
                             if '$A$' in p and '0.14' in p and '0.01' in p]
            rate, bound = re.findall(r'\$([0-9.×+=]+)\$', ceiling_line)
            a, slope, end, maximum = numbers(rate)
            multiplier, dt, upper = numbers(bound)
            self.assertEqual((a, slope, end, dt), (2, 3, 4, Q(1, 100)))
            self.assertEqual(a + slope * end, maximum)
            self.assertEqual(multiplier, maximum)
            self.assertEqual(upper, maximum * dt)
            # A bound is not the observed addition, even on the fastest interval.
            def accumulated(t):
                return a * t + slope * t**2 / 2
            self.assertEqual(accumulated(end), 32)
            for start in (0, end - dt):
                self.assertLess(accumulated(start + dt) - accumulated(start), upper)

    def check_quotients(self, text):
        # Expand a(t + h)^n and subtract at h=0. Removing the factor h
        # shifts each surviving coefficient down one degree. Compare with
        # the simplified quotients in their own parts of the printed text.
        first, reference, retry = re.split(
            r'<details><summary>(?:参考要点|Reference points|核对第二次推理|Check the second attempt)</summary>',
            text,
        )
        for body, a, n, t in [(first, 1, 2, 3), (first, 1, 3, 2),
                              (reference, 1, 2, 6), (retry, 3, 2, 2), (retry, 3, 2, 3)]:
            coeff = [a*comb(n, k)*t**(n-k) for k in range(1, n+1)]
            expected = [str(coeff[0])]
            for power, c in enumerate(coeff[1:], 1):
                factor = '' if c == 1 else str(c)
                expected.append(factor + 'h' + (f'^{power}' if power > 1 else ''))
            self.assertRegex(body, r'(?<![\d.])' + re.escape('+'.join(expected)) + r'(?![\w^+])')

    def test_rates_at_fixed_times(self):
        for lang in ('zh', 'en'):
            text = chapter(lang, 12)
            self.check_quotients(text)
            with self.assertRaises(AssertionError):
                self.check_quotients(text.replace('18+3h', '12+3h'))
            for h in (Q(1,200), Q(-1,200)):
                average = ((3+h)**2-9)/h
                self.assertIn(average, numbers(text))
                self.assertLess(abs(average-6), Q(1,100))
            self.assertEqual(round((3 + Q(1,100))**2), 9)

    def test_signs_in_the_reverse_reading(self):
        # Check the worked substitution against both the square law and
        # the chronological table. Reversing just one difference would fail.
        h = Q(-1, 10)
        delta = (3+h)**2 - 3**2
        for lang in ('zh', 'en'):
            text = chapter(lang, 12)
            self.assertIn('3600 ÷ 2 = 1800', text.replace(',', ''))
            self.assertIn('1800 × 10 = 18000', text.replace(',', ''))
            self.assertIn(f'8.41-9={float(delta)}', text)
            self.assertIn(f'({float(delta)})÷({float(h)})={float(delta/h)}', text)
            self.assertEqual(numbers(rows(text)[3][2]), [-delta, -h, delta/h])

    def check_rates(self, text):
        data = rows(text)
        self.assertEqual(len(data), 10)
        for row, h in zip(data[:4], map(Q, ['.1','.01','.001','-.1']), strict=True):
            interval, distance, speed = row
            a, b = sorted([Q(3), 3+h])
            self.assertEqual(numbers(interval), [a, b])
            change = b*b-a*a
            self.assertEqual(numbers(distance), [b*b,a*a,change])
            self.assertIn('−', distance)
            self.assertIn('÷', speed)
            self.assertEqual(numbers(speed), [change,b-a,change/(b-a)])
        # Position changes sign at the mark. Only distance agrees at both ends.
        before = text.split('id="two-ends">', 1)[1].split('<details>', 1)[0]
        times, positions, distances = [numbers(line.replace('−', '-'))
                                       for line in before.splitlines()
                                       if line.startswith('|') and any(c.isdigit() for c in line)]
        self.assertEqual(times, list(map(Q, ('2.9','3','3.1'))))
        self.assertEqual(positions, [t-3 for t in times])
        self.assertEqual(distances, list(map(abs, positions)))
        for row, (i,j) in zip(data[4:7], [(0,2),(0,1),(1,2)], strict=True):
            a, b = times[i], times[j]
            x, y = distances[i], distances[j]
            interval, change, duration, rate = row
            self.assertEqual(numbers(interval), [a, b])
            self.assertEqual(numbers(change.replace('−','-')), [y, x, y-x])
            self.assertEqual(numbers(duration), [b, a, b-a])
            self.assertEqual(numbers(rate.replace('−','-')), [y-x, b-a, (y-x)/(b-a)])
            for expr, op in ((change,'−'),(duration,'−'),(rate,'÷')):
                self.assertIn(f' {op} ', expr)
        for row, h in zip(data[7:], map(Q, ['.1','.01','.001']), strict=True):
            end = 2+h
            displacement = 5*end**2
            self.assertEqual(list(map(Q,row)), [h,end,displacement,displacement-20,(displacement-20)/h])

    def check_sums(self, text):
        for row, n in zip(rows(text), [4,10,100,1000], strict=True):
            count, width, heights, total, area = row
            dx = Q(4,n)
            self.assertEqual((int(count), Q(width)), (n,dx))
            samples = [2+3*i*dx for i in range(n+1)]
            self.assertEqual(numbers(heights), samples[1:] if n == 4 else
                             [samples[1],samples[-1],3*dx])
            self.assertEqual(Q(total), sum(samples[1:]))
            right, left = Q(area), sum(samples[:-1])*dx
            self.assertEqual(right, sum(samples[1:])*dx)
            self.assertEqual(right-left, Q(48,n))
            self.assertEqual(right-32, Q(24,n))
            self.assertEqual((right+left)/2, 32)

    def test_printed_tables(self):
        for lang in ('zh','en'):
            with self.subTest(lang=lang):
                self.check_rates(chapter(lang,12))
                self.check_sums(chapter(lang,13))

    def test_changed_entries(self):
        for lang in ('zh', 'en'):
            for wrong in ('−0.1 ÷ 0.1 = 1', '0.1 ÷ 0.1 = −1', '−0.1 × 0.1 = −1'):
                with self.subTest(lang=lang, wrong=wrong), self.assertRaises(AssertionError):
                    self.check_rates(chapter(lang,12).replace('−0.1 ÷ 0.1 = −1', wrong))
        with self.assertRaises(AssertionError):
            self.check_rates(chapter('en',12).replace('20.020005','20.02005'))
        with self.assertRaises(AssertionError):
            self.check_sums(chapter('zh',13).replace('2.012','2.021'))

    def test_strict_tolerance_and_inverse_design(self):
        limit = Q(1,10)
        first = next(n for n in range(1, 1000) if Q(24, n) < limit)
        self.assertEqual(first, 241)
        self.assertEqual(Q(24, first - 1), limit)
        # The mean of endpoint rates is exact on each linear segment.
        def volume(points):
            return sum((x1-x0)*(y0+y1)*Q(1,2)
                       for (x0,y0),(x1,y1) in zip(points, points[1:]))
        triangle = [(0,2),(1,6),(2,2)]
        alternate = [(0,2),(Q(1,2),6),(1,6),(Q(3,2),6),(2,2)]
        self.assertEqual(alternate[::2], triangle)
        baseline = volume([(0,2),(2,2)])
        self.assertEqual(volume(triangle)-baseline, 4)
        self.assertEqual(volume(alternate)-baseline, 6)
        for lang in ('zh', 'en'):
            text = chapter(lang,13)
            self.assertIn(f'24÷{first-1}=0.1', text)
            self.assertIn(f'24÷{first}', text)
            retry = text.split('**再试一次**' if lang == 'zh' else '**Try again**')[1]
            for item in ('0.5×4÷2=1', '8-1-1=6', '1+4+1=6'):
                self.assertIn(item, retry)

    def test_right_rectangles(self):
        chart = ET.parse(ROOT/'src/images/area-under-curve.svg')
        boxes = chart.findall('.//{*}g/{*}rect')
        self.assertEqual(len(boxes),4)
        # Axis coordinates in viewBox units. The orange gaps have equal area.
        for i, box in enumerate(boxes,1):
            x,y,w,h = [int(box.get(k)) for k in ('x','y','width','height')]
            self.assertEqual((x+w,w,y+h,h), (68+96*i,96,288,18*(2+3*i)))
        self.assertIsNotNone(chart.find(".//{*}path[@d='M68 252L452 36']"))

    def test_first_solutions(self):
        for lang in ('zh','en'):
            label = '参考要点' if lang == 'zh' else 'Reference points'
            marker = f'<details><summary>{label}</summary>'
            rate, volume = [chapter(lang,n).split(marker,1)[1].split('</details>',1)[0]
                            for n in (12,13)]
            for t in (6,8):
                # Coefficient of h in 5 + (t+h)^2.
                self.assertIn(2*t,numbers(rate))
            self.assertIn((5+7**2)-(5+6**2),numbers(rate))
            for result in [3*4-2*3,3*4+2*3,7+4*2+4*4//2,7+4*2+2*4//2]:
                self.assertIn(result,numbers(volume))

    def test_cubic_tank_and_reverse(self):
        for lang in ('zh','en'):
            rate = chapter(lang,12)
            volume = chapter(lang,13)
            h = Q(1,10)
            gain = (2+h)**3 - 2**3
            self.assertEqual(gain/h, 12+6*h+h*h)
            self.assertIn(f'{float(gain)}',rate)
            self.assertIn(f'{float(gain/h)}',rate)
            self.assertIn('3t^2+3th+h^2',rate)
            total = 2*2**3 - 2*1**3
            estimate = (6+24)//2
            self.assertIn(f'16-2={total}',volume)
            self.assertIn(f'{estimate}-{total}={estimate-total}',volume)
            self.assertIn(f'7+{total}={7+total}',volume)

    def test_relative_exam_gap(self):
        for lang in ('zh','en'):
            text = (ROOT/'src'/lang/'math/frontier.md').read_text()
            gap = 60 * Q(17,100)
            self.assertIn(f'60×0.17={float(gap)}',text)
            self.assertIn(f'60-{float(gap)}={float(60-gap)}',text)
