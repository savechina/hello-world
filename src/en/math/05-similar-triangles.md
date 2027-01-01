---
title: "Similarity: Measuring a Tower from Its Shadow"
path: math
lang: en
difficulty: intermediate
order: 5
prerequisites:
  - "03-exponential-growth.md"
estimated_read_minutes: 20
concepts:
  - similar-triangles-proportion
assessment_points:
  - measure-with-similar-triangles
models:
  - scale-thinking
  - first-principles
values:
  - curiosity
  - rationality
self_check: true
misconceptions:
  - "Looking alike means similar"
  - "The area ratio equals the similarity ratio"
  - "Two sides in proportion is enough to prove similarity"
sources:
  - "Biber (2020), Students’ difficulties in similar triangle questions, Table 2. https://files.eric.ed.gov/fulltext/EJ1274131.pdf"
  - "OpenStax, Physics §16.1, Reflection. https://openstax.org/books/physics/pages/16-1-reflection"
  - "MacTutor, Golden ratio. https://mathshistory.st-andrews.ac.uk/HistTopics/Golden_ratio/"
  - "Euclid, Elements, Book VI, definition 1 and propositions 4 to 6, 19 and 20. https://mathcs.clarku.edu/~djoyce/java/elements/bookVI/bookVI.html"
  - "LSU, The Sea Island Problem, introduction and first problem. https://www.math.lsu.edu/~madden/M4005s2006/SeaIsland/"
  - "Pliny, Naturalis Historia, XXXVI.82. https://penelope.uchicago.edu/Thayer/L/Roman/Texts/Pliny_the_Elder/36%2A.html"
  - "Plutarch, Dinner of the Seven Wise Men, 147a. https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Plutarch/Moralia/Dinner_of_the_Seven%2A.html"
  - "Internet Encyclopedia of Philosophy, Thales, Measurement of the Pyramids. https://iep.utm.edu/thales/"
  - "Stewart, Precalculus: Mathematics for Calculus (2015)"
  - "Euclid, Elements, Book VI (c. 300 BCE)"
---

# Similarity: Measuring a Tower from Its Shadow

## Who This Is For

You are drawing the school from the side. You can measure a window, but the top of the tower is out of reach. How could you find its height from the ground without climbing it or lowering a rope? Sketch the lengths you would measure and list the tools you would borrow.

## What You Will Learn

You will be able to measure height two ways and check someone else’s diagram. Each method needs three checks.

- Which angles and sides correspond? Explain using three tests for similar triangles.
- Are you converting a length, a perimeter or an area? Derive the conversion for each.
- In the shadow and mirror problems, which measurement record lacks a number?

## Prerequisites

How many times as long is a two-metre rope as a half-metre rope? Review factors in [Growth](03-exponential-growth.md) if needed. A triangle’s angles sum to 180°. Congruent triangles fit exactly over each other. Estimated reading time: 20 minutes.

## Opening

A straight tower and a pole stand upright on level ground. Their shadows point the same way. Start directly below the tower top and measure to the tip of its shadow. Measure the pole’s shadow the same way.

> **Stop and Think**: A 1.5 m pole casts a 2 m shadow. A nearby tower casts a 6 m shadow at the same time. Without climbing or lowering a rope, estimate the height. Draw both rays from the tops to the ground and explain your guess.

The tower shadow is 6 ÷ 2 = 3 times as long. Enlarge the right triangle made by the pole and its shadow threefold. The shadow now measures 6 m and the height is 1.5 × 3 = 4.5 m. Does the sloping side change direction?

**What did you just discover?** Uniform scaling preserves angles. Nearby rays at the same time are practically parallel, so they meet the ground at the same angle. After scaling, line up the shadow tips and bases. The heights must match too.

Height per meter of shadow is 4.5 ÷ 6 = 0.75 for the tower and 1.5 ÷ 2 = 0.75 for the pole. Thus

$$\frac{\text{tower height}}{\text{tower shadow}}=\frac{\text{stick height}}{\text{stick shadow}}$$

If you forget this proportion, enlarge the pole triangle on paper again. If the shadows are too short to measure reliably, try at a different time.

> Recall how you compared 256 with the starting eight. Keep the ratio order here too. Height over shadow on one side requires height over shadow on the other. To go from $\frac{a}{b}=\frac{c}{d}$ to $ad=bc$, multiply both sides by the product $bd$ of the nonzero denominators.

## Historical Context

Legend credits Thales with measuring an Egyptian pyramid. Diogenes Laertius, *Lives* 1.27, quotes Hieronymus on waiting until a person’s shadow equals their height. Pliny, *Natural History* 36.82, also describes waiting until the length of a shadow equals the height of the object. Plutarch, *Dinner of the Seven Wise Men* 147a, describes comparing two shadows with a stick.

These accounts give us methods to compare. They cannot establish that Thales invented the tests for similarity. A pyramid also hides part of the length under its base. Starting at its edge would miss that part.

Around 300 BCE Euclid studied similarity and area in Book VI of the *Elements*. Liu Hui added surveying problems to his 263 CE commentary on the *Nine Chapters*. These later became the *Sea Island Mathematical Manual*. For the island problem two poles have equal height. Align both poles with the foot of the peak. Behind each pole, find the point at ground level where its tip lines up with the peak. The difference between the two setbacks enters the calculation. This double-difference method uses sight lines, so it needs no shadow.

```mermaid
timeline
    title A Brief History of Similarity Thinking
    c. 6th century BCE : Legend of Thales measuring height (per ancient sources)
    c. 300 BCE : Euclid, Elements Book VI, systematic treatment of similarity
    c. 263 CE : Liu Hui’s commentary uses two readings to find an island’s height
```

## Core Concepts

### Similar Polygons Are Those with Equal Angles and Proportional Sides

Four lengths that form two equal ratios are proportional. Cut out both triangles. After enlarging one, you can fit it over the other. Figures are similar if uniform scaling, moving or flipping makes them coincide. For polygons, match the vertices in order. Corresponding angles must be equal and corresponding sides proportional.

![Tower AB is 4.5 m with shadow BC of 6 m. Pole DE is 1.5 m with shadow EF of 2 m](../../images/similar-triangles.svg)

Match top A to D, right angle B to E and shadow tip C to F. The height ratio is 4.5 ÷ 1.5 = 3 and the shadow ratio is 6 ÷ 2 = 3. How many copies of the short sloping side fit along the long one? Check with a thread.

The sloping side triples too. The ratio of corresponding lengths is the scale factor $k$. Put the sides of $\triangle ABC$ above their partners in $\triangle DEF$ to get

$$\frac{AB}{DE}=\frac{BC}{EF}=\frac{CA}{FD}=k$$

Here $k=3$. Reverse the order and $k$ becomes one third. In [scale thinking](../mental_models.md#scale-thinking-scale-thinking), one positive number describes an enlargement or reduction. At $k=1$ the figures are congruent.

If you forget this similarity ratio, walk back through photo enlargement and rebuild it.

### Two Equal Angles Are Enough to Prove Two Triangles Similar

The sloping sides are hard to measure in the field. How much can angles alone tell us?

> **Stop and Think**: Draw two right triangles of different sizes. Make one tall and narrow. Does sharing a right angle force similarity? What else could you fix?

With one right angle, another angle could be 30° or 45°. Fix it at 30° in both. The third must be 180° − 90° − 30° = 60°.

Scale one triangle uniformly until the matching bases have equal length. Align the bases and put both triangles on the same side. Equal angles at the ends of the base send out the same two rays. They meet at one point, so the triangles coincide.

**What did you just discover?** Two matching angles suffice. The angle sum fixes the third. This is the angle-angle test, AA.

Match A with D and B with E. The symbol for similarity is ∼.

$$\angle A=\angle D,\ \angle B=\angle E \;\Rightarrow\; \triangle ABC \sim \triangle DEF$$

If you forget this criterion, walk back through "once the angles are fixed, the shape is fixed" and rebuild it.

If you have lengths, start the same way. Scale one side to match its partner. What else would make the triangles coincide?

- **Side-angle-side (SAS)**. Take sides 3 and 4 versus 6 and 8, each pair enclosing 60°. Double the first pair. Both sides and their included angle now coincide. Their endpoints fix the third side.
- **Side-side-side (SSS)**. Double 3, 4, 5 to match 6, 8, 10. In general, if all corresponding sides have the same ratio, scale by that factor and use congruence by three sides.

### How does scaling a triangle change its perimeter and area? {#a-similarity-ratio-scales-perimeter-by-k-and-area-by-k2}

Knowing the similarity ratio $k$ tells you how every perimeter and area changes. With the ratio in hand, the next question is what it buys you.

> **Stop and Think** A triangular flag has ribbon along its edges and cloth across its face. Make a similar flag with each side twice as long. Ignore seams and waste. How many times as much ribbon will you need? What about the area of cloth? Draw a flag and check your estimates.

Check a right triangle with legs 3 and 4 and third side 5. Its perimeter is 12 and its area is 3 × 4 ÷ 2 = 6. Double the lengths. Perimeter becomes 6 + 8 + 10 = 24 and area becomes 6 × 8 ÷ 2 = 24. The two 24s measure different things. Divide by the original values to compare.

In centimeters, the ribbon grows from 12 to 24, a factor of 24 ÷ 12 = 2. The cloth grows from 6 to 24 square centimeters, a factor of 24 ÷ 6 = 4. Try a long, narrow flag. Doubling each side doubles the sum. The base and the corresponding height both double, while the division by two stays the same. The area grows by a factor of 2 × 2.

**What did you just discover?** The similarity ratio $k$ applies to corresponding segments as a first power, to the perimeter as a first power, and to the area as a second power. The area ratio is not $k$, it is $k^2$.

Use $C$ for perimeter, $S$ for area and 1 and 2 for the triangles in that order. A factor $k$ on each side factors out of their sum. Uniform scaling preserves right angles, so altitude and base both scale by $k$. The division by two stays the same.

What you just discovered, written mathematically, is:

$$\frac{C_1}{C_2}=k,\qquad \frac{S_1}{S_2}=k^2$$

If you forget the $k^2$ for area, walk back through "base and height each double" and rebuild it.

The same rule governs the medians, altitudes, and angle bisectors of a triangle — their ratios are all $k$ too. Reversing this relationship, you can read an actual engineering area from a drawing's length, as long as you first confirm the drawing and the real object are similar.

A median joins a vertex to the midpoint of the opposite side. Measure the angle bisector only to that side too. A rectangle 3 cm long on paper can have many widths. Make it 2 cm wide. If each centimeter represents a meter, the real area is 3 m times 2 m, or 6 m². What if the scale is missing?

### The Golden Ratio Is a Special Proportional Division

Cut a strip of length 1 so that whole divided by long equals long divided by short. A cut at 0.6 gives 1 ÷ 0.6 ≈ 1.667 and 0.6 ÷ 0.4 = 1.5. Where would you cut?

Call the long part $x$, leaving $1-x$. We need $1/x=x/(1-x)$. Multiply by $x(1-x)$ to get $1-x=x^2$, or $x^2+x=1$.

Multiply by 4 and add 1 on both sides. Then $4x^2+4x+1=5$. The left side is $(2x+1)^2$. Take the positive square root, subtract 1 and divide by 2. We get $x=(\sqrt5-1)/2\approx0.618$.

The long part occupies about 0.618 of the whole. In reverse, whole divided by long gives the usual golden ratio, about 1.618. Try that cut and others on a photograph. Which fits your purpose?

## Common Misconceptions

**Misconception 1: Looking alike means similar.**

A 3 by 1 rectangle is similar to a 6 by 2 rectangle. Change the second to 3 by 2. All the right angles remain, yet length stays fixed while width doubles. Congruence is the special case of similarity at scale factor 1.

**Misconception 2: The area ratio equals the similarity ratio.**

Triple both room dimensions. A border around the walls needs three times the length. Floor tiles have to cover three rows of three original floors, nine in all.

**Misconception 3: Two sides in proportion is enough to prove similarity.**

Pin two strips together at one end. Join the free ends. Widen the angle. Both strips keep their lengths, yet the third side grows. This is why SAS checks the included angle.

<a id="two-triangles"></a>

Why ask which angle we know? Mark O on a horizontal line. Go six squares right and three up to P. Put the third vertex on the line to the right of O, exactly four squares from P. How many triangles can you draw? Trace each separately. What if the distance is three or two instead?

<details><summary>Check for a missing vertex</summary>

Draw a circle centered at P with radius four. P is only three squares above the line, so the circle crosses it. Even four steps left from P leave you right of O. Both intersections X and Y work. Join each to O and P.

![Both intersections are right of O. The lower drawings separate OPX and OPY to compare sides and angles.](../../images/two-triangles.svg)

The triangles share OP, equal radii PX and PY, and the angle at O. Matching OP to itself forces a scale factor of one. That would make OX and OY equal, yet their lengths differ.

The given angle is at O but the known sides meet at P. This is side-side-angle (SSA), with a non-included angle. A radius of three squares reaches the line at one point. A radius of two falls short.

</details>

Biber (2020) studied 55 ninth graders in Turkey. In Table 2, three problems with separate triangles had 52, 46 and 53 correct responses. Three with overlapping triangles had 37, 27 and 24. These were different questions. How far apart are the success rates? A reader of Biber’s table has a hypothesis. More students would get the same problem right with the triangles drawn apart. How would you check?

<details><summary>Count responses and check what else changed</summary>

Each set has 55 × 3 = 165 responses. Separate triangles gave 52 + 46 + 53 = 151 correct, about 92%. Overlapping triangles gave 37 + 27 + 24 = 88, about 53%. The difference is 63. Dividing 63 by 165 gives about 38.2%, a gap of 38.2 percentage points. Subtracting rounded percentages gives 39.

The questions changed too. Try giving randomly assigned groups the same problem with different drawings. Redraw OPX and OPY separately to check the matching sides.

</details>

Does 92% correct mean 92% of students solved all three problems with separate triangles? How many could have done so? Make two possible class lists first.

<details><summary>Mark the misses on a class list</summary>

The three questions had 3, 9 and 2 misses. Put all three lists within the same nine names. The remaining 55 − 9 = 46 students got all three right. The nine misses on question two prevent a larger total.

With no overlap the lists cover 3 + 9 + 2 = 14 students, leaving 55 − 14 = 41 perfect scores. Even spreading the misses as widely as possible reaches only fourteen. To find the actual count within these bounds we need individual records. Starting from fourteen names, shift a miss to someone who missed another question. Can you raise the number of perfect scores one at a time to 46?

<details><summary>Move one mark</summary>

Number the students. Mark misses for question two beside 1 through 9, question one beside 10 through 12, question three beside 13 and 14. Transfer marks from 10 through 14 to 1 through 5 respectively, keeping each column. Each move clears one student’s only miss. Its new owner already missed question two, so the perfect count rises by one.

</details>

</details>

## Examples

**Example 1. A second tower.**
On level ground a vertical 1.5 m pole casts a 2 m shadow. Another upright tower casts a 20 m shadow at the same time. For height $h$ in meters, $\frac{h}{20}=\frac{1.5}{2}$. Multiply both sides by 40 to get $2h=30$. Divide by two to get 15 m. Check that both shadow and height scale by ten.

**Example 2. A missing distance.**
“I stood 2 m from the mirror, then backed up to 10 m and saw the treetop.” At eye height 1.5 m, does that give a 7.5 m tree? Both distances locate the observer. The tree distance is missing.

Redraw it. A mirror lies flat on level ground between you and an upright tree. Your eye, the reflection point and the treetop lie in one vertical plane. From the reflection point it is 2 m to the ground directly below your eye and 10 m to the tree base. Both rays make equal angles with the mirror’s perpendicular, hence with the ground. AA applies.

The ground ratio is 10 ÷ 2 = 5. The tree height is 1.5 × 5 = 7.5 m. Given the height instead, can you recover the distance to the tree?

**Example 3. Did the room change?**
Triple both dimensions of a printed floor plan. The drawing occupies nine times the area. The room labeled 12 square meters still measures 12 square meters. Tripling both actual dimensions would give 12 × 9 = 108 square meters.

## A Word from the Author

I like to put each number on the mirror diagram. If 2 m and 10 m both go on my side, the tree side stays blank. That blank tells me which observation I need.

## Practical Takeaways

Draw a measuring diagram for a partner. Label only what they need. Cover one length and ask whether the problem still has an answer. In the mirror example a 7.5 m tree is five times eye height. Its base must be 2 × 5 = 10 m from the reflection point.

Let $k$ be actual length divided by drawn length, in matching units. Multiply drawn lengths by $k$ and areas by $k^2$. Divide to go back.

**Can two poles locate a tower across a river?**

Try this paper problem inspired by Liu Hui. A tower stands upright across the river. Its base and the feet of two vertical poles on this bank lie on a level line. Both poles are 2 m tall, 20 m apart. Mark a point 4 m behind the front pole. At ground level its tip lines up with the tower top. For the other pole the setback is 6 m. How far is the first pole from the tower base?

<details><summary>Check the two setbacks</summary>

Call the distance in meters $x$. Along the first sight line we rise 2 m per 4 m. From pole tip to tower top the additional rise is $2x/4$ meters.

The second sight line rises 2 m per 6 m across $x+20$ meters. The same additional rise is $2(x+20)/6$. Equate the expressions, cancel 2 and multiply by 24. Then $6x=4(x+20)$.

Expand the right side to get $6x=4x+80$. Subtract $4x$ from both sides to get $2x=80$, then divide by 2 to get $x=40$. From the front pole, ten runs of 4 m give ten rises of 2 m, or 20 m above the pole. Add the pole’s 2 m to get a tower height of 22 m. From the rear pole, the horizontal distance is 40 + 20 = 60 m, so ten runs of 6 m give the same rise of 20 m.

</details>

## Summary & Next Steps

Shadows, mirrors and sight lines use different observations. Mark equal angles to match the sides. For areas, find the two lengths that scale together.

Reasoning from [first principles](../mental_models.md#first-principles-first-principles) means rebuilding a result from basic conditions. Next, [The Pythagorean Theorem](06-pythagorean-theorem.md) uses areas to explain why sides 3, 4 and 5 make a right triangle. For another proof, draw the altitude to the hypotenuse and look for similar triangles.

## Stage Review: First Five Chapters Gathered

Cover the formulas. With a new record, would you count outcomes, inspect the distribution, trace changes, recover the number of rounds or draw two figures? Try the questions before opening the summary.

<details>
<summary>Core points</summary>

1. Probability ([01](01-probability-intuition.md)): In independent trials with fixed odds, the chance of missing the probability by more than any fixed positive margin tends to zero as the trial count grows. A single result and the long-run proportion are two different things. Guess first, then verify is the move of this chapter.
2. Statistics ([02](02-statistics-judgment.md)): The average gets pulled by extreme values. Before drawing conclusions, look at the distribution and how the sample was chosen.
3. Exponential ([03](03-exponential-growth.md)): A positive amount grows faster each round under a fixed multiplier above one. Check the starting value too.
4. Logarithm ([04](04-logarithms.md)): Logarithm compresses multiplication into addition. It asks "how many rounds" and is the inverse of exponential.
5. Similarity (this chapter): Same shape means corresponding sides are in proportion. The similarity ratio $k$ governs perimeter; area needs the square. Try this with the shadows of two poles.

</details>

### Comprehensive Self-Check

1. You flip a coin 10 times and get 7 heads. Can you conclude the coin is biased? What should you do next?
2. Replace 3 in 1, 2, 3 with 300. Which changes less, the mean or the median (the middle value after sorting)?
3. $2^{10}$ and $2^{20}$: using logarithms, how do you quickly say the ratio of the second to the first?
4. Two similar triangles have similarity ratio 4. What are the perimeter ratio and the area ratio?
5. If the measurements are hours apart, can you still use the shadow ratio directly? What would you need to check?

<details><summary>Check the five questions</summary>

1. A fair coin can give seven heads in ten flips. Decide how many more flips to make in advance. Flip independently under the same conditions and keep every result.
2. The replacement stays last. The median stays at 2 while the mean rises from 2 to 101. The median resists this outlier better.
3. The base-two logarithm of the ratio is 20−10 = 10. Raise two to that power to recover the ratio, $2^{10}=1024$.
4. Every side scales by four, so the perimeter does too. Both base and height scale by four, giving an area factor of sixteen.
5. Check the angle of the sunlight above level ground. If it changes, even the same pole casts a different shadow. The two height-to-shadow ratios can then differ.

</details>

### Three Retrieval Hooks

Pick probability, statistics, exponential growth, logarithms or similarity. Try a small example, name a condition and find another use. Compare with the table. What would you redraw or recalculate?

<details><summary>Compare the three ways to recall each idea</summary>

| Concept | Simplest case | Fundamental invariant or model | Another context |
|---------|---------------|--------------------------------|-----------------|
| Probability | Two heads | Fair independent tosses still give even odds | Was the ticket replaced and mixed in? |
| Statistics | 1, 2, 300 | Outliers affect mean and median differently | Whose wages were left out? |
| Exponential | Doubling | Gains depend on the current total | Could two people reach the same reader? |
| Logarithm | Three doublings give eight | For a fixed positive base other than 1, add the logs of two positive numbers to get the log of their product | How does a slide rule multiply? |
| Similarity | Pole and tower | Two matching angles fix triangle shape | Does a larger print enlarge the room? |

</details>

### Mastery Criteria

- Without notes, you can say one sentence about each of the five chapters in your own words and explain how they connect.
- You can re-derive the key formulas, including at least the logarithm multiplication rule and the similarity area ratio $k^2$.
- You can give a new example, such as using similarity to solve an unreachable measurement problem in your own life.

### Remediation Route

For probability or sampling, list the cases in [Probability](01-probability-intuition.md) and [Statistics](02-statistics-judgment.md). For factors, work forward in [Growth](03-exponential-growth.md) and backward in [Logarithms](04-logarithms.md). For shadows, draw the triangles and match sides by color.

## Cross-Path Connections

In [Models and Uncertainty](../nature/07-models-and-uncertainty.md) and [Arguments and Reasoning](../philosophy/02-arguments-and-reasoning.md), check the mirror assumptions. Could one action reveal a unique motive in [Emotions, Stress and Resilience](../life/03-emotions-stress-and-resilience.md)? Keep your first sketch for [Learning and Mastery](../craft/03-learning-and-mastery.md) and [Learning from Experience](../life/04-learning-from-experience.md).

Give the sketch [a name you can find next week](../craft/04-writing-and-communication.md#can-you-find-the-note-next-week). Try “Both distances are on my side.” A few days later, can you draw the missing length from that name alone?

## Reinvent It Yourself

Close the book. Try to answer the questions below. Do not chase a perfect answer. Write your own version first, then compare with the reference points.

1. Why are the two triangles in the shadow method similar? What should you check before measuring?
2. What do the three similarity criteria AA, SAS, and SSS each require? Why must SAS use the included angle?
3. When the similarity ratio is 5, what are the perimeter ratio and the area ratio? Write out the reasoning.
4. Is the statement "all rectangles are similar" true? Give a counterexample.
5. Give a real-life example other than shadow measurement that shows how you convert an unreachable distance into a reachable proportion.

**Try a new case** On a map with uniform scale, 6 cm represents 15 km. Two villages are 9 cm apart on the map. Is the actual distance 18 km? Explain. Before checking, rate your confidence.

<details>
<summary>Reference points</summary>

1. Upright poles on level ground each give a right angle. If you measure nearby at the same time, the rays are nearly parallel and meet the ground at the same angle. Two matching angles give similar triangles.
2. AA requires two corresponding angles equal. SAS requires two sides in proportion with the included angle equal. SSS requires three sides in proportion. Only the included angle determines the shape the two sides open up. A non-included angle can leave two solutions, as in OPX and OPY.
3. Perimeter ratio 5, area ratio $5^2=25$. Perimeter is the sum of all sides each multiplied by 5. Area is base and height each multiplied by 5.
4. No. A rectangle 3 by 1 and a rectangle 3 by 2 do not have corresponding sides in proportion. The shapes are different, so they are not similar.
5. Use the same mirror setup on level ground to sight the top of a vertical building. Eye height is 1.5 m. The point directly below your eye and the foot of the building are 2 m and 8 m from the reflection point. The right triangles are similar by AA. The bases have ratio $8÷2=4$, so the heights do too. The building is $1.5×4=6$ m tall. Another example is using a map with a uniform scale to find a horizontal straight-line distance.

**Check and retry** Each centimeter stands for 15 ÷ 6 = 2.5 km. Nine represent 22.5 km in a straight line on level ground. A winding road may be longer. One way to get 18 is to count three extra centimeters as three extra kilometers. Revisit corresponding lengths and try 4 cm. It gives 10 km.

</details>

**Try again** Two vertical poles cast shadows at the same time, one on level ground and one along a slope. Do ground lengths alone give the height ratio?

<details><summary>Check the second attempt</summary>

Draw the pole, ground and light ray. On level ground the pole and shadow meet at a right angle. If the other shadow runs uphill or downhill, that angle changes. Similarity is no longer assured. Measure the slope or compare on a common level surface. On the same uniform slope with vertical poles, parallel sunlight and shadows along the same direction, matching angles restore similarity.

</details>

---

**Thinking moves you practiced in this chapter**: Guess first, then verify + return to experience

Double both dimensions of a rectangular photo. How many originals cover the enlarged print?

---

When you are ready, mark your progress in your copy of the [learning checklist](../learning_path.md). If you are stuck, follow the prerequisite chain back and review, then come back.
