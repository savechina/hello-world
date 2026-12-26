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

**What did you just discover?** The everyday phrase "speed right now" turns out to be self-contradictory on closer look. You want to compute how fast things are going "right now," but you need data from "a stretch of time." This contradiction is the core problem that calculus was built to solve.

## Historical context

Calculus grew from a single move applied to many hard problems: cut a whole into small pieces, then let the step shrink toward zero. People in the ancient world used that move to compute areas and volumes. Archimedes finding the area of a parabolic segment is one example. Archimedes was computing area, but his method — cutting the whole into smaller and smaller pieces and adding them up — uses the same thinking as answering "how fast right now": first break the hard whole into bits, then take a limit. In the 1600s, Newton and Leibniz each wrote down the language of change. Cauchy and others later made the limit precise, and calculus finally stood on firm ground. This path from intuition to rigor took more than a hundred years. Stewart's textbook devotes a full chapter to this 19th-century history of rigor.

```mermaid
timeline
    title A Short History of Calculus
    Ancient : Archimedes computes areas
    1609-1637 : Kepler's equal-area law : Descartes's coordinate geometry
    1660s : Newton's method of fluxions : Leibniz's differential notation
    1820s : Cauchy defines the limit : Weierstrass makes it rigorous
```

What is interesting is that intuition misled people more than once. For a long time, people thought an "infinitesimal" both existed and did not exist. Only when the language of limits appeared was this contradiction resolved. Strogatz tells this story very clearly in *Infinite Powers*.

## Core concepts

The contradiction is found. Now to solve it. You can only measure the position at two moments. How do you get as close as you can to "the speed right now"? Try to think of a way.

> **Stop and Think**: You only have position data at two moments. How do you get as close as you can to "the speed right now"? Think of a method from your intuition before reading on.
> Answer from intuition before reading on.

You might think of this: bring the two moments as close as you can. For example, to find the speed at the 3-second mark, measure the average speed from 3 seconds to 3.01 seconds. The interval is very short, so the average should be very close to "right now."

Did you also want to say "take 0.01 seconds"? Many textbooks teach it that way. But think: 0.01 seconds is still "between two moments," not "right now." 0.001 seconds is the same. No matter how short, it is still "a stretch of time," not "one moment."

**What did you just discover?** Shortening the interval does make the average get closer and closer to "right now" — but the interval cannot be zero, because division by zero has no meaning. You need a tool to describe the process of "getting closer and closer but never arriving." That tool is the limit.

Now write down what you did — let the interval get smaller and smaller, and watch where the quotient settles — in math. First try real numbers with $s(t)=t^2$ at $t=3$ and $h=0.1$. Substitute: $s(3)=3^2=9$ and $s(3.1)=3.1^2=9.61$. Subtract: $9.61-9=0.61$. Divide: $0.61\div0.1=6.1$. That average rate of change is the quotient:

$$\text{Average rate of change} = \frac{f(x+h)-f(x)}{h}$$

Now shorten the interval with the same substitutions and divisions. At $h=0.01$: $s(3.01)=3.01^2=9.0601$, $9.0601-9=0.0601$, and $0.0601\div0.01=6.01$. At $h=0.001$: $s(3.001)=3.001^2=9.006001$, $9.006001-9=0.006001$, and $0.006001\div0.001=6.001$. The quotients are $6.1$, $6.01$, and $6.001$, settling on $6$ as $h$ approaches $0$. Let $h$ get smaller and smaller but never equal 0, and watch where this quotient settles. If it does settle on some number, that number is called the derivative:

$$f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}{h}$$

If you forget this formula, walk back through riding the bike and rebuild it: let the interval get smaller and smaller, and watch where the average settles.

Put on a graph, the derivative is the slope of the tangent line: a secant line through a point keeps rotating, until it rests against the curve and becomes the tangent at that point.

![Derivative and tangent slope](../../images/derivative-slope.svg)

So the derivative is not a game of symbols. It describes "how fast things are changing right now" — the very contradiction you solved with your own hands.

## Common misconceptions

**Misconception one: The derivative is a differentiation formula to memorize.**

Many people remember $(x^2)'=2x$ but cannot say what this expression is doing. It is natural to feel this way, because exams often test it that way. But you have already derived the definition of the derivative with your own hands. The formula is a shortcut. What it computes is still that limit, still the slope of the tangent line. If you forget the formula, walk back through the bike scene and you can derive it again.

**Misconception two: Instantaneous speed is the average speed over a very short time.**

You already found this problem earlier. 0.01 seconds is still "between two moments," not "right now." Between "very short" and "instant" there is a step change in kind: average speed describes what happens between two moments, instantaneous speed describes what happens at one moment. The first is an approximation of the second, not the second itself. The key to crossing this step is not taking $h$ smaller. It is taking the limit — letting $h$ approach 0 but not equal 0, and watching where the quotient settles.

## Examples

The displacement function for free fall is $s(t)=\frac{1}{2}gt^2$, with $g=9.8\ \text{m/s}^2$ on Earth. Start with real measurements at $t=3$ seconds.

- At $t=3$: $s(3)=4.9\times3^2=4.9\times9=44.1$ meters.
- With $h=0.1$: $t+h=3.1$, $s(3.1)=4.9\times3.1^2=4.9\times9.61=47.089$, subtract $47.089-44.1=2.989$, divide $2.989\div0.1=29.89$ m/s.
- With $h=0.01$: $t+h=3.01$, $s(3.01)=4.9\times3.01^2=4.9\times9.0601=44.39449$, subtract $44.39449-44.1=0.29449$, divide $0.29449\div0.01=29.449$ m/s.
- With $h=0.001$: $t+h=3.001$, $s(3.001)=4.9\times3.001^2=4.9\times9.006001=44.1294049$, subtract $44.1294049-44.1=0.0294049$, divide $0.0294049\div0.001=29.4049$ m/s.

The quotients settle toward $29.4$ m/s. Now rebuild the same result in symbols, naming each algebra move. Start with $s(t)=\frac12gt^2$.

1. **Substitute** $t+h$ and $t$ into the displacement rule: $\frac12g(t+h)^2-\frac12gt^2$.
2. **Expand** the square: $(t+h)^2=t^2+2th+h^2$.
3. **Distribute** $\frac12g$: $\frac12gt^2+gth+\frac12gh^2-\frac12gt^2$.
4. **Cancel** the $\frac12gt^2$ terms: $gth+\frac12gh^2$.

What you just found, written in math, is:

$$s(t+h)-s(t)=gth+\frac{1}{2}gh^2$$

5. **Divide by $h$** (here $h\ne0$): $\frac{gth+\frac12gh^2}{h}=gt+\frac12gh$.
6. **Take the limit** $h\to0$: $gt+\frac12g\times0=gt$.

Check against the numbers: $g=9.8$ and $t=3$ give $9.8\times3=29.4$ m/s, the value the convergence sequence approached. You have derived a physics formula with your own hands:

$$v(t)=gt$$

When air resistance is ignored, free fall does follow this expression. This is an established fact in physics and calculus textbooks. Stewart's textbook devotes a full chapter to it.

Here is a daily-life example: the cost of producing one more unit of a product is called marginal cost in economics. It is exactly the derivative of the total cost function at that point. This angle helps you ask the question right: is one more unit worth it?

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

Do not look anything up. Finish the following from memory. This is not scored. It only checks whether you can rebuild on your own.

1. In your own words: what does the derivative describe?
2. Starting from $s(t)=t^2$ at $t=3$, compute the average rate of change for $h=0.1$, $h=0.01$, and $h=0.001$: find $s(3+h)$, subtract $s(3)=9$, divide by $h$, and read off the settling value. Then derive $s'(t)=2t$ from the definition, naming each move: substitute, expand, cancel, divide by $h$ ($h\ne0$), take the limit $h\to0$.
3. Give a daily-life example of "marginal," and say which function's derivative it corresponds to.

<details><summary>Reference points</summary>

1. The derivative is the instantaneous rate of change of a function at a point. On a graph, it equals the slope of the tangent line.
2. Numeric chain: $s(3)=9$; $s(3.1)=9.61$, $(9.61-9)/0.1=0.61/0.1=6.1$; $s(3.01)=9.0601$, $(9.0601-9)/0.01=0.0601/0.01=6.01$; $s(3.001)=9.006001$, $(9.006001-9)/0.001=0.006001/0.001=6.001$. The quotients approach $6$. Symbolic chain: substitute $(t+h)^2-t^2$; expand to $t^2+2th+h^2-t^2$; cancel to $2th+h^2$; divide by $h$ to get $2t+h$; take $h\to0$ to get $2t$.
3. Example: reading ten more minutes and remembering a few more words. That "extra amount" corresponds to the derivative of the memory curve at that point. Answers will vary. As long as it maps to a function, it counts.

</details>

---

**Thinking moves you practiced in this chapter**: guess first, then check + push to the extreme

"Speed right now" — you first guessed "take the average over a very short time," then found "very short" is still between two moments. Push the interval toward zero but not equal to zero, and the concept of limit stands.

---

Mark your progress on the [learning path page](../learning_path.md) when you are ready. If something does not hold, follow the prerequisite chain back to patch it, then come back.
