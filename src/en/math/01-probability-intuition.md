---
title: "Probability: From Intuition to Counting"
path: math
lang: en
difficulty: foundational
order: 1
prerequisites: []
estimated_read_minutes: 20
concepts:
  - probability-foundations
assessment_points:
  - explain-gamblers-fallacy
models:
  - probabilistic-thinking
values:
  - rationality
  - integrity
self_check: true
misconceptions:
  - "After several heads in a row, tails is more likely next"
sources:
  - "Tversky and Kahneman, Judgment under Uncertainty: Heuristics and Biases, Science. https://pubmed.ncbi.nlm.nih.gov/17835457/"
  - "MacTutor, Kolmogorov. https://mathshistory.st-andrews.ac.uk/BEA/kolmogorov_bea.pdf"
  - "MacTutor, Thomas Bayes. https://mathshistory.st-andrews.ac.uk/SH/bayes_sh.pdf"
  - "MacTutor / Strick, Jacob Bernoulli. https://mathshistory.st-andrews.ac.uk/Strick/Bernoulli_Jacob.pdf"
  - "MacTutor, Christiaan Huygens. https://mathshistory.st-andrews.ac.uk/Biographies/Huygens/"
  - "MacTutor, Blaise Pascal. https://mathshistory.st-andrews.ac.uk/Biographies/Pascal/"
  - "OpenStax, Introductory Statistics 2e, §3.1. https://openstax.org/books/introductory-statistics-2e/pages/3-1-terminology"
  - "OpenStax, Introductory Statistics 2e, §4.3. https://openstax.org/books/introductory-statistics-2e/pages/4-3-binomial-distribution"
  - "ProbabilityCourse, §7.2.5, Convergence in Probability. https://www.probabilitycourse.com/chapter7/7_2_5_convergence_in_probability.php"
  - "Tversky and Kahneman, Belief in the law of small numbers, in Judgment under Uncertainty, ch. 2. https://www.cambridge.org/core/books/abs/judgment-under-uncertainty/belief-in-the-law-of-small-numbers/BC22F08226B4BC58280BCCBA5DC9C312"
  - "Grinstead & Snell, Introduction to Probability (https://math.dartmouth.edu/~prob/prob/prob.pdf)"
  - "Kahneman, Slovic & Tversky (eds.), Judgment under Uncertainty: Heuristics and Biases (1982)"
---

# Probability: From Intuition to Counting

## Who This Is For

How many winning tickets are left in the box? After drawing several blanks, would you expect better chances next time? Sometimes the numbers support that hunch. Other times the very same hunch leads you astray. Start with a coin.

## What You Will Learn

Use the same record to ask two questions. What are the chances on the next trial? If we repeat the whole experiment, how unusual would a record like this be?

- Distinguish a chance calculated from a rule from a fraction counted in a record.
- Design two ways to draw twice. Make the first result matter in one and leave the next chances unchanged in the other.
- Compare the chances of at least 70% heads in 10 and 100 independent flips of a fair coin.

## Prerequisites

Division and averages are enough to begin. List the possibilities or draw a branch for each one. This is the first chapter in the math path, with no prerequisites. Estimated reading time: 20 minutes.

## Opening

Imagine you flip a normal coin five times and get heads every time. Before the sixth flip, someone nearby says: "We already had five heads. Tails has to come up this time, right?"

Write your guess and what you want to check. Now cover the words “normal coin” and show a friend only the five results.

> **Stop and Think**: What chance would you give heads on the sixth flip? Write a reason. Are those five entries enough?

One guess is “tails is due.” Your friend, seeing only the record, suspects a coin with heads on both faces. Would you check the same thing in each case?

Make two assumptions. Each toss is fair, giving heads a probability of one half. Also assume the tosses are independent, so knowing earlier results leaves the chance on the next toss unchanged. Together these give heads a probability of one half on toss six. Your friend cannot rule out a two-headed coin from the record alone. It fits the same five entries but gives heads a probability of 1 next time.

**What did you just discover?** First specify the coin and the way you flip it. If you accept independent fair flips and still think tails is due because of those five heads, you are expecting short runs to compensate for earlier results. That is the gambler’s fallacy.

> Recall the two-headed coin. Which entries can stay the same, and which prediction must change?

## Historical Context

Imagine two players agree that the first to win three rounds takes all 12 prize tokens. The venue closes and they cannot return. Can the rounds they never play help them divide the prize?

A leads B by two wins to one. Rounds are independent with each player equally likely to win. Splitting by score gives A $12×2÷3=8$ tokens. What if we split by the chances of winning the match? Use two independent flips of a fair coin to stand for the next two rounds. List the possibilities.

Pascal and Fermat discussed dividing stakes in an interrupted game in 1654. Here is our version. Let heads mean A wins a round and tails mean B wins. Each of two possible first results branches into two more. That gives $2×2=4$ equally likely pairs.

- AA and AB. A wins the match on the first coin. The second result goes unused.
- BA and BB. If B wins the next round, that ties the score at two each, so the last coin decides the match.

A wins in three cases out of four. Dividing by chances gives A $12×3÷4=9$ tokens. Could we list only “A, BA, BB” and give each a third? The first ending combines two of the four records.

Jacob Bernoulli’s *Ars Conjectandi* appeared posthumously in 1713. It raised a further question. Given a chance of success on each trial, what can we say about the fraction of successes over many trials? This connection became known as the law of large numbers.

Amos Tversky and Daniel Kahneman studied judgments about small samples. Their essay on belief in the law of small numbers appears in the 1982 collection *Judgment under Uncertainty*. Try testing one intuition with a few flips.

```mermaid
timeline
    title A Brief History of Probability Thinking
    1654 : Pascal and Fermat correspond : The problem of dividing stakes
    1657 : Huygens, On Reasoning in Games of Chance
    1713 : Bernoulli, Ars Conjectandi : Law of large numbers
    1763 : Bayes’s paper read at the Royal Society
    1933 : Kolmogorov axiomatizes probability
    1974 : Tversky and Kahneman : Heuristics and biases
```

Keep the two questions apart. The rules let you calculate the chance of each ending. What number can you read from a record alone?

## Core Concepts

### Long-Run Frequency Is What Probability Predicts

Before a flip, a fair coin has probability 0.5 of heads. After ten flips with seven heads, divide 7 by 10 to get 0.7. This is the relative frequency of heads. One number comes from the model and the other from the record.

Try keeping a record. Decide in advance to stop at ten. Write one H or T in the next empty box after every flip. Keep the start you chose even if another run looks more interesting.

With few flips, the frequency jumps around. What happens with more flips?

> **Stop and Think**: Flip a fair coin independently 100 times. How often would you expect 40 or fewer heads, or 60 or more?

Add the chances of getting exactly 40 heads, 39 heads, and so on down to zero. Double the sum for the equally likely upper end. The result is about 5.69%, or roughly one set of flips in 18. The example below shows how to count these outcomes.

**What did you just discover?** Compare 5.69% with your guess. A guess of 1% was too low and 20% was too high. Even a fair coin can produce these extremes in 100 tosses. One such result alone cannot establish bias.

Watch that settling happen in actual numbers. Stretch one fair coin's record out longer and longer; the frequency of heads moves roughly like this (illustrative data; a real run wobbles on the way):

| Flips $n$ | Heads | Frequency of heads |
| --- | --- | --- |
| 10 | 7 | $7\div10=0.7$ |
| 100 | 52 | $52\div100=0.52$ |
| 1000 | 503 | $503\div1000=0.503$ |

After seven heads and three tails, heads lead by four. Suppose the next hundred flips give fifty of each. What is the lead now? What fraction of the record is heads?

The lead is still four. Yet heads now occupy $57÷110≈0.518$ of the record. The gap in counts stayed the same. The fraction moved from $7÷10=0.7$ to about 0.518, closer to one half. That is one possible run.

The three entries get closer to 0.5. Does every extra flip help? Compare two flips with three. How likely is the proportion of heads to miss 0.5 by more than 0.1?

Two flips give four equally likely outcomes. HT and TH have exactly half heads. Only HH and TT miss the target by more than 0.1, giving 2/4. After three flips the possible proportions are 0, 1/3, 2/3 and 1. All lie outside 0.4 to 0.6, so the probability rises to 1.

<a id="score-cards"></a>

Every flip doubles the number of possible records. Ten flips already give 1,024. Imagine a hundred. Could we settle for a ceiling on the chance of missing the range? We want a ceiling we can bring as low as we like by taking enough flips.

Write HH, HT, TH and TT on four cards. Add a point for each head and subtract a point for each tail. Write the score in a corner. The two extremes cancel in the average. Try a new score. Equal distances from zero must give equal scores, and larger distances should score higher. What rule would you use? How many ways can you add a flip to each card?

<details><summary>Try one scoring rule on the four cards</summary>

Give heads a score of 1 and tails a score of −1. For two flips the totals for HH, HT, TH and TT are 2, 0, 0 and −2. Square first, then average. We get $(4+0+0+4)÷4=2$. Squaring lets departures in both directions count.

Copy the HH card. Add H to one copy and T to the other. The old score of 2 becomes 3 or 1. Their squares average $(9+1)÷2=5$, one more than the old square $2^2=4$. Try a score of zero, then −2. Pair the eight new cards by their first two flips and look for a pair that breaks the pattern.

</details>

<details><summary>Which step covers every later pair?</summary>

Starting at zero gives 1 and −1. The mean square rises from 0 to 1. Starting at −2 gives −1 and −3, taking it from 4 to 5. Each old card gives exactly two new cards, so the four pairs carry equal weight. Across the whole set the mean square rises from 2 to 3.

Let $d$ be the score on any old card. With a head the square becomes $(d+1)(d+1)=d^2+2d+1$. With a tail it becomes $(d-1)(d-1)=d^2-2d+1$. Adding cancels $2d$ against $-2d$ and leaves $2d^2+2$. Divide by two for the mean, $d^2+1$.

Start with one blank card. Its score is zero. Each pair adds one to the old squared score, so the mean square of the entire deck rises by one each time. After a hundred flips it is 100. After four hundred it is 400. Absolute values also prevent cancellation. But from a score of 2 they still average 2, while from 0 they rise to 1. Squaring gives the same increase in both pairs.

</details>

<details><summary>Cross-check by expanding the expression for three flips</summary>

What about three flips? Write the scores as $a,b,c$. The square of their sum is $a^2+b^2+c^2+2ab+2ac+2bc$. The first three terms are each 1. Pick any two flips. Independence and fairness give HH, HT, TH and TT equal chances. The products are 1, −1, −1 and 1. Their average is zero. Each cross term therefore averages to zero across all records. The average squared total is 3.

With $n$ flips the expansion still counts each individual square once and each product of two different scores twice. The squares contribute $n$ and the products average to zero. So if $D$ is the score total, the average of $D^2$ over all equally likely records is exactly $n$.

</details>

Now we have a number we can use. With independent fair flips, complete records of the same length are equally likely. Their mean squared score equals the number of flips. Suppose half the records for a hundred flips have squared scores of at least 400. Even with zeros for the rest the mean would reach $400÷2=200$. Could that happen? How low a ceiling can you show from that mean alone?

<details><summary>Find a ceiling from the mean</summary>

Return to 100 flips. Sixty heads and forty tails score 20. Whenever the fraction of heads misses one half by at least 0.1, the score has magnitude at least 20, so its square is at least 400. If more than a quarter of the records did this, those alone would push the average square above $400÷4=100$. Yet it equals 100. At most a quarter can miss by that much. The earlier count of 5.69% is within this bound.

</details>

Now try four hundred flips. Allow a margin of 0.1 either side of half. How many heads would reach the upper edge? What score and square would that give? Use the mean square to bound the fraction of cards that reach either edge or go farther.

<details><summary>Check four hundred flips and try 2,500</summary>

The upper edge is $0.5+0.1=0.6$. With $400×0.6=240$ heads there are 160 tails. The score is $240-160=80$ and the square is 6,400. Swapping heads and tails at the lower edge gives the same square. With a mean of 400, at most $400÷6{,}400=1/16$ of the records can reach either edge or go beyond it.

Four times as many flips made the score at the edge four times as large. Its square grew sixteenfold. At 2,500 flips the upper edge takes 1,500 heads and 1,000 tails. A score of 500 has square 250,000, so the ceiling falls to $2{,}500÷250{,}000=1\%$.

</details>

Replace 0.1 with any positive number $\varepsilon$, read “epsilon,” for the margin you picked in advance. Let $F_n$ be the fraction of heads in $n$ flips. Our examples could land exactly on the edge. At a margin of 0.1 over 101 flips, the 60% edge would take 60.6 heads. Does the bound still work?

<details><summary>Find a bound even when the edge is out of reach</summary>

In 101 flips, 60 heads and 41 tails score 19. Swap one tail for a head. Now 61 heads and 40 tails score 21, putting the share of heads above 60%. Gaining a head and losing a tail adds two points. In general, $H$ heads leave $n-H$ tails. The score is $D=H-(n-H)=2H-n$. Divide by $2n$ to get $D/(2n)=H/n-0.5=F_n-0.5$. A miss greater than $\varepsilon$ therefore gives $D^2>(2n\varepsilon)^2$.

Let $q$ be the fraction of records that miss by more than this margin. Each contributes at least that much and the other squares are nonnegative. Hence $q×(2n\varepsilon)^2\le n$. Divide by the positive $(2n\varepsilon)^2$ and cancel one $n$ to get $q\le 1/(4n\varepsilon^2)$. For any fixed positive $\varepsilon$ the denominator grows without bound. Trapped between zero and this bound, $q$ tends to zero.

</details>

The mean square grows in proportion to the flip count. The square needed to miss a fixed margin grows in proportion to the count squared. This drives the ceiling toward zero. The bars measure distance and $P$ gives the probability of the event inside. For independent fair flips, the weak law of large numbers says

$$\lim_{n\to\infty}P(|F_n-0.5|>\varepsilon)=0$$

If you forget the formula, walk back through the counts for two and three flips to rebuild it. Set a margin, then ask how likely it is to fall outside. That chance tends to zero but can rise along the way. The earlier 5.69% includes misses of exactly 0.1. Watch the difference between “at least” and “more than.”

The table illustrates the result. A proof must cover arbitrarily large samples. For a reference, see Grinstead and Snell’s *Introduction to Probability* and ProbabilityCourse §7.2.5.

Try a new rule. Allow an error of $1/12$ for three flips and $1/20$ for five. Keep the count odd and set the margin at $1/(4n)$ for $n$ flips. What happens to the chance of missing as the count grows? Try to make even one card that fits.

<details><summary>Test the rule and find the step in the proof that changes</summary>

In three flips, one or two heads get closest to half. Both miss by $1/6$. In five flips, two or three heads miss by $1/10$. Neither trial gives a card that fits.

An odd number of flips cannot split evenly. Heads and tails differ by at least one, so the score has magnitude at least 1. Divide by $2n$. Even the smallest miss is at least $1/(2n)$, twice the margin. Every card misses, with probability 1. In the proof a fixed margin made the denominator grow without bound. Now $4n×[1/(4n)]^2=1/(4n)$, so it shrinks instead.

</details>

Does the long-run result tell you what must happen next?

### The Coin Does Not "Pay Back"

A fair coin has a one-half chance of heads on each flip. Assume the flips are independent too. Knowing earlier outcomes then leaves the next probability unchanged. Even after ten heads, the chance of tails is one half.

Imagine a machine that chooses heads or tails with equal chances on its first turn and then alternates. Before it starts, each turn has an equal chance of either result. Once you see one result, you know the next. Equal chances alone cannot establish independence.

Consider the hypothesis that five heads raise the chance of tails above one half. That conflicts with independence in our model. Whether people believe it is a separate question. Following the work on small samples in *Judgment under Uncertainty* (1982), try recording predictions before revealing outcomes.

## Common Misconceptions

**Misconception: After several heads in a row, tails is more likely next.**

With independent fair flips, a run of heads gives tails no advantage on flip six. A hot drink can cool by exchanging heat with its cooler surroundings. A messy room can become tidy because someone cleans it. What process would let a previous flip change the next chance?

Imagine five white and five black balls in a bag. Draw five whites without replacement and only black balls remain. The draws changed the contents. What did the first five flips change in the coin model?

With independent fair flips, the first five outcomes leave the sixth chance unchanged. Replace each ball and mix thoroughly before drawing again, and the chance of black also stays at one half.

## Examples

Decide in advance to check only for an excess of heads. Open the log. Seven of ten flips are heads. Ten independent fair flips give two ways to extend each shorter record, H and T. Two flips give 4 sequences, three give 8, and ten give $2^{10}=1024$ equally likely sequences.

For exactly seven heads, choose three places for tails. There are 10, then 9, then 8 choices. Picking slots 2, 4, 9 or 9, 2, 4 produces the same sequence. Each set appears in 3 × 2 × 1 = 6 orders. Dividing gives 10 × 9 × 8 ÷ 6 = 120 sequences. We write this as $\binom{10}{7}$, the number of ways to choose seven slots for heads.

For eight heads choose two places for tails in 10 × 9 ÷ 2 = 45 ways. Nine heads give 10 ways and all heads give one. At least seven heads gives 120 + 45 + 10 + 1 = 176 ways.

$$\frac{176}{1024}=0.171875\approx17.2\%.$$

That can easily happen even for a fair coin.

Now try 100 flips with 70 heads, still frequency 0.7. Why can we no longer use 176? A sequence now fills a hundred slots. Count placements of 70 heads, then 71 and so on through 100. Add the counts and divide by the total number of sequences.

Count backward to handle the large numbers. There is one way to get 100 heads. Change one position to tails and you get 100 ways. Each leaves 99 choices for a second tail. Each two-tail record is counted twice, once in each order, so there are $100×99÷2=4{,}950$.

For a third tail there are 98 positions left, but any of the three tails could have come last. Multiply by 98 and divide by 3. Continue until 30 tails. Add the counts from zero through 30 tails for the numerator below.

$$\frac{\binom{100}{70}+\binom{100}{71}+\cdots+\binom{100}{100}}{2^{100}}\approx 3.925\times10^{-5}$$

The numerator is 49756171168061176633478360 and $2^{100}$ is 1267650600228229401496703205376. Their ratio is about 0.00003925. Multiplying by $10^{-5}$ divides by one hundred thousand, moving the decimal point in 3.925 five places left. Check the tossing method, independence and completeness of the record. This number does not give the probability that someone tampered with the coin.

To check in advance for an excess of either face, also count 30 or fewer heads. The two tails are symmetric and disjoint, giving about 2 × 0.00003925 = 0.0000785.

<details><summary>Check the earlier 5.69% and the 70% threshold</summary>

Earlier we wanted at most 40 heads or at least 60. Continue counting up to 40 tails to cover all records with at least 60 heads. Exchange heads and tails for the other end. Together the two ends contain 72114023225732984196677525200 sequences. Divide by $2^{100}$ to get about 5.69%.

The chance of at least 70% heads is about 17.2% for ten flips and 0.003925% for a hundred. We fixed each sample size beforehand. Stopping the first time you reach 70% asks a different question.

</details>

![Three coin records. A starts with one of each before another head raises the fraction.](../../images/probability-frequency.svg)

A, B and C show illustrative records. Each large step to the right multiplies the flip count by ten. Height gives the fraction of heads. In A, the blue dots, one head in two becomes two in three. Find the dots at 10, 100 and 1,000 flips and compare them with the table. Lines connect checkpoints. They omit the individual flips in between.

## A Word from the Author

I write “assuming fair and independent flips” above “one half for heads next time.” If a run surprises me, I check the first line. When practicing [probabilistic thinking](../mental_models.md#probabilistic-thinking-probabilistic-thinking), keep both lines.

If the coin has heads on both sides, I change my model. If I raise my estimate for tails because five flips yielded none, I owe an explanation of what changed.

## Practical Takeaways

Next time you hear "lost so many rounds, a win must be coming" or "missed several times, this one has to hit," ask yourself one question first: Is the next outcome really affected by what came before?

Under a known independent model, past results leave the next chance unchanged. If you doubt the model, use the records to test its assumptions.

**A three-round game.** Keep score on paper. Start with 3 points and risk one per round. Each round is independent with equal chances of gaining 2 points or losing 1. Draw the two equally likely branches. Their average payoff is $(2-1)÷2=0.5$ points. Weight each payoff by its chance and add to get the same $0.5×2+0.5×(-1)=0.5$. This is the expected gain. Can one round pay exactly that?

One round pays either 2 or −1. Could you run out within three rounds? There are $2×2×2=8$ equally likely records. Only three losses in a row take you from 3 to 2 to 1 to 0, a chance of $1/8=12.5\%$. Risk all three points at once and a loss ends the game. The chance of running out on that first round is 50%.

## Summary & Next Steps

Probability describes a chance under a model. Relative frequency describes a record. More flips can temporarily move the frequency farther from the probability. Whether earlier outcomes matter for the next flip depends on independence.

Next, we move on: when a pile of data sits in front of you, why is looking at the average not enough, and how can statistics help you make better judgments?

## Connections across paths

In [Cognitive Biases](../philosophy/04-cognitive-biases.md), ask when you first felt that tails was due. In [Arguments and Reasoning](../philosophy/02-arguments-and-reasoning.md), find the assumption linking the last five flips to the next one.

In [Information, Media and Networks](../society/07-information-media-and-networks.md), do five copies of one report count as five independent observations? Try [Learning From Experience](../life/04-learning-from-experience.md) and keep both your prediction and the outcome.

## Reinvent It Yourself

Close the book. Before reading on, answer these two questions in your own words. No score. If you cannot answer, flip back and reread.

1. A box holds one winning ticket and nine blanks. Draw with equal chances, replace the ticket and mix thoroughly each time. After three blanks, what chance do you have on draw four? Use another everyday example to explain to a friend why several misses need not improve your chances.
2. Find a saying like "been unlucky for so long, a change of luck must be coming" and point out which long-run pattern it misapplies to the short run.

**Try a new case** A bag holds four white tickets and two black ones. You draw a white ticket at random and leave it out. Is the chance of drawing black next still one in three? Explain. On your own, write down which moment each denominator counts, then mark the step you feel least sure about.

<details><summary>Reference points</summary>

- Question 1: The box still holds ten tickets, one of which wins. Each is equally likely, so the chance remains 1/10. Likewise, on independent rolls of a fair die, a six has chance 1/6 even after a run of misses.
- Question 2: “No six in five rolls. Now I’m due.” That misuses the law of large numbers. After many independent rolls of a fair die, the fraction of sixes is likely to be near 1/6. Even after five misses, the chance of a six on roll six is still 1/6.

**Check and retry** Three white and two black tickets remain. The chance is 2/5. One third uses the old count. Revisit independence and try replacing the white ticket. Now two of six are black.

</details>

**Try again** Start with four white and two black tickets. Replace a drawn white ticket and add a black one. Mix and draw at random. What is the chance of black? Starting from those seven tickets before the new draw, add only white tickets. What is the fewest you need to restore the original one-third chance of black? Each ticket is equally likely.

<details><summary>Check the second attempt</summary>

Replacement leaves four white tickets. The extra black one makes three black out of seven. The rule for adding tickets changed the chance.

Keep all seven tickets. For three black tickets to be a third, the total must be $3×3=9$. Adding one white gives 3/8 and adding two gives 3/9. Check by making three groups of one black and two white tickets.

</details>

---

**Thinking moves you practiced in this chapter**: Guess first, then verify + return to experience

Check fairness and independence separately. If tickets are drawn without replacement, count what remains.

---

When you are ready, mark your progress in your copy of the [learning checklist](../learning_path.md). If you are stuck, follow the prerequisite chain back and review, then come back.
