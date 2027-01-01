"""Independently recompute the choices described in the two Society editions."""
import json
import unittest
from fractions import Fraction
from itertools import combinations, product
from xml.etree import ElementTree

from check_teaching import ROOT
from validate_book import frontmatter_parts


def pair(n):
    for lang in ('zh','en'):
        f, = (ROOT/'src'/lang/'society').glob(f'{n:02}-*.md')
        yield f.read_text()


class SocietyContext(unittest.TestCase):
    def test_trade_and_whole_year_shipping_crews(self):
        def savings(total, step=1):
            shares = (step*i for i in range(total//step+1))
            return {(90-80-p, 120-100-(total-p)) for p in shares}

        self.assertIn((4, 14), savings(12))
        self.assertIn((-2, 20), savings(12))
        self.assertEqual({a+b for a, b in savings(12)}, {18})
        for total in (28, 29, 30):
            self.assertEqual(any(min(pair) > 0 for pair in savings(total)), total == 28)
        half = Fraction(1, 2)
        self.assertEqual([p for p in savings(29, half) if min(p) > 0], [(half, half)])
        for text, unit in zip(pair(4), ('人年', 'person-years'), strict=True):
            setup, result = text.split('12 '+unit, 1)[1].split('<details>', 1)
            self.assertNotIn('80 + 12 = 92', setup)
            first, second = result.split('</details>', 1)
            self.assertIn('80 + 12 = 92', first)
            self.assertIn('29', first)
            self.assertNotIn('19.5', first)
            self.assertRegex(second.split('</details>', 1)[0], r'28.*9\.5.*19\.5')

    def test_six_cards_fixed_hours_and_idle_partner(self):
        # A makes a card or box in 15 minutes. B needs 30 or 60.
        plans = {}
        for b_cards in range(5):
            a_minutes = 120 - 15*(6-b_cards)
            b_minutes = 120 - 30*b_cards
            plans[b_cards] = a_minutes // 15 + b_minutes // 60, b_minutes % 60
        self.assertEqual(plans[0], (4, 0))
        self.assertEqual(plans[2], (5, 0))
        self.assertEqual(plans[4], (6, 0))
        self.assertEqual((120 - 6*15)//15, 2)
        for text in pair(4):
            self.assertRegex(text, r'6 × 15 = 90.*(?:共四个.*六个盒|making four.*six boxes)')

    def test_booking_counts_do_not_identify_individuals(self):
        # Each week exactly two of the ten regulars miss their booking.
        pairs = [frozenset(s) for s in combinations(range(10), 2)]
        tables = {(len(a-b), len(b-a), len(a & b), 10-len(a | b))
                  for a, b in product(pairs, repeat=2)}
        self.assertEqual(tables, {(2, 2, 0, 6), (1, 1, 1, 7), (0, 0, 2, 8)})
        for text, (claim, cases, example, check) in zip(pair(9), [
            ('押金让每个人都更守约了', '零人、一人或两人', '甲乙没来', '两个数各回答了什么'),
            ('Deposits made everyone more reliable', 'Zero, one or two',
             'A and B missed', 'What does each number tell you'),
        ], strict=True):
            prompt, rest = text.split(claim, 1)[1].split('<details>', 1)
            key, discovery = rest.split('</details>', 1)
            self.assertNotIn(example, prompt)
            self.assertIn(example, key)
            for misses in (6, 2):
                self.assertIn(f'{misses} − 2 = {misses-2}', key)
            wait, rest = discovery.split('<details><summary>'+check)
            self.assertIn(cases, wait)
            answer = rest.split('</details>', 1)[0]
            for entered, applicants in ((6, 8), (2, 2)):
                rate = f'{entered} ÷ {applicants} = {100 * Fraction(entered, applicants)}%'
                self.assertNotIn(rate, wait)
                self.assertIn(rate, answer)

    def test_reporting_a_single_idea_does_not_redistribute_points(self):
        # Three versions by one writer and an independent submission by another.
        entries = [('Lin', 'clock')] * 3 + [('Xiaohe', 'clock')]
        reported_ideas = {idea for _, idea in entries}
        self.assertEqual(len(reported_ideas), 1)
        for rule, points in ((entries, [3, 1]), (set(entries), [1, 1])):
            self.assertEqual([sum(author == person for author, _ in rule)
                              for person in ('Lin', 'Xiaohe')], points)
        for text, (label, original, revised, other) in zip(pair(5), [
            ('**换个条件**', '仍是三分', '她得一分', '也得一分'),
            ('**Try a new case**', 'leaves her 3', 'she gets 1', 'earns 1 too')
        ], strict=True):
            prompt, solution = text.split(label)[1].split('<details>', 1)
            key = solution.split('</details>')[0]
            for phrase in (original, revised, other):
                self.assertNotIn(phrase, prompt)
                self.assertIn(phrase, key)
            self.assertLess(key.index(original), key.index(revised))
            self.assertLess(key.index(revised), key.index(other))

    def test_alternatives_and_last_block(self):
        # All slots cost twenty minutes. Complete jobs only, no hidden switching time.
        signs = (0,6,10,11)
        totals = [made + 3*(3-slots) for slots,made in enumerate(signs)]
        self.assertEqual(totals,[9,12,13,11])
        split_totals = [made + (6 if slots <= 1 else 0) for slots,made in enumerate(signs)]
        self.assertEqual(split_totals,[6,12,10,11])
        # The operator must be free for two adjacent slots unless feeding is automatic.
        plans = list(product((0, 1), repeat=3))  # 1 for handwriting
        manual = [signs[sum(plan)] + 6*any(a == b == 0 for a,b in zip(plan, plan[1:]))
                  for plan in plans]
        auto = [signs[sum(plan)] + 6 for plan in plans]
        self.assertEqual([max(manual), max(auto)], [12, 17])
        self.assertEqual(manual[plans.index((0, 1, 0))], 6)
        for book in pair(1):
            self.assertRegex(book,'机会成本|opportunity cost')
            self.assertRegex(book,'沉没成本|sunk cost')
            self.assertRegex(book,'边际|marginal')
            self.assertRegex(book,'稀缺|scarcity')
            self.assertNotIn('可行选项中排第二',book)
            self.assertIn('75% − 55%',book)
            self.assertIn('39',book)
            first, tail = book.split('<details>',1)
            self.assertNotIn('10 + 3 = 13', first)
            self.assertIn('10 − 6 = 4', tail)
            self.assertIn('11 − 10 = 1', tail)
            self.assertIn('10 + 3 = 13',tail)
            self.assertIn('6 + 6 = 12',tail)
            start = '自动送纸器' if '自动送纸器' in tail else 'automatic feeder'
            question, answer = tail.split(start, 1)[1].split('</details>', 1)[0].split('<details>')
            self.assertNotIn('6 + 11 = 17', question)
            self.assertIn('6 + 11 = 17', answer)
            self.assertIn('10 − 10 = 0', book)
            self.assertIn('10 − 7 = 3', book)

    def test_private_cards_and_price_adjustment(self):
        buyers = 3*[2] + 3*[3] + 4*[4]
        packets = 6*[2] + [3] + 2*[4]
        counts = {p: (sum(b >= p for b in buyers), sum(s <= p for s in packets))
                  for p in range(2,5)}
        self.assertEqual(counts,{2:(10,6),3:(7,7),4:(4,9)})

        def replay(price, step):
            history = [price]
            for _ in range(2):
                buy, sell = counts[price]
                price += step*((buy > sell) - (buy < sell))
                history.append(price)
            return history

        self.assertEqual(replay(2,1),[2,3,3])
        self.assertEqual(replay(4,1),[4,3,3])
        self.assertEqual(replay(2,2),[2,4,2])
        self.assertEqual(replay(4,2),[4,2,4])
        changed = [3, *buyers[1:]]
        self.assertEqual(sum(b >= 3 for b in changed), 8)
        stocks = (10,20)
        for wanted in ((12,12),(15,12),(10,12)):
            self.assertEqual(tuple(map(min,wanted,stocks)),(10,12))
        for book in pair(2):
            first, key, replay_key, *_ = book.split('<details>')
            self.assertNotIn('6 + 1 = 7', first)
            self.assertIn('3 + 4 = 7',key)
            self.assertIn('6 + 1 = 7',key)
            self.assertIn('9 − 4 = 5',key)
            self.assertRegex(replay_key,'跳过它|skipping it')
            self.assertRegex(book, '一张两分卡改成三分卡|change a single two to a three')
            self.assertRegex(book, '碰上缺货的人留在队里|turned away by a stockout')
            self.assertIn('12 − 10 = 2',book)
            self.assertRegex(book, '渡口|a ferry')

    def test_room_schedule_and_provision_thresholds(self):
        retake, short_wait, long_wait, setup = 20, 10, 30, 6
        self.assertLess(short_wait,retake)
        self.assertLess(2*setup,retake)
        self.assertLess(retake,long_wait)
        self.assertLess(long_wait,2*setup + retake)
        # Only a full set of six can reach 12 when each can pledge at most 2.
        goals = [p for p in product(range(3),repeat=6) if sum(p)>=12]
        self.assertEqual(goals,[(2,)*6])
        self.assertEqual([amount+10>=100 and amount<100 for amount in (90,100)],
                         [True,False])
        self.assertEqual([3-pledge for pledge in (2,0,3)],[1,3,0])
        self.assertEqual(Fraction(2889,10)/300,Fraction(963,1000))
        for book in pair(3):
            _, plans, last, after, *_ = book.split('<details>')
            self.assertIn('12 + 20 = 32',plans)
            self.assertIn('5 × 2 = 10',plans)
            self.assertIn('100 − 90 = 10',last)
            self.assertIn('288.9',last)
            self.assertNotIn('4,500 ÷ 45', last)
            rebate, comparison = after.split('</details>', 1)
            self.assertIn('4,500 ÷ 45 = 100', rebate)
            self.assertRegex(comparison,'还缺少一组|similar group without it')

    def test_rebates_preserve_the_total_but_not_an_equal_split(self):
        # Use exact cents before any rounding, with the two cases distinguished.
        def retained(target, pledges):
            total = sum(pledges)
            if total < target:
                return [0] * len(pledges)
            return [p - Fraction(p * (total - target), total) for p in pledges]
        self.assertEqual(retained(200, [100, 300]), [50, 150])
        self.assertEqual(retained(200, [100, 100]), [100, 100])
        self.assertEqual(retained(200, [100, 99]), [0, 0])
        for pledges in product(range(5), repeat=3):
            net = retained(6, pledges)
            self.assertEqual(sum(net), 6 if sum(pledges) >= 6 else 0)
            self.assertTrue(all(0 <= n <= p for n, p in zip(net, pledges)))
        # Every integer total consistent with the reported rounded mean
        # clears the threshold. This does not reconstruct the actual pledges.
        totals = [s for s in range(45*600+1)
                  if 5777*45 <= 20*s < 5779*45]
        self.assertEqual(totals, [12999, 13000, 13001, 13002])
        self.assertGreater(min(totals), 4500)

    def test_weighting_can_reverse_a_group_comparison(self):
        def shares(x, y):
            # Use tenths of a yuan, with the benefits fixed at 2 and 4 yuan.
            return Fraction(x+y, 60), (Fraction(x, 20) + Fraction(y, 40)) / 2

        self.assertEqual(shares(30, 24), (Fraction(90, 100), Fraction(105, 100)))
        self.assertEqual([x for x in range(55) if shares(x, 54-x)[1] == Fraction(9, 10)], [18])
        self.assertEqual(shares(18, 36), (Fraction(9, 10),)*2)
        for text in pair(3):
            prompt, rest = text.split('id="two-ratios"></a>')[1].split('<details>', 1)
            key, retry = rest.split('</details>', 1)
            self.assertIn('96.3%', prompt)
            self.assertIn('110.5%', prompt)
            self.assertNotIn('105%', prompt)
            for item in ('5.4 ÷ 6 = 90%', '2.4 ÷ 4 = 60%', '(150% + 60%) ÷ 2 = 105%',
                         '288.9 ÷ 300 = 96.3%', '110.5%'):
                self.assertIn(item, key)
            self.assertIn('5.4', retry.split('###', 1)[0])

    def test_equal_averages_need_not_imply_equal_rates(self):
        def ratios(paid, benefits):
            return (Fraction(sum(paid), sum(benefits)),
                    sum(Fraction(p, b) for p,b in zip(paid, benefits, strict=True))/len(paid))

        self.assertEqual(ratios((20, 34), (20, 40)), (Fraction(9,10), Fraction(37,40)))
        self.assertEqual(ratios((30, 24), (30, 30)), (Fraction(9,10),)*2)
        # Start with the reported aggregates and try to recover the hidden entries.
        benefits = (3, 6, 9)
        possibilities = {paid for paid in product(*(range(b+1) for b in benefits))
                         if ratios(paid, benefits) == (Fraction(2,3),)*2}
        self.assertIn((2, 4, 6), possibilities)
        self.assertIn((3, 0, 9), possibilities)
        for text in pair(3):
            task = text.split('id="two-ratios"></a>')[1].split('</details>', 1)[1]
            prompt, answer = task.split('<details>', 1)
            self.assertRegex(prompt, r'3、6、9|3, 6 and 9')
            self.assertNotIn('2/3', prompt)
            self.assertRegex(answer, r'92[.]5%[\s\S]*12 ÷ 18 = 2/3.*\(1 \+ 0 \+ 1\) ÷ 3 = 2/3')

    def test_penalty_data_must_be_available_before_the_solution(self):
        for lang, text in zip(('zh', 'en'), pair(5)):
            label = '核对两份扣分记录' if lang == 'zh' else 'Check the deductions'
            before, key = text.split('<details><summary>'+label+'</summary>')
            task = before.rstrip().split('\n')[-1]
            self.assertRegex(task, '四次.*一次.*三次.*四分' if lang == 'zh' else
                             'four late.*one.*three.*four points')
            self.assertRegex(key.split('</details>')[0], '1 分和 3 分|1 and 3 points')

    def test_box_frontier_and_terms(self):
        # Enumerate whole cards with fractional box work. Deliver only whole boxes.
        def frontier(cards, box_time=15, handoff=0):
            return max(Fraction(120-15*a-handoff,box_time) + Fraction(120-30*b,60)
                       for a,b in product(range(9),range(5))
                       if a+b==cards and 15*a+handoff<=120)
        self.assertEqual([frontier(c) for c in (0,4,6,12)],[10,8,6,0])
        self.assertEqual([frontier(c)-frontier(c+1) for c in range(12)],
                         [Fraction(1,2)]*4 + [1]*8)
        self.assertEqual([frontier(c,10) for c in (0,4,6,12)], [14,12,9,0])
        self.assertEqual([frontier(c,10) for c in range(13)],
                         [min(14-Fraction(c,2), 18-Fraction(3*c,2)) for c in range(13)])
        self.assertEqual([frontier(6,15,t) for t in (15,30)],[5,4])
        self.assertEqual([p for p in range(13) if 12-p>8 and p>2],[3])
        for book in pair(4):
            before_retry, last = book.rsplit('<details>',1)
            for step in ['1 − 0.5 = 0.5','12 − 3 = 9','10 − 2 − 2 = 6','90 ÷ 10 = 9']:
                self.assertIn(step,before_retry)
            self.assertNotRegex(before_retry,r'交接.{0,5}十五分钟|十五分钟.{0,3}交接|fifteen.minute handoff')
            self.assertIn('15 ÷ 10 = 1.5', before_retry)
            self.assertIn('12 + 2 = 14', before_retry)
            self.assertIn('120 − 15 − 30 = 75',last)

        for lang, book in zip(('zh', 'en'), pair(4)):
            image = f'box-frontier-{lang}.svg'
            prompt, hidden = book.split('id="box-frontier">')[1].split('<details>', 1)
            answer, retry = hidden.split('</details>', 1)
            self.assertNotIn(image, prompt)
            self.assertIn(image, answer)
            self.assertRegex(retry, '五张卡|five cards')
            chart = ElementTree.parse(ROOT / 'src/images' / image)
            for key, minutes in [('old', 15), ('jig', 10)]:
                pts = chart.find(f'.//*[@id="{key}"]').get('points')
                actual = [tuple(map(int, xy.split(','))) for xy in pts.split()]
                calculated = [(60 + 36*c, 348 - 20*frontier(c, minutes)) for c in range(13)]
                self.assertEqual(actual, calculated)
        self.assertEqual(frontier(5, 10), Fraction(21,2))
        notes = json.loads((ROOT/'review/sources.json').read_text())
        card, = [r for r in notes if r['id'] == 'S04.capacity']
        for lang in ('zh', 'en'):
            self.assertIn('120 − 15 = 105', card['reader'][lang][1])

    def test_interactions_and_different_denominators(self):
        def points(me, other, penalty=0):
            return 2*(me+other) - 3*me - penalty*(1-me)
        self.assertEqual([[points(me,other) for me in (1,0)] for other in (0,1)],
                         [[-1,0],[1,2]])
        for other in (0,1):
            self.assertEqual(points(0,other)-points(1,other),1)
            self.assertEqual(points(1,other,2)-points(0,other,2),1)
        # In half-points, independently reconstruct both comparisons.
        for cost in (Fraction(n, 2) for n in range(13)):
            skip_pays = all(2*other > 2*(other+1)-cost for other in (0,1))
            mutual_checks_pay = 2+2-cost > 0
            self.assertEqual(skip_pays and mutual_checks_pay, 2 < cost < 4)
        self.assertLess(2,4)
        self.assertGreater(Fraction(2,10),Fraction(4,40))
        self.assertGreater(Fraction(5,10),Fraction(6,20))
        for book in pair(5):
            self.assertIn('2 ÷ 10 = 20%',book)
            self.assertIn('4 ÷ 40 = 10%',book)
            self.assertIn('2 + 2 − 3 = 1',book)
            self.assertRegex(book,'漏登|entries are skipped')
            self.assertRegex(book,'斯里兰卡|Sri Lankan')
            topics = book.split('### ')
            prompt = topics[-4]
            self.assertNotIn('](', prompt)
            self.assertNotIn('<details', prompt)
            review = topics[-3].split('<details><summary>')[1].split('</details>')[0]
            for prefix in ['01-', '02-', '03-', '04-', '05-']:
                self.assertEqual(review.count(']('+prefix), 1)
            for prefix in ['06-', '07-', '08-']:
                self.assertNotIn(']('+prefix,review)
                self.assertIn(']('+prefix,topics[-1])

    def test_balanced_errors_and_exact_purchasing_power(self):
        cash, book_cost, paid = 100, 50, 20
        true_entry = (cash-paid, book_cost, book_cost-paid)
        # Same equity for an accurate book, a swapped payment, and a missing purchase.
        records = [true_entry, (70,50,20), (100,0,0)]
        self.assertEqual([money+inventory-payable for money,inventory,payable in records],
                         [100]*3)
        self.assertEqual([money-(cash-paid) for money,_,_ in records],[0,-10,20])
        self.assertEqual(Fraction(103,101)-1, Fraction(2,101))
        self.assertEqual(f'{(103/101-1):.2%}', '1.98%')
        self.assertEqual(103/103-1,0)
        for i,book in enumerate(pair(6)):
            cash_credit = ('现金减少，贷记现金 20 元', 'Credit cash 20')[i]
            payable = ('贷记应付账款 30 元', 'Credit accounts payable 30')[i]
            distinction = ('现金仍是资产', 'Cash remains an asset')[i]
            self.assertLess(book.index(cash_credit), book.index(payable))
            self.assertLess(book.index(payable), book.index(distinction))
            self.assertIn('11 − 6 = 5',book)
            self.assertIn('1646',book)
            self.assertIn('2/101',book)
            self.assertIn('1.98%',book)
            self.assertRegex(book, '整笔进货都没记|entire purchase went unrecorded')
            self.assertRegex(book, '两个方向走|both directions')
            self.assertRegex(book, '另一笔借款|A loan has ten tokens')

    def test_legacy_function_links_find_actual_functions(self):
        import json
        routes = json.loads((ROOT/'legacy.json').read_text())
        for lang, heading, slug in [
            ('zh','货币同时承担三种功能','一张票能当多久的钱'),
            ('en','money-serves-three-functions-and-all-three-matter',
             'how-long-can-a-ticket-serve-as-money')]:
            source = f'{lang}/society/01-money-from-where.html'
            self.assertEqual(routes[source]['routes'][heading],
                             f'{lang}/society/06-money-credit-and-debt.html#{slug}')

    def test_message_reach_and_source_counts(self):
        for book in pair(7):
            self.assertRegex(book, r'8\s*×\s*0\.5\s*[=＝]\s*4')
            self.assertIn('4 × 0.5 = 2',book)
            self.assertIn('24 − 3 = 21',book)
            dates = ['1377','1400','1455']
            self.assertEqual(sorted(dates,key=book.index),dates)
            for when in ['1844','1876','1920','1993','2016']:
                self.assertIn(when,frontmatter_parts(book)[1])
        a = set(range(12))
        counts = [len(a | set(range(n,n+9))) for n in range(13)]
        self.assertEqual((min(counts),max(counts),counts[8]),(12,21,17))

    def test_alert_denominators(self):
        # Simulate one alert per rescheduled game plus every tenth unchanged one.
        ratios = []
        for changed in [10,50]:
            games = set(range(100))
            real = set(range(changed))
            unchanged = sorted(games-real)
            alerts = real | set(unchanged[9::10])
            self.assertEqual(Fraction(len(alerts-real),len(unchanged)),Fraction(1,10))
            ratios.append((len(real & alerts),len(alerts)))
        self.assertEqual(ratios,[(10,19),(50,55)])
        for i,book in enumerate(pair(7)):
            start = '核对两组改期记录' if i == 0 else 'Check the two league records'
            prompt, rest = book.split(start)
            answer = rest.split('</details>')[0]
            for n,d in ratios:
                self.assertNotIn(f'{n}/{d}',prompt)
                self.assertIn(f'{n}/{d}',answer)
            self.assertRegex(answer,'基础比率|base rate')

    def test_entropy_is_not_a_count_of_questions(self):
        from math import log2
        tickets = 'ABC'
        cost = sum(1 if t == 'A' else 2 for t in tickets)/len(tickets)
        h = sum(log2(len(tickets))/len(tickets) for _ in tickets)
        self.assertGreater(cost,h)
        for book in pair(7):
            self.assertIn(f'{h:.3f}',book)
            self.assertIn(f'{cost:.2f}',book)
            self.assertIn(r'\log_2 N-\log_2 n_i',book)

    def test_loan_identity_and_its_limits(self):
        stake = 10
        debt = 90
        assets = stake + debt
        leverage = Fraction(assets, stake)
        for move in range(-10,11):
            new_equity = assets + move - debt
            self.assertEqual(Fraction(new_equity-stake,stake), leverage*Fraction(move,assets))
        self.assertNotEqual(Fraction(assets-debt-1-stake,stake),leverage*0)
        principal = 1000
        rate = Fraction(5,100)
        simple = principal + 2*principal*rate
        compound = principal*(1+rate)**2
        self.assertEqual((simple,compound,compound-simple),(1100,1102.5,2.5))
        for book in pair(8):
            leverage_text = book.index('$$R_E = L \\times R_A$$')
            self.assertIn('−100%',book[:leverage_text])
            self.assertIn('−10%',book[:leverage_text])
            interest_text = book.index('$$I = P \\times r \\times t$$')
            self.assertIn('50 × 2 = 100',book[leverage_text:interest_text])
            self.assertIn('1,102.50',book[interest_text:])
            self.assertIn('2.50',book[interest_text:])
            self.assertRegex(book[leverage_text:interest_text], '一万元利息|10,000 yuan of interest')

    def test_a_lower_loan_limit_can_allow_a_larger_share_of_the_price(self):
        initial = Fraction(80, 100)
        for quote in range(80):
            current = Fraction(quote, 90)
            self.assertEqual(current < initial, quote < 72)
            self.assertEqual(current > initial, quote > 72)
        self.assertEqual(Fraction(63, 90), Fraction(7, 10))
        self.assertGreater(Fraction(75, 90), initial)
        notes = json.loads((ROOT/'review/sources.json').read_text())
        card, = [r for r in notes if r['id'] == 'S08.funding']
        for lang, book in zip(('zh','en'), pair(8)):
            game, = [line for line in book.splitlines() if '72' in line and '80' in line]
            self.assertRegex(game, '新借款上限|New loan limits')
            self.assertNotIn('75', game)
            for value in (63, 72, 75):
                self.assertIn(f'{value} ÷ 90', card['reader'][lang][1])

    def test_cash_and_settlement_dates_are_independent(self):
        def gap(due, cash, paid_today):
            return max(0,due-cash-paid_today)
        self.assertEqual([gap(12,c/2,0) for c in (12,5,1)], [6,9.5,11.5])
        self.assertEqual([gap(60,15,p) for p in (0,40)], [45,5])
        self.assertEqual([gap(80,12,p) for p in (0,65)], [68,3])
        for book in pair(8):
            worked, quiz = book.split('## 知识检查' if '## 知识检查' in book else '## Knowledge check')
            self.assertNotRegex(worked, r'六十八|sixty-eight|七十七|seventy-seven')
            self.assertIn('40 + 15 = 55',worked)
            self.assertIn('9.5 − 7 = 2.5',worked)
            self.assertRegex(quiz,'六十八|68')
            self.assertRegex(quiz,'七十七|77')

    def test_calendar_sales(self):
        # One sale per day. No player can pay without selling first.
        def misses(due, early):
            schedules = (days for days in product(range(3),repeat=3)
                         if early or days == due)
            return min(3-len({sale for sale,d in zip(days,due) if sale<=d})
                       for days in schedules)
        self.assertEqual(misses((2,2,2),False),2)
        self.assertEqual(misses((0,1,2),False),0)
        self.assertEqual(misses((2,2,2),True),0)
        for book in pair(8):
            self.assertRegex(book,'有两人赶不上|Two miss payment')

    def test_totals_cannot_decide_individual_changes(self):
        both = set(range(10))
        before, after = {0,1,10,11,12,13}, {2,3}
        self.assertEqual((len(before & both),len(after & both)),(2,2))
        self.assertEqual(after - before,{2,3})
        self.assertEqual((len(before - both),len(after - both)),(4,0))
        # An alternative with the same aggregate of two and no new absences.
        self.assertEqual(len(after),len(before & both))
        for book in pair(9):
            self.assertIn('6 ÷ 20 = 30%',book)
            self.assertIn('2 ÷ 20 = 10%',book)
            self.assertEqual(book.count('2 ÷ 10 = 20%'),2)
            self.assertIn('AI',book)
            self.assertRegex(book,'考试周|exam week')

    def test_two_histories_and_two_opening_times(self):
        for repairs, relending in [(6,0),(0,6)]:
            self.assertEqual(12 - (12-8) - repairs - relending,2)
        gains = [max(dry,15)-max(dry,5) for dry in (0,15)]
        self.assertEqual(gains,[10,0])
        for book in pair(9):
            self.assertEqual(book.count('8 − 6 = 2'),2)
            self.assertIn('15 − 5 = 10',book)
            prior, retry = book.split('**再试一次**' if '**再试一次**' in book else '**Try again**')
            self.assertNotRegex(prior, '手机确认|phone.only|in.person confirmation')
            self.assertRegex(retry,'成功率不能填零|rate is undefined')

    def test_instagram_views_do_not_identify_posts(self):
        # (photos seen, post is a carousel) for each distinct post, without repeats.
        def totals(history):
            photos = sum(n for n, _ in history)
            return len(history), photos, photos + sum(multi for _, multi in history)

        jo = totals([(1, False), (1, False)])
        sam = totals([(1, False), (2, True)])
        alternate = totals([(1, False)] * 4)
        self.assertEqual((jo, sam, alternate), ((2, 2, 2), (2, 3, 4), (4, 4, 4)))
        self.assertEqual(totals([(1, True)])[2], jo[2])
        # At four recorded views even three photos need not identify the post count.
        choices = [(1, False), (1, True), (2, True), (3, True)]
        cases = {totals(seq) for n in range(1, 5) for seq in product(choices, repeat=n)}
        self.assertEqual({n for n, photos, v in cases if v == 4}, {1, 2, 3, 4})
        self.assertEqual({n for n, photos, v in cases if photos == 3 and v == 4}, {1, 2, 3})
        self.assertEqual(totals([(1, True)] * 2), (2, 2, 4))
        for lang in ('zh', 'en'):
            page = (ROOT/'src'/lang/'society/frontier.md').read_text()
            start = '试算两份虚构的记录' if lang == 'zh' else 'Try two invented histories'
            prompt, rest = page.split(start, 1)[1].split('<details>', 1)
            answer = rest.split('</details>', 1)[0]
            self.assertIn('AI', prompt)
            self.assertNotIn('1 + 2 = 3', prompt)
            self.assertRegex(answer, r'2 .*?2 .*?2 .*?2 .*?3 .*?1 \+ 2 = 3 .*?1 .*?4\b')
            attempt, check, handoff = rest.split('<details>', 2)
            example = '四条单图帖|Four separate single-photo posts'
            self.assertNotRegex(attempt, example)
            self.assertRegex(attempt, '一共看了三张图|saw three photos')
            self.assertRegex(check, example)
            self.assertRegex(check, '一到四|one to four')
            self.assertNotIn('2 + 2 = 4', check)
            self.assertIn('2 + 2 = 4', handoff.split('</details>', 1)[0])
            self.assertRegex(page, '替人改选问卷答案|change an answer on a survey')

    def test_frontier_measurement_and_dates(self):
        # The payment totals are identical under two different daily head counts.
        cases = [[(100,1),(50,1)], [(50,2),(50,1)]]
        for history in cases:
            self.assertEqual([n*k for n,k in history],[100,50])
        self.assertNotEqual(cases[0][0][0],cases[1][0][0])
        for lang in ('zh','en'):
            text = frontmatter_parts((ROOT/'src'/lang/'society/frontier.md').read_text())[1]
            self.assertIn(f'40 − 30 = {40-60//2}',text)
            self.assertRegex(text,r'2022[^\n]*59%[^\n]*2024[^\n]*52%|59%[^\n]*2022[^\n]*52%[^\n]*2024')
            self.assertRegex(text,r'2017 年。两个平均数|2017 for Iceland')
            self.assertRegex(text,r'2026 年 1 月[^\n]*商业银行的负债|January 2026[^\n]*liability of that commercial bank')
            self.assertRegex(text,r'2023 年报告[^\n]*三个月内[^\n]*没(?:有)?检出[^\n]*显著差异|'
                                  r'In 2023 they reported[^\n]*three months[^\n]*no significant')
            for notice in ('adu8261', 'aeh2575'):
                self.assertIn('https://doi.org/10.1126/science.' + notice, text)
            self.assertRegex(text, r'两次新实验|two new experiments')
