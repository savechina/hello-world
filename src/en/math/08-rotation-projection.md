---
title: "Rotation and Projection: Seeing the World by Turning It"
path: math
lang: en
difficulty: intermediate
order: 8
prerequisites:
  - "05-similar-triangles.md"
  - "07-circles.md"
estimated_read_minutes: 18
concepts:
  - rotation-projection
assessment_points:
  - identify-rotations-and-views
models:
  - first-principles
  - inversion
values:
  - curiosity
  - prudence
self_check: true
misconceptions:
  - "The center of rotation does not matter as long as the angle is right"
  - "Central symmetry and reflective symmetry are the same thing"
  - "The three orthographic views can be drawn at any scale"
sources:
  - "University of Colorado, Introductory Engineering Design, Ch.10 Fig. 10.17. https://www.colorado.edu/program/ide/sites/default/files/attached-files/introductory_engineering_design_textbook_0_0.pdf"
  - "Stony Brook, Transformation and Viewing, Planar Geometric Projections. https://www3.cs.stonybrook.edu/~qin/courses/graphics/transformation-viewing.pdf"
  - "OpenStax, Algebra and Trigonometry 2e §7.3, Unit circle. https://openstax.org/books/algebra-and-trigonometry-2e/pages/7-3-unit-circle"
  - "OpenStax, Algebra and Trigonometry 2e §7.4, The other trigonometric functions. https://openstax.org/books/algebra-and-trigonometry-2e/pages/7-4-the-other-trigonometric-functions"
  - "Illustrative Mathematics, Task 1871, coordinate rotation. https://tasks.illustrativemathematics.org/content-standards/tasks/1871"
  - "Autodesk, Inventor 2026, To create a base view and projected views. https://help.autodesk.com/view/INVNTOR/2026/ENU/?guid=GUID-67CAF102-A3FF-41D3-B842-194A089287FE"
  - "ISO 5456-2:1996, Orthographic representations. https://www.iso.org/standard/11502.html"
  - "MacTutor archive, Gaspard Monge, descriptive geometry. https://mathshistory.st-andrews.ac.uk/SH/monge_sh.pdf"
  - "Monge, Géométrie descriptive, 1799, bibliographic record of reprint. https://www.gabay-editeur.com/MONGE-Geometrie-descriptive-1799"
  - "Smarthistory, Alberti’s revolution in painting. https://smarthistory.org/albertis-revolution-in-painting/"
  - "Monge, Géométrie descriptive (1799)"
  - "Stewart, Precalculus: Mathematics for Calculus (2015)"
---

# Rotation and Projection: Seeing the World by Turning It

## Who this is for

Draw a wheel with a mark on its rim. After half a turn the outline looks the same, but the mark has changed sides. How can you record the turn? How can you draw a solid so someone else can check it?

## What you will learn

You will reproduce a turn in the plane and test which facts can be recovered from a drawing.

<details><summary>After drawing, check the rules for the three views</summary>

- Write instructions a classmate can use to repeat a turn and explain which distances stay fixed.
- Explain how rotation properties produce central symmetry and tell it apart from reflective symmetry.
- Distinguish parallel projection from central projection, and use each where it belongs.
- Draw and read orthographic views, check them against "length aligns, height matches, width agrees," and use dashed lines for hidden edges.

</details>

## Prerequisites

Prior chapter: [Circles](07-circles.md), for radii, and [Similarity](05-similar-triangles.md), which gives you the background on shadows and scale drawings.
Chapter 8 of 14 is at the intermediate level. Estimated reading time: 18 minutes.
Spin a pinwheel, then look down at a mug. One action moves the object. The other changes your viewpoint.

## Opening

Turn the mug handle away from you. Draw the front outline, then move to the right and look again. Finally look straight down. Leave the mug fixed and ignore perspective for these three sketches.

> **Stop and Think**: A handle hides entirely behind a cup. Can the front outline distinguish it from an otherwise identical cup without a handle? Draw a view that could.

The two outlines can match. From above, the handle projects beyond the body. From the side you may see the opening for your fingers.

**What did you just discover?** One projection can lose depth. Finding two objects that give the same view helps you choose the next view.

> Recall a wheel turning about its fixed center. What happens to its outline? If you turn a triangle instead, what instructions would let someone else draw it in exactly the right place?

Write your instructions down. You will test them on the same drawing.

## Historical context

An artist may want distant objects to look smaller. A drafter needs readers to recover dimensions. In Renaissance Florence, Brunelleschi experimented with perspective. Alberti described a method in his Latin *On Painting* in 1435. That text does not identify a sole inventor.

Gaspard Monge used two perpendicular planes to represent objects. Publication of his *Géométrie descriptive* in 1799 is an established fact. The arrangement of views on a sheet still depends on drawing conventions.

```mermaid
timeline
    title A Short History of Rotation and Projection
    Renaissance : Perspective rules take shape in painting
    1435 : Alberti writes On Painting
    1799 : Monge publishes Descriptive Geometry
    1996 : ISO 5456-2 describes orthographic views
    Modern : CAD keeps orthographic projection for 3D objects
```

ISO 5456-2, published in 1996, describes orthographic views. In Inventor you can select a 3D model, create its base view and generate other views from that base view. What is missing if you only have an outline on paper? To check the result, first ask which way you are looking and which dimension disappears. We use one layout here.

## Core concepts

### How can one instruction produce two drawings?

Trace the same triangle on two sheets of grid paper. All three vertices line up when you align the sheets. Your instruction is “Turn the triangle 90°.”

> **Stop and Think**: Two classmates follow your instruction and get different drawings. Sketch two possible results. What would make the turn reproducible?

Label the same corner A on both sheets. Keep A fixed and turn one copy clockwise and the other counterclockwise. The other two vertices move to different places. Now turn both clockwise but pin a different corner on one sheet. On which sheet did A move?

**What did you just discover?** For a turn in the plane, a center, direction and angle suffice to reproduce the turn. For a half turn about a fixed center, both directions give the same result.

Take a point A two squares from O. Turn it 90° counterclockwise. Its image $A'$ is still two squares from O. The center stays fixed. For any other point and a turn $\alpha$ from 0° to 180° inclusive,

$$\angle AOA'=\alpha,\qquad OA=OA'$$

The first equation records the angle and the second the distance. When two locations fit, the direction tells you which to choose. Could two endpoints alone distinguish 90° counterclockwise from 270° clockwise?

If you forget the three elements of rotation, walk back through turning the mug and rebuild them.

### Central Symmetry and Reflective Symmetry Use Different Moves

Pin a parallelogram where its diagonals meet and turn it 180°. The diagonals bisect each other, so opposite vertices trade places and the figure matches itself. That is central symmetry. The pin marks the center.

Reflective symmetry requires a fold line. A parallelogram that is neither a rectangle nor a rhombus lacks one. Folding along a diagonal would require equal adjacent sides. Folding through the midpoints of opposite sides would require equal adjacent angles.

An isosceles triangle folds along the altitude to its base. A half turn would have to swap two vertices and fix the third. The fixed vertex would then be the midpoint of the other two, making all three collinear. A circle and a square have both symmetries.

### Which turns preserve a regular polygon?

An equilateral triangle matches after 120° and a square after 90°. About the center of a regular $n$-gon, neighboring vertices span $360^\circ/n$. Each vertex must land on a vertex. Every multiple of this step works. Count a full turn but exclude the start and you get $n$ matches. Try a six-armed snowflake design, a pinwheel or a gear with identical, evenly spaced parts. What changes if you mark one part? A circle has no special vertices. Every turn about its center works.

### Coordinate Rules Turn Rotation into Point-by-Point Arithmetic

> **Stop and Think**: Walk one square right and two up from the origin to $(1,2)$. Trace the path on transparent paper. Pin the origin and turn the paper 90° counterclockwise. Which way does each step go? Mark the new endpoint.

$(1,0)$ moves to $(0,1)$ and $(0,1)$ moves to $(-1,0)$. One right becomes one up. Two up becomes two left. You reach $(-2,1)$.

**What did you just discover?** The horizontal move $x$ becomes a vertical move $x$. The vertical move $y$ becomes a horizontal move $-y$. A downward step has negative $y$, so it turns to the right.

What you just found, written in math, is:

$$90^\circ:\ (x,\,y)\mapsto(-y,\,x)$$

Turn $(-2,1)$ another 90° counterclockwise to reach $(-1,-2)$. Apply the rule twice to any point. Its first image $(-y,x)$ gives $(-x,-y)$ on the second turn. That is a half turn about the origin.

Check distance. Before the turn, $1^2+2^2=5$. After it, $(-2)^2+1^2=5$. Coordinate differences $(\Delta x,\Delta y)$ between any two points become $(-\Delta y,\Delta x)$. The squared lengths agree. But the wrong endpoint $(2,-1)$ passes the distance test too. Check direction separately.

If you forget this match, walk back through "guess where $(1,2)$ lands" and rebuild it.

**Change the representation.** Coordinates make endpoints easy to check. They leave out timing and any extra full turns. Spin the paper again to see what the two points miss.

<details><summary>What happens to sine and cosine past 90°?</summary>

Draw a circle of radius 1 centered at the origin. Starting at $(1,0)$, turn 60° counterclockwise. Drop a perpendicular to the horizontal axis. The triangle from Chapter 6 gives horizontal coordinate $1/2$ and vertical coordinate $\sqrt3/2$. With hypotenuse 1, these coordinates are the cosine and sine of the acute angle.

Turn another 90° to reach 150°. Our rule gives $(-\sqrt3/2,1/2)$. Extend the definitions to any angle by taking the endpoint’s horizontal coordinate for cosine and vertical coordinate for sine. Thus $\cos150^\circ=-\sqrt3/2$ and $\sin150^\circ=1/2$.

</details>

<a id="which-zero"></a>Turn counterclockwise from (1, 0) on the unit circle. Try finding the tangent by dividing the vertical coordinate by the horizontal one. Both 0° and 90° land on points with a zero. Are both tangents zero? Check by multiplication. Then try 180° and 270°.

<details><summary>Multiply back</summary>

At 0° we’re at (1, 0). Check 0 ÷ 1 = 0 by multiplying 1 × 0 = 0. At 90° we reach (0, 1). For 1 ÷ 0, neither zero nor any other number times zero gives 1.

The quotient requires a nonzero horizontal coordinate. At 180° we reach (−1, 0), giving tangent zero. At 270° we reach (0, −1). No number times zero gives −1. Tangent is undefined here and at 90°.

</details>

### When can you reuse a shadow ratio?

Nearby rays of sunlight are nearly parallel. Follow them from each point of an object to the ground for a parallel projection. Two upright poles in [Similarity](05-similar-triangles.md) use one shadow ratio. A thin segment pointing along the rays projects to a point. The ratio depends on orientation.

> **Stop and Think**: At the same time on level ground, an upright person 1.6 m tall casts a 2 m shadow. A vertical building nearby casts a 30 m shadow. Draw the two sun rays. How tall is the building?

**What did you just discover?** Both triangles have a right angle and the rays meet the ground at equal angles. They are similar. The shadow factor is 30 ÷ 2 = 15, so the height is 1.6 × 15 = 24 m.

What you just found, written in math, is:

$$\frac{H}{h}=\frac{S}{s}$$

Use $H,h$ for the two heights and $S,s$ for the shadows. Multiply both sides by $h$ to get $H=hS/s$. The reference shadow must have positive length. Recheck the angles on sloping ground.

If you forget this proportion, walk back through measuring shadows and rebuild it.

Now send rays from a single point for a central projection. Put a screen 60 cm from that light and hold a card parallel to the screen between them. At 20 cm from the light the image scales by 60 ÷ 20 = 3. Move the card to 30 cm and the factor drops to 2.

At each setting all points on the card scale by the same factor along rays through one center. This is a dilation, or homothety. Tilt the card and the perpendicular distances to the plane through the light parallel to the screen vary. So can the scale.

For an orthographic view use parallel rays perpendicular to the drawing plane. Keep one scale for all three views below. Here length runs left to right, width front to back, height bottom to top.

### Could these views show the same mug?

Fix the mug in place and draw the front and top views at the same scale.

> **Stop and Think**: The body measures 4 cm across in front view and 5 cm across in top view. Both drawings look plausible. How would you check them?

Align the drawings vertically. Draw lines through the left and right extremes of the body. Both views preserve this span, so it cannot measure both 4 and 5 cm.

**What did you just discover?** The three views are not three independent pictures. They are projections of the same object from three directions, locked together by three rules: length aligns, height matches, width agrees.

**Check a draft for the drawing team.** Add a right view of the cup. Mark matching dimensions in all three views in the same colour. As you read the draft, separate drawing conventions from predictions about readers. What edits, if any, can you justify?

> Written out, the rules say: the front view and the top view share the same length; the front view and the side view share the same height; the top view and the side view share the same width. There is one more rule that matters as much: draw visible edges as solid lines, and draw hidden edges that are blocked from sight as dashed lines. Mix up solid and dashed, and the reader will read the inside structure backwards.

Suppose a hidden edge is drawn as a solid line. You compare the other two views and catch the error. The drawing was wrong, yet you read the shape correctly. You might write, “A reader could mistake a hidden edge for one at the front.” Find an edge on the step below that would change line style if you switched sides.

![Rotation and projection](../../images/rotation-projection.svg)

*The three elements of rotation, parallel projection, and how they connect to orthographic views.*

Put the three alignment rules and the solid-dashed convention together, and a drawing stops being a quick sketch. It becomes a technical language that someone else can check, rule by rule.

Check the turn from $(1,2)$ to $(-2,1)$ at left. At right, each half of a step spans 2 and is 2 deep. The left half is 4 high and the right half 2 high. T is the top view, F the front and R the view from the right. Why is there a solid line across R?

From the right you see where the lower tread meets the riser. From the left that edge would hide behind the tall half. With our convention it would be dashed. Pale guides between views are for alignment.

## Common misconceptions

**Misconception one: The center of rotation does not matter as long as the angle is right.**

Turn $(1,2)$ counterclockwise by 90° around the origin O. It reaches $(-2,1)$. Pin the paper at the point itself and it stays put. Give the center, direction and angle in general. For the endpoint of a half turn the direction is optional.

**Misconception two: Central symmetry and reflective symmetry are the same thing.**

Try a half turn and a fold separately. Every parallelogram has half-turn symmetry. Can you rule out a fold for all of them? A rectangle is a parallelogram too, and folds across its midline. An isosceles triangle folds but fails the half-turn test.

**Misconception three: The three orthographic views can be drawn at any scale.**

Check scale and viewing directions first. Double the scale of the top view alone and its span on the page doubles too. Even three matches rule out only some errors. A dashed edge still exists. It is hidden in this view.

## Examples

**Example 1. Finding the rotation center.**
On a grid mark $A(2,0)$ moving to $A'(0,2)$ and $B(0,1)$ moving to $B'(-1,0)$. Suppose one rotation moves both. Can you find the pin?

The center is equidistant from each pair, so it lies on each perpendicular bisector. The midpoint of $AA'$ is $(1,1)$, and its bisector rises one unit per step to the right, along $y=x$. The midpoint of $BB'$ is $(-0.5,0.5)$, giving $y=-x$. They meet at the origin. Check that 90° counterclockwise takes both points to their targets.

Coincident bisectors leave a line of candidates at this step. Parallel distinct bisectors rule out a common center. Even with an intersection, check that both pairs require the same turn.

**Example 2: Reading the views of a mug with a handle.**
A cylindrical mug is 8 cm across and 10 cm high. Its handle extends 3 cm to the right and stays within the body’s height. Front and top both span 8+3 = 11 cm. Front and side both show 10 cm of height. If the handle stays within the body’s depth, top and side show 8 cm of depth. The side view loses the rightward extension.

**Example 3. Switch to a street lamp.**
In sunlight the building height was $1.6\times30/2=24$ m. Try a point light 6 m above level ground. A vertical 2 m pole stands 4 m from the lamp base. Follow the ray through its tip. Does height alone fix the shadow?

Call the shadow length $s$ meters. From lamp base to shadow tip is $4+s$ meters. Both right triangles share the angle at that tip, so $(4+s)/s=6/2=3$. Multiply by $s$ and subtract $s$, leaving $4=2s$. The shadow is 2 m. Move the pole 8 m from the lamp base and its shadow becomes 4 m. The height never changed.

## Author's note

When all three views agree, I ask what difference all three could miss. Follow one point onto the page to reason from [first principles](../mental_models.md#first-principles-first-principles). To try [inversion](../mental_models.md#inversion-inversion), hide a change while preserving all three outlines.

## Practical takeaways

- Build a cube from eight identical interlocking cubes. Trace only the outside outlines from the front, top and right. Leave out internal edges. Ask a partner to remove one corner cube while keeping all three outlines. Draw a fourth view that reveals the gap.
- Compare the drawings with the object. What solid or dashed line would recover information? Try the mug too.
- Turn $(1,2)$ counterclockwise about the origin and check the 90° and 180° endpoints. Before measuring a shadow, draw the rays.

<details><summary>How can a missing cube leave the outlines unchanged?</summary>

Remove the top front right cube. From each viewing direction a cube remains behind that position. All four cells in each outline are still filled. Look down into the empty space to find a cube one level lower. Make a top view showing the height of the highest surface above the table in each cell. Three cells have height 2 and the front right one has height 1. That locates this gap.

</details>

This time a bottom cube might be missing. The top layer stays clipped together. Can you still locate the gap from the highest points alone? Draw a plan someone can use to rebuild all seven cubes without seeing yours.

<details><summary>Try the plan with the gap somewhere else</summary>

Whichever bottom cube is missing, all four tops are at height 2. Counting cubes in each column would still leave the missing layer unknown. I would draw a grid of four cells for each layer. Mark the front of both grids and circle the empty cell. Compare the two models layer by layer.

</details>

## Summary and next steps

Rotation preserves distances. Projection can collapse a whole segment into a point. Aligning three views is useful, but does it identify the object uniquely? In [Logic and Argumentation](09-logic-argumentation.md) ask when you can reverse an implication.

## Cross-path connections

A projection can hide depth. What can a record hide? In [Collaboration](../craft/07-collaboration-and-coordination.md) two records agree that a box arrived. What can you check directly? In [Systems and Feedback](../nature/01-systems-and-feedback.md), explain both arrows between the water level and valve.

In [Evidence and Science](../philosophy/03-evidence-and-science.md), how would you disprove a claim about shorter queues? In [Motivation, Goals and Habits](../life/02-motivation-goals-and-habits.md), what if you saw the reminder but did nothing? In [Ethics](../philosophy/06-ethics-and-values.md) and [Choices and Responsibility](../life/08-choices-and-responsibility.md), whose experience might even an honest report omit? In [Learning and Mastery](../craft/03-learning-and-mastery.md), can someone who explains a procedure also demonstrate it?

## Reinvent It Yourself

Close the book and try the questions below. Do not chase a perfect answer. Write your own version first, then compare with the reference points.

1. What are the three elements of rotation? Give one example for each, showing what goes wrong when it is missing.
2. How does central symmetry differ from reflective symmetry? Name a shape that has only one of the two, and say why.
3. Turn the point $(3,4)$ counterclockwise by $90^\circ$ and $180^\circ$ around the origin. Where does it land each time?
4. Which dimension do front and top views share at the same scale? Must a slanted edge have equal projected lengths?
5. A person and a flagpole stand upright on the same level field. A person 1.6 meters tall casts a 2-meter shadow. At that moment, how long is the shadow of the 12-meter pole?

**Try a new case** In orthographic views at the same scale, two rectangular boxes facing you are 4 units wide and 3 high. Their depths are 2 and 5. Can a front view tell them apart? Sketch a view that can. Before checking, rate your confidence.

<details>
<summary>Reference points</summary>

1. Turn $(1,0)$ through 90° counterclockwise about the origin to reach $(0,1)$. Change only the center to the point itself and it stays put. Reverse only the direction and it reaches $(0,-1)$. Change only the angle to 180° and it reaches $(-1,0)$.
2. Check central symmetry by a half turn and reflection by folding. A non-equilateral isosceles triangle folds along its altitude to the base but cannot match itself after a half turn.
3. Turn $90^\circ$ to $(-4,3)$; turn $180^\circ$ to $(-3,-4)$.
4. Both preserve the left-to-right span. An edge going straight back and up projects to its rise in front and its depth from above. These can differ.
5. Treat the rays as parallel. The pole is $12÷1.6=7.5$ times as tall. Scale the shadow by the same factor to get $2×7.5=15$ meters.

**Check and retry** Both fronts are 4 by 3. The tops are 4 by 2 and 4 by 5. If your sketches match, check which dimension disappears in projection. Try side views. They are 2 by 3 and 5 by 3.

</details>

**Try again** Two solid rectangular blocks rest flat with their fronts parallel to the drawing plane. Both drawings label the actual dimensions in centimeters. Each front view shows width four and height three. Each top view shows width four and depth two. Can the volumes differ? If the blocks need not be solid, must matching outlines imply equal amounts of material? Which conclusions survive if four, three and two are measurements on the drawings at a common but unknown scale?

<details><summary>Check the second attempt</summary>

The base area is four times two, or eight square centimeters. Multiply by three to get 24 cubic centimeters for both. Drop the solid condition and remove a cube one centimeter on a side from inside one block. The outlines match but only 23 cubic centimeters of material remain.

Now take the measurements from the drawings. At actual size a solid block has volume 24 cubic centimeters. If each centimeter stands for two, the real dimensions are eight, four and six, giving 8 × 4 × 6 = 192 cubic centimeters. A common scale still guarantees equal volumes for the solid blocks. To give the actual volume we need the scale.

</details>

---

**Thinking moves you practiced in this chapter**: pull out hidden assumptions + return to experience + change the representation

What could one view hide? How could you test your answer? Can endpoint coordinates reveal how many turns you made?

---

Mark your progress on the [learning path page](../learning_path.md) when you are ready. If something does not hold, follow the prerequisite chain back to patch it, then come back.
