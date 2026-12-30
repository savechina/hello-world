---
title: "The Pythagorean Theorem: Starting from the Diagonal"
path: math
lang: en
difficulty: intermediate
order: 6
prerequisites:
  - "05-similar-triangles.md"
estimated_read_minutes: 16
concepts:
  - pythagorean-distance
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
  - "Zhou Bi Suan Jing (c. 1st century BCE, Zhao Shuang commentary 3rd century CE)"
  - "Stewart, Precalculus: Mathematics for Calculus (2015)"
  - "Google DeepMind (2025). Gemini with Deep Think at the IMO. https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/"
---

# The Pythagorean Theorem: Starting from the Diagonal

## Who This Is For

You have already used shadows and proportions to measure heights in the last chapter and know that same-shaped figures hide fixed side ratios. This chapter swaps in a harder kind of evidence: no shadows, no protractor, letting the side lengths speak for themselves. If you can calculate the area of a rectangle and work with powers, you can follow the whole chapter. At the end you will also pick up three new rulers for measuring angles.

## What You Will Learn

By the end of this chapter, you will be able to prove the Pythagorean theorem from a square diagram, use its converse, and apply side ratios in right triangles.

- Explain why the squares on the two legs add up to the square on the hypotenuse.
- Use Zhao Shuang's string diagram to turn a counted pattern into a proved theorem.
- Use the converse theorem to identify right triangles and recognize Pythagorean triples such as 3-4-5 and 5-12-13.
- Calculate a shortest path, ladder height, or two-point distance, and mark $\sqrt2$ and $\sqrt3$ on the number line.
- Use the acute-angle ratios sin, cos, and tan, including the special values for 30°, 45°, and 60°.

## Prerequisites

Prior chapter: [Similarity: Measuring a Tower from Its Shadow](05-similar-triangles.md).
This is chapter 6 in the path, difficulty intermediate, estimated reading time 16 minutes.
You have calculated rectangle areas and worked with powers in early math, and know $6^2$ means 6 times 6. The last chapter used corresponding sides in proportion to measure heights. The skills this chapter needs are those two. Everything else grows from the diagonal-walking scene.

## Opening

At the village entrance there is a rectangular field, 8 steps long and 6 steps wide. You are standing at one corner and need to reach the diagonally opposite corner. Walking along two sides takes 14 steps total. Cutting across is much shorter. Guess how many steps.

> **Stop and Think**: Draw a rectangle eight squares long and six wide. Measure the diagonal and work out the saving over walking along the sides. Which number did you measure?

The diagonal measures about 10 squares. Walking the edges takes 8 + 6 = 14, so the saving is about 14 − 10 = 4. Square the three lengths. You get 8 × 8 = 64, 6 × 6 = 36 and 10 × 10 = 100.

**What did you just discover?** The sum 64 + 36 = 100 suggests a pattern. A ruler gives only an estimate. The area argument below will explain why the diagonal is exactly 10.

> Recall: Last chapter you found lengths using corresponding sides in proportion, relying on "two shapes the same." This chapter the shapes do not need to be the same. As long as that angle is a right angle, the powers of the side lengths do what you tell them.

Verify once with a different field: 24 steps by 7 steps, walking the sides 31 steps, diagonal 25 steps, because $24^2+7^2=576+49=625=25^2$. The triples 5-12-13 and 8-15-17 also appear as groups and will show up again.

## Historical Context

The Pythagorean rule appears in ancient Chinese sources in two layers: a special 3-4-5 observation and a general theorem. The *Zhou Bi Suan Jing* was compiled around the 1st century BCE by Han dynasty scholars — this is an established fact. The "Shang Gao answers the Duke of Zhou" dialogue at the front of the book is a literary attribution, the words placed under an ancient name. There is no firm historical evidence for Shang Gao as a person. So this book writes "ancient records say," not "Shang Gao discovered the Pythagorean theorem."

The line "fold the rectangle: gou 3, gu 4, jing 5" describes the special case 3-4-5, something you can lay out on a worksite by folding a rope. The general rule appears in the same book in the section on Chen Zi: "gou and gu each self-multiplied, combined and square-rooted" — meaning square each leg, add, and take the square root to get the hypotenuse. This statement is already the general theorem, not only the special case.

Zhao Shuang, a scholar of the Wu kingdom during the Three Kingdoms period, wrote a commentary on the *Zhou Bi Suan Jing* in the 3rd century CE and drew the "string diagram," arranging four right triangles into a large square. This area proof turned a side-length rule into something visible. The credit goes to Zhao Shuang, not to Shang Gao — this is the consensus of mathematics history research.

Looking to ancient Greece: Euclid gave another rigorous proof in the *Elements* (c. 300 BCE), using congruent triangles and area equivalence. Different civilizations independently reaching the same rule is the most interesting part of this history.

```mermaid
timeline
    title A Brief History of the Pythagorean Theorem
    c. 300 BCE : Euclid, Elements, gives a proof
    c. 1st century BCE : Zhou Bi Suan Jing compiled, records 3-4-5
    3rd century CE : Zhao Shuang's string diagram commentary, area proof
```

The most important point in this thread is keeping three things separate: 3-4-5 is a special case, the general rule has a separate source, and the area proof belongs to Zhao Shuang. Crediting the right person and proving the right theorem both demand precision.

## Core Concepts

### The Squares on the Legs Add Up to the Square on the Hypotenuse

The square on the hypotenuse has exactly the same area as the two squares on the legs joined together.

> **Stop and Think**: On grid paper, draw a right triangle with legs 3 and 4. Attach a square to each of the three sides. Is the area of the square on the hypotenuse bigger than 9 plus 16, the same, or a bit less? Answer from intuition before reading on.

You might stare at the hypotenuse and guess the square on it is "about the same as the two small ones added" or "a bit less," because the hypotenuse only sticks out a bit past the legs. Count the grid squares: 3 times 3 is 9, 4 times 4 is 16, and the 5 times 5 on the hypotenuse is exactly 25. 9 plus 16 equals 25, not one square off.

**What did you just discover?** The sum of the squares on the two legs equals exactly the square on the hypotenuse. The square areas lay the relationship out in plain sight.

What you just discovered, written mathematically, is:

$$a^2+b^2=c^2$$

Here $c$ is the hypotenuse, and $a$ and $b$ are the two legs. The opening field, 6 by 8, is exactly a double version: $6^2+8^2=36+64=100=10^2$.

If you forget this theorem, walk back through walking the diagonal and rebuild it.

![Pythagorean theorem](../../images/pythagorean-squares.svg)

Figure: A square drawn on each of the three sides. The two smaller squares' areas add up to exactly the large square.

From 3-4-5 to 6-8-10, to any right triangle, this equation never fails. A guessed pattern needs one more proof to become a usable theorem. Zhao Shuang's string diagram supplies that step.

### Zhao Shuang's String Diagram Proves the Area Rule by Rearrangement

Zhao Shuang's method turns the area rule into a picture that can be rearranged. Draw a large square with side $c$. Inside it, arrange four congruent right triangles. The legs are $a$ and $b$. The four triangles naturally leave a small square in the middle with side $b-a$.

Try it yourself. Calculate the same area two ways. First way, use the large square directly: area is $c^2$. Second way, break it up: four right triangles total $4\times\frac{ab}{2}$, plus the small square $(b-a)^2$. Expand and combine, and you are left with $a^2+b^2$.

What you just discovered, written mathematically, is:

$$c^2 = 4\cdot\frac{ab}{2} + (b-a)^2 = a^2 + b^2$$

If you forget this proof, walk back through the string diagram and rearrange the four triangles.

Both calculations cover the same ground. Area does not lie, so the equation holds. This way of translating a side-length relationship into an area relationship is exactly the practice of [first principles](../mental_models.md#first-principles-first-principles): do not memorize the conclusion, go back to the figure itself and re-derive it.

### The Converse Theorem Identifies a Right Triangle from Its Sides

The converse theorem lets you decide whether a triangle has a right angle using its side lengths alone. Given the three sides and no measured angle, the answer is yes: when the two shorter sides squared add to the longest side squared, the angle opposite the longest side is 90°. This is the theorem used in reverse.

What you just discovered, written in reverse (with $c$ as the longest side, $\angle C$ the angle opposite it), is:

$$a^2+b^2=c^2 \iff \angle C = 90^\circ$$

If you forget the converse, walk back through "which angle does the longest side face" and rebuild it.

Carpenters checking a table corner measure three sides: if the longest side squared equals the sum of the other two sides squared, the corner is a right angle and the table will not wobble. Before using the converse, first confirm which side is the longest. Missing this step can swap the conclusion.

### Pythagorean Triples Lead to Irrational Lengths on the Number Line

Pythagorean triples are whole-number side sets that satisfy the theorem, and the same rule opens the door to irrational lengths. Sets of three positive integers that satisfy the sum-of-squares relationship were called Pythagorean triples by the ancients. 3-4-5 is the smallest. 5-12-13 and 8-15-17 follow close behind. Doubling 3-4-5 to get 6-8-10 also counts, because multiplying both sides of the equation by the same square keeps it true.

Pythagorean triples also bring a new kind of number onto the number line. A square with side 1 has diagonal $\sqrt2$, because $1^2+1^2=2$. Use a compass to move this length onto the number line, and about 1.41 to the right of 0 stands $\sqrt2$. In the same way, legs 1 and $\sqrt2$ give hypotenuse $\sqrt3$, and legs 1 and 2 give hypotenuse $\sqrt5$. They cannot be written as fractions, yet they have definite positions on the number line.

### A Fixed Acute Angle Fixes the Side Ratios of a Right Triangle

Once one acute angle in a right triangle is fixed, the ratios of its three sides are fixed too. Go back to the opening field: your position does not change, but as the angle between your line of sight and the ground changes, the steepness of the diagonal path changes too. The similar triangles from the last chapter take over here. All right triangles containing the same acute angle are similar to each other, with corresponding sides in proportion — exactly what the last chapter taught.

> **Stop and Think**: In a right triangle, the smaller acute angle is 30°. The ratio of the side opposite it to the hypotenuse — do you think it is 1/2, 1/3, or 1/4? Answer from intuition before reading on.

One tempting move divides the angle equally: 90° split into three parts of 30° each, so the opposite side seems like it should be one third of the hypotenuse. Put two such triangles together to form an equilateral triangle and you will see: the side opposite the 30° angle is exactly half the side of the equilateral triangle, and the side of the equilateral triangle is the hypotenuse.

**What did you just discover?** Once the angle is fixed, the side ratio is fixed. $\sin 30^\circ$ equals one half not by measuring, but by fitting together.

What you just discovered, written mathematically, is:

$$\sin\alpha=\frac{\text{opposite}}{\text{hypotenuse}}\qquad \cos\alpha=\frac{\text{adjacent}}{\text{hypotenuse}}\qquad \tan\alpha=\frac{\text{opposite}}{\text{adjacent}}$$

If you forget these three names, walk back to the right triangle and point out the opposite and adjacent sides again.

In this notation, the 30° angle a moment ago is written $\sin 30^\circ=\frac12$. In the 45° isosceles right triangle, the two legs are equal and the hypotenuse is $\sqrt2$ times a leg, so $\sin 45^\circ=\cos 45^\circ=\frac{\sqrt2}{2}$ and $\tan 45^\circ=1$. The 60° angle faces the longer leg: $\sin 60^\circ=\frac{\sqrt3}{2}$, $\cos 60^\circ=\frac12$, $\tan 60^\circ=\sqrt3$.

This boundary must be drawn clearly: this section only discusses acute angles in right triangles. The ratio is uniquely determined by the angle. Extending angles into a coordinate system and generalizing to trigonometric functions of any angle is later material. This chapter stops at right triangles.

## Common Misconceptions

**Misconception 1: The Pythagorean theorem works for all triangles.**

The equation only holds in right triangles. Given sides 3 and 4, when the included angle is not a right angle, the third side is not 5. In an acute triangle, the sum of the squares of two sides is greater than the square of the third. In an obtuse triangle, it is less. To confirm whether it is a right angle, let the converse theorem speak.

**Misconception 2: The hypotenuse can be any side.**

$c$ must be the longest side, the one opposite the right angle. Before writing the equation, find the longest side first, then put the other two in $a$ and $b$. If you try to make 3 be $c$ alongside 4 and 5, the equation will not hold at all. Treating the hypotenuse as any old side is the most common slip here.

**Misconception 3: Sum of squares equals square of the sum.**

$a^2+b^2$ and $(a+b)^2$ are two different things. The sum of squares of 3 and 4 is 25. The square of the sum is 49. Between them lies the whole block $2ab=24$. Expand $(a+b)^2=a^2+2ab+b^2$ and you see it. The cross term does not vanish.

**Misconception 4: Given two sides, the third has only one answer.**

If the problem gives 3 and 5 without saying which is a leg and which is the hypotenuse, you must consider cases. When 5 is the hypotenuse, the third side is $\sqrt{5^2-3^2}=4$. When 5 is a leg, the third side is $\sqrt{3^2+5^2}=\sqrt{34}\approx5.83$. Missing either case loses half the answer.

## Examples

**Example 1: TV size means the diagonal.**

A 55-inch TV's "55 inches" refers to the screen diagonal, about 140 cm, not the width. In a 16:9 screen, the length, width, and diagonal form a right triangle. The diagonal corresponds to $\sqrt{16^2+9^2}=\sqrt{337}\approx18.36$ parts. So the width is about $140\times\frac{16}{18.36}\approx122$ cm and the height about $140\times\frac{9}{18.36}\approx69$ cm. When measuring space for a TV, do this conversion first so you do not mistake the diagonal for the width.

**Example 2: Ladder against a wall.**

A 5-meter ladder leans against a wall. The foot is 3 meters from the base of the wall. The top of the ladder is $\sqrt{5^2-3^2}=4$ meters above the ground. A master craftsman on a worksite can call out 4 meters without a calculator, relying on the ready-made 3-4-5 Pythagorean triple. Move the foot out to 4 meters and the top drops to 3 meters: the flatter the ladder, the less height it reaches.

**Example 3: Distance between two points.**

Two points $A(x_1,y_1)$ and $B(x_2,y_2)$ on a coordinate plane. The horizontal and vertical differences form the two legs of a right triangle. The distance is the hypotenuse. Moving what you recently found into the coordinate system, written mathematically:

$$d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}$$

If you forget this formula, walk back to graph paper and draw the right triangle again.
Source: Stewart (2015) example type. For more on how to check whether a model holds, see [Seeking Truth from Facts](../philosophy/02-seek-truth-from-facts.md).

**Example 4. Checking a machine’s proof.** Google DeepMind reported that an advanced version of Gemini reached the gold-medal standard on the 2025 International Mathematical Olympiad problems. Suppose a solution uses the Pythagorean theorem. Cover its conclusion. Was a right angle given? If the proof is meant to establish that angle, assuming it would beg the question.

## A Word from the Author

What is hard about the Pythagorean theorem has never been memorizing $a^2+b^2=c^2$. What is hard is training a pair of eyes that spot the right angle first. A slanting distance, a slanting height, a slanting line of sight — all can be fitted into a right triangle first, and the side relationship floats up on its own. The care in the history section is the same principle from the other side. The 3-4-5 special case, the general rule, and the string diagram proof each have their own source. Crediting the right person and proving the right theorem both allow no sloppiness. That you can dig a rule rediscovered across civilizations out of the small act of walking a diagonal comes from curiosity plus this refusal to settle.

## Practical Takeaways

- Before heading out, estimate how much a shortcut saves. First draw a right triangle in your head: how long are the two legs, about how long is the hypotenuse. With that in mind, you will not be fooled by "straight-line distance."
- When buying a TV or measuring a projection screen, look at the diagonal size. Converting to width and height uses the $16^2+9^2$ step.
- Before setting up a ladder or scaffolding, check the height and foot distance with Pythagorean triples. 3-4-5, 6-8-10, 5-12-13 are all ready-made rulers.
- Finding the distance between two points on a coordinate plane, use $d=\sqrt{(\Delta x)^2+(\Delta y)^2}$ directly. Faster than measuring around the picture.
- When you need to mark $\sqrt2$ or $\sqrt3$ on the number line, first draw a right triangle to create the length, then transfer it with a compass.
- To check whether an angle is a right angle using the converse theorem, confirm which side is the longest before starting.

## Summary & Next Steps

The Pythagorean theorem grows from one diagonal shortcut into a proved area rule, its converse, and a family of side ratios. Starting from the shortcut experience of walking a diagonal, you first guessed $a^2+b^2=c^2$, then used Zhao Shuang's string diagram area arrangement to prove it as a theorem. The converse theorem lets you use it in reverse. Pythagorean triples and irrational numbers on the number line are two direct results. The last section, acute-angle trigonometric functions, ties side ratios to angles.

The story of the right triangle is not finished. Its three vertices actually lie on the same circle, with the hypotenuse as exactly that circle's diameter. The angle subtended by a diameter is always a right angle. Next, [Circles: Why Wheels Are Round](07-circles.md) starts from "why are wheels round" and brings the relationship between center, radius, diameter, and right angles into view. For more on how models compress reality into useful shapes, see [Map Is Not Territory](../nature/05-map-is-not-territory.md).

## Reinvent It Yourself

Close the book. First write answers in your own words, then open the reference points below to compare.

1. In one sentence, explain what the Pythagorean theorem says, and name which side is the hypotenuse.
2. The two legs are 9 and 12. How long is the hypotenuse? Write out the full calculation.
3. A carpenter needs to cut a right triangle. The two legs available are 8 dm and 15 dm. How long should the hypotenuse be?
4. A triangle has sides 3, 5, 7. Can you use the converse theorem to say it is a right triangle? Explain.
5. What is the ratio of the three sides of a 30° right triangle? Then write the values of $\sin60^\circ$ and $\tan45^\circ$.

**Try a new case** Two strips meet at a joint. They measure 5 and 12 cm, and their free ends are 14 cm apart. Is the joint square? Give your reasoning and mark how sure you are.

<details>
<summary>Reference points</summary>

1. In a right triangle, the sum of the squares of the two legs equals the square of the hypotenuse ($a^2+b^2=c^2$). The hypotenuse is the side opposite the right angle, also the longest.
2. Legs 9 and 12, hypotenuse $\sqrt{9^2+12^2}=\sqrt{81+144}=\sqrt{225}=15$.
3. $\sqrt{8^2+15^2}=\sqrt{64+225}=\sqrt{289}=17$ dm. 8-15-17 is a Pythagorean triple.
4. No. $3^2+5^2=34$ does not equal $7^2=49$. The angle opposite the longest side 7 is not a right angle.
5. The ratio of the three sides is $1:\sqrt3:2$ (opposite 30°, opposite 60°, hypotenuse). $\sin 60^\circ=\frac{\sqrt3}{2}$, $\tan 45^\circ=1$.

**Check and retry** A right angle requires 25 + 144 = 169. The measured square is 196. Forming a triangle alone proves little. Revisit the converse and try 13 cm. Its square is 169.

</details>

---

**Thinking moves you practiced in this chapter**: Guess first, then verify + return to experience

Separate a ruler estimate from the area identity. Which step needs the right angle?

---

When you are ready, mark your progress in your copy of the [learning checklist](../learning_path.md). If you are stuck, follow the prerequisite chain back and review, then come back.
