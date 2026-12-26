---
title: "Logarithms: Turning Multiplication into Addition"
path: math
lang: en
difficulty: intermediate
order: 4
prerequisites:
  - "03-exponential-growth.md"
estimated_read_minutes: 13
concepts:
  - logarithms
assessment_points:
  - invert-exponential-with-log
models:
  - compounding
  - scale-thinking
values:
  - rationality
  - curiosity
self_check: true
misconceptions:
  - "Logarithms are a button on the calculator"
  - "Logarithmic growth and exponential growth are the same thing"
sources:
  - "Stewart, Precalculus: Mathematics for Calculus (2015), chapter on logarithmic functions"
  - "West, Scale: The Universal Laws of Growth (2017)"
---

# Logarithms: Turning Multiplication into Addition

## Who This Is For

You have read the last chapter on exponential growth and know that doubling is a frightening thing, but you may not be able to say clearly "how many doublings." This chapter gives you a new ruler built to measure exactly that kind of question. If you can multiply, divide, and work with powers, you can follow everything.

## What You Will Learn

By the end of this chapter, you will be able to read a logarithm as a reverse exponential, apply its three operation rules, and interpret a logarithmic scale.

- Explain how a logarithm answers the reverse of an exponential question.
- Use the three operation rules to turn multiplication and division into addition and subtraction.
- Tell logarithmic growth from exponential growth and avoid mixing them up.
- Read a logarithmic scale when a real-world comparison spans huge differences in magnitude.

## Prerequisites

Prior chapter: [Exponential Growth: Why Intuition Underestimates Change](03-exponential-growth.md).
This is chapter 4 in the path, difficulty intermediate.
Estimated reading time: 13 minutes. You have used scientific notation to write very large numbers — $10^6$ is one million. This chapter gives you a ruler built to measure "how many times bigger."

## Opening

Earthquake news often says "Richter magnitude 6," which sounds only a little higher than magnitude 5.

> **Stop and Think**: How much more energy does a magnitude 6 earthquake release compared to magnitude 5? 10%? 50%? Double? Answer from intuition before reading on.

One possible answer is "a bit stronger, less than double." In fact, a magnitude 6 earthquake releases about **32 times** the energy of a magnitude 5 (each step of 1 on the magnitude scale corresponds to a factor of $10^{1.5}\approx 31.6\approx 32$ — because the magnitude scale itself is defined using logarithms, so 1.5 steps corresponds to a multiplier of $10^{1.5}$). The numbers differ by 1, but the strength differs by that much.

**What did you just discover?** The magnitude scale is not an ordinary addition ruler — each step up does not add the same amount, it multiplies by the same amount. This is a multiplication ruler.

Seismologists did not want to write long strings of zeros in their records, so they built a special ruler that compresses multiplication into addition. That ruler is the logarithm.

> Recall: The last chapter said compound interest makes the principal double and double again.
> Now ask the other direction: if it doubled 8 times, how many times was it multiplied?

$2^8 = 256$. Last chapter's compounding question ran forward: "how much after all that multiplying?" This chapter asks the same process in reverse: "how many rounds of multiplying?" Asked in reverse, it is the logarithm.

## Historical Context

Logarithms were invented to replace slow multiplication and division with faster addition and subtraction. In 1614, the Scot Napier published *Mirifici Logarithmorum Canonis Descriptio* (Description of the Wonderful Canon of Logarithms). His motive was very practical: astronomers spent their days doing heavy multiplication and division, and he wanted to build a table that turned multiplication into addition. Almost at the same time, the Swiss Bürgi independently invented a similar method and published his own logarithm table in 1620. Logarithms were first built as a calculation tool, and only later were they strictly defined as functions — this is an established fact in the history of mathematics. Stewart discusses the background in the logarithmic functions chapter of *Precalculus*.

Before Napier and Bürgi, astronomers had been buried under heavy multiplication tables for decades, and in the 16th century a shortcut called prosthaphaeresis had already appeared: using trigonometric identities to turn multiplication into addition and subtraction. It was the same "turn multiplication into addition" idea, only with a less handy tool. Once logarithm tables arrived, they replaced prosthaphaeresis as the more general instrument; common logarithm tables and the slide rule then lasted until around 1972, when scientific calculators became common — those specific calculation tools have since been superseded, but the representation itself, turning multiplication into addition, survived. It is a typical case of a representation changing once.

```mermaid
timeline
    title A Brief History of Logarithm Thinking
    1614 : Napier publishes his logarithm table
    1620 : Bürgi publishes his logarithm table
    1742 : Common logarithm tables spread across Europe
    1822 : The slide rule becomes a standard engineer's tool
    1972 : HP-35 scientific calculator popularized; mental log computation declines
```

After calculators became common, many people forgot what logarithms were originally for and saw them as the button labeled `log` on the panel. The button hides the question it answers, and the misunderstanding starts there.

## Core Concepts

### A Logarithm Counts Rounds of Multiplication

A logarithm answers the reverse question: how many rounds of multiplying a base produce a given result.

> **Stop and Think**: Your money has grown to 16 times its original value. How many rounds of doubling (each round doubles it)? Work it out yourself.

You probably broke it down in your head: $16 = 2 \times 2 \times 2 \times 2$, four 2s multiplied together. The answer is 4 rounds.

Write the balances starting from 1 yuan. You get 1, 2, 4, 8, 16. There are five numbers but only four steps between them.

**What did you just discover?** A sixteenfold increase takes four doublings. Asking how many times to multiply by 2 to reach 16 gives the logarithm of 16 to base 2.

What you just discovered, written mathematically, is:

$$\log_b x = y \iff b^y = x$$

Read as: $b$ to the power $y$ equals $x$. So $\log_2 8 = 3$, because $2^3 = 8$. The logarithm is the inverse of the exponential. Put plainly, it counts how many rounds of multiplication.

If you forget this formula, walk back through "how many rounds" and rebuild it.

Here you changed the representation: instead of asking "how much after multiplying," you ask "how many rounds of multiplying." After the switch, huge multipliers become small countable steps, and multiplication splits into addition; but the cost is that you no longer see at a glance how big the original number is — $10^6$ and $10^9$ sit only three ticks apart on a log ruler, and the raw sense of ratio gets compressed. To get back to the original multiplier, walk back from "how many rounds": $b^y=x$, multiply the rounds back out and you have the ratio again.

### Three Rules Turn Multiplication into Addition

The three operation rules turn multiplication and division into addition and subtraction of logarithms. Try this: are $\log_2(8 \times 4)$ and $\log_2 8 + \log_2 4$ coincidentally equal?

Work it out: $\log_2(8 \times 4) = \log_2 32 = 5$. The other side: $\log_2 8 + \log_2 4 = 3 + 2 = 5$. They really are equal.

Why? Because $8 = 2^3$ (3 rounds), $4 = 2^2$ (2 rounds), multiplied together $8 \times 4 = 2^5$ (5 rounds). The rounds add up because when powers multiply, the exponents add.

**What did you just discover?** The rounds of a multiplication equal the sum of the individual rounds. This is why logarithms turn multiplication into addition.

What you just discovered, written mathematically, is:

$$\log_b(xy)=\log_b x+\log_b y$$

$$\log_b\!\left(\frac{x}{y}\right)=\log_b x-\log_b y$$

$$\log_b(x^k)=k\log_b x$$

Walk through the last two with numbers so they are not empty symbols. Quotient rule: $\log_2(32/4)=\log_2 8=3$; the other side $\log_2 32-\log_2 4=5-2=3$, equal. Power rule: $\log_2(8^2)=\log_2 64=6$; the other side $2\cdot\log_2 8=2\cdot 3=6$, also equal. Rounds subtract, rounds double — same intuition as the "rounds add" rule for multiplication.

With these three, a big multiplication problem can be broken into several small addition problems. This was exactly what made logarithm tables so valuable back in the day.

If you forget these three formulas, walk back through "rounds add up" and rebuild them.

### Exponential and Logarithm Are Inverse Operations

Exponential and logarithm are inverse operations: the exponential asks what a repeated multiplication produces, and the logarithm asks how many rounds it took. The three rules let us turn multiplication into addition, but there is a deeper relationship binding exponential and logarithm together. You already discovered that the logarithm is the reverse side of the exponential — the same process, where the exponential says "what does it multiply out to," the logarithm says "how many rounds." Written as formulas:

$$b^{\log_b x}=x \qquad \log_b(b^y)=y$$

$$y=b^x \iff x=\log_b y$$

Drawn on a graph, the exponential function and the logarithm function are symmetric about the line $y=x$. Exponential and logarithm are inverse operations. Solving exponential equations later depends entirely on this relationship.

### A Logarithmic Scale Compresses Huge Ratios into Equal Steps

A logarithmic scale makes each equal step stand for a fixed multiplication, so huge ranges fit on one line. Back to earthquakes: each step of 1 means multiplying by about 32. What do you think the magnitude scale looks like drawn out?

If it were an ordinary ruler with each step adding the same amount (0, 1, 2, 3), then magnitude 5 and 6 would look only a small step apart, and you would not feel the 32-fold gap at all. But if each step multiplies by the same amount (1, 10, 100, 1000), each step represents another factor of 10, and the distance between 5 and 6 is the same as between 4 and 5 — because their ratio is the same.

![Logarithmic scale](../../images/log-scale.svg)

Earthquake magnitude, pH of solutions, and decibels of sound all use this kind of ruler. Phenomena with huge differences in magnitude are much better shown on a logarithmic scale than on a linear one — this is a well-verified conclusion in science. West discusses it at length in *Scale*. This way of "looking at ratios instead of differences" is called [scale thinking](../mental_models.md#scale-thinking-scale-thinking) (scale-thinking). For more on how models compress reality, see [Map Is Not Territory](../nature/05-map-is-not-territory.md).

## Common Misconceptions

**Misconception 1: Logarithms are a button on the calculator.**

People treat it as a historical relic because it hides behind the `log` key. Press it and a result appears, with no sign of what happened in between. The correct model is: the logarithm is always asking "to what power." Every time you press `log`, you are really solving an exponential equation. The calculator only swallows the process.

**Misconception 2: Logarithmic growth and exponential growth are the same thing.**

Both have to do with "repeated multiplication," and both feel like "rising fast," so they get mixed up. In fact, the directions are exactly opposite. Exponential is being multiplied up repeatedly. Logarithm is asking in reverse how many rounds. The logarithm curve starts steep and flattens, growing slower and slower. Only when you replace the $x$ axis of an exponential function with a logarithmic scale does its curve become a straight line. Telling these two kinds of growth apart keeps you from being frightened by "skyrocketing" numbers in the news.

## Examples

**Example 1: Doubling problem.**
The principal has grown to 16 times its original value. How many rounds? $\log_2 16 = 4$. The answer is 4 rounds. Breaking it down, $16 = 2^4$, the base 2 multiplied 4 times.

**Example 2: Decibels.**
The sound pressure level formula is $L = 20\log_{10}(p/p_0)$, where $p_0=20\,\mu\text{Pa}$ is the quietest sound a human ear can hear, used as a fixed reference baseline; you divide the measured pressure $p$ by this baseline, take the logarithm, and you have "how many rounds above the hearing threshold." The leading factor 20 appears because sound pressure is a field quantity (not energy), and energy is proportional to the square of the field quantity, so $\log_{10}(p/p_0)^2=2\log_{10}(p/p_0)$, and multiplying by 10 gives 20. When sound pressure grows 10 times, $\log_{10}$ goes from 0 to 1, and decibels grow by 20. Multiplication is compressed into addition. This is the logarithmic scale at work. Source: Stewart (2015) example type.

**Example 3: Change of base formula.**

$$\log_b x=\frac{\ln x}{\ln b}=\frac{\log_{10} x}{\log_{10} b}$$

Here $\ln x$ is the natural logarithm, which is the logarithm base $e\approx 2.718$ ($\ln x=\log_e x$); $\log_{10}$ is the common logarithm, base 10. Calculators usually only know common bases (the `log` key) and natural logarithms (the `ln` key). The change of base formula is the bridge from one base to another. For mental math, focus on the special values: $\log_{10} 1000 = 3$, because $10^3 = 1000$.

## A Word from the Author

Logarithms are not hard in themselves. What is hard is thinking about the same fact from a different direction. The exponential asks "how much will it grow to." The logarithm asks "how many rounds does it take." Two sentences describe the two ends of the same thing. People who can switch freely between these two questions do not get frightened or fooled by growth data: the scary big numbers in the news, divided down, are often only a few rounds of doubling. What really needs watching is how long that doubling rhythm can last.

## Practical Takeaways

- When you see magnitude in the news, convert to a multiplier first before judging strength. Do not be fooled by "only 1 step apart."
- When reading decibels or pH, first work out how many times each major step represents, then talk about size.
- When estimating orders of magnitude, use logarithmic scale for comparison. Compress the huge numbers first instead of calculating hard.
- When facing "how big is $2^{40}$," take $\log_2$ first to count how many rounds. Much faster than multiplying step by step.
- When reviewing growth data, change the vertical axis to a logarithmic scale. If the curve is close to a straight line, the doubling speed is stable. For a deeper look at how to record and review growth, see [After Action Review](../life/04-after-action-review.md).

## Summary & Next Steps

The logarithm is the reverse question of the exponential. It turns "to what power" into a number you can calculate. The three operation rules turn multiplication and division into addition and subtraction. Logarithmic scale makes huge numbers with big magnitude differences readable. Telling logarithmic from exponential growth is the key takeaway of this chapter.

The three operation rules have been in use throughout this chapter, but we have not given a complete proof. The ratio relationships in geometry work the same way. Next, in [Similarity: Measuring a Tower from Its Shadow](05-similar-triangles.md), we go back under the sun and measure a tall building from a stick's shadow — why can a proportion replace a ruler? As for "when does a rule count as proved," we will talk about that with counterexamples in chapter 09.

## Reinvent It Yourself

Close the book. Try to answer the questions below. Do not chase a perfect answer. Write your own version first, then compare with the reference points.

1. In one sentence, explain: what question is $\log_b x$ asking?
2. Without a table, work out $\log_2 32$ and $\log_{10} 1000$.
3. Why does $\log_2 3 + \log_2 5 = \log_2 15$? Write out the reasoning.
4. Sketch a rough graph each for exponential growth and logarithmic growth. Mark the difference.
5. Give a real-life example of a logarithmic scale. What does it compress?

<details>
<summary>Reference points</summary>

1. How many times the base $b$ must be multiplied to get $x$. The logarithm is the inverse of the exponential.
2. $\log_2 32 = 5$ (because $2^5=32$); $\log_{10} 1000 = 3$.
3. By $\log_b(xy)=\log_b x+\log_b y$, take $b=2$, $x=3$, $y=5$.
4. The exponential curve gets steeper and steeper. The logarithm curve starts steep and flattens out.
5. Example: Richter magnitude. A difference of 1 means about 32 times the energy. The numbers differ by 1. What is compressed is the magnitude difference.

</details>

---

**Thinking moves you practiced in this chapter**: Guess first, then verify + push to the extreme + change the representation

You guessed "a small difference" for magnitude 6 versus 5, but the real difference was 32 times. Pushing numbers toward infinity, an ordinary ruler cannot hold them, so you needed a multiplication ruler.

---

When you are ready, mark your progress in your copy of the [learning checklist](../learning_path.md). If you are stuck, follow the prerequisite chain back and review, then come back.
