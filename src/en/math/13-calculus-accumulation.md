---
title: "Calculus (Part 2): Accumulation and Area"
path: math
lang: en
difficulty: advanced
order: 13
prerequisites:
  - "12-calculus-rates.md"
estimated_read_minutes: 20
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
  - "Integration is only a formula for area"
  - "Differentiation and integration have no relation"
sources:
  - "Wiley, Calculus Volume 1, 2nd ed., ISBN 9780471000051. https://www.wiley.com/en-us/shop/general-introductory-mathematics/calculus-volume-1-2nd-edition-p-9780471000051"
  - "OpenStax, Calculus Volume 1, §4.4, Corollaries 1 and 2. https://openstax.org/books/calculus-volume-1/pages/4-4-the-mean-value-theorem"
  - "OpenStax, Calculus Volume 1, §5.2. https://openstax.org/books/calculus-volume-1/pages/5-2-the-definite-integral"
  - "OpenStax, Calculus Volume 1, §5.3. https://openstax.org/books/calculus-volume-1/pages/5-3-the-fundamental-theorem-of-calculus"
  - "MacTutor, A history of the calculus. https://mathshistory.st-andrews.ac.uk/HistTopics/The_rise_of_calculus/"
  - "Strogatz, Infinite Powers (2019)"
  - "Apostol, Calculus, Vol. 1 (1991)"
  - "Theory of proportions and methods of exhaustion. https://archimede.dimai.unifi.it/archimede/archimede_NEW_inglese/mostra_calcolo/guida/node2.html"
---

# Calculus (Part 2): Accumulation and Area

## Who this is for

Chapter 12 took you from a tank’s water volume to the rate at one instant. Now you have a log of rates. How much water came in?

## What you will learn

You will check which readings you need and how far off your estimate could be.

<details><summary>After filling in the log, compare methods</summary>

You will be able to build a definite integral from narrow strips, compute a net change and identify what else you need to find the final amount.

- Use $c(x)=3x+2$ on $[0,4]$ to compute rectangle sums and decide which estimates are too high.
- Write a Riemann sum and the definite integral as a limit. Explain what area measures.
- Use the fundamental theorem of calculus to subtract endpoint values of an antiderivative. Check the result with rectangles.
- Compare costs that change with length and interest credited at set times.

</details>

## Prerequisites

- Prior chapter: [Finding a Rate](12-calculus-rates.md)
- Estimated reading time: 20 minutes
- Path position: chapter 13 in the math path, 14 in total.

Start with rectangle and triangle areas. Later, as in Chapter 12, hold one time fixed, divide a change by elapsed time and shrink the interval.

> Recall how we measured volume in liters. What unit did we use for the rate?

## Opening

The log asks how much water entered in two minutes. The previous shift left only two readings of the flow rate. Suppose the valve can change settings instantly. If a reading coincides with a switch, use the rate immediately before the switch.

> **Stop and Think**: The inlet meter reads 5 liters per minute after one minute and 8 after two. Must 13 liters have entered? Sketch two histories that fit both readings.

If the rate stayed at 5 for the first minute and switched to 8 immediately after the reading, the volume was 5 × 1 + 8 × 1 = 13 liters. Suppose instead that the inlet was closed for the first half of each minute and ran at the displayed rate for the second half. Then only 5 × 0.5 + 8 × 0.5 = 6.5 liters entered.

**What did you just discover?** The end readings leave open whether water entered in the first half of each minute. The true average rate times duration gives the exact volume. Substituting the final reading for that average introduces a possible error.

## Historical context

More than two thousand years ago, Archimedes studied the region between an arc of a parabola and the line joining its ends. He used that segment as the base of a triangle and chose the point on the arc farthest from the line as its third vertex, then added triangles in the two gaps and repeated. He also bounded the area still uncovered. By this method of exhaustion, he proved the area was exactly four thirds of that first triangle.

It is an established fact that Newton and Leibniz developed calculus independently in the seventeenth century. Today the fundamental theorem of calculus connects rates and accumulation. See Volume 1 of Apostol’s *Calculus* for the theorem.

We can borrow one question from this history. After an estimate, how much could still be missing? Let’s use rectangles to bound the error.

## Core concepts

### How do two sets of rectangles bound the volume?

Assume no water leaves the tank and it never overflows. Now start at 2 liters per minute and increase the rate steadily by 3 liters per minute every minute. Mark minutes 0, 1, 2, 3 and 4 on a line. Write the rates 2, 5, 8, 11 and 14 beside them.

> **Stop and Think**: Use the reading at the start of each minute, then repeat with the reading at the end. Which estimate is high? How far apart would the estimates be with half-minute intervals?

<details><summary>Check the one-minute and half-minute estimates</summary>

The rate rises throughout, so each starting reading is the lowest in its interval. The lower estimate is (2 + 5 + 8 + 11) × 1 = 26 liters. The upper estimate is (5 + 8 + 11 + 14) × 1 = 38 liters. Subtract the two rows. The shared readings 5, 8 and 11 cancel, leaving (14 − 2) × 1 = 12 liters.

In half a minute the rate increases by $3÷2=1.5$ liters per minute. Write all nine readings in a row: 2, 3.5, 5, 6.5, 8, 9.5, 11, 12.5 and 14. Take the first eight as starting readings. They sum to 58, giving 29 liters after multiplying by 0.5. The last eight sum to 70, giving 35 liters.

Each of the seven interior readings occurs once in each sum. Subtract and they cancel. That leaves (14 − 2) × 0.5 = 6 liters, which agrees with 35 − 29. The true volume lies between the estimates. With 0.1-minute intervals the gap is (14 − 2) × 0.1 = 1.2 liters.

</details>

**What did you just discover?** The lowest and highest readings in each interval bound its volume. Which readings appear in both rows and cancel? Divide the time into more equal intervals. Do the two left-over readings change?

Plot time horizontally and rate vertically. Duration times rate gives the area of a rectangle. Minutes times liters per minute gives liters. At minute $x$ the rate is $f(x)=3x+2$. Divide the four minutes into $n$ equal intervals of width $\Delta x=4/n$. The table uses the rate at each right endpoint.

| Strips $n$ | Width $\Delta x$ | Right-endpoint heights | Height sum | Area sum |
| --- | --- | --- | --- | --- |
| 4 | 1 | $5,8,11,14$ | 38 | 38 |
| 10 | 0.4 | from 3.2 up to 14, stepping by 1.2 | 86 | 34.4 |
| 100 | 0.04 | from 2.12 up to 14, stepping by 0.12 | 806 | 32.24 |
| 1000 | 0.004 | from 2.012 up to 14, stepping by 0.012 | 8006 | 32.024 |

For 10 intervals, pair the first and last values to get 3.2 + 14 = 17.2. Move inward one pair. One value increases by 1.2 and the other decreases by 1.2. Each pair has the same sum. Five pairs give 17.2 × 5 = 86. Multiply by 0.4 minute to get 34.4 liters. Try the row for 100 intervals yourself.

Here the gap is $12\times 4/n=48/n$, which can shrink arbitrarily. But what number do the estimates close in on? With four strips the midpoint of 26 and 38 is $(26+38)÷2=32$. With ten strips the right sum is 34.4 and the left sum is smaller by $48÷10=4.8$, giving 29.6. Again the midpoint is 32.

Why does it stay there? List the left readings in increasing order and the right readings in decreasing order. The first pair is 2 and 14, totaling 16. Each time the left reading rises, the right one falls by exactly as much because the rate follows a straight line. All $n$ pairs sum to 16. Multiply by the strip width to get $16n×(4/n)=64$ liters for the two estimates together.

Their midpoint is always 32 liters. The gap is $48/n$ liters, so each estimate is $24/n$ liters from the midpoint. The true volume lies between them for every $n$. Its distance from 32 can therefore be no greater than $24/n$, however small the bound. Only 32 liters fits.

How could a single subdivision refute someone who insists on 33 liters? Try 25 intervals. The upper estimate exceeds 32 by only $24÷25=0.96$ liters. It falls short of 33. For any claimed excess of $d$ liters with $d>0$, take a whole number $n$ greater than $24÷d$. Then $24/n<d$, so even the upper estimate is too low for the claim. For a shortfall, use the lower estimate.

The next shift accepts an error **strictly below** 0.1 liter. If you must use right endpoints, how few equal intervals can you use? Show one failing count and the next that works.

<details><summary>Check the minimum count</summary>

Four intervals overshoot by 6 liters. In general the excess is $24/n$ liters. At 240 intervals we have $24÷240=0.1$, on the boundary. Fewer intervals give a larger error. At 241 we get $24÷241$, below 0.1 for the first time.

</details>

Every reading on this rising line falls between the strip’s end readings. Even sampling midway here and near the left respects both bounds. Try right endpoints on four unit strips to get $5+8+11+14$.

More generally, split $[a,b]$ into $n$ equal parts of width $\Delta x=(b-a)/n$. Pick a point $x_i$ in part $i$. The symbol $\sum$ adds the results from part 1 through part $n$. The rectangle sum you found is called a Riemann sum.

$$\sum_{i=1}^{n} f(x_i)\,\Delta x$$

Keep the first two minutes whole. Split the rest into ever smaller strips. Match all samples after minute two. How far apart are the sums if the first strip uses opposite ends?

<details><summary>Check the first two minutes</summary>

Both sums match after minute two. The wide strip gives 2 × 2 = 4 liters at its start and 8 × 2 = 16 at its end, so they stay 12 liters apart however finely the rest is cut.

Shrinking it to the first minute leaves (5 − 2) × 1 = 3 liters: smaller, not gone. More strips alone guarantee nothing. The theorem’s widest-strip condition rules this out.

</details>

Our proof used a line. A curve can peak inside a strip. For functions continuous on this closed interval, a theorem allows unequal widths. Multiply each reading by its strip’s width and add. As the widest strip shrinks to zero, all choices give one limit. This number is the definite integral. Here it is for equal widths.

$$\int_a^b f(x)\,dx=\lim_{n\to\infty}\sum_{i=1}^{n} f(x_i)\,\Delta x$$

If you forget this formula, walk back through the readings, rebuild both bounds and subtract. Count area above the axis as positive, below as negative. Convergence allows setbacks. One midpoint gives $8×4=32$ exactly. Two right endpoints give $(8+14)×2=44$, off by 12 liters.

![Four right rectangles total 38 liters, including 6 above the line](../../images/area-under-curve.svg)

Look at the four orange triangles. Each is 1 minute wide and 3 liters per minute high. How do they account for the extra 6 liters in the right sum?

### How accurate is one strip?

During the first minute the net rate rises steadily from 2 to 5 liters per minute. Using the last reading gives 5 × 1 = 5 liters. But the rate was lower almost the whole time. Under the line sits a rectangle of height 2 plus a triangle of height 3. Both have width 1 minute. The gain is 2 × 1 + 3 × 1 ÷ 2 = 3.5 liters. The rectangle based on the last reading overstates it by 1.5 liters.

The true average rate times the duration gives the exact change. A single reading usually gives an estimate. For a continuous rate, sufficiently fine strips bring the sum of signed areas as close to the net change as we wish.

One last step connects accumulation and rate of change.

### Differentiation and integration are two sides of the same thing

One tank starts with 5 liters and another with 20. Water flows into each at 2 liters per minute for 3 minutes. How much is in each now? Write the original and added amounts on separate lines.

Both gain 6 liters, yet finish with 11 and 26 liters.

Look at the rising line again. At minute 4 the rectangle underneath has height 2 and width 4, giving 2 × 4 = 8. Above it is a triangle of height 14 − 2 = 12 and base 4. Its area is 12 × 4 ÷ 2 = 24. Together they give 8 + 24 = 32 liters.

Replace 4 by $x$. The rectangle gives $2x$. The triangle has height $3x$ and area $3x\times x/2$. The accumulated volume is $F(x)=2x+\frac32 x^2$. Putting 4 back gives $8+24=32$.

Move from $x$ to $x+h$. The rectangle changes by $2(x+h)-2x=2h$. For the triangle, first subtract squares, $(x+h)^2-x^2=x^2+2xh+h^2-x^2=2xh+h^2$, then multiply by $\frac32$. The combined change is $2h+3xh+\frac32 h^2$. Divide each term by nonzero $h$ to get $2+3x+\frac32 h$. As $h$ tends to zero from either side, the rate $2+3x$ returns.

A function satisfying $F'(x)=f(x)$ is called an antiderivative of $f$. Here $F(4)-F(0)=32-0=32$. Add 5 initial liters at both ends and the difference remains 37 − 5 = 32 liters. This example illustrates why we subtract the starting value. We have checked one straight line. What if the rate rises and falls? Will the derivative of accumulated volume still give the rate?

Try a valve whose rate no longer follows a straight line. Suppose the rate is 8 liters per minute at minute 2. If it stays between 7.9 and 8.1 for the next 0.1 minute, the gain lies between $7.9×0.1=0.79$ and $8.1×0.1=0.81$ liters. Divide by 0.1 and the average lies between 7.9 and 8.1 too. The argument also works on an interval ending at 2.

Continuity at that instant means we can shorten the interval enough to keep every rate within any tolerance of 8. The average then approaches 8 as well. That average is the change in accumulated volume divided by elapsed time, the quotient used for a derivative.

Let $A$ record the volume added since the start, from zero. Inside the interval its derivative is the rate. If you know another antiderivative $F$, can you subtract its readings?

In general, take $a<b$, let $f$ be continuous on $[a,b]$ and let $F$ be continuous there with derivative $f$ in the interior. The fundamental theorem of calculus gives this rule.

$$\int_a^b f(x)\,dx = F(b)-F(a)$$

For a continuous rate, integrating from start to finish gives the final value minus the initial value. This is one use of the fundamental theorem of calculus. Add the initial value to recover the final one.

<details><summary>Why does any antiderivative work?</summary>

In four minutes one record goes from 0 to 32, another from 5 to 37. Can they drift apart? Could $A$ jump at either end? The rate rises to $2+3×4=14$ liters per minute. The first or last 0.01 minute adds at most $14×0.01=0.14$ liter. A continuous rate on a finite closed interval has bounded magnitude. Short enough intervals thus make the change arbitrarily small, even at the ends.

The mean value theorem applies to a function continuous on a closed interval and differentiable inside. Its average rate equals its instantaneous rate somewhere inside. Apply it to $F-A$. The two records have equal derivatives inside, so the difference has derivative zero there. Its average rate is zero over the whole interval and every shorter one.

Thus $F(b)-A(b)=F(a)-A(a)$. Rearranging gives $F(b)-F(a)=A(b)-A(a)$. This is the gain since $A(a)=0$. Now take $f=0$. A meter $F$ reads zero until it jumps to 5 at the end. Inside, $F'(x)=f(x)$ still holds. Compare the integral with the meter change.

Integrating zero gives 0, yet the readings give $5-0=5$. Right before the endpoint the meter still reads zero. Jumping to 5 there breaks continuity.

</details>

### Can two rate readings recover the whole minute?

Both gauges read two liters per minute at the start and end. The first rate stays constant, giving two liters. The second rises linearly to six liters per minute halfway through and falls back to two.

On a rate graph the extra region is a triangle. Its base is one minute and its height is six minus two, or four liters per minute. Multiply and halve to get two extra liters. The second tank gains four liters, twice the first despite identical endpoint rates. A midpoint reading distinguishes the histories. Three readings still leave other curves possible without restrictions between them.

## Common misconceptions

**Misconception one: Integration is only a formula for area.**

Walk 3 meters east and 2 meters west. You traveled 5 meters and ended up 1 meter east of your starting point. Integrating speed gives distance. If east is positive and west negative, integrating signed velocity gives displacement.

**Misconception two: Differentiation and integration have no relation.**

Could you tell which tank started fuller by looking at the flow rates alone? Adding a constant leaves the derivative unchanged. Integrating the rate alone cannot tell us which starting amount we had.

## Examples

Imagine weaving cloth with continuously measurable output. At $x$ meters the cost is rising at $c(x)=3x+2$ yuan per meter. The rate starts at 2 and reaches 5 after one meter. How much does that first meter add? The water example’s rectangle and triangle give $2+3÷2=3.5$ yuan. Using the final rate throughout overstates the cost.

The same table gives estimates in yuan. For four meters, 38, 34.4, 32.24 and 32.024 approach 32. Check with the fundamental theorem. An antiderivative is $F(x)=\frac{3}{2}x^2+2x$. Differentiate it to recover $3x+2$. At 4 we get $\frac{3}{2}\times16+2\times4=24+8=32$. At zero we get zero. Subtract to find the increase.

$$\int_0^4 (3x+2)\,dx = \left[\frac{3}{2}x^2+2x\right]_0^4 = (24+8)-0 = 32$$

From 0 to 4 the trapezoid has parallel sides of 2 and 14 and height 4. Its area is $(2+14)/2 \times 4=32$. All three methods give an increase of 32 yuan. With a fixed setup cost of 10 yuan, the total is 10 + 32 = 42 yuan.

The mill now makes four samples and bills for finishing each. The fees are 5, 8, 11 and 14 yuan. Those match the readings at the end of each meter. Can you copy the 32 yuan answer?

Each fee covers a whole item. Add them to get 5 + 8 + 11 + 14 = 38 yuan. Over the first meter the rate rose evenly from 2 to 5 yuan per meter, averaging 3.5. Charging the final rate for the whole meter would add 5 − 3.5 = 1.5 yuan. The same excess on four meters gives 4 × 1.5 = 6 yuan. That accounts for the 38 − 32 = 6 yuan difference.

Use [marginal thinking](../mental_models.md#marginal-thinking-marginal-thinking) to track how fast costs change with output. Add the starting cost to find the total.

Return to compound growth in Chapter 3. Starting with 100 at 10% for one year gives 110. Split the same nominal annual rate into two half-year periods at 5% each and you get $100×1.05×1.05=110.25$. Changing the interval requires adjusting the rate per period. To integrate the gain, we need the rate at which the balance grows at each instant.

### How do you find an antiderivative without being given one?

Water only flows in. This time the meter shows the rate alone. At minute $t$ it reads $6t^2$ liters per minute. It reads 6 at minute 1 and 24 at minute 2. Jo averages the two readings and multiplies by one minute to get 15 liters. The straight line in the earlier problem has become a curve. Does her shortcut still work?

> **Stop and Think**: Propose a rule for the volume and a way to test it. Even without the starting amount, how can you check whether the rule gives the right gain?

<details><summary>A hint from the last chapter</summary>

Which volume had a quadratic rate?

</details>

<details><summary>Work back from the rate, then check forwards</summary>

In the last chapter $t^3$ gave a rate of $3t^2$. We want twice that. Double both readings and their difference doubles. The interval stays the same, so the average rate doubles. Taking the limit doubles the instantaneous rate too. Try $F(t)=2t^3$.

Check forwards. Its derivative is $2×3t^2=6t^2$, exactly the given rate. Now calculate both ends. We have $F(2)=2×8=16$ and $F(1)=2×1=2$. The gain is $16-2=14$ liters. Jo overestimated by $15-14=1$ liter.

Why did the shortcut fail? Halfway along a straight line from 6 to 24 the value is 15. At minute 1.5 the actual rate is $6×1.5×1.5=13.5$ liters per minute. Joining the endpoints with a line changed the rate in between. One midpoint reveals the mismatch; only accumulation gives the total error.

</details>

**What did you just discover?** Start with a function you can differentiate, adjust its multiplier and check by differentiating. The 14 liters measure the gain. With 7 liters already present at minute 1, the tank holds $7+14=21$ liters at minute 2. The rate alone cannot tell you the final volume.

## Author's note

I ask a friend to draw a curving rate graph and hand me the pen. Why cut it into strips? How do a strip’s two measurements give an amount? What justifies the limit? When I stumble I go back to those two rows.

I write units beside a narrow strip. Minutes times liters per minute give water volume. Meters times yuan per meter give cost. I know what I am adding when the units still fit after the problem changes.

Try [compounding and accumulation](../mental_models.md#compounding-compounding-and-accumulation). Saving one coin a day without interest adds ten coins in ten days. Compound interest arises when earlier interest earns interest too. For periodic credits, calculate each period separately. Integrating a continuous rate requires a model for how the balance changes between dates.

## Practical takeaways

For a total, first identify what each entry records. A fee for a whole item adds directly. For a rate, ask what to multiply it by. Is it time, output or distance?

Subtract outflow from inflow to find the change in water volume. Add the initial volume to find how much water is there now. Costs work the same way.

## Summary and next steps

Two tanks have the same continuous net flow rate. One starts empty and the other holds 5 liters. If the integral of the rate over time is 32 liters, each tank gains 32 liters. They end with 32 and 37 liters. Chapter 12 asks how fast the amount changes at an instant. Chapter 13 adds up those changes. To recover the amount, you also need the starting level.

The next chapter is the close of the path. We pull the fourteen chapters into one thread and do a comprehensive self-check.

## Connections across paths

In [Financial Cycles](../society/08-financial-cycles.md), compare outstanding debt with new borrowing this month. Given last month’s balance, what else could increase or decrease it?

In [Motivation, Goals, and Habits](../life/02-motivation-goals-and-habits.md), compare adding one minute of practice daily with increasing the previous duration by one percent. Which column would you add for a weekly total?

In [Systems and Feedback](../nature/01-systems-and-feedback.md), how much more water enters if the valve closes a minute late? What must you know about the tank to convert volume to depth?

## Reinvent It Yourself

Do not look anything up. Finish the following from memory.

1. In your own words, say why area can stand for accumulation.
2. Divide $[0,4]$ into 4, 10 and 100 equal parts in turn. For $c(x)=3x+2$, find the first and last right-endpoint heights each time. Compute the rectangle sums and write the integral as a limit.
3. Give an example where "marginal + accumulation" appear as a pair.

**Try a new case** A cart moves east at 3 m/s for 4 seconds and west at 2 m/s for 3 seconds. Where does it finish and how much does the distance counter add?

With 7 liters initially, net inflow rises from 2 to 6 L/min over 4 minutes. Which rate multiplies time, and why? How much ends in the tank? What if only endpoint rates are known? Give your rate and reason, then mark the least certain step.

<details><summary>Reference points</summary>

1. A sampled rate times the duration estimates the change in one interval. For a continuous rate, the sum approaches the net change as the strips narrow. Subtract areas below the axis. Add the initial value to recover the final value.
2. Each width is $4/n$. The heights run in equal steps from $2+12/n$ to 14. Pair the first with the last and work inward. The mean height is the average of the end heights. Multiply by the total width to get $4×(2+12/n+14)/2=32+24/n$. The first heights are 5, 3.2 and 2.12, giving sums of 38, 34.4 and 32.24. The right endpoint of strip $i$ is $4i/n$, so $\int_0^4 c(x)\,dx=\lim_{n\to\infty}\sum_{i=1}^n c(4i/n)·(4/n)=32$.
3. Marginal cost is the derivative of total cost with respect to output. Integrate it for the change in cost, then add the starting cost.

**Check and retry** It goes 12 m east and 6 m west. It ends 6 m east of its start after traveling 18 m. If you got 18 twice, revisit signed change. Turn the second leg east and both quantities have magnitude 18 m.

A linear rise from 2 to 6 L/min averages (2+6)÷2 = 4 L/min: 4×4 = 16 liters added, plus 7 gives 23 liters; endpoint-only multiplication fails. If the rate holds at 2 for two minutes then rises 2→6 over two, that part also averages 4 L/min: total inflow 2×2 + 4×2 = 12 liters, four-minute average 12÷4 = 3 L/min, final amount 7+12 = 19 liters.

</details>

**Try again** In two minutes the inflow rate rises linearly from two to six liters per minute and falls linearly back to two, peaking halfway. How much more enters than at a constant two? Now design a continuous rate with the same three readings, never above six. Make it deliver six extra liters compared with the constant rate. Draw the graph and mark when to adjust the valve.

<details><summary>Check the second attempt</summary>

Both cases include a rectangle two minutes wide and two liters per minute high, giving four liters. The extra triangle has base two and height six minus two, or four. Half the product gives four extra liters, eight in total. Equal endpoint rates do not fix the amount.

Measure only the excess above two. At most we can add four liters per minute. Two full minutes at the peak give $4×2=8$ extra liters. Cut two liters off the corners.

One design rises linearly to six in half a minute, holds for one minute, then falls back to two in half a minute. Each missing corner costs $0.5×4÷2=1$ liter. This leaves $8-1-1=6$ extra liters. Check by adding the two triangles and the central rectangle, $1+4+1=6$. Add the base four to get ten liters.

For another design, check the three readings, the peak and the area. All three readings can agree while the totals differ.

</details>

---

**Thinking moves you practiced in this chapter**: push to the extreme + return to experience

Subtract the two rows of readings. Why do the middle terms cancel? If the rate rises and then falls, must the endpoints still bound it?

---

Mark your progress on the [learning path page](../learning_path.md) when you are ready. If something does not hold, follow the prerequisite chain back to patch it, then come back.
