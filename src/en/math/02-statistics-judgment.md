---
title: "Statistics: From Averages to Judgment"
path: math
lang: en
difficulty: foundational
order: 2
prerequisites:
  - 01-probability-intuition.md
estimated_read_minutes: 20
concepts:
  - descriptive-statistics
  - base-rates
assessment_points:
  - interpret-spread
  - spot-base-rate-error
models:
  - probabilistic-thinking
values:
  - critical-thinking
  - prudence
self_check: true
misconceptions:
  - "Same average means the two datasets are the same"
  - "Seeing a result makes you forget the base rate"
sources:
  - "An ontological analysis of medical Bayesian indicators of performance. https://pmc.ncbi.nlm.nih.gov/articles/PMC5209884/"
  - "Stanford Encyclopedia of Philosophy, Decision Theory. https://plato.stanford.edu/entries/decision-theory/"
  - "Krieger, Who and What Is a “Population”? https://pmc.ncbi.nlm.nih.gov/articles/PMC3530737/"
  - "J. Graunt, Observations, ch. XI §§4–7. Institute of Actuaries reprint, pp. 11, 45. https://www.actuaries.org.uk/system/files/documents/pdf/0001-0061.pdf#page=45"
  - "OpenStax, Introductory Business Statistics 2e §1.4. https://openstax.org/books/introductory-business-statistics-2e/pages/1-4-experimental-design-and-ethics"
  - "OpenStax, Introductory Statistics 2e §2.7. https://openstax.org/books/introductory-statistics-2e/pages/2-7-measures-of-the-spread-of-the-data"
  - "OpenStax, Principles of Data Science §3.4. https://openstax.org/books/principles-data-science/pages/3-4-probability-theory"
  - "Galton (1886), Regression towards Mediocrity in Hereditary Stature. https://pdf.galton.org/essays/1880-1889/galton-1886-jaigi-regression-stature.pdf"
  - "Gigerenzer & Hoffrage (1995), How to Improve Bayesian Reasoning Without Instruction. https://pure.mpg.de/rest/items/item_2543495_7/component/file_2562163/content"
  - "Fisher (1925), Statistical Methods for Research Workers, introduction via MacTutor. https://mathshistory.st-andrews.ac.uk/Extras/Fisher_Statistical_Methods/"
  - "Gigerenzer, Reckoning with Risk (2002)"
  - "Taleb, The Black Swan (2007)"
  - "Graunt, J. (1662). Natural and Political Observations upon the Bills of Mortality."
---

# Statistics: From Averages to Judgment

## Who This Is For

A company with 100 workers reports an average monthly wage of 8,000 yuan. Can you work out the total payroll for that month? How many workers earn less than 6,000 yuan? This chapter is for anyone who wants to know why the same figure answers only one of those questions.

## What You Will Learn

When someone uses a number to make a case, you will be able to do three things.

- Build two sets of data with the same mean and find a cutoff that reverses a comparison.
- Tell the share who test positive among people with a condition from the share who have it among people who test positive.
- Practice prudence by asking how the values are spread out and how common the event was to begin with.

## Prerequisites

Read [Probability: From Intuition to Counting](01-probability-intuition.md) first. If you can write 1% as one in a hundred, you can start. Estimated reading time: 20 minutes.

## Opening

Two classes sit the same exam worth 100 points. It takes 60 to pass. Both classes average 70. As principal you need a workbook for each student who fell short. Will both classes need the same number of books?

> **Stop and Think**: Two groups of three each average 70. Write six scores so everyone in the first group scores at least 60 and someone in the second scores below 60. What are the totals?

Try 65, 70, 75 and 40, 70, 100. Each group totals 210. Divide by 3 to get 70. Subtract the lowest score from the highest and you get 10 in one group and 60 in the other.

**What did you just discover?** The count and mean recover the total but leave the spread unknown. For passing rates you need more of the distribution.

Write the scores on two sets of three slips. Choose a set and draw one slip at random, each equally likely. Want to be sure of a passing score? All three slips in the first set qualify. Want at least 90? Only the second set gives you a chance, one in three. Your choice depends on the goal.

Suppose you switch classes next week. Would joining the first group guarantee a pass? The six scores only tell us who passed this time. The groups may have started at different levels. Someone may have slept badly.

To compare two teaching methods, give everyone the same starting test. Draw lots to assign each student to one method. Decide in advance to compare average gains. Give both groups equal practice time, then use the same new test for everyone. Drawing lots is called random assignment. It helps avoid picking students by skill, though in a small group the strongest students may still end up together by chance.

> Recall the last chapter. Do two coin flips guarantee one head and one tail? Check how far apart the two groups started, even after drawing lots.

## Historical Context

In 1662 John Graunt used London’s bills of mortality to estimate the population. In some parishes inside the walls, about three people died each year per eleven families. Suppose this rate held throughout London. With about 13,000 deaths in a year, how many families would you estimate? Would two deaths in one family count as two families?

<details><summary>Try the death records first, then unfold the map</summary>

Start small. Fifteen deaths give 15 ÷ 3 = 5 groups of eleven, or 55 families. The numerator counts deaths. Two in one family still leave one family bereaved.

Across London, 13,000 ÷ 3 × 11 gives about 47,667 families. Graunt used roughly 48,000. At eight people per family, that gives about 384,000 residents. This was an estimate.

From a map he estimated 11,880 families inside the walls. About 3,200 people died there each year, roughly a quarter of the total. He took that to be the share of families as well. Multiplying 11,880 by four gives 47,520. The two estimates are close. If deaths per family were higher inside the walls than outside, which way could both estimates be off?

</details>

<a id="two-towns"></a>

Draw a small town. The map shows only the eleven families inside the walls. Three people died inside and three outside this year. Estimate the total families both ways. Can you draw two towns that fit these records but have different totals? Which single question could distinguish them?

<details><summary>Compare the two maps</summary>

Six deaths at three per eleven suggest 22 families. Half the deaths were inside, so the map method doubles eleven and gives 22 too. Both take half the deaths to mean half the families.

With eleven outside, both estimates work. With 33 outside, there are 11 + 33 = 44 families. Outside, only one person per eleven families died on average. Try asking whether a twelfth family lives outside.

</details>

In his 1886 study of 205 pairs of parents and their adult children, Galton multiplied female heights by 1.08, a factor he chose for these data. He grouped families by the average adjusted height of the parents.

In Table I, pick the two parent groups marked 70.5 and 65.5 inches. Line up the adult children in each group by height and take the middle height, averaging the middle two if the line has an even number of people. This is the median. The table estimates the two medians from grouped data at 69.5 and 66.7 inches respectively. Mark all four points on a number line. How does the gap change between generations? Can you pin down one child’s height?

<details><summary>Measure the gaps on the number line</summary>

The marks for the parent groups are 70.5 − 65.5 = 5 inches apart. The two medians for their adult children are 69.5 − 66.7 = 2.8 inches apart. Both moved toward the centre. The trend Galton saw across the table is called regression toward the mean. An individual child could still grow taller than both parents.

</details>

You are drawing a chart from Table I. Page 247 mentions 930 adult children. On the next page the counts of children by group are 4, 19, 43, 68, 183, 219, 211, 78, 66, 23 and 14. Draft a caption. Can you account for each number you use?

<details><summary>Check the caption against the table</summary>

The first five groups total 317 children and the last six total 611. Adding them gives 317 + 611 = 928, matching the total printed at the foot of Table I. Try “Table I lists 928 adult children from 205 families.” That is two fewer than on the preceding page. These pages alone cannot tell us whether there was a printing error or a difference in who was counted.

</details>

```mermaid
timeline
    title A Brief History of Statistical Thinking
    1662 : Graunt's observations on population statistics
    1835 : Quetelet’s book popularizes the average man
    1886 : Galton publishes his study of regression in height
    1925 : Fisher publishes Statistical Methods for Research Workers
    1954 : Savage publishes The Foundations of Statistics
    1995 : Gigerenzer and Hoffrage compare probability and frequency formats
```

From houses to residents, from parents to children, the same questions arise. Where did the numbers come from? Who is the question about?

## Core Concepts

Go back to the wage report. Assume that 8,000 is exact and the head count and pay cover the same month. If all the pay slips were lost, which numbers could we recover?

### The Average Is a Compression

Think of 65, 70 and 75 as three piles of counters. Move five counters from the largest pile to the smallest. Now the piles match. You could also pool the counters and divide them equally. You get 65 + 70 + 75 = 210 and 210 ÷ 3 = 70. Both methods keep the total intact.

The equal share is the arithmetic mean, or mean for short. Let n be the number of values, at least one. Write $x_1$ for the first value, $x_n$ for the last and $\bar{x}$ for the mean. Pooling and then dividing gives

$$\bar{x}=\frac{x_1+x_2+\cdots+x_n}{n}$$

If you forget this formula, pool the counters and share them out again. Run that move backward. Three equal piles of 70 make 210. A hundred equal shares of 8,000 yuan make 100 × 8,000 = 800,000 yuan.

Suppose everyone earns 8,000. Now move 3,000 from one person's pay to another's. Does the mean move? One person gets 5,000 and another gets 11,000. The payroll stays the same, yet the number earning less than 6,000 goes from zero to one.

The mean packs a hundred pay slips into one number. To make your own counterexample, keep the total fixed and move money between people.

### Same average, but how many fell below the cutoff?

Two new groups of five average 70 each. Their top scores are 72 and 100. Each student below 60 gets one workbook. Write an order for each group. Which amounts can you guarantee? Show two possible lists of scores wherever you are unsure.

Spread tells us how far apart the scores are. Compare 68, 69, 70, 71, 72 with 40, 60, 70, 80, 100. Both groups average 70. Which group has more scores below 60?

Circle the scores at each end. You get 72 − 68 = 4 and 100 − 40 = 60. What would happen if you counted scores below 75 instead?

The easiest measure is the range: the largest value minus the smallest:

$$R=x_{\max}-x_{\min}$$

The ranges are 4 and 60. Below 60, the counts are zero and one. Below 75, they are five and three. The scores stayed the same, yet changing the cutoff reversed the comparison.

If you forget this formula, walk back through the two classes' scores and rebuild it: largest minus smallest, and you see at a glance how wide the data stretches.

<details><summary>How many books can you order from the mean and maximum alone?</summary>

Each total is 70 × 5 = 350. Even four scores of 72 leave 350 − 4 × 72 = 62 for the fifth. Nobody in that group can fall below 60. In the second group transfer 20 points from 80 to 40. Both become 60. The total and maximum stay put, yet the order falls from one book to none.

</details>

Spread tells you what the data itself looks like. The base rate tells you what background to use when reading a new piece of evidence.

### The Base Rate Is the First Question to Ask

Imagine a screening test. Each person gets one result, positive or negative. Of those who test positive, what fraction have the condition? The numbers here are invented for practice. They cannot tell you what an actual test result means for you.

> **Stop and Think**: A leaflet says “99% accurate.” Can that one number tell you what fraction of people with a positive result have the condition? What counts are missing?

Let's build a record that lets us check the claim. Suppose 1 in 1,000 people has the condition. Add two separate assumptions. The test flags 99% of those who have it and 1% of those who do not.

In a group of 100,000, there are 100 people with the condition. Expect 100 × 99% = 99 true positives. Among the other 99,900 people, expect 99,900 × 1% = 999 false positives. That gives 99 + 999 = 1,098 expected positive results in all.

Subtract positives from each row total. The test misses 100 − 99 = 1 person with the condition. There are 99,900 − 999 = 98,901 true negatives. Here are the expected counts. Try answering our question using only the positive column.

| Condition | Positive | Negative | Total |
|---|---:|---:|---:|
| Present | 99 | 1 | 100 |
| Absent | 999 | 98,901 | 99,900 |
| Total | 1,098 | 98,902 | 100,000 |

**What did you just discover?** Under these assumptions, 99 ÷ 1,098 ≈ 9% of those testing positive have the condition, about one in eleven. The proportion with the condition before testing is the base rate. Probabilistic thinking starts here by naming the group behind each percentage.

Write both counts as shares of the same 100,000 people. True positives account for 1/1,000 × 99% = 99/100,000. All positives account for 1,098/100,000. Divide the first share by the second. Multiplying top and bottom by 100,000 gives 99/1,098 again.

The right side of the vertical bar names the group we count within. The left side names the outcome. Here the condition has positive probability, so we can speak of the chance of a positive test among those who have it. When the probability of a positive result is greater than zero, that same division gives Bayes’ rule.

$$P(\text{disease}\mid\text{positive})=\frac{P(\text{positive}\mid\text{disease})\times P(\text{disease})}{P(\text{positive})}$$

If you forget this formula, split 100,000 people into two rows and work out the true and false positives. Read down the positive column. The numerator is 99 and the denominator has to include the other 999 too.

Here the 1% applies to 99,900 people. Writing out counts along both branches gives a format called natural frequencies. In experiments reported in 1995, Gigerenzer and Hoffrage found that this format helped participants solve some probability problems. The counts here are invented for practice.

Would more people in your class get this problem right with counts? To test that hypothesis, imagine assigning each person one version at random. Keep the facts and time limit the same. Compare the share of correct answers in each group. Anyone who saw the solution first might remember the answer.

## Common Misconceptions

**Misconception 1: Same average means the two datasets are the same.**

Group A scored 50, 50, 65, 65, 95, 95. Group B scored 50, 50, 55, 85, 85, 95. Each total is 420, each mean is 70 and each range is 95−50 = 45. How many scores in each group fall below 60?

<details><summary>Check the counts and distances from the mean</summary>

Two in A and three in B. How can we include the distance of every score from the center? Subtract 70 from every score. For A we get −20, −20, −5, −5, 25 and 25. When we add them, −50 and 50 cancel out. This always happens with deviations from the mean. Six copies of the mean add up to the total score.

How could we keep the signs from canceling? One way is to multiply each difference by itself. For instance, (−20) × (−20) = 400 and 25 × 25 = 625. A gives 400 + 400 + 25 + 25 + 625 + 625 = 2,100. B gives 400 + 400 + 225 + 225 + 225 + 625 = 2,100.

Treat each group of six as the whole population. Divide each sum by six to get 350. This average squared distance from the mean is called the population variance. Even with equal variances, we still have to count scores below the pass mark.

</details>

<details><summary>How could you invent two sets like that?</summary>

Start afresh from A. Keep 50, 50 and 95 to fix the endpoints. The other three, 65, 65 and 95, total 225 and average 75. Reflect each across 75 on a number line. Which scores cross the pass mark?

<details><summary>Check the reflection</summary>

Both 65s are ten below 75. They become 85s. The 95 is twenty above 75. It becomes 55. Put the three fixed scores back and sort. Now you have B, with one fewer 95 and one more score below 60.

Why does the variance survive? The three scores still add to 225. Their distances from 75 are still 10, 10 and 20. But the whole group has mean 70, so we need one more step. The three squared distances from 70 used to add to 25 + 25 + 625 = 675. Now they add to 225 + 225 + 225 = 675.

</details>

Can you move the cutoff so more students fall short in A? A mark on the line passes. Find one such cutoff. Can you find them all?

<details><summary>Test both endpoints</summary>

Try 70. Four in A and three in B score below it. Set aside 50, 50 and 95 in both groups. They contribute equally at any cutoff. A can only have more failures if both 65s fail. Above 85, all three remaining scores in B fail. A has two against one in B exactly when the cutoff is greater than 65 and at most 85.

</details>

Make a fresh puzzle. Keep the three fixed scores. Change the other three to 60, 70 and 95 and use the same reflection to make a second list. Count how many fall below 60 in each. Give a friend only the means, ranges and variances. Can they tell which group has more passes? Check that all three summaries match.

<details><summary>Check the two new lists</summary>

The three scores still add to 225. Reflect them across 75 to get 90, 80 and 55. Two 50s fall short in one list. The other also has a 55. Each list totals 420, with 50 and 95 at the ends.

Take the squared distances from 70 for the three scores you changed. Before the reflection they add to 100 + 0 + 625 = 725. After it they add to 400 + 100 + 225 = 725. The three fixed scores add another 400 + 400 + 625 = 1,425 to each sum. Both variances are 2,150 divided by 6. They match each other, though they differ from 350 in the first puzzle.

</details>

</details>

**Misconception 2: Seeing a result makes you forget the base rate.**

“99% of people with the condition test positive.” Read across the first row. The fraction is 99/100, as assumed. “99% of people who test positive have the condition.” Read down the positive column. The fraction is 99/1,098, so this claim is false. Both fractions count the same 99 people.

## Examples

Take another group of 100,000 people. Hold the two test rates fixed and change the base rate to one in a hundred. Will more than half of those who test positive have the condition? Make a guess, then count both branches.

Now check the leaflet’s “99% accuracy” claim. Suppose accuracy means the share of everyone tested whose result was correct. How accurate was the test in each population?

<details><summary>Compare the two populations</summary>

Now 1,000 people have the condition. Expect 1,000 × 99% = 990 true positives. Among the remaining 99,000 people, expect 99,000 × 1% = 990 false positives.

The two counts match, so 990 ÷ (990 + 990) = 50%. The earlier result of about 9% and this result of 50% describe different populations. A positive result alone leaves out that background.

In the first table 99 + 98,901 = 99,000 results are correct. In the second group, 99,000 − 990 = 98,010 people without the condition get a negative result. That makes 990 + 98,010 = 99,000 correct results. Both tests are 99% accurate overall, yet the chance of having the condition after a positive result changes from about 9% to 50%.

If someone reports 9% both times, ask which group produced the original 999 false positives and how its size changed. We held the detection and false positive rates fixed for this exercise. In practice both can change with the population.

</details>

### Could ten missing results change the conclusion?

In a [reading survey](../philosophy/03-evidence-and-science.md), eight of ten readers at the follow-up improved, compared with twenty of forty others. Now the original list turns up. Twenty enrolled in reading. Everyone in the other group returned. Complete two possible records that give opposite rankings.

| Case | Absent readers who improved | Reading group | Others |
|---|---:|---:|---:|
| Readers behind | ? | (8 + ?)/20 | 20/40 |
| Readers ahead | ? | (8 + ?)/20 | 20/40 |

<details><summary>Complete two possible records</summary>

Among those present the rates are 8/10 = 80% and 20/40 = 50%. For all enrolled readers, use twenty in the denominator. If none of the ten absent readers improved, 8/20 = 40% puts readers behind. If all ten improved, (8 + 10)/20 = 90% puts them ahead.

What makes a tie? Half of twenty is ten. Eight are known, so two more would do it. With three more, 11/20 = 55% puts readers ahead. The list tells you who was absent. It cannot turn ten blanks into zeros. Even a complete count leaves open who chose to join.

</details>

### What can four time slips tell you? {#lunch-log}

Back at the [lunch counter](../world_logic.md#the-minimal-kernel-five-invariants-and-one-growth-loop), a line shrinks from twelve people to eight. On another day a fresh group of twelve join together. Start the clock as they join. Nobody gives up or changes lines. Everyone eventually gets lunch. Trays can arrive in batches, so several people can collect lunch at the same time.

Ten minutes in, the school paper needs an update. Four students have handed in their slips. They waited 1, 2, 3 and 6 minutes. The other eight are still waiting. Chen calculates (1 + 2 + 3 + 6) ÷ 4 = 3 and writes, “These twelve students waited only three minutes on average.”

Edit that sentence. The editor wants a claim about all twelve. Which of the next two sentences can you already defend? Which would you hold back? Feel free to challenge both.

- The final average wait for all twelve will exceed seven minutes.
- The final average wait for all twelve will exceed ten minutes.

<details><summary>Add up the time already spent waiting</summary>

Three minutes describes the four who returned their slips. Together they waited 12 minutes. Each of the eight still in line has waited ten minutes, at least 8 × 10 = 80 minutes in all. The group has already spent 12 + 80 = 92 minutes waiting.

An average of seven would mean a total of 12 × 7 = 84 minutes. Since 92 already exceeds 84, the first sentence holds even if lunch arrives right now.

What about the second? Let the other eight get lunch at minute 12. The total is 12 + 8 × 12 = 108 minutes and the average is 108 ÷ 12 = 9 minutes. Move that batch to minute 15. Now the total is 12 + 8 × 15 = 132 minutes and the average is 132 ÷ 12 = 11 minutes. Both endings fit the records available at the deadline.

</details>

Move the deadline up to minute eight. Keep the same four slips. The other eight students are still waiting at that point. Must the final average still exceed seven minutes? Give the editor a record that can be checked person by person.

<details><summary>Test your earlier judgment with another record</summary>

The first four still wait 1, 2, 3 and 6 minutes. Let the last eight get lunch at minute 9. The total is 12 + 8 × 9 = 84 minutes, exactly seven per person. One such record defeats “must exceed.” If that batch instead arrives at minute 12, the average will exceed seven again.

</details>

Make a small form for the next shift. Hand it over without instructions. Can someone use it to tell “still waiting” from “waited zero minutes”? Try the two deadlines separately. If the next person drops everyone without a slip, which field would you change so they can catch the omission? Keep the first misreading and the result of the next trial. If nobody has tried it yet, mark the test as pending.

## A Word from the Author

Our reading club wants a poster saying “Among those who came back for the follow-up, 80% improved.” Would you let me leave out “among those who came back for the follow-up”? Those few words keep the records of ten people from speaking for all twenty. A moving story about one student's progress would leave us unable to work out even that 80%. Sometimes practicing prudence takes only that much ink.

## Practical Takeaways

Make a three-card explanation of the wage report. On one card, work out the payroll. On another, sketch two possible distributions and mark the 6,000-yuan line. On the last, write one sentence about the information needed to count people below the line.

When you see an average, ask how spread out the values are and which cutoff would change your decision. When you see an alert, ask how common the event was to begin with and how large a group could produce false alarms.

## Summary & Next Steps

The mean tells you where the center lies. Spread tells you how far apart the values are. To judge risk, name the outcome you worry about and count how often it occurred. To interpret a test result, check the base rate too.

Two records start at 100 and reach 110 on day one. One adds 10 a day. The other grows by 10% a day. Which will reach 200 first? In the next chapter, try telling them apart on day two.

## Cross-Path Connections

Take the reading club poster to [Information, Media and Networks](../society/07-information-media-and-networks.md). Which words might disappear when someone shares it? In [Models and Uncertainty](../nature/07-models-and-uncertainty.md), ask which assumption behind the 9% you would check before applying the result to another group.

## Reinvent It Yourself

Close the book. Before reading on, answer these two questions in your own words. No score. If you cannot answer, flip back and reread.

1. Two groups have the same mean income. What would you calculate to compare the spread within each group? What might that measure miss?
2. After a positive test result, why should you ask "how common is this disease?" first? Tell the story in your own words.

**Try a new case** Two printers waste 1, 2, 6 and 3, 3, 3 pages in three runs each. A run must be repeated if waste exceeds four pages. Which record favors fewer repeats? Why? Before checking, rate your confidence.

<details><summary>Reference points</summary>

- Question 1: Try the range, the highest income minus the lowest. In thousands, both 1, 3, 3, 5 and 1, 1, 5, 5 have mean 3 and range 4. Only the first group has anyone earning the mean.
- Question 2: Under the stated assumptions, expect 99 true positives and 999 false positives per 100,000 people. When the condition is rare, even a 1% false positive rate can yield more false positives than true ones. For another test, check both its detection rate and its false positive rate.

**Check and retry** Both average 9 ÷ 3 = 3 pages. The first needs one repeat and the second none. If you stopped at the means, count runs above the cutoff. Try a cutoff of two. The counts become one and three.

</details>

**Try again** A prints three batches of 100 and B three of 300. Each wastes nine sheets overall. Do they waste the same number per hundred? Repeat a batch if and only if it wastes more than four sheets. Keep B’s totals fixed. Can two of its batches each waste more than four sheets? Give a record with as many repeats as possible.

<details><summary>Check the second attempt</summary>

A wastes nine out of 300 sheets, or three per hundred. B wastes nine out of 900, or one per hundred. Equal totals hide the difference.

Two batches over the cutoff would waste at least 5 + 5 = 10 sheets. B has only nine, so at most one batch needs a repeat. The record 0, 4, 5 achieves that maximum. With 3, 3, 3 there are no repeats. Both records waste one sheet per hundred.

</details>

---

**Thinking moves you practiced in this chapter**: Guess first, then verify + uncover hidden assumptions

Write two sets of three scores with equal means and different minima. What question does the mean leave unanswered?

---

When you are ready, mark your progress in your copy of the [learning checklist](../learning_path.md). If you are stuck, follow the prerequisite chain back and review, then come back.
