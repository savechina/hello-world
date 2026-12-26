---
title: "Statistics: From Averages to Judgment"
path: math
lang: en
difficulty: foundational
order: 2
prerequisites:
  - 01-probability-intuition.md
estimated_read_minutes: 11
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
  - "Gigerenzer, Reckoning with Risk (2002)"
  - "Taleb, The Black Swan (2007)"
  - "Graunt, J. (1662). Natural and Political Observations upon the Bills of Mortality."
---

# Statistics: From Averages to Judgment

## Who This Is For

If you have seen a headline about "average salary" or have ever been persuaded by a single average, this chapter is for you. It does not require any advanced statistics. Knowing how to calculate an average is enough. What we will do is direct: learn to look one step beyond the average, and so avoid being fooled one more time.

## What You Will Learn

By the end of this chapter, you will be able to judge a statistical claim with three questions: where is the center, how wide is the spread, and what is the base rate?

- Explain why an average alone hides the spread that carries risk.
- Ask for the base rate before letting a test result or vivid case dominate your judgment.
- Turn "prudence" into two repeatable questions about spread and background frequency.

## Prerequisites

Read the previous chapter, [Probability: From Intuition to Counting](01-probability-intuition.md). Knowing how to calculate an average is enough. You have seen how to compute averages and variance in early math; this chapter shows you what hides behind the average. Estimated reading time: 11 minutes.

## Opening

Two classes take the same exam. Both have an average score of 70. If you are the principal and hear this report, would you say the two classes are the same?

> **Stop and Think**: Both classes average 70. Do you think the two classes are alike? If you had to pick a class, would you choose at random? Answer from intuition before reading on.

Does the same average mean the two classes are alike? Now look at the actual situation. One class clusters around 70, with most students between 65 and 75. The other class stretches from 40 to 100, with plenty of scores at both ends.

**What did you just discover?** The average squashed both classes into the same number and dropped the biggest difference between them. That dropped difference is how spread out the data is.

Back to the "pick a class" choice: if your goal is stability and low risk, the class clustered around the mean fits better; if your goal is keeping a chance at the top score while accepting lows, the spread-out class gives you more variance. The same average does not mean the same choice — math does not decide your preference for you; it reminds you to say whether you care about stability or opportunity first, then use the data to judge which class fits your goal.

In the last chapter, we used frequency to show that probability describes long-run patterns. This chapter asks: two datasets with the exact same average can hide two very different realities.

> Recall: The last chapter said frequency stabilizes near probability. So do two datasets with the same average really look the same?

## Historical Context

Statistics as a craft did not start by caring about individuals. It served populations and taxes. In 1662, John Graunt studied London's bills of mortality. He used those records to estimate the city's total population — one of the earliest attempts to use data to measure a city's size (Graunt, J., 1662, *Natural and Political Observations upon the Bills of Mortality*).

By the nineteenth century, Galton studied the heredity of height and found that tall parents tend to have children somewhat shorter than themselves, while short parents tend to have children somewhat taller. He called this regression toward the mean. This turned statistics from bookkeeping for governments into finding patterns in data. Later, Fisher and others established experimental design and statistical inference as standard tools of science, and statistics gradually became what we know today.

```mermaid
timeline
    title A Brief History of Statistical Thinking
    1662 : Graunt's observations on population statistics
    1835 : Quetelet proposes the average man
    1886 : Galton discovers regression to the mean
    1925 : Fisher establishes experimental statistics
    1954 : Savage writes the foundations of statistical decision
    1995 : Gigerenzer and Hoffrage revisit base rates
```

The questions this history left behind are what we now work through.

## Core Concepts

Before discussing how to judge, let us be clear about the average itself, because most misunderstandings come from how it is used.

### The Average Is a Compression

An average compresses a whole dataset into one number and hides how spread out the values are. Think back to the two classes. What information did the average of 70 squeeze out? You already sensed it — it dropped how spread out the data is.

You already know how to compute an average: add up all the numbers, then divide by the count. What you just did was compress a pile of data into one number:

$$\bar{x}=\frac{x_1+x_2+\cdots+x_n}{n}$$

If you forget this formula, walk back through the two classes and rebuild it: combine everyone's score into one representative value. The benefit is it is easy to remember. The cost is lost information.

What got dropped is exactly how spread out the data is. One dataset might cluster tightly around the average; another might be split sky and earth. Compressed into the same average, these two situations look identical.

The average compresses data to one point, but knowing where the center is is not enough — you also need to know how spread out the data is.

### Spread Is the Risk

Spread measures how far apart the data points fall, and that distance is where risk lives. Look at two datasets: the first is 68, 69, 70, 71, 72; the second is 40, 60, 70, 80, 100. Both average 70, but their spread is worlds apart.

The easiest measure is the range: the largest value minus the smallest:

$$R=x_{\max}-x_{\min}$$

The first group has a range of 4; the second has a range of 60. Facing the same average, the 40 and the 100 in the second group are both real students, while everyone in the first group sits near the middle. Two datasets with the same average can carry very different risks. When judging, look at the spread, not only the center — this is a basic principle of descriptive statistics, and Taleb illustrates it with many cases in *The Black Swan*.

If you forget this formula, walk back through the two classes' scores and rebuild it: largest minus smallest, and you see at a glance how wide the data stretches.

Spread tells you what the data itself looks like. The base rate tells you what background to use when reading a new piece of evidence.

### The Base Rate Is the First Question to Ask

Consider a hypothetical screening test. We want the fraction of people with positive results who have the condition. A test report may give percentages for quite different groups.

> **Stop and Think**: A leaflet says “99% accurate.” Can that one number tell you what fraction of people with a positive result have the condition? What counts are missing?

We need more information. Suppose 1 in 1,000 people has the condition. Add two separate assumptions. The test flags 99% of those who have it and 1% of those who do not.

In a group of 100,000, there are 100 people with the condition. Expect 100 × 99% = 99 true positives. Among the other 99,900 people, expect 99,900 × 1% = 999 false positives. That gives 99 + 999 = 1,098 expected positive results in all.

**What did you just discover?** Under these assumptions, about 99 ÷ 1,098 ≈ 9% of those testing positive have the condition. The proportion with the condition before testing is the base rate. Probabilistic thinking starts here by naming the group behind each percentage.

The pattern you recently discovered — that a positive result needs the base rate to be judged — can be written this way:

$$P(\text{disease}\mid\text{positive})=\frac{P(\text{positive}\mid\text{disease})\times P(\text{disease})}{P(\text{positive})}$$

If you forget this formula, walk back through the medical report and rebuild it: first check how common the disease is, then check how accurate the test is, and only then work out the real chance after a positive result.

When the disease is rare, large numbers of healthy people get swept into the positive results by that 1% false positive rate, so most positives are actually false alarms. This conclusion is not a guess — it can be worked out step by step with real counts. The examples below show exactly how. See also [Information Literacy](../society/06-information-literacy.md) for how this plays out in daily information choices. Source: Gigerenzer, *Reckoning with Risk* (2002).

## Common Misconceptions

**Misconception 1: Same average means the two datasets are the same.**

The root of this mistake is treating "knowing the average" as "knowing the dataset." One number is easy to remember; five numbers cost more mental effort. The brain favors compression, so we remember the center and think we have the whole picture. But center plus spread is the full portrait of a dataset. A portrait that reports only the center is incomplete — like knowing a class average but not that one student scored 40 and another scored 100.

**Misconception 2: Seeing a result makes you forget the base rate.**

What goes wrong? You get pulled by vivid individual cases and forget to look at the big picture first. Why does it feel right? Because stories have pictures and numbers do not. Concrete examples stick in memory better than abstract proportions. Intuition substitutes the vividness of a case for the base rate — Gigerenzer discusses this at length in *Reckoning with Risk*; it is a hypothesis supported by empirical evidence. The correct model is: ask the base rate first, then look at the case evidence. Do not reverse this order.

## Examples

Say a disease affects 1 in 1000 people. The test is fairly accurate: a sick person tests positive with 99% chance, and a healthy person also gets a false positive 1% of the time. Your result is positive. Do you really have the disease?

Counting it out is clearest. Out of 1000 people, only 1 is sick. That person tests positive with 99% chance, so about 1 true positive. The remaining 999 healthy people, at 1% false positive rate, produce about 10 false positives. Adding both sides, about 11 people test positive, and only 1 is truly sick.

Now change the background. Say the disease is more common: 1 in 100. Out of the same 1000 people, 10 are sick, producing about 10 true positives. The 990 healthy people produce about 10 false positives. About 20 people test positive in total, and the sick make up half. The base rate went from one in a thousand to one in a hundred, and the real probability after a positive jumped from 9% to 50%. Same test result, different background, completely different conclusion.

Using natural frequencies, about 1 in 11 positives is truly sick. Gigerenzer explains it very clearly with natural frequencies in *Reckoning with Risk*.

## A Word from the Author

Rushing to a conclusion is human nature, because a definite answer feels safe. Prudence is a trained habit. It asks you to double-check what "seems clear": see an average, ask how spread out the data is; see a positive result, ask how common the disease is. These two questions do not make you timid. They bring your judgment closer to what is real. Thinking before you speak is being responsible to yourself and to others.

## Practical Takeaways

Before making a judgment, fix two questions in your routine. First: how spread out is the data? What does looking only at the center miss? Second: what is the base rate of this event? Given that background, how much weight does the evidence I see really carry? Ask both questions before concluding, and you will find that many panics and blind optimisms do not survive those two questions. For a deeper look at how evidence should be weighed, see [Scientific Method and Evidence](../philosophy/07-scientific-method-evidence.md).

## Summary & Next Steps

A useful statistical judgment runs on three questions at once: where the center sits, how wide the spread runs, and what the base rate says. The two classes with the same average showed that the average is only the entrance. The medical positive example showed that the base rate calibrates the evidence: the average tells you where the center is, spread tells you where the risk is, and the base rate tells you how much to discount the evidence.

Next, we look at another kind of change that fools intuition: when growth happens by multiplication, why does human intuition so badly underestimate the future?

## Reinvent It Yourself

Close the book. Before reading on, answer these two questions in your own words. No score. If you cannot answer, flip back and reread.

1. Two groups have the same average income. What other number do you need? Explain why.
2. After a positive test result, why should you ask "how common is this disease?" first? Tell the story in your own words.

<details><summary>Reference points</summary>

- Question 1: You need the spread, such as the range or variance. Same average does not mean same risk. One group might be tightly clustered; the other might be split at both extremes.
- Question 2: A rare disease has a low base rate, so large numbers of healthy people get false positives. Only by checking the base rate first can you estimate the real risk after a positive result.

</details>

---

**Thinking moves you practiced in this chapter**: Guess first, then verify + uncover hidden assumptions

When two classes had the same average, you guessed "about the same." The actual distribution showed you what the average hides. When the test was positive, you uncovered the hidden assumption "forgot to ask the base rate."

---

When you are ready, mark your progress in your copy of the [learning checklist](../learning_path.md). If you are stuck, follow the prerequisite chain back and review, then come back.
