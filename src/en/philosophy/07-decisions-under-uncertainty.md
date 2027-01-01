---
title: Decisions Under Uncertainty
path: philosophy
lang: en
difficulty: advanced
order: 7
prerequisites:
- 03-evidence-and-science.md
- 06-ethics-and-values.md
estimated_read_minutes: 12
concepts:
- philosophy-case-7
assessment_points:
- check-philosophy-case-7
models:
- expected-value-and-risk
values:
- rationality
misconceptions:
- An expectation is the payout.
sources:
- "MacTutor, Earliest Known Uses, “Moral expectation”. https://mathshistory.st-andrews.ac.uk/Miller/mathword/m/"
- "Stanford Encyclopedia of Philosophy, Decision Theory, §6. https://plato.stanford.edu/entries/decision-theory/"
- https://openstax.org/books/introductory-statistics-2e/pages/4-2-mean-or-expected-value-and-standard-deviation
- https://plato.stanford.edu/entries/paradox-stpetersburg/
- OpenStax, Introduction to Philosophy (2022), chs. 2, 5, 7–9
---

# Decisions Under Uncertainty

## Who This Is For

One route saves time on average. The other makes it easier to catch the bus. When would you switch?

## What You Will Learn

Compare a hundred plays with a single chance. You will draw the possible paths and change one rule to see when the better choice changes.

## Prerequisites and estimated reading time

Philosophy 7. Estimated reading time: 12 minutes. Review [Evidence](03-evidence-and-science.md) and [Values](06-ethics-and-values.md).

## Opening

At the school fair the left stall gives four tokens per ticket. The right offers an even chance of ten tokens or none. After each draw replace the slip and mix again. Jo is collecting tokens for class supplies. The class already has a hundred tickets, each good for one play. You have one ticket and need four tokens for the next exhibit. Would you both pick the same stall?

> **Stop and Think** Each token buys one item for the class. There is no minimum. Which stall would you pick to get the most material on average? Which would you pick for your one ticket? Describe an outcome that helps explain your choice.

**What did you just discover?** Imagine splitting a hundred chances equally. Fifty pay ten and fifty pay zero, giving 50 × 10 + 50 × 0 = 500 tokens. Per play that is 500 ÷ 100 = 5. The sure option pays 100 × 4 = 400. The difference is 500 − 400 = 100. The average weighted by the chances of each outcome is the expected value. A hundred draws need not give exactly fifty wins. The right stall wins on expected tokens. On your single ticket, zero would leave you outside the exhibit. Four from the left gets you in.

## Historical Context

In a letter in 1728, Gabriel Cramer described a harder game. Toss a coin until the first head. A head on toss one pays one coin. On toss two it pays two. On toss three it pays four. The prize doubles with each further toss. How much would you give up to play?

Try a shorter version. Tosses are independent and fair. Stop after three tosses and pay nothing for three tails. Imagine writing out the results on cards in advance. There are 2 × 2 × 2 = 8 equally likely sequences. Even if play stops early, fill every space. With one player per card, how many coins do you need?

<details><summary>Sort eight cards by the first head</summary>

Four cards start with heads because the next two spaces each have two choices. Pay 4 × 1 = 4 coins. Two start with tails then heads. Pay 2 × 2 = 4 coins. Only one starts with two tails then heads. Pay 1 × 4 = 4 coins. All tails gets zero. In total 4 + 4 + 4 + 0 = 12 coins. The average is 12 ÷ 8 = 1.5 coins.

Allow a fourth toss. Each old card splits into two. Cover the fourth space. Earlier prizes now total 2 × 12 = 24. The mean stays at 24 ÷ 16 = 1.5.

Uncover the fourth space. Only the card with three tails followed by heads gains a prize, eight coins. Spread over sixteen cards, that adds 8 ÷ 16 = 0.5 coins per play. Each extra round halves the chance of a first head there and doubles the prize, adding half a coin to the expectation again. With no cap there is no finite upper bound on these averages. A real stall would have to find the prizes.

</details>

This is the tension in the St. Petersburg paradox. Suppose a ticket costs five coins. At ten rounds the average prize is 10 × 0.5 = 5 coins. At twelve it rises to 12 × 0.5 = 6. By adding enough rounds you can make the average prize exceed any fixed ticket price. Yet each player has a one-half chance of stopping with only one coin. Would you spend every token you have to buy a ticket? What else could those tokens buy?

In 1738 Daniel Bernoulli discussed how the same sum of money could matter differently to people with different resources. He distinguished the benefit to a person from the amount of money. We call the value an outcome has for someone its utility. Bernoulli did not set a value for your tokens.

## Core Concepts

> **Stop and Think**: You have one ticket. The exhibit costs four tokens. Write down what you would miss if you could not get in. Would you switch stalls if entry cost six?

**What did you just discover?** If entry is all that matters, score it one point and missing out zero. At a price of four, the sure option gives one point. Drawing gets you in half the time, averaging half a point. At six, the sure option gives zero and drawing still averages half a point. The prizes stayed the same. Their use changed. Where did the half point come from? Try [weighting by chance](https://openstax.org/books/introductory-statistics-2e/pages/4-2-mean-or-expected-value-and-standard-deviation). Entry and no entry are equally likely, so 1 × 0.5 + 0 × 0.5 = 0.5. If you miss the exhibit but can still buy supplies with your tokens, how might you change the scoring?

**A hypothesis to test** The stallholder says there are five tens and five zeros. Is each slip equally likely to be drawn? What if the ten-token slips are thicker? How would you check the stallholder’s even odds?

Number the slips. Record each draw, replace the slip and mix. If a few numbers keep turning up over many plays, try uniform paper. Even five wins in ten would not prove equal chances for individual slips.

In his 1728 letter to Nicolaus Bernoulli, Gabriel Cramer set no limit on tosses. The three-toss cutoff lets us list every possibility.

## Common Misconceptions

“An expectation is the payout.”

The mean is five even though no ticket says five. List each possible payout beside its chance.

## Examples for comparison

Find a reversible choice in [Life Strategy Under Uncertainty](../life/07-life-strategy-under-uncertainty.md). In [Financial Cycles](../society/08-financial-cycles.md), why might two people buy the same asset but only one have time to wait for a recovery?

### Where did one half come from?

Fold ten identical slips. Five pay ten, five pay zero. With equal chances, the fifty tokens spread over ten slips give five per draw. Replace and mix after each draw. A hundred draws have an expected total of five hundred, against four hundred for taking four.

Remove two winning slips before play. Three of eight now pay ten. The other five pay zero. The eight slips carry 3 × 10 = 30 tokens, giving 30 ÷ 8 = 3.75 per draw. Even the ranking by average reverses. Knowing that there are two outcomes leaves the odds unspecified.

### What if you have to earn the second turn?

Restore both slips. We have five tens and five zeros again, all equally likely. Take two tickets.

Pick one stall in advance and stick to it. The second ticket works only if you earn at least four tokens on the first turn. Keep all tokens. Replace each slip and mix again so successive draws are independent. Your goal is the largest average final total.

> **Stop and Think**: An AI assistant says, “One draw averages five tokens. Two tickets should give ten.” For each first result write down what you can do next and sketch all paths to the end. Would you accept that calculation?

<details><summary>Check the players and totals on each path</summary>

Write four cards for the possible pairs of results. Each space holds zero or ten and each card has a one-in-four chance. If the first space rules out another draw, cross out the second space. Keep the card.

| First | Second | Actual total |
|---|---|---|
| 0 | 0, unavailable | 0 |
| 0 | 10, unavailable | 0 |
| 10 | 10 | 20 |
| 10 | 0 | 10 |

The mean is (0 + 0 + 20 + 10) ÷ 4 = 7.5 tokens. Four actual players need not split this way. Discard both early exits and you get (20 + 10) ÷ 2 = 15. That answers a different question. How many tokens do the players reaching round two get on average?

Taking four guarantees a second turn for a total of 4 + 4 = 8 tokens. With two guaranteed draws the expectation would be 5 + 5 = 10. Now only half reach the second draw. Its contribution is 5 ÷ 2 = 2.5 tokens. Add the first round’s expectation to get 5 + 2.5 = 7.5 again.

</details>

**What did you just discover?** The slips stayed the same. Changing who qualifies for the second turn reversed the ranking by average payoff. Whenever you hear “per play,” ask who gets to play again.

### Can you do better than eight?

A friend suggests taking four to qualify, then switching to the draw. Which sentence ruled that out? Cross it out and leave every other condition in place.

Four on the first turn guarantees a second. Drawing next gives either 4 + 10 = 14 or 4 + 0 = 4 with equal chances. The expected total is (14 + 4) ÷ 2 = 9 tokens. Reverse the order and a zero ends play. Only a ten earns the extra four. The expected total falls to (0 + 14) ÷ 2 = 7 tokens.

If someone objects that you missed a way to get nine, put the two sets of rules side by side. Switching adds two possible orders. Nine is still an average. If you must reach eight, which of the four plans guarantees it?

Only taking four twice guarantees eight. Drawing first gives a one-half chance of going out immediately. Taking four and then drawing gives the same chance of ending with four.

Return to maximizing the average. Can you work backward? In round two the draw pays one more token on average. There is no further turn to protect, so plan to draw if you get there. Now compare the two plans ending in a draw. Taking four first averages nine in total. Drawing first averages seven and a half. Choosing from the last step back like this is called backward induction.

Now imagine the attendant forgot to restore the slips. Three tens and five zeros remain. Keep replacing after each draw. Switching is allowed. Someone still recommends four first, then a draw. Which step needs revisiting?

<details><summary>Check four plans with eight slips</summary>

On reaching round two a draw averages 3.75 tokens. Four for sure now beats it. Four then a draw averages 4 + 3.75 = 7.75, below the eight from taking four twice.

Drawing first ends play at zero five times in eight on average. Only three times in eight do you get to add to ten. Taking four second gives an expected (3 × 14 + 5 × 0) ÷ 8 = 5.25 tokens.

Drawing second adds less on average. To check, number the slips and pair them on 8 × 8 = 64 cards. On 3 × 8 = 24 cards you get ten first. On 3 × 3 = 9 of these you get another ten. The total is (24 + 9) × 10 = 330 tokens. The mean 330 ÷ 64 is about 5.16.

</details>

<a id="first-draw"></a>

You run the stall now. Restore five tens and five zeros. Change one zero to ten at a time. Use the revised box for both rounds, replacing and mixing after each draw. You still need at least four tokens on turn one to play again. Switching stalls is allowed. To maximize the average total, how many changes first make drawing on turn one worthwhile? Show what one fewer change would do.

<details><summary>Compare two neighboring cases</summary>

One change gives six tens and four zeros. A draw averages 6 × 10 ÷ 10 = 6 tokens. Draw on turn two if eligible, since six beats four. Taking four first averages 4 + 6 = 10 overall. For a draw first, lay out the ten possible tickets. Six give ten plus another six on average. Four stop at zero. The mean is (6 × 16 + 4 × 0) ÷ 10 = 9.6.

Two changes give seven tens. Draw on turn two if eligible, averaging 7 × 10 ÷ 10 = 7. Taking four first averages 4 + 7 = 11 overall. Drawing first averages (7 × 17 + 3 × 0) ÷ 10 = 11.9. With no changes, taking four first also won. Two changes are the minimum.

An extra ten makes a second turn both more likely after a draw and more valuable. Require at least five tokens to play again. Which line breaks? Taking four first now ends the game. Even without changing a ticket, drawing first still averages 7.5.

</details>

### How much time would a raise cost?

A job pays 600 yuan more each month and adds an hour to the daily round trip. Over twenty workdays that costs twenty hours. Before taxes and fares, each extra hour of travel brings 600 ÷ 20 = 30 yuan.

How often might you miss the last bus? Try the trip after work. Add likely taxi fares and missed dinners to your comparison.

Suppose taxis cost an extra 50 yuan each on four days a month. Keep travel hours unchanged. That costs 4 × 50 = 200 yuan. The gain falls to 600 − 200 = 400 yuan, or 400 ÷ 20 = 20 yuan per extra hour. A separate log shows four missed family dinners. Would the money make up for them? Ask those involved.

## A Word from the Author

An average offers little comfort once you are out of the game. Which loss ends play?

## Practical Takeaways

Restore five tens and five zeros. Return to the rule that forbids switching. Simulate ten players who choose the draw. Each starts at round one. Stop at zero or draw once more after a ten. Replace and mix after every draw. Record each total, including zeros. Divide the sum by ten and compare with eight for the sure option.

Draw the possible paths. Hide the totals. Have a friend redraw the possible paths from the first results. Look for missing paths. If the average exceeds eight, have we made a mistake? Check the denominator and the number who won in round one. A small sample can have more than half wins. Allow switching another day and make a fresh log.

## Summary & Next Steps

Expected value and risk answer different questions. An extra token on average for a single turn still leaves a chance of going home empty-handed.

**Recall**  List both draw outcomes. On average, how much more does a draw pay than the sure amount?

## Knowledge check

**Try a new case** A shortcut saves two minutes on average, but you sometimes miss the bus. How would you choose a route? Decide for yourself first, write how many missed buses you would accept, and mark the least certain step.

<details><summary>Check and retry</summary>

First ask where timing started and stopped. If it ended at the stop, check the chance of missing the bus and how long you would wait. If it already includes arrival at your destination, adding that wait again counts it twice. Check whether the alternative gets you there on time. If missing the last bus is unacceptable and a reliable route exists, protect that connection.

</details>

**Try again** Timing all the way to the destination, nine trips save five minutes each and one costs an extra twenty-five. What was the average saving over the ten? What if arriving late once disqualifies you?

<details><summary>Check the second attempt</summary>

Nine trips save 9 × 5 = 45 minutes. Subtract the extra delay. That leaves 45 − 25 = 20 minutes, or 20 ÷ 10 = 2 minutes per trip. A delay only makes you late if it exceeds your buffer. If it costs you eligibility and a reliable route exists, protect eligibility first. These ten trips give no guarantee about the next.

</details>

**Thinking moves you practiced in this chapter**: Distinguish the long-run average from a loss you can afford today.
