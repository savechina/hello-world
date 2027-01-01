"""Recalculate worked decisions separately from the questions used for assessment."""
import json
from fractions import Fraction
from itertools import product
import unittest

from check_teaching import ROOT, claim_issues


def pair(n):
    for lang in ('zh', 'en'):
        path, = (ROOT/'src'/lang/'philosophy').glob(f'{n:02}-*.md')
        yield path.read_text()


class PhilosophyContext(unittest.TestCase):
    def test_compare_printed_cells_with_prose_before_choosing_a_headline(self):
        # Exact half-open intervals, independent of the Lean integer formula.
        def recover(p, total):
            candidates = [n for n in range(total+1)
                          if -1 <= 2 * (Fraction(100*n, total) - p) < 1]
            self.assertEqual(len(candidates), 1)
            return candidates[0]

        for lang, chapter in zip(('zh', 'en'), pair(2)):
            self.assertIn('](frontier.md#count-again)', chapter)
            text = (ROOT/'src'/lang/'philosophy/frontier.md').read_text()
            prompt, key, retry = text.split('id="count-again">', 1)[1].split('<details>', 2)
            retry = retry.split('</details>', 1)[0]
            rows = [[int(p.strip(' %')) for p in line.strip('|').split('|')[1:]]
                    for line in prompt.splitlines() if line.startswith('| ') and '%' in line]
            self.assertEqual(rows, [[58,92,33,42], [100,58,83,58],
                                    [8,67,8,25], [42,83,50,58]])
            self.assertNotIn('63 ÷ 96', prompt)
            self.assertIn('228', prompt)
            self.assertIn('36', prompt)
            self.assertIn('192', prompt)
            sums = [sum(recover(p, 12) for p in row) for row in rows]
            self.assertEqual(sums, [27,36,13,28])
            table = [sum(sums[:2]), sum(sums[2:])]
            prose = [recover(p, 96) for p in (65, 44)]
            self.assertEqual(table, [recover(p, 96) for p in (66, 43)])
            self.assertNotEqual(table, prose)
            self.assertEqual(sum(table), sum(prose))
            self.assertEqual(prose, [62,42])
            self.assertTrue(53.5 <= 100*sum(table)/192 < 54.5)
            for n in table:
                self.assertIn(f'{n} ÷ 96', key)
            for n in prose:
                self.assertNotIn(f'{n} ÷ 96', key)
                self.assertIn(f'{n} ÷ 96', retry)

    def test_news_can_come_too_late_even_when_author_counts_are_known(self):
        for lang in ('zh', 'en'):
            text = (ROOT/'src'/lang/'philosophy/frontier.md').read_text()
            attempt, key = text.split('id="first-news"></a>')[1].split('<details>', 1)
            answer = key.split('</details>', 1)[0]
            self.assertRegex(attempt, '8 日.*10 日.*12 日' if lang == 'zh' else '8th.*10th.*12th')
            self.assertIn('三位新作者' if lang == 'zh' else 'three new writers', attempt)
            self.assertIn('本来就准备投稿' if lang == 'zh' else 'already have planned', answer)
            self.assertIn('只改条子上的一个日期' if lang == 'zh' else 'a single date', answer)
            self.assertNotIn('听说奖项之前' if lang == 'zh' else 'before they heard', attempt)

    def test_reported_rates_and_journal_correction(self):
        # Per thousand from the printed rates (not the actual sample sizes).
        control, trained = 722, 588
        gap = control - trained
        reduction = Fraction(100 * gap, control)
        self.assertEqual(round(reduction), 19)
        for lang in ('zh', 'en'):
            text = (ROOT/'src'/lang/'philosophy'/'frontier.md').read_text()
            question, key = text.split('<a id="race-report"></a>')[1].split('</details>', 1)[0].split('<details>')
            for t in [f'{control/10}%', f'{trained/10}%', '29%']:
                self.assertIn(t, question)
            for t in [f'{control} − {trained} = {gap}', f'{gap/10}', f'{gap} ÷ {control}',
                      f'{float(reduction):.1f}%', '19%', '290']:
                self.assertNotIn(t, question)
                self.assertIn(t, key)
            self.assertIn('0956797620930211', text)

    def test_matching_sample_sizes_can_hide_a_change_of_people(self):
        # OSF ztsq4. Each pair is (withdraw, race). No individual records needed.
        trained, later, missed = (75, 107), (25, 61), (5, 17)
        control = tuple(a + b for a, b in zip(later, missed))
        total = 316
        included = sum(trained) + sum(control)
        self.assertEqual((sum(control), sum(missed), included), (108, 22, 290))
        self.assertEqual(sum(trained) + sum(later), 268)
        self.assertEqual(included - (total - included), 264)
        self.assertGreater(trained[1], control[1])
        self.assertLess(Fraction(trained[1], sum(trained)), Fraction(control[1], sum(control)))
        for lang in ('zh', 'en'):
            page = (ROOT/'src'/lang/'philosophy/frontier.md').read_text()
            question, answer = page.split('id="same-290">')[1].split('</details>', 1)[0].split('<details>')
            self.assertNotIn('其余人在这之后才受训' if lang == 'zh' else
                             'Others received it later', page)
            self.assertIn('316', question)
            self.assertIn('290', question)
            self.assertNotIn('268', question)
            self.assertIn('290 − 26 = 264', answer)
            self.assertIn('290 − 22 = 268', answer)
            for group in (trained, control):
                self.assertIn(f'{group[1]} ÷ {sum(group)}', answer)
                self.assertIn(f'{group[1]/sum(group):.1%}', page)

    def test_a_count_of_articles_is_not_a_count_of_writers(self):
        before, after = [1] * 5, ([4, 4], [1] * 8)
        self.assertEqual([sum(group) for group in [before, *after]], [5, 8, 8])
        self.assertLess(len(after[0]), len(before))
        self.assertGreater(len(after[1]), len(before))
        for lang in ('zh', 'en'):
            text = (ROOT/'src'/lang/'philosophy'/'frontier.md').read_text()
            start = '试读一份社团提案' if lang == 'zh' else 'Read this club proposal'
            question, answer = text.split(start, 1)[1].split('</details>', 1)[0].split('<details>')
            counterexample = '两个人各写四篇' if lang == 'zh' else 'two people sent four each'
            self.assertNotIn(counterexample, question)
            self.assertIn(counterexample, answer)
            self.assertIn('作者' if lang == 'zh' else 'authors', answer)
            self.assertIn('老师要求' if lang == 'zh' else 'compulsory', answer)

    def test_one_sheet_both_binding_edges(self):
        # Starting at the cover, open the fold, close it, then turn it over.
        for spine_left in [True, False]:
            cover = int(spine_left)
            valid = []
            for a,b,c,d in product(range(1,5), repeat=4):
                outside, inside = [a,b], [c,d]
                if [outside[cover], inside[1-cover], inside[cover], outside[1-cover]] == [1,2,3,4]:
                    valid.append([outside, inside])
            expected = [[4,1],[2,3]] if spine_left else [[1,4],[3,2]]
            self.assertEqual(valid, [expected])
        for text in pair(5):
            self.assertEqual(text.count('../learning_path.md#fold-a-book'), 1)

    def test_continuation_and_switching(self):
        draw, sure = (0, 10), (4,)
        means = []
        for first, second in product((draw, sure), repeat=2):
            totals = [a + (b if a >= 4 else 0) for a, b in product(first, second)]
            means.append(Fraction(sum(totals), len(totals)))
        self.assertEqual(means, [Fraction(15, 2), 7, 9, 8])
        for text in pair(7):
            for token in (f'÷ 4 = {float(means[0])}', f'(0 + 14) ÷ 2 = {means[1]}',
                          f'(14 + 4) ÷ 2 = {means[2]}', f'4 + 4 = {means[3]}'):
                self.assertIn(token, text)

    def test_short_game_and_changed_contents(self):
        def coin_prize(faces):
            return 2**faces.index(1) if 1 in faces else 0

        for n in range(1, 13):
            prizes = [coin_prize(p) for p in product((0,1), repeat=n)]
            self.assertEqual(Fraction(sum(prizes), len(prizes)), Fraction(n,2))

        slips, sure = (0,)*5 + (10,)*3, (4,)
        amounts = []
        for first, second in product((slips, sure), repeat=2):
            totals = [a+b if a >= 4 else a for a,b in product(first,second)]
            amounts.append(Fraction(sum(totals),len(totals)))
        self.assertEqual(amounts,[Fraction(330,64), Fraction(21,4), Fraction(31,4), 8])
        for text in pair(7):
            short, fair, changed, threshold, _, retry = [
                block.split('</details>')[0] for block in text.split('<details>')[1:]]
            self.assertIn('12 ÷ 8 = 1.5', short)
            self.assertIn('8 ÷ 16 = 0.5', short)
            self.assertRegex(text, r'30 ÷ 8 = 3.75[\s\S]+(重新凑齐五张十、五张零|five tens and five zeros again)[\s\S]+AI')
            self.assertEqual(fair.count('\n| 0 | '), 2)
            self.assertIn('÷ 2 = 15', fair)
            for amount in amounts[:3]:
                self.assertIn(f'{float(amount):.2f}', changed)
            self.assertIn('7 × 17', threshold)
            for step in ['9 × 5 = 45', '45 − 25 = 20', '20 ÷ 10 = 2']:
                self.assertIn(step,retry)

    def test_first_draw_with_a_choice_of_second_stall(self):
        # Keep outcomes that end the game. On those cards ignore the second draw.
        def best(first, stalls, minimum):
            def mean(second):
                cards = list(product(first, second))
                total = sum(a + (b if a >= minimum else 0) for a, b in cards)
                return Fraction(total, len(cards))
            return max(map(mean, stalls))

        comparisons = {}
        for minimum in (4, 5):
            rows = []
            for changes in range(6):
                pool = [10] * (5 + changes) + [0] * (5 - changes)
                stalls = ([4], pool)
                rows.append([best(first, stalls, minimum) for first in stalls])
            comparisons[minimum] = rows
            self.assertEqual([i for i, (safe, draw) in enumerate(rows) if draw > safe],
                             list(range(2 if minimum == 4 else 0, 6)))
        for text in pair(7):
            task, answer = text.split('<a id="first-draw"></a>')[1].split('</details>', 1)[0].split('<details>')
            for safe, draw in comparisons[4][1:3]:
                self.assertIn(f'= {safe}', answer)
                self.assertNotIn(f'{float(draw)}', task)
                self.assertIn(f'= {float(draw)}', answer)
            self.assertRegex(answer, '至少得五枚|at least five tokens')

    def test_other_outcomes(self):
        for text in pair(4):
            self.assertIn(f'3 × 10 = {3*10}', text)
            self.assertIn(str(3*10-7), text)
            self.assertIn(f'35 − 30 = {7*5-3*10}', text)
        for text in pair(5):
            for count, size in ((4,5), (1,5), (5,10)):
                self.assertIn(f'{count}/{size}', text)
        for text in pair(9):
            for duration, days in ((50,3),(20,5)):
                self.assertIn(f'{duration} × 2 × {days} = {duration*2*days}', text)

    def test_forecasts_and_missing_service(self):
        for text in pair(5):
            choice, remainder = text.split('<details>', 1)
            key = remainder.split('</details>', 1)[0]
            self.assertRegex(choice, '第一天和第六天|day one or day six')
            for count, size in ((4, 5), (1, 5), (5, 10)):
                step = f'{count}/{size} = {count/size:.0%}'
                self.assertNotIn(step, choice)
                self.assertIn(step, key)
            self.assertIn(f'12 ÷ 15 = {12/15:.0%}', remainder)
            correction = remainder.rsplit('<details>', 1)[1]
            self.assertIn(f'15 + 1 = {15+1}', correction)
            self.assertIn(f'12 ÷ 16 = {12/16:.0%}', correction)
            self.assertRegex(correction, '加法错误|bad addition')
            self.assertRegex(correction, '原始登记簿|original register')

    def test_library_elapsed_time_is_not_all_waiting(self):
        times = (0, 4, 7, 10)
        parts = [end-start for start, end in zip(times, times[1:])]
        first, later = (2, 4, 6), (1, 1, 7)
        self.assertLess(sum(later), sum(first))
        self.assertGreater(max(later), max(first))
        for text in pair(1):
            before, rest = text.split('<details>', 1)
            for step in [f'{end} − {start} = {end-start}' for start, end in zip(times,times[1:])]:
                self.assertIn(step, before)
            saving = sum(parts)-parts[0]-parts[-1]
            self.assertIn(f'10 − 7 = {saving}', before)
            self.assertIn(f'15 − 3 = {3*(5-1)}', before)
            self.assertIn(f'2 × 5 = {2*5}', before)
            for group in (first, later):
                step = f'{sum(group)} ÷ 3 = {sum(group)//3}'
                self.assertNotIn(step, before)
                self.assertIn(step, rest.split('</details>',1)[0])
            self.assertIn('20 − 15 = 5', before)

    def test_reversing_the_badge_rule(self):
        # Check the two possible directions with the same people and action.
        roster, record = {'Jo'}, {'Jo', 'Coach'}
        self.assertTrue(roster <= record)
        self.assertFalse(record <= roster)
        roster, record = {'Jo', 'Lin'}, {'Jo'}
        self.assertTrue(record <= roster)
        self.assertFalse(roster <= record)
        states = list(product((False, True), repeat=2))
        no_label = [(ok, tag) for ok, tag in states if not tag]
        self.assertEqual([ok for ok, tag in no_label if not ok or tag], [False])
        self.assertEqual([ok for ok, tag in no_label if not tag or ok], [False, True])
        for text in pair(2):
            lists, schedule, missing, first, retry = [
                part.split('</details>')[0] for part in text.split('<details>')[1:]
            ]
            self.assertRegex(lists, '教练也领了|nonmember coach')
            self.assertRegex(lists, '只有小林领了|only Jo collect')
            self.assertRegex(schedule, '两条前提都满足|Both premises hold')
            self.assertRegex(missing, '名单印好后入队|day after printing')
            self.assertRegex(first, '逆否推理|contrapositive')
            self.assertRegex(first, '标签可能脱落|label fall off')
            self.assertRegex(retry, '乙还没贴标签|A is labeled, B is not')
            self.assertRegex(text, '签领当天|roster on the date of collection')
            self.assertRegex(text, '65%.*44%.*54%')
            self.assertIn('5 + 15 = 20', text)

    def test_gains_are_not_scores_and_attrition_can_reverse_them(self):
        start, end = (70, 60), (78, 66)
        lead = [x-y for x,y in (start,end)]
        gains = [b-a for a,b in zip(start,end)]
        self.assertEqual(lead[1]-lead[0], gains[0]-gains[1])
        possibilities = {4 + sum(missing) for missing in product([0, 1], repeat=5)}
        self.assertEqual(possibilities, set(range(4,10)))
        self.assertIn(6, possibilities)
        for text in pair(3):
            for x, y in [(78,66), (70,60), (78,70), (66,60), (8,6), (12,10)]:
                self.assertIn(f'{x} − {y} = {x-y}', text)
            self.assertIn('116 ÷ 3', text)
            self.assertIn(f'{116/3:.2f}', text)
            self.assertIn('38.5', text)
            self.assertIn(f'400 − 80 = {400-80}', text)
            key = text.rsplit('<details>', 1)[1]
            self.assertRegex(key, '先假定到场者的答案不变|Keep observed answers fixed')
            self.assertIn(f'4 ÷ 10 = {min(possibilities)*10}%', key)
            self.assertIn(f'(4 + 5) ÷ 10 = {max(possibilities)*10}%', key)
            self.assertIn('6 ÷ 10 = 60%', key)

    def test_same_ten_replies_can_overstate_match_or_understate_support(self):
        # Vary silent views while keeping every delivered ballot fixed.
        for silent in product((0, 1), repeat=10):
            yes = 8 + sum(silent)
            observed = Fraction(8, 10)
            actual = Fraction(yes, 20)
            y_rate, n_rate = Fraction(8, yes), Fraction(2, 20-yes)
            self.assertEqual(observed > actual, y_rate > n_rate)
            self.assertEqual(observed == actual, sum(silent) == 8)
            self.assertEqual(observed < actual, sum(silent) >= 9)
        for text in pair(3):
            self.assertRegex(text, '高估入选者的赞成比例|higher among respondents than among invitees')
        records = json.loads((ROOT/'review/sources.json').read_text())
        row, = [r for r in records if r['id'] == 'P03.response']
        for lang in ('zh', 'en'):
            question, answer = row['reader'][lang]
            self.assertRegex(question, '改动沉默者的意见|change the views')
            self.assertRegex(answer, '至少再有 9 票|at least nine more')

    def test_reversal_and_individual_errors(self):
        estimates, sale = (480, 880), 680
        center = sum(estimates)//2
        miss = sum(abs(x-sale) for x in estimates)//2
        self.assertEqual(center, sale)
        self.assertNotEqual(miss, abs(center-sale))
        for text in pair(4):
            before, later = text.split('<details>', 1)
            self.assertIn('18/26', before)
            self.assertNotIn('8/11', before)
            self.assertIn('8/(8+3) = 8/11', later.split('</details>',1)[0])
            self.assertIn(f'(480 + 880) ÷ 2 = {center}', later)
            self.assertIn(f'(200 + 200) ÷ 2 = {miss}', later)
            self.assertIn('7 × 5 = 35', later)
            retry = later.rsplit('<details>', 1)[1]
            for n,d in ((5,20), (5,100), (85,100)):
                self.assertIn(f'{n} ÷ {d} = {n/d:.0%}', retry)

    def test_shared_setup_and_the_consent_boundary(self):
        slot, setup = 60, 20
        half = slot//2
        split, shared = half-setup, (slot-setup)//2
        self.assertLess(2*split, 2*shared)
        for text in pair(6):
            self.assertIn(f'30 − 20 = {split}', text)
            self.assertIn(f'60 − 20 = {slot-setup}', text)
            self.assertIn(f'40 ÷ 2 = {shared}', text)
            self.assertRegex(text, '稻草人论证|straw man argument')
            self.assertRegex(text, '只能由这个人|by phone only')
            retry = text.rsplit('<details>', 1)[1]
            for pair_of_terms in ['收信人|recipient', '朗读者|the reader',
                                  '声音|voice', '私事|private details']:
                self.assertRegex(retry, pair_of_terms)

    def test_attempt_outcome_and_rehearsal(self):
        for text in pair(8):
            task, remainder = text.split('<details>', 1)
            first, after = remainder.split('</details>', 1)
            self.assertRegex(task, '8:55')
            self.assertNotIn('8:56', task)
            self.assertRegex(first, '8:55.*8:56')
            self.assertRegex(after, '浴场|baths')
            self.assertRegex(after, '请让我说完|Please let me finish')
            self.assertRegex(after, '合上电脑|Close the laptop')
            self.assertRegex(after, '明天|tomorrow')
            self.assertRegex(after, '没有回执|no receipt')
            self.assertRegex(first, '发送失败|fails to send')

    def test_missing_denominator_tie_and_counterexample(self):
        unfinished = (40-20,40-30)
        mistakes = (20-18,30-24)
        cost = Fraction(unfinished[0]-unfinished[1], mistakes[1]-mistakes[0])
        self.assertEqual([n+w*cost for n,w in zip(unfinished,mistakes)],[25,25])
        for text in pair(9):
            reply = text.split('<details>',1)[1].split('</details>',1)[0]
            self.assertIn(f'10 ÷ 4 = {float(cost)}',reply)
            self.assertIn('25', reply)
            self.assertRegex(text,'第二天才借书|borrow the next morning')
            self.assertRegex(text,'不能证明这些读者实际存在|without establishing that such visitors')
            self.assertRegex(text,'主张.*理由.*假设|claim.*reasons.*assumptions')
            self.assertRegex(text,'最强.*(反|异议)|strongest (objection|rival)')
            self.assertRegex(text,'预测.*反驳|predict.*reply')
            self.assertIn('300 − 100 = 200', text)

    def test_context_evidence(self):
        keys = {'P02.han','P03.absence','P05.clock','P07.utility','P07.mean','P08.school'}
        rows = [r for r in json.loads((ROOT/'review/sources.json').read_text()) if r['id'] in keys]
        self.assertEqual(claim_issues(rows, keys), [])
        self.assertTrue(all('limits' in row for row in rows))
