---
title: "Similarity: Measuring a Tower from Its Shadow"
path: math
lang: en
difficulty: intermediate
order: 5
prerequisites:
  - "04-logarithms.md"
estimated_read_minutes: 17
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
  - "Stewart, Precalculus: Mathematics for Calculus (2015)"
  - "Euclid, Elements, Book VI (c. 300 BCE)"
---

# Similarity: Measuring a Tower from Its Shadow

## Who This Is For

You can already prove two triangles congruent on paper and have set up proportions to solve for unknowns, but you may not have put the two together. This chapter connects them: first measure a few shadows on the ground, then let similar triangles climb up and measure for you. If you can solve a proportion and recognize angle positions, you can follow everything.

## What You Will Learn

By the end of this chapter, you will be able to prove triangles similar, use the similarity ratio $k$ to convert lengths and areas, and measure an unreachable height from reachable shadows.

- Explain what equal corresponding angles and proportional corresponding sides mean for similar figures.
- Prove two triangles similar with AA, SAS, or SSS and say what each criterion requires.
- Apply the similarity ratio $k$ to corresponding segments, perimeters, and areas ($k$, $k$, and $k^2$).
- Use shadow or mirror measurement to turn an unreachable distance into a proportion you can compute.

## Prerequisites

Prior chapter: [Logarithms: Turning Multiplication into Addition](04-logarithms.md).
This is chapter 5 in the path, difficulty intermediate, estimated reading time 17 minutes.
You can tell congruent triangles apart and know that cross-multiplying a proportion solves for the unknown. This chapter asks: what can two triangles with the same shape but different sizes do for you?

## Opening

Here is a widely told story. According to legend, Thales traveled to Egypt and, facing a tall tower, decided not to climb it. He planted a stick in the ground, waited for the right moment, measured two shadows, and worked out the tower's height.

> **Stop and Think**: Without climbing the tower or dropping a rope, can you measure its height standing on the ground? Answer from intuition before reading on.

One possible answer is "climb up and measure," and some decide right away "that cannot be done" because the height is out of reach. But the method in the story is to measure shadows: the tower and the stick stand on the same ground, and at the same moment the sunlight slants down and lays their shadows on the ground. A stable ratio appears between tower height and tower shadow, and between stick height and stick shadow.

**What did you just discover?** At the same moment, sunlight is parallel. The tower and the stick are both vertical. The two right triangles therefore have matching angles and the same shape. Same shape means corresponding sides are in proportion. The shadow lengths you can measure report the height you cannot.

What you just discovered, written mathematically, is:

$$\frac{\text{tower height}}{\text{tower shadow}}=\frac{\text{stick height}}{\text{stick shadow}}$$

If you forget this proportion, walk back through shadow measurement and rebuild it.

> Recall: In early math you solved proportions like $\frac{a}{b}=\frac{c}{d}$ by cross-multiplying. This whole chapter keeps using that move. The difference is that each segment in the proportion now has a shape behind it.

## Historical Context

The earliest proportional-measurement stories mix documented practice with legend, so the sources must be read carefully. The story of Thales measuring the tower must be written as "according to legend." This is an established fact in the history of mathematics. The earliest surviving source is the account of Hieronymus of Rhodes, preserved in Diogenes Laertius's *Lives of Eminent Philosophers* 1.27, which records the equal-shadow method — measuring when your shadow equals your height. Plutarch's *Banquet of the Seven Sages* 147a records another method, a proportion method: plant a stick at the end of the shadow, let the tower and the stick each form a triangle with the sun's rays, and tower height to stick height equals tower shadow to stick shadow. Pliny's *Natural History* 36.82 also records the equal-shadow method. Herodotus's works do not contain this story. Later popular accounts mostly add "according to legend" as a hedge. Note that Thales in the legend was using the idea of proportion. The sources do not say he invented or proved similar triangles.

The systematic theory of similarity had to wait for Euclid. Around 300 BCE, Euclid gave the definition, criteria, and proportion properties of similar polygons in Book VI of the *Elements*, organizing scattered proportion intuition into a complete argument — this is an established fact in the history of mathematics. Stewart (2015) also presents the proportion relationships of similar triangles as a necessary tool before entering trigonometry. In the East, Liu Hui in about 263 CE used the "repeated difference" method in *Sea Island Mathematical Manual* to measure island height, using the same idea of trading reachable shadows and sticks for unreachable heights.

```mermaid
timeline
    title A Brief History of Similarity Thinking
    c. 6th century BCE : Legend of Thales measuring height (per ancient sources)
    c. 300 BCE : Euclid, Elements Book VI, systematic treatment of similarity
    c. 263 CE : Liu Hui, Sea Island Mathematical Manual, repeated difference method
    2015 : Stewart, Precalculus, lists similarity as a prerequisite for trigonometry
```

## Core Concepts

### Similar Polygons Are Those with Equal Angles and Proportional Sides

Similar figures keep corresponding angles equal and corresponding sides in the same ratio. The four lengths in the shadow proportion pair up into ratios. Segments like these are called proportional segments. Extending this language from triangles to any polygon gives the definition of similar polygons: corresponding angles are equal, and corresponding sides are in proportion. When two figures are similar, the ratio of corresponding sides is called the similarity ratio, written $k$. Enlarging a photo, scaling a map, building a model — all do the same thing, only in different directions.

![Similar triangles measuring height](../../images/similar-triangles.svg)

Figure: Under parallel sunlight at the same moment, the tower and the stick form two similar triangles. Measuring the shadows lets you convert to height.

Written as a formula, $\triangle ABC$ is similar to $\triangle DEF$ means:

$$\frac{AB}{DE}=\frac{BC}{EF}=\frac{CA}{FD}=k$$

This $k$ is the dial for the whole chapter: when $k=1$ the two figures are the same size; when $k>1$ the left is enlarged; when $k<1$ the left is shrunk. This way of scaling a figure uniformly by the same factor is exactly what [scale thinking](../mental_models.md#scale-thinking-scale-thinking) (scale-thinking) looks like in geometry.

If you forget this similarity ratio, walk back through photo enlargement and rebuild it.

### Two Equal Angles Are Enough to Prove Two Triangles Similar

The definition requires checking all six conditions — corresponding angles and corresponding side ratios — but two equal angles already force the third. That makes the full checklist unnecessary. Can we check fewer things?

> **Stop and Think**: Two triangles. What is the minimum number of corresponding angles you need to know are equal to be sure they have the same shape? All three angles? Are two angles enough? Or do you need sides? Answer from intuition before reading on.

You might say "you have to check all three angles," and some insist "it must involve sides." But try drawing it and you will find: as soon as two corresponding angles are equal, the third must be equal too, because the angles in a triangle always add up to 180 degrees. Once the angles are fixed, making the sides longer or shorter only changes the size, not the shape.

**What did you just discover?** Shape lives in the angles. Sides only handle size. Two corresponding angles equal, and the triangles are similar. This is the AA criterion.

What you just discovered, written mathematically, is:

$$\angle A=\angle D,\ \angle B=\angle E \;\Rightarrow\; \triangle ABC \sim \triangle DEF$$

If you forget this criterion, walk back through "once the angles are fixed, the shape is fixed" and rebuild it.

The other two criteria step in when sides are needed: two sides in proportion with the included angle equal (SAS), or three sides in proportion (SSS). Note that the angle in SAS must be the angle between those two sides. SSS requires the three pairs of corresponding sides to be matched in order. Match the order wrong, and no proportion looks right.

### A Similarity Ratio Scales Perimeter by $k$ and Area by $k^2$

Knowing the similarity ratio $k$ tells you how every perimeter and area changes. With the ratio in hand, the next question is what it buys you.

> **Stop and Think**: Two similar triangles have similarity ratio 2. Each side of one is twice the other. What is the perimeter ratio? What is the area ratio? Answer from intuition before reading on.

You might blurt out "both are 2 times" because each side doubling sounds like everything doubles. The perimeter does double: three sides each multiplied by 2, then added, so the total is multiplied by 2. The area is different: the base is multiplied by 2, the height is multiplied by 2, and the area comes out $2 \times 2 = 4$ times.

**What did you just discover?** The similarity ratio $k$ applies to corresponding segments as a first power, to the perimeter as a first power, and to the area as a second power. The area ratio is not $k$, it is $k^2$.

What you just discovered, written mathematically, is:

$$\frac{C_1}{C_2}=k,\qquad \frac{S_1}{S_2}=k^2$$

If you forget the $k^2$ for area, walk back through "base and height each double" and rebuild it.

The same rule governs the medians, altitudes, and angle bisectors of a triangle — their ratios are all $k$ too. Reversing this relationship, you can read an actual engineering area from a drawing's length, as long as you first confirm the drawing and the real object are similar.

### The Golden Ratio Is a Special Proportional Division

The golden ratio is a special proportion that divides a segment so the whole relates to the longer part as the longer part relates to the shorter. Proportions can be asked in reverse in this way. This division gives a ratio of about 0.618, called the golden ratio. It is often mentioned in architecture, photography, and design. At its core, it is still a special proportion relationship. Knowing the method and the value is enough.

## Common Misconceptions

**Misconception 1: Looking alike means similar.**

Two figures that look alike may not satisfy equal corresponding angles and proportional corresponding sides. Judging by eye misses the side-ratio half of the condition. The reverse is also worth noting: congruence is not the opposite of similarity. Congruence is the special case $k=1$, so congruent triangles are always similar, but similar triangles are not always congruent. "Both rectangles" is also not enough. A rectangle 3 by 1 and a rectangle 6 by 2 are similar. A rectangle 3 by 1 and a rectangle 3 by 2 are not, because corresponding sides are not in proportion.

**Misconception 2: The area ratio equals the similarity ratio.**

Perimeter and area both change with the similarity ratio, but at different rates. At similarity ratio 3, the perimeter is 3 times, but the area is $3^2=9$ times. Writing the area ratio as 3 would give a huge error in materials. This kind of mistake shows up most when laying tiles, painting walls, or building models: you bought the right side length but too little area.

**Misconception 3: Two sides in proportion is enough to prove similarity.**

Knowing only two pairs of sides in proportion, with neither the third side nor any angle known, leaves the shape undetermined. This is the same reason SSA does not work in congruence. SAS requires the included angle. There is another subtler class of errors: when two triangles overlap, the correspondence is hard to see. Research has found that with separately placed figures, correct correspondence judgments exceed 90%, but with overlapping triangles they drop to about 50% (Biber, 2020). Drawing the two figures separately before working removes most of these errors. For more on how overlapping structures hide the real shape, see [Iceberg Model](../life/02-iceberg-model.md).

## Examples

**Example 1: Shadow measurement.**
At the same moment, a 1.5-meter stick casts a 2-meter shadow. The tower's shadow is 20 meters. Let the tower height be $h$. Using the opening proportion: $\dfrac{h}{20}=\dfrac{1.5}{2}$. Cross-multiply to get $h=15$. The tower is 15 meters tall. Two things must be confirmed before using this: the shadows were measured at the same moment, and the ground is level.

**Example 2: Mirror measurement.**
You stand 2 meters from a mirror. You back up until you can see the top of a tree in the mirror at 10 meters from the mirror. Your eyes are 1.5 meters above the ground. The angle of incidence equals the angle of reflection, so your eyes, the mirror, and the tree top form a pair of similar triangles. The similarity ratio is $10:2=5$. The tree height is $1.5 \times 5 = 7.5$ meters. This method measures height without shadows, using the same proportion.

**Example 3: Similarity ratio and area.**
Two similar floor plans. Every side of the second is 3 times the first. The perimeter ratio is 3. The area ratio is $3^2=9$. So the area marked on the second plan is 9 times the first. To cover the same ground, materials are calculated at 9 times, not 3 times. Source: Stewart (2015) example type.

## A Word from the Author

What is really hard about similarity is not setting up the proportion — anyone can cross-multiply. What is hard is finding the pair of same-shaped triangles in a tangled figure. Once you find them, which segment to measure and which is missing is arithmetic. Surveying, drafting, and model-making all do the same thing every day: trade what the hand cannot reach for what the hand can measure. Building the habit of first asking "which ones have the same shape" will dissolve many unreachable problems on the spot. For more on how to separate what you see from what is actually there, see [Seeking Truth from Facts](../philosophy/02-seek-truth-from-facts.md).

## Practical Takeaways

- Measuring height: plant a stick of known length, measure both shadows at the same moment, set up the proportion, and get the height.
- Measuring distance: use the equal-angle reflection to do mirror measurement, or use two sticks and line-of-sight blocking to calculate river width.
- Reading drawings: first confirm the scale as the similarity ratio. Drawing distance times $k$ gives actual distance. Area converts by $k^2$.
- Scaling images and models: sides multiply by $k$, perimeter by $k$, area by $k^2$. Do not use the same multiplier for all three.
- Dividing a segment at about 0.618 is the most common use of the golden ratio.

## Summary & Next Steps

Similarity turns one reachable shadow into a route to unreachable heights: proportional segments give ratios, equal angles plus proportional sides define similar polygons, AA, SAS, and SSS lower the verification cost, and the similarity ratio $k$ converts perimeter and area in one pass. Forgetting the formula is fine. Go back to the shadow measurement scene and the proportion will grow itself.

Similarity answers how proportions work when "the shape is the same," but it cannot give the exact length relationship between the three sides of a right triangle. Next, [The Pythagorean Theorem: Starting from the Diagonal](06-pythagorean-theorem.md) starts from the area relationship on grid paper and reinvents the Pythagorean theorem, also answering "why can 3, 4, 5 make a right angle." The whole chapter rebuilds concepts from the shadow experience, using the approach of [first principles](../mental_models.md#first-principles-first-principles) (first-principles).

## Stage Review: First Five Chapters Gathered

Reading this far, the first five chapters of the path have been strung into one line: from guessing probability, to judging with statistics, to the pair of inverse tools exponential and logarithm, and finally to using similarity to convert the unreachable into the reachable. Let us gather the key points of these five chapters. Where something does not hold together, follow the remediation route back to the prerequisite chapter.

<details>
<summary>Core points</summary>

1. Probability ([01](01-probability-intuition.md)): Frequency stabilizes only after many repetitions. A single result and the long-run proportion are two different things. Guess first, then verify is the move of this chapter.
2. Statistics ([02](02-statistics-judgment.md)): The average gets pulled by extreme values. Before drawing conclusions, look at the distribution and how the sample was chosen.
3. Exponential ([03](03-exponential-growth.md)): Repeated multiplication makes things grow faster and faster. The rhythm of doubling is worth watching more than the current size.
4. Logarithm ([04](04-logarithms.md)): Logarithm compresses multiplication into addition. It asks "how many rounds" and is the inverse of exponential.
5. Similarity (this chapter): Same shape means corresponding sides are in proportion. The similarity ratio $k$ governs perimeter; area needs the square. Shadow measurement is its most直观 use.

</details>

### Comprehensive Self-Check

1. You flip a coin 10 times and get 7 heads. Can you conclude the coin is biased? What should you do next?
2. A dataset has one extreme large value mixed in. Which resists interference better, the average or the median?
3. $2^{10}$ and $2^{20}$: using logarithms, how do you quickly say how many times bigger the second is than the first?
4. Two similar triangles have similarity ratio 4. What are the perimeter ratio and the area ratio?
5. When measuring height from shadows, if you forget the "same moment" condition, which step breaks down and why?

### Three Retrieval Hooks

For each core concept, pull recall from all three directions; if one fails, return to that chapter and redo its self-check.

| Concept | Simplest case | Fundamental invariant or model | Another context |
|---------|---------------|--------------------------------|-----------------|
| Probability | Flip a coin 10 times, get 7 heads | Frequency stabilizes only after many repetitions | In statistics, look at distribution before drawing conclusions |
| Statistics | One extreme value pulls the average | How the sample was chosen matters more than the conclusion | In exponential growth, the doubling rhythm matters more than current size |
| Exponential | $2^{10}$ to $2^{20}$ | Repeated multiplication makes things grow faster and faster | Logarithm asks "how many rounds of multiplication" |
| Logarithm | $\log_2(2^{20}/2^{10})=10$ | Compresses multiplication into addition, inverse of exponential | In similarity, cross-multiply proportions to solve for unknowns |
| Similarity | Measure tower height from shadows at the same moment | Same shape means corresponding sides are in proportion | Reading blueprints, convert area by $k^2$ |

### Mastery Criteria

- Without notes, you can say one sentence about each of the five chapters in your own words and explain how they connect.
- You can re-derive the key formulas, including at least the logarithm multiplication rule and the similarity area ratio $k^2$.
- You can give a new example, such as using similarity to solve an unreachable measurement problem in your own life.

### Remediation Route

Remediate the ring that is stuck. Do not push forward blindly: if your intuition about proportion and probability is not solid, return to [01-probability-intuition.md](01-probability-intuition.md) and [02-statistics-judgment.md](02-statistics-judgment.md) to rebuild the "guess first, then verify" move. If doubling and magnitude conversion are not familiar, the remediation route goes through [03-exponential-growth.md](03-exponential-growth.md) and [04-logarithms.md](04-logarithms.md). Only when the first four chapters are smooth will this chapter's proportions come out right. The remediation order is always front to back. Return to the chapter where you are stuck, redo its self-check, and only move on when you pass. For a structured approach to reviewing your own progress, see [After Action Review](../life/04-after-action-review.md).

## Reinvent It Yourself

Close the book. Try to answer the questions below. Do not chase a perfect answer. Write your own version first, then compare with the reference points.

1. In one sentence, explain: why does shadow measurement work? What two conditions does it depend on?
2. What do the three similarity criteria AA, SAS, and SSS each require? Why must SAS use the included angle?
3. When the similarity ratio is 5, what are the perimeter ratio and the area ratio? Write out the reasoning.
4. Is the statement "all rectangles are similar" true? Give a counterexample.
5. Give a real-life example other than shadow measurement that shows how you convert an unreachable distance into a reachable proportion.

**Try a new case** On a map with uniform scale, 6 cm represents 15 km. Two villages are 9 cm apart on the map. Is the actual distance 18 km? Explain. Before checking, rate your confidence.

<details>
<summary>Reference points</summary>

1. At the same moment, sunlight is parallel and objects are vertical to the ground. The two right triangles have matching corresponding angles and proportional corresponding sides. The conditions are same moment and level ground.
2. AA requires two corresponding angles equal. SAS requires two sides in proportion with the included angle equal. SSS requires three sides in proportion. Only the included angle determines the shape the two sides open up. With a non-included angle, the shape is not fixed.
3. Perimeter ratio 5, area ratio $5^2=25$. Perimeter is the sum of all sides each multiplied by 5. Area is base and height each multiplied by 5.
4. No. A rectangle 3 by 1 and a rectangle 3 by 2 do not have corresponding sides in proportion. The shapes are different, so they are not similar.
5. Example: use mirror reflection to measure building height, or use a map scale to convert to actual distance. The idea is the same: find a pair of similar figures and set up a proportion.

**Check and retry** Each centimeter stands for 15 ÷ 6 = 2.5 km. Nine represent 22.5 km. The estimate adds three centimeters as three kilometers. Revisit corresponding lengths and try 4 cm. It gives 10 km.

</details>

---

**Thinking moves you practiced in this chapter**: Guess first, then verify + return to experience

Double both dimensions of a rectangular photo. How many originals cover the enlarged print?

---

When you are ready, mark your progress in your copy of the [learning checklist](../learning_path.md). If you are stuck, follow the prerequisite chain back and review, then come back.
