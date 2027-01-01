"""Check data and geometry in the candidate’s shared mathematical figures."""
from fractions import Fraction
from math import comb, log10, pi, sqrt
import re
import unittest
import xml.etree.ElementTree as ET

from test_calculus import ROOT, chapter


def figure(stem):
    return ET.parse(ROOT/'src/images'/f'{stem}.svg').getroot()


class MathFigures(unittest.TestCase):
    def test_an_ambiguous_reading_is_different_from_an_impossible_one(self):
        def predictions(end, t):
            return (20 - 5*end)*t, 20*t - 5*t*t

        def possible(end, t, seen, epsilon):
            heights = predictions(Fraction(end), Fraction(t))
            return [abs(Fraction(seen) - y) <= Fraction(epsilon) for y in heights]

        self.assertEqual(possible('1.2', '0.4', '6.4', '0.8'), [True, True])
        self.assertEqual(possible('1.2', '0.6', '9.3', '0.8'), [False, False])
        self.assertEqual(possible('1.2', '0.6', '9.3', '0.9'), [True, True])
        self.assertEqual(possible('1.6', '0.6', '8.7', '1.5'), [True, True])
        for end, error, clearance in (('1.2','0.8','0.2'), ('1.6','1.5','0.2')):
            t = Fraction(end)/2
            low, high = predictions(2*t, t)
            self.assertEqual(high-low-2*Fraction(error), Fraction(clearance))
            for i in range(-10,11):
                h = t*i/10
                a, b = predictions(2*t, t+h)
                self.assertEqual(high-low-(b-a), 5*h*h)

    def test_one_frame_starts_with_a_decision_and_ends_with_the_readers_problem(self):
        for lang in ('zh', 'en'):
            self.assertIn('../learning_path.md#one-frame', chapter(lang, 10))
            page = (ROOT/'src'/lang/'learning_path.md').read_text()
            story = page.split('id="one-frame"')[1].split('id="tank-shift"')[0]
            prompt, trial, timing, harder, design = story.split('<details class="solution">')
            self.assertIn('20t-5t^2', prompt)
            self.assertIn('0.8', prompt)
            self.assertNotRegex(prompt, r'0\.6|9\.3|1\.8|1\.6')
            self.assertRegex(trial, r'5\.6.*7\.2.*6\.4')
            self.assertRegex(timing, r'7\.6.*9\.2.*9\.4.*11')
            self.assertIn('1.8-5h^2', timing)
            self.assertIn('1.8÷2=0.9', harder)
            self.assertIn('19.2÷1.6=12', design)
            self.assertIn('8.7', design)

    def test_square_increment_survives_rearrangement_with_corner(self):
        chart = figure("square-step")
        def pieces(group):
            boxes = chart.find(f".//{{*}}g[@id='{group}']").findall("{*}rect")
            return {box.get('fill'): tuple(int(box.get(k)) for k in ('x', 'y', 'width', 'height'))
                    for box in boxes}
        before, after = pieces('cut'), pieces('join')
        self.assertEqual(len(before), 3)
        self.assertEqual(before.keys(), after.keys())
        for color, (_, _, w, h) in before.items():
            self.assertEqual(sorted((w, h)), sorted(after[color][2:]))
        # At the diagram's h = 1 unit, no gaps or overlaps on either side.
        self.assertEqual(sorted(before.values()), [
            (135, 232, 180, 60), (315, 52, 60, 180), (315, 232, 60, 60)])
        self.assertEqual(sorted(after.values()), [
            (45, 365, 180, 60), (225, 365, 180, 60), (405, 365, 60, 60)])
        h = Fraction('0.1')
        self.assertEqual((3+h)**2 - 3**2, 3*h + 3*h + h*h)
        self.assertEqual(((3+h)**2 - 3**2)/h, Fraction('6.1'))
        for lang in ('zh', 'en'):
            prompt, illustration = chapter(lang, 12).split('id="square-step"')[1].split('<details>', 1)
            self.assertNotIn('square-step.svg', prompt)
            illustration = illustration.split('</details>')[0]
            self.assertIn('square-step.svg', illustration)
            self.assertIn('0.3+0.3+0.01=0.61', illustration)

    def test_fall_example_stops_at_the_ground(self):
        distance = lambda t: 5 * Fraction(t)**2
        self.assertEqual(distance('2.1'), Fraction('22.05'))
        self.assertEqual(25 - distance('2.1'), Fraction('2.95'))
        self.assertEqual(distance('2.3'), Fraction('26.45'))
        self.assertGreater(distance('2.3'), 25)
        for lang in ('zh', 'en'):
            text = chapter(lang, 12)
            for number in ('22.05', '2.95', '26.45'):
                self.assertIn(number, text)

    def test_program_the_distance_without_a_constant_acceleration_assumption(self):
        # Integrate the two velocity trapezoids independently of the inverse rule.
        def distance(mid):
            return (20 + mid) / 4 + (mid + 10) / 4
        for tenths in range(120, 181):
            target = Fraction(tenths, 10)
            speed = 2*target - 15
            self.assertEqual(10 <= speed <= 20, 125 <= tenths <= 175)
            self.assertEqual(distance(speed), target)
        self.assertEqual(distance(17), 16)
        for lang in ('zh', 'en'):
            text = chapter(lang, 10).split('id="cart-stop"')[1]
            task, hint, answer = text.split('<details>', 2)
            self.assertNotIn('17.5', task)
            self.assertIn('12.5', hint)
            self.assertIn('17.5', hint)
            self.assertNotIn('9.25', hint)
            self.assertIn('9.25', answer.split('</details>')[0])
            self.assertIn('6.75', answer.split('</details>')[0])

    def test_timing_uncertainty_changes_the_photo_verdict(self):
        # Two possible times for the one unknown exposure. A narrower
        # interval rules out both curves since both rise throughout.
        line = lambda t: 15*t
        height = lambda t: 20*t - 5*t*t
        admissible = lambda y: abs(y - Fraction('8.1')) <= Fraction('0.1')
        first, last = Fraction('0.46'), Fraction('0.54')
        self.assertTrue(admissible(height(first)))
        self.assertTrue(admissible(line(last)))
        self.assertEqual(height(first), Fraction('8.142'))
        self.assertEqual(line(last), Fraction('8.1'))
        self.assertGreater(20 - 10*last, 0)
        first, last = Fraction('0.48'), Fraction('0.52')
        self.assertEqual(height(first), Fraction('8.448'))
        self.assertEqual(line(last), Fraction('7.8'))
        self.assertLess(line(last), 8)
        self.assertGreater(height(first), Fraction('8.2'))
        for lang in ('zh', 'en'):
            prompt, check = chapter(lang, 10).split('0.04', 1)[1].split('<details>', 1)
            self.assertNotIn('8.142', prompt)
            loose, tight = check.split('</details>', 1)[0].split('0.02', 1)
            self.assertIn('15×0.54=8.1', loose)
            self.assertIn('9.2-1.058=8.142', loose)
            self.assertIn('15×0.52=7.8', tight)
            self.assertIn('9.6-1.152=8.448', tight)

    def test_misconceptions_can_be_checked_two_ways(self):
        # Try each side in the role of hypotenuse. Retain the sign of the residual.
        sides = (3, 4, 5)
        errors = {c: sum(x*x for x in sides if x != c) - c*c for c in sides}
        self.assertEqual(errors, {3: 32, 4: 18, 5: 0})
        # At 20 m the roots coincide. At 21 m both algebraic routes must fail.
        for target in (19, 20, 21):
            a, b, c = -5, 20, -target
            square = Fraction(target - 20, a)
            delta = b**2 - 4*a*c
            self.assertEqual(delta, 4*a*a*square)
            self.assertEqual(delta >= 0, target <= 20)
        for lang in ('zh', 'en'):
            text = chapter(lang, 6)
            self.assertRegex(text, r'16\+25=41.*9.*32.*c=5')
            self.assertNotRegex(text, '最常见的失误|most common slip')
            self.assertRegex(chapter(lang, 10), r'\(t-2\)\^2=-1/5.*400-420=-20')

    def test_two_growth_rules(self):
        chart = figure('exponential-growth')
        for key, series in [('linear', [1+100*t for t in range(11)]),
                            ('doubling', [2**t for t in range(11)])]:
            group = chart.find(f".//{{*}}g[@id='{key}']")
            pairs = group.find('{*}polyline').get('points').split()
            for t, (value, xy, mark) in enumerate(zip(series, pairs, list(group)[1:], strict=True)):
                x, y = map(float, xy.split(','))
                self.assertAlmostEqual(x, 76+45*t)
                self.assertAlmostEqual(y, 380-.30*value)
                if key == 'linear':
                    self.assertAlmostEqual(float(mark.get('cx')), x)
                    self.assertAlmostEqual(float(mark.get('cy')), y)
                else:
                    for attr, size, coord in [('x', 'width', x), ('y', 'height', y)]:
                        self.assertAlmostEqual(float(mark.get(attr))+float(mark.get(size))/2, coord)
        for t in (9, 10):
            for value in (1+100*t, 2**t):
                self.assertIn(str(value), [e.text for e in chart.findall('.//{*}text')])
            for lang in ('zh', 'en'):
                self.assertIn(f"| {t} | {1+100*t} | {2**t} |", chapter(lang, 3))

    def test_growth_targets_and_lead(self):
        for target, folds in [(4000, 12), (88488600, 27)]:
            self.assertLess(2**(folds-1), target)
            self.assertGreaterEqual(2**folds, target)
        lead = next(t for t in range(1, 7) if 100*Fraction(11,10)**t > 100+12*t)
        self.assertEqual(lead, 5)
        for lang in ('zh', 'en'):
            body = chapter(lang, 3).replace(',', '')
            for value in ('8848.86', '6710.8864', '13421.7728', '161.051',
                          str(round(1.01**30, 3)), str(round(1.01**365, 1)), str(1+365*.01)):
                self.assertIn(value, body)

    def test_unfinished_rule_and_a_shared_print_error(self):
        diagram = figure('slide-strips')
        self.assertEqual(diagram.attrib['width'], '170mm')
        # Measure the actual printed ticks at full size in mm, before
        # comparing either construction with the mathematical values.
        unit = 170 / float(diagram.attrib['viewBox'].split()[2])
        def ticks(id_):
            group = diagram.find(f".//{{*}}g[@id='{id_}']")
            marks = {int(g.find('{*}text').text): float(g.get('transform')[10:].split(',')[0])*unit
                     for g in group.findall('{*}g')}
            self.assertEqual(set(marks), {1, 2, 3, 5, 10})
            return {k: x - marks[1] for k, x in marks.items()}
        a, b = ticks('top'), ticks('bottom')
        self.assertEqual(a, b)
        span = b[10]
        self.assertEqual(span, 156)
        for k, value in a.items():
            self.assertAlmostEqual(value, span*log10(k), delta=.0001)
        for shift in (0, .5, 1):
            top, lower = dict(a), dict(b)
            top[2] += shift
            lower[2] += shift
            lower[4] = lower[2]+top[2]
            lower[8] = lower[4]+top[2]
            lower[9] = lower[3]+top[3]
            self.assertEqual(top[3]+lower[2], top[2]+lower[3])
            for k, copies in ((4, 2), (8, 3), (9, 0)):
                self.assertAlmostEqual(lower[k] - span*log10(k), copies*shift, delta=.0001)
            self.assertAlmostEqual(top[5]+lower[2]-lower[10], shift, delta=.0001)
        for lang in ('zh', 'en'):
            task = chapter(lang, 4).split('id="slide-workshop"', 1)[1]
            prompt, construction, check, _ = task.split('<details>', 3)
            self.assertIn('slide-strips.svg', prompt)
            self.assertNotIn('log-scale.svg', prompt)
            self.assertIn('log-scale.svg', construction.split('</details>', 1)[0])
            self.assertIn('3 × 2', construction.split('</details>', 1)[1])
            self.assertNotIn('2 × 5', construction)
            self.assertIn('2 × 5', check.split('</details>', 1)[0])

    def test_log_scale_and_slide_rule(self):
        chart = figure('log-scale')
        def positions(key):
            group = chart.find(f".//{{*}}g[@id='{key}']")
            return {int(row.find('{*}text').text): float(row.get('transform')[10:].split(',')[0])
                    for row in group.findall('{*}g')}
        self.assertEqual(positions('decades'), {10**i: 58+141*i for i in range(5)})
        top = positions('top')
        bottom = positions('bottom')
        self.assertEqual(top[1], bottom[2])
        self.assertEqual(top[3], bottom[6])
        for n in bottom:
            self.assertAlmostEqual(bottom[n], 58+430*log10(n), delta=.001)
            self.assertAlmostEqual(top[n], 58+430*log10(2*n), delta=.001)
        for x in (4, 6):
            # Aligning the 1 initially overshoots the scale. Align the 10
            # instead. The point observed on the short strip is one tenth.
            self.assertGreater(top[5] + bottom[x] - top[1], bottom[10])
            mark = top[5] + bottom[x] - top[10]
            self.assertAlmostEqual(mark, bottom[x // 2], delta=.002)
            self.assertEqual(10 * (x // 2), x * 5)
        self.assertLess(1000**4, 2**40)
        self.assertLess(2**40, 1100**4)
        for lang in ('zh', 'en'):
            page = chapter(lang, 4)
            for value in ('log-scale.svg', '998.56', '1.4641', str(round(40*log10(2),4))):
                self.assertIn(value, page)

    def test_nonincluded_angle_and_two_separate_tracings(self):
        chart = figure('two-triangles')
        for mode, expected in (('both', 'OPXY'), ('near', 'OPX'), ('far', 'OPY')):
            g = chart.find(f".//{{*}}g[@id='{mode}']")
            pts = {p.get('data-name'): (float(p.get('cx')), float(p.get('cy')))
                   for p in g.findall('{*}circle') if p.get('data-name')}
            self.assertEqual(set(pts), set(expected))
            ox, oy = pts['O']
            px, py = pts['P']
            unit = (px-ox)/6
            self.assertGreater(unit, 0)
            self.assertEqual(oy-py, 3*unit)
            if mode == 'both':
                ring = g.find('{*}circle')
                self.assertEqual([float(ring.get(field)) for field in ('cx','cy','r')],
                                 [px,py,4*unit])
            for point in expected[2:]:
                x, y = pts[point]
                self.assertEqual(y, oy)
                self.assertGreater(x, ox)
                self.assertAlmostEqual((x-px)/unit, (-1 if point == 'X' else 1)*sqrt(7), delta=.00001)
        for lang in ('zh','en'):
            text = chapter(lang, 5).split('id="two-triangles"')[1]
            task, solution, tally, bounds = text.split('<details>', 3)
            self.assertNotIn('OPX', task)
            self.assertNotIn('two-triangles.svg', task)
            proof, data = solution.split('</details>')
            self.assertIn('two-triangles.svg', proof)
            self.assertIn('SSA', proof)
            self.assertRegex(data, '52.*46.*53.*37.*27.*24')
            self.assertNotRegex(data, r'92%|53%|38\.2')
            self.assertRegex(tally, '165.*151.*88.*63.*38[.]2')
            self.assertNotIn('41', tally.split('</details>')[1])
            self.assertRegex(bounds.split('</details>')[0], r'(?s)55\s*−\s*9.*46.*55\s*−\s*14.*41')

    def test_hypotenuse_dissection(self):
        chart = figure('pythagorean-squares')

        def points(node):
            return [tuple(map(int, pair.split(','))) for pair in node.get('points').split()]

        def measure(vertices):
            edges = list(zip(vertices, vertices[1:]+vertices[:1]))
            twice_area = abs(sum(x*v-y*u for (x,y),(u,v) in edges))
            lengths = sorted((x-u)**2+(y-v)**2 for (x,y),(u,v) in edges)
            return twice_area, lengths

        for key, side, scale in [('leg-a',3,27), ('leg-b',4,27), ('hypotenuse',5,27), ('whole',5,39)]:
            square = chart.find(f".//{{*}}polygon[@id='{key}']")
            size = (scale*side)**2
            self.assertEqual(measure(points(square)), (2*size, [size]*4))

        whole = points(chart.find(".//{*}polygon[@id='whole']"))
        tiles = [points(tile) for tile in chart.find(".//{*}g[@id='tiles']")]
        self.assertEqual(len(tiles), 5)
        for i, triangle in enumerate(tiles[:4]):
            self.assertEqual(triangle[:2], [whole[i], whole[(i+1)%4]])
            self.assertEqual(triangle[2], tiles[4][i])
            self.assertEqual(measure(triangle), (12*39**2, [k*39**2 for k in (9,16,25)]))
        self.assertEqual(measure(tiles[-1]), (2*39**2, [39**2]*4))
        self.assertEqual(sum(measure(t)[0] for t in tiles), measure(whole)[0])
        for lang in ('zh', 'en'):
            body = chapter(lang, 6)
            for check in ('pythagorean-squares.svg', '9/5', '16/5', 'c(x+y)=c^2',
                          'a^2+b^2-2bx', '139.7', '68.5'):
                self.assertIn(check, body)

    def test_clock_arch_and_polygon_bounds(self):
        chart = figure('circle-pi')
        clock = chart.find(".//{*}circle[@id='clock']")
        x,y,r = [float(clock.get(k)) for k in ('cx','cy','r')]
        marks = [(float(p.get('cx')),float(p.get('cy'))) for p in chart.findall('.//{*}circle')
                 if p.get('r') == '5' and float(p.get('cx')) < 346]
        for xy, (u,v) in zip(marks, [(0,-1),(0,0),(sqrt(3)/2,.5),(0,1),(sqrt(3)/2,-.5)], strict=True):
            self.assertAlmostEqual(xy[0], x+r*u, delta=.001)
            self.assertAlmostEqual(xy[1], y+r*v, delta=.001)
        arch = chart.find(".//{*}circle[@id='arch']")
        x,y,r = [int(arch.get(k)) for k in ('cx','cy','r')]
        left, height, right = map(int, re.findall(r'\d+', chart.find(".//{*}path[@id='span']").get('d')))
        scale = r/20
        self.assertEqual((left+right, right-left), (2*x, 24*scale))
        self.assertEqual((y-height, height-(y-r)), (16*scale, 4*scale))
        self.assertEqual((right-x)**2+(height-y)**2, r**2)
        self.assertLess(6*sqrt(3), 4*pi)
        self.assertLess(4*pi, 24/sqrt(3))
        self.assertTrue(223/71 < 3.1415926 < pi < 3.1415927 < 355/113 < 22/7)
        for lang in ('zh', 'en'):
            body = chapter(lang, 7)
            for check in ('circle-pi.svg', '3.14159292', 'Cr/2', '160=8r',
                          '20^2+21^2=29^2', str(round(100000/(70*pi)))):
                self.assertIn(check, body)

    def test_two_liu_hui_ratios_share_an_input_not_a_denominator(self):
        diameter, area = 20, 314
        perimeter = 2 * Fraction(area, diameter//2)
        self.assertEqual(perimeter, Fraction('62.8'))
        self.assertEqual(Fraction(area, diameter**2), Fraction(157, 200))
        self.assertEqual(perimeter/diameter, Fraction(157, 50))
        self.assertLess(perimeter/diameter, pi)
        # A separate noisy reading does not resolve the last digits.
        for value in ('3.14', '3.1416'):
            self.assertLessEqual(abs(3141 - 1000*Fraction(value)), 2)
        for lang in ('zh', 'en'):
            body = chapter(lang, 7)
            exercise = body[body.index('id="liu-ratios"'):]
            prompt, reveal = exercise.split('<details>', 1)
            for clue in ('20', '192', '314', '62.8', '157'):
                self.assertIn(clue, prompt)
            for result in ('157/200', '157/50'):
                self.assertNotIn(result, prompt)
                self.assertIn(result, reveal.split('</details>', 1)[0])
            for clue in ('31.4', '62.8', '3,141.6', '3,140', '3,141'):
                self.assertIn(clue, reveal.split('Cr/2', 1)[1])

    def test_bounds_decide_the_comparison_without_importing_pi(self):
        low, high = map(Fraction, ('3.1415926', '3.1415927'))
        entry = Fraction('3.1415926536')
        other = Fraction(355, 113)
        self.assertLess(low, entry)
        self.assertLess(entry, high)
        self.assertEqual(high-low, Fraction('0.0000001'))
        self.assertEqual((high + 2*(high-low))*113, Fraction('354.9999977'))
        self.assertLess(max(entry-low, high-entry), high-low)
        self.assertLess(2*(high-low), other-high)
        for lang in ('zh', 'en'):
            chapter_text = chapter(lang, 7)
            before, after = chapter_text.split('3.1415926536', 1)
            self.assertNotRegex(before, '更细的近似|closer estimate')
            prompt, answer = after.split('<details>', 1)
            self.assertIn('355/113', prompt)
            self.assertNotIn('354.9999977', prompt)
            self.assertIn('354.9999977', answer.split('</details>')[0])

    def test_axes_and_quadrants_by_multiplication(self):
        def slope(x, y):
            return Fraction(y, x) if x else None
        x, y = 1, 0
        for expected in (0, None, 0, None):
            self.assertEqual(slope(x, y), expected)
            if x:
                self.assertEqual(x * slope(x, y), y)
            else:
                self.assertNotEqual(0, y)
            x, y = -y, x
        self.assertEqual((x, y), (1, 0))
        for a, b in [(3,4), (-3,4), (0,1), (1,0)]:
            self.assertEqual(slope(a,b), slope(-a,-b))
        for lang in ('zh', 'en'):
            prompt, answer = chapter(lang, 8).split('id="which-zero"')[1].split('<details>', 1)
            for a in ['0°', '90°', '180°', '270°']:
                self.assertIn(a, prompt)
            self.assertNotIn('1 ÷ 0', prompt)
            self.assertIn('1 ÷ 0', answer.split('</details>')[0])

    def test_quarter_turn_and_projected_dimensions(self):
        chart = figure('rotation-projection')
        def shape(tag, key):
            return chart.find(f".//{{*}}{tag}[@id='{key}']")
        turn = shape('path', 'rotation')
        x,y,rx,ry,angle,large,sweep,u,v = map(float, re.findall(r'[0-9.]+', turn.get('d')))
        self.assertEqual([angle,large,sweep], [0,0,0])
        self.assertEqual((x,y), (172+46,180-2*46))
        self.assertEqual((u,v), (172-2*46,180-46))
        self.assertAlmostEqual(rx, 46*sqrt(5), delta=.001)
        self.assertEqual(rx,ry)
        front = shape('polygon','front')
        top = shape('rect','top')
        side = shape('rect','right')
        xs,ys = zip(*(map(int, pair.split(',')) for pair in front.get('points').split()))
        self.assertEqual(set(xs), {400,480,560})
        self.assertEqual(set(ys), {177,257,337})
        self.assertEqual(min(xs), int(top.get('x')))
        self.assertEqual(min(ys), int(side.get('y')))
        self.assertEqual(max(xs)-min(xs), int(top.get('width')))
        self.assertEqual(max(ys)-min(ys), int(side.get('height')))
        self.assertEqual(int(top.get('height')), int(side.get('width')))
        self.assertEqual(int(side.get('width')), 2*40)

    def test_projection_can_lose_a_cube(self):
        whole = {(x,y,z) for x in range(2) for y in range(2) for z in range(2)}
        def project(cubes, axis):
            return {c[:axis]+c[axis+1:] for c in cubes}
        tops, counts, plans = set(), set(), set()
        columns = sorted(project(whole, 2))
        for corner in whole:
            changed = whole - {corner}
            for axis in range(3):
                self.assertEqual(project(whole, axis), project(changed, axis))
            # The number of cubes and the top height differ for overhangs.
            counts.add(tuple(sum(c[:2] == p for c in changed) for p in columns))
            heights = tuple(max(z + 1 for x, y, z in changed if (x, y) == p) for p in columns)
            self.assertEqual(sorted(heights), [1,2,2,2] if corner[2] else [2]*4)
            tops.add(heights)
            plans.add(tuple(tuple((*p,z) in changed for p in columns) for z in (0,1)))
        self.assertEqual((len(counts), len(tops), len(plans)), (4,5,8))
        for lang in ('zh', 'en'):
            body = chapter(lang, 8)
            for value in ('rotation-projection.svg', '(-2,1)', '150^', '(4+s)/s=6/2=3'):
                self.assertIn(value, body)
            self.assertIn('右前格高 1' if lang == 'zh' else 'front right one has height 1',body)
            self.assertIn('先选三维模型' if lang == 'zh' else 'select a 3D model', body)
            self.assertIn('分层画两张' if lang == 'zh' else 'for each layer', body)

    def test_shadow_survey(self):
        chart = figure('similar-triangles')
        for key, height, shadow in [('tower', 4.5, 6), ('pole', 1.5, 2)]:
            triangle = chart.find(f".//{{*}}polygon[@id='{key}']")
            (ax, ay), (bx, by), (cx, cy) = [
                tuple(int(x) for x in pair.split(',')) for pair in triangle.get('points').split()
            ]
            self.assertEqual((ax, by), (bx, cy))
            self.assertEqual(by-ay, 54*height)
            self.assertEqual(cx-bx, 54*shadow)
            self.assertEqual(Fraction(by-ay, cx-bx), Fraction(3,4))
        for lang in ('zh', 'en'):
            page = chapter(lang, 5)
            for n in ('1.618', '0.618', '4.5', '7.5', '108', '92%', '53%'):
                self.assertIn(n, page)
            self.assertIn('2x=80', page)
            self.assertIn('x=40', page)
            self.assertIn('6x=4(x+20)', page)
        x = Fraction(4*20, 6-4)
        self.assertEqual(x, 40)
        self.assertEqual(2+2*x/4, 22)
        self.assertEqual(2+2*(x+20)/6, 22)

    def check_frequencies(self, chart):
        trials = list(map(int, chart.get('data-n').split()))
        runs = {g.get('id'): g for g in chart.findall('.//{*}g[@data-heads]')}
        self.assertEqual(set(runs), {'A', 'B', 'C'})
        for name, run in runs.items():
            counts = list(map(int, run.get('data-heads').split()))
            points = run.find('{*}polyline').get('points').split()
            n0 = h0 = 0
            for n, h, pair, mark in zip(trials, counts, points, list(run)[1:], strict=True):
                self.assertGreater(n, n0)
                self.assertTrue(0 <= h-h0 <= n-n0, (name,n,h))
                n0, h0 = n, h
                x, y = map(float, pair.split(','))
                self.assertAlmostEqual(x, 74+136*log10(n), delta=.005)
                self.assertAlmostEqual(y, 312-260*h/n, delta=.0005)
                if name == 'A':
                    self.assertEqual((float(mark.get('cx')), float(mark.get('cy'))), (x, y))
                elif name == 'B':
                    self.assertAlmostEqual(float(mark.get('x')) + 4, x)
                    self.assertAlmostEqual(float(mark.get('y')) + 4, y)
                else:
                    self.assertTrue(mark.get('d').startswith('M'+pair.replace(',', ' ')+'m'))
            if name == 'A':
                record = dict(zip(trials, counts))
                for n, h in [(1,1),(2,1),(3,2),(10,7),(100,52),(1000,503)]:
                    self.assertEqual(record[n], h)
                for lang in ('zh', 'en'):
                    for n in (10,100,1000):
                        self.assertRegex(chapter(lang, 1), rf'\| {n} \| {record[n]} \| [^\n]*{record[n]/n:g}')

    def test_probability_records_are_possible(self):
        chart = figure('probability-frequency')
        self.check_frequencies(chart)
        run = chart.find(".//{*}g[@id='A']")
        run.set('data-heads', '2 '+run.get('data-heads').split(' ', 1)[1])
        with self.assertRaises(AssertionError):
            self.check_frequencies(chart)

    def test_square_bound_and_tail_counts(self):
        # Enumerate scores by heads count. The general argument is in the chapter.
        for n in range(1, 101):
            squares = sum(comb(n,h)*(2*h-n)**2 for h in range(n+1))
            self.assertEqual(squares, n*2**n)
            for margin in [Fraction(1,10), Fraction(1,3), Fraction(1,2)]:
                far = sum(comb(n,h) for h in range(n+1) if abs(2*h-n) > 2*n*margin)
                self.assertLessEqual(Fraction(far, 2**n), 1/(4*n*margin**2))
        ways = [1]
        for k in range(40):
            next_row = Fraction(ways[-1]*(100-k), k+1)
            self.assertEqual(next_row, comb(100,k+1))
            ways.append(next_row)
        tail = 2*sum(ways)
        for lang in ('zh', 'en'):
            text = chapter(lang, 1)
            count = sum(comb(10, h) for h in range(7, 11))
            self.assertIn(rf'\frac{{{count}}}{{{2**10}}}={count/2**10}\approx17.2\%', text)
            self.assertIn(str(tail), text)
            self.assertIn(str(sum(ways[:31])), text)
            self.assertIn(r'q\le 1/(4n\varepsilon^2)', text)

    def test_removal_timing_and_wheel_distance(self):
        before = (8-4) * 2**2
        after = 8 * 2**2 - 4
        self.assertEqual(after-before, 4*(2**2-1))
        distance, diameter = 1000*100, 2*35
        turns = distance / (diameter*pi)
        for lang in ('zh', 'en'):
            self.assertRegex(chapter(lang, 3), rf'8 × 2 × 2.*{8*4}.*{after}')
            self.assertRegex(chapter(lang, 7),
                             rf'{diameter}\\pi.*{round(diameter*pi)}.*{distance:,}.*{round(turns)}')

    def test_tangent_and_parabola(self):
        chart = figure('derivative-slope')
        def coords(t, s):
            return (64+108*t, 350-18*s)
        points = {(int(p.get('cx')), int(p.get('cy'))) for p in chart.findall('.//{*}circle')}
        self.assertEqual(points, {coords(3,9),coords(4,15),coords(4,16)})
        line = chart.find(".//{*}path[@stroke='#b3312d']")
        x1,y1,x2,y2 = map(float, re.findall(r'[0-9.]+', line.get('d')))
        self.assertAlmostEqual((y1-y2)/(x2-x1)*108/18, 6)
        self.assertAlmostEqual(y1+(388-x1)*(y2-y1)/(x2-x1), 188)
        # The control point is at half the time with the initial height.
        path = chart.find(".//{*}path[@stroke='#155bad']")
        self.assertEqual(path.get('d'), 'M64 350 Q290.8 350 517.6 32.48')
        for i in range(11):
            u = i/10
            x,y = coords(4.2*u, (4.2*u)**2)
            self.assertAlmostEqual(x, 64*(1-u)**2+2*290.8*u*(1-u)+517.6*u*u)
            self.assertAlmostEqual(y, 350*(1-u*u)+32.48*u*u)

    def test_quadratic_roots_vertex_and_shape(self):
        graph = figure('quadratic-parabola')
        labels = {t.text for t in graph.findall('.//{*}text')}
        self.assertTrue({'(1, 0)', '(2, −1)', '(3, 0)', 'x = 2', 'y = (x − 2)² − 1'} <= labels)
        def plot(x):
            return 60 + 110*x, 240 - 62*((x-2)**2-1)
        points = {(int(p.get('cx')), int(p.get('cy'))) for p in graph.findall('.//{*}circle')}
        self.assertEqual(points, {plot(x) for x in (1, 2, 3)})
        path = graph.find(".//{*}path[@stroke='#155bad']").get('d')
        self.assertRegex(path, r'^M\d+ \d+ Q\d+ \d+ \d+ \d+$')
        x0, y0, xc, yc, x1, y1 = map(int, re.findall(r'\d+', path))
        for i in range(17):
            t = Fraction(i, 16)
            def bezier(p, c, q):
                return (1-t)**2*p + 2*t*(1-t)*c + t*t*q
            self.assertEqual((bezier(x0, xc, x1), bezier(y0, yc, y1)), plot(4*t))
        for lang in ('zh', 'en'):
            self.assertIn('$(x-2)^2-1$', chapter(lang, 10))

    def test_quadratic_answer_and_rounding(self):
        # A correct formula can be followed by incorrect decimal answers.
        self.assertLess(Fraction('1.2247')**2, Fraction(3, 2))
        self.assertGreater(Fraction('1.2248')**2, Fraction(3, 2))
        for lang in ('zh', 'en'):
            label = ('核对精确根、近似根和代回结果' if lang == 'zh' else
                     'Check the exact roots, rounding and substitution')
            prompt, solution = chapter(lang, 10).split(f'<details><summary>{label}</summary>')
            prompt = prompt.rstrip().splitlines()[-1]
            block = solution.split('</details>')[0]
            for pair, residual in [(('2.45', '-0.45'), '1.205'), (('2.22', '-0.22'), '-0.0232')]:
                for value in pair:
                    x = Fraction(value)
                    self.assertEqual(2*x*x-4*x-1, Fraction(residual))
                    self.assertIn(value, prompt if residual == '1.205' else block)
                self.assertIn(f'={residual}$', block)
            self.assertIn(r'$2\times(6/4)-3=0$', block)
            self.assertIn('$(2ax+b)^2=b^2-4ac$', chapter(lang, 10))

    def test_ball_arch_and_fence(self):
        height = lambda t: 20*t-5*t*t
        self.assertEqual([height(t) for t in range(5)], [0, 15, 20, 15, 0])
        self.assertEqual(height(Fraction(1, 2)), Fraction('8.75'))
        parabola = lambda x: 2-Fraction(x*x, 8)
        circle = lambda x: sqrt(25-x*x)-3
        for x in (-4, 0, 4):
            self.assertEqual(parabola(x), circle(x))
        self.assertEqual(parabola(3), Fraction('0.875'))
        self.assertLess(Fraction('0.87'), parabola(3))
        self.assertLess(parabola(3), Fraction('0.93'))
        self.assertLess(Fraction('0.93'), circle(3))
        self.assertEqual([w*(10-w) for w in range(1, 5)], [9, 16, 21, 24])
        # At half a second even the closer of the two predictions fails.
        reading = Fraction('8.1')
        error = Fraction('0.1')
        t = Fraction(1, 2)
        self.assertLess(error, reading - 15*t)
        self.assertLess(reading - 15*t, 20*t - 5*t*t - reading)
        for lang in ('zh', 'en'):
            body = chapter(lang, 10)
            for value in ['8.75', '7.5', '8.1', '8.2', '0.875', '0.87', '0.93', '0.59', '3.41']:
                self.assertIn(value, body)
