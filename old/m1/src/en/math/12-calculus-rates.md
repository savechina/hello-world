---
title: "Calculus (Part 1): What Is a Rate of Change?"
path: math
lang: en
difficulty: advanced
order: 12
prerequisites:
  - "11-functions-modeling.md"
estimated_read_minutes: 11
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
  - "Strogatz, Infinite Powers (2019)"
  - "Stewart, Calculus: Early Transcendentals (2020)"
---

# Calculus (Part 1): What Is a Rate of Change?

## Who this is for

You already know how to use a function to describe change. This chapter answers a harder question: at the very instant the change happens, how fast is it going? If you have ever been curious about words like "right now," this chapter is for you.

## What you will learn

By the end of this chapter, you will be able to derive instantaneous rate of change as a limit of average rates, use the derivative definition, and connect it to tangent slope and marginal thinking.

- Re-derive instantaneous rate of change by squeezing it out of average rate of change, step by step.
- Explain the definition of the derivative and how it becomes the slope of a tangent line.
- See why economics uses the word "marginal" for the derivative in another coat.
- Spot two common misconceptions, and rebuild the correct picture.

## Prerequisites

Prior chapter: [11-functions-modeling.md](11-functions-modeling.md). This is chapter 12 in the path, 14 in total, difficulty advanced, estimated reading time 11 minutes. You used $v=s/t$ to compute speed every day in middle-school physics. This chapter asks: when $t$ gets smaller and smaller, heading toward zero, does this expression still make sense?

> Recall: The last chapter said a function is a model. This chapter we stare at the change inside the model itself.

## Opening

You ride a bike downhill. The speedometer says 18 kilometers per hour. But think: how was that number computed? Distance divided by time. And "right now"? "Right now" takes up no time at all. Distance divided by 0 has no meaning. Does the sentence "speed right now" even make sense?

> **Stop and Think**: The speedometer says 18 km/h. That comes from "distance divided by time." But "right now" takes up no time at all. Distance divided by 0 has no meaning. So what does "speed right now" actually mean? Give your gut answer before reading on.
> Answer from intuition before reading on.

One guess is that the speedometer measures "the average speed over a very short time." This sounds reasonable, but on closer look there is a problem. "Very short" is still "between two moments," not "right now." Average speed describes what happens between two moments. Instantaneous speed describes what happens at one moment.

**What did you just discover?** The display gives one number, yet an average uses two times. Fix the moment you care about and move the other time closer. Watch what happens to the average.

## Historical context

Two readings give us an average speed. To go from readings taken closer and closer together to an exact speed at one instant, mathematicians developed the language of limits. Steven Strogatz tells this story in *Infinite Powers*.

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

Imagine riding straight ahead. In this model the distance in meters after $t$ seconds is the square of $t$. We write that as $s(t)=t^2$. To find $s(3)$, put 3 in place of $t$. How fast are you going at exactly 3 seconds?

> **Stop and Think**: At 3 seconds you have ridden 9 meters. At 3.1 seconds you have ridden 9.61 meters. A friend divides $9.61÷3.1=3.1$ m/s. Which part of the ride does that average cover?

That average includes the whole ride. To isolate the last tenth of a second, take away the first 9 meters.

1. **Read twice.** The first reading is $3×3=9$ meters. The second is $3.1×3.1=9.61$ meters.
2. **Subtract.** You covered $9.61-9=0.61$ meters in $3.1-3=0.1$ seconds.
3. **Divide.** The average speed was $0.61÷0.1=6.1$ m/s. There are ten tenths in a second, so you multiply 0.61 by ten to express the rate per second.

**What did you just discover?** Divide the change over one interval by the time that same interval took. Try 0.01 seconds. The second reading is $3.01×3.01=9.0601$ meters. Subtract 9 and divide the remaining 0.0601 by 0.01 to get 6.01 m/s.

| Interval (seconds) | Distance traveled (meters) | Average speed (m/s) |
|---|---|---|
| 3 to 3.1 | 9.61 − 9 = 0.61 | 0.61 ÷ 0.1 = 6.1 |
| 3 to 3.01 | 9.0601 − 9 = 0.0601 | 0.0601 ÷ 0.01 = 6.01 |
| 3 to 3.001 | 9.006001 − 9 = 0.006001 | 0.006001 ÷ 0.001 = 6.001 |
| 2.9 to 3 | 9 − 8.41 = 0.59 | 0.59 ÷ 0.1 = 5.9 |

### Why exactly 6?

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

Take $h=-0.1$ to look back. Both differences are negative and the quotient is $6-0.1=5.9$. From either side the gap between the average speed and 6 is exactly $|h|$. We can make that gap as small as we like. We say the **limit** is 6.

**One more step.** At 3 seconds the distance changes at 6 m/s. We call that rate the **derivative** of the distance function at 3 and write $s'(3)=6$. The small mark tells you to look for a rate. The distance itself is $s(3)=9$ meters.

### How do you find the speed at a different time?

> **Stop and Think**: Try 4 seconds. When you expand $(4+h)^2$, what do the two cross terms add up to?

The two copies of $4h$ give $8h$. Subtract the starting value of 16 to get $8h+h^2$. Divide by nonzero $h$ to get $8+h$. As $h$ approaches zero, the rate approaches 8. So $s'(4)=8$ m/s.

**What did you just discover?** Replace 4 with any time $t$. Expand $(t+h)^2$ to get $t^2+2th+h^2$. Subtract $t^2$ and divide $2th+h^2$ by $h$ to get $2t+h$. Take the limit to get $s'(t)=2t$. For this square function we can now find the speed at 5 seconds directly. It is $2×5=10$ m/s.

For a general function $f$ at input $x$, the same steps give the formula below. Subtract the outputs, divide by the input change and see where the quotient goes from both sides.

$$f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}{h}$$

If you forget the notation, rebuild it with the readings at 3 and 3.1 seconds. Sometimes the sides disagree. For $f(x)=|x|$, moving right toward zero gives a slope of −1. Moving right from zero gives a slope of 1. There is no derivative at zero.

### Where is the 6 on the graph?

A line through two points on the curve is a secant. As the second point moves toward the first, the slope approaches 6. The line through the first point with that slope is the tangent there.

![Tangent at (3,9) with a rise of 6 meters for a run of one second](../../images/derivative-slope.svg)

Follow the red tangent from $(3,9)$ to $(4,15)$. Its slope is $(15-9)÷(4-3)=6$. The blue curve actually reaches 16 meters at 4 seconds. Using the two readings on the curve gives the average for the whole second, $(16-9)÷1=7$ m/s.

## Common misconceptions

**Misconception one: The derivative is a differentiation formula to memorize.**

Many people remember $(x^2)'=2x$ but cannot say what this expression is doing. It is natural to feel this way, because exams often test it that way. But you have already derived the definition of the derivative with your own hands. The formula is a shortcut. What it computes is still that limit, still the slope of the tangent line. If you forget the formula, walk back through the bike scene and you can derive it again.

**Misconception two: Instantaneous speed is the average speed over a very short time.**

At constant speed even a whole second can give the exact instantaneous speed. Under acceleration the two values can differ. Look for the limit as the interval shrinks.

## Examples

Take a body dropped from rest. Count downward as positive, ignore air resistance and use a constant $g=10$ meters per second squared. The model gives $s(t)=\frac{1}{2}gt^2=5t^2$. Estimate the speed near 2 seconds.

At 2 seconds the object has fallen $5×2^2=20$ meters. Use this as the starting reading for every row.

| Step (s) | Time (s) | Distance (m) | Change (m) | Average speed (m/s) |
|---|---|---|---|---|
| 0.1 | 2.1 | 22.05 | 2.05 | 20.5 |
| 0.01 | 2.01 | 20.2005 | 0.2005 | 20.05 |
| 0.001 | 2.001 | 20.020005 | 0.020005 | 20.005 |

The quotients suggest a speed of 20 m/s. Now rebuild the same result in symbols, naming each algebra move. Start with $s(t)=\frac12gt^2$.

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

Under these assumptions the acceleration of a falling object near Earth is an established fact (Source: Stewart, Calculus: Early Transcendentals). Our model rounds the acceleration to make the arithmetic easier.

Suppose making $x$ items costs $x^2$ dollars. Three items cost 9 dollars and four cost 16, so the extra item costs 7 dollars. The continuous model gives a derivative of 6 dollars per item at 3. That local rate gives an estimate for the whole extra item.

For more on how marginal thinking connects to decisions in daily life, see [../society/03-financial-cycles.md](../society/03-financial-cycles.md), where the same "one more unit" question runs through every boom-and-bust cycle.

For a look at how pushing a quantity toward a limit connects to understanding complex systems, see [../nature/02-complexity.md](../nature/02-complexity.md), where simple local rules produce global patterns through the same kind of step-by-step reasoning.

## Author's note

The few minutes you spend deriving it yourself will very likely get stuck. That is normal. The limit goes against intuition. What is worth writing down is the moment you derived $v(t)=gt$: you did not use a memorized formula. You used the definition. When you get stuck, go back to the definition and walk through it again. Every time you go back to the definition, your understanding of "rate of change" goes one layer deeper.

## Practical takeaways

Next time you meet a "how fast right now" question, ask three sentences first: which function is describing it? What is its average rate of change? As the time interval keeps shrinking, where does this quotient head? Those three questions are the daily version of [marginal thinking](../mental_models.md#marginal-thinking-marginal-thinking).

## Summary and next steps

The derivative turns "the instant," a thing hard to describe, into something you can compute. It comes from taking the limit of the average rate of change. On a graph, it matches the slope of the tangent line. The formula is a shortcut. The limit is where it comes from.

In the next chapter, we ask the question the other way around: how do you compute the total amount that has been accumulated?

## Reinvent It Yourself

Cover the examples and write your answers before opening the key. Mark each answer “confident” or “unsure.” When you check, circle the first step where your reasoning differs.

1. In your own words: what does the derivative describe?
2. For $s(t)=t^2$, find the average speeds over 0.1, 0.01 and 0.001 seconds starting at 3 seconds. Derive the speed at any positive time from the definition. Explain each step.
3. A tank holds $V(t)=5+t^2$ liters of water after $t$ seconds of filling. A friend says the inflow rate at exactly 6 seconds is 13 liters per second. Do you agree? Find the rate at that instant and explain where 13 might have come from. Assume no leaks or overflow.

<details><summary>Reference points</summary>

1. The derivative is the instantaneous rate of change of a function at a point. On a graph, it equals the slope of the tangent line.
2. Numeric chain: $s(3)=9$; $s(3.1)=9.61$, $(9.61-9)/0.1=0.61/0.1=6.1$; $s(3.01)=9.0601$, $(9.0601-9)/0.01=0.0601/0.01=6.01$; $s(3.001)=9.006001$, $(9.006001-9)/0.001=0.006001/0.001=6.001$. The quotients approach $6$. Symbolic chain: substitute $(t+h)^2-t^2$; expand to $t^2+2th+h^2-t^2$; cancel to $2th+h^2$; divide by $h$ to get $2t+h$; take $h\to0$ to get $2t$.
3. At 6 seconds the tank holds $5+36=41$ liters. At 7 seconds it holds $5+49=54$ liters. The calculation $(54-41)÷1=13$ liters per second gives the average over the following second.

   Expand to get $V(6+h)=5+36+12h+h^2$. Subtract 41 to leave $12h+h^2$. Divide by nonzero $h$ to get $12+h$. As $h$ approaches zero, the rate approaches **12 liters per second**. Another valid approach is to explain why the initial 5 liters cancel and use the derivative of the square function to get $2×6=12$.

   If you got 13, revisit “Where is the 6 on the graph?” Identify which interval the two curve readings span. If you added 5, try starting with 8 liters. Both readings rise by 3, so the difference stays the same. Cover the key and try again at 8 seconds.

   Check your retry. At 8 seconds the rate is $2×8=16$ liters per second. Explain why 13 answers a different question.

</details>

---

**Thinking moves you practiced in this chapter**: guess first, then check + push to the extreme

Pick a new time. Subtract two readings and divide by a nonzero interval. Compare the limits from both sides.

---

Mark your progress on the [learning path page](../learning_path.md) when you are ready. If something does not hold, follow the prerequisite chain back to patch it, then come back.
