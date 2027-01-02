---
title: "Calculus (Part 1): What Is a Rate of Change?"
path: math
lang: en
difficulty: advanced
order: 12
prerequisites:
  - "11-functions-modeling.md"
estimated_read_minutes: 20
concepts:
  - derivative-rate-of-change
assessment_points:
  - explain-derivative
models:
  - marginal-thinking
values:
  - curiosity
  - long-termism
self_check: true
misconceptions:
  - "The derivative is a differentiation formula to memorize"
  - "Instantaneous speed is the average speed over a very short time"
sources:
  - "Stanford Encyclopedia of Philosophy, Descartes’ Mathematics. https://plato.stanford.edu/entries/descartes-mathematics/"
  - "NASA, Orbits and Kepler’s Laws. https://science.nasa.gov/solar-system/orbits-and-keplers-laws/"
  - "AMSI, Cauchy and Weierstrass. https://amsi.org.au/ESA_Senior_Years/SeniorTopic3/3a/3a_4history_4.html"
  - "MacTutor, A history of the calculus. https://mathshistory.st-andrews.ac.uk/HistTopics/The_rise_of_calculus/"
  - "OpenStax, Calculus Volume 1, §3.4. https://openstax.org/books/calculus-volume-1/pages/3-4-derivatives-as-rates-of-change"
  - "OpenStax, University Physics Volume 1, §3.5. https://openstax.org/books/university-physics-volume-1/pages/3-5-free-fall"
  - "OpenStax, Calculus Volume 1, §3.1. https://openstax.org/books/calculus-volume-1/pages/3-1-defining-the-derivative"
  - "Strogatz, Infinite Powers (2019)"
  - "Stewart, Calculus: Early Transcendentals (2020)"
---

# Calculus (Part 1): What Is a Rate of Change?

## Who this is for

You can find how far you rode per second on average. Could the same division tell you how fast you were moving as you passed a sign?

## What you will learn

You will decide whether two readings suffice. With a rule giving distance at any time, when can you find your speed at the sign? When can’t you?

<details><summary>After choosing times, check your plan</summary>

- Fix a time and decide which stretch of road to count.
- Use intervals of 0.1, 0.01 and 0.001 seconds to guess a speed. Then justify it.
- Connect a change in distance to a tangent slope. Try free fall and a filling tank.
- Distinguish the actual cost of one more item from a derivative estimate.
- Try a square, a cube and a case where the two sides disagree.

</details>

## Prerequisites

Prior chapter: [Functions and Modeling](11-functions-modeling.md). Chapter 12 of 14 is at the advanced level. Estimated reading time: 20 minutes. You will need decimal division and squaring a number, which means multiplying it by itself.

> Recall the function model from the last chapter. If the input is time and the output is distance travelled so far, how would you use two outputs to find the distance on one stretch?

## Opening

Your bike computer shows 18 kilometers per hour as you pass a sign. A friend clocks you at 10 meters in two seconds. Divide 10 by 2 to get an average of 5 meters per second. Over 3,600 seconds at this rate you would cover 5 × 3,600 = 18,000 meters, or 18 kilometers.

You can also count two seconds at a time. An hour has 60 minutes of 60 seconds each, or 60 × 60 = 3,600 seconds. That makes 3,600 ÷ 2 = 1,800 steps of two seconds each. At 10 meters per step you get the same 1,800 × 10 = 18,000 meters. Does the match prove your speed at the sign?

> **Stop and Think**: Two riders can start at different points. Both pass the sign at the one-second mark. Each covers ten meters in two seconds. Can you tell from these totals who goes farther during the last second? Invent a pair of records, one distance per second. Where would you take readings to get closer to that instant?

One pair has A covering five meters in each second and B covering four then six. Swap the records and B now travels less in the last second. Both two-second averages stay at five meters per second.

One reading per second tells you how far you moved in each second. Even a tenth of a second still gives an average over an interval. Take both readings at the same instant and the time difference is zero. You cannot divide by it.

**What did you just discover?** Keep one reading at the one-second mark. Take the other a little earlier or later. As the gap shrinks, do the two averages approach the same number? Try a different ride with a complete distance record.

## Historical context

Two readings give an average speed. On a curved distance graph two points determine a line. As they merge, what happens to its direction? Steven Strogatz traces calculus in *Infinite Powers*. After these milestones we’ll connect direction to instantaneous speed.

```mermaid
timeline
    title A Short History of Calculus
    Ancient : Archimedes computes areas
    1609-1637 : Kepler's equal-area law : Descartes's coordinate geometry
    Late 17th century : Newton studies rates of change : Leibniz develops differential notation
    19th century : Cauchy and Weierstrass refine the foundations of limits
```

Back on the bicycle, start with ordinary division. Then see how to sharpen the estimate.

## Core concepts

### How far did you ride in 0.1 seconds?

Ride straight ahead and take forward to be positive. With no reversal, velocity’s numerical value agrees with speed. Once a vehicle can turn back, we must distinguish travel direction from total distance.

Suppose the distance in meters after $t$ seconds is the square of the seconds. Write $s(t)=t^2$. Read $s(3)$ as “distance at three seconds”. Put 3 in place of $t$. How fast are you going at exactly 3 seconds?

> **Stop and Think**: At 3 seconds you have ridden 9 meters. At 3.1 seconds you have ridden 9.61 meters. A friend divides $9.61÷3.1=3.1$ m/s. Which part of the ride does that average cover?

That average includes the whole ride. To isolate the last tenth of a second, take away the first 9 meters.

1. **Read twice.** The first reading is $3×3=9$ meters. The second is $3.1×3.1=9.61$ meters.
2. **Subtract.** You covered $9.61-9=0.61$ meters in $3.1-3=0.1$ seconds.
3. **Divide.** The average speed was $0.61÷0.1=6.1$ m/s. There are ten tenths in a second, so you multiply 0.61 by ten to express the rate per second.

**What did you just discover?** Divide the change over one interval by the time that same interval took. Try 0.01 seconds. The second reading is $3.01×3.01=9.0601$ meters. Subtract 9 and divide the remaining 0.0601 by 0.01 to get 6.01 m/s.

Pair 3.001 seconds and 2.9 seconds separately with 3 seconds. Which interval gives the higher average speed? Put the earlier time first. Write the distance change, time change and quotient. What number might the averages approach as the other time nears 3 seconds from either side?

<details><summary>Check the calculations and units for all four intervals</summary>

| Interval (seconds) | Distance traveled (meters) | Average speed (m/s) |
|---|---|---|
| 3 to 3.1 | 9.61 − 9 = 0.61 | 0.61 ÷ 0.1 = 6.1 |
| 3 to 3.01 | 9.0601 − 9 = 0.0601 | 0.0601 ÷ 0.01 = 6.01 |
| 3 to 3.001 | 9.006001 − 9 = 0.006001 | 0.006001 ÷ 0.001 = 6.001 |
| 2.9 to 3 | 9 − 8.41 = 0.59 | 0.59 ÷ 0.1 = 5.9 |

What number do the first three rows suggest? The last comes from the other side. You have yet to check 3.0002 seconds, let alone every shorter interval. We need a calculation that covers all of them.

</details>

### How can we check every shorter interval? {#why-exactly-6}

<a id="square-step"></a>Take a square of side 3. Add a strip of size 3 by $h$ along each of the right and bottom edges, with $h>0$. What fills the corner? Cut off the added pieces. How long a strip of width $h$ can they form?

<details><summary>Join the pieces</summary>

![Two strips and a corner square](../../images/square-step.svg)

The lengths add to $3+3+h$. Divide the added area by width to get $6+h$. At $h=0.1$, $0.3+0.3+0.01=0.61$. Area illustrates the arithmetic. Distance still uses meters. For negative steps use algebra.

</details>

The table suggests 6. How can we check every smaller interval? Call the time step $h$. When $h=0.1$, the second time $3+h$ is 3.1. Each line below gives the same average speed.

$$\begin{aligned}
\frac{s(3+h)-s(3)}{h}
&=\frac{(3+h)^2-9}{h} &&\text{(substitute)}\\
&=\frac{9+3h+3h+h^2-9}{h} &&\text{(expand)}\\
&=\frac{6h+h^2}{h} &&\text{(collect terms)}\\
&=\frac{h(6+h)}{h} &&\text{(factor)}\\
&=6+h &&\text{(cancel nonzero }h\text{)}
\end{aligned}$$

Where do the two copies of $3h$ come from? Multiply out $(3+h)(3+h)$. The first 3 multiplies the second $h$, and the first $h$ multiplies the second 3. Together they give $6h$.

Putting zero in at the start gives $0÷0$, which is undefined. For every nonzero step we can divide the top and bottom by $h$. Check with 0.1. We get $6+0.1=6.1$, as in the first row.

In the last row we divided $9-8.41=0.59$ by $3-2.9=0.1$. Looking back from 3 seconds gives $2.9-3=-0.1$. Which distance goes first?

Put the reading at 2.9 seconds first, giving $8.41-9=-0.59$ meters. Both signs flip, so $(-0.59)÷(-0.1)=5.9$ m/s. The signs come from the order of the readings. The bike still moves forward. The bars in $|h|$ give the size of the step, so $|-0.1|=0.1$.

Take $h=-0.1$ to look back. Both differences are negative and the quotient is $6-0.1=5.9$. From either side the gap between the average speed and 6 is exactly $|h|$. We can make that gap as small as we like. We say the **limit** is 6.

**One more step.** At 3 seconds the distance changes at 6 m/s. We call that rate the **derivative** of the distance function at 3 and write $s'(3)=6$. The small mark tells you to look for a rate. The distance itself is $s(3)=9$ meters.

Suppose the average must differ from 6 by strictly less than 0.01 m/s. How close together must the readings be? Would exactly 0.01 seconds work? Write one step that fails and one that passes.

<details><summary>Check the error and tighten the requirement</summary>

At 0.01 seconds the gap is exactly 0.01 m/s, so we miss the requirement. With a step of 0.005 seconds we get 6.005 looking ahead and 5.995 looking back. Both errors are 0.005 m/s.

Subtract 6 from $6+h$ to get $h$. The bars give its size. The interval is $|h|$ seconds and the speed error is $|h|$ m/s. Here the numbers agree but the units differ. Every step with $0<|h|<0.01$ gives an error below 0.01 m/s. Any tighter positive bound works too.

</details>

### How do you find the speed at a different time?

> **Stop and Think**: Switch to four seconds. Write the two readings, the distance change and the time change. Where do you need to know that the step is nonzero? Find the speed at this instant, then try any positive time in place of 4.

<details><summary>Check the two readings at 4 seconds, then generalize</summary>

Start with $4^2=16$ and $(4+h)^2$. Multiply $(4+h)(4+h)$ term by term to get $16+4h+4h+h^2$. Subtract 16 and combine the two copies of $4h$ to leave $8h+h^2$.

Divide the change in distance by the change in time. Factor $8h+h^2$ as $h(8+h)$. Divide by the nonzero $h$ to obtain $8+h$. As $h$ approaches zero from either side, the rate approaches 8. So $s'(4)=8$ m/s.

Replace 4 with any positive time $t$. Expand $(t+h)^2$ to get $t^2+2th+h^2$. Subtract $t^2$ and divide $2th+h^2$ by $h$ to get $2t+h$. Take the limit to get $s'(t)=2t$. For this square function we can now find the speed at 5 seconds directly. It is $2×5=10$ m/s.

</details>

**What did you just discover?** Subtraction cancels the starting distance. The starting time still matters. Circle the two readings on your page. Which entries would change if you used a different distance rule?

For a general function $f$, write the input as $x$. Replace 4 by $x$, 16 by $f(x)$ and the other reading by $f(x+h)$. Subtract the outputs and divide by the change in input, $(x+h)-x=h$. The result is called the **difference quotient**.

Read the next line from the right. Compute the quotient first. The symbol $\lim_{h\to0}$ asks where that quotient goes as nonzero $h$ approaches zero from both sides. Write the result as $f'(x)$ if it exists.

$$f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}{h}$$

Keep $x$ fixed and shrink the size $|h|$ of the interval. At an interior point the derivative exists only if the quotients approach the same finite number from both sides. At the start of a ride recorded from time zero, we can only look forward. That gives a right-hand derivative when the limit exists.

If you forget the notation, return to 3 and 3.1 seconds. Which number is $x$, which is $h$ and which is $f(x+h)$? Xiaohe says, “The ride lasted another 0.1 second. I can use $f(0.1)$ for the extra distance.” Mark the interval she measured on a time line. What would you write in the numerator?

<details><summary>Compare the two intervals on one time line</summary>

Here $f(t)=t^2$. Xiaohe found $f(0.1)=0.1^2=0.01$ meter. That is the distance from the start to 0.1 second. We want the stretch from 3 to 3.1 seconds. Must equal times give equal distances?

With $x=3$ and $h=0.1$, add the interval to the starting time, $x+h=3.1$, then square to get $f(x+h)=9.61$. The numerator is the difference in readings, $9.61-9=0.61$ meter. Dividing by the elapsed time gives $0.61÷0.1=6.1$ meters per second. Keep 3 fixed and replace 0.1 by any small nonzero $h$. We found the quotient $6+h$. Its limit gives the derivative, 6 meters per second.

Now start at zero and ride at a steady 6 meters per second. Try Xiaohe’s shortcut. Each interval covers $6×0.1=0.6$ meter. What made it work this time? If the meter already read 4 meters at the start, how far off would you be using the reading at 0.1 second? The check $4.6-4=0.6$ shows exactly which 4 meters you would wrongly include. [Check with another meter](../learning_path.md#meter-retry).

</details>

### Where can we read the speed on the distance graph? {#where-is-the-6-on-the-graph}

Read the points at 3 and 4 seconds on the blue curve. How many meters does the vertical reading gain for one second along the horizontal axis? Divide the vertical change by the horizontal change to get the **slope** of the line joining these points. We call that line a **secant**.

Move the second point to 3.1 seconds. What is the new slope? It is the average speed over that interval, 6.1. As the second point approaches the first along the curve, the slope approaches 6. The line through the first point with this slope is the **tangent** there.

![Tangent at (3,9) with a rise of 6 meters for a run of one second](../../images/derivative-slope.svg)

Follow the red tangent from $(3,9)$ to $(4,15)$. Its slope is $(15-9)÷(4-3)=6$. The blue curve actually reaches 16 meters at 4 seconds. Using the two readings on the curve gives the average for the whole second, $(16-9)÷1=7$ m/s.

### What if both ends show the same distance? {#what-if-the-two-sides-disagree}

<span id="two-ends">A cart moving right at 1 m/s passes a mark at three seconds.</span>

| Seconds | 2.9 | 3 | 3.1 |
|---|---:|---:|---:|
| Position from the mark, right positive (m) | −0.1 | 0 | 0.1 |
| Distance from the mark (m) | 0.1 | 0 | 0.1 |

A friend says, “The distances match even if we halve both intervals. So the derivative at three seconds is zero.” Check the whole interval and each half.

<details><summary>Compare three rates</summary>

| Interval (s) | Distance change (m) | Time (s) | Average rate (m/s) |
|---|---|---|---|
| 2.9 to 3.1 | 0.1 − 0.1 = 0 | 3.1 − 2.9 = 0.2 | 0 ÷ 0.2 = 0 |
| 2.9 to 3 | 0 − 0.1 = −0.1 | 3 − 2.9 = 0.1 | −0.1 ÷ 0.1 = −1 |
| 3 to 3.1 | 0.1 − 0 = 0.1 | 3.1 − 3 = 0.1 | 0.1 ÷ 0.1 = 1 |

Approach and departure cancel. Pin one endpoint at three seconds. Move only the other.

At 0.01 seconds on either side the distances are 0.01 meters. It approaches at 1 m/s and leaves at 1 m/s. So the two rates of change in distance stay −1 and +1 however close you get. With no shared limit, distance has no derivative there. Signed position has derivative +1 throughout. Specify the quantity first.

Measure time $x$ in seconds from the crossing. The distance from the mark is $f(x)=|x|$. At zero the difference quotient is $(|h|-|0|)/(h-0)=|h|/h$. For positive $h$ the numerator is $h$, giving 1. For negative $h$ it is $-h$, giving −1.

</details>

## Common misconceptions

**Misconception one: The derivative is a differentiation formula to memorize.**

Use the readings of $f(x)=x^2$ at $x$ and $x+h$ to recover $f'(x)$. Where would $h=0$ fail?

<details><summary>Check the cancellation</summary>

Subtract to get $(x+h)^2-x^2=2xh+h^2$. Factor out $h$ to get $h(2x+h)$. Divide by $h\ne0$ to leave $2x+h$. Let $h$ approach zero to get $f'(x)=2x$. If you forget this formula, walk back through the bike readings to rebuild it.

</details>

**Misconception two: Instantaneous speed is the average speed over a very short time.**

At constant velocity a whole second works. For our square law the limit at 3 seconds is 6 m/s. The next tenth averages 6.1 m/s.

## Examples

Model a fall from rest 25 meters above ground. Take downward as positive. Ignore drag and approximate $g$ by $10\ \text{m/s}^2$. Before impact $s(t)=\frac{1}{2}gt^2=5t^2$. Estimate the speed near 2 seconds.

After 2 seconds the fall is $5×2^2=20$ meters. After 2.1 it is $5×2.1^2=5×4.41=22.05$ meters, leaving $25-22.05=2.95$.

Divide $22.05-20=2.05$ meters by 0.1 seconds for 20.5 m/s. Starting at 2, find the final reading, gain and average speed for 0.01 and 0.001 seconds.

<details><summary>Check both rows</summary>

| Step (s) | Time (s) | Distance (m) | Change (m) | Average speed (m/s) $\frac{s(2+h)-s(2)}{h}$ |
|---|---|---|---|---|
| 0.1 | 2.1 | 22.05 | 2.05 | 20.5 |
| 0.01 | 2.01 | 20.2005 | 0.2005 | 20.05 |
| 0.001 | 2.001 | 20.020005 | 0.020005 | 20.005 |

</details>

Predict the speed at 2 seconds and at time $t$ during the fall. Can you use it at 2.3 seconds?

<details><summary>Derivation and assumptions</summary>

1. **Substitute** $t+h$ and $t$ into the displacement rule: $\frac12g(t+h)^2-\frac12gt^2$.
2. **Expand** the square: $(t+h)^2=t^2+2th+h^2$.
3. **Distribute** $\frac12g$: $\frac12gt^2+gth+\frac12gh^2-\frac12gt^2$.
4. **Cancel** the $\frac12gt^2$ terms: $gth+\frac12gh^2$.

What you just found, written in math, is:

$$s(t+h)-s(t)=gth+\frac{1}{2}gh^2$$

5. **Divide by $h$** (here $h\ne0$): $\frac{gth+\frac12gh^2}{h}=gt+\frac12gh$.
6. **Take the limit** $h\to0$: $gt+\frac12g\times0=gt$.

With $g=10$ and $t=2$, we get $10×2=20$ m/s. The general rule we found is

$$v(t)=gt$$

At 2.3 seconds $5×2.3^2=26.45$ meters exceeds 25. The fall has ended.

Near Earth, *University Physics* (Volume 1) treats the acceleration of free fall as approximately constant. At a fixed location in vacuum its independence from mass is an established fact. A common approximation is 9.8 m/s², gaining 9.8 m/s downward each second. We rounded to 10 for convenience. Algebra cannot measure local gravity.

</details>

What if we knew only the readings at 3 and 4 seconds? A second rider traveling at a constant 7 m/s before and after passing the 9-meter mark at 3 seconds would also reach 16 meters. Halfway through, that rider reaches 12.5 meters while the first reaches $3.5^2=12.25$ meters. The same endpoints allow different rides. Even the speeds at 3 seconds differ, 6 m/s for one rider and 7 m/s for the other.

Suppose making $x$ items costs $x^2$ dollars. Three items cost 9 dollars and four cost 16, so the extra item costs 7 dollars. The continuous model gives a derivative of 6 dollars per item at 3. That local rate gives an estimate for the whole extra item.

For whole items you can check the fourth item’s actual cost directly. For a continuous output, like a length of fabric, the instantaneous rate of change of total cost with output is the **marginal cost**. For integer counts you must specify a continuous model before differentiating.

### Does the same method work for a cube?

A tank starts with 5 liters and has no outflow. Suppose it contains $V(t)=5+t^3$ liters after $t$ minutes. It holds 6 liters at minute 1 and 13 at minute 2. Jo says, “Seven liters came in during the second minute, so the rate at the end was seven liters per minute.” Which interval did she measure?

> **Stop and Think**: Wait another 0.1 minute after minute 2. How much water is there? Find the average rate over that short interval. Then replace 0.1 with a letter.

<details><summary>From a small gain to the rate at one instant</summary>

Multiply twice. First $2.1×2.1=4.41$, then $4.41×2.1=9.261$. Add the initial 5 to get 14.261 liters. The gain is $14.261-13=1.261$ liters. Divide by 0.1 minute to get 12.61 liters per minute. Jo found the average from minute 1 to minute 2.

Replace 0.1 with a nonzero $h$. The two fives cancel when we subtract the readings. That leaves $(2+h)^3-8$. Multiply two brackets first to get $4+4h+h^2$. Use two lines to multiply by the last bracket.

- Multiplying by 2 gives $8+8h+2h^2$.
- Multiplying by $h$ gives $4h+4h^2+h^3$.

Add the two products, then subtract 8 to get $12h+6h^2+h^3$. Divide each term by $h$ to get $12+6h+h^2$. Putting 0.1 back gives $12+0.6+0.01=12.61$. As $h$ approaches zero from either side, the last two terms approach zero. That leaves 12 liters per minute.

At any positive time $t$, squaring gives $t^2+2th+h^2$. Multiply by $t$ and by $h$ separately to get $t^3+2t^2h+th^2$ and $t^2h+2th^2+h^3$. Add, subtract $t^3$ and collect terms to get $3t^2h+3th^2+h^3$. Divide by nonzero $h$ to get $3t^2+3th+h^2$. Taking the limit gives $V'(t)=3t^2$. At minute 2 we get $3×4=12$ as before.

</details>

**What did you just discover?** Even with a different rule for volume, you can start by subtracting two readings. Starting with 9 liters adds 4 to both readings. That extra 4 cancels. Next chapter, try recovering the gain from the rate alone.

## Author's note

I divide my paper into two columns, distance so far and speed right now. Beside $v(t)=gt$ I write “starting from rest.” If the object already has some speed when I start the clock, I need to account for it.

## Practical takeaways

Next time you meet a "how fast right now" question, ask three questions. Which function is describing it? What is its average rate of change? As the time interval keeps shrinking, where does this quotient head? Those three questions are the daily version of [marginal thinking](../mental_models.md#marginal-thinking-marginal-thinking).

## Summary and next steps

To calculate an instantaneous rate, take the limit of average rates. This derivative gives the tangent slope on a graph. Check the units. Distance in meters divided by time in seconds gives meters per second.

In the next chapter, we ask the question the other way around: how do you compute the total amount that has been accumulated?

## Connections across paths

A [rehearsal room](../society/01-scarcity-and-choice.md) bills each hour started. From 59 to 60, then 60 to 61 minutes: how many billed hours does each add? Money would need the hourly rate. Does the smooth-curve method apply at the hour mark? With debt fixed, what fraction of each player’s equity does a [price drop](../society/08-financial-cycles.md) from 100 to 99 cost?

In [Complexity and Emergence](../nature/02-complexity-and-emergence.md), a car moves one space or stops each round. You can average spaces per round. What would reveal its speed halfway through one round?

Who gets the next hour in [Meaning, Values and Wellbeing](../life/06-meaning-values-and-wellbeing.md)? Use [Learning and Mastery](../craft/03-learning-and-mastery.md) to check the next day what an extra hour of practice left behind. Two scores alone cannot show how much the extra practice caused.

Try a measurement check as in [Making and Engineering](../craft/05-making-and-engineering.md). Suppose the ruler reads only to the nearest meter. The readings at 3 and 3.01 seconds both round to 9 meters. What speed do you calculate? Would a shorter interval fix the problem?

The rounded difference is zero. Dividing by 0.01 still gives zero. A shorter interval can leave the same two readings. Taking a limit with an exact formula and measuring with a coarse ruler are different tasks. [Make a speed card](../learning_path.md#speed-card).

## Reinvent It Yourself

Cover the examples and write your answers before opening the key. Mark each answer “confident” or “unsure.” When you check, circle the first step where your reasoning differs.

1. In your own words: what does the derivative describe?
2. For $s(t)=t^2$, find the average speeds over 0.1, 0.01 and 0.001 seconds starting at 3 seconds. Derive the speed at any positive time from the definition. Explain each step.
3. A tank holds $V(t)=5+t^2$ liters of water after $t$ seconds of filling. A friend says the inflow rate at exactly 6 seconds is 13 liters per second. Do you agree? Find the rate at that instant and explain where 13 might have come from. Assume water only enters, with no outflow, leaks or overflow.

<details><summary>Reference points</summary>

1. The derivative is the instantaneous rate of change of a function at a point. On a graph, it equals the slope of the tangent line.
2. At 3 seconds the reading is 9 meters. Subtract 9 from 9.61, 9.0601 and 9.006001 to get 0.61, 0.0601 and 0.006001 meters. Divide by 0.1, 0.01 and 0.001 seconds respectively to get 6.1, 6.01 and 6.001 meters per second. Expand $(t+h)^2$ to get $t^2+2th+h^2$. Subtract $t^2$ and factor to get $h(2t+h)$. Divide by the nonzero $h$ to get $2t+h$. As $h$ approaches zero from either side, this approaches $2t$.
3. At 6 seconds the tank holds $5+36=41$ liters. At 7 seconds it holds $5+49=54$ liters. The calculation $(54-41)÷1=13$ liters per second gives the average over the following second.

   Expand to get $V(6+h)=5+36+12h+h^2$. Subtract 41 to leave $12h+h^2$. Divide by nonzero $h$ to get $12+h$. As $h$ approaches zero, the rate approaches **12 liters per second**. Another valid approach is to explain why the initial 5 liters cancel and use the derivative of the square function to get $2×6=12$.

   If you got 13, return to the [distance graph](#where-is-the-6-on-the-graph). Mark the interval between the two readings. Does the question ask about that whole interval or its first instant? If you added 5, try starting with 8 liters. Both readings rise by 3, so the difference stays the same. Cover the key and try again at 8 seconds.

   Check your retry. At 8 seconds the rate is $2×8=16$ liters per second. Explain why 13 answers a different question.

</details>

**Try again** Water volume is $V(t)=10+3t^2$ liters after $t$ seconds. Starting from a difference of two readings, find the instantaneous rate at two seconds. What if the initial ten liters were absent, with the same inflow and no water leaving in either case? Now repeat at three seconds. Give the simplified quotient and units.

<details><summary>Check the second attempt</summary>

At two seconds there are 22 liters. At 2.1 seconds there are 23.23. Divide the gain of 1.23 by 0.1 seconds to get 12.3 liters per second. That is an average over the interval. The two readings alone leave the behavior between them unknown.

Use the given formula to vary the interval. For a nonzero interval $h$, expand $(2+h)^2=4+4h+h^2$. Multiply by three and add ten to get $22+12h+3h^2$. Subtract 22 and factor out $h$ to get $h(12+3h)$. Divide by $h$ to leave $12+3h$. As the interval approaches zero from either side, the rate approaches 12 liters per second. Removing ten from both readings leaves their difference unchanged.

At three seconds the reading is $10+3×9=37$ liters. Expand $(3+h)^2$ to get $9+6h+h^2$. Multiply by 3 and add 10 to obtain $37+18h+3h^2$. Subtract 37, leaving $h(18+3h)$. Divide by nonzero $h$ to get $18+3h$. The limit from both sides is 18 liters per second. If you wrote 12 again, check which time you held fixed.

</details>

---

**Thinking moves you practiced in this chapter**: guess first, then check + push to the extreme

Pick a new time. Subtract two readings and divide by a nonzero interval. Compare the limits from both sides.

---

Mark your progress on the [learning path page](../learning_path.md) when you are ready. If something does not hold, follow the prerequisite chain back to patch it, then come back.
