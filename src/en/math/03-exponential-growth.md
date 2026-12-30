---
title: "Exponential Growth: Why Intuition Underestimates Change"
path: math
lang: en
difficulty: intermediate
order: 3
prerequisites:
  - "02-statistics-judgment.md"
estimated_read_minutes: 16
concepts:
  - exponential-growth
assessment_points:
  - compare-linear-exponential
models:
  - compounding
values:
  - long-termism
  - prudence
self_check: true
misconceptions:
  - "Growth is the same every day, so the total rises in a straight line"
  - "Any accumulation counts as compounding"
sources:
  - "Chelsea Green, Thinking in Systems. https://www.chelseagreen.com/product/thinking-in-systems/"
  - "Donella Meadows, Leverage Points, positive feedback loops. https://donellameadows.org/wp-content/userfiles/Leverage_Points.pdf"
  - "Wagenaar and Timmers (1979), The pond-and-duckweed problem, pp. 241–244. https://pure.tue.nl/ws/files/4404317/734532.pdf"
  - "Club of Rome, A short history of a ground-breaking publication, The Limits to Growth. https://www.clubofrome.org/wp-content/uploads/2022/02/CoR-LtG-ShortHistory.pdf"
  - "Dangol et al., Measurement of Height of Mt. Sagarmatha, Nepalese Journal on Geoinformatics. https://giwmscdntwo.gov.np/media/pdf_upload/sd%20journal%202078_yvrpebb.pdf"
  - "OpenStax, College Algebra 2e, §6.1, Applying the Compound-Interest Formula. https://openstax.org/books/college-algebra-2e/pages/6-1-exponential-functions"
  - "Meadows, Thinking in Systems (2008)"
  - "Malthus, An Essay on the Principle of Population (1798), ch. I. https://oll-resources.s3.us-east-2.amazonaws.com/oll3/store/titles/311/Malthus_0195_EBk_v6.0.pdf"
  - "Bacaër, Verhulst et l’équation logistique (1838). https://ummisco.pages.ird.fr/france/bacaer/Verhulst_fr.pdf"
---

# Exponential Growth: Why Intuition Underestimates Change

## Who This Is For

A plant in a pot of water grew one new leaf yesterday and two today. Will it grow three or four tomorrow? Make a guess and write down the rule behind each prediction.

## What You Will Learn

You can propose a growth rule from three consecutive numbers and test it against a fourth. By the end of the chapter, try these three tasks.

- Find the first day two rules predict different values and design an observation that can tell them apart.
- Rebuild a formula for growth by a fixed percentage from paper folds. Find out how long it takes a larger daily gain to close a gap in the totals.
- Compare regular deposits with reinvested interest and identify when the balances first differ.

## Prerequisites

Multiplication is enough to start. For a reminder of why daily observations matter, revisit [what averages hide](02-statistics-judgment.md). For $2×2×2=8$ we write $2^3=8$. Likewise, $10^2$ means $10×10$. Estimated reading time: 16 minutes.

## Opening

Take a sheet of paper. Fold the whole stack in half each time. Count two, four and then eight layers. Assume the layers have equal thickness with no gaps or compression. Thickness then grows in step with the number of layers.

> **Stop and Think**: Start with paper 0.1 mm thick. Suppose each fold exactly doubles the thickness. How many folds would first reach 40 cm? Use one unit throughout.

One centimeter is ten millimeters, so 40 cm is 400 mm. You need 400 ÷ 0.1 = 4,000 layers. Count the original sheet as fold zero and double at each step.

| Folds | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Layers | 1 | 2 | 4 | 8 | 16 | 32 | 64 |

Keep going through 128, 256, 512, 1,024, 2,048 and 4,096 layers. Fold 11 gives only 2,048 layers. Fold 12 gives 4,096. Multiply by the thickness of one layer to get 4,096 × 0.1 = 409.6 mm.

**What did you just discover?** Each round doubles the layers already present. Twelve is the answer in the ideal model. The size of the sheet and the difficulty of bending it limit real folds.

Try a new target. The height announced in 2020 for the snow summit of Everest was 8,848.86 meters. Guess how many ideal folds would take our stack past that height. Write the guess down.

> **Stop and Think**: The target is 8,848.86 meters. After 26 folds there are 67,108,864 layers. How many more doublings do you need?

One layer measures 0.1 mm or 0.0001 meter. Fold 26 gives 67,108,864 × 0.0001 = 6,710.8864 meters. Double that to get 13,421.7728 meters.

**What did you just discover?** Fold 26 falls short by over two thousand meters. Fold 27 passes the target. Since the stack keeps growing, check both neighboring rounds to identify the first crossing.

> Recall the two classes. Write down two sets of scores with the same mean and different minima. How many rules could fit the first two daily counts of new leaves, 1 and 2?

## Historical Context

In Chapter 1 of his 1798 essay, Malthus compared two patterns. His hypothesis was that an unchecked population would grow by a fixed proportion while the means of subsistence would grow by a fixed amount. He treated limited food as a check on population growth. Drop the word “unchecked” and a conditional argument starts to sound like a forecast.

How could a limit enter the calculation? In an equation Verhulst proposed in 1838, the growth rate per person falls as population rises. As a population approaches the limit from below, growth slows toward zero. This is called logistic growth.

Try an invented rule. At 100 residents the town is gaining 10 people per hundred per year. For each extra hundred residents, take two off that rate per hundred. Is the town growing more slowly at 200? At what size would the rate be zero?

<details><summary>Go from the rate per hundred to the whole town</summary>

At 200, each hundred gains only eight a year, but the town gains 2 × 8 = 16, faster than ten. Five steps of two take ten down to zero, at 100 + 5 × 100 = 600 residents. These are rates at particular moments. They change as the population changes.

</details>

In 1972, *The Limits to Growth* used computer simulations to explore interactions between population, resources and other factors. Changing assumptions produced different scenarios. When reading a simulation, ask which quantities stay fixed and which can change.

```mermaid
timeline
    title A Brief History of Growth Thinking
    1798 : Malthus, Essay on Population
    1838 : Verhulst proposes logistic growth
    1972 : The Limits to Growth published
    2008 : Meadows, Thinking in Systems
```

For the plant in our pot, are we tracking the number of new leaves each day or all the leaves already there? Settle what to count before trying to distinguish growth rules.

## Core Concepts

### Linear Growth Adds the Same Amount Each Period

Start with 100 dollars and deposit 10 each day without interest. Over three days you see 110, 120 and 130. Subtract 120 from 130 and 110 from 120. Each difference is 10. By day t you have made t deposits, so the balance is $100+10t$. Adding a fixed amount each day gives a straight line on a graph. This is linear growth.

Return to the daily count of new leaves. Adding one gives 1, 2, 3. Doubling gives 1, 2, 4. Both rules fit the first two observations. If day three brings four new leaves, that rules out the first pattern. Yet another rule fits 1, 2, 4. Increase the daily count by one, then two, then three. When would that rule and doubling disagree?

On day four the new rule predicts 4 + 3 = 7 leaves. Doubling predicts 4 × 2 = 8. Two predictions tell you what to count tomorrow.

### Exponential Growth Multiplies by the Same Factor Each Period

Exponential growth repeats the same multiplication each period, exactly as paper folding doubles the thickness every time. Let us write down what you did:

Fold 0: thickness is $a$. Fold 1: thickness becomes $a \times 2$. Fold 2: $a \times 2 \times 2 = a \times 2^2$. Fold 3: $a \times 2^3$. ... Fold $t$: thickness is $a \times 2^t$.

Start at 100 and grow by 10% each period. The first step gives 100 + 100 × 0.1 = 100 × 1.1 = 110. The next gives 110 × 1.1 = 121. Factoring out the starting amount leaves one plus the growth rate. Replace 0.1 with a fixed rate $r$. Start at $a$ and multiply by $1+r$ for each of $t$ periods.

$$y=a(1+r)^t$$

Here $a$ is the starting amount, $r$ is the growth rate per period, and $t$ is the number of periods. For doubling, $r=1$ and the formula becomes $y=a\cdot 2^t$ — exactly the pattern you found while folding paper.

If you forget this formula, walk back through the paper folding and rebuild it: each time double the current thickness, and doubling $t$ times means multiplying by $2^t$.

Suppose a rival adds 12 a day. You start at 100 and grow by 10% daily. On which day do you first gain more than your rival? Are you ahead by then if you both started at 100? Keep going to find your first day ahead in total.

<details><summary>Check the daily gains</summary>

Your first three gains are 10, 11 and 12.1. On day three you have 121 + 12.1 = 133.1. Your rival has 100 + 3 × 12 = 136. You gained 0.1 more that day but still trail by 2.9.

On day four, 133.1 × 1.1 = 146.41 against 148. On day five, 146.41 × 1.1 = 161.051 against 160. On end-of-day totals, you first lead on day five.

Why must your daily gain eventually beat any fixed number? The total multiplies by 1.1 each day. A tenth of that total, your next gain, also multiplies by 1.1. Since the gain starts at 10, it rises by at least 10 × 0.1 = 1 each day. Keep adding at least one and you will pass any fixed number.

For any positive start and fixed positive rate, the first gain is positive. Each later gain exceeds the previous one by at least the first gain times the rate. That minimum increase is positive. Once your daily gain beats your rival’s, you close the gap by at least that first margin each day. Any finite lead will disappear given enough time and no cap.

What if both players start at zero and you keep multiplying by 1.1? A tenth of zero is still zero. A rival gaining 12 daily will stay ahead. You can set the multiplier, but dividing the zero gain by the zero start gives no growth rate.

</details>

What if the rate is positive every day but can change? You start at 1 point. A rival starts at 2 and gains 1 a day. Keep fractional points without rounding. Can you invent a rule that leaves you behind forever? Write the first three scores and explain why it works every day after that.

<details><summary>One hint if you need it</summary>

If you gain the same number of points each day, is the percentage gain always the same?

</details>

<details><summary>Compare your rule with this one</summary>

Add half a point a day. You have 1.5, 2, then 2.5. Your rival has 3, 4, then 5. The gap widens by half a point each day. Your rate changes from 0.5 ÷ 1 = 50% to 0.5 ÷ 1.5 = 1/3. It stays positive because half a point divided by any positive score is positive.

</details>

Start over. Your rival stays at 2. You start at 1 and gain points every day. Must you reach 2? Give a reason that still works after day three.

<details><summary>Check a second rule</summary>

Each day, close half the gap to 2. From 1 you reach 1.5, then 1.75, then 1.875. If any gap remained yesterday, you gain something today and half the gap still remains. The rate is 50% on day one and 0.25 ÷ 1.5 = 1/6 on day two.

</details>

Play once more. Your rival starts at 2 and adds 1 a day. You start at 1. Your daily rate can vary but never drops below 10%. Must you take the lead?

<details><summary>Compare the scores day by day</summary>

Start a third player at 1 point with a steady 10% rate. If you were at least level yesterday and your multiplier today is at least as large, you stay at least level. That player will pass the rival who adds 1 a day. By then, you will have passed that rival too.

</details>

### When does doubling take the lead?

Both plans start at 1. A adds 100 each day. B doubles. Record the totals each evening. On what day does B first lead? Compare the daily gains, then check the gap in the totals.

On day zero they tie at 1. On day one the totals are 101 and 2. After t days, A has $y=1+100t$ and B has $y=2^t$. Try it on paper until B pulls ahead. Then check the table.

| Day $t$ | Linear (add 100/day) | Exponential (double/day) |
| --- | --- | --- |
| 1 | 101 | 2 |
| 5 | 501 | 32 |
| 9 | 901 | 512 |
| 10 | 1001 | 1024 |
| 20 | 2001 | 1048576 |

On day 10 the totals are 1001 and 1024. By day 20 they are 2001 and 1,048,576. The table skips several days. How can we tell whether day 10 was really the first time B led?

On day nine B trails by 901−512 = 389. The next day B gains 512 while A adds 100. B closes the gap by 412 and takes a lead of 23.

B gains only 64 on day seven and 128 on day eight. So the gap widens for seven days and then starts to shrink. Since B still trails on day nine, it cannot have led earlier.

![From a start of one, adding 100 leads doubling by 901 to 512 on day nine, then trails 1001 to 1024 on day ten](../../images/exponential-growth.svg)

Read days t across and totals y up. Blue circles mark A and orange squares mark B. Both start at 1, which looks close to zero. Lines connect the daily readings. Use the dots to decide who leads. Change the scale if needed and extend the graph one more day. A adds 100. How much does B add?

B ends day ten at 1,024 and doubles on day eleven, gaining 1,024 in a single day. Suppose a bank balance rises each day. Does that tell you which rule it follows?

### Does the interest earn interest too?

Consider two imaginary accounts. Start with 100 dollars and add 10 each period without interest. The balances are 110 and 120. Now start over and leave the money alone at 10% interest per period. Keep the interest in the account. The first balance is again 110. The next interest payment is 110 × 10% = 11, giving 121. That extra dollar comes from earning interest on interest. This is [compounding](../mental_models.md#compounding-compounding-and-accumulation). You cannot infer compounding from 110 and 121 alone. Deposits of 10 and then 11 without interest would give the same balances.

Now try the target of 200 from the last chapter. After two periods the balances already differ, 120 and 121. Adding 10 each time takes ten periods to gain 100. Starting at 121, keep multiplying by 1.1 without rounding along the way. At the end of period seven the balance is about 194.87 and at the end of period eight about 214.36. It reaches or passes 200 two periods sooner.

Suppose the area covered by pond plants doubles each day until the pond fills. Half on day 10 becomes full on day 11. With only the photo from day 10, daily doubling still needs checking. Which other day’s photo would help you check it?

If you can get the photo from day nine, doubling predicts a quarter of the pond covered. A match tells you the rule fits that pair of days. Will the same rule hold through day eleven?

## Common Misconceptions

**Misconception 1: Growth is the same every day, so the total rises in a straight line.**

If “the same” means ten dollars a day, the graph is a line. If it means 10% a day, the first two gains are ten and eleven dollars. Drawing ten for day two leaves out the dollar earned on yesterday’s interest.

<a id="pond-clock"></a>

Draw two ponds as 16 × 16 grids. Shade 47 squares in each to mark the duckweed. Has the same fraction of the time to fill the pond elapsed in both? Write a guess beside each picture. What other part of the record might help?

<details><summary>Compare two ponds and check what you estimated</summary>

In 1979 Wagenaar and Timmers simulated duckweed filling a pond on a screen. People watched squares appear. When the display stopped, they estimated what fraction of the filling time had passed.

In Experiment 1 the authors compared two growth settings. Both stopped at a reported 47 squares, or 47 ÷ 256 ≈ 18.4% of the area. But 50% of the time had passed in one and about 67% in the other. The mean marks for elapsed time were 41% and 50% respectively. A snapshot leaves out the growth leading up to it.

On average people underestimated growth in some conditions of Experiment 1 and overestimated it in another. Look back at your guess about the folds. Which way did your estimate miss, if at all?

</details>

**Misconception 2. Any accumulation counts as compounding.**

Ten pages a day add up to fifty pages in five days. Yesterday’s pages do not produce new pages. To look for a reinforcing loop, as in Meadows’s *Thinking in Systems*, ask how earlier gains might help produce later ones. Learning new words might speed up reading. Time yourself on a fresh passage of similar difficulty and check how much you understood.

We can build the same arithmetic outside a bank. You show a design to one person. Each round, everyone who has seen it shows it to one new person. Count the audience, leaving yourself out. If all the new people are distinct, the count goes from 1 to 2 to 4. If in round three everyone shows it to the same newcomer, the total goes from 4 to 5. Can you still count on doubling?

## Examples

Try a game that allows fractional points. Start with one point and add 1% of each day’s starting balance without rounding. After two days you have $1.01×1.01=1.0201$ points. After 365 days you have $1.01^{365}≈37.8$. Adding 1% of the original point each day gives a fixed increment of 0.01, so you finish with $1+365×0.01=1+3.65=4.65$ points.

Compare the scores at 30 days. Starting at 1 and multiplying by 1.01 thirty times gives about 1.348. Adding 0.01 each day gives 1.30. The difference is less than 0.05 points. By day 365 the first score is about 8.1 times the second.

## A Word from the Author

I like to write the condition beside my prediction. “The pond will be full tomorrow if the covered area doubles again.” If I find only three quarters covered, I need to check the doubling assumption and whether I measured the same patch of water both days. Writing the prediction a day earlier gives me a chance to check the rule.

## Practical Takeaways

Turn “improve 1% a day” into a record you could check. In the first box say what you count. Suppose you can copy 100 words correctly in ten minutes. At that rate of improvement, after 30 days you should manage about 135 in the same time. What if you add only one word a day? In 30 days check the record against both predictions, 135 and 130.

Use the second box to describe a check. Pick fresh text with a similar share of unfamiliar words. Keep the time fixed and exclude errors. Leave the last box for the result. If speed rises along with mistakes, count again using the original standard. Before projecting a year ahead, ask how long speed and accuracy could keep up.

## Summary & Next Steps

To check for a fixed addition, compare consecutive differences. To check for a fixed multiplier, compare ratios of consecutive nonzero terms.

Divide the next term by the previous one. Try 3, 6, 0, 0. First you multiply by 2. What is zero divided by six? Skipping every pair containing zero would hide that twice six cannot be zero. When the previous term is zero, test by multiplication. Can any multiplier turn zero into 1?

Next, work backward from a target. Given the start and the growth rate, how many rounds will it take to get there?

## Cross-Path Connections

Follow the interest back into the balance in [Systems and Feedback](../nature/01-systems-and-feedback.md). In [Financial Cycles](../society/08-financial-cycles.md), what happens if the rate changes? Take the copying card to [Motivation, Goals and Habits](../life/02-motivation-goals-and-habits.md) and [Learning from Experience](../life/04-learning-from-experience.md). Separate doing the exercise from doing it better.

## Reinvent It Yourself

Close the book. Work out the answers on paper before looking at the reference points. No score. If you cannot answer, flip back and reread.

1. On day 10 plants cover half a pond. Does that observation tell you when the pond will be covered? Predict a date under each of two possible growth rules.
2. Use $y=a(1+r)^t$ to estimate: 1000 dollars growing at 10% per year for 10 years becomes about how much? Then point out how this differs from "add 100 dollars each year."

**Try a new case** Team A starts with 12 badges and gains 6 per round. Team B starts with 2 and doubles each round. When does B first lead? Give your reasoning and mark how sure you are.

<details><summary>Reference points</summary>

- Question 1: Start on day 10. If the covered area doubles daily, the pond fills on day 11. If plants cover an extra quarter of the pond each day, coverage reaches three quarters on day 11 and the whole pond on day 12.
- Question 2: $1000\times1.1^{10}\approx2594$ dollars. The linear plan gives 2000 dollars. The difference comes from growth acting on a larger and larger base.

**Check and retry** Count the start as round zero. A has 12, 18, 24, 30, 36, 42 and B has 2, 4, 8, 16, 32, 64. B first leads in round five. Check the initial count if you chose four. Try B starting at 3. It has 24 in round three and wins in round four with 48.

</details>

**Try again** Model each fold as doubling the number of layers in a stack of thin sheets. At eight layers remove four, then fold the rest twice. How many layers remain? What if you can only remove four at the end?

<details><summary>Check the second attempt</summary>

Eight drops to four, then doubles to eight and sixteen. The missing four would also have doubled twice. Subtracting four at the end would miss that effect. Wait until the end and 8 × 2 × 2 gives 32. Removing four then leaves 28 layers. To finish with sixteen you would have to remove sixteen at the end.

</details>

---

**Thinking moves you practiced in this chapter**: Guess first, then verify + push to the extreme

Replace doubling with adding one layer per round. When do the answers first differ?

---

When you are ready, mark your progress in your copy of the [learning checklist](../learning_path.md). If you are stuck, follow the prerequisite chain back and review, then come back.
