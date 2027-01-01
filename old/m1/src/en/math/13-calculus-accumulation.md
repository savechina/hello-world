---
title: "Calculus (Part 2): Accumulation and Area"
path: math
lang: en
difficulty: advanced
order: 13
prerequisites:
  - "12-calculus-rates.md"
estimated_read_minutes: 12
concepts:
  - integral-accumulation
assessment_points:
  - connect-rate-and-area
models:
  - compounding
  - marginal-thinking
values:
  - rationality
  - long-termism
self_check: true
misconceptions:
  - "The integral is an area formula"
  - "Differentiation and integration have no relation"
sources:
  - "Strogatz, Infinite Powers (2019)"
  - "Apostol, Calculus, Vol. 1 (1991)"
  - "Theory of proportions and methods of exhaustion. https://archimede.dimai.unifi.it/archimede/archimede_NEW_inglese/mostra_calcolo/guida/node2.html"
---

# Calculus (Part 2): Accumulation and Area

## Who this is for

In the last chapter, we stared at a single instant and asked: how fast is the change right now? This chapter turns the question around. If every instant is changing, and you add them all up, how much has changed in total? If you want to know how a total gets built up — a stretch of road, a total cost, a pool of water — this chapter is for you.

## What you will learn

You will be able to build a definite integral from narrow strips, compute a net change and identify what else you need to find the final amount.

- Explain why area can stand for accumulation.
- Follow the construction from summing narrow strips to the definite integral, and actually compute the sums with real numbers.
- Use the fundamental theorem to turn an integral into an antiderivative difference, and check the same result against the rectangle sums.
- Spot the accumulation point of view on two old friends: compound interest and marginal thinking.

## Prerequisites

- Prior chapter: [12-calculus-rates.md](12-calculus-rates.md)
- Estimated reading time: 12 minutes
- Path position: chapter 13 in the math path, 14 in total.

You learned the area of a rectangle in middle school — base times height. This chapter you will glue together countless very narrow rectangles and compute the area of a shape with a curved edge.

> Recall: Chapter 12 was about how fast things change at an instant, which is the derivative.

## Opening

> **Stop and Think**: The inlet meter reads 5 liters per minute after one minute and 8 after two. Must 13 liters have entered? Sketch two histories that fit both readings.

If the rate stayed at 5 for the first minute and switched to 8 immediately after the reading, the volume was 5 × 1 + 8 × 1 = 13 liters. Suppose instead that the inlet was closed for the first half of each minute and ran at the displayed rate for the second half. Then only 5 × 0.5 + 8 × 0.5 = 6.5 liters entered.

**What did you just discover?** The meter reports a rate at an instant. The true average rate times the duration gives the exact volume for that interval. Substituting the final reading for that average introduces a possible error.

## Historical context

More than two thousand years ago, Archimedes studied the region between an arc of a parabola and the line joining its ends. He drew a triangle inside it, then added triangles in the two gaps and repeated the process. Using this method of exhaustion, he proved that the area was exactly four thirds of the area of his particular first triangle.

It is an established fact that Newton and Leibniz developed calculus independently in the seventeenth century. Today the fundamental theorem of calculus connects rates and accumulation. See Volume 1 of Apostol’s *Calculus* for the theorem.

We can borrow one question from this history. After an estimate, how much could still be missing? Let’s use rectangles to bound the error.

## Core concepts

### A Curved Shape's Area Must Be Approached with Narrow Strips

Now start at 2 liters per minute and increase the rate steadily by 3 liters per minute every minute. Mark minutes 0, 1, 2, 3 and 4 on a line. Write the rates 2, 5, 8, 11 and 14 beside them.

> **Stop and Think**: Use the reading at the start of each minute, then repeat with the reading at the end. Which estimate is high? How far apart would the estimates be with half-minute intervals?

The rate rises throughout, so each starting reading is the lowest in its interval. The lower estimate is (2 + 5 + 8 + 11) × 1 = 26 liters. The upper estimate is (5 + 8 + 11 + 14) × 1 = 38 liters. Subtract the two rows. The shared readings 5, 8 and 11 cancel, leaving (14 − 2) × 1 = 12 liters.

**What did you just discover?** With half-minute intervals the interior readings still cancel. The gap is (14 − 2) × 0.5 = 6 liters. The true volume lies between the estimates. Try intervals of 0.1 minute and check whether you get a gap of 1.2 liters.

Plot time horizontally and rate vertically. Duration times rate gives the area of a rectangle. Minutes times liters per minute gives liters. At minute $x$ the rate is $f(x)=3x+2$. Divide the four minutes into $n$ equal intervals of width $\Delta x=4/n$. The table uses the rate at each right endpoint.

| Strips $n$ | Width $\Delta x$ | Right-endpoint heights | Height sum | Area sum |
| --- | --- | --- | --- | --- |
| 4 | 1 | $5,8,11,14$ | 38 | 38 |
| 10 | 0.4 | from 3.2 up to 14, stepping by 1.2 | 86 | 34.4 |
| 100 | 0.04 | from 2.12 up to 14, stepping by 0.12 | 806 | 32.24 |
| 1000 | 0.004 | from 2.012 up to 14, stepping by 0.012 | 8006 | 32.024 |

For 10 intervals, pair the first and last values to get 3.2 + 14 = 17.2. Move inward one pair. One value increases by 1.2 and the other decreases by 1.2. Each pair has the same sum. Five pairs give 17.2 × 5 = 86. Multiply by 0.4 minute to get 34.4 liters. Try the row for 100 intervals yourself.

Here the gap is $12\times 4/n=48/n$, which can become arbitrarily small. The right endpoint estimates approach 32 liters from above. More generally, split $[a,b]$ into $n$ equal parts of width $\Delta x=(b-a)/n$. Pick a point $x_i$ in part $i$. The symbol $\sum$ adds the results from part 1 through part $n$. The rectangle sum you found is called a Riemann sum.

$$\sum_{i=1}^{n} f(x_i)\,\Delta x$$

For a function continuous on this closed interval, as the widths tend to zero the sums approach the same number for every choice of sample points. This number is the definite integral. Convergence does not guarantee a smaller error at every step.

$$\int_a^b f(x)\,dx=\lim_{n\to\infty}\sum_{i=1}^{n} f(x_i)\,\Delta x$$

If you forget this formula, walk back through the inlet readings and rebuild the two bounds before subtracting them. On the graph count area above the axis as positive and area below it as negative.

![Area under a curve and accumulation](../../images/area-under-curve.svg)

*A curved shape cut into narrower and narrower strips. The sum of the strip areas approaches the area under the curve.*

### How accurate is one strip?

During the first minute the net rate rises steadily from 2 to 5 liters per minute. Using the last reading gives 5 × 1 = 5 liters. But the rate was lower almost the whole time. Under the line sits a rectangle of height 2 plus a triangle of height 3. Both have width 1 minute. The gain is 2 × 1 + 3 × 1 ÷ 2 = 3.5 liters. The rectangle based on the last reading overstates it by 1.5 liters.

The true average rate times the duration gives the exact change. A single reading usually gives an estimate. For a continuous rate, sufficiently fine strips bring the sum of signed areas as close to the net change as we wish.

One last step connects accumulation and rate of change.

### Differentiation and integration are two sides of the same thing

One tank starts with 5 liters and another with 20. Water flows into each at 2 liters per minute for 3 minutes. Both gain 6 liters, yet they finish with 11 and 26 liters.

Look at the rising line again. At minute 4 the rectangle underneath has height 2 and width 4, giving 2 × 4 = 8. Above it is a triangle of height 14 − 2 = 12 and base 4. Its area is 12 × 4 ÷ 2 = 24. Together they give 8 + 24 = 32 liters.

Replace 4 by $x$. The rectangle gives $2x$. The triangle has height $3x$ and area $3x\times x/2$. Adding them gives the accumulated volume $F(x)=2x+\frac32 x^2$. Check with the previous chapter’s difference quotient. Over an extra $h$ minutes the increase is $2h+\frac32(2xh+h^2)$. Divide by nonzero $h$ to get $2+3x+\frac32 h$. As $h$ tends to zero, the rate $2+3x$ returns.

A function satisfying $F'(x)=f(x)$ is called an antiderivative of $f$. Here $F(4)-F(0)=32-0=32$. Add 5 initial liters at both ends and the difference remains 37 − 5 = 32 liters. This example illustrates why we subtract the starting value. The next theorem applies to continuous rates in general. We have checked one case.

$$\int_a^b f(x)\,dx = F(b)-F(a)$$

For a continuous rate, integrating from start to finish gives the final value minus the initial value. This is one use of the fundamental theorem of calculus. Add the initial value to recover the final one.

## Common misconceptions

**Misconception one: The integral is an area formula.**

Walk 3 meters east and 2 meters west. You traveled 5 meters and ended up 1 meter east of your starting point. Integrating speed gives distance. If east is positive and west negative, integrating signed velocity gives displacement.

**Misconception two: Differentiation and integration have no relation.**

Could you tell which tank started fuller by looking at the flow rates alone? Adding a constant leaves the derivative unchanged. Integrating the rate alone cannot tell us which starting amount we had.

## Examples

The cost rate for a product is $c(x)=3x+2$, meaning each additional unit raises the cost at this rate. The table in Core Concepts already walked the rectangle sums from 38 through 34.4, 32.24, and 32.024 toward the change in cost on $[0,4]$; now check the same number with the fundamental theorem. The antiderivative is $F(x)=\frac{3}{2}x^2+2x$ — differentiate it and you get $3x+2$ back — and putting in the two ends gives the same 32 you watched the sums approach, $F(4)=24+8=32$ against $F(0)=0$:

$$\int_0^4 (3x+2)\,dx = \left[\frac{3}{2}x^2+2x\right]_0^4 = (24+8)-0 = 32$$

From 0 to 4 the trapezoid has parallel sides of 2 and 14 and height 4. Its area is $(2+14)/2 \times 4=32$. All three methods give an increase of 32 yuan. With a fixed setup cost of 10 yuan, the total is 10 + 32 = 42 yuan.

Use [marginal thinking](../mental_models.md#marginal-thinking-marginal-thinking) to track how fast costs change with output. Add the starting cost to find the total.

Return to compound growth in Chapter 3. Starting with 100 at 10% for one year gives 110. Split the same nominal annual rate into two half-year periods at 5% each and you get $100×1.05×1.05=110.25$. Changing the interval requires adjusting the rate per period. To integrate the gain, we need the rate at which the balance grows at each instant.

## Author's note

A rough test I use for whether someone really understands the integral is to ask them to explain "cutting into strips" to a friend: why cut, how to add after cutting, what happens as the cuts get finer and finer. The places they cannot explain smoothly are usually the places they have not thought through themselves. That tells you more than getting ten problems right.

The accumulation point of view has one more practical reminder: each day's small increase looks small on its own, but added up over a year it goes past intuition. This is the [compounding model](../mental_models.md#compounding-compounding-and-accumulation) showing up along the time dimension. Seeing the real scale that small increases reach when repeated is much more reliable than leaning on willpower.

## Practical takeaways

When you meet a "total amount" problem, ask two questions. First, what is the rate — how much is happening per unit of time or per unit of quantity. Second, what is this rate accumulating over — time, output, or distance.

Subtract outflow from inflow to find the change in water volume. Add the initial volume to find how much water is there now. Costs work the same way.

## Summary and next steps

Two tanks have the same continuous net flow rate. One starts empty and the other holds 5 liters. If the integral of the rate over time is 32 liters, each tank gains 32 liters. They end with 32 and 37 liters. Chapter 12 asks how fast the amount changes at an instant. Chapter 13 adds up those changes. To recover the amount, you also need the starting level.

The next chapter is the close of the path. We pull the fourteen chapters into one thread and do a comprehensive self-check.

For a look at how small daily increments compound into large totals, see [../common-sense/07-life-systems.md](../common-sense/07-life-systems.md), where the same accumulation pattern drives habit formation.

For more on how the idea of building a whole from small pieces connects to understanding living systems, see [../nature/01-systems-beauty.md](../nature/01-systems-beauty.md), where feedback loops and stock-and-flow thinking follow the same accumulation logic.

## Reinvent It Yourself

Do not look anything up. Finish the following from memory.

1. In your own words, say why area can stand for accumulation.
2. Starting from "summing narrow strips," compute the right-endpoint rectangle sums for $c(x)=3x+2$ on $[0,4]$ with $n=4$, $n=10$, and $n=100$: write each strip's height, add them, multiply by $\Delta x$, and watch where the sums head. Then write the limit form of the definite integral.
3. Give an example where "marginal + accumulation" appear as a pair.

**Try a new case** A cart moves east at 3 m/s for 4 seconds and west at 2 m/s for 3 seconds. Where does it finish and how much does the distance counter add? Work alone and mark the step you feel least sure about.

A tank starts with 7 liters. Net inflow rises linearly from 2 to 6 liters per minute in 4 minutes. How much is in the tank at the end? What if only the endpoint rates are known?

<details><summary>Reference points</summary>

1. A sampled rate times the duration estimates the change in one interval. For a continuous rate, the sum approaches the net change as the strips narrow. Subtract areas below the axis. Add the initial value to recover the final value.
2. Numeric chain: the area sums are 38 for $n=4$, 34.4 for $n=10$, and 32.24 for $n=100$, each one closer to 32. In general $\int_a^b f(x)\,dx = \lim_{n\to\infty}\sum_{i=1}^{n} f(x_i)\,\Delta x$, where $\Delta x=\frac{b-a}{n}$.
3. Marginal cost is the derivative of total cost with respect to output. Integrate it for the change in cost, then add the starting cost.

**Check and retry** It goes 12 m east and 6 m west. It ends 6 m east of its start after traveling 18 m. If you got 18 twice, revisit signed change. Turn the second leg east and both quantities have magnitude 18 m.

The base flow adds 2×4 = 8 liters. The triangular excess adds 4×4÷2 = 8 liters, so the final amount is 7+8+8 = 23 liters. If the rate stays at 2 for two minutes and then rises linearly to 6, the triangle halves and the tank ends with 19 liters.

</details>

---

**Thinking moves you practiced in this chapter**: push to the extreme + return to experience

Subtract the two rows of readings. Why do the middle terms cancel? If the rate rises and then falls, must the endpoints still bound it?

---

Mark your progress on the [learning path page](../learning_path.md) when you are ready. If something does not hold, follow the prerequisite chain back to patch it, then come back.
