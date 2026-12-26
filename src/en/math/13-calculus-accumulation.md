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
---

# Calculus (Part 2): Accumulation and Area

## Who this is for

In the last chapter, we stared at a single instant and asked: how fast is the change right now? This chapter turns the question around. If every instant is changing, and you add them all up, how much has changed in total? If you want to know how a total gets built up — a stretch of road, a total cost, a pool of water — this chapter is for you.

## What you will learn

By the end of this chapter, you will be able to re-derive the definite integral from rectangle sums, verify the fundamental theorem of calculus with your own arithmetic, and read a running total off a rate.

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

The reservoir's inlet has been open all day, but the flow rate keeps changing: slow in the morning, fast after the heavy rain. You want to know how much water came in today. How would you compute it?

> **Stop and Think**: The inlet has been open all day. The flow rate keeps changing — slow in the morning, fast in the afternoon. You want to know how much water came in today. Think of a method before reading on.
> Answer from intuition before reading on.

One guess is to add up the flow at every instant. This idea is natural, but on closer look there is a problem. "Every instant" takes up almost no time. The amount of water in one instant is almost zero. Add up infinitely many "almost zero" amounts. What do you get?

**What did you just discover?** You want to add up infinitely many "almost zero" amounts. This seemingly impossible addition is exactly the problem the integral was built to solve.

Area gives this problem a clean answer: draw the flow rate as a curve, and the area under the curve is the total water for the day. What this chapter does is make the intuition "area equals accumulation" hold up to hard questions, and give it a definition that bears weight.

## Historical context

The integral began as a measurement problem: shapes with curved edges resisted every exact formula people had. More than two thousand years ago, Archimedes ran into it when he had to compute the area of a shape with a curved edge. He used the method of exhaustion: cut the shape into a sequence of straight-edged strips that get narrower and narrower, let the straight-edged shape approximate the curved one step by step, until the error is small enough to accept. The point of this move is not to measure right the first time. It is to admit you cannot measure right at the start, and then use cutting to press the error down bit by bit.

By the 1600s, Newton and Leibniz connected "cutting and approximating" with "differentiating" into one system. The fundamental theorem of calculus is the core result they built in the 17th century. This is an established fact in the history of mathematics. Apostol's *Calculus*, Volume 1, gives a detailed account of it.

This thread shows one thing: when people in the ancient world handled accumulation problems, they relied on cutting and approximating. Today's notation for the definite integral has changed the symbols, but it does the same work.

## Core concepts

### A Curved Shape's Area Must Be Approached with Narrow Strips

The way to add up infinitely many "almost zero" amounts is to cut the interval into narrow strips, estimate each strip as an average rate times its duration, and watch what happens as the cuts get finer. Suppose you cut the day into 4 segments, and use average flow rate times duration to estimate the water in each. Which is more accurate, cutting into 4 or cutting into 100? Why?

> **Stop and Think**: Suppose you cut the day into 4 segments, and use average flow rate times duration to estimate the water in each. Which is more accurate, cutting into 4 or cutting into 100? Why? Give your gut answer before reading on.
> Answer from intuition before reading on.

You might think of this: the finer you cut, the closer the estimate. This intuition is right. Split the interval $[a,b]$ into $n$ equal parts, and call the width of each part $\Delta x$. Pick a height $f(x_i)$ in each part. Now each part is approximately a narrow rectangle. Its area is "height times width," which is $f(x_i)\Delta x$.

**What did you just discover?** The finer you cut, the closer the estimate gets to the truth. The limit of "letting the narrow strips get infinitely fine" is the exact value.

The reservoir's rate is awkward to write down exactly, so run the cut-and-sum move once on a function you can compute. Let $f(x)=3x+2$ on the interval $[0,4]$, and take the height of each strip at its right endpoint. Cutting finer and finer gives:

| Strips $n$ | Width $\Delta x$ | Right-endpoint heights | Height sum | Area sum |
| --- | --- | --- | --- | --- |
| 4 | 1 | $5,8,11,14$ | 38 | 38 |
| 10 | 0.4 | from 3.2 up to 14, stepping by 1.2 | 86 | 34.4 |
| 100 | 0.04 | from 2.12 up to 14, stepping by 0.12 | 806 | 32.24 |
| 1000 | 0.004 | from 2.012 up to 14, stepping by 0.012 | 8006 | 32.024 |

Check the first row by hand: $\Delta x=1$, and the heights are $f(1)=3\times1+2=5$, $f(2)=8$, $f(3)=11$, $f(4)=14$, so the area sum is $(5+8+11+14)\times1=38$. The table shows the sums falling from 38 through 34.4 and 32.24 to 32.024, closing in on 32 from above. Adding up the areas of the $n$ narrow strips gives what is called a Riemann sum. What you just found — "slice, sum, take the limit" — written in math, is:

$$\sum_{i=1}^{n} f(x_i)\,\Delta x$$

Let the strips get infinitely fine, and this sum settles down. It stops jumping around. This limit is the definite integral:

$$\int_a^b f(x)\,dx$$

If you forget this symbol, walk back through cutting the reservoir and the table above and rebuild it: the finer you cut, the closer to the truth.

On a graph, it is exactly the area under the curve.

![Area under a curve and accumulation](../../images/area-under-curve.svg)

*A curved shape cut into narrower and narrower strips. The sum of the strip areas approaches the area under the curve.*

### Area Can Stand for Accumulation Because Each Strip Is a Small Accumulation

Area can stand for accumulation because each piece of area is itself a small accumulation. Think of $f$ as the rate of flow, and the horizontal axis as time. Each narrow strip is "rate times a short stretch of time," which is the small amount of water that flowed in during that short stretch. Put all the narrow strips together, and you have the total water from start to finish.

Strogatz uses many physics examples in *Infinite Powers* to make this point: the physical meaning of the integral is accumulation. Area is its projection on the graph.

One last step connects accumulation and rate of change.

### Differentiation and integration are two sides of the same thing

Differentiation and integration are inverse moves, and the fundamental theorem turns that idea into arithmetic you can check. In Chapter 12, you invented the derivative (cutting the total into instants). In this chapter, you invented the integral (putting the instants back into a total). Now put the two inventions side by side.

$F'(x)=f(x)$ means $F$ is an antiderivative of $f$, which is to say $f$ is the rate of change of $F$. An antiderivative is not magic; you find it by asking the derivative question in reverse. For the rate $f(x)=3x+2$ above, ask: which function changes at rate $3x+2$? The candidate $F(x)=\frac{3}{2}x^2+2x$ can be checked on the spot by differentiating: $\frac{d}{dx}\left(\frac{3}{2}x^2+2x\right)=3x+2$ — the rate you started with. The constant term is taken to be 0, because differentiating a constant adds nothing. Now put in the two ends. $F(4)=\frac{3}{2}\times16+2\times4=24+8=32$, and $F(0)=0$, so $F(4)-F(0)=32$ — exactly the value the rectangle sums were closing in on. Since $f$ computes the rate of accumulation, summing $f$ from $a$ to $b$ should equal the difference of $F$ at those two ends:

$$\int_a^b f(x)\,dx = F(b)-F(a)$$

Differentiating and integrating are two inverse steps: one cuts the total to look at the instant, the other puts the instants back into a total. This is the fundamental theorem of calculus. It turns computing area from "cutting into infinitely many strips" into "finding an antiderivative and subtracting" — and as the check above showed, the two roads land on the same number.

## Common misconceptions

**Misconception one: The integral is an area formula.**

Walk 3 meters east and 2 meters west. You traveled 5 meters and ended up 1 meter east of your starting point. Integrating speed gives distance. If east is positive and west negative, integrating signed velocity gives displacement.

**Misconception two: Differentiation and integration have no relation.**

Textbooks often put derivatives and integrals in separate chapters, and the exercises are done separately. They look like two unrelated sets of tricks. This impression is natural. After all, one is "cutting" and the other is "putting together." The directions of the moves are opposite. But you already found their relation: cut the total into instants, then put them back together, and what you get back is the same as what you started with. The fundamental theorem of calculus is what guarantees this.

## Examples

The cost rate for a product is $c(x)=3x+2$, meaning each additional unit raises the cost at this rate. The table in Core Concepts already walked the rectangle sums from 38 through 34.4, 32.24, and 32.024 toward the change in cost on $[0,4]$; now check the same number with the fundamental theorem. The antiderivative is $F(x)=\frac{3}{2}x^2+2x$ — differentiate it and you get $3x+2$ back — and putting in the two ends gives the same 32 you watched the sums approach, $F(4)=24+8=32$ against $F(0)=0$:

$$\int_0^4 (3x+2)\,dx = \left[\frac{3}{2}x^2+2x\right]_0^4 = (24+8)-0 = 32$$

From 0 to 4 the trapezoid has parallel sides of 2 and 14 and height 4. Its area is $(2+14)/2 \times 4=32$. All three methods give an increase of 32 yuan. With a fixed setup cost of 10 yuan, the total is 10 + 32 = 42 yuan.

Use [marginal thinking](../mental_models.md#marginal-thinking-marginal-thinking) to track how fast costs change with output. Add the starting cost to find the total.

Compound interest paints the same picture. The compound interest formula from Chapter 3, $y=a(1+r)^t$, is discrete accumulation — settled once per period. Shrink the settlement interval to infinitely small, and it becomes continuous accumulation, which is the integral. Apostol's *Calculus* starts from this thread and makes the unity of discrete and continuous very clear.

## Author's note

A rough test I use for whether someone really understands the integral is to ask them to explain "cutting into strips" to a friend: why cut, how to add after cutting, what happens as the cuts get finer and finer. The places they cannot explain smoothly are usually the places they have not thought through themselves. That tells you more than getting ten problems right.

The accumulation point of view has one more practical reminder: each day's small increase looks small on its own, but added up over a year it goes past intuition. This is the [compounding model](../mental_models.md#compounding-compounding-and-accumulation) showing up along the time dimension. Seeing the real scale that small increases reach when repeated is much more reliable than leaning on willpower.

## Practical takeaways

When you meet a "total amount" problem, ask two questions. First, what is the rate — how much is happening per unit of time or per unit of quantity. Second, what is this rate accumulating over — time, output, or distance.

Subtract outflow from inflow to find the change in water volume. Add the initial volume to find how much water is there now. Costs work the same way.

## Summary and next steps

The integral gathers infinitely many small amounts into a total. Area is the most intuitive picture of this idea. Differentiation and integration are inverse operations, linked into one body by the fundamental theorem. Now both halves of calculus are in place: Chapter 12 looks at the instant, Chapter 13 looks at the total.

The next chapter is the close of the path. We pull the fourteen chapters into one thread and do a comprehensive self-check.

For a look at how small daily increments compound into large totals, see [../common-sense/07-life-systems.md](../common-sense/07-life-systems.md), where the same accumulation pattern drives habit formation.

For more on how the idea of building a whole from small pieces connects to understanding living systems, see [../nature/01-systems-beauty.md](../nature/01-systems-beauty.md), where feedback loops and stock-and-flow thinking follow the same accumulation logic.

## Reinvent It Yourself

Do not look anything up. Finish the following from memory.

1. In your own words, say why area can stand for accumulation.
2. Starting from "summing narrow strips," compute the right-endpoint rectangle sums for $c(x)=3x+2$ on $[0,4]$ with $n=4$, $n=10$, and $n=100$: write each strip's height, add them, multiply by $\Delta x$, and watch where the sums head. Then write the limit form of the definite integral.
3. Give an example where "marginal + accumulation" appear as a pair.

<details><summary>Reference points</summary>

1. Each narrow strip is the rate times a short interval, which is a small amount of accumulation. Put them all together and you have the total. On the graph, that is the area.
2. Numeric chain: the area sums are 38 for $n=4$, 34.4 for $n=10$, and 32.24 for $n=100$, each one closer to 32. In general $\int_a^b f(x)\,dx = \lim_{n\to\infty}\sum_{i=1}^{n} f(x_i)\,\Delta x$, where $\Delta x=\frac{b-a}{n}$.
3. Marginal cost is the derivative of total cost with respect to output. Integrate it for the change in cost, then add the starting cost.

</details>

---

**Thinking moves you practiced in this chapter**: push to the extreme + return to experience

Cut the day into 4 segments, 100 segments, infinitely many. In pushing to the extreme, you invented the integral. If you forget the integral symbol, walk back to "cutting the reservoir" and rebuild it.

---

Mark your progress on the [learning path page](../learning_path.md) when you are ready. If something does not hold, follow the prerequisite chain back to patch it, then come back.
