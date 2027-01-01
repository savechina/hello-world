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
  - "MIT OpenCourseWare, 18.100B Real Analysis, Lecture 5 (2025), pp. 2, 5. https://ocw.mit.edu/courses/18-100b-real-analysis-spring-2025/mit18_100b_s25_lec05.pdf#page=2"
  - "Euclid, Elements III.3. https://mathcs.clarku.edu/~djoyce/elements/bookIII/propIII3.html"
  - "Euclid, Elements III.20–22, 26–29 and 31. https://mathcs.clarku.edu/~djoyce/elements/bookIII/bookIII.html"
  - "MacTutor, A chronology of pi, entry 16. https://mathshistory.st-andrews.ac.uk/HistTopics/Pi_chronology/"
  - "MacTutor, Al-Kashi, Treatise on the Circumference. https://mathshistory.st-andrews.ac.uk/Biographies/Al-Kashi/"
  - "MacTutor, Earliest Uses of Symbols for Constants, pi. https://mathshistory.st-andrews.ac.uk/Miller/mathsym/constants/"
  - "《隋书》卷十六，律历志，祖冲之。 https://zh.wikisource.org/zh-hans/%E9%9A%8B%E6%9B%B8/%E5%8D%B716"
  - "E. W. Hobson, Squaring the Circle, historical survey. https://mathshistory.st-andrews.ac.uk/Publications/Hobson_circle.pdf"
  - "刘徽，《九章算术注》圆田术，割圆术。 https://zh.wikisource.org/zh-hans/%E5%8A%89%E5%BE%BD%E5%89%B2%E5%9C%93%E8%A1%93"
  - "Archimedes, Measurement of a Circle, Proposition 1, trans. Heath. https://people.math.harvard.edu/archive/archimedes09/pdf/Heath-DC.pdf"
  - "MacTutor, Archimedes and numerical analysis, Measurement of the Circle I and III. https://mathshistory.st-andrews.ac.uk/HistTopics/Archimedes_num_an/"
  - "Macalester College, A Square Wheel, or The Ultimate Flat Tire. https://www.macalester.edu/mscs/multimedia/squarewheeledbike/squarewheelbike/"
  - "Liu Hui, Commentary on the Nine Chapters on the Mathematical Art (c. 263 CE)"
  - "Book of Sui, Treatise on Music and Calendar (records Zu Chongzhi's pi)"
  - "Stewart, Precalculus: Mathematics for Calculus (2015)"
---

# Circles: Why Wheels Are Round

## Who This Is For

If you can find the sides of a right triangle, try this. Cover the circle formulas and look for the triangles hidden in a wheel.

## What You Will Learn

You will use a measurement to make a prediction, explain the area formula and recover a circle from an arc.

<details><summary>After measuring, check the formulas and constructions</summary>

- Explain what center, radius, diameter, chord, and arc mean and how they follow from one definition.
- Show why $\pi$ is the constant ratio of circumference to diameter, and tell $2\pi r$ from $\pi r^2$.
- Use the central angle to calculate arc length and sector area.
- Use the perpendicular-to-chord and inscribed-angle theorems to recover missing lengths and angles.
- Tell a point's or line's position relative to a circle, including when a line is tangent.

</details>

## Prerequisites

Prior chapter: [The Pythagorean Theorem: Starting from the Diagonal](06-pythagorean-theorem.md).
Chapter 7 of 14 is at the intermediate level. Estimated reading time: 20 minutes.
In a square of side 2, how far is the center from a side? From a corner?

## Opening

Stand a rigid 2 cm square on a level table. Mark its center as the axle.

> **Stop and Think**: Tip it slowly. How high is the axle over a flat side? Over a corner? Can you keep it level?

The axle starts 1 cm high. A corner lies 1 cm across and 1 cm down from it, half a diagonal away. Turning 45° raises the axle to $\sqrt{1^2+1^2}=\sqrt2$ cm, up about 0.41 cm.

**What did you just discover?** Cut around the axle at a constant distance of 1 cm. On level ground this rigid wheel touches directly below its center. The axle stays one radius high, the distance from center to rim.

> Recall: Last chapter you used the Pythagorean theorem to find the hypotenuse of a right triangle. This chapter uses it again, only the right triangle gets hidden inside the circle, letting you work back from a chord to the radius.

Change the road instead. In 1997 Stan Wagon and Loren Kellen built a square-wheeled bike. A hanging chain traces a catenary. Inverted sections of that curve, sized for the wheels, let the bike roll smoothly.

## Historical Context

Straight edges can bound curved lengths. Around 250 BCE Archimedes used inner and outer regular polygons of 96 sides. The two bounds in *Measurement of a Circle*, Proposition 3, are an established fact. In modern notation, $223/71<\pi<22/7$. William Jones used π for this ratio in 1706.

Around 263 CE Liu Hui’s commentary on the *Nine Chapters* starts with a regular hexagon and doubles the sides repeatedly. As he explains, finer cuts leave less area out.

<a id="liu-ratios"></a>In Liu Hui’s example, a disk 20 *cun* across fits a square of side 20 *cun*. A *cun* measures length. Dropping the fraction from the 192-sided polygon’s area gave 314 square *cun*. He estimated the circumference at 62.8 *cun*.

Restore two missing denominators. Circumference divided by diameter gives 157/□. Disk area divided by square area gives 157/△. Which denominator must exceed 157?

<details><summary>Look at the corners</summary>

The disk misses four corners. Its area ratio is below 1. The square covers 20 × 20 = 400 square *cun*. Halve both terms of 314/400 to get 157/200.

For lengths, 62.8 ÷ 20 gives 628/200 after multiplying both terms by 10. Divide both by 4. His familiar ratio 157/50 gives 3.14. Liu Hui notes it is low.

</details>

The *Book of Sui* records fifth-century bounds by Zu Chongzhi. In decimals, $3.1415926<\pi<3.1415927$. It also lists 355/113 and 22/7, without a polygon side count. Divide 355 by 113. The result, about 3.14159292, lies slightly above the upper bound. A convenient fraction and a guaranteed interval do different jobs.

```mermaid
timeline
    title A Brief History of Exploring Pi
    c. 250 BCE : Archimedes uses two 96-gons for lower and upper bounds
    c. 263 CE : Liu Hui's circle-cutting method and Hui ratio 157/50
    5th century : Zu Chongzhi's fraction 355/113 and bounds
    15th century : Al-Kashi computes twice pi
    1593 : Viète’s estimate
    1706 : Jones uses pi for the ratio
```

In the fifteenth century Al-Kashi expressed twice pi to sixteen decimal places. MacTutor lists 3.1415926536 for Viète in 1593. Which is closer to π, this or 355/113? Use Zu’s bounds.

<details><summary>Compare distances</summary>

Viète’s 3.1415926536 lies inside, so its error is below the interval’s width, 0.0000001. Add 0.0000002 to 3.1415927 to get 3.1415929.

Since 3.1415929 × 113 = 354.9999977 < 355, the fraction exceeds 3.1415927 by over 0.0000002. Viète’s estimate is closer.

</details>

## Core Concepts

### Every Circle Is Fixed by Its Center and Radius

In a plane, all points at a fixed positive distance $r$ from O form a circle. O is the center, $r$ the radius. Include the interior to get a disk.

Join two distinct points on the circle. The straight segment is a chord. A chord through O is a diameter of length $2r$. Any other chord is shorter than the two radii via O. Along the circle you get two arcs, minor and major, or two semicircles if the chord is a diameter.

![The clock shows a chord and an arc from 12 to 4. The arch has span 2a, and the center is distance d from the chord.](../../images/circle-pi.svg)

Compare the green chord AB and orange arc joining the same endpoints. Use a ruler and thread. Keep this diagram for the clock and arch.

### How far does a different wheel roll?

Mark the rim where it touches the ground. Roll without slipping until the mark touches again. Measure the distance.

> **Stop and Think**: Predict one turn’s travel for a wheel 10 cm across. Measure. What doubles at 20 cm?

Suppose you measure 31.4 and 62.8 cm. Divide each by its diameter. Both give 3.14. Got 31.5 instead? Check for slipping or a misplaced mark.

**What did you just discover?** Double the diameter and every length doubles, including the circumference. Any positive scale factor cancels in the ratio of circumference to diameter. Call that constant π. Rounded to two decimal places, it is 3.14.

Radius 2 cm gives diameter 4 cm and circumference $4\pi$ cm. Cut an even number of equal thin wedges. Alternate tips up and down. Each row of arcs takes half the circumference, $2\pi$ cm. Height approaches 2 cm, suggesting $2\pi\times2=4\pi$ square centimeters.

**One more step.** Multiply diameter $2r$ by π to get circumference $C=2\pi r$. The paper edges still curve. Can we prove the area equals half the circumference times the radius?

In the circle of radius 2, step off chords of length 2. Six equilateral triangles, each taking 60° at the center, form an inscribed hexagon. Bisect a base to get height $\sqrt{2^2-1^2}=\sqrt3$. Add the six bases to get perimeter 12. The area is $12\times\sqrt3/2=6\sqrt3$.

Enlarge the hexagon about the center until each side touches the circle. The height grows from $\sqrt3$ to 2. Multiply all lengths by $2/\sqrt3$. The new perimeter is $12\times2/\sqrt3$. Multiply by height 2 and divide by 2 for an outer area of about 13.86. Our guess of $4\pi$, about 12.57, lies between 10.39 and 13.86.

Keep doubling the number of sides. Both perimeters approach the circumference and both heights approach the radius. The disk area trapped between them must be $Cr/2$. Substitute $C=2\pi r$ and cancel 2 to get $\pi r^2$.

<details><summary>Why does the gap shrink to zero?</summary>

Can perimeters grow without bound? Two chords replacing one are longer together by the triangle inequality. Yet each chord is at most a horizontal step plus a vertical step between its ends.

Going around a convex polygon, horizontal travel is from leftmost to rightmost and back. Vertical travel works similarly. Total travel this way is twice the width plus twice the height, at most four diameters. An increasing sequence of real numbers bounded above has a limit.

Measure the circumference as the limit of inscribed regular polygon perimeters as we keep halving each arc. With $n$ sides and inner perimeter $p$, half a side is $p/(2n)$, at most $C/(2n)$. This gets arbitrarily small.

Join the center to the midpoint of each side. The common height $d$ satisfies $d^2=r^2-[p/(2n)]^2$. The part subtracted tends to zero, so $d$ approaches the positive radius $r$.

Scale by $r/d$ for an outer perimeter $pr/d$. As $p$ approaches $C$, the scale factor approaches 1. Both areas $pd/2$ and $(pr/d)r/2$ approach $Cr/2$. This limit means that enough sides can meet any positive error tolerance.

</details>

What you just discovered, written mathematically, is:

$$C = 2\pi r, \qquad S = \pi r^2$$

The circumference formula governs how far one full trip goes. The area formula governs how much material it takes to cover. One is first power, the other second power.

If you forget these two formulas, walk back through measuring the circle and rebuild them.

Did 314 and 62.8 come from independent measurements? Try recovering 62.8 from 314 and the diameter.

<details><summary>Trace the calculation</summary>

Area equals half the circumference times the radius. Divide 314 square *cun* by the radius, 10 *cun*. Double the resulting 31.4 *cun* to get 62.8 *cun*. Underestimating area underestimates circumference too.

Agreement helps check arithmetic. For independent evidence, measure a disk’s diameter and wrap thread around its rim. How thick is the thread? How closely can you match the ends? Can you distinguish 3.14 from 3.1416?

At exactly 1,000 mm across, predictions are 3,140 and 3,141.6 mm. Both fit a reading of 3,141 mm with 2 mm possible error. Allow for diameter error too.

</details>

### Arc Length and Sector Area Are Proportional to the Central Angle

Given one radial slit, cut from center to rim. Off-center slices needn’t be sectors.

For a fixed radius, arc length and sector area both grow in proportion to the central angle. When you cut a pizza, one cut gives you a sector: two radii holding an arc, with the angle between them called the central angle. The same pizza, cut differently, gives pieces of different sizes. What decides the size is exactly this angle.

Try it: a 72° piece and a 144° piece — how many times bigger is the second? The radius has not changed. The angle doubled, the arc length doubled, and the area doubled too. Whatever fraction of a full turn the angle takes, the arc length and sector area take the same fraction of the whole circle.

**One more step.** With the radius fixed, arc length and sector area are both proportional to the central angle. The central angle is the dial that distributes circumference and area by proportion.

A clock hand demonstrates this proportion even more directly. The minute hand sweeps 15 minutes and turns 90°. The arc the tip travels is exactly one quarter of the circumference. Sweep 30 minutes and it turns 180°, covering a half circle. Multiply the angle, multiply the arc.

On a clock of radius 2 cm, moving from 12 to 3 sweeps a quarter turn. This gives arc length $4\pi/4=\pi$ cm and area $4\pi/4=\pi$ square centimeters.

For $n$ degrees multiply circumference $2\pi r$ by $n/360$. Cancel 2 for $l=n\pi r/180$. Multiply area $\pi r^2$ by the fraction once. You get the same sector area as $l$ times $r/2$.

What you just discovered, written mathematically, is:

$$l = \frac{n\pi r}{180}, \qquad S = \frac{n\pi r^2}{360} = \frac{1}{2}lr$$

Here $n$ is the central angle in degrees. $S=\frac{1}{2}lr$ is another way to calculate the same area. When you know the arc length, it is faster.

If you forget these two formulas, walk back through cutting the pizza and rebuild them.

### Keep two marks fixed and move the observer

On the clock above, A marks 12, B marks 4 and O is the center. Clockwise from A to B, four steps of 30° give 120°. That leaves 240°.

> **Stop and Think**: Place C first at $C_1$ at 6, then at $C_2$ at 2. Draw CA and CB each time. Do you get the same angle?

At 6, CA passes through O. Triangle COB has two equal radii and a 60° angle at O. Each base angle is (180° − 60°) ÷ 2 = 60°. At 2, CO splits the angle into two such base angles, making 120°.

**What did you just discover?** An angle between two chords meeting at C on the circle is an inscribed angle. Trace the arc from A to B that **does not pass through C**. The arcs measure 120° and 240°, and the angles measure 60° and 120°.

Why half? Draw diameter CD through O. For A distinct from C and D, triangle COA has equal sides OC and OA. Its exterior angle AOD equals the sum of its two equal base angles. So angle ACD is half of angle AOD. Repeat for B. Add the two parts if CD lies inside the angle, or subtract the smaller from the larger if outside. If D is an endpoint, use the other part.

Try an outside case. With C at 5, D is at 11. Count clockwise steps from D to A and D to B. Find both angles. Add or subtract?

Arcs of 30° and 150° give angles of 15° and 75° at C. Both lie on the same side of CD. Subtract the overlap, 75° − 15° = 60°. Likewise 150° − 30° = 120° for the arc.

Let m be the degree measure of the arc that avoids C. In degrees, this gives

$$\angle ACB = m/2$$

If you forget this theorem, walk back to the same arc on the clock face and rebuild it.

A diameter cuts the circle into two 180° arcs, so an inscribed angle facing a diameter is 90°. Conversely, a 90° inscribed angle intercepts 180°, so the chord is a diameter. Opposite angles of an inscribed quadrilateral drawn in circular order intercept arcs totaling 360°, so their sum is 180°.

Compare minor arcs in the same circle or equal circles. Equal central angles let you align the centers and rotate the arcs and chords into coincidence. Equal chords give congruent triangles with two radii, so the angles match too. Why specify minor arcs?

### Recover the center of a broken arch

In the arch diagram, M is the midpoint of chord AB. The perpendicular rise $h$ to the crown is the sagitta.

> **Stop and Think**: A circular arch spans 24 m and rises 4 m. Sketch its center. How could these lengths give you the radius?

Take an arch smaller than a semicircle. Join the center to both endpoints and to M. You get two triangles with a shared side, equal radii and equal half-chords. They are congruent. Their angles at M are equal and sum to 180°, so each is a right angle.

**What did you just discover?** The unique perpendicular from the center bisects the chord. This is part of the perpendicular-to-chord theorem. Folding along this line matches the endpoints and halves each arc.

The half-chord is 12 m. Of the radius $r$ to the crown, 4 m lies above the chord, leaving $r-4$ below. By Pythagoras $12^2+(r-4)^2=r^2$. Expand to get $144+r^2-8r+16=r^2$. Subtract $r^2$ and add $8r$ to both sides. Now $160=8r$. Divide by 8 for a radius of 20 m. Check $12^2+16^2=400$.

Call the half-chord $a$, the center-to-chord distance $d$ and the radius $r$. Replace 12, 16 and 20 with these letters.

$$r^2 = d^2 + a^2$$

For a diameter, $d=0$ and the half-chord equals the radius. For an arch exceeding a semicircle, the center switches sides. Take the absolute value of $r-h$ for $d$.

If you forget this relationship, walk back through the arch bridge measurement and rebuild it.

### A Point's or Line's Distance from the Center Determines Its Relation to the Circle

Compare a point’s distance from the center with $r$. Less puts it inside, equality on the circle, more outside.

On a line the perpendicular foot is closest to the center. With radius 13 and distance 5, travel $\sqrt{169-25}=12$ either way to the circle. At 13 only the foot touches. Beyond 13 nothing touches.

At perpendicular distance $d$ the squared step is $r^2-d^2$. For $d<r$ there are two intersections. For $d>r$ no real step has a negative square. At $d=r$ there’s one contact. A tangent is perpendicular to the radius at contact, and conversely.

Tangents from P outside the circle touch at A and B. Both segments have squared length $OP^2-r^2$, so PA = PB.

In an inscribed regular polygon every side is a chord. The distance to a side, called the apothem, forms a right triangle with half a side and the radius.

Unroll a right circular cone of base radius 3 and slant height 5. The slant height runs straight from tip to rim. The sector radius is 5 and its arc length is $2\pi\times3=6\pi$. Its area is $6\pi\times5/2=15\pi$. For base radius $r$ and slant height $s$, the lateral area is $2\pi r\times s/2=\pi rs$.

## Common Misconceptions

**Misconception 1: Arc length and chord length are the same thing.**

Join two points. The chord goes straight, either curved arc is longer. For a semicircle compare $\pi r$ around the rim with $2r$ across. Which measures travel? Which measures span?

**Misconception 2: $\pi r^2$ is the circumference, $2\pi r$ is the area.**

At radius 2 m, circumference is $2\pi\times2=4\pi$ m and area $\pi\times2^2=4\pi$ square meters. Using 3.14 gives 12.56, about 12.6. The numbers match but the units differ. Try radius 3 m. Now it’s $6\pi$ m and $9\pi$ square meters.

**Misconception 3: In the perpendicular-to-chord theorem, radius, distance-to-chord, and half-chord can go in any slot.**

Mark the right angle first. Unless the chord is a diameter, the hypotenuse is the radius. The legs are the perpendicular distance and half the chord. Can the whole chord fit?

## Examples

**Example 1: Cutting a slice of pizza.**
A pizza with radius 12 cm. Cut a piece with central angle 72°. Arc length $l = 72 \times \pi \times 12 / 180 = 4.8\pi \approx 15.1$ cm. Area $S = 72 \times \pi \times 144 / 360 = 28.8\pi \approx 90.5$ square cm. 72° is exactly one fifth of the full circle. Check both by taking one fifth of the totals.

**Example 2. Clock and wheel.**
From 12 to 3 a 2 cm minute hand travels a quarter circle, $4\pi/4=\pi$ cm at the tip. A wheel of radius 35 cm, diameter 70 cm, rolls $70\pi$ cm per turn without slipping, about 220 cm. One kilometer is 1,000 × 100 = 100,000 cm. Divide by $70\pi$ for about 455 turns.

**Example 3. Recovering an arch.**
Span 40 m, rise 8 m. Use half the span to get $r^2=20^2+(r-8)^2=400+r^2-16r+64$. Cancel $r^2$ and add $16r$ to get $16r=464$. Divide by 16 for radius 29 m. Place the center 21 m below midspan. Check $20^2+21^2=29^2$.

## A Word from the Author

When I wonder why a design works, I change one condition. A round wheel with an off-center axle still jolts. A square wheel on a matching track can ride smoothly. A wheel designer and a road designer have different choices.

## Practical Takeaways

- Restore a disk. Ask a partner to draw part of a circle, mark three distinct points A, B and C in order, and hide the center. While you look away they can keep the arc from A to B or draw a small bulge in it. Have them cover that arc. Rebuild the circle from the three points alone. How far off would count as a miss? Set that limit before lifting the cover.
- Estimate travel by multiplying diameter by π and by turns. Divide a disk by multiplying total area by the angle fraction once. Which result needs squared units?
- Check the hexagon of radius 2 using six equilateral triangles, then the perimeter and apothem.

<details><summary>Which point can test the missing arc?</summary>

Intersect the perpendicular bisectors of AB and BC at O. They ensure OA = OB and OB = OC. Checking OC can catch drawing errors. Even the altered arc passes.

On transparent paper trace the arc AB of radius OA that avoids C. Overlay it on the uncovered curve. Where the gap looks largest, mark D on the original. Compare OD and OA. If they match, note the smallest gap you could measure. Bring A, B and C closer. How far can one pencil width shift your center?

</details>

## Summary & Next Steps

A level road and a centered axle explain the round wheel. Similarity gives a constant ratio. Polygons bound the area. For the arch, draw the radius, the perpendicular and half a chord.

Slice a disk into thin rings. Equal radial steps add more area farther out. Sum them in [Calculus and Accumulation](13-calculus-accumulation.md). Compare [compounding](../mental_models.md#compounding-compounding-and-accumulation). Each layer grows with circumference, without a fixed percentage gain on previous area. Deriving this from the center, radius and geometry uses [first principles](../mental_models.md#first-principles-first-principles).

<a id="ink-ring"></a>

Ink a ring with radii 1 and 2 cm. Multiply each circumference by the width, 1 cm. Which estimate is high? Which is low? Split the width equally. How much closer do two outer edges get?

<details><summary>Check the inked area and try thinner rings</summary>

Subtract the disks to get $4\pi-\pi=3\pi$ square centimeters. The inner edge gives $2\pi$, the outer $4\pi$. With two rings of width 0.5 cm the outer radii are 1.5 and 2. The sum is $(3\pi+4\pi)×0.5=3.5\pi$. The excess has halved.

For inner radius $r$ and width $h$, subtract areas to get $\pi[(r+h)^2-r^2]=2\pi rh+\pi h^2$. Using the outer edge gives $2\pi(r+h)h=2\pi rh+2\pi h^2$, an excess of $\pi h^2$.

Split 1 cm into $n$ widths of $1/n$. Excess totals $n×\pi/n^2=\pi/n$ square centimeters, below any positive target for enough rings. This check used the disk area formula. It cannot prove that formula.

</details>

In [Rotation and Projection](08-rotation-projection.md), where does the mark on the rim go after half a turn about a fixed axle?

## Cross-Path Connections

In [Systems and Feedback](../nature/01-systems-and-feedback.md), what accumulates as the radius grows? In [Problem Framing](../philosophy/01-problem-framing.md), could you change the road instead of the wheel? In [Emotions, Stress and Resilience](../life/03-emotions-stress-and-resilience.md), does one action fix a motive as two nonparallel perpendicular bisectors fix a center?

## Reinvent It Yourself

Close the book. Try to answer the questions below. Do not chase a perfect answer. Write your own version first, then compare with the reference points.

1. In one sentence, explain: why are wheels round? What does this statement depend on?
2. Without looking at the book, write the circumference formula and the area formula for a circle, and state the units of each.
3. A sector with radius 10 cm and central angle 60°. What are the arc length and the area?
4. An arc has chord length 24 cm and sagitta 4 cm. What is the radius of the circle? Draw a figure and label the three sides.
5. What is the inscribed angle subtended by a diameter? Why? What relationship do opposite angles of an inscribed quadrilateral have?

**Try a new case** A straight bar has both ends on a circular window rim of radius 5 dm. Its nearest point is 3 dm from the center. Find its length. Work alone, mark the step you feel least sure about, and draw the perpendicular from the center.

<details>
<summary>Reference points</summary>

1. A rigid circular wheel with a centered axle touches a level road directly below its center. Its axle stays one radius high. A square wheel can work on a matching track.
2. $C=2\pi r$, units are length. $S=\pi r^2$, units are area. Different units keep them from being swapped.
3. $l=\frac{60 \times \pi \times 10}{180}=\frac{10\pi}{3}\approx 10.5$ cm. $S=\frac{60 \times \pi \times 100}{360}=\frac{50\pi}{3}\approx 52.4$ square cm.
4. Drop a perpendicular from the center to the chord. The legs are 12 and $r-4$, and the hypotenuse is $r$. Expand $r^2=12^2+(r-4)^2$ to get $r^2=144+r^2-8r+16$. Subtract $r^2$ and add $8r$ on both sides. Then $8r=160$, so the radius is 20 cm.
5. A diameter splits the circle into two semicircles. An inscribed angle measures half its intercepted arc, so it measures 180° ÷ 2 = 90°. Opposite angles of a cyclic quadrilateral intercept arcs that make one full circle. Their sum is 360° ÷ 2 = 180°.

**Check and retry** The perpendicular bisects the chord. The square of the half-length is 5² − 3² = 25 − 9 = 16. Take the positive square root to get 4 dm. Double to get 8 dm. If you stopped at 4, check symmetry. Try a distance of 4 dm. Now 5² − 4² = 9. Half the bar measures 3 dm and the whole bar measures 6 dm.

</details>

**Try again** Radius 5, chord 6. Find the center’s distance from the chord. For an arc of length 6 on that circle, is its chord nearer the center or farther away?

<details><summary>Check the second attempt</summary>

The perpendicular bisects the chord. Half is 3. Take the positive square root of 5² − 3² = 16 to get 4.

Pick a point on the arc of length 6, between the endpoints. Connect it to both ends. These two sides of a triangle together exceed the direct chord. Each partial arc is at least as long as its chord. So the direct chord measures less than 6. Its half is below 3. Subtracting that half squared from 25 leaves more than 16, giving a distance above 4.

</details>

---

**Thinking moves you practiced in this chapter**: Guess first, then verify + push to the extreme

Draw the distance from axle to ground as a circular wheel and a square wheel roll.

---

When you are ready, mark your progress in your copy of the [learning checklist](../learning_path.md). If you are stuck, follow the prerequisite chain back and review, then come back.
