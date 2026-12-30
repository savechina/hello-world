---
title: "Functions and Modeling: Putting Reality into Relationships"
path: math
lang: en
difficulty: intermediate
order: 11
prerequisites:
  - "03-exponential-growth.md"
  - "10-quadratic-families.md"
estimated_read_minutes: 18
concepts:
  - functions-as-models
  - inverse-variation
assessment_points:
  - state-domain-assumptions
models:
  - first-principles
  - map-is-not-territory
values:
  - curiosity
  - prudence
self_check: true
misconceptions:
  - "A formula can predict everything"
  - "The domain is only a formal requirement for exams"
sources:
  - "OpenStax, Algebra and Trigonometry 2e §6.7 https://openstax.org/books/algebra-and-trigonometry-2e/pages/6-7-exponential-and-logarithmic-models"
  - "OpenStax, Precalculus §3.9 https://openstax.org/books/precalculus/pages/3-9-modeling-using-variation"
  - "NIST/SEMATECH e-Handbook §4.4.4 https://www.itl.nist.gov/div898/handbook/pmd/section4/pmd44.htm"
  - "OpenStax, College Algebra Ch. 3, Key Concepts https://openstax.org/books/college-algebra/pages/3-key-concepts"
  - "Steven Strogatz, Infinite Powers https://www.stevenstrogatz.com/books/infinite-powers"
  - "WorldCat, Empirical Model-Building and Response Surfaces https://search.worldcat.org/title/13218699"
  - "Strogatz, Infinite Powers (2019)"
  - "Box & Draper, Empirical Model-Building and Response Surfaces (1987)"
  - "MacTutor, The function concept, https://mathshistory.st-andrews.ac.uk/HistTopics/Functions/"
---

# Functions and Modeling: Putting Reality into Relationships

## Who this is for

Two taxi receipts show the same distance but different totals. Did someone add them up wrong? Did our estimate leave something out? Bring both possibilities to this chapter.

## What you will learn

By the end of this chapter, you will be able to write a model's domain and assumptions, tell a formula from the reality it maps, and use inverse variation for fixed-product problems.

- Decide whether a rule assigns one output to each allowed input.
- State a model’s domain and assumptions, and identify a reason to revise them.
- Compare predictions with records and test which omitted details matter.
- Sketch inverse variation starting with a fixed product.

## Prerequisites

Recall how an interval can give a fixed factor in [Growth](03-exponential-growth.md). Then revisit [Quadratics](10-quadratic-families.md). Chapter 11 of 14 is at the intermediate level. Estimated reading time: 18 minutes. Recall $y=kx+b$ and the two chances to photograph a ball at one height. Is finding height from time the same as finding time from height?

## Opening

A friend expects to pay about thirty dollars for a ten-kilometer taxi ride. Try this invented tariff. Starting the meter costs 13 dollars and covers the first 3 kilometers. Each extra kilometer costs 2.5 dollars, with fractions charged proportionally.

> **Stop and Think** Quote fares for two, three and ten kilometers. If a receipt says 13 dollars, can you work out the exact distance?

Two and three kilometers both cost 13 dollars. Ten leaves seven extra kilometers, costing $7\times2.5=17.5$. Add the base fare for $13+17.5=30.5$ dollars. A receipt for 13 cannot distinguish the first two trips.

**What did you just discover?** For each allowed distance this table gives exactly one fare. Such a rule is a function. Different inputs may share an output, so running the table backward need not give a unique distance.

> Recall: In Chapter 09, when we took arguments apart, we kept asking "where is the hidden premise?" In this chapter, the premise changes its name to "assumption," and you are asked to write it out on purpose, next to the formula.

## Historical context

For a function, each allowed input has exactly one output. It took time to distinguish a function from a formula used to represent it. The early dates below follow the [MacTutor history of functions](https://mathshistory.st-andrews.ac.uk/HistTopics/Functions/).

```mermaid
timeline
    title A Timeline of Functions and Modeling
    1673 : Leibniz uses function in its ordinary sense
    1748 : Euler makes functions central to analysis
    1829 : Dirichlet helps distinguish functions from representations
    1987 : Box and Draper publish their book on empirical modeling
    2019 : Strogatz publishes Infinite Powers, on calculus and its uses
```

The 1748 publication of Euler’s *Introductio in analysin infinitorum* is an established fact. He described a function using an analytic expression. Today we might give several formulas or a table. Does the table cover every allowed input? Can one input give two different answers?

## Core concepts

### A Function Is a Conversion Rule from Input to Output

Call distance $x$ and the quoted fare $y$. We have $(2,13)$, $(3,13)$ and $(10,30.5)$. Add $(10,35.5)$ and ten kilometers returns two prices. To use both entries we might need more information in the input.

Call the original fare rule $f$. Write $f(10)$ for the ten-kilometer estimate. We found $f(10)=30.5$. For any allowed distance write

$$y=f(x)$$

The input $x$ is the independent variable. The output $y$ is the dependent variable. Read $f(x)$ as the result of applying rule $f$ to $x$. A fare that stays at 13 between two and three kilometers is still a function of distance.

> **Stop and Think** The meter has started, but the car has yet to move. What is the fare at zero? If the driver reverses, can the billed distance go negative? What would a fare for minus five kilometers mean?

Here zero costs 13. If it backs up five meters, it still travels five meters. With forward taken as positive, displacement can be negative. The distance used for a fare can only increase or stay the same. The allowed inputs form the domain.

**What did you just discover?** A negative value can make sense for displacement and fail as a fare distance. Before you substitute, ask what the input measures. This estimator accepts any nonnegative distance. In the notation below, $\mathbb{R}$ denotes the real numbers and the condition follows the vertical bar.

$$\text{dom}(f)=\{x\in\mathbb{R}\mid x\geq 0\}$$

If you forget this notation, walk back through the taxi estimate and rebuild it.

### A Model Starts from the Relationship That Matters

Our model keeps the distance and tariff. Assume fixed rates, no charge for waiting and no night fee. Congestion changes this estimate only if it changes a relevant input or rule, for example through a detour or a charge for waiting.

Start with [first principles](../mental_models.md#first-principles-first-principles). Which amounts can you read off the receipt? Which add up to the total? When can you omit a line? An assumption states the condition you count on. A waiting charge on the receipt is evidence that one assumption failed.

### The Map Remains Different from the Territory

A map of main roads might help you head toward the station and still leave out the alley to its back entrance. Estimating a fare for a friend and checking a bill line by line call for different precision.

[The map is not the territory](../mental_models.md#map-is-not-territory-map-is-not-territory). Suppose we allow an error of at most 2 dollars. A bill of 35.5 minus a prediction of 30.5 gives a residual of 5, outside our tolerance. The residual is the observation minus the prediction. It calls for a check but alone cannot identify the extra 5 dollars.

<a id="choose-receipt"></a>Suppose you recover billed waiting times on the two ten-kilometer receipts. The fare came to 30.5 dollars with no wait and 35.5 with ten minutes. The tariff is hidden. A guesses 0.5 per minute. B guesses 5 for any positive wait. Can these two receipts distinguish them?

Your friend has twenty more such receipts, one per whole minute from 1 through 20. Everything else matches. An estimate passes if it is within 2 dollars of the bill. Choose a receipt so at most one estimate can pass. Write your choice and both predictions. Can you find every suitable receipt?

<details><summary>Try a fairly wide gap</summary>

Both predict 30.5 without waiting. For ten minutes A adds 0.5 × 10 = 5, matching B. At eighteen minutes A predicts 30.5 + 9 = 39.5 against B’s 35.5. At 37.5 both miss by exactly 2 and pass.

</details>

<details><summary>Draw both acceptable ranges</summary>

Extend each estimate by 2 each way. At a gap of 4 the intervals touch. A must predict below 35.5 − 4 = 31.5 or above 35.5 + 4 = 39.5.

Subtract 30.5. The waiting fee must be below 1 or above 9. At 0.5 per minute that takes under 2 minutes or over 18. Choose 1, 19 or 20 minutes.

At one minute A predicts 31 and B predicts 35.5. A bill of 33.2 misses by 2.2 and 2.3. Both fail.

</details>

### Writing Down the Assumptions Is Part of the Model

Write the assumptions so someone else can check the model against records. My estimate would include four things.

- Relationship. Distance $x$ in kilometers goes in, estimated fare $f(x)$ in dollars comes out.
- Domain. Distance starts at zero after the meter starts. An unstarted ride is a different case.
- Assumptions. This tariff uses actual distance, with no extras or discounts.
- A failure warning. A bill at the same distance lists an extra charge. Check the details before revising.

If the receipt charges 0.5 dollars per minute of waiting, ten minutes add 5. Include billed waiting time as an input. The two ten-kilometer fares now fit zero and ten minutes of waiting. Try predicting a new receipt before you see its total.

### Inverse Variation Keeps the Product Constant

Start with positive quantities. Two runners cover 600 meters, one at 2 m/s and the other at 3 m/s. Find the time for each. Write the two speeds beside the times. What operation recovers the same number in both rows?

The times are $600/2=300$ and $600/3=200$ seconds. Try products. Both $2\times300$ and $3\times200$ give 600. Repeat the test for tablecloth designs measuring 3 by 2 meters and 4 by 1.5 meters.

Both tablecloths cover 6 square meters. The length increases by 1 meter, from 3 to 4. The width falls by half a meter, from 2 to 1.5. Cutting a whole meter off the width would leave only 4 × 1 = 4 square meters. Back on the track, how can we keep the distance at 600 meters?

> **Stop and Think** Run the same 600 meters at a constant speed on each run. Triple your speed. What fraction of the original time will the run take? Do you need to know your starting speed? Try two choices.

At 2 meters per second the run takes 300 seconds. At 6 meters per second it takes 600 ÷ 6 = 100 seconds. The new time is 100 ÷ 300 = 1/3 of the old time. Write $v$ for speed and $t$ for time. On each run $vt=600$.

Divide both sides by the positive speed $v$ to get $t=600/v$. Replace $v$ by $3v$. The new time is $600/(3v)=(600/v)/3$. We can find the ratio without knowing the original speed.

**What did you just discover?** Two positive quantities whose product stays fixed vary inversely. Multiply one by a factor and divide the other by that same factor. The cloth length grew by a factor of 4/3, so its width became 2 ÷ (4/3) = 1.5 meters.

Call the fixed product $k$. For nonzero $k$ and $x$, divide $xy=k$ by $x$ to get the inverse variation rule. If we allow negative values, must an increase in one quantity still mean a decrease in the other?

What you just found, written in math, is:

$$y=\frac{k}{x}\qquad(k\ne 0)$$

Take $k=6$, then $-6$. Plot these points. Leave the two sides separate at zero.

| $x$ | −3 | −2 | −1 | 1 | 2 | 3 |
|---|---|---|---|---|---|---|
| $6/x$ | −2 | −3 | −6 | 6 | 3 | 2 |
| $-6/x$ | 2 | 3 | 6 | −6 | −3 | −2 |

Each curve is a hyperbola. Positive product means like signs in quadrants one and three. Negative product means unlike signs in quadrants two and four. Move from 1 to 2 on the second curve. Its output rises from $-6$ to $-3$.

Does this direction hold on a whole branch? Take $u<v$ there, say $-3$ and $-2$. They share a sign, so $uv>0$. Subtract the earlier output from the later one. A common denominator gives $k/v-k/u=k(u-v)/(uv)$. Since $u-v<0$, each branch decreases for $k>0$ and increases for $k<0$.

Compare earlier tools. With a positive start and fixed factor above one, [exponential growth](03-exponential-growth.md) multiplies by that factor over equal steps. A [log scale](04-logarithms.md) gives equal spacing to equal factors. Inverse variation fixes a product. At inputs 1, 2, 3 the row for $6/x$ first halves and then takes two thirds of the previous value. The factor changes.

If you forget the graph of inverse variation, walk back through the fixed-distance run and rebuild it.

## Common misconceptions

**Misconception one: A formula can predict everything.**

A rule can calculate a posted fare exactly. Predicting the next actual bill also requires checking conditions. Did you copy the distance wrongly, or did the tariff change? Prudence means looking for records that can separate these explanations.

**Misconception two: The domain is only a formal requirement for exams.**

Division by zero is undefined. Real square roots require nonnegative inputs. Other restrictions come from meaning. Age measured from birth cannot be negative, but yesterday may be day $-1$ if today is the time origin.

**Misconception three: The graph of inverse variation looks like a straight line getting closer to the axes.**

In $6/x$, equal steps from 1 to 2 to 3 give drops of 3 and then 1, ruling out a line. Try 60, 600 and 6000. The heights are $6÷60=0.1$, $6÷600=0.01$ and $6÷6000=0.001$. As $|x|$ grows, $|6/x|$ shrinks. Neither number can be zero and keep the product at 6.

Now take $x=0.1,0.01,0.001$. The points approach the vertical axis while their heights reach 60, 600 and 6000. Name the axis and what happens in the other direction.

## Examples

**Example 1. Taxi fare.** Start with the basic charge. From zero through three kilometers the fare is 13. One more kilometer gives $13+2.5=15.5$. Above three, count only the extra $x-3$ kilometers at the extra rate. Different formulas on different parts of the domain make this a piecewise function.

$$f(x)=\begin{cases}13 & 0\le x\le 3\\ 13+2.5(x-3) & x>3\end{cases}$$

If you forget which rule to use, walk back to trips on either side of three and rebuild the rule. The second formula at two gives $13+2.5(2-3)=10.5$, below the starting charge. With $w$ billed minutes of waiting, estimate $f(x)+0.5w$, where both inputs are nonnegative.

**Example 2. Cooling water.** The room stays at 20 °C. Water starts at 40 °C and cools to 30 °C in ten minutes. One friend predicts another 10 °C drop. Another expects the gap above room temperature to halve again. Write both predictions for ten minutes later. What could the next reading tell you?

<details><summary>Compare two cooling predictions</summary>

A fixed drop gives $30-10=20$ °C. The gap started at 20 °C and fell to 10 °C. Halve it again to get 5 °C above the room, or $20+5=25$ °C. A reading of 25 °C favors the second prediction this time. Predict ten more minutes ahead.

</details>

Develop the second guess. Assume a constant room temperature, nearly uniform water temperature and no extra heating. Suppose the temperature gap shrinks by the same factor over equal intervals. Model that decay as continuous and exponential over the period of interest. This is one use of Newton’s law of cooling.

Take 20, 40 and 30 °C and the times as exact. Suppose you saved a reading at five minutes. Keep it covered. A steady drop over ten minutes puts the halfway reading at 35 °C. How would you split a halving of the gap into two equal steps under the second model? Mark both predictions on a thermometer.

<details><summary>Check what the middle reading could tell you</summary>

The second model multiplies the difference by the same positive number every five minutes. Two multiplications give one half, so that number is $\sqrt{1/2}$, about 0.707. The predicted temperature is about $20+20×0.707=34.14$ °C.

A reading of 34.6 °C with error at most 0.5 °C allows 34.1 to 35.1 °C. Both predictions fit. An extra reading need not distinguish them. Would you repeat the experiment with a smaller error bound or wait until minute twenty? Why?

</details>

Repeat under identical conditions. Read a better thermometer at minute 5, with error at most 0.4 °C. Or keep the old one and wait until minute 20. Which plan separates the possible readings?

<details><summary>Shade the two ranges</summary>

With the better thermometer, 35 °C allows readings down to 34.6 °C. Be careful with the rounded 34.14. Since $0.708^2=0.501264>0.5$, the multiplier is below 0.708. The second prediction is below $20+20×0.708=34.16$ °C, so the reading must fall below 34.56 °C. No overlap.

At minute 20 even the old thermometer works. The ranges are 19.5 to 20.5 °C and 24.5 to 25.5 °C. What would you recheck if it read 22 °C, outside both? I’d check timing, room temperature and calibration before revising either model.

</details>

Every ten minutes multiply by $1/2$. In twenty minutes multiply twice. The gap after $t$ minutes is $20(1/2)^{t/10}$. Add room temperature. At 30 minutes we get $20+20/8=22.5$ °C.

Recall $e$ and the natural logarithm from [Logarithms](04-logarithms.md). Since $e^{\ln 2}=2$, write $(1/2)^{t/10}$ as $e^{-(\ln 2)t/10}$. Call the decay coefficient $(\ln 2)/10$ per minute $k$. Another cup may have a different $k$.

Write $T_0$ for the starting temperature and $T_{\text{env}}$ for the room temperature. Multiply the starting gap by $e^{-kt}$ and add the room temperature back.

$$T(t)=T_{\text{env}}+(T_0-T_{\text{env}})\,e^{-kt}$$

If you forget what shrinks, walk back to the first two readings and rebuild the gap. Use $t\ge0$ and $k>0$ with matching time units. At zero the factor is one, recovering the starting temperature. In the model the water approaches room temperature. Measure again for an insulated cup. The first two readings alone fit both guesses.

**Example 3. Negative time.** Start counting distance at the start of a race. At a steady 3 m/s two seconds give $3\times2=6$ meters. At speed $v$ over $t$ seconds, distance is $s(t)=vt$. Elapsed time requires $t\ge0$. A video clock relative to the start could mark $-2$ seconds for two seconds before the signal.

**Example 4. Fixed distance.** At steady positive speed $v$, 600 meters takes 100 seconds at 6 m/s or 200 at 3 m/s. Pause for 20 seconds halfway while keeping a running speed of 6 m/s. Now allow $600/6+20=120$ seconds. Use the overall average speed $600/120=5$ m/s and the product works again.

## Author's note

I used to check the formula first. If two runners report different times, I now ask them to mark the interval they counted on the same timeline. Until they agree on those twenty seconds of rest, the same formula can give different answers.

## Practical takeaways

Make a fare sheet for a friend. Keep the tariff and a waiting charge of 0.5 dollars a minute. A new trip covers 5 kilometers with 6 billed minutes of waiting. Record your prediction and tolerance before checking this simulated receipt.

<details><summary>Check a new receipt and revise your sheet</summary>

The basic fare is $13+2.5\times(5-3)=18$ dollars. Waiting adds $0.5\times6=3$ dollars for a total of 21. Suppose the bill is 23, including a booking charge of 2. A tolerance of at most 2 would accept the estimate. An itemized check would reveal a missing charge.

Add a booking box. Assume a fixed extra 2 for advance bookings only. Ask your friend to create two trips with identical distance and waiting time, varying only that box. Can the sheet now handle both? Try a different tariff next.

</details>

- When you meet a formula, ask the domain first, then plug in numbers.
- When you write a report, list the assumptions next to the formula.
- When data and model do not match, check the assumptions first. Do not blame the formula yet.
- When you use the same model in a new scene, re-estimate parameters like $k$.
- When you discuss with someone, first restate the failure conditions of their model, then talk about the conclusion.

## Summary and next steps

A function gives one output for each allowed input. To use it as a model, state the decision and what you left out. Check differences against records and test revisions on fresh cases.

Last chapter, a time gave one height. To recover a unique time from a height of ten meters, specify ascent or descent.

In [Calculus](12-calculus-rates.md) we will use pairs of readings again. Does the average speed for a whole run tell you the speed at a particular moment?

## Cross-path connections

Take the receipt to [Models and Uncertainty](../nature/07-models-and-uncertainty.md). Does one good estimate guarantee another? In [Money, Credit and Debt](../society/06-money-credit-and-debt.md), recording only incoming loan proceeds misses what simultaneous change?

Compare recognizing a graph and drawing it from scratch in [Learning and Mastery](../craft/03-learning-and-mastery.md). Cover the table and sketch again. In [Institutions and Cooperation](../society/05-institutions-and-cooperation.md), what rule changes the payoff even when the people stay the same?

## Reinvent It Yourself

Close the book. Work through the tasks below on your own. The focus here is on the process, not the standard answer.

1. In one sentence, say why the domain is part of the model.
2. Work out $f(2)$ and $f(10)$ from Example 1, and say what each means.
3. For "monthly phone bill = 58 dollars + data unit price $\times$ extra usage," write the domain and two assumptions.
4. Name a formula you have seen that was used past its breaking point, and say which assumption it broke.
5. A map may omit side roads. Give an example of a detail a model leaves out. What records could reveal whether that omission matters?

**Try a new case** Each box holds at most six pins. What is the minimum number of boxes for 20 pins? What does dividing by six leave out? Before checking, rate your confidence.

<details>
<summary>Reference points</summary>

1. The domain specifies allowed inputs. Billed distance may be zero after the meter starts but cannot be negative.
2. $f(2)=13$ (has not passed the base distance); $f(10)=13+2.5\times7=30.5$ (ten kilometers costs 30.5 dollars).
3. Domain: extra usage $\ge 0$. Assumptions: monthly fee is fixed, unit price does not change, no coupons considered.
4. Suppose population grew by 100 each year. A straight-line projection assumes the same net increase. Recheck it against records if resources, policy or migration change.
5. A fare model based on distance alone may omit waiting fees. Compare itemized fares and waiting times for trips of equal length on the same tariff. If the extra charge is a night surcharge, check departure times instead.

**Check and retry** Three boxes hold 18 and two pins remain. You need four. Revisit what the output represents. Boxes come in whole units. Try 18 pins. Exactly three boxes suffice.

</details>

**Try again** A box holds at most six. Red and blue pieces must stay separate. What is the minimum number of boxes for seven red and five blue?

<details><summary>Check the second attempt</summary>

Six red fill one box and the remaining red needs another. Blue takes a third. Using only the total would confuse this case with six of each color. A split of six each needs only two boxes. Allow mixing and two boxes also fit seven red and five blue.

</details>

---

**Thinking moves you practiced in this chapter**: pull out hidden assumptions + return to experience

The difference between the two ten-kilometer fares was a clue. Writing down the assumption of no waiting charge told you where to check. To recall the domain, compare zero kilometers with minus five.

---

Mark your progress on the [learning path page](../learning_path.md) when you are ready. If something does not hold, follow the prerequisite chain back to patch it, then come back.
