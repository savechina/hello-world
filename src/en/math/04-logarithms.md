---
title: "Logarithms: Turning Multiplication into Addition"
path: math
lang: en
difficulty: intermediate
order: 4
prerequisites:
  - "03-exponential-growth.md"
estimated_read_minutes: 18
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
  - "OpenStax, College Algebra 2e §6.5. https://openstax.org/books/college-algebra-2e/pages/6-5-logarithmic-properties"
  - "OpenStax, College Algebra 2e §6.3. https://openstax.org/books/college-algebra-2e/pages/6-3-logarithmic-functions"
  - "Wooster Physicists, Slide Rule Theory. https://woosterphysicists.scotblogs.wooster.edu/2022/04/08/slide-rules/"
  - "MacTutor, John Napier. https://mathshistory.st-andrews.ac.uk/Biographies/Napier/"
  - "Jörg Waldvogel, Jost Bürgi and the discovery of the logarithms (2014), p. 104. https://ems.press/content/serial-article-files/45508#page=16"
  - "St Andrews, Biographical Encyclopedia of Astronomers, Bürgi. https://mathshistory.st-andrews.ac.uk/BEA/burgi_bea.pdf"
  - "Simon A. M. van der Salm, Mirifici Logarithmorum Canonis Reconstructio, §2.5. https://www.rekeninstrumenten.nl/Publicaties/Reconstruction_Napiers_log_table_vs_1-4.pdf#page=11"
  - "USGS, Measurement of pH, National Field Manual A6.4, p. 2. https://pubs.usgs.gov/tm/09/a6.4/tm9a6.4.pdf#page=10"
  - "USGS General Information Product 15, Glossary, magnitude. https://store.usgs.gov/assets/yimages/PDF/205515.pdf"
  - "USGS, ComCat Event Terms, magnitude. https://earthquake.usgs.gov/data/comcat/data-eventterms.php"
  - "OSHA Technical Manual, III.5, sound pressure level. https://www.osha.gov/otm/section-3-health-hazards/chapter-5"
  - "HP Virtual Museum, HP-35. https://www.hp.com/hpinfo/abouthp/histnfacts/museum/personalsystems/0023/index.html"
  - "Stewart, Precalculus: Mathematics for Calculus (2015), chapter on logarithmic functions"
  - "West, Scale: The Universal Laws of Growth (2017)"
---

# Logarithms: Turning Multiplication into Addition

## Who This Is For

Last chapter we folded a sheet three times to get eight layers. Take a stack of eight layers instead. Can you work out how many folds it took? Say how many layers you started with and what kind of fold you have in mind.

## What You Will Learn

In this chapter you will make a ruler that can multiply. Three questions will help you build it.

- Given a start, a fixed multiplier and a final value, how can you find the number of rounds?
- How can adding two lengths give you a product? Will the trick also work for division and powers?
- On scales for earthquakes, sound pressure and pH, which quantity changes by a factor from one mark to the next?

## Prerequisites

Read [Exponential Growth](03-exponential-growth.md) first. You will need multiplication and division. Recall that $10^6$ is six tens multiplied together, or one million. Estimated reading time: 18 minutes.

## Opening

An earthquake report might give a magnitude of 5 or 6. Magnitude measures the size of an earthquake. What does a difference of one mean for the energy released?

> **Stop and Think**: Use this approximate rule for earthquake energy from the US Geological Survey. Each unit increase in magnitude multiplies the estimated energy by about 31.6. How often do you use the factor from magnitude 5 to 7?

Multiply once from 5 to 6 and again from 6 to 7. That gives 31.6 × 31.6 = 998.56, about a thousandfold. If you got 63.2, check the base for the second step.

**What did you just discover?** Equal steps in magnitude correspond to approximately equal energy factors. The factor comes from an empirical relation. The numbers 5 and 6 alone cannot supply it.

This estimate concerns energy. Magnitude alone cannot tell you how strongly a particular street shook. Suppose one step to the right always doubles the amount. Can we build a scale that tells us the ratio of the end value to the start? What would a step to the left do?

> Recall the last chapter. Start with one unit and double it each round. You now have 256 units. How many rounds did it take? What if you started at eight?

Eight twos multiplied together give 256. Starting at 8, first divide the final value by the start. That gives 256 ÷ 8 = 32. A product of five twos gives 32, so this time it took five rounds. Find the factor, then ask how many rounds produced it.

## Historical Context

In the sixteenth century astronomers had to multiply numbers with many digits. A method called prosthaphaeresis used trigonometric identities and tables to do the work with sums and differences. What if each number had a partner in a table? To multiply, you could add the partners and look up the result in reverse.

In 1614 John Napier of Scotland published *Mirifici Logarithmorum Canonis Descriptio*, describing his table of logarithms. The Swiss mathematician Jost Bürgi developed a similar method independently and published his own tables in 1620. Early tables used different conventions from ours. We will rebuild the idea with doublings.

Later, slide rules put scales on sliding strips. Adding the lengths for 2 and 3 gave a reading of 6. In 1972 Hewlett-Packard introduced the HP-35 scientific calculator. Even with a calculator handy, try the two paper strips to see how multiplication works.

```mermaid
timeline
    title A Brief History of Logarithm Thinking
    1614 : Napier publishes his logarithm table
    1620 : Bürgi publishes his logarithm table
    1972 : Hewlett-Packard introduces the HP-35 scientific calculator
```

Which number should go next to 1 in our table? Starting with 1, how many doublings leave you at 1?

## Core Concepts

### A Logarithm Counts Rounds of Multiplication

It takes zero doublings. Write 0 next to 1. Now pair a larger number with its round count.

> **Stop and Think**: The amount of money you have grows to 16 times its original value by doubling each round. How many rounds? Check it two ways.

One way is to write 16 as a product of four twos. Check that count a second way.

Write the balances starting from 1 yuan. You get 1, 2, 4, 8, 16. There are five numbers but only four steps between them.

**What did you just discover?** A sixteenfold increase takes four doublings. Asking how many times to multiply by 2 to reach 16 gives the logarithm of 16 to base 2.

Cover the 4 in $2^4=16$. What power of 2 gives 16? Write $\log_2 16$ for that missing exponent. Our answer reads $\log_2 16=4$. Replace the multiplier 2, called the base, by $b$. Write $x$ for the factor 16 and $y$ for the exponent 4. The double arrow means that each statement implies the other.

$$\log_b x = y \iff b^y = x$$

Since $2^3=8$, we have $\log_2 8=3$. How could you go from one to a half? Dividing by two is multiplying by $2^{-1}$, so $\log_2(1/2)=-1$. Even a fraction of a round can make sense. What should two equal half steps each multiply by to give 4? Since 2 × 2 = 4, $4^{1/2}=2$ and $\log_4 2=1/2$. The general question asks for an exponent.

We work with real numbers. The base $b$ must be positive and $b\ne 1$. Every power of one equals one, so the output would never identify a unique exponent. The input $x$ of the logarithm must be positive because every real power of a positive base is positive. Under these conditions each positive number has a unique exponent.

Why should every positive number have exactly one exponent? We use a property of real powers here. For a base above one, increasing the exponent takes us continuously upward from arbitrarily near zero to arbitrarily large values. For a base between zero and one, the direction reverses.

If you forget this formula, walk back through "how many rounds" and rebuild it.

We changed the representation. On a base-ten scale, $10^6$ and $10^9$ are only 9 − 6 = 3 steps apart. To recover the original factor, work backward. Three steps give $10^3=1000$. Reading steps as factors would turn a thousandfold difference into a factor of three.

### When factors multiply, what happens to the round counts? {#three-rules-turn-multiplication-into-addition}

> **Stop and Think** Starting at 1, it takes two doublings to reach 4. Multiply 4 by 4 and you get 16, four doublings from 1. Mia gets four rounds from 2 + 2. Lin gets four from 2 × 2. Can you pick two factors that make their rules disagree? Try both rules, then count doublings from 1.

**What did you just discover?** I replaced the first 4 with 8. That takes three rounds. The other factor still takes two. Mia gets 3 + 2 = 5 and Lin gets 3 × 2 = 6. Count the steps in 1, 2, 4, 8, 16, 32. There are five. A sixth would give 64.

Work it out: $\log_2(8 \times 4) = \log_2 32 = 5$. The other side: $\log_2 8 + \log_2 4 = 3 + 2 = 5$. They really are equal.

Why? Because $8 = 2^3$ (3 rounds), $4 = 2^2$ (2 rounds), multiplied together $8 \times 4 = 2^5$ (5 rounds). The rounds add up because when powers multiply, the exponents add.

**One more step.** The rounds of a multiplication equal the sum of the individual rounds. This is why logarithms turn multiplication into addition.

Divide 32 by 4 to get 8. In powers of two, $2^5÷2^2=2^3$, so the exponents subtract. Now square 8. Since $(2^3)^2=2^6$, the exponent doubles.

We will use the laws of real exponents. All three rules use the same positive base $b$ with $b\ne 1$. In the power rule $k$ may be any real number.

Take positive numbers $x$ and $y$. Write $u=\log_b x$ and $v=\log_b y$. By definition $x=b^u$ and $y=b^v$. Substitute to obtain $xy=b^{u+v}$, $x/y=b^{u-v}$ and $x^k=b^{uk}$. Reading off each exponent gives the logarithm of the expression on the left.

What you just discovered, written mathematically, is:

$$\log_b(xy)=\log_b x+\log_b y$$

$$\log_b\!\left(\frac{x}{y}\right)=\log_b x-\log_b y$$

$$\log_b(x^k)=k\log_b x$$

Walk through the last two with numbers so they are not empty symbols. Quotient rule: $\log_2(32/4)=\log_2 8=3$; the other side $\log_2 32-\log_2 4=5-2=3$, equal. Power rule: $\log_2(8^2)=\log_2 64=6$; the other side $2\cdot\log_2 8=2\cdot 3=6$, also equal. Rounds subtract, rounds double — same intuition as the "rounds add" rule for multiplication.

With these three, a big multiplication problem can be broken into several small addition problems. This was exactly what made logarithm tables so valuable back in the day.

If you forget these three formulas, walk back through "rounds add up" and rebuild them.

A classmate changes multiplication to addition and writes $\log_2(8+4)=\log_2 8+\log_2 4$. Evaluate the right side. If you put that exponent back on 2, do you get 8 + 4?

The right side is 5, and $2^5=32$. The left side has to give back 12. One small example and a backward check catch the mistake.

### Exponential and Logarithm Are Inverse Operations

From eight units work backward to three rounds, $\log_2 8=3$. Plug the rounds back in. You have $2^3=8$ units again. Start instead with three rounds, get eight units and count back to three. Each operation undoes the other, so they are inverses. For a positive input $x$ in the first case and any real exponent $y$ in the second, we get

$$b^{\log_b x}=x \qquad \log_b(b^y)=y$$

Write three rounds and eight units as the pair $(3,8)$. For $2^3=8$ the input is 3. For $\log_2 8=3$ it is 8. Now write $x$ for the exponent and $y$ for the result. The same relationship becomes

$$y=b^x \iff x=\log_b y$$

Swapping the coordinates of $(3,8)$ gives $(8,3)$. Fold a graph with the same scale on both axes along the line $y=x$. The two axes trade places. This explains the reflection between the graphs of the exponential and logarithmic functions.

### A Logarithmic Scale Compresses Huge Ratios into Equal Steps

Put 1, 10, 100 and 1000 at four equally spaced marks. Each step multiplies the value by ten. Add another mark. Now let one step represent a rise of one unit in earthquake magnitude. Which quantity changes by a constant factor?

Magnitude increases by one from 4 to 5 and again from 5 to 6. Each step multiplies the estimated energy by about 31.6 under our opening rule. Dividing the magnitude labels themselves gives two different ratios, 5÷4 = 1.25 and 6÷5 = 1.2.

<a id="slide-workshop"></a>

Make a slide rule for a friend. Each strip has only the marks 1, 2, 3, 5 and 10. Equal lengths stand for equal factors. The distance from 1 to 2 matches the distance from 5 to 10. Print both strips together and cut around the rectangles, or trace them on two strips of paper. Bring the marked edges together.

![Two matching paper strips marked only at 1, 2, 3, 5 and 10](../../images/slide-strips.svg)

Can you add 4, 8 and 9 to the lower scale using only a pencil and the sliding strips? Draw the first mark you can justify. Write directions and let a friend try them on a fresh pair.

<details><summary>Move a length along the scale and compare with the diagram</summary>

Line up the upper 1 with the lower 2. Moving from 1 to 2 on top doubles the starting value. On the lower strip you start at 2, so the upper 2 points to 4. Slide the upper 1 to that new 4. Now the upper 2 points to 8.

To get from 3 to 9, multiply by three. Line up the upper 1 with the lower 3 and see where the upper 3 lands. The mark for 9 should be close to 10. The diagram below leaves it out for you to add.

![In A, each of four equal steps multiplies by 10, from 1 to 10000. In B the top marks 1 and 3 meet 2 and 6 below](../../images/log-scale.svg)

</details>

Choose a scale to fit the question. To compare growth factors, a logarithmic scale gives 1 to 10 and 10 to 100 equal lengths. To compare amounts added, a linear scale shows the difference between gains of 9 and 90. This is one use of [scale thinking](../mental_models.md#scale-thinking-scale-thinking).

Open the diagram above. Panel B enlarges one step from 1 to 10 in panel A. To make another pair you can copy the marks in B twice. Here log means the common logarithm, with base ten. The mark for 1 lies at distance zero because $10^0=1$.

Check that both strips span the same distance from 1 to 10. Put the upper 1 over the lower 2. Which number faces the upper 3? Starting from 1 on the lower strip you travel to 2, then follow the upper scale to 3. The distances add up to $\log_{10}2+\log_{10}3=\log_{10}6$. You read 6 below.

Now put the upper 1 over the lower 3. Predict where the upper 2 will land before sliding the paper. If it misses 6, check that you lined up the mark for 1 and did not use the edge of the paper.

Suppose both marks for 2 shift right by the same small distance. All other printed marks are correct. Will 2 × 3 and 3 × 2 still agree? Devise a check that could catch the error and try it on paper.

<details><summary>Which check catches the shift?</summary>

In 2 × 3 the first length is too long. In 3 × 2 the second is too long by the same amount. Both land at the same wrong spot. Marking 4 uses the faulty 2 twice, doubling the shift. Marking 9 uses only 3 and is unaffected.

Try 2 × 5. Line up the upper 1 with the lower 2. The upper 5 should meet the lower 10 but now overshoots. This check uses an unchanged mark. If we did not know which marks to trust, one mismatch alone could not identify 2 as the culprit.

</details>

Now try 4 × 5. Line up the upper 1 with the lower 4. Look for the upper 5. It sticks out beyond the lower scale. Can you bring it back without making a longer strip?

<details><summary>How can two short scales give a product over ten?</summary>

Put the upper 10 over the lower 4. Moving left from 10 to 5 halves the value. The same distance on the lower strip halves 4, so you read 2. You have found 4 × 5 ÷ 10. Restore that factor of ten to get 2 × 10 = 20. Write instructions for someone else to try 6 × 5. Will they report 3 or 30?

</details>

## Common Misconceptions

**Misconception 1: Logarithms are a button on the calculator.**

Suppose the `log` key gives 2 for an input of 100. Could a different base give a different answer? Starting from 1, two factors of ten give 100. In base two, six rounds give 64 and seven give 128. The exponent you need lies between six and seven.

**Misconception 2: Logarithmic growth and exponential growth are the same thing.**

Plot round number $x$ horizontally and amount $y$ vertically. Doubling from one unit gives $(0,1)$, $(1,2)$, $(2,4)$ and $(3,8)$. The gains are 1, 2 and 4, so the graph gets steeper. Which axis could you change to give each doubling the same height on paper?

Keep the rounds evenly spaced and use a base-two logarithmic scale on the vertical axis. The heights for 1, 2, 4 and 8 become 0, 1, 2 and 3. Since $y=2^x$, we have $\log_2 y=x$. The plotted points lie on a line while the amount still grows exponentially. To graph the logarithmic function $y=\log_2 x$, ask the reverse question. How many doublings produced $x$ units?

## Examples

**Example 1. What if only whole rounds count?**
To reach 16 times the starting amount takes four doublings, since $2^4=16$ and $\log_2 16=4$. What if you need at least 12 times the start? Three doublings give 8 and four give 16. The exponent $\log_2 12$ lies between 3 and 4. In whole rounds you must wait for round four. [How many books can two questions distinguish?](../learning_path.md#desk-questions)

**Example 2: Decibels.**
In air the reference pressure is $p_0=20\,\mu\text{Pa}$, or 20 micropascals. This reference is a convention. The quietest sound someone can hear varies with the listener and frequency.

Sound pressure fluctuates. Take closely spaced readings at equal intervals. Square them, average the squares and take the square root to estimate the effective pressure. Sampling a sine wave only at its peaks would overestimate it. Suppose this pressure rises from 40 to 400 micropascals. Dividing by the reference gives ratios of 2 and 20. Their logarithms differ by $\log_{10}20-\log_{10}2=\log_{10}10=1$.

By convention, sound pressure level uses ten times the common logarithm of the squared pressure ratio. Here the squared ratios are 4 and 400, a factor of 100. Since $10^2=100$, the increase is 10 × 2 = 20 decibels. Write $p$ for the effective pressure. Bringing the exponent 2 outside by the power rule gives $L=10\log_{10}[(p/p_0)^2]=20\log_{10}(p/p_0)$.

**Example 3: Change of base formula.**

Start with $2^3=8$ and take base-ten logarithms. The power rule gives $3\log_{10}2=\log_{10}8$. Divide both sides by $\log_{10}2$ to recover the exponent 3.

In general, put $y=\log_b x$, so $b^y=x$. Taking base-ten logarithms gives $y\log_{10}b=\log_{10}x$. Since $b\ne 1$, we have $\log_{10}b\ne 0$ and can divide by it to find $y$. Natural logarithms, written $\ln$, work the same way.

$$\log_b x=\frac{\ln x}{\ln b}=\frac{\log_{10} x}{\log_{10} b}$$

Here $\ln x$ means the natural logarithm with base $e\approx 2.718$. If you have only `log` and `ln` keys, test them with 1000. The base-ten key will return 3 because $10^3=1000$. If you forget the change of base formula, go back to $2^3=8$. Which way should you divide the two logarithms to get 3?

Go back to [compounding](../mental_models.md#compounding-compounding-and-accumulation) in the last chapter. Leave interest in the account and it earns more interest next period. Suppose you start with 100 dollars at 10% per period, credited at the end of each period. Last time you multiplied to see when the balance first reached 200 dollars. Try logarithms. A friend suggests rounding to the nearest period, even if that means rounding down. How would you check?

<details><summary>Check two consecutive balances</summary>

The target is 200 ÷ 100 = 2 times the start. Each period multiplies the balance by 1.1. First find the exponent in $1.1^t=2$. Changing base gives $t=\log_{10}2/\log_{10}1.1\approx7.27$.

Return to the rule about when interest is credited. Keep full precision until the end. After seven periods $100×1.1^7$ is about 194.87 dollars. Multiply by 1.1 once more and the balance after eight periods is about 214.36 dollars. Each period adds money, so the eighth is the first to pass the target.

</details>

## A Word from the Author

When I read about an eightfold change, I write down both endpoints. From 2 to 16, the final value is eight times the start, exactly three doublings. The amount added is 16 − 2 = 14, seven times the start. How long did those three rounds take? What evidence would justify expecting another one?

## Practical Takeaways

How large is $2^{40}$? Taking a base-two logarithm only gives you back 40. For the number of decimal digits try base ten. By the power rule $\log_{10}(2^{40})=40\log_{10}2$. Using 0.30103 for $\log_{10}2$ gives about 12.0412. The number lies between $10^{12}$ and $10^{13}$ and has 13 digits.

Check without a logarithm table. Since $2^{10}=1024$, we have $2^{40}=1024^4$. Put 1024 between 1000 and 1100. Its fourth power lies between $10^{12}$ and $1.4641×10^{12}$. The digit counts agree.

One scale even reverses direction. To get pH, take the base-ten logarithm of hydrogen ion activity and reverse its sign. In water, think of activity as an effective concentration relative to a standard value. It has no units. A drop from $10^{-5}$ to $10^{-6}$ leaves only a tenth of the activity, yet pH rises from 5 to 6.

## Summary & Next Steps

A logarithm recovers the exponent from a factor. The product, quotient and power rules follow from the laws of real powers. Numerical cases check the results. The proof covers all allowed inputs because we wrote arbitrary positive numbers as powers of the same base.

Next, in [Similarity](05-similar-triangles.md), measure a tower using the shadow of a stick. When can a ratio of lengths carry over to a second pair? After [Logic and Argument](09-logic-argumentation.md), try dropping a condition in the log rules and looking for a counterexample.

## Cross-Path Connections

Plot the reach of a message in [Networks and Contagion](../nature/06-networks-and-contagion.md). If positive counts at equal time intervals line up on a rising straight line with a logarithmic vertical scale, the doubling time may have held roughly steady. In [Models and Uncertainty](../nature/07-models-and-uncertainty.md) and [Evidence and Science](../philosophy/03-evidence-and-science.md), ask which new observation would challenge that hypothesis. In [Learning from Experience](../life/04-learning-from-experience.md), save your prediction before checking the next count.

## Reinvent It Yourself

Close the book. Try to answer the questions below. Do not chase a perfect answer. Write your own version first, then compare with the reference points.

1. In one sentence, explain: what question is $\log_b x$ asking?
2. Without a table, work out $\log_2 32$ and $\log_{10} 1000$.
3. Why does $\log_2 3 + \log_2 5 = \log_2 15$? Write out the reasoning.
4. Sketch a rough graph each for exponential growth and logarithmic growth. Mark the difference.
5. Give a real-life example of a logarithmic scale. What does it compress?

**Try a new case** Each copy of a photo has half the area of the previous one. Starting at 96 square centimeters, how many copies does it take to reach at most 10 square centimeters? Work alone, mark the step you feel least sure about, and list the area after each halving.

<details>
<summary>Reference points</summary>

1. Find the exponent $y$ such that $b^y=x$, with $b>0$, $b\ne 1$ and $x>0$. The exponent may be negative or fractional.
2. $\log_2 32 = 5$ (because $2^5=32$); $\log_{10} 1000 = 3$.
3. Let $u=\log_2 3$ and $v=\log_2 5$. By definition, $2^u=3$ and $2^v=5$. Multiply to get $2^{u+v}=3×5=15$. The exponent that gives 15 is therefore $u+v=\log_2 15$.
4. Plot $(0,1),(1,2),(2,4)$ for $y=2^x$. The curve steepens to the right. Swap each pair for $y=\log_2 x$ to get $(1,0),(2,1),(4,2)$. Each rise of one now takes a doubling of the input.
5. Under the opening estimate, moving two steps from magnitude 5 to 7 corresponds to about 31.6 × 31.6 ≈ 1000 times as much energy.

**Check and retry** The areas are 48, 24, 12 and 6. It takes four copies. If you rounded down, check the cutoff. Twelve still exceeds ten. Try a limit of twelve. Three copies now suffice.

</details>

**Try again** Suppose a file halves each round from 80 units. When is it first strictly below ten? Choose a whole starting size that first passes the test in round three.

<details><summary>Check the second attempt</summary>

The sizes are 40, 20, 10 and 5. Round three gives exactly ten. Strict inequality requires four rounds. Allow equality and three suffice.

To keep the strict limit and finish in round three, round two must be at least 10 and round three below 10. Reverse two and three halvings respectively. The start must be at least 40 and below 80. Try 64. It gives 32, 16 and 8.

</details>

---

**Thinking moves you practiced in this chapter**: Guess first, then verify + push to the extreme + change the representation

Multiply forward, then count the factors backward. Repeat with a different base.

---

When you are ready, mark your progress in your copy of the [learning checklist](../learning_path.md). If you are stuck, follow the prerequisite chain back and review, then come back.
