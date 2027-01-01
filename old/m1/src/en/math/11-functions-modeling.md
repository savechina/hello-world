---
title: "Functions and Modeling: Putting Reality into Relationships"
path: math
lang: en
difficulty: intermediate
order: 11
prerequisites:
  - "10-quadratic-families.md"
estimated_read_minutes: 14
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
  - "Strogatz, Infinite Powers (2019)"
  - "Box & Draper, Empirical Model-Building and Response Surfaces (1987)"
  - "MacTutor, The function concept, https://mathshistory.st-andrews.ac.uk/HistTopics/Functions/"
---

# Functions and Modeling: Putting Reality into Relationships

## Who this is for

You can solve function problems, but you rarely ask: what is this function actually for? If you want to fit a real problem into a formula, this chapter will teach you to label it first, before you start. You will learn to write down what range the formula covers and what conditions it depends on.

## What you will learn

By the end of this chapter, you will be able to write a model's domain and assumptions, tell a formula from the reality it maps, and use inverse variation for fixed-product problems.

- Re-derive what a function is: a rule that returns an output when given an input.
- State the domain and assumptions for a model, and know when it stops holding.
- Tell the map from the territory, so a formula never becomes reality.
- Walk through the full modeling process with one daily-life example.

## Prerequisites

Prior chapter: [10-quadratic-families.md](10-quadratic-families.md). This is chapter 11 in the path, difficulty intermediate, estimated reading time 14 minutes. You learned the linear function $y=kx+b$ in middle school. Estimating a taxi fare is really using it. This chapter upgrades that into a full modeling method.

## Opening

Before you call a taxi, you already have a rough estimate in your head: "ten kilometers, about thirty dollars."

> **Stop and Think**: Where does that "about" come from? What are you computing in your head? Describe your estimating process before reading on.
> Answer from intuition before reading on.

You probably thought something like this: the base fare is 13 dollars and covers 3 kilometers. Past 3 kilometers, each kilometer costs 2.5 dollars. Ten kilometers minus 3 is 7, and $7 \times 2.5 = 17.5$. Add the base fare: $13 + 17.5 = 30.5$. About thirty.

**What did you just discover?** You were already using a rule that turns an input (kilometers) into an output (fare). That rule is a function. You have been using it all along. You never gave it a name.

> Recall: In Chapter 09, when we took arguments apart, we kept asking "where is the hidden premise?" In this chapter, the premise changes its name to "assumption," and you are asked to write it out on purpose, next to the formula.

## Historical context

For a function, each allowed input has exactly one output. It took time to distinguish a function from a formula used to represent it. The early dates below follow the [MacTutor history of functions](https://mathshistory.st-andrews.ac.uk/HistTopics/Functions/).

```mermaid
timeline
    title A Timeline of Functions and Modeling
    1673 : Leibniz uses the word function
    1748 : Euler makes functions central to analysis
    1829 : Dirichlet helps distinguish functions from representations
    1987 : Box and Draper publish their book on experimental modeling
    2019 : Strogatz publishes Infinite Powers, popularizing the modeling story
```

The better a formula works, the bolder people get with it. Forget to mark the formula's edges, and trouble follows. Use a linear model to extrapolate population growth, ignore the resource ceiling, and the prediction drifts further and further from reality.

## Core concepts

### A Function Is a Conversion Rule from Input to Output

A function is a conversion machine: give it an input, and it gives back one output. Think back over your estimating process. What was the input? Kilometers. What was the output? Fare. What was the rule? Base fare plus the extra kilometers times the per-kilometer rate. Write those three things more tightly:

$$y=f(x)$$

$x$ is the input (kilometers), $f$ is the rule (the pricing method), $y$ is the output (fare). A function is a conversion machine: you give it an input, and it gives you back an output.

> **Stop and Think**: Can your estimating formula handle every input? If someone asks "how much for negative five kilometers," plug $x=-5$ into the formula. Does it give a number? Does that number mean anything? Think first before reading on.
> Answer from intuition before reading on.

A taxi can reverse. If it backs up five meters, it still travels five meters. With forward taken as positive, displacement can be negative. The distance used for a fare can only increase or stay the same. The allowed inputs form the domain.

**What did you just discover?** A negative value can make sense for displacement and fail as a fare distance. Before you substitute, ask what the input measures. This estimator accepts any nonnegative distance. In the notation below, $\mathbb{R}$ denotes the real numbers and the condition follows the vertical bar.

$$\text{dom}(f)=\{x\in\mathbb{R}\mid x\geq 0\}$$

If you forget this notation, walk back through the taxi estimate and rebuild it.

### A Model Starts from the Relationship That Matters

A model starts by asking which quantities change, what follows what, and what rule the change follows.

When would your estimate go wrong? Traffic making the meter jump? Surge pricing? A late-night surcharge? Those "ways it would go wrong" that you listed are the assumptions.

A model is a relationship that reality has been simplified into. Modeling from [first principles](../mental_models.md#first-principles-first-principles) asks three questions: which quantities are changing? What follows what? What rule does the change follow? Write the answers to those three questions on paper, and you get a function relationship. But how long that relationship holds depends on what you left out.

### The Map Remains Different from the Territory

A model is a map, and the territory always contains details the map left out. Your taxi estimate is a map. What did the map leave out? Traffic, surge pricing, weather, road conditions. When does what was left out bite you? When you think the formula still works, but reality has changed.

Once the relationship is built, there is one thing to remember: the formula is the map, reality is the territory. The map is useful because it leaves out a great deal. But leaving out is not the same as those details going away. A model always has some gap with reality. Its value is that the gap is acceptable. This is a scientific theory put forward by Box and Draper in their empirical modeling book, and it is the basic agreement among all model builders. Remember "[the map is not the territory](../mental_models.md#map-is-not-territory-map-is-not-territory)," and you will not worship the formula.

### Writing Down the Assumptions Is Part of the Model

Writing the assumptions down is part of the model, and assumptions state what stays the same and what is being ignored. Once you know the map is not the territory, the next step is to write down what was left out. These are the assumptions. Assumptions are the conditions you say out loud: "what stays the same, what I am ignoring." A model that is handed over properly should carry four things:

- The relationship: $y=f(x)$;
- The domain: what range $x$ takes;
- The assumptions: what conditions stay the same, what is left out;
- A failure warning: what situations mean you need to re-estimate.

Writing the domain and the assumptions clearly is part of using the model, not a decoration.

### Inverse Variation Keeps the Product Constant

Inverse variation describes two quantities whose product stays fixed, so when one rises by a factor the other falls by the same factor. Change the scene, and walk through the modeling process again. Run a fixed 600-meter course at a steady speed. The speed $v$ and the time $t$ are nailed down by that 600 meters: $v \times t = 600$. The harder you run, the less time you use. The slower you go, the more the speed has to drop. Laying a tablecloth of fixed area in the kitchen is the same idea. The product of length and width is a constant. Every bit the length gains, the width has to give back.

> **Stop and Think**: The distance is fixed at 600 meters. You triple your speed. How much time is left? Write down your guess before reading on.
> Answer from intuition before reading on.

“Faster means less time” leaves one question open. How much less? Plug it into $t=600/v$ and work it out: speed times 3, time divides by 3, and only a third is left. One quantity goes up by some factor, the other has to go down by the same factor. Neither can get away from it.

**What did you just discover?** Two quantities are tied together by a product that is not allowed to change. When one goes up, the other has to go down, and they move by the same factor in sync.

What you just found, written in math, is:

$$y=\frac{k}{x}\qquad(k\ne 0)$$

That product that is not allowed to change is the $k$ in the formula. Draw this relationship on a coordinate grid, and the curve you get is called a hyperbola. When $k>0$, the two branches fall in the first and third quadrants. When $k<0$, they fall in the second and fourth. On either branch, as $x$ grows, $y$ keeps getting smaller. The curve gets closer and closer to the axes but never touches them.

This curve needs to be seen next to the ones from earlier chapters to be clear. The [scale thinking](04-logarithms.md) in Chapter 04 watches the ratio stay fixed and asks "how many times bigger?" Inverse variation watches the product stay fixed and asks "who gives way for whom?" The [exponential growth](03-exponential-growth.md) in Chapter 03 is what happens when the ratio is fixed and the quantity keeps rolling up. Its direction is the opposite of inverse variation. One guards the product, one guards the ratio. Three kinds of "staying the same" grow into three different curves.

If you forget the graph of inverse variation, walk back through the fixed-distance run and rebuild it.

For more on how different kinds of knowledge fill different gaps, see [../life/06-knowledge-types-and-gaps.md](../life/06-knowledge-types-and-gaps.md), where the gap between knowing a recipe and cooking a dish is the same kind of gap as the one between a formula and its domain.

For a look at how models and assumptions connect to the way institutions manage cooperation, see [../society/07-institutions-and-cooperation.md](../society/07-institutions-and-cooperation.md), where every rule also carries hidden assumptions about what stays the same.

## Common misconceptions

**Misconception one: A formula can predict everything.**

Formulas always work in exercises, so it is easy to feel they cover everything. But real data has noise, and conditions drift over time. The right understanding is: a formula is an approximation with conditions. When the conditions change, fix the assumptions first, then talk about prediction. This kind of prudence is not a killjoy. It is taking responsibility for the result.

**Misconception two: The domain is only a formal requirement for exams.**

In class, the domain is often a free point: the denominator is not zero, the expression under the root is not negative, done and forgotten. It feels like it has nothing to do with reality. In fact, the domain is the pass that reality hands to the model. Negative distance, negative age: no matter how pretty the formula, they are not allowed in. Mark the domain clearly, and absurd results are kept at the door.

**Misconception three: The graph of inverse variation looks like a straight line getting closer to the axes.**

The two branches of the hyperbola do get closer and closer to the axes as they go on. They look like they are "approaching" them. But there is always a gap between the curve and the axes. No matter how close $x$ gets to 0, it never touches the vertical axis. It is also not a slanted straight line. A straight line goes straight on. A hyperbola curves on each branch. As $x$ grows, $y$ keeps getting smaller but never reaches 0. Which two quadrants the curve falls in is decided by the sign of $k$. $k>0$ puts it in the first and third quadrants. $k<0$ puts it in the second and fourth. Change the sign, and the two branches swap sides.

## Examples

**Example 1: Taxi fare, a daily model.** The base fare is 13 dollars and covers 3 kilometers. Past that, each kilometer costs 2.5 dollars. The fare function is:

$$f(x)=\begin{cases}13 & 0<x\le 3\\ 13+2.5(x-3) & x>3\end{cases}$$

The domain is $x>0$, because distance cannot be negative. The assumptions include no traffic, no surge pricing, and no time charge. In reality, once the meter jumps from traffic, the model should be updated. Source: this example is adapted from daily pricing rules to illustrate the modeling steps.

**Example 2: Hot water cooling.** Let the room temperature be $T_{\text{env}}$ and the initial water temperature be $T_0$. The water temperature over time is:

$$T(t)=T_{\text{env}}+(T_0-T_{\text{env}})\,e^{-kt}$$

The domain is $t\ge 0$. The assumptions are constant room temperature and no extra heating of the cup. This relationship connects to the exponential knowledge from Chapter 3. Switch to a thermos, and $k$ changes with it. The parameters in the model need to be re-estimated.

**Example 3: The domain keeps out absurd results.** The distance is $s(t)=vt$. If someone plugs in $t<0$, the formula still spits out a number. That number has no meaning. Mark $t\ge 0$ as the domain, and the absurd result is kept at the door.

**Example 4: Fixed distance, speed trades for time.** A 600-meter course is described by $v\times t=600$. Speed up to 6 meters per second, and it is done in 100 seconds. Slow to 3 meters per second, and the same course takes 200 seconds. The domain is $v>0$. The assumption is steady speed for the whole course, no turning back and no rest. Source: this example is adapted from daily pace conversion to illustrate the constant-product relationship.

## Author's note

Loving formulas is a good thing. Loving their edges is better. Every time you write down $f(x)$, add a line of assumptions next to it. That small move takes a few seconds, but when the model goes wrong, it tells you where to look first. Curiosity gives you the courage to put reality into a formula. Prudence reminds you the formula only works under the conditions you wrote down. With both, the model is safe to take out.

## Practical takeaways

- When you meet a formula, ask the domain first, then plug in numbers.
- When you write a report, list the assumptions next to the formula.
- When data and model do not match, check the assumptions first. Do not blame the formula yet.
- When you use the same model in a new scene, re-estimate parameters like $k$.
- When you discuss with someone, first restate the failure conditions of their model, then talk about the conclusion.

## Summary and next steps

A function turns input into output. The domain and the assumptions are the instruction sheet for a model: write down what range it works in and what conditions it depends on, so others know when to trust it. The map is not the territory, and the formula is not reality. Once the labels are on, the formula is safe to go out.

The next chapter, [12-calculus-rates.md](12-calculus-rates.md), starts calculus. The question we ask is: how does a relationship change over time?

## Reinvent It Yourself

Close the book. Work through the tasks below on your own. The focus here is on the process, not the standard answer.

1. In one sentence, say why the domain is part of the model.
2. Work out $f(2)$ and $f(10)$ from Example 1, and say what each means.
3. For "monthly phone bill = 58 dollars + data unit price $\times$ extra usage," write the domain and two assumptions.
4. Name a formula you have seen that was used past its breaking point, and say which assumption it broke.
5. Use "the map is not the territory" to explain: why does real data slap a model down?

**Try a new case** Boxes hold six pins each. How many boxes do you need for 20 pins? What does dividing by six leave out? Before checking, rate your confidence.

<details>
<summary>Reference points</summary>

1. The domain marks the real-world validity of the input. It is the direct expression of the assumptions.
2. $f(2)=13$ (has not passed the base distance); $f(10)=13+2.5\times7=30.5$ (ten kilometers costs 30.5 dollars).
3. Domain: extra usage $\ge 0$. Assumptions: monthly fee is fixed, unit price does not change, no coupons considered.
4. Example: using a linear trend to extrapolate population, ignoring resources and policy changes. The assumptions no longer hold.
5. The map leaves out terrain details. The model leaves out noise and variables. Past the range where it applies, it naturally distorts.

**Check and retry** Three boxes hold 18 and two pins remain. You need four. Revisit what the output represents. Boxes come in whole units. Try 18 pins. Exactly three boxes suffice.

</details>

---

**Thinking moves you practiced in this chapter**: pull out hidden assumptions + return to experience

When you estimated the taxi fare, you pulled out the conditions that would break the formula: traffic, surge pricing, late-night fees. Those are the assumptions. If you forget what the domain is, walk back to "how much for negative five kilometers" and rebuild it.

---

Mark your progress on the [learning path page](../learning_path.md) when you are ready. If something does not hold, follow the prerequisite chain back to patch it, then come back.
