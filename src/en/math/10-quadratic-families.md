---
title: "Quadratics: Three Faces of Squared Relationships"
path: math
lang: en
difficulty: intermediate
order: 10
prerequisites:
  - "06-pythagorean-theorem.md"
  - "09-logic-argumentation.md"
estimated_read_minutes: 20
concepts:
  - quadratic-families
assessment_points:
  - solve-and-model-quadratics
models:
  - first-principles
  - compounding
values:
  - curiosity
  - rationality
self_check: true
misconceptions:
  - "A negative discriminant means the problem is wrong"
  - "Completing the square is a pointless rearrangement"
  - "The direction a parabola opens is set by the constant term"
sources:
  - "OpenStax, Algebra 1 §9.9.2 https://openstax.org/books/algebra-1/pages/9-9-2-different-forms-of-quadratics"
  - "OpenStax, College Algebra with Corequisite Support §2.5 https://openstax.org/books/college-algebra-corequisite-support/pages/2-5-quadratic-equations"
  - "OpenStax, College Algebra §1.3 https://openstax.org/books/college-algebra/pages/1-3-radicals-and-rational-exponents"
  - "OpenStax, University Physics I, Chapter 3, Key Equations https://openstax.org/books/university-physics-volume-1/pages/3-key-equations"
  - "OpenStax, Physics §5.3 https://openstax.org/books/physics/pages/5-3-projectile-motion"
  - "Galileo, Two New Sciences, Fourth Day, Theorem I https://www.spirasolaris.ca/sbb6Fourth_Day.pdf"
  - "Galileo, Two New Sciences, Third Day, inclined plane https://galileoandeinstein.phys.virginia.edu/tns_draft/tns_160to243.html"
  - "MacTutor, Al-Khwarizmi https://mathshistory.st-andrews.ac.uk/Biographies/Al-Khwarizmi/"
  - "MacTutor, Apollonius of Perga https://mathshistory.st-andrews.ac.uk/Biographies/Apollonius/"
  - "Stewart, Precalculus: Mathematics for Calculus (2015)"
  - "Strogatz, Infinite Powers (2019)"
---

# Quadratics: Three Faces of Squared Relationships

## Who this is for

A basketball, a drop from a fountain and a stone arch all suggest an arc. We once modeled an arch as part of a circle. Someone says all three arcs are parabolas. Where would you measure to check?

## What you will learn

Start with a missing piece of a square. Use it to derive the quadratic formula and check your answers on a graph.

- Simplify square roots and explain what $\sqrt{a}$ means.
- Complete the square and use the discriminant to count real roots.
- Sketch a parabola, find its axis and vertex, and check where the maximum or minimum is allowed.
- Read the roots as the $x$-coordinates where the graph meets the $x$-axis.

## Prerequisites

Prior chapter: [Logic and Argument](09-logic-argumentation.md).
Chapter 10 of 14 is at the intermediate level. Estimated reading time: 20 minutes.
You will need powers, square roots, linear equations and the [Pythagorean theorem](06-pythagorean-theorem.md).

## Opening

Plot time horizontally and height above ground vertically. A model gives the ball heights of 0, 15, 20, 15 and 0 meters at seconds 0, 1, 2, 3 and 4.

> **Stop and Think**: Plot the five points. Which pairs have equal height? Are the changes equal? Do the points alone fix every intermediate height?

Seconds 0 and 4 match, as do 1 and 3. Successive height changes are 15, 5, −5 and −15 meters. Subtract again and each difference is −10 meters.

**What did you just discover?** The points suggest symmetry and quadratic change. Straight segments could also join them. What fixes the height at half a second?

Take upward as positive. The ball starts at 20 m/s. Ignore drag and approximate downward acceleration by 10 m/s². Vertical velocity falls uniformly by 10 m/s each second. In the first second it goes from 20 to 10 m/s, averaging $(20+10)÷2=15$ m/s because the change is uniform. Multiply 15 m/s by 1 second to get a rise of 15 meters.

Why average the endpoints? A quarter of a second in, the velocity is $20-10×0.25=17.5$ m/s. At three quarters of a second it is $20-10×0.75=12.5$ m/s. One is 2.5 above 15, the other 2.5 below. With a uniform change, the same cancellation works for every pair of times equally far from the midpoint.

At time $t$ the vertical velocity is $20-10t$ m/s. A negative sign means the ball is moving down. Pick any time after launch up to landing. Add the initial and final velocities and divide by 2 to get the average, $(20+20-10t)/2=20-5t$ m/s. Multiply by $t$ seconds to get the net change in height. Since the ball starts at ground level, its height is $20t-5t^2$ meters.

<a id="cart-stop"></a>Program a toy car moving straight ahead. It starts at 20 cm/s and ends at 10 cm/s one second later. In each half second the speed may hold steady or fall uniformly. You set only the speed halfway through. Someone predicts exactly 15 cm. Can you make it travel 16 cm? How about 18? Write instructions a friend could use for a different target, including a way to reject impossible requests.

<details><summary>Try braking early and late</summary>

Slow to 10 in the first half second. The two distances are 15 × 0.5 = 7.5 and 10 × 0.5 = 5 cm, totaling 12.5 cm. Brake late for 20 × 0.5 = 10 and 15 × 0.5 = 7.5 cm, totaling 17.5 cm.

The endpoints match. What if you split the drop?

</details>

<details><summary>Work back from the distance</summary>

Call the middle speed $u$. The first average is $(20+u)/2$. Multiply by half a second for $(20+u)/4$ cm. Similarly the second distance is $(u+10)/4$ cm. Together they give $(30+2u)/4=(15+u)/2$ cm.

For 16 cm multiply by 2 and subtract 15. Then $u=32-15=17$. Check the halves, 9.25 and 6.75 cm, totaling 16. For 18 cm we need $36-15=21$, which requires speeding up. For any target in centimeters, double it and subtract 15. Accept exactly the results from 10 through 20.

</details>

Back to the ball. One photo is still face down. For the half-second mark, write down the height predicted by the straight segments, then by constant acceleration. Would you pick whichever is closer to the reading?

<details><summary>Turn over the half-second photo</summary>

At half a second the formula gives $20×0.5-5×0.5^2=10-1.25=8.75$ meters. The straight line rises from 0 to 15 meters in a second. Halfway it gives $0+15×0.5=7.5$ meters. The models agree at whole seconds but disagree here.

Turn over the photo. Suppose the timing is exact and the reading is 8.1 meters, with a height error of at most 0.1 meter. That leaves 8.0 to 8.2 meters. Even the closer prediction, 7.5, lies outside. Both fail this test. Would you first recheck the time stamp, the scale or the starting point both models used?

A timing check comes in. For this photo alone, the 0.50 second mark could be off by up to 0.04 seconds either way. Keep the same height tolerance. Which model can you still rule out? Draw the interval. For each model, try to find a possible time for the shot.

</details>

<details><summary>Try the timing check</summary>

Try the ends of the interval, 0.46 to 0.54 seconds. Under constant acceleration, at 0.46 seconds the height is $20×0.46-5×0.46^2=9.2-1.058=8.142$ meters. On the straight line, at 0.54 seconds it is $15×0.54=8.1$ meters. Both lie between 8.0 and 8.2 meters.

The camera took one photo. We found a possible time for each explanation. We still don’t know the actual time. What if we could narrow the timing error to 0.02 seconds?

Now the earliest time is 0.48 seconds and the latest is 0.52. Both graphs rise throughout this interval. The line has positive slope and the other model gives positive vertical velocity throughout. The line reaches at most $15×0.52=7.8$ meters. The curve starts at $20×0.48-5×0.48^2=9.6-1.152=8.448$ meters, already too high. Both fail again. That verdict depends on getting evidence for the tighter timing bound.

</details>

The real flight still needs checking. For now, take the constant acceleration model on its own terms. One second either side of second 2 the height drops by 5 meters. Two seconds away it drops by $5\times2^2=20$. Try $20-5(t-2)^2$ for the whole flight. Expand to $20-5(t^2-4t+4)$. Distribute and the two twenties cancel, leaving $20t-5t^2$. Use only $0\le t\le4$. When does this model put the ball at 10 meters?

> Recall the hidden premises in Chapter 9. Does the ball descend at a steady speed? Check the last two seconds.

## Historical context

Apollonius studied plane sections of cones in his *Conics*. One section gives a parabola. Both axes here can measure length. On our height graph the horizontal axis measures time.

In ninth-century Baghdad, al-Khwarizmi described in words a problem we write as $x^2+10x=39$. Sketch a square of side $x$. Add a strip of width 2.5 and length $x$ along each edge. What is missing at the corners?

```mermaid
timeline
    title A Short History of Quadratic Equations and Parabolas
    3rd century BCE : Apollonius studies conic sections
    9th century CE : al-Khwarizmi discusses quadratic equations systematically
    1638 : Galileo publishes Two New Sciences
```

The 1638 publication of Galileo’s *Two New Sciences* is an established fact. Day Three compares distances and times for a ball rolling down an incline from rest. Day Four combines uniform horizontal motion with constant downward acceleration to derive a half-parabola for an ideal horizontal launch.

Give our ball a constant horizontal speed of 5 m/s. Substitute $t=x/5$ to get height $20(x/5)-5(x/5)^2=4x-x^2/5$ after $x$ meters across. Toss it straight up and its path is a line, while its height graph stays curved.

## Core concepts

To time the photograph, work backward from height. First try working backward from area.

### Quadratic Radicals Answer for Unknown Side Lengths

A square has area 2. Our [earlier proof](06-pythagorean-theorem.md) ruled out an exact fraction for its side. Write $\sqrt2$. Its negative squares to 2 too, but cannot be a length.

For $a\ge0$, the radical $\sqrt a$ means the nonnegative real number whose square is $a$. Thus $\sqrt9=3$ and $\sqrt0=0$. Try $\sqrt{(-3)^2}=3$. In general $\sqrt{x^2}=|x|$, the distance from zero.

A perfect square hides inside 12. Square $2\sqrt3$ to get $4\times3=12$. The number is positive, so it equals $\sqrt{12}$. Likewise $\sqrt8=2\sqrt2$. Multiplying two nonnegative square roots and squaring gives the product under the roots. For division the divisor must also be nonzero.

Extract perfect squares first. Two copies plus one give $\sqrt8+\sqrt2=3\sqrt2$. But $\sqrt2+\sqrt3$ has unlike terms. Squaring gives $5+2\sqrt6$, so their sum cannot be $\sqrt5$.

To rationalize the denominator of $\frac1{\sqrt2}$, multiply top and bottom by $\sqrt2$. This gives the same number, $\frac{\sqrt2}{2}$.

### Every Quadratic Equation Has the Same Skeleton

For the photograph set $20-5(t-2)^2=10$. Subtract 20 and divide by $-5$ to get $(t-2)^2=2$. So $t-2$ can be $\sqrt2$ or $-\sqrt2$. Add 2. Both $t=2\pm\sqrt2$, about 0.59 and 3.41 seconds, fall within the flight. Which shot would a plus sign alone miss?

Alternatively subtract 10 from both sides of $20t-5t^2=10$ and divide by $-5$. This gives $t^2-4t+2=0$. One unknown, highest power two. Such quadratic equations have the form $ax^2+bx+c=0$. Each solution is a root.

Use real coefficients with $a\ne0$. Set $a=0$ and $bx+c=0$ is linear only if $b\ne0$. If both vanish, compare $c=0$ with $c=1$. Every number works in the first case and none in the second.

The skeleton is in place. How do you solve it? Start with the plainest step.

Take $2x^2+12x-14=0$. Divide both sides by 2 and add 7 to get $x^2+6x=7$. For the drawing, take $x>0$. Split $6x$ into two strips $3x$. Place one above the square of side $x$ and one to its right.

> **Stop and Think** Do the three pieces make a larger square? Draw the gap and label its length and width. If you fill the gap, what should happen to the other side of the equation?

Both strips are 3 units wide. The top right corner is a square of side 3. Filling it adds 3 × 3 = 9 units of area and gives the large square side $x+3$. Expand to check. $(x+3)^2=x^2+3x+3x+9=x^2+6x+9$. We added 9 on the left, so add 9 on the right too.

Now $(x+3)^2=7+9=16$. Taking square roots gives $x+3=4$ or $-4$. Subtract 3 to get 1 or $-7$. Only 1 fits a length, though both solve the equation.

For al-Khwarizmi’s drawing, four corners add $4\times2.5^2=25$. Thus $(x+5)^2=39+25=64$. The side is 8, giving $x=3$. As a modern equation it also admits $-8-5=-13$.

**What did you just discover?** First make the leading coefficient 1. Halve the linear coefficient and square the result to find the missing term. This is called completing the square. In an equation, add the same amount on both sides to keep the solutions. Within one expression, add and subtract that amount to keep the value.

Why does this work for any $b$? Expand $(x+k)^2=x^2+2kx+k^2$. To get $bx$ in the middle, set $2k=b$. Substitute $k=b/2$ and subtract the extra $k^2$.

What you just found, written in math, is:

$$x^2+bx=\left(x+\frac{b}{2}\right)^2-\frac{b^2}{4}$$

If you forget how to complete the square, walk back through "which number makes a perfect square" and rebuild it.

Erase the numbers. Divide $ax^2+bx+c=0$ by $a$ and subtract $c/a$, leaving $x^2+(b/a)x=-c/a$.

Add the square of $b/(2a)$ to both sides. The left becomes $(x+b/(2a))^2$. On the right, write $-c/a$ as $-4ac/(4a^2)$. Adding $b^2/(4a^2)$ gives $(b^2-4ac)/(4a^2)$.

Multiply by $4a^2$ and bring $2a$ inside the square on the left. This gives $(2ax+b)^2=b^2-4ac$, even for negative $a$. A real root requires a nonnegative right side. Then $2ax+b=\pm\sqrt{b^2-4ac}$. Subtract $b$ and divide by $2a$.

What you just found, written in math, is:

$$x=\frac{-b\pm\sqrt{b^2-4ac}}{2a}$$

Check $a=2,b=12,c=-14$. Under the radical $144+112=256$, giving $x=(-12\pm16)/4$, again 1 and $-7$.

If you forget the quadratic formula, walk back through completing the square and rebuild it.

Change the 16 in $(x+3)^2=16$ to zero, then to $-1$. How many distinct real roots remain? First only $-3$, then none.

The expression $b^2-4ac$ under the radical decides where the formula goes next. Give it a name: the discriminant, written $\Delta$.

What you just found, written in math, is:

$$\Delta=b^2-4ac$$

When $\Delta$ is greater than 0, the radical is positive, and the equation has two distinct real roots. When $\Delta$ equals 0, the radical vanishes, and there is one root. When $\Delta$ is less than 0, a negative number has no square root in the reals, and there are no real roots. If you forget how to use the discriminant, walk back through the radical in the quadratic formula and rebuild it.

There is one more fast path: factoring. $x^2-5x+6$ splits into $(x-2)(x-3)$ because $(-2)(-3)=6$ and $-2-3=-5$. A product is zero exactly when at least one factor is zero, so $x=2$ or $x=3$. Problems that do not factor cleanly often give in to completing the square. The roots from both methods must match. If they do not, something went wrong in a step.

### A Quadratic Function Draws the Parabola from the Equation

Take $x^2-4x+3=0$ and replace zero by $y$. Each $x$ gives one $y$. The set of all these points is a parabola. In general a quadratic function has the form $y=ax^2+bx+c$, with $a\ne0$.

> **Stop and Think** Sketch $y=x^2$ and $y=-x^2$ on the same grid. Find a point the graphs share. Can they share a second point? How can you check your drawing?

At $x=-2,-1,0,1,2$, one gives 4, 1, 0, 1, 4. The other gives $-4,-1,0,-1,-4$. Negating the heights reflects the graph across the horizontal axis. A shared point needs $x^2=-x^2$. Add $x^2$ to both sides. That gives $2x^2=0$, so only $x=0$ works.

**What did you just discover?** A minus sign reversed the opening. Adding the same constant shifts both graphs vertically. What difference does $bx$ make?

**One more step.** Add and subtract 4 in $x^2-4x+3$ to get $(x-2)^2-1$. At 2 the minimum is $-1$. One step either way gives zero. At any equal distances from 2, opposite numbers have equal squares. The axis is $x=2$.

Factor $a$ out of the first two terms to get $a(x^2+\frac{b}{a}x)+c$. Inside the bracket add and subtract the square of half the linear coefficient. The subtraction contributes $-ab^2/(4a^2)=-b^2/(4a)$.

This gives $a(x+\frac{b}{2a})^2+c-\frac{b^2}{4a}$. Set the bracket to zero and solve for $x=-\frac{b}{2a}$. Substitution leaves the height of the vertex. A negative $a$ subtracts more as you move away, so the vertex is then highest.

What you just found, written in math, is:

$$\text{Axis of symmetry } x=-\frac{b}{2a},\qquad \text{vertex } \left(-\frac{b}{2a},\ c-\frac{b^2}{4a}\right)$$

If you forget the axis of symmetry and the vertex, walk back through the perfect square you got from completing the square and rebuild them.

When $a$ is greater than 0, the vertex is the lowest point. When $a$ is less than 0, the vertex is the highest point. Over the real line the extreme value is the $y$-coordinate of the vertex, $c-\frac{b^2}{4a}$. The constant term $c$ has a different job: it sets where the graph crosses the $y$-axis. When $x$ is 0, $y$ equals $c$.

![Parabola through (0,3), (1,0), (2,−1), (3,0), (4,3), symmetric about x = 2](../../images/quadratic-parabola.svg)

The roots of $x^2-4x+3=0$ are 1 and 3. Raise the curve one unit. Where will the two intercepts meet?

The intercepts meet at $(2,0)$. Lift the graph further and neither remains. On the horizontal axis $y=0$, so the $x$-coordinates of the intersections are precisely the real roots. Positive, zero and negative discriminants give two, one and no intersections.

Rebuilding that link from the meaning of zero height is reasoning from [first principles](../mental_models.md#first-principles-first-principles).

## Common misconceptions

**Misconception one: "A negative discriminant means the problem is wrong."**

Can the ball reach 21 meters? In $20-5(t-2)^2=21$ subtract 20 and divide by $-5$ to get $(t-2)^2=-1/5$. No real square is negative. Expand and rearrange the original equation to get $-5t^2+20t-21=0$. The discriminant $20^2-4×(-5)×(-21)=400-420=-20$ agrees. The ball never gets there.

**Misconception two: "Completing the square is a pointless rearrangement."**

Can you spot the minimum of $x^2-4x+3$? In $(x-2)^2-1$ the square cannot go below zero. One rewrite reveals both the minimum and where to look for roots.

**Misconception three: "The direction a parabola opens is set by the constant term."**

Try $y=x^2+3$ and $y=-x^2+3$. Both pass through $(0,3)$, yet one opens upward and one downward. Check the sign of $a$.

**Misconception four: The sign of the axis of symmetry gets flipped.**

For $y=x^2-4x+3$ try the wrong sign, $x=b/(2a)=-2$. Equally distant inputs $-3$ and $-1$ give 24 and 8. Completing the square puts the axis at $x=-b/(2a)=2$. The vertex height is $-1$. The constant 3 is the vertical intercept.

## Examples

Choose a quick method for each problem. Check it a second way.

**Example 1. Fencing along a long wall.** Fence three sides with 20 meters. A width of 3 meters leaves $20-2\times3=14$ along the wall. Width $x$ gives area $S=x(20-2x)=-2x^2+20x$. Positive lengths require $0<x<10$.

The graph opens down about $x=-20/(2\times(-2))=5$. Check by factoring out $-2$ and adding and subtracting 25 in $x^2-10x$. Now $S=50-2(x-5)^2$. Width 5 maximizes area at 50 square meters. Cap width at 3. The closest allowed width to 5 is 3, giving $3\times14=42$ square meters.

**Example 2. Check a solution.** Suppose an AI solves $2x^2-4x-1=0$. It gives $1\pm\sqrt6/2$ and reports 2.45 and $-0.45$ to two decimal places. Which steps would you accept? Check another way and keep your work.

<details><summary>Check the exact roots, rounding and substitution</summary>

Here $a=2,b=-4,c=-1$ and the discriminant is $16+8=24$. Since $\sqrt{24}=2\sqrt6$, the formula gives $x=(4\pm\sqrt{24})/4=1\pm\sqrt6/2$. Check by rewriting $2x^2-4x$ as $2[(x-1)^2-1]$. Subtract 1 to get $2(x-1)^2-3$. Both exact roots give $2\times(6/4)-3=0$.

Both reported decimals give $2\times1.45^2-3=1.205$. Could rounding explain that? We know $(\sqrt6/2)^2=6/4=1.5$. Start at 1.2 and add a decimal place. Since $1.22^2=1.4884$ and $1.23^2=1.5129$, try numbers between 1.22 and 1.23. Repeat to get $1.2247^2<1.5<1.2248^2$.

The roots lie between 2.2247 and 2.2248, and between $-0.2248$ and $-0.2247$. They round to 2.22 and $-0.22$. Each gives $2\times1.22^2-3=-0.0232$. Substitution of a rounded root need not give exactly zero. The bounds check the rounding.

</details>

**Example 3. Count the roots.** In $x^2-2x+5=0$, the discriminant $4-20=-16$ rules out real roots. Check by rewriting the left as $(x-1)^2+4$. Even its minimum is 4. Conversely two horizontal intercepts imply a positive discriminant.

## Author's note

I like to draw a curve on a card and ask a friend to recover the equation on the back. What scale? Which vertex? One other point? Those questions tell me what I left out. Try labeling your own card with the fewest clues that still work.

## Practical takeaways

Draw an arch 8 meters across with level feet and a central rise of 2 meters. Try a circular arc and a downward parabola with vertical axis. Pick one more place to measure. Write both predictions and a reading that would change your mind.

<details><summary>Check the two arch designs</summary>

Use meters. Put the origin midway between the feet. Vertex $(0,2)$ gives $y=2+ax^2$. The right foot gives $0=2+16a$, so $a=-1/8$. At $x=3$ the predicted height is $2-9/8=0.875$.

From [chords and rise](07-circles.md), $4^2+(r-2)^2=r^2$. Expand and cancel $r^2$ to get $20=4r$. Radius 5 puts the center 3 below the origin. At the same spot the vertical distance above the center is $\sqrt{25-9}=4$. Height is $4-3=1$.

Suppose you read 0.90 meters with error at most 0.03. The interval 0.87 to 0.93 excludes the circle if other dimensions and position are exact. Other curves could still fit. What if you measured the top again?

</details>

Choose a ruler. Measure 3 meters from the middle again. Suppose one design is correct. Can you always tell which if the error is at most 0.06 meters? What about 0.07? Give a reading that would leave you stuck.

<details><summary>Compare possible readings</summary>

At 0.06 the parabola reads at most 0.935 meters, the circle at least 0.94. At 0.07 a reading of 0.94 fits both, missing by 0.065 and 0.06. Once the error can reach half the gap of 0.125 meters, the midpoint fits both.

</details>

- For a fountain, shot or arch, label the axes. Predict the peak and test another point.
- To maximize area or minimize material, check the model, vertex, allowed inputs and included endpoints.
- Rising then falling sales or temperatures do not identify one model. Compare [compounding](../mental_models.md#compounding-compounding-and-accumulation) with a positive start and fixed factor above one.
- Try factors, completing the square or the formula. Check root count with the discriminant.
- Extract perfect squares before combining like radicals.

## Summary and next steps

To photograph the ball 10 m above the ground, set its height equal to 10 and solve for the times. Radicals keep the answers exact. Two intersections with the height line remind you to catch both ascent and descent.

Completing the square gives the vertex. One more point differing in both coordinates then fixes a vertical-axis parabola, as for the arch.

In [Functions and Modeling](11-functions-modeling.md), what evidence will help you choose a model in a new setting?

## Cross-path connections

Do rising then falling new cases in [Networks](../nature/06-networks-and-contagion.md) establish a parabola? [Record the prediction](../life/04-learning-from-experience.md) and plan an extra measurement as in [prototype testing](../craft/05-making-and-engineering.md).

Compare the square of the day number with the repeated multiplication in [Motivation, Goals, and Habits](../life/02-motivation-goals-and-habits.md). From day two to day four the square quadruples. Would a fixed daily percentage always give that same ratio when the day number doubles?

In [Learning and Mastery](../craft/03-learning-and-mastery.md), reading a recipe and cooking the dish require different evidence. How would you check that you can complete the square without a worked example? Write a fresh problem. Cover the solution and try tomorrow.

## Reinvent It Yourself

Close the book. Do not look ahead. Use your own words to finish the tasks below. This is not scored. It only checks whether you can rebuild on your own.

1. In one sentence, say what the axis of symmetry of a parabola corresponds to in the equation and in the function.
2. Without looking at the formula, solve $x^2-6x+5=0$ by completing the square. Write every step.
3. What is wrong with "$\Delta<0$ means the equation has no solution"? Rewrite it as an accurate statement.
4. Sketch $y=-2x^2+4x+1$. Mark the opening direction, the axis of symmetry, and the vertex coordinates.
5. Give an example from daily life that rises then falls, and state and test the assumptions needed to use the vertex formula for its peak.

**Try a new case** With no wall, all four sides of a rectangle use a total of 20 m of fencing. Its width must be a whole number from 1 to 4 m. Which dimensions enclose the most area? If someone claims 25 square meters, how many distinct real widths solve that area equation, and is that width allowed? Write the areas for widths 1 to 4 and your decision, then mark how sure you are.

<details>
<summary>Reference points</summary>

1. The axis of symmetry $x=-\frac{b}{2a}$ is where the graph turns back, and passes through the midpoint of the two intercepts when there are two distinct real roots.
2. Subtract 5 to get $x^2-6x=-5$. Half of $-6$ is $-3$, whose square is 9. Add 9 to both sides to get $x^2-6x+9=4$, or $(x-3)^2=4$. Thus $x-3=\pm2$. Add 3 to get $x=1$ or $5$.
3. $\Delta<0$ means no roots in the real numbers. The equation itself is fine. It corresponds to the graph not meeting the $x$-axis.
4. Factor to get $y=-2(x^2-2x)+1$. Write the bracket as $(x-1)^2-1$ and collect constants to get $y=-2(x-1)^2+3$. The curve opens downward about $x=1$, with vertex $(1,3)$ and matching points $(0,1)$ and $(2,1)$.
5. With constant gravity and negligible drag, a drop sprayed upward has height $h(t)=at^2+bt+c$ with $a<0$. If the drop reaches the vertex, $t=-\frac{b}{2a}$ gives the time of the peak. Substitute that time into $h$ to find the maximum height. Compare photographs equally spaced around that time. Unequal heights beyond measurement error call for checking the model and timing.

**Check and retry** Length plus width is 10 m. The areas are 9, 16, 21 and 24 square meters. Choose 4 by 6. If you chose 5 by 5, revisit the allowed inputs. Raise the width limit to 5 and the square wins with 25.

For area 25 we need x(10−x)=25. Move all terms to one side to get x²−10x+25=0, or (x−5)²=0. The only real root, 5, exceeds the original limit.

</details>

**Try again** A rectangle has perimeter twenty meters. Its east-west width must be three or seven meters. Which gives more area?

<details><summary>Check the second attempt</summary>

Length plus width is ten. Pair three with seven or seven with three. Both give 21 square meters. Two allowed choices can tie for best.

</details>

---

**Thinking moves you practiced in this chapter**: guess first, then check + pull out hidden assumptions

The ball falls 5 meters in one second and 15 in the next. Those readings rule out a steady descent. Which time would you check next to choose a new model? Now [choose one frame](../learning_path.md#one-frame) from an animation.

---

Mark your progress on the [learning path page](../learning_path.md) when you are ready. If something does not hold, follow the prerequisite chain back to patch it, then come back.
