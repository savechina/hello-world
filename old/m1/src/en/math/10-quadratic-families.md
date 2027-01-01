---
title: "Quadratics: Three Faces of Squared Relationships"
path: math
lang: en
difficulty: intermediate
order: 10
prerequisites:
  - "09-logic-argumentation.md"
estimated_read_minutes: 17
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
  - "Stewart, Precalculus: Mathematics for Calculus (2015)"
  - "Strogatz, Infinite Powers (2019)"
---

# Quadratics: Three Faces of Squared Relationships

## Who this is for

You have seen the arc a basketball makes on its way to the hoop, the rise and fall of a fountain's water, and the still arch of a stone bridge. All three trace the same curve. This chapter starts from that curve and breaks it into three tools: quadratic radicals, quadratic equations in one variable, and quadratic functions. If you can work with powers, take square roots, and solve a linear equation, you can follow everything here.

## What you will learn

By the end of this chapter, you will be able to reduce quadratic radicals, derive the quadratic formula by completing the square, and read a parabola's opening and vertex from its equation.

- Re-derive what $\sqrt{a}$ means, and reduce quadratic radicals to simplest form for addition, subtraction, multiplication, and division.
- Derive the quadratic formula by completing the square, and use the discriminant to tell in advance how many real roots an equation has.
- Draw a parabola, read the direction it opens from the sign of $a$, and find the axis of symmetry, the vertex, and the extreme value.
- See that the points where a function's graph crosses the $x$-axis are the roots of the matching equation.

## Prerequisites

Prior chapter: [09-logic-argumentation.md](09-logic-argumentation.md).
This is chapter 10 in the path, difficulty intermediate, estimated reading time 17 minutes.
You used powers to find the area of a square in middle school, took square roots to find a side length, and used the Pythagorean theorem to work out a hypotenuse in [06-pythagorean-theorem.md](06-pythagorean-theorem.md). The $\sqrt{2}$ and $\sqrt{3}$ that showed up then are quadratic radicals. This chapter puts all those tools into one problem and lets them explain each other.

## Opening

Model a ball launched from ground level. Ignore air resistance and use a gravitational acceleration of 10 meters per second squared. At seconds 0, 1, 2, 3 and 4 the heights are 0, 15, 20, 15 and 0 meters.

> **Stop and Think**: Plot the five points. Which pairs have equal height? Are the changes equal? Do the points alone fix every intermediate height?

Seconds 0 and 4 match, as do 1 and 3. Successive height changes are 15, 5, −5 and −15 meters. Subtract again and each difference is −10 meters.

**What did you just discover?** The points suggest symmetry and quadratic change. Many curves pass through five points. The constant acceleration model here gives a parabola.

One second either side of the peak, the ball is 5 meters lower. Two seconds away it is 20 meters lower, or 5 × 2². In this model the height at time $t$ is $20-5(t-2)^2$ meters. To find when the height is 10 meters, look for one time on the way up and one on the way down.

> Recall: In Chapter 09, when you took arguments apart, you kept looking for hidden premises. In this chapter, a guess like "the fall is at a steady speed" has to be put on the table the same way, then tested with equations to see if it holds.

## Historical context

Ancient Greek mathematicians studied the curves cut from a cone by a flat plane, and the parabola was one of them. Apollonius's *Conics* dates to around 200 BCE, and its date and authorship are established facts in the history of mathematics.

Around 820 CE, the Arab mathematician al-Khwarizmi discussed quadratic equations systematically in *Al-Jabr*, and the method of completing the square was already in full form in that book. Stewart's *Precalculus* reviews this thread when it covers quadratic functions, and calls completing the square the bridge to the quadratic formula.

```mermaid
timeline
    title A Short History of Quadratic Equations and Parabolas
    c. 200 BCE : Apollonius studies conic sections
    c. 820 CE : al-Khwarizmi discusses quadratic equations systematically
    17th century : Galileo studies projectile trajectories
```

In the early 1600s, Galileo used inclined-plane experiments to study projectile motion and showed that the path of a thrown object is a parabola. This experimental record is cited again and again in the history of physics and is an established fact.

The geometric properties of the curve were settled in ancient Greece. Turning it into a general tool for solving equations and finding extreme values had to wait until algebraic notation matured. Strogatz's *Infinite Powers* reviews this shift from geometric curve to algebraic tool, and the sources are clear.

## Core concepts

The three faces each have their own job: radicals write the solution out, equations set the problem up, and functions draw the answer. Below they are taken apart one by one in the order they appear, with a guess before each step.

### Quadratic Radicals Answer for Unknown Side Lengths

A quadratic radical names the side length whose square gives a number that no integer or fraction reaches, such as $\sqrt{2}$. Radicals grow from "asking the question backwards." A square has area 2. What is its side length? No integer squared reaches 2, and no fraction does either. You can only write $\sqrt{2}$ and let that symbol stand for the number that, multiplied by itself, gives 2. Every $\sqrt{a}$ (with $a$ at least 0) comes from this. You already met $\sqrt{2}$ and $\sqrt{3}$ when you used the Pythagorean theorem to find a hypotenuse in [06-pythagorean-theorem.md](06-pythagorean-theorem.md).

Try breaking radicals apart: inside $\sqrt{12}$ hides the perfect square 4. Split it as $\sqrt{4\times3}$, take the 2 out, and you get $2\sqrt{3}$. In the same way, $\sqrt{8}=2\sqrt{2}$. When a radical sits in a denominator, rationalize it: for $\frac{1}{\sqrt{2}}$, multiply top and bottom by $\sqrt{2}$ to get $\frac{\sqrt{2}}{2}$. A radical reduced as far as it will go is called simplest form. $\sqrt{2}$ and $\sqrt{3}$ cannot be merged into one radical, because the numbers they square to are different.

### Every Quadratic Equation Has the Same Skeleton

A quadratic equation in one variable always shares the same skeleton: highest power 2 and $a$ not zero. Back to the parabola. Ask "at what time is the ball at 10 meters," write down the height-over-time expression, move terms around, and you get an equation with one unknown and highest power 2. This kind of equation is called a quadratic equation in one variable. Cleaned up, they all have the same skeleton: $ax^2+bx+c=0$, where $a$ is not zero, because once $a$ is zero the squared term vanishes and the problem drops back to a linear equation.

The skeleton is in place. How do you solve it? Start with the plainest step.

> **Stop and Think**: $x^2+6x$ wants to become a perfect square. Which number is missing in the middle? Put it in your head first, before reading on.
> Answer from intuition before reading on.

You probably expanded $(x+3)^2$ in your head, got $x^2+6x+9$, and saw that the missing number is 9. But adding 9 out of nowhere changes the value of the expression, so you have to add 9 on the other side too to keep the balance.

**What did you just discover?** Take the coefficient of the linear term, divide by 2, and square it. That is the number you need to complete the square. What you add, you also subtract. This add-and-subtract move is called completing the square.

What you just found, written in math, is:

$$x^2+bx=\left(x+\frac{b}{2}\right)^2-\frac{b^2}{4}$$

If you forget how to complete the square, walk back through "which number makes a perfect square" and rebuild it.

Completing the square is the bridge to the quadratic formula. Divide both sides of $ax^2+bx+c=0$ by $a$, move terms, complete the square, and take the square root all the way through. The solution you get holds for any coefficients. This is the quadratic formula that has been copied out countless times.

What you just found, written in math, is:

$$x=\frac{-b\pm\sqrt{b^2-4ac}}{2a}$$

If you forget the quadratic formula, walk back through completing the square and rebuild it.

The expression $b^2-4ac$ under the radical decides where the formula goes next. Give it a name: the discriminant, written $\Delta$.

What you just found, written in math, is:

$$\Delta=b^2-4ac$$

When $\Delta$ is greater than 0, the radical is positive, and the equation has two distinct real roots. When $\Delta$ equals 0, the radical vanishes, and there is one root. When $\Delta$ is less than 0, a negative number has no square root in the reals, and there are no real roots. If you forget how to use the discriminant, walk back through the radical in the quadratic formula and rebuild it.

There is one more fast path: factoring. $x^2-5x+6$ splits into $(x-2)(x-3)$. Set either factor to zero and the product is zero, so $x=2$ or $x=3$. Problems that do not factor cleanly often give in to completing the square. The roots from both methods must match. If they do not, something went wrong in a step.

### A Quadratic Function Draws the Parabola from the Equation

A quadratic function turns the equation into a curve you can draw on the page. Replace the 0 on the right side of the equation with $y$, and the expression comes alive: $y=ax^2+bx+c$ (with $a$ not zero). Compute a $y$ for each $x$, join the points, and you get the arc from the opening. Its name is parabola. Once the direction is set, the position still needs pinning down. The axis of symmetry and the vertex can both be read straight from the coefficients.

> **Stop and Think**: $y=x^2$ and $y=-x^2$ differ by only a minus sign. Where will their graphs differ? Sketch both on paper first, before reading on.
> Answer from intuition before reading on.

You might finish the sketch and find the two curves have the same shape. One opens up, the other opens down. The minus sign acts like a mirror that flips the graph.

**What did you just discover?** What decides whether the parabola opens up or down is the sign of the quadratic coefficient $a$. The constant term $c$ has no say.

What you just found, written in math, is:

$$\text{Axis of symmetry } x=-\frac{b}{2a},\qquad \text{vertex } \left(-\frac{b}{2a},\ c-\frac{b^2}{4a}\right)$$

If you forget the axis of symmetry and the vertex, walk back through the perfect square you got from completing the square and rebuild them.

When $a$ is greater than 0, the vertex is the lowest point. When $a$ is less than 0, the vertex is the highest point. The extreme value is the $y$-coordinate of the vertex, $c-\frac{b^2}{4a}$. The constant term $c$ has a different job: it sets where the graph crosses the $y$-axis. When $x$ is 0, $y$ equals $c$.

![Parabola](../../images/quadratic-parabola.svg)

*A parabola opening upward, with the axis of symmetry, vertex, and two crossings of the $x$-axis marked.*

The three faces come together here: the $x$-coordinates of the points where the parabola crosses the $x$-axis are the roots of the equation $ax^2+bx+c=0$. When $\Delta$ is greater than 0, the graph crosses at two points. When it equals 0, the curve touches the $x$-axis once. When it is less than 0, the whole curve hangs above or below the axis and never touches it. Reading the equation and the radicals back from the curve, then drawing the equation's results back onto the curve, this back-and-forth rebuilding is [first principles](../mental_models.md#first-principles-first-principles): do not memorize conclusions. Go back to the problem itself and build the tools again.

## Common misconceptions

**Misconception one: "A negative discriminant means the problem is wrong."**

$\Delta$ less than 0 only says no real number satisfies the equation. The problem itself has nothing wrong with it. "No real roots" is the right answer. Treating "no solution" as a mistake in the problem makes you afraid to commit when you judge the number of roots, and you will also get questions like "how many times does the graph cross the $x$-axis" wrong. The accurate thing to say is: the equation is fine; its roots are not in the real numbers.

**Misconception two: "Completing the square is a pointless rearrangement."**

Completing the square is the hinge of the whole chapter. The quadratic formula is derived from it, and the vertex form is derived from it too. People who forget the formula rebuild it on the spot by completing the square. Someone who can complete the square takes $x^2-6x+5=0$ and turns it into $(x-3)^2=4$ right there, then takes the square root, instead of standing still and waiting for memory to rescue them. Treating completing the square as a waste of time blocks off the two most reliable paths at once.

**Misconception three: "The direction a parabola opens is set by the constant term."**

The opening looks only at the sign of $a$: $a$ positive opens up, $a$ negative opens down. No matter how big $c$ is, it cannot change the direction. The constant term decides where the graph crosses the $y$-axis. When $x$ is 0, $y=c$. It governs height, not direction. When you judge the opening, pull $a$ out and look at it. Do not spend attention on the constant term.

**Misconception four: The sign of the axis of symmetry gets flipped.**

Some people write the axis of symmetry as $x=\frac{b}{2a}$, and the sign error sends the whole curve to the wrong side. Others take the vertex's $y$-coordinate to be $c$, when $c$ is only the height where the graph crosses the $y$-axis. The check is plain: plug in $x=0$ and see whether you get $y=c$, then check whether the vertex's $x$-coordinate is $-\frac{b}{2a}$.

## Examples

The three problems below each land on a different face: the first finds an extreme value, the second solves an equation, the third judges the nature of the roots. After you finish, you will see they use the same set of coefficients.

**Example 1: Maximum fenced area.**
A 20-meter fence is set against a wall to form a rectangle. The side perpendicular to the wall has length $x$, and the side parallel to the wall is $20-2x$. The area is $S=x(20-2x)=-2x^2+20x$. Here $a=-2$, which is less than 0, so the parabola opens down. The axis of symmetry is $x=-\frac{20}{2\times(-2)}=5$, so the area is largest when $x=5$, with a maximum of 50 square meters. For extreme-value problems, first check whether the target expression is quadratic. If it is, go straight to the vertex. That is much faster than trying numbers one by one.

**Example 2: Solve the equation for the roots.**
Solve $2x^2-4x-1=0$. Here $a=2$, $b=-4$, $c=-1$. $\Delta=16+8=24$, which is greater than 0. Plug into the quadratic formula to get $x=\frac{4\pm\sqrt{24}}{4}=1\pm\frac{\sqrt{6}}{2}$. Both roots carry quadratic radicals. As decimals they are about 2.45 and -0.45. Plug each back into the original equation, and both sides balance.

**Example 3: Judging the nature of the roots.**
The equation $x^2-2x+5=0$ has discriminant $\Delta=4-20=-16$, which is less than 0, so it has no real roots, and its graph does not cross the $x$-axis. Reading the other way also works: if the problem says "the graph has two crossings with the $x$-axis," that tells you $\Delta$ is greater than 0. The two statements translate each other. Source: Stewart (2015), example types.

For a look at how squared relationships show up in long-term growth, see [../common-sense/07-life-systems.md](../common-sense/07-life-systems.md), where habit loops and compounding follow the same "small change, repeated" pattern.

For more on how the habit of guessing and checking connects to building reliable knowledge, see [../life/06-knowledge-types-and-gaps.md](../life/06-knowledge-types-and-gaps.md), where the gap between reading a recipe and cooking a dish mirrors the gap between memorizing a formula and deriving it.

## Author's note

The quadratics chapter is the one most easily memorized into a pile of formulas, yet every step comes from the same move: first guess a shape, then pin the guess down with an equation. Forgetting the quadratic formula is not the scary part. The scary part is forgetting that it grew from completing the square, so the formula drops to a spell you can only recite, and your hand panics as soon as the exam starts. The real ability to take away goes both ways: see an arc, and ask what equation is behind it; see an equation, and picture the arc it draws. People who can go both ways are the ones who have worked this chapter through.

## Practical takeaways

- When you see a fountain, a basketball, or a bridge arch, first guess the opening direction and the highest point, then check your guess against the sign of $a$ and the axis of symmetry.
- When you meet a "maximum area, minimum material" problem, first check whether the target expression is quadratic. If it is, go straight to the vertex.
- When you meet data that rises then falls, like sales, temperature, or a thrown height, first ask which curve it is and where the vertex sits. The exponential curve from the [compounding](../mental_models.md#compounding-compounding-and-accumulation) chapter only keeps rising. Mix the two curves up, and you will misread the trend.
- To solve an equation, try factoring first. If it will not factor, use the quadratic formula. Last, check the number of roots with $\Delta$.
- To simplify a quadratic radical, first look for a perfect-square factor. Split $\sqrt{12}$ into $2\sqrt{3}$ before adding or subtracting. Do not reach for the calculator first.

## Summary and next steps

The three faces of quadratics are one relationship seen three ways: a parabola raises the equation, the equation yields roots through radicals, and the function graph shows those roots back as crossings. Completing the square is the hinge of the chapter. It gives birth to both the quadratic formula and the vertex form. The discriminant answers the number of roots in advance. The opening direction and the axis of symmetry translate the equation's coefficients back into the graph's position.

The two tools you carry into the next chapter are these: you can read an equation from a curve, and you can draw a curve back from an equation.

The next chapter, [11-functions-modeling.md](11-functions-modeling.md), puts this particular curve back into a bigger frame. A function is not another name for a formula. It is a model that labels reality, and you will learn to write down what it is for before you reach for the formula.

## Reinvent It Yourself

Close the book. Do not look ahead. Use your own words to finish the tasks below. This is not scored. It only checks whether you can rebuild on your own.

1. In one sentence, say what the axis of symmetry of a parabola corresponds to in the equation and in the function.
2. Without looking at the formula, solve $x^2-6x+5=0$ by completing the square. Write every step.
3. What is wrong with "$\Delta<0$ means the equation has no solution"? Rewrite it as an accurate statement.
4. Sketch $y=-2x^2+4x+1$. Mark the opening direction, the axis of symmetry, and the vertex coordinates.
5. Give an example from daily life that rises then falls, and say why its highest point can be found with the vertex formula.

**Try a new case** A rectangular fence uses 20 m of fencing. Its width must be a whole number from 1 to 4 m. Which dimensions enclose the most area? Work alone and mark the step you feel least sure about.

How many distinct real widths solve the equation for 25 square meters? Which are allowed?

<details>
<summary>Reference points</summary>

1. The axis of symmetry $x=-\frac{b}{2a}$ is where the graph turns back, and also the midpoint of the two roots of the equation.
2. Complete to $(x-3)^2=4$, take the square root to get $x-3=\pm2$, so $x=1$ or $x=5$.
3. $\Delta<0$ means no roots in the real numbers. The equation itself is fine. It corresponds to the graph not crossing the $x$-axis.
4. $a=-2$ opens down, axis of symmetry $x=1$, vertex $(1,3)$.
5. Example: the height of a fountain rises then falls with time. The highest point is the vertex of the parabola, found with $-\frac{b}{2a}$.

**Check and retry** Length plus width is 10 m. The areas are 9, 16, 21 and 24 square meters. Choose 4 by 6. If you chose 5 by 5, revisit the allowed inputs. Raise the width limit to 5 and the square wins with 25.

For area 25 we need x(10−x)=25. Move all terms to one side to get x²−10x+25=0, or (x−5)²=0. The only real root, 5, exceeds the original limit.

</details>

---

**Thinking moves you practiced in this chapter**: guess first, then check + pull out hidden assumptions

Starting from the guess "how does the height change," you kept guessing wrong and correcting, until you had the equation, the radical, and the vertex. Every step pulled out an unspoken assumption, like "the fall is at a steady speed."

---

Mark your progress on the [learning path page](../learning_path.md) when you are ready. If something does not hold, follow the prerequisite chain back to patch it, then come back.
