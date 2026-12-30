---
title: "The Pythagorean Theorem: Starting from the Diagonal"
path: math
lang: en
difficulty: intermediate
order: 6
prerequisites:
  - "05-similar-triangles.md"
estimated_read_minutes: 20
concepts:
  - pythagorean-distance
  - acute-angle-ratios
assessment_points:
  - use-pythagorean-theorem
models:
  - first-principles
values:
  - curiosity
  - prudence
self_check: true
misconceptions:
  - "The Pythagorean theorem works for all triangles"
  - "The hypotenuse can be any side"
  - "Sum of squares equals square of the sum"
sources:
  - "OSHA, Portable Ladder Safety QuickCard, non-self-supporting ladders. https://www.osha.gov/sites/default/files/publications/PORTABLE_LADDER_QC.pdf"
  - "NIST, Handbook 44, Appendix C, Units of Length. https://www.nist.gov/system/files/documents/2025/12/30/appc-26-HB44-20251222.pdf"
  - "Samsung, What size TV should I get? Measuring a screen. https://www.samsung.com/us/tvs/tv-buying-guide/what-size-tv-should-i-get/"
  - "OpenStax, Algebra and Trigonometry 2e §7.2. https://openstax.org/books/algebra-and-trigonometry-2e/pages/7-2-right-triangle-trigonometry"
  - "Euclid, Elements VI.8. https://mathcs.clarku.edu/~djoyce/elements/bookVI/propVI8.html"
  - "Euclid, Elements I.48. https://mathcs.clarku.edu/~djoyce/elements/bookI/propI48.html"
  - "Euclid, Elements I.47. https://mathcs.clarku.edu/~djoyce/elements/bookI/propI47.html"
  - "《商高、赵爽与刘徽关于勾股定理的证明》，赵爽注中四个朱实与中黄实。 https://sxx.hezeu.edu.cn/info/1177/4774.htm"
  - "周髀算经，卷上，商高答周公、勾股方圆图注、陈子答荣方。 https://www.shidianguji.com/book/HY6491/chapter/1kumhmh3vz56z"
  - "Christopher Cullen, Astronomy and Mathematics in Ancient China, Preface. https://assets.cambridge.org/97805210/35378/frontmatter/9780521035378_frontmatter.pdf"
  - "Zhou Bi Suan Jing (c. 1st century BCE, Zhao Shuang commentary 3rd century CE)"
  - "Stewart, Precalculus: Mathematics for Calculus (2015)"
  - "Google DeepMind (2025). Gemini with Deep Think at the IMO. https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/"
---

# The Pythagorean Theorem: Starting from the Diagonal

## Who This Is For

You can use shadows to find the height of a tower. Now all you have is a ruler. How could you check the angle at the corner of a tabletop? Start by measuring across it.

## What You Will Learn

By the end you can derive the Pythagorean theorem two ways and put it to work.

- Explain why the squares on the two legs add up to the square on the hypotenuse.
- Use a reconstruction of Zhao Shuang’s diagram to turn a counted pattern into a proved theorem.
- Given only the side lengths, use the converse to test for a right angle. Make a triple of whole numbers that passes.
- Calculate a shortest path, ladder height, or two-point distance, and mark $\sqrt2$ and $\sqrt3$ on the number line.
- Use the acute-angle ratios sin, cos, and tan, including the special values for 30°, 45°, and 60°.

## Prerequisites

Prior chapter: [Similarity: Measuring a Tower from Its Shadow](05-similar-triangles.md).
Chapter 6 of 14 is at the intermediate level. Estimated reading time: 20 minutes.
Recall rectangle areas and squares of numbers, such as $6^2=6×6$. To use similarity from the last chapter, mark equal angles first.

## Opening

A field at the village entrance measures eight steps by six. You need fourteen steps to reach the opposite corner along the edges. How many steps might you save by cutting straight across? Count equal steps.

> **Stop and Think** Draw an eight-by-six rectangle on a grid. Measure the diagonal and work out the saving. Can you give a friend a rule to find the diagonal using only the length and width? Try it on a four-by-three rectangle too.

<details><summary>What if all I can think of is adding the sides?</summary>

That gives the route along the edges. Try drawing a square on each of the three sides of the triangle. How many unit squares fit in each? Compare the three areas.

</details>

The diagonal measures about 10 grid units. Walking the edges takes 8 + 6 = 14, so the saving is about 14 − 10 = 4. Square the three lengths. You get 8 × 8 = 64, 6 × 6 = 36 and 10 × 10 = 100.

**What did you just discover?** The sum 64 + 36 = 100 suggests a pattern. A ruler gives only an estimate. The area argument below will explain why the diagonal is exactly 10.

> Recall how heights and shadows scaled together in the last chapter. If you stretch the field in one direction only, do the two fields still have the same shape?

A friend has a shortcut. You walked 14 steps along the edges and about 10 across, giving a ratio of 10/14, or 5/7. Add the two sides and take five sevenths of the sum. It works on the smaller field too. Five sevenths of 7 is 5. What sort of field would put the two rules to a better test? Mark both predictions on your drawing, then measure.

<details><summary>Compare after drawing a third field</summary>

Halving both sides also halves the diagonal. The smaller field tells us little because its shape is unchanged. Try a long, narrow field, 24 steps by 7. The edges take 31 steps. Five sevenths of 31 gives 155 divided by 7, fewer than 23 steps. But even the advance along the long side alone has to be 24 steps. The shortcut fails.

Try the areas instead. $24^2+7^2=576+49=625=25^2$. That rule predicts a 25-step diagonal. How do we know it will survive the next test?

</details>

## Historical Context

The *Zhou Bi Suan Jing* opens with a dialogue between Shang Gao and the Duke of Zhou. The appearance of 3, 4 and 5 in the text is an established fact. The names alone cannot tell us who discovered the relation. Christopher Cullen suggests a likely compilation in the first century BCE, under the Western Han.

Later, Chen Zi discusses a slant distance to the sun. What if the two legs have other lengths? The text says to square both, add and take the square root. That is a general procedure. The ancient assumptions about the sun are a separate issue.

Around the third century CE, Zhao Shuang’s commentary explains how to combine four triangles and a small central square. Our reconstruction of this diagram uses the hypotenuse, the side opposite the right angle, as the outer edge.

Euclid used congruent triangles to compare areas in the *Elements* I.47. Turn to I.48. He needed another proof to go from lengths back to a right angle.

```mermaid
timeline
    title A Brief History of the Pythagorean Theorem
    c. 300 BCE : Euclid, Elements, gives a proof
    c. 1st century BCE : Possible compilation of Zhou Bi Suan Jing : Its opening gives 3-4-5
    3rd century CE : Zhao Shuang's hypotenuse diagram commentary, area proof
```

Marking lengths 3, 4 and 5 on a rope gives you one case to try. A rule lets you change the numbers. A proof explains why the rule works.

## Core Concepts

### The Squares on the Legs Add Up to the Square on the Hypotenuse

Test the conjecture. The legs meet at a right angle. Make them 3 and 4 units long and leave the hypotenuse length blank. On grid paper, draw a square on each side. Add 3² and 4². Count one grid cell as one unit of area. Include parts of cells along the edges. How large is the square on the hypotenuse? Write down your guess.

> **Stop and Think**: Cut two 3-by-4 paper rectangles diagonally to make four triangles. Face the hypotenuses outward. Fit each short leg along the next long one, matching their outer ends. What gap do you see? Find the whole area without measuring a hypotenuse.

Each triangle is half a 3-by-4 rectangle, so its area is 6. On each long leg, 4 − 3 = 1 unit remains uncovered. Four such segments meet at right angles around a unit square.

**What did you just discover?** At each outer corner the two acute angles add to 180° − 90° = 90°. The four equal hypotenuses therefore enclose a square. Its area is 4 × 6 + 1 = 25, matching 3² + 4² = 9 + 16. Only now do we know the length is 5.

Use letters to write the pattern you found in these two sizes. It is still a conjecture. Will it hold for a right triangle of any shape?

$$a^2+b^2=c^2$$

Here $a$ and $b$ are legs and $c$ is the hypotenuse. Our opening field doubles both legs, so by similarity it doubles the diagonal to 10. Check $6^2+8^2=36+64=100=10^2$.

If you forget the pattern, draw the three squares. Walk back through the area comparison to rebuild the conjecture.

![The squares on the legs have areas 9 and 16. At right, four triangles of area 6 enclose a unit square.](../../images/pythagorean-squares.svg)

The question mark on the left and the labels 6 and 1 in the enlargement all represent areas.

Try any two positive leg lengths with $a\le b$. The outer corners still fit, and the gap has side $b-a$. Equal legs leave no gap. Try two unequal legs of your own first. Then check which term in the proof vanishes for equal legs.

### Zhao Shuang's String Diagram Proves the Area Rule by Rearrangement

Zhao Shuang's method turns the area rule into a picture that can be rearranged. Draw a large square with side $c$. Inside it, arrange four congruent right triangles. The legs are $a$ and $b$. The four triangles naturally leave a small square in the middle with side $b-a$.

Try it yourself. Calculate the same area two ways. First way, use the large square directly: area is $c^2$. Second way, break it up: four right triangles total $4\times\frac{ab}{2}$, plus the small square $(b-a)^2$. Expand and combine, and you are left with $a^2+b^2$.

Here is the cancellation. Four triangles give $2ab$. Multiply out $(b-a)(b-a)$ term by term to get $b^2-ab-ab+a^2$. The two negative terms cancel the $2ab$.

What you just discovered, written mathematically, is:

$$c^2 = 4\cdot\frac{ab}{2} + (b-a)^2 = a^2 + b^2$$

If you forget this proof, walk back through the string diagram and rearrange the four triangles.

Both calculations cover the same ground. Area does not lie, so the equation holds. This way of translating a side-length relationship into an area relationship is exactly the practice of [first principles](../mental_models.md#first-principles-first-principles): do not memorize the conclusion, go back to the figure itself and re-derive it.

<details><summary>Can similarity give another proof?</summary>

Drop a perpendicular from the right angle to the hypotenuse of a 3-4-5 triangle. Call the segment next to the leg of length 3 $x$. The small triangle on this side shares an acute angle with the whole one. Both have right angles. By similarity their hypotenuses, 3 and 5, correspond, as do $x$ and 3. So $x/3=3/5$. Multiply by 3 to get $x=9/5$. Call the other part $y$. Cover the proportion. Which acute angle does the other triangle share with the original? Which sides correspond? Write $y/4=4/5$ and multiply by 4 to get $y=16/5$. The parts add to $(9+16)/5=5$, as required.

Erase the numbers. The two segments $x,y$ satisfy $x/a=a/c$ and $y/b=b/c$. Multiply by $ac$ and $bc$ respectively to get $cx=a^2$ and $cy=b^2$. Add, factor out $c$ and use $x+y=c$. Thus $a^2+b^2=c(x+y)=c^2$. A friend objects. “You used 5. Didn’t you assume the answer?” Circle the step in this argument with letters that needs 5. If you cannot, explain why. We only needed the two pieces to make up the whole, $x+y=c$. We never needed a number for $c$.

</details>

### The Converse Theorem Identifies a Right Triangle from Its Sides

Erase the right-angle mark. You have only the lengths 3, 4 and 5. Draw a second triangle with legs 3 and 4 meeting at a right angle. By the theorem its third side is 5. All three lengths match, so the triangles are congruent. The first triangle has that same right angle.

Let $c$ be the longest side, opposite angle $C$. Suppose $a^2+b^2=c^2$. Construct a right triangle with legs $a,b$. Its hypotenuse has the same square as $c$. Both lengths are positive, so they match. Congruence proves the converse. Putting both directions together gives

$$a^2+b^2=c^2 \iff \angle C = 90^\circ$$

If you forget the converse, walk back through "which angle does the longest side face" and rebuild it.

Mark 30 and 40 cm along the two edges from the same corner. Exactly 50 cm between marks means a right angle. With real tools, specify a tolerance. Even a square corner cannot rule out uneven table legs.

<a id="ruler-call"></a>Set a rule for a paper pattern. The 30 and 40 cm marks are exact. Accept any gap from 49.8 to 50.2 cm, inclusive. Assume rounding is the only error, with halves rounded up. Would you accept “50 cm to the nearest cm”? How about “50.0 cm to the nearest tenth”? Try to fit two true lengths to the same reading.

<details><summary>Test two measurement slips</summary>

Both 49.6 and 50.1 round to 50. One fails and one passes. The first slip leaves the decision open. Measure more finely.

On the second slip, half a step of 0.1 is 0.05. All values from 49.95 up to but excluding 50.05 round to 50.0. Every one passes. Yet 50.01 has a larger square than 50, so even an accepted corner can differ from a right angle.

</details>

### Which triangles have integer side lengths?

Three positive integers satisfying this equation form a Pythagorean triple. The smallest is 3, 4, 5. The hypotenuse must be longer than either leg. For a hypotenuse of 2 or 3 the largest possible sums of the two smaller squares are 2 and 8, short of 4 and 9. For 4, two threes give 18, while replacing one drops the sum to at most 13.

Check 5, 12, 13 with $25+144=169$, and 8, 15, 17 with $64+225=289$. Double 3, 4, 5 and each square quadruples. That gives 6, 8, 10. Can you make another?

Integer legs can also give an irrational length. A unit square has diagonal $\sqrt2$ since $1^2+1^2=2$. Transfer it with a compass from zero to the right on the number line, to about 1.41. Legs 1 and $\sqrt2$ give $\sqrt{1+2}=\sqrt3$. Legs 1 and 2 give $\sqrt5$.

Why can none of these be written as a fraction? Suppose $\sqrt2=m/n$ in lowest terms. Square and multiply by $n^2$ to get $m^2=2n^2$. Odd squares are odd, so $m$ is even. Write $m=2k$. Then $4k^2=2n^2$, so $n^2=2k^2$. Both numbers would be even, contradicting lowest terms.

For 3 or 5, replace the parity test. The nonzero remainders on division by 3 are 1 and 2. Squaring gives remainder 1 for both. For 5, the remainders 1, 2, 3, 4 square to remainders 1, 4, 4, 1. In either case the square is divisible only if the number is too.

### A Fixed Acute Angle Fixes the Side Ratios of a Right Triangle

Stand at a corner of the field. Look along the longer edge, then turn toward the far corner. The edge across from that acute angle is the opposite leg. The leg touching it is adjacent. The opposite leg, adjacent leg and hypotenuse measure 6, 8 and 10 steps.

> **Stop and Think**: Fold an equilateral triangle of side 2 in half along an altitude. Look at the left half. What is its smallest angle? How does the opposite leg compare in length with the hypotenuse?

All three angles were 60°. The fold halves both the top angle and the base. Opposite the 30° angle is half the base, length 1. The hypotenuse is 2. The angle is one third of 90°, yet the ratio of these two lengths is one half. The remaining leg is $\sqrt{2^2-1^2}=\sqrt3$.

**What did you just discover?** Right triangles with a 30° angle are similar. Scaling preserves the ratio 1/2. Back on the field the three ratios are 6/10, 8/10 and 6/8. In that order we call them sine, cosine and tangent.

What you just discovered, written mathematically, is:

$$\sin\alpha=\frac{\text{opposite}}{\text{hypotenuse}}\qquad \cos\alpha=\frac{\text{adjacent}}{\text{hypotenuse}}\qquad \tan\alpha=\frac{\text{opposite}}{\text{adjacent}}$$

If you forget these three names, walk back to the right triangle and point out the opposite and adjacent sides again.

For 30° use $1,\sqrt3,2$ in the order opposite, adjacent, hypotenuse. Dividing gives $\sin30^\circ=1/2$, $\cos30^\circ=\sqrt3/2$ and $\tan30^\circ=1/\sqrt3$. Switch legs for 60° to get $\sin60^\circ=\sqrt3/2$, $\cos60^\circ=1/2$ and $\tan60^\circ=\sqrt3$.

For 45°, cut the unit square diagonally. The sides are $1,1,\sqrt2$, so $\tan45^\circ=1$ and $\sin45^\circ=\cos45^\circ=1/\sqrt2$. Multiply top and bottom by $\sqrt2$ to get $\sqrt2/2$.

These definitions cover acute angles in right triangles. Chapter 8 lets a ray turn past a right angle.

## Common Misconceptions

**Misconception 1: The Pythagorean theorem works for all triangles.**

Join strips of lengths 3 and 4 at one end. As you open them, the free ends move apart. The gap reaches 5 at a right angle and exceeds 5 beyond it. To classify a triangle compare against its longest side. For 3, 4, 6 we get $3^2+4^2<6^2$, so the largest angle is obtuse. Writing $3^2+6^2>4^2$ does not make the triangle acute.

Fix the 4-unit strip on a line from 0 to 4. Put the free end of the other strip above mark 1, at height $h$. Two right triangles give $h^2=3^2-1^2=8$ and a squared gap of $(4-1)^2+8=17$. Move to mark −1 at the same height. The squared gap becomes $(4+1)^2+8=33$.

In general use signed position $x$ and strip lengths $a,b$. The squared gap is $(b-x)^2+(a^2-x^2)$. Expand and cancel the two $x^2$ terms to get $a^2+b^2-2bx$. For an acute angle $x>0$, giving less than the sum of squares. For an obtuse angle $x<0$, giving more. We used right triangles formed by dropping a perpendicular.

**Misconception 2: The hypotenuse can be any side.**

In a right triangle write $a^2+b^2=c^2$ with $c$ opposite the right angle. That is the longest side. Try 3 for $c$ and 4 and 5 for the legs. The left side gives $16+25=41$ and the right gives 9, a gap of 32. Try $c=5$ instead. What do both sides give?

**Misconception 3: Sum of squares equals square of the sum.**

$a^2+b^2$ and $(a+b)^2$ are two different things. The sum of squares of 3 and 4 is 25. The square of the sum is 49. Between them lies the whole block $2ab=24$. Expand $(a+b)^2=a^2+2ab+b^2$ and you see it. The cross term does not vanish.

**Misconception 4: Given two sides, the third has only one answer.**

If a right triangle has two sides of lengths 3 and 5 without saying which is a leg and which is the hypotenuse, you must consider cases. When 5 is the hypotenuse, the third side is $\sqrt{5^2-3^2}=4$. When 5 is a leg, the third side is $\sqrt{3^2+5^2}=\sqrt{34}\approx5.83$. Missing either case loses half the answer. Without a right-angle condition, even a third side of 6 would work.

## Examples

**Example 1: TV size means the diagonal.**

Take a screen with an exact 55-inch diagonal. At 2.54 cm per inch, that is 139.7 cm. With a 16:9 screen the diagonal spans $\sqrt{16^2+9^2}=\sqrt{337}\approx18.36$ parts. Multiply about $139.7/18.36$ cm per part by 16 for the width, about 122 cm, and by 9 for the height, about 68.5 cm. Check the frame and stand separately.

**Example 2: Ladder against a wall.**

On paper, draw a vertical wall and level ground. Represent a ladder by a 5-meter segment. With a horizontal gap of 3 m, the height is $\sqrt{5^2-3^2}=4$ m. A 4 m gap gives $\sqrt{25-16}=3$ m. This is a geometry exercise only. Do not use these angles to set up a ladder.

**Example 3: Distance between two points.**

Go from $(1,5)$ to $(4,1)$. The changes are 3 and −4. The axes are perpendicular and use the same units. The squared distance is $3^2+(-4)^2=25$, giving distance 5. For $A(x_1,y_1)$ and $B(x_2,y_2)$ the changes are $x_2-x_1$ and $y_2-y_1$. Take the nonnegative square root.

$$d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}$$

If you forget the formula, redraw the right triangle. If both points lie on one horizontal line, the vertical difference vanishes and the formula gives the absolute horizontal difference.

**Example 4. Checking a machine’s proof.** In 2025 Google DeepMind reported that an advanced version of Gemini scored 35 points on that year’s International Mathematical Olympiad problems, reaching the gold-medal standard. This score cannot guarantee the next answer.

## A Word from the Author

<a id="two-proofs"></a>I cover the last line of a proof. Pin two strips of lengths 6 and 8 together at one end. The angle is unknown. I made up these two machine answers. Trace the 10 in each.

A says, “By the Pythagorean theorem the tips are 10 apart, since 6² + 8² = 100. By the converse, the angle is right.”

B says, “If the angle is right, the tips should be 10 apart, since 6² + 8² = 100. I also checked the plans. They specify an exact gap of 10. By the converse, the angle on the plans is right.”

Which answer proves its claim? Make a counterexample with the strips. Suppose the plans specified only the two sides and someone penciled in the 10 from A. Would your verdict change?

<details><summary>Trace the two tens</summary>

Close the strips to an acute angle. Both lengths stay the same but the tips come closer. A assumed the very right angle it set out to prove. Open the strips a little and A still reports 10.

B predicts the gap for a right angle and checks a separate dimension on the plans. That conclusion applies only to the plans. If the 10 came from A, I would cross it out, keep “If the angle is right, the gap should be 10” and seek an independent dimension.

</details>

## Practical Takeaways

- Make a corner gauge on a card. Pick a triple. Draw a starting point and two marks and predict their separation. Can a friend reproduce it from the card alone? Leave room for a measurement and a tolerance. How would you draw a corner that fails the test?
- For a shortcut, check whether you can cross the field. For a screen, distinguish width from diagonal. In a ladder sketch, mark the right angle at the base of the wall.
- Plot the distance between two points and transfer $\sqrt2$ or $\sqrt3$ to a number line with a compass.

## Summary & Next Steps

You tested a shortcut, proved an area identity and built a separate argument for its converse. The same theorem gives integer triples and irrational distances. Similarity explains why the three side ratios depend on the angle alone.

The vertices of a right triangle lie on a circle whose diameter is the hypotenuse. Does a diameter always subtend a right angle at a third point on the circle? See [Circles: Why Wheels Are Round](07-circles.md).

## Cross-Path Connections

Test each direction of the argument in [Arguments and Reasoning](../philosophy/02-arguments-and-reasoning.md). Use [Models and Uncertainty](../nature/07-models-and-uncertainty.md) to ask what a plan leaves out. In [Networks and Contagion](../nature/06-networks-and-contagion.md), do two people sharing a message prove one copied the other? In [Motivation, Goals and Habits](../life/02-motivation-goals-and-habits.md), what else could explain a missed practice?

Try a [falling tile](../nature/06-networks-and-contagion.md#how-gravity-turns-a-tile-once-its-center-of-mass-passes-the-pivot). It stands 10 cm tall and 2 cm thick. Its lower front corner stays put as the tile tips forward until it lies flat. Since 10² + 2² = 104, its diagonal is about 10.2 cm. Does that settle whether it can cross a clear gap of 10.1 cm? [Close the book](../life/01-self-knowledge-and-calibration.md#can-you-start-with-the-book-closed), draw the pivot and decide which length matters.

## Reinvent It Yourself

Close the book. First write answers in your own words, then open the reference points below to compare.

1. In one sentence, explain what the Pythagorean theorem says, and name which side is the hypotenuse.
2. The two legs are 9 and 12. How long is the hypotenuse? Write out the full calculation.
3. A carpenter needs to cut a right triangle. The two legs available are 8 dm and 15 dm. How long should the hypotenuse be?
4. A triangle has sides 3, 5, 7. Can you use the converse theorem to say it is a right triangle? Explain.
5. What is the ratio of the three sides of a 30° right triangle? Then write the values of $\sin60^\circ$ and $\tan45^\circ$.

**Try a new case** Two strips meet at a joint. They measure 5 and 12 cm, and their free ends are 14 cm apart. Treat all three lengths as exact. Is the joint square? Give your reasoning and mark how sure you are.

<details>
<summary>Reference points</summary>

1. In a right triangle, the sum of the squares of the two legs equals the square of the hypotenuse ($a^2+b^2=c^2$). The hypotenuse is the side opposite the right angle, also the longest.
2. Legs 9 and 12, hypotenuse $\sqrt{9^2+12^2}=\sqrt{81+144}=\sqrt{225}=15$.
3. $\sqrt{8^2+15^2}=\sqrt{64+225}=\sqrt{289}=17$ dm. 8-15-17 is a Pythagorean triple.
4. If the triangle were right, its longest side, 7, would be the hypotenuse. The other squares would have to add to 49. Instead $3^2+5^2=9+25=34$, ruling out a right angle. This uses the contrapositive of the original theorem.
5. The ratio of the three sides is $1:\sqrt3:2$ (opposite 30°, opposite 60°, hypotenuse). $\sin 60^\circ=\frac{\sqrt3}{2}$, $\tan 45^\circ=1$.

**Check and retry** A right angle requires 25 + 144 = 169. The measured square is 196. So this angle cannot be right. Change 14 to 13 cm and the square becomes 169. Now the converse of the Pythagorean theorem guarantees a right angle.

</details>

**Try again** Two straight paths of three and four meters start together and end five meters apart. Are they perpendicular? On a new walk one person takes two straight stretches with a turn between them. Both people travel the same distances as before and their endpoints are still five meters apart. Can straight lines from the start to the new endpoints meet at a right angle?

<details><summary>Check the second attempt</summary>

Nine plus sixteen equals twenty-five, the square of five. The converse of the Pythagorean theorem gives a right angle on the first walk.

The walker who turns now follows two sides of a triangle. Their sum exceeds the third side, so the direct distance is shorter than the distance walked. The other person still walks straight. The sum of the squares of the direct distances must drop below twenty-five. The endpoints are still five meters apart, so a right angle is impossible.

Draw a triangle with sides 2, 4 and 5. Let the side of length 2 join the start to the first endpoint. Bridge it with two strips of length 1.5, joined at a bend. The walk takes 3 units, but the angle test uses 2. The squares add to only 4 + 16 = 20.

</details>

---

**Thinking moves you practiced in this chapter**: Guess first, then verify + return to experience

Separate a ruler estimate from the area identity. Which step needs the right angle?

---

When you are ready, mark your progress in your copy of the [learning checklist](../learning_path.md). If you are stuck, follow the prerequisite chain back and review, then come back.
