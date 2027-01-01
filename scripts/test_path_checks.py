"""Cross-check the bilingual route tables and folded practice against chapter metadata."""
import csv
import re
import unittest
from fractions import Fraction
from itertools import combinations, product
from statistics import median

import yaml

from check_evidence import ROOT, LANGS
from check_teaching import project_briefs
from passage_map import blocks
from validate_book import frontmatter_parts


def page(lang, name):
    return (ROOT/'src'/lang/(name+'.md')).read_text()


def solutions(block):
    task, key = re.split(r'<details>\s*<summary>[^<]+</summary>', block, maxsplit=1)
    answer, tail = key.split('</details>', 1)
    if '<details' in task or '<details' in answer or not answer.strip():
        raise ValueError('expected one closed key after the task')
    return task, answer, tail


class PathChecks(unittest.TestCase):
    def test_infer_flock_start_from_first_observable_difference(self):
        def track(start, separation):
            left, right = 0, start
            for _ in range(3):
                step = -1 if separation and right - left <= 4 else 1
                left, right = left + step, right - step
                yield left, right

        a, b = (list(track(8, rule)) for rule in (False, True))
        self.assertEqual(a, [(1, 7), (2, 6), (3, 5)])
        self.assertEqual(b, [(1, 7), (2, 6), (1, 7)])
        # Starts above eight still have a gap greater than four after two rounds.
        starts = []
        for start in range(1, 33):
            first = next((i for i,(x,y) in enumerate(zip(track(start, False),
                              track(start, True)), 1) if x != y), None)
            if first == 3:
                starts.append(start)
        self.assertEqual(starts, [7, 8])
        for lang in LANGS:
            self.assertIn('../learning_path.md#flock-gap',
                          page(lang, 'nature/02-complexity-and-emergence'))
            card = page(lang, 'learning_path').split('id="flock-gap">', 1)[1]
            prompt, forward, inverse = card.split('id="practice-n3"', 1)[0].split(
                '<details class="solution">')
            self.assertRegex(prompt, '轮初相距四格或更近|four squares or less')
            self.assertNotRegex(prompt, '6 − 2|只剩 7|only 7')
            self.assertRegex(forward, '最小是 2|minimum of 2')
            self.assertRegex(forward, '最小是 4|minimum of 4')
            self.assertRegex(inverse, '只剩 7|only 7 works')

    def test_domino_stages(self):
        # Ten intervals per row. The midpoint is the sixth tile, not the fifth.
        gaps = 11 - 1
        rows = ((2, 4, 2), (1, 2, Fraction(1, 2)))
        halfway = [Fraction(length, gaps) * 5 / middle for length, _, middle in rows]
        self.assertEqual(halfway, [Fraction(1, 2), 1])
        self.assertEqual([Fraction(length, total) for length, total, _ in rows],
                         [Fraction(1, 2)] * 2)
        for lang in LANGS:
            block = page(lang, 'learning_path').split('id="practice-n6">', 1)[1]
            task, answer = block.split('<details class="solution">', 1)
            answer = answer.split('</details>', 1)[0]
            self.assertRegex(task, '平均传播速度|average speed')
            self.assertNotRegex(task, '第六块|sixth tile')
            self.assertRegex(answer, '第六块|sixth tile')
            self.assertRegex(answer, r'0\.5 ÷ 0\.5 [＝=] 1 (米每秒|m/s)')
            self.assertRegex(answer, '位置差除以时间差|difference in starting times')

    def test_chain_distribution_and_unknown_shortcuts(self):
        # Table 1 (All Chains) of Travers & Milgram. Starting at remove 0,
        # each row must explain all exits before the next row.
        reached = [296,217,158,122,95,76,50,38,17,10,6,4,1,1,1,0]
        dropped = [79,59,34,24,11,12,4,5,1,2,0,0,0,0,1]
        counts = {i: a-b-out for i,(a,b,out) in
                  enumerate(zip(reached[:-1], reached[1:], dropped, strict=True)) if a-b != out}
        self.assertEqual(sum(counts.values()), 64)
        self.assertEqual(sum(n*i for i,n in counts.items()), 394)
        self.assertEqual(sum(n*(i-1) for i,n in counts.items()), 330)
        self.assertEqual(max(counts, key=counts.get)-1, 6)
        self.assertEqual(max(counts)-1, 10)

        def distance(edges):
            seen = {'A'}
            for step in range(1, 6):
                seen |= {v for edge in edges if seen.intersection(edge) for v in edge}
                if 'E' in seen:
                    return step

        # Test all 1,024 undirected graphs. Retain those that permit this
        # trip with compulsory direct delivery to a known target.
        all_edges = [''.join(pair) for pair in combinations('ABCDE', 2)]
        route = {'AB','BC','CD','DE'}
        lengths = []
        for bits in product((0,1), repeat=len(all_edges)):
            edges = {pair for pair,used in zip(all_edges,bits) if used}
            if not route <= edges or edges.intersection({'AE','BE','CE'}):
                continue
            d = distance(edges)
            lengths.append(d)
            self.assertEqual(d, 2 if 'AD' in edges else 3 if edges & {'AC','BD'} else 4)
        self.assertEqual(sorted(lengths), [2,2,2,2,3,3,3,4])
        self.assertEqual(distance(route | {'AF','EF'}), 2)
        for lang in LANGS:
            block = page(lang, 'learning_path').split('id="chain-table"')[1].split(
                    'id="nature-combine"')[0]
            start, first, second = block.split('<details class="solution">')
            self.assertEqual([(int(a), int(b)) for a,b in
                             re.findall(r'^\| (\d+) \| (\d+) \|$', start, re.M)], list(counts.items()))
            for n in (2,9,12):
                self.assertIn(f'1969-2786545.pdf#page={n})',start)
            self.assertNotRegex(start, r'394|5\.15625')
            self.assertIn('330 ÷ 64 = 5.15625',first)
            self.assertIn('394 ÷ 64 = 6.15625',first)
            self.assertNotIn('A → D → E',first)
            self.assertIn('A → D → E',second)
            nature = next((ROOT/'src'/lang/'nature').glob('05-*.md')).read_text()
            self.assertRegex(nature, r'8 − 2 = 6.*7 \+ 2 = 9')
    def test_two_boards_when_the_shutter_window_changes(self):
        def beats(start, gap, end=12):
            return set(range(start, end+1, gap))

        left = beats(1, 4)
        self.assertEqual([left & beats(s, 6) for s in (1, 2, 3)], [{1}, set(), {9}])
        self.assertFalse(beats(1, 4, 1200) & beats(2, 6, 1200))
        for s, expected in [(1, (True, False)), (3, (False, True))]:
            self.assertEqual(tuple(bool(left & beats(s, 6) & window) for window in
                                   (set(range(1, 9)), set(range(4, 11)))), expected)

        # Draw before discovering the first beat. Try every subset of six blank cells.
        blank = sorted(set(range(1, 9)) - left)
        for start, solutions_expected in [
            (1, {(2, 3), (3, 8)}), (2, {(2, 3, 7), (3, 7, 8)})
        ]:
            plans = set()
            window = set(range(start, 9))
            for selected in product([False, True], repeat=len(blank)):
                marked = tuple(n for n, take in zip(blank, selected) if take)
                if all((left | set(marked)) & beats(s, 6) & window for s in (1, 2, 3)):
                    plans.add(marked)
            self.assertEqual({plan for plan in plans if len(plan) == min(map(len, plans))},
                             solutions_expected)
        for lang in LANGS:
            for entry in ('introduction', 'learning_path', 'world_logic'):
                self.assertIn('(faq.md#photo-shift)', page(lang, entry))
            new = page(lang, 'faq').split('{#photo-shift}')[1].split('\n## ')[0]
            setup, help_text, rest = solutions(new)
            self.assertNotIn('4 × 3', setup + help_text)
            self.assertTrue(all(str(x) in setup for x in (1, 2, 4, 6, 12)))
            _, reply, rest = solutions(rest)
            self.assertIn('4 × 3 = 12', reply)
            self.assertIn('6 × 2 = 12', reply)
            _, key, rest = solutions(rest)
            self.assertIn('单数' if lang == 'zh' else 'odd', key)
            def next_round(text, name):
                intro, block = text.strip().split('</summary>', 1)
                self.assertTrue(intro.startswith(f'<details class="extension" id="photo-{name}"><summary>'))
                return block

            windows, key, rest = solutions(next_round(rest, 'direct'))
            self.assertRegex(windows, r'1.*8.*4.*10')
            self.assertRegex(key, r'1.*7.*3.*9')
            design, key, rest = solutions(next_round(rest.strip().removeprefix('</details>'), 'layout'))
            self.assertRegex(key, r'2.*3.*3.*8')
            note, message, rest = solutions(rest)
            self.assertIn('快门' if lang == 'zh' else 'clap for the shutter', note)
            self.assertRegex(message, r'2.*8')
            self.assertNotIn('7', message)
            _, key, revisit = solutions(rest)
            self.assertRegex(key, r'2.*3.*7')
            request, plan, after = solutions(next_round(revisit, 'remake'))
            self.assertRegex(request, r'1.*5.*2.*8')
            self.assertRegex(plan, r'1.*7.*5.*2.*3.*7')
            self.assertIn('world_logic.md#', after)
            self.assertIn('craft/01-choosing-problems.md#own-problem', after)

    def test_movable_pictures_change_the_minimum(self):
        # Two existing pictures (1,5) and at most two fresh ones. For a final
        # board, each original cell vacated requires one move and one suffices.
        schedules = [set(range(start, 9, 6)) for start in (1, 2, 3)]
        plans = [set(cells) for n in range(2, 5) for cells in combinations(range(1, 9), n)]
        for last in (6, 7, 8):
            window = set(range(2, last + 1))
            possible = [p for p in plans if all(p & w & window for w in schedules)]
            if last == 6:
                self.assertFalse(possible)
                continue
            self.assertIn({2, 3, 5, 7}, possible)
            self.assertEqual(min(len({1, 5} - p) for p in possible), 1)
            # Check what changes if the left half is available for every beat.
            self.assertEqual(set.intersection(schedules[0], window), {7})

    def test_growth_model_can_outgrow_whole_dots(self):
        counts = [8 * Fraction(3, 2)**i for i in range(5)]
        self.assertEqual(counts[:4], [8, 12, 18, 27])
        self.assertEqual(counts[-1], Fraction(81, 2))
        self.assertEqual(8 + 2*4, 16)
        # Work in tenths of a millimeter throughout.
        height = 88488600
        self.assertTrue(2**26 < height < 2**27)
        for lang in LANGS:
            intro = page(lang, 'introduction')
            _, coin, rest = solutions(solutions(intro)[2])
            self.assertRegex(coin, r'第六次出反面的机会仍是一半|the chance of tails on the next toss at one half')
            folding, growth = rest.split('### 5. ', 1)
            self.assertRegex(folding, r'0\.1.*8,?848\.86')
            self.assertIn('math/03-exponential-growth.md', folding)
            first, key, other = solutions(growth)
            self.assertRegex(first, r'8 个点|eight dots')
            self.assertNotIn('$y=', folding + first)
            self.assertIn('$y=a(1+r)^t$', key)
            change, check, _ = solutions(other)
            self.assertRegex(change, r'每个点都要完整|Every dot must be whole')
            self.assertNotIn('13.5', change)
            self.assertIn('12 + 4 = 16', check)
            self.assertIn('27 ÷ 2 = 13.5', check)
            self.assertIn('40.5', check)

    def test_wrong_turns_depend_on_which_visitors_we_count(self):
        def rates(old, new):
            return Fraction(2, old), Fraction(4, new)

        self.assertEqual(rates(10, 40), (Fraction(1, 5), Fraction(1, 10)))
        self.assertEqual(rates(8, 8), (Fraction(1, 4), Fraction(1, 2)))
        for old, new in product(range(2, 11), range(4, 41)):
            before, after = rates(old, new)
            self.assertEqual(before < after, new < 2 * old)
            self.assertEqual(before == after, new == 2 * old)
        for lang in LANGS:
            _, totals, rest = solutions(page(lang, 'about-hello'))
            self.assertIn('4 ÷ 40 = 10%', totals)
            question, by_group, rest = solutions(rest)
            self.assertNotIn('4 ÷ 8', question)
            self.assertIn('2 ÷ 8 = 25%', by_group)
            self.assertIn('4 ÷ 8 = 50%', by_group)
            self.assertRegex(by_group, r'十六人|sixteen newcomers')
            self.assertRegex(by_group, r'不知道|unknown')
            self.assertRegex(solutions(rest)[1], r'每十人错一人|one in ten')

    def test_annual_list_counts_do_not_count_distinct_finished_books(self):
        first = set("ABC")
        for second, finished in [('CDE', 4), ('FDE', 5)]:
            entries = first | set(second)
            self.assertEqual(len(first) + len(second), 6)
            self.assertEqual(len(entries - {'E'}), finished)
        for lang in LANGS:
            article = page(lang, 'about-hello')
            for _ in range(3):
                _, _, article = solutions(article)
            question, answer, _ = solutions(article)
            self.assertRegex(question, r'读完了四百多本不同的书|finished over four hundred different books')
            self.assertNotRegex(question, r'六条记录只涉及五种书|Six entries cover five titles')
            self.assertRegex(answer, r'读完的只有四种|four titles were completed')
            self.assertRegex(answer, r'换成已读完的己|with a finished book F')
            self.assertRegex(answer, r'跨年合并同一本|Match repeated works across years')

    def test_three_positions_leave_instantaneous_speed_undetermined(self):
        tenth = Fraction(1, 10)

        def readings(h):
            square = (5+h)**2
            corner = 25 + 10*h + tenth*abs(h)
            smooth = square + (h+tenth)*h*(h-tenth)
            return square, corner, smooth

        for i, y in [(-1, '24.01'), (0, '25'), (1, '26.01')]:
            self.assertEqual(readings(i*tenth), (Fraction(y),)*3)
        for step in (10, 100, 10000):
            for sign in (-1, 1):
                h = Fraction(sign, step)
                slopes = tuple((s-25)/h for s in readings(h))
                self.assertEqual(slopes, (10+h, 10+sign*tenth, Fraction('9.99')+h+h*h))
        positions = readings(tenth/2)
        self.assertEqual(positions[0]-positions[2], Fraction('0.000375'))
        self.assertEqual([round(positions[i]*100) for i in (0, 2)], [2550, 2550])
        for lang in LANGS:
            text = page(lang, 'faq')
            _, square, rest = solutions(solutions(text)[2])
            self.assertIn('(24.01 − 25) ÷ (−0.1)', square)
            self.assertIn('10h', square)
            request, corner, rest = solutions(rest)
            self.assertIn('id="same-three-readings"', request)
            self.assertNotIn('0.099', request)
            self.assertIn('0.099 ÷ 0.01', corner)
            self.assertIn('0.101 ÷ 0.01', corner)
            request, smooth, later = solutions(rest)
            self.assertNotIn('9.99', request)
            self.assertNotIn('0.000375', request)
            for term in ('9.99', '0.000375', '25.502125', '25.50 ', '#speed-card'):
                self.assertIn(term, smooth)
            task, choice, _ = solutions(later)
            self.assertNotIn('5.071', task)
            square, _, alternate = readings(Fraction('0.071'))
            self.assertEqual((square, alternate), (Fraction('25.715041'), Fraction('25.714688911')))
            self.assertEqual([round(100*s) for s in (square, alternate)], [2572, 2571])
            bias = Fraction('0.0001')
            self.assertEqual([round(100*(s-bias)) for s in (square, alternate)], [2571, 2571])
            for term in ('5.071', '25.715041', '25.714688911', '25.72', '25.71', '25.714941'):
                self.assertIn(term, choice)
            self.assertIn('9.61 ÷ 3.1 = 3.1', text)
            self.assertIn('(9.61 − 9) ÷ 0.1 = 6.1', text)

    def test_a_toss_can_count_in_two_columns(self):
        def matches(outcomes):
            return sum(a == b for a, b in zip((1,) + outcomes, outcomes))

        trials = [t for t in product((0, 1), repeat=4) if sum(t) == 2]
        self.assertEqual(sorted(map(matches, trials)), [0, 1, 1, 2, 2, 3])
        self.assertEqual(matches((0, 1, 0, 1)), 0)
        self.assertEqual(matches((1, 1, 0, 0)), 3)
        self.assertEqual([round(Fraction(n * 1000, 350757)) for n in (175421, 178079)],
                         [500, 508])
        for lang in LANGS:
            _, study, rest = solutions(page(lang, 'glossary'))
            for number in ('175,421', '178,079', '350,757', '50.0%', '50.8%'):
                self.assertIn(number, study)
            self.assertRegex(study, r'每组第一抛|first flip in each run')
            self.assertIn('2310.04153#page=3', study)
            question, answer, rest = solutions(rest)
            self.assertIn('id="four-flips"', question)
            self.assertNotRegex(question, r'正、正、反、反|heads, heads, tails, tails')
            self.assertRegex(answer, r'相差三次|differ by three')
            _, counters, rest = solutions(rest)
            self.assertIn('87.5%', counters)
            question, answer, _ = solutions(rest)
            self.assertNotIn('88.9%', question)
            self.assertIn('8 ÷ 9', answer)
            self.assertIn('88.9%', answer)

    def test_a_map_needs_an_origin_as_well_as_a_turn(self):
        def left(x, y):
            return -y, x

        self.assertEqual(left(0, 1), (-1, 0))
        self.assertEqual(left(0, -1), (1, 0))
        self.assertEqual(left(1, 0), (0, 1))
        for lang in LANGS:
            doc = page(lang, 'mental_models')
            initial, records, _ = solutions(doc)
            self.assertNotRegex(initial, r'周日一口气|fifty on Sunday')
            self.assertRegex(records, r'周日一口气|fifty on Sunday')
            part = doc.split('id="map-handoff"')[1]
            first, hints, rest = solutions(part)
            self.assertRegex(first, r'南门和北门|south or north gate')
            self.assertNotIn('4 × 10 = 40', first)
            self.assertEqual(hints.count('- **'), 6)
            _, worked, later = solutions(rest)
            self.assertRegex(worked, r'朝南走.*指向东|facing south.*points east')
            self.assertIn('5 × 10 = 50', worked)
            self.assertIn('4 × 10 = 40', worked)
            self.assertRegex(later.split('## ')[0], r'一道西门|a west gate')

    def test_fee_guarantee_depends_on_when_the_scale_was_read(self):
        for inside, max_reading in [(False, 98), (True, 99)]:
            for reading in range(95, 103):
                possible = {reading + err + int(not inside) for err in (-1, 0, 1)}
                self.assertEqual(max(possible) <= 100, reading <= max_reading)
                self.assertEqual(min(possible) > 100, reading > max_reading + 2)
                self.assertEqual(min(possible) <= 100 < max(possible),
                                 max_reading < reading <= max_reading + 2)
                if reading == 99 and not inside:
                    self.assertEqual(possible, {99, 100, 101})
        for lang in LANGS:
            doc = page(lang, 'values')
            self.assertRegex(doc, r'读数是 99 克|scale reads 99 g')
            question, answer, tail = solutions(doc.split('id="weigh-again"')[1])
            self.assertNotIn('98', question)
            self.assertRegex(answer, r'100\s*−\s*1\s*−\s*1 = 98')
            self.assertRegex(answer, r'到 99 克|to 99 g')
            self.assertIn('101 − 1 = 100', answer)
            self.assertRegex(answer, r'超过 101 克|exceeds 101 g')
            self.assertRegex(tail, r'两张都写着|two records')

    def test_one_print_cannot_identify_a_complete_rule(self):
        # Circle on the left, then circle on the right. True means keep.
        cards = list(product((False, True), repeat=2))
        functions = [dict(zip(cards, outputs)) for outputs in product((False, True), repeat=4)]
        initial = [f for f in functions if f[True, True] and not f[False, False]]
        self.assertEqual(len(initial), 4)
        for card in cards:
            accepted = [f for f in initial if f[card] == card[0]]
            self.assertEqual(len(accepted), 4 if card[0] == card[1] else 2)
            self.assertTrue(any(len({f[test] for f in accepted}) == 2 for test in cards))
        complete = [f for f in initial if f[True, False] and not f[False, True]]
        self.assertEqual(complete, [{p:p[0] for p in cards}])
        for lang in LANGS:
            intro = page(lang, 'introduction')
            self.assertIn('](#one-card)', intro)
            self.assertIn('](introduction.md#one-card)', page(lang, 'world_logic'))
            passage = intro.split('{#one-card}')[1].split('\n## ')[0]
            prompt, left, rest = solutions(passage)
            _, right, rest = solutions(rest)
            _, verdict, fresh = solutions(rest)
            self.assertNotRegex(prompt, r'只看左|至少有一个圆|only at the left|any card with')
            self.assertRegex(prompt, r'相同图案.*答复一定相同|same shapes.*same answer')
            self.assertRegex(left, r'“收”|“Keep,”')
            self.assertRegex(right, r'“退”|“Return,”')
            self.assertRegex(verdict, r'至少有一个圆就收|Keep any card with a circle')
            self.assertRegex(verdict, r'两个都是圆才收|keep only two circles')
            self.assertRegex(verdict, r'背了四行表|memorised a four-row table')
            self.assertIn('](learning_path.md#craft-desk)', fresh)
            self.assertRegex(fresh, r'还没人试过|untried by anyone else')

    def test_source_with_dashes_is_not_a_yaml_fence(self):
        address = "https://example.org/transcript---8-december"
        for newline in ("\n", "\r\n"):
            body = newline.join(["", "", "# First", "", "---", "", "Last"])
            text = newline.join(["---", "sources:", f'- "{address}"', "---"]) + body
            header, rest = frontmatter_parts(text)
            self.assertEqual(yaml.safe_load(header)["sources"], [address])
            self.assertEqual(rest, body)
            self.assertEqual("---" + header + "---" + rest, text)
        with self.assertRaises(ValueError):
            frontmatter_parts("---\nx: a---b\n# no closing fence\n")

    def check_table(self, lang, text):
        chunks = [x for x in re.split(r'^## ', text, flags=re.M) if '| [01](' in x]
        self.assertEqual(len(chunks), 6)
        seen, prompts, keys = [], set(), set()
        for chunk in chunks:
            table, key, tail = solutions(chunk)
            rows = [line.split('|')[1:-1] for line in table.splitlines() if line.startswith('| [')]
            answers = re.findall(r'^(\d+)\. (.+)$', key, re.M)
            checklist = re.findall(r'^- \[ \] (\d+) (.+)$', tail, re.M)
            domain = rows[0][0].split('(')[1].split('/')[0]
            self.assertEqual(len(rows), 14 if domain == 'math' else 9)
            self.assertEqual(len(answers), len(rows))
            self.assertEqual(len(checklist), len(rows))
            for i, fields in enumerate(rows, 1):
                code, title, level, time, prereq, prompt = map(str.strip, fields)
                path, = (ROOT/'src'/lang/domain).glob(f'{i:02}-*.md')
                slug = domain+'/'+path.name
                meta = yaml.safe_load(frontmatter_parts(path.read_text())[0])
                self.assertEqual(code, f'[{i:02}]({slug})')
                levels = {'foundational':'基础', 'intermediate':'进阶', 'advanced':'深入'}
                expected = levels[meta['difficulty']] if lang == 'zh' else meta['difficulty']
                minutes = str(meta['estimated_read_minutes']) + (' 分钟' if lang == 'zh' else ' min')
                self.assertEqual((title, level, time), (meta['title'], expected, minutes))
                for label, no in re.findall(r'\[([^]]+)\]\([^)]*/(\d+)-', prereq):
                    self.assertEqual(label, f'第 {int(no)} 章' if lang == 'zh' else f'Ch. {int(no)}')
                self.assertEqual(checklist[i-1], (f'{i:02}', title))
                self.assertEqual(re.findall(r'\]\(([^)]+)\)', prereq),
                                 [domain+'/'+p for p in meta['prerequisites']])
                index, answer = answers[i-1]
                self.assertEqual(int(index), i)
                self.assertTrue(prompt and prompt != title)
                self.assertTrue(answer.strip())
                self.assertNotIn(answer, table)
                self.assertNotIn(prompt, prompts)
                self.assertNotIn(answer, keys)
                prompts.add(prompt)
                keys.add(answer)
                seen.append(slug)
        self.assertEqual(len(set(seen)), 59)
        return seen

    def test_metadata_order_and_solutions(self):
        self.assertEqual(*(self.check_table(lang, page(lang,'learning_path')) for lang in LANGS))

    def test_readers_get_topic_names_instead_of_source_filenames(self):
        for lang in LANGS:
            for path in (ROOT/'src'/lang).rglob('*.md'):
                with self.subTest(path=path):
                    self.assertNotRegex(path.read_text(), r'\[[^\]\n]+\.md\]\(')

    def test_broken_progress(self):
        text = page('en', 'learning_path')
        for broken in (text.replace('<details>', '<details open>', 1),
                       text.replace('2. Both totals', '1. Both totals', 1),
                       text.replace('- [ ] 01 Probability', '- [ ] 02 Probability', 1)):
            with self.assertRaises((AssertionError, ValueError)):
                self.check_table('en', broken)

    def test_two_beginner_labels_per_version(self):
        # Each cell has its difficulty and whether the student finished.
        versions = [[('easy', True)]*8 + [('easy', False), ('hard', False)],
                    [('easy', True)] + [('hard', True)]*3 + [('hard', False)]*6]
        for split, expected in [(False, {-1, 0, 1}), (True, {0, 1})]:
            pair_choices = [[sum(int(y) for _, y in pair) for pair in combinations(v, 2)
                             if not split or pair[0][0] != pair[1][0]] for v in versions]
            self.assertEqual([len(c) for c in pair_choices], [9, 9] if split else [45, 45])
            if split:
                self.assertEqual([set(x) for x in pair_choices], [{0, 1}, {1, 2}])
            order = {(new > old) - (new < old) for old, new in product(*pair_choices)}
            self.assertEqual(order, expected)

        for lang in LANGS:
            rest = page(lang, 'learning_path').split('id="beginner-table"')[1]
            first_roster, examples, rest = solutions(rest)
            self.assertRegex(first_roster, r'二十个格子|twenty boxes')
            self.assertRegex(examples, r'三份名单|three rosters')
            overlap, bounds, rest = solutions(rest)
            self.assertNotIn('最多一人', overlap)
            self.assertRegex(bounds, r'旧版领先的情形被排除了|old version cannot lead')

    def test_card_game_reverses_both_rates_with_the_fewest_cards(self):
        # Independently try every positive allocation and all possible finish counts.
        def allocations(n, levels):
            for cuts in combinations(range(1, n), levels - 1):
                sizes = tuple(b - a for a, b in zip((0, *cuts), (*cuts, n)))
                for done in product(*(range(size + 1) for size in sizes)):
                    yield sizes, done, sum(done)

        for levels, minimum in [(2, 5), (3, 7)]:
            for n in range(levels, minimum + 1):
                data = list(allocations(n, levels))
                wins = [(a, u, b, v) for a, u, old in data for b, v, new in data
                        if new < old and all(
                            v[j] * a[j] > u[j] * b[j] for j in range(levels))]
                if n < minimum:
                    self.assertEqual(wins, [])
                else:
                    self.assertTrue(wins)
                    self.assertTrue(all(a != b for a, u, b, v in wins))
                    large = n - levels + 1
                    ones = (1,) * (levels - 1)
                    self.assertIn(((large, *ones), (large - 1, *(0,) * (levels - 1)),
                                   (*ones, large), (*ones, 1)), wins)

        for lang in LANGS:
            self.assertIn('learning_path.md#small-deck', page(lang, 'world_logic'))
            text = page(lang, 'learning_path').split('{#small-deck}')[1].split('id="queue-board"')[0]
            prompt, hint, rest = solutions(text)
            _, first, rest = solutions(rest)
            second, extra, _ = solutions(rest)
            self.assertRegex(prompt, '每人只拼一次|one attempt each')
            self.assertRegex(prompt, '背面把这两项照抄|Copy both items to the back')
            self.assertNotRegex(prompt + hint, '3/4|3/5|十张|ten cards')
            self.assertIn('| 3/4 | 0/1 | 3/5 |', first)
            self.assertIn('| 1/1 | 1/4 | 2/5 |', first)
            self.assertNotRegex(second, '4/7|3/7|十四|fourteen')
            self.assertRegex(extra, r'4/5.*0/1.*0/1.*1/1.*1/1.*1/5')
            self.assertRegex(extra, '不可能反过来|cannot go the other way')

    def test_delay_needs_two_rows_to_determine_the_next_move(self):
        # State immediately before the bell. A skip still refreshes the display.
        def simulate(total, left, lagged=True, skip=False):
            shown, moved = left, False
            for _ in range(2*total+12):
                yield left, shown
                gap = 2*shown - total
                move = (gap < 0) - (gap > 0)
                if skip and (moved or abs(gap) < 2):
                    move = 0
                moved = move != 0
                shown, left = (left if lagged else left+move), left+move
                self.assertTrue(0 <= left <= total)

        live = list(simulate(12, 8, lagged=False))
        lag = list(simulate(12, 8))
        self.assertEqual([x for x, _ in lag[:3]], [x for x, _ in live[:3]])
        self.assertNotEqual(live[1][1], lag[1][1])
        self.assertNotEqual(live[3][0], lag[3][0])
        self.assertEqual(lag[2:-6], lag[8:])
        self.assertNotEqual(lag[3][0], lag[6][0])
        self.assertEqual(lag[2][0], lag[5][0])
        for n in range(1, 51):
            for initial in range(n+1):
                trace = list(simulate(n, initial, skip=True))
                settled = trace[n:]
                self.assertEqual(len(set(settled)), 1)
                self.assertEqual(abs(2*settled[0][0]-n), n % 2)
        for lang in LANGS:
            doc = page(lang, 'learning_path').split('id="queue-board"')[1]
            prompt, key, rest = solutions(doc)
            self.assertNotIn('|', prompt)
            table = [list(map(int, re.findall(r'\d+', line)))
                     for line in key.splitlines() if line.startswith('|') and '---' not in line]
            self.assertEqual(table[0], list(range(1, 10)))
            self.assertEqual(list(zip(*table[1:], strict=True)), lag[:9])
            design, card, _ = solutions(rest)
            self.assertRegex(design, r'十一人|eleven people')
            self.assertNotRegex(design, r'下一声先不挪|skip the next bell')
            self.assertIn('12', card)
            self.assertIn('mental_models.md#map-handoff', card)
            self.assertRegex(card, r'第五声就到六比六|Bell five brings the counts to six and six')

    def test_inspection_cannot_make_checking_strictly_better_for_both(self):
        # Only the effect of checking one's own page matters. The other
        # author's contribution adds the same score to both alternatives.
        for tickets in range(1, 21):
            for mine in range(tickets + 1):
                p = Fraction(mine, tickets)
                checking = 2 - 3
                skips = -2 * p, -2 * (1 - p)
                self.assertEqual(sum(skips), 2 * checking)
                self.assertFalse(all(checking > v for v in skips))
                if p == Fraction(2, 3):
                    self.assertEqual(skips, (Fraction(-4, 3), Fraction(-2, 3)))
        for lang in LANGS:
            trial = page(lang, 'learning_path').split('id="proofreading-draw"')[1]
            trial = trial.replace('<details class="solution">', '<details>')
            _, _, extra = solutions(trial)
            task, key, _ = solutions(extra)
            self.assertNotIn('−4/3', task)
            self.assertRegex(task, r'三张签|three slips')
            self.assertIn('−4/3', key)
            self.assertIn('−2/3', key)

    def test_woodland_loan_chain(self):
        def options(end_d, inspection):
            end = [15, 25, 35, end_d, 55]
            start = range(0, 50, 10)
            return {lens for lens in product((5,10), repeat=5)
                    if lens[-1] == 5 and all(
                        lens[i] != lens[j] or end[i] + inspection <= start[j]
                        for i, j in combinations(range(5), 2))}
        self.assertEqual(options(45, 0), {(5,10,5,10,5)})
        self.assertEqual(options(40, 0), {(5,10,5,10,5), (10,5,10,5,5)})
        self.assertEqual(options(40, 1), {(5,10,5,10,5)})
        for check in range(10):
            for duration in range(1, 16):
                expected = set()
                if check <= 5:
                    expected.add((5,10,5,10,5))
                    if duration + check <= 10:
                        expected.add((10,5,10,5,5))
                self.assertEqual(options(30 + duration, check), expected)
        for lang in LANGS:
            doc = page(lang, 'learning_path').split('id="field-record"')[1]
            doc = doc.replace('<details class="solution">', '<details>')
            for _ in range(3):
                _, _, doc = solutions(doc)
            task, key, doc = solutions(doc)
            self.assertEqual(list(map(int, re.findall(r'\d+', task))), [0, 10, 20, 30, 40])
            self.assertRegex(key, r'甲拿五倍镜|A the 5×')
            change, check, later = solutions(doc)
            limit, note, _ = solutions(later)
            self.assertNotRegex(limit, r'(?<!十)五分钟|five minutes|第二十一分钟|minute 21')
            self.assertRegex(note, r'(?<!十)五分钟|five minutes')
            self.assertRegex(note, r'第二十一分钟|minute 21')
            self.assertNotRegex(change, r'第四十一分钟|minute 41')
            self.assertRegex(check, r'第四十一分钟|minute 41')

    def test_woodland_station(self):
        # At a handoff the end instant belongs to the next request.
        def possible(jobs, capacity):
            return any(all(colors[i] != colors[j] or max(s, a) >= min(t, b)
                           for i,(s,t) in enumerate(jobs)
                           for j,(a,b) in enumerate(jobs[:i]))
                       for colors in product(range(capacity), repeat=len(jobs)))

        for lang in LANGS:
            doc = page(lang, 'learning_path').split('id="field-desk"')[1]
            brief, trial = doc.split('<details class="extension" id="field-record">')
            self.assertNotIn('9:00', brief)
            self.assertNotRegex(brief, r'同时占用|simultaneous loans')
            self.assertIn('learning_path.md#field-desk', page(lang, 'world_logic'))
            keys = trial.split('<details class="solution">')
            self.assertEqual(len(keys), 8)
            self.assertRegex(keys[1], r'没借成|failed request')
            self.assertRegex(keys[2], r'两把就够|Two suffice')
            self.assertRegex(keys[3], r'反证法|contradiction')
            proof, task = keys[3].split('</details>')
            self.assertNotRegex(proof, r'倍数|东门|different powers|east gate')
            self.assertRegex(task, r'一模一样|identical lenses')
            self.assertRegex(keys[4], r'东门.*西门|east gate.*west')
            self.assertRegex(keys[4], r'十倍镜|10×')
            self.assertRegex(keys[5], r'第四十一分钟|minute 41')
            self.assertRegex(keys[7], r'一次照做|Following the note once')
            slots = [tuple(map(int,re.findall(r'9:(\d\d)', row)))
                     for row in trial.splitlines() if row.startswith('|') and '9:' in row]
            self.assertEqual(slots, [(0,20), (10,30), (20,40)])
            for minutes, need in [(0,2), (10,3)]:
                jobs = [(s, t+minutes) for s,t in slots]
                self.assertTrue(possible(jobs,need))
                self.assertFalse(possible(jobs,need-1))

        # Compare the peak rule to independent exhaustive assignment on short lists.
        for jobs in product(combinations(range(4), 2), repeat=4):
            peak = max(sum(s <= u < t for s,t in jobs) for u in range(4))
            self.assertTrue(possible(jobs, peak))
            self.assertFalse(possible(jobs, peak-1))

    def test_kernel_comparisons(self):
        old = [(8,9), (0,1)]
        new = [(1,1), (3,9)]
        def rate(rows):
            return Fraction(sum(k for k,n in rows), sum(n for k,n in rows))
        self.assertGreater(rate(old), rate(new))
        # Give each difficulty half the weight, whatever the observed mix.
        balanced = [sum(Fraction(*row) for row in rows) / 2 for rows in [old, new]]
        self.assertEqual(balanced, [Fraction(4, 9), Fraction(2, 3)])
        self.assertLess(*balanced)
        for left, right in zip(old, new):
            self.assertLess(Fraction(*left), Fraction(*right))
        for lang in LANGS:
            text = page(lang, 'world_logic')
            self.assertEqual(text.count('<details'), 4)
            self.assertIn('](learning_path.md#beginner-table)', text)
            self.assertIn('](learning_path.md#queue-board)', text)
            question, comparisons, trial = solutions(text)
            self.assertRegex(question, r'12 (?:人变成了|people to) 8\b')
            self.assertNotIn('12 + 6', question)
            self.assertIn('12 + 6 − 10 = 8', comparisons)
            self.assertEqual(len(re.findall(r'(?m)^[1-5]\. \*\*', comparisons)), 5)
            self.assertIn('](learning_path.md#lunch-shift)', trial)
            prompt, first, rest = solutions(trial)
            for rows in old, new:
                self.assertIn(f'{sum(k for k, _ in rows)}/10', first)
            for result in balanced:
                self.assertNotIn(str(result), prompt)
                self.assertIn(str(result), first)
            self.assertIn('不足以判定原因' if lang == 'zh' else 'settles the cause', first)
            for k,n in old+new:
                self.assertIn(f'{k}/{n}', first)
            prompt, key, rest = solutions(rest)
            self.assertIn('新手' if lang=='zh' else 'beginners', key)
            self.assertIn('转了半圈' if lang == 'zh' else 'halfway around', prompt)
            self.assertIn('四种组合' if lang == 'zh' else 'four combinations', key)
            self.assertIn('没试用' if lang == 'zh' else 'user trials as pending', key)
            prompt, answer, _ = solutions(rest)
            self.assertNotIn('121', prompt)
            for result in (100+2*10, 110+11):
                self.assertIn(str(result), answer)

    def test_lunch_shift_uses_incomplete_observations_without_filling_in_zero(self):
        done = [1, 2, 3, 6]
        pending = 12 - len(done)
        self.assertEqual(sum(done) / len(done), 3)
        def average(t):
            return Fraction(sum(done) + pending*t, len(done) + pending)
        self.assertGreater(average(10), 7)
        self.assertLess(average(8), 7)
        self.assertEqual([average(t) for t in (9, 12, 15)], [7, 9, 11])
        for lang in LANGS:
            guide = page(lang, 'learning_path')
            route, = (line for line in guide.splitlines() if 'id="lunch-shift"' in line)
            self.assertIn('](math/02-statistics-judgment.md#lunch-log)', route)
            self.assertIn('](independent_capability.md#', route)
            text = page(lang, 'math/02-statistics-judgment').split('{#lunch-log}')[1]
            problem, answer, more = solutions(text)
            self.assertIn('(1 + 2 + 3 + 6) ÷ 4 = 3', problem)
            self.assertRegex(problem, '还有|还在等|still waiting')
            self.assertRegex(problem, '成批|in batches')
            for step in ('12 + 80 = 92', '12 × 7 = 84', '108 ÷ 12 = 9', '132 ÷ 12 = 11'):
                self.assertNotIn(step, problem)
                self.assertIn(step, answer)
            changed, counterexample, handoff = solutions(more)
            self.assertRegex(changed, '第八分钟|minute eight')
            self.assertNotIn('12 + 8 × 9', changed)
            self.assertIn('12 + 8 × 9 = 84', counterexample)
            self.assertRegex(handoff.split('## ')[0], '待试|test as pending')

    def test_independent_checks_have_inputs_before_disclosure(self):
        first = set(range(1,181))
        low = set(range(1,171))
        high = set(range(131,301))
        self.assertEqual(len(low),len(high))
        self.assertEqual([len(first | group) for group in (low,high)], [180,300])
        self.assertEqual(len(first & high), 50)
        for lang in LANGS:
            text = page(lang,'independent_capability')
            prompt, suggestion, rest = solutions(text)
            self.assertNotIn('350', prompt)
            self.assertRegex(suggestion, r'350.*\b35\b')
            self.assertNotIn('131', suggestion)
            _, first_key, rest = solutions(rest)
            self.assertRegex(first_key, r'35\s*×\s*10')
            for k in (180,170,300):
                self.assertIn(str(k), prompt)
            self.assertNotIn('131', prompt)
            for k in (min(high), max(high), len(first & high)):
                self.assertRegex(first_key, rf'(?<![0-9]){k}(?![0-9])')
            prompt, key, rest = solutions(rest)
            self.assertNotIn('1+3+1', prompt.replace(' ',''))
            self.assertIn('1+3+1=5', key.replace(' ','').translate(str.maketrans('＋＝','+=')))
            self.assertIn('faq.md#talk-log', key)
            talk = page(lang, 'faq').split('{#talk-log}')[1].split('\n## ')[0]
            instruction, lists, bounds, fourth = talk.split('<details class="solution">', 3)
            self.assertNotRegex(instruction, '甲乙|AB,|5 −|5−')
            self.assertRegex(instruction, '是.*否|yes-or-no')
            self.assertRegex(lists, '甲乙、丙丁、乙|AB, CD, B')
            worked, challenge = bounds.split('</details>')
            self.assertIn('craft/06-quality-and-taste.md#repeat-rows', worked)
            self.assertRegex(challenge, '第四场|fourth talk')
            self.assertNotRegex(challenge, '3、4、5|3, 4 or 5')
            answer, end = fourth.split('</details>')
            self.assertEqual(end.strip(), '')
            self.assertIn('society/07-information-media-and-networks.md#', answer)
            self.assertRegex(answer, '三场或四场|at least three talks')
            prompt, key, rest = solutions(rest)
            self.assertIn('60', prompt)
            for k in (50,70):
                self.assertNotRegex(prompt, rf'(?<![0-9]){k}(?![0-9])')
                self.assertIn(str(k), key)
            _, key, _ = solutions(rest.split('\n## ',1)[1])
            self.assertIn('座位数' if lang == 'zh' else 'seating capacity', key)
            self.assertIn('另一份模型回答' if lang=='zh' else 'another model', text)

    def test_reader_can_predict_before_new_record_and_retry_before_key(self):
        def length(width, overlaps):
            return width + sum(width - loss for loss in overlaps)
        self.assertEqual([length(10, joints) for joints in [(1,), (1,0), (1,1),
                         (1,0,1), (1,1,1), (1,1,0)]], [19,29,28,38,37,38])
        self.assertEqual([length(8, (1,)*(n-1))-1 for n in (5,6)], [35,42])
        for lang in LANGS:
            self.assertIn('](independent_capability.md#paper-trial)', page(lang,'world_logic'))
            episode = page(lang,'independent_capability').split('{#paper-trial}')[1].split('\n## ')[0]
            prompt, predictions, rest = solutions(episode)
            self.assertNotRegex(prompt, r'28|29|38|AI')
            for n in (19,37):
                self.assertIn(str(n),prompt)
            for n in (28,29,37,38):
                self.assertIn(str(n),predictions)
            _, record, rest = solutions(rest)
            self.assertIn('28',record)
            self.assertNotIn('38',record)
            outside, retry, rest = solutions(rest)
            self.assertNotIn('42', outside)
            _, answer, _ = solutions(rest)
            self.assertIn('42',retry)
            self.assertNotIn('35',retry)
            for step in ('40 − 3 = 37','40 − 4 = 36','36 − 1 = 35','42 ÷ 7 = 6'):
                self.assertIn(step,answer)

    def test_project_clues_and_independent_retries(self):
        for lang in LANGS:
            briefs = project_briefs(page(lang,'independent_capability'))
            self.assertEqual(len(briefs),6)
            answers = []
            for index, brief in enumerate(briefs):
                question, key, tail = solutions(brief)
                if not answers:
                    _, delayed, tail = solutions(tail)
                    self.assertNotRegex(question + key, r'8h|8 ?[＋+] ?h')
                    self.assertIn('8h', delayed)
                    self.assertRegex(delayed, r'8 ?[＋+] ?h')
                    self.assertIn('5.9', key)
                    self.assertRegex(key, r'绝对值|absolute value')
                self.assertEqual(len(re.findall(r'(?m)^\*\*',question)), 10 if index == 5 else 9)
                self.assertNotIn('<details>',tail)
                answers.append(key.replace(' ','').translate(str.maketrans('÷−＝','/-=')))
            h = Fraction(1,10)
            speed = ((3+h)**2 - 3**2)/h
            self.assertIn(str(float(speed)), answers[0])
            self.assertIn('冠军' if lang=='zh' else 'champion',answers[1])
            self.assertIn('15-5=10', answers[3])
            self.assertIn('40',answers[4])
            self.assertIn('赠书' if lang=='zh' else 'donation',answers[5])
            for observations, duration in [(12,20), (6,20), (6,10)]:
                self.assertIn(f'{observations}/{duration}={observations/duration}',answers[2])

    def test_calculus_and_intervals(self):
        for lang in LANGS:
            text = page(lang, 'learning_path')
            t, h = 4, Fraction(1,10)
            forward, backward = ((t+h)**2-t*t)/h, (t*t-(t-h)**2)/h
            self.assertEqual((forward+backward)/2, 2*t)
            self.assertEqual(forward-2*t, h)
            self.assertEqual(2*t-backward, h)
            _, key, _ = solutions(text)
            for result in ((t+h)**2, (t-h)**2, forward, backward):
                self.assertIn(str(float(result)), key)
            # Same endpoints, different middle value on a piecewise linear graph.
            totals = [3 + Fraction(1+mid,2) + Fraction(mid+5,2) for mid in (3, 2)]
            self.assertEqual(totals, [9, 8])
            line = next(s for s in key.splitlines() if s.startswith('13. '))
            for total in totals:
                self.assertIn(str(total)+(' 升' if lang == 'zh' else ' L'), line)
            self.assertIn('2×(5−1)÷2＝4' if lang=='zh' else '2 × (5−1) ÷ 2 = 4', text)
            self.assertIn('九个间隔' if lang=='zh' else 'nine gaps', text)


class RestoredPractice(unittest.TestCase):
    def test_math_references_show_the_reason_for_a_decision(self):
        for lang in LANGS:
            def answer(number):
                chapter, = (ROOT/'src'/lang/'math').glob(f'{number:02d}-*.md')
                return solutions(chapter.read_text().rsplit('\n## ', 1)[1])[1]

            second = answer(1).split('- 第 2 题' if lang == 'zh' else '- Question 2')[1]
            self.assertIn('大数定律' if lang == 'zh' else 'law of large numbers', second)
            self.assertEqual(second.count('1/6'), 2)
            ratio = Fraction(8,2)
            self.assertIn(f'$8÷2={ratio}$', answer(5))
            self.assertIn(f'$1.5×{ratio}={Fraction("1.5") * ratio}$', answer(5))
            third = answer(14).split('\n3. ')[1].split('\n\n')[0]
            lunch, later = [tuple(map(int, re.split(r'、|, ', s))) for s in
                            re.findall(r'\d+(?:(?:、|, )\d+){2}', third)]
            self.assertGreater(median(lunch), median(later))
            self.assertIn(f'{median(lunch)} 和 {median(later)}' if lang == 'zh' else
                          f'{median(lunch)} and {median(later)}', third)

    def test_math_reinvention_prompts_keys_and_old_qualifications(self):
        # One numbered list can contain five questions in a single source block.
        with (ROOT/'review/rewritten.tsv').open() as stream:
            revisions = {r['original']: r for r in csv.DictReader(stream, delimiter='\t')}
        for lang in LANGS:
            heading, variant, check = (
                ('自己重新发明', '换个条件', '核对与再试') if lang == 'zh'
                else ('Reinvent It Yourself', 'Try a new case', 'Check and retry'))
            total = cases = same = revised = 0
            changes = []
            source = ROOT/'old/m1/src'/lang/'math'
            for chapter, size in enumerate([2]*3 + [5]*8 + [3]*3, 1):
                path, = source.glob(f'{chapter:02d}-*.md')
                old = path.read_text()
                new = page(lang, 'math/'+path.stem)
                key = '## '+heading+'\n'
                expected = [str(i+1) for i in range(size)]
                questions = []
                for text in (old, new):
                    task, answers, _ = solutions(text.split(key)[1])
                    self.assertEqual(re.findall(r'^(\d+)\. ', task, re.M), expected, path)
                    numbers = re.findall(r'^(?:- (?:第 |Question ))?(\d+)(?:\. | 题：|: )',
                                         answers, re.M)
                    self.assertEqual(numbers, expected, path)
                    self.assertEqual(task.count('**'+variant+'**'), int(chapter != 12))
                    self.assertEqual(answers.count('**'+check+'**'), int(chapter != 12))
                    self.assertNotIn('**'+check+'**', task)
                    questions.append(re.findall(r'^\d+\. .*(?:\n   .*)*', task, re.M))
                changes.extend((chapter, i) for i, (before, after) in enumerate(
                    zip(*questions, strict=True), 1) if before != after)
                total += size
                cases += int(chapter != 12)
                first = old[:old.index(key)].count('\n') + 1
                current = new.split(key)[1].split('</details>', 1)[0]
                for line, paragraph in blocks(old.partition(key)[2].split('</details>', 1)[0]):
                    if paragraph.startswith('<details>'):
                        continue
                    marker = f'{lang}/math/{path.name}:L{first+line}'
                    if paragraph in current:
                        if marker in revisions:
                            # An extra instruction shares the paragraph with the
                            # unchanged tank question. Keep counting it as unchanged.
                            row = revisions[marker]
                            self.assertEqual((chapter, row['round'], row['scope']), (13, 'review', 'M13.R1'))
                            instruction = ('先独立作答，圈出最拿不准的一步，写出你乘时长用的是哪个速率。' if lang == 'zh' else
                                           ' Work alone, mark the step you feel least sure about, and write which rate you multiplied by the time.')
                            self.assertIn(paragraph + instruction, task)
                        same += 1
                    else:
                        self.assertIn(marker, revisions)
                        self.assertEqual(revisions[marker]['scope'], f'M{chapter:02}.R1')
                        revised += 1
            self.assertEqual(changes, [(1,1), (2,1), (3,1), (5,1), (8,5),
                                       (9,4), (10,5), (11,5), (12,3), (13,2)])
            self.assertEqual((total, cases, same, revised),
                             (55, 13, 34, 41) if lang == 'zh' else (55, 13, 35, 40))

    def test_each_old_nonmath_check_has_one_card_and_a_closed_key(self):
        import json
        routes = json.loads((ROOT/'legacy.json').read_text())
        for lang in LANGS:
            heading = '知识检查' if lang == 'zh' else 'Knowledge check'
            anchor = '知识检查' if lang == 'zh' else 'knowledge-check'
            case, retry = (('换个条件', '核对与再试') if lang == 'zh'
                           else ('Try a new case', 'Check and retry'))
            source = ROOT/'old/m1/src'/lang
            text = page(lang, 'learning_path')
            parts = re.split(r'<details class="practice" id="([^"]+)">', text)
            cards = dict(zip(parts[1::2], parts[2::2], strict=True))
            self.assertEqual(len(parts), 81)
            self.assertEqual(len(cards), 40)
            total = 0
            for path in sorted(source.glob('*/[0-9][0-9]-*.md')):
                if path.parent.name == 'math':
                    continue
                old = path.read_text().split('## '+heading+'\n')[1].split('<details>')[0]
                count = len(re.findall(r'^\d+\. ', old, re.M))
                if path.name.startswith('08-') and path.parent.name == 'society':
                    count = 1  # The review used one unnumbered question.
                self.assertGreater(count, 0)
                ref = path.relative_to(source.parent).with_suffix('.html').as_posix()
                name = 'practice-'+path.parent.name[0]+path.name[1]
                self.assertEqual(routes[ref]['routes'][anchor], lang+'/learning_path.html#'+name)
                block = cards.pop(name).split('</details>\n\n</details>', 1)
                self.assertEqual(len(block), 2, name)
                q, a = block[0].split('<details class="solution">')
                for section, label in [(q,case), (a,retry)]:
                    self.assertRegex(section, r'^<summary>[^<]+</summary>')
                    self.assertEqual(section.count('**'+label+'**'), 1, name)
                    self.assertEqual(re.findall(r'^(\d+)\. .+', section, re.M),
                                     [str(i+1) for i in range(count)], name)
                self.assertNotIn('**'+retry+'**', q)
                self.assertNotIn('<details', q)
                self.assertNotIn('<details', a)
                link, = re.findall(r'\]\(([^)]+\.md)\)', a)
                self.assertTrue((ROOT/'src'/lang/link).is_file())
                total += count
            self.assertFalse(cards)
            self.assertEqual(total, 129)

    def test_nonmath_check_rewrites_point_to_the_right_part_of_each_card(self):
        # The four slots are the questions, changed case, key and retry advice.
        # A match anywhere else in the book would miss swapped answers.
        with (ROOT/'review/rewritten.tsv').open() as stream:
            revisions = {r['original']: r for r in csv.DictReader(stream, delimiter='\t')}
        for lang in LANGS:
            source = ROOT/'old/m1/src'/lang
            label = '## '+('知识检查' if lang == 'zh' else 'Knowledge check')
            now = dict(enumerate(re.split(r'\n\s*\n', page(lang, 'learning_path').strip()), 1))
            starts = {m[1]: n for n, text in now.items()
                      if (m := re.match(r'<details class="practice" id="practice-([^"]+)">', text))}
            same = elsewhere = revised = unchanged_questions = 0
            for path in sorted(source.glob('*/[0-9][0-9]-*.md')):
                if path.parent.name == 'math':
                    continue
                card = path.parent.name[0]+path.name[1]
                before, _, check = path.read_text().partition(label+'\n')
                first = before.count('\n')+1
                old = [(first+n, p) for n, p in blocks(check.split('</details>', 1)[0])
                       if not p.startswith('<details>')][-4:]
                for (line, text), delta in zip(old, (1, 2, 4, 5), strict=True):
                    marker = f'{path.relative_to(source.parent).as_posix()}:L{line}'
                    slot = starts[card]+delta
                    if delta == 1:
                        # Society's review originally posed a single unnumbered question.
                        previous = [text] if card == 's8' else text.splitlines()
                        current = now[slot].splitlines()
                        unchanged_questions += sum(x == y for x, y in zip(previous, current, strict=True))
                        if card == 'n6':
                            self.assertNotEqual(previous[0], current[0])
                            self.assertRegex(current[0], '越过支点正上方|directly above the pivot')
                        if card == 's2':
                            self.assertIn('单利' if lang == 'zh' else 'simple interest', current[4])
                    if text == now[slot]:
                        self.assertNotIn(marker, revisions)
                        same += 1
                    elif card == 's7' and delta == 5:
                        # The old answer survives in the chapter. The card adds exposure.
                        chapter, = (ROOT/'src'/lang/'society').glob('05-*.md')
                        self.assertIn(text, chapter.read_text())
                        self.assertIn('每百次借用' if lang == 'zh' else 'per hundred loans', now[slot])
                        elsewhere += 1
                    else:
                        row = revisions[marker]
                        self.assertEqual((row['scope'], row['blocks'], row['round']),
                                         ('learning_path.'+card, str(slot), 'practice'), marker)
                        self.assertTrue(row['reason'].strip(), marker)
                        revised += 1
            # Fourteen changed-case prompts per language replaced the shared
            # closing sentence with a discipline-specific action (2026-12-31).
            self.assertEqual((same, elsewhere, revised), (51, 1, 108))
            self.assertEqual(unchanged_questions, 91 if lang == 'zh' else 90)

    def test_transfer_questions_precede_separate_answers(self):
        for lang in LANGS:
            text = page(lang, 'learning_path')
            for group in ('nature-five', 'nature-combine'):
                task, after = text.split(f'<details class="extension" data-question id="{group}">')[1].split(
                    '<details class="solution">', 1)
                key, tail = after.split('</details>', 1)
                self.assertTrue(tail.lstrip().startswith('</details>'))
                for part in (task, key):
                    self.assertEqual(re.findall(r'^(\d+)\. ', part, re.M), list('12345'))
                if group == 'nature-five':
                    for v in ['296', '217', '64', '5.2']:
                        self.assertIn(v, task)
                    self.assertIn('1969-2786545.pdf#page=8', key)
                    for count in [217, 296]:
                        rate = f'{64/count:.0%}'
                        self.assertNotIn(rate, task)
                        self.assertIn(rate, key)
                    self.assertIn('217', key)
                    self.assertIn('64 ÷ 296', key)
                    self.assertIn('中间人' if lang == 'zh' else 'intermediary', key)
                else:
                    for rate in (3, Fraction(6, 5)):
                        removed = 1 - 1/Fraction(rate)
                        self.assertEqual(rate*(1-removed), 1)
                        self.assertIn(str(removed), key)
                        self.assertNotIn(str(removed), task)
                    self.assertIn('0.8', key)

    def test_missed_work_and_errors_use_opportunity_counts(self):
        for lang in LANGS:
            text = page(lang, 'learning_path')
            def parts(ident):
                task, answer = text.split('id="practice-'+ident+'"')[1].split(
                    '<details class="solution">', 1)
                return task, answer.split('</details>')[0]
            task, answer = parts('l2')
            for rate in ('2/4', '0/6'):
                self.assertIn(rate, answer)
                self.assertNotIn(rate, task)
            self.assertNotIn('忘交' if lang=='zh' else 'forgot to submit', task)
            _, answer = parts('c1')
            self.assertLess(1, 6)
            self.assertGreater(Fraction(1, 1), Fraction(6, 12))
            self.assertIn('1 处漏 1 处' if lang=='zh' else '1 of 1', answer)
            self.assertIn('12 处漏 6 处' if lang=='zh' else '6 of 12', answer)
            _, answer = parts('l7')
            self.assertIn('只看晚饭就不够' if lang=='zh' else 'dinner alone cannot test it', answer)

    def test_recomputed_examples_in_both_languages(self):
        for lang in LANGS:
            text = page(lang, 'learning_path')
            def answer(name):
                return text.split('id="practice-'+name+'"')[1].split(
                    '<details class="solution">')[1].split('</details>')[0]
            self.assertIn('20 − 10 = 10', answer('l4'))
            for flow in (Fraction(3,2), Fraction(3,4)):
                net = float(2-flow)
                for t in (10,20):
                    self.assertIn(f'10 + {net} × {t} = {10 + net*t:g}', answer('n1'))
            self.assertIn('1 − 1/4 = 75%', answer('n7'))
            self.assertIn('1.5 × 0.5 = 0.75', answer('n7'))
            self.assertIn('25%', answer('s3'))
            self.assertIn('1,100', answer('s2'))
