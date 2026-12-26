---
title: "Circles: Why Wheels Are Round"
path: math
lang: en
difficulty: intermediate
order: 7
prerequisites:
  - "06-pythagorean-theorem.md"
estimated_read_minutes: 20
concepts:
  - circles-pi-arc-sector
assessment_points:
  - explain-circle-relationships
models:
  - first-principles
  - compounding
values:
  - curiosity
  - long-termism
self_check: true
misconceptions:
  - "Arc length and chord length are the same thing"
  - "pi r squared is the circumference, 2 pi r is the area"
  - "In the perpendicular-to-chord theorem, radius, distance-to-chord, and half-chord can go in any slot"
sources:
  - "Liu Hui, Commentary on the Nine Chapters on the Mathematical Art (c. 263 CE)"
  - "Book of Sui, Treatise on Music and Calendar (records Zu Chongzhi's pi)"
  - "Stewart, Precalculus: Mathematics for Calculus (2015)"
---

# Circles: Why Wheels Are Round

## Who This Is For

You can already use the Pythagorean theorem to find the hypotenuse of a right triangle and have verified the area relationship on grid paper. This chapter switches to a different figure — the circle you have been drawing since you were small. If you remember the circumference and area formulas you learned in early math, you can follow everything. The rest will grow from a everyday scene.

## What You Will Learn

By the end of this chapter, you will be able to rebuild a circle's formulas from its center-and-distance definition and solve arc, sector, chord, and tangent problems.

- Explain what center, radius, diameter, chord, and arc mean and how they follow from one definition.
- Show why $\pi$ is the constant ratio of circumference to diameter, and tell $2\pi r$ from $\pi r^2$.
- Use the central angle to calculate arc length and sector area.
- Use the perpendicular-to-chord and inscribed-angle theorems to recover missing lengths and angles.
- Tell a point's or line's position relative to a circle, including when a line is tangent.

## Prerequisites

Prior chapter: [The Pythagorean Theorem: Starting from the Diagonal](06-pythagorean-theorem.md).
This is chapter 7 in the path, difficulty intermediate, estimated reading time 20 minutes.
You have calculated circumference and area of circles in early math, memorized $\pi\approx3.14$, and know the diameter is twice the radius. This chapter asks: where does this 3.14 really come from, why can no circle escape it, and how do you use it to work out the length and area of curves?

## Opening

A bicycle rides smoothly on a level road. You can barely feel any up-and-down bumping. You have probably not thought about it, but this smoothness comes from the shape.

> **Stop and Think**: Replace the bicycle wheels with squares. Push it one full turn on the same level road. What happens to the body? Answer from intuition before reading on.

You might answer "bumpy all the way." Each time a corner of the square wheel comes around, it lifts the axle up and drops it down again. This guess is right on a level road. But you may have seen those display stands with wave-shaped grooves cut into them — square wheels roll smoothly on those. The key is not the shape of the wheel itself, but whether, on the given road, the distance from the rim to the axle stays the same throughout.

**What did you just discover?** The round wheel keeps the body smooth because every point on the rim is the same distance from the axle. This distance is called the radius. The position of the axle is called the center. When the distance does not change, the axle height does not change, and the body stays steady.

> Recall: Last chapter you used the Pythagorean theorem to find the hypotenuse of a right triangle. This chapter uses it again, only the right triangle gets hidden inside the circle, letting you work back from a chord to the radius.

Turning "same distance from the center" around as a definition, the circle is clear. Following it down, you will first meet a constant shared by all circles, then discover that arc length and sector area are the constant divided into portions by angle.

## Historical Context

The human history of measuring circles is, at its core, a history of approximating $\pi$. Around 250 BCE, Archimedes used a clever squeezing method in *Measurement of a Circle*, Proposition 3: draw a regular 96-sided polygon inside the circle and a regular 96-sided polygon outside it. Squeezing from both sides gives 223/71 < $\pi$ < 22/7. This argument is an established fact, checkable in surviving texts. At the same time, remember that Archimedes himself did not write the symbol $\pi$. The symbol was introduced only in the 18th century.

About five centuries later, Liu Hui invented the "circle-cutting method" in his *Commentary on the Nine Chapters on the Mathematical Art* (c. 263 CE). He left a famous sentence: "The finer you cut, the less is lost. Cut and cut again until it cannot be cut further, and it merges with the circle and nothing is lost." Starting from a regular hexagon, he kept doubling the sides and calculated the Hui ratio 157/50, that is, 3.14. The more the circle is cut, the more it resembles a polygon. The perimeter and area of the polygon can both be calculated. Squeezing the two together, the circle falls into your hands.

Zu Chongzhi (born 429, died 500) of the Southern and Northern Dynasties pushed the precision to a new height. The *Book of Sui, Treatise on Music and Calendar* records the result 3.1415926 < $\pi$ < 3.1415927, along with the dense ratio 355/113 and the approximate ratio 22/7. This is the earliest surviving record accurate to seven decimal places. Europe did not reach comparable precision again until the 15th to 16th centuries. As for how large a polygon Zu Chongzhi actually used, the *Book of Sui* does not record the number of sides. Later scholars have estimated the possible scale using the circle-cutting method. That is later inference, not the original history.

```mermaid
timeline
    title A Brief History of Exploring Pi
    c. 250 BCE : Archimedes squeezes with 96-gons to bound 223/71 and 22/7
    c. 263 CE : Liu Hui's circle-cutting method and Hui ratio 157/50
    5th century : Zu Chongzhi's dense ratio 355/113 and seven-decimal interval
    15th–16th century : Europe reaches comparable precision again
    18th century : The symbol pi is introduced
```

The tools changed many times, but the idea never did: use straight-sided figures you can calculate to squeeze around a curve you cannot measure. The finer you cut, the narrower the gap, the smaller the error. This thread of approximation grows into the integral in chapter 13.

## Core Concepts

### Every Circle Is Fixed by Its Center and Radius

A circle is the set of points at a fixed distance from one fixed point, and that single definition names its parts. That fixed point is the center, usually called O. The fixed distance is the radius, called $r$. A diameter is a segment that passes through the center with both ends on the circle. Its length is twice the radius, and it is the longest chord in the circle.

A segment connecting any two points on the circle is called a chord. The curved part between the two points is called an arc. The arc is curved; the chord is straight. The same arc can be divided into a major arc and a minor arc depending on direction. These five words are the parts for this chapter. Every theorem that follows takes them as input.

![Circle and pi](../../images/circle-pi.svg)

Figure: Radius, diameter, and circumference. The distance the diameter travels in one full roll on a level road is the circumference.

### The Circumference-to-Diameter Ratio Is the Same for Every Circle

The ratio of a circle's circumference to its diameter is the same number $\pi$ for every circle, regardless of size. To see that ratio, the most direct way is to let the wheel speak for itself.

> **Stop and Think**: Let the wheel roll one full turn on a level road. How many times the diameter is the distance traveled? Write down a number from your gut before reading on.

People who guess 2 treat the diameter as two radii laid side by side. People who guess 4 are probably thinking of a square. Take several wheels of different sizes, roll each one full turn, and divide. The answer settles steadily a little past 3. Change the wheel, and the ratio does not move.

**What did you just discover?** Circumference divided by diameter gives the same number for any circle. This number is $\pi$. It is not an approximation someone measured. It is a proportion constant built into the shape of a circle. 3.14 is its two-decimal form.

With circumference in hand, area follows. You might ask: the circle has no corners, how does length times width apply? Cut the circle along radii into many thin sectors. Lay them alternating up and down. You get an approximate rectangle. Its length is close to half the circumference $\pi r$, its width is close to the radius $r$, and the area multiplied out is $\pi r^2$. There is a second way to cut the same area: slice the circle into concentric thin rings, accumulating from inside out. This way of speaking grows into the integral in chapter 13.

**What did you just discover?** The rearrangement only changed the shape, not the area. The finer you make the curve-straightening, the more the rearranged figure looks like a rectangle, and the closer the length and width get to $\pi r$ and $r$.

What you just discovered, written mathematically, is:

$$C = 2\pi r, \qquad S = \pi r^2$$

The circumference formula governs how far one full trip goes. The area formula governs how much material it takes to cover. One is first power, the other second power.

If you forget these two formulas, walk back through measuring the circle and rebuild them.

### Arc Length and Sector Area Are Proportional to the Central Angle

For a fixed radius, arc length and sector area both grow in proportion to the central angle. When you cut a pizza, one cut gives you a sector: two radii holding an arc, with the angle between them called the central angle. The same pizza, cut differently, gives pieces of different sizes. What decides the size is exactly this angle.

Try it: a 72° piece and a 144° piece — how many times bigger is the second? The radius has not changed. The angle doubled, the arc length doubled, and the area doubled too. Whatever fraction of a full turn the angle takes, the arc length and sector area take the same fraction of the whole circle.

**What did you just discover?** With the radius fixed, arc length and sector area are both proportional to the central angle. The central angle is the dial that distributes circumference and area by proportion.

A clock hand demonstrates this proportion even more directly. The minute hand sweeps 15 minutes and turns 90°. The arc the tip travels is exactly one quarter of the circumference. Sweep 30 minutes and it turns 180°, covering a half circle. Multiply the angle, multiply the arc.

What you just discovered, written mathematically, is:

$$l = \frac{n\pi r}{180}, \qquad S = \frac{n\pi r^2}{360} = \frac{1}{2}lr$$

Here $n$ is the central angle in degrees. $S=\frac{1}{2}lr$ is another way to calculate the same area. When you know the arc length, it is faster.

If you forget these two formulas, walk back through cutting the pizza and rebuild them.

### An Inscribed Angle Is Half the Central Angle on the Same Arc

An inscribed angle is always half the central angle that subtends the same arc. An angle with its vertex at the center is a central angle. An angle with its vertex on the circle and both sides intersecting the circle is an inscribed angle. The same arc can face one central angle or countless inscribed angles. Between these two kinds of angles lies the most-used relationship in this chapter.

On a clock face, take an arc AB. The central angle is $\angle AOB$. Pick any point C on the arc. The inscribed angle is $\angle ACB$. Move C along the arc, measure a few positions, and you will find the angle does not budge. It is always half the central angle.

**What did you just discover?** Inscribed angles subtended by the same arc are all equal, and each equals half the central angle subtended by that arc. Moving the vertex along the arc changes only the position of the angle, not its size.

What you just discovered, written mathematically, is:

$$\angle ACB = \frac{1}{2}\angle AOB$$

If you forget this theorem, walk back to the same arc on the clock face and rebuild it.

The corollaries of this theorem show up more often in problems: the inscribed angle subtended by a semicircle is a right angle. In reverse, a 90° inscribed angle must subtend a diameter. A quadrilateral inscribed in a circle has opposite angles that add to 180°, because the two arcs they face add up to the whole circle. In the same circle or equal circles, there is another linked set: equal central angles face equal arcs and equal chords. Know one, deduce the other two.

### A Radius Perpendicular to a Chord Bisects the Chord and Its Arc

A diameter perpendicular to a chord bisects both the chord and the two arcs it subtends, which lets you reconstruct an entire circle from a remnant of an arc. A broken arch bridge, a chipped disk — what is left is only an arc. Use the perpendicular-to-chord theorem to rebuild the whole circle.

> **Stop and Think**: An arch bridge has only a chord and a sagitta left. Can you work out the radius of its circle? Answer from intuition before reading on.

You might get stuck at the same place: neither the chord nor the sagitta is the radius, so how do you connect them to the radius? Draw a perpendicular from the center to the chord. The foot bisects the chord. The center, the foot, and one end of the chord form a right triangle. The radius is exactly the hypotenuse.

**What did you just discover?** The perpendicular-to-chord theorem translates a length problem on the circle into a right triangle problem, and the right triangle is exactly the home turf of the Pythagorean theorem from the last chapter.

Let the chord length be $2a$, the distance from the center to the chord be $d$, and the radius be $r$. What you just discovered, written mathematically, is:

$$r^2 = d^2 + a^2$$

The roles of the three sides are fixed. The hypotenuse is always the radius. The two legs are the distance-to-chord and the half-chord.

If you forget this relationship, walk back through the arch bridge measurement and rebuild it.

### A Point's or Line's Distance from the Center Determines Its Relation to the Circle

A point's distance from the center, compared with the radius, tells whether it lies inside, on, or outside the circle. The circle divides the plane into three regions: inside, on, and outside. To tell which region a point falls in, compare its distance $d$ to the center with the radius $r$. When $d < r$, the point is inside. When $d = r$, the point is on the circle. When $d > r$, the point is outside.

Replace the point with a line and the same comparison works. When the distance from the center to the line is less than the radius, the line intersects the circle. When it equals the radius, the line is tangent. When it is greater, the line is separate. The tangent line has exactly one point in common with the circle.

To prove a line is a tangent, the textbook gives two paths: prove the distance from the center to the line equals the radius, or prove the line passes through the outer end of a radius and is perpendicular to that radius. In reverse, the tangent property is equally sharp: the tangent is perpendicular to the radius at the tangent point, and the distance from the center to the tangent equals the radius. When facing a tangent problem, first draw the radius through the tangent point. This auxiliary line almost always brings out the right triangle.

From a point outside the circle, draw two tangents. The tangent length theorem says the two lengths are equal. Knowing this and using it to check is enough. Regular polygons also tie to the circle. Every vertex of a regular polygon lies on the same circle. The distance from the center to each side, the half-side, and the radius again form a right triangle — the same model as the perpendicular-to-chord theorem.

The lateral surface of a cone, unfolded, is a sector. The base radius and the slant height set the sector's radius and arc length. The lateral area $\pi rl$ still uses this chapter's old method of dividing by angle.

## Common Misconceptions

**Misconception 1: Arc length and chord length are the same thing.**

Both share the same endpoints. One follows the curve around the circle; the other goes straight. So the arc length of the same arc is always greater than the chord length. A semicircle shows it best: the semicircular arc is $\pi r$, the corresponding chord is the diameter $2r$, a big difference. Use arc length when calculating travel distance. Use chord length when measuring straight-line span. First ask whether you want the curved one or the straight one.

**Misconception 2: $\pi r^2$ is the circumference, $2\pi r$ is the area.**

Both formulas have $\pi$ and $r$, and mixing them up is common. Look at the units to tell them apart on the spot. $2\pi r$ has units of length — it tells you how far one full trip goes. $\pi r^2$ has units of area — it tells you how much material it takes to cover. A circle with radius 2 meters has circumference about 12.6 meters and area about 12.6 square meters. The numbers being close is coincidence. The meanings are completely different.

**Misconception 3: In the perpendicular-to-chord theorem, radius, distance-to-chord, and half-chord can go in any slot.**

The positions of the three sides in the right triangle are fixed: the radius is always the hypotenuse, and the distance-to-chord and half-chord each take one leg. The most typical mistake is treating the distance-to-chord as the hypotenuse, or using the whole chord instead of the half-chord. Before writing the equation, draw the figure first. Mark the center, the foot, and the right-angle symbol. Put each length in its place, and the slot mix-ups drop away.

## Examples

**Example 1: Cutting a slice of pizza.**
A pizza with radius 12 cm. Cut a piece with central angle 72°. Arc length $l = 72 \times \pi \times 12 / 180 = 4.8\pi \approx 15.1$ cm. Area $S = 72 \times \pi \times 144 / 360 = 28.8\pi \approx 90.5$ square cm. 72° is exactly one fifth of the full circle. Both answers can be checked by first working out one fifth by mouth, then verifying with the formula.

**Example 2: Clock face and wheel.**
The minute hand is 2 cm long. From 12 to 3 it turns 90°. The distance the tip travels is one quarter of the circumference, which is $\pi \approx 3.14$ cm. Switch to a bicycle wheel: a wheel with radius 35 cm rolls one full turn and moves forward about 220 cm. Riding 1 km takes about 455 turns. The same arc length and circumference calculations, applied to a different scene.

**Example 3: Reconstructing a broken disk.**
A circular arch bridge has span (chord length) 40 meters and rise (distance from the arc top to the chord midpoint) 8 meters. Find the radius of the main arch's circle. The half-chord is 20 meters. The distance from the center to the chord equals the radius minus the rise, so $d = r - 8$. Substituting into $r^2 = d^2 + a^2$ gives $r^2 = (r-8)^2 + 20^2$. Expanding, $16r = 464$, so $r = 29$ meters. Source: Stewart (2015) example type. For more on how to reconstruct a whole from broken pieces, see [Iceberg Model](../life/02-iceberg-model.md).

## A Word from the Author

The circle is probably the most-used shape by humans. The reason is not romantic. It is because it is the same length in every direction. Wheels, gears, clock faces, and arch bridges choose the circle not because it looks nice, but because the constraint "same distance from the center everywhere" happens to match the need. When you later ask "why is this design this way," you can follow the same path: first find the constraint it must satisfy, then see which shape meets it. The answer often hides in the constraint.

## Practical Takeaways

- Estimating distance: know the wheel diameter, multiply by 3.14 to get the circumference. Multiply the circumference by the number of turns to get the distance traveled. The odometer behind the dashboard is this multiplication.
- Dividing materials: cut a round board by central angle proportion. First calculate the sector area, then multiply by the proportion. Faster than weighing to estimate.
- Measuring a broken arc: measure the chord length and the rise, then work back to the radius. Archaeological restoration and engineering layout both use this trick.
- Avoiding mix-ups: when you see a formula with $r$, first check the units. First power or second power? Then $2\pi r$ and $\pi r^2$ will not get swapped.
- Breaking down regular polygons: a regular hexagon can be cut into six equilateral triangles, or you can use the edge-to-center distance with the perpendicular-to-chord theorem. Two paths lead to the same answer.

## Summary & Next Steps

A wheel's steady ride comes from one constraint — the same distance from the center — and that constraint produces every circle formula in the chapter. This chapter started from "why does a round wheel keep the body steady on a level road," derived the definition of a circle, measured the ratio of circumference to diameter $\pi$, divided $\pi$ by central angle to get arc length and sector area formulas, and finally used the perpendicular-to-chord theorem to reconstruct the whole circle from a remnant of an arc. The three misconceptions (arc length as chord length, the two formulas swapped, the perpendicular-to-chord sides in the wrong slots) were each taken apart above. When you forget a formula, going back to the matching scene and walking through it again is the fastest fix.

You have already used accumulation once when measuring area: cutting the circle into concentric thin rings and stacking them from inside out. This move grows into the integral in [Calculus and Accumulation](13-calculus-accumulation.md). It is the same idea as small increments stacked repeatedly in [compounding](../mental_models.md#compounding-compounding-and-accumulation) (compounding). The whole chapter pushed from the constraint "same distance from the center" all the way to every formula, following the path of [first principles](../mental_models.md#first-principles-first-principles) (first-principles). For a broader look at how feedback and accumulation shape systems, see [Systems Beauty](../nature/01-systems-beauty.md).

Next, [Rotation and Projection](08-rotation-projection.md) takes this set of figures and turns them around to see from another angle: the three elements of rotation, central symmetry, and three-view drawings all take the circles and angles you know from this chapter as reference.

## Reinvent It Yourself

Close the book. Try to answer the questions below. Do not chase a perfect answer. Write your own version first, then compare with the reference points.

1. In one sentence, explain: why are wheels round? What does this statement depend on?
2. Without looking at the book, write the circumference formula and the area formula for a circle, and state the units of each.
3. A sector with radius 10 cm and central angle 60°. What are the arc length and the area?
4. An arc has chord length 24 cm and sagitta 4 cm. What is the radius of the circle? Draw a figure and label the three sides.
5. What is the inscribed angle subtended by a diameter? Why? What relationship do opposite angles of an inscribed quadrilateral have?

<details>
<summary>Reference points</summary>

1. On a level road, the distance from the rim to the axle is the same everywhere, so the axle height does not change. The premise is a level road. A square wheel can also ride smoothly on a specially grooved road.
2. $C=2\pi r$, units are length. $S=\pi r^2$, units are area. Different units keep them from being swapped.
3. $l=\frac{60 \times \pi \times 10}{180}=\frac{10\pi}{3}\approx 10.5$ cm. $S=\frac{60 \times \pi \times 100}{360}=\frac{50\pi}{3}\approx 52.4$ square cm.
4. Half-chord 12, distance-to-chord $r-4$. From $r^2=12^2+(r-4)^2$ we get $r=20$ cm.
5. 90°, because the inscribed angle subtended by a semicircle is a right angle. Opposite angles of an inscribed quadrilateral add to 180°. The two arcs they face add up to the whole circle. Taking half of each and adding gives 180°.

</details>

---

**Thinking moves you practiced in this chapter**: Guess first, then verify + push to the extreme

You guessed a square wheel would bump on a level road, then verified with "same distance from the center." Cutting the circle finer and finer, pushing to the limit, $\pi$ and the area surfaced on their own.

---

When you are ready, mark your progress in your copy of the [learning checklist](../learning_path.md). If you are stuck, follow the prerequisite chain back and review, then come back.
