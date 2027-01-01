---
title: Networks and Contagion
path: nature
lang: en
difficulty: intermediate
order: 6
prerequisites:
- 02-complexity-and-emergence.md
estimated_read_minutes: 12
concepts:
- nature-case-6
assessment_points:
- check-nature-case-6
models:
- network-diffusion
values:
- curiosity
misconceptions:
- More transmissions always reach more people.
sources:
- "OpenStax, University Physics Vol. 1, §10.6. https://openstax.org/books/university-physics-volume-1/pages/10-6-torque"
- "WHO, Emergency Committee statement on 23 January 2020. https://www.who.int/news/item/23-01-2020-statement-on-the-meeting-of-the-international-health-regulations-%282005%29-emergency-committee-regarding-the-outbreak-of-novel-coronavirus-%282019-ncov%29"
- "Van Leeuwen, The Domino Effect, preprint, assumptions. https://arxiv.org/pdf/physics/0401018"
- Euler, Seven bridges of Königsberg, Euler Archive E53. https://scholarlycommons.pacific.edu/euler-works/53/
- Jearl Walker (2006), The Flying Circus of Physics, 2nd ed., Wiley. https://www.wiley.com/en-gb/shop/general-physics/the-flying-circus-of-physics-2nd-edition-p-9780471762737
- J. M. J. van Leeuwen (2010), The domino effect, Am. J. Phys. 78, 721–727. https://doi.org/10.1119/1.3406154
- Bo-Hua Sun (2020), Scaling law for the propagation speed of domino toppling. https://doi.org/10.1063/5.0017928
- Effects of Friction and Spacing on the Collaborative Behavior of Domino Toppling (2022). https://doi.org/10.1103/PhysRevApplied.17.064021
- Broido & Clauset (2019), Scale-free networks are rare. https://doi.org/10.1038/s41467-019-08746-5
- Vaccines and variants (2021), homogeneous mixing model. https://pmc.ncbi.nlm.nih.gov/articles/PMC8294600/
- Watts (2002), A simple model of global cascades on random networks
- OpenStax, University Physics Vol. 1, §12.1. https://openstax.org/books/university-physics-volume-1/pages/12-1-conditions-for-static-equilibrium
- Barabási (2002), Linked.
---

# Networks and Contagion

## Who This Is For

Organizers trace a notice. Who missed it?

## What You Will Learn

A message travels four times. How many new people hear it? Move one link and count again.

## Prerequisites and estimated reading time

Nature 6. Estimated reading time: 12 minutes. Review [Emergence](02-complexity-and-emergence.md).

## Opening

Only A knows the fair has moved. In round one A sends a message to B and C. In round two each of them forwards it only to D.

> **Stop and Think**: How many transmissions took place? How many different people heard from someone else?

**What did you just discover?** B and C hear first, then D. Four transmissions reach three new listeners.

## Historical Context

Watts (2002) studied a model in which people join once a threshold fraction of their neighbours have acted. Thresholds and connections both affect the reach of a cascade.

Sketch Euler’s seven bridges of Königsberg with dots and lines. Label four land masses A, B, C and D. Draw two bridges from A to B, two from A to C and one from D to each other point. If you cross each bridge once, how many places could have unequal arrivals and departures?

Each arrival paired with a departure uses two bridges. Only the start and end can have one unpaired bridge each. The four counts are 5, 3, 3, 3, all odd. No walk can use each bridge exactly once. Allowing repeat crossings changes the problem.

## Core Concepts

> **Stop and Think**: D forwards the news only after two different friends confirm it. B sends twice and C stays silent. How many copies reach D? What does D do?

**What did you just discover?** Two copies, one friend. D knows but stays below the threshold. Remove the B–D link too and D hears nothing.

### Can everyone be reached with two neighbours each?

Draw people as nodes and links as edges. Allow one two-way edge per pair. Count a node’s neighbours to get its degree. Tally nodes by degree for the degree distribution.

> **Stop and Think**: Six people form a ring. Now rearrange them into two separate triangles. Start each trial with one informed person. Everyone who knows the news at the start of a round tells all their neighbors. What is each person’s degree? How many people know the news after each round?

Each person has degree two in both drawings. In the ring the first round adds two neighbors, bringing the total to three. Two more make five. In round three both routes reach the same last person, so the total is six. In the triangles the first round also reaches three people including the sender. The count stays at three.

**What did you just discover?** Identical degree distributions can hide different routes. To reach the other triangle you need a link between groups.

One hub links directly to six airports both ways. No other flights. Degrees are six and one. None are two, three or four. The tally shows a hub but omits its name. Count again in the [class seating plan](09-comprehensive-review.md#where-should-the-notice-start).

Does one hub tell you how shares change at higher degrees? Try a larger graph. Degrees 10, 20, 40 occur at 8%, 2%, 0.5%. What changes when degree doubles?

Each time degree doubles, the share falls to a quarter of its previous value. Convert to decimals and multiply by degree squared. The products 0.08 × 100, 0.02 × 400 and 0.005 × 1600 all equal 8. This inverse-square pattern is one power law.

Calling a network scale-free generally requires evidence of a power law across the high degrees. Three values cannot establish it. Broido and Clauset compared power laws with other distributions. Many networks lacked strong evidence for a power law.

Degrees alone miss the difference between one ring and two triangles. As in Watts (2002), check who is linked and when they join in.

**A hypothesis to test** Under the same rule, must the person with most contacts reach the most people in two rounds? Take two separate groups of four. Everyone knows everyone else in their group. One messenger links the groups, knowing one person in each.

## Common Misconceptions

“More transmissions always reach more people.”

Back at the fair, B tells D and C tells a new listener, E. Four transmissions reach four people. If B tells D twice more, does the audience grow? D still counts once. The total stays at four.

The messenger reaches all eight in two rounds. Two hear first. Each tells three others, giving 2 + 3 + 3 = 8. Starting with a member who has four contacts, three groupmates and the messenger hear first. One in the other group hears next, giving 4 + 1 = 5.

## Examples for comparison

Do two [screenshots](../society/07-information-media-and-networks.md) come from one notice? Does [recommending both](../craft/frontier.md#who-pressed-next-for-you) add evidence? Could [two estimates](../philosophy/04-cognitive-biases.md) depend on one price tag?

### Who told whom?

A and B sit together. Both know by lunch. Draw A telling B and both hearing a broadcast. As with [fish](02-complexity-and-emergence.md#can-you-tell-who-led-by-watching-a-group-move-together), can positions alone tell us?

If B heard the news at eight and A learnt it at nine, A could not be B’s first source. If A knew first, timing allows that route. You still need evidence that they spoke.

### Will twice as many messages reach twice as many new people?

Change rules. Only first-time recipients forward next round. Four new recipients each send two copies.

> **Stop and Think**: Draw eight arrows to reach eight, four, or two new people. Which arrows can share a destination?

Send one copy each to eight new people, or two copies each to four. If all four senders choose the same two new people, only two people join.

**What did you just discover?** Divide the next round’s new recipients by this round’s four. The three drawings give 8 ÷ 4 = 2, 4 ÷ 4 = 1 and 2 ÷ 4 = 0.5. At one, both rounds add four. The total still rises by four.

Can gains [keep doubling](../math/03-exponential-growth.md#exponential-growth-multiplies-by-the-same-factor-each-period)? Ten classmates minus one sender and four new listeners leave 10 − 1 − 4 = 5. Eight new listeners cannot fit. Ring gains of 2, 2, 1 shift the ratio from 1 to 0.5. Check [gains versus totals](07-models-and-uncertainty.md#does-the-third-generation-give-twenty-seven-or-forty).

### Does one new case per generation mean transmission has stopped?

Consider an ideal model with random mixing, complete protection from infection among immune people and unchanged contact conditions. When everyone else is susceptible, meaning able to catch the infection, one case leads to three new cases on average. That initial average is the basic reproduction number, $R_0$.

Suppose a headline says “The new coronavirus has a basic reproduction number of 2.5.” Check WHO’s statement of 23 January 2020. Its preliminary estimate was 1.4 to 2.5. The headline drops “preliminary” and keeps only the upper end. Can that number tell you [how severe illness is](04-evolution-and-genetics.md#why-did-a-difference-appear-and-why-did-it-spread)?

> **Stop and Think**: If only one person in three remains susceptible, what happens to the average of three? What if only one in four remains susceptible?

**What did you just discover?** The averages are 3 × 1/3 = 1 and 3 × 1/4 = 0.75. If the susceptible fraction stays fixed, expected new cases per generation hold steady in the first case and decline in the second.

In this model the susceptible fraction times $R_0$ gives the effective reproduction number. Set the product equal to one. Divide both sides by the positive number $R_0$ to get a susceptible fraction of $1/R_0$. For $R_0>1$, subtract this fraction from one to get the threshold immune fraction $1-1/R_0$. At the threshold, flat does not mean zero.

With two days between generations, three generations take six days. With four days they take twelve. Real generations overlap, contacts vary and protection can be incomplete. This calculation alone cannot set a vaccination target or a date.

Split the same population into isolated groups. The overall susceptible fraction stays fixed, yet fractions within groups may differ. The overall number misses who meets whom.

### How gravity turns a tile once its center of mass passes the pivot

Link dominoes on paper. Can they touch? Must they fall? Do arrows loop back as with [the float](01-systems-and-feedback.md#put-a-minute-of-delay-into-the-table)? A uniform rectangular tile’s weight acts through its centre of mass at its middle.

Assume the bottom edge does not slip. The center of mass rises slightly at first. Once it passes above the pivot, gravity helps the tile fall. As the center drops, gravitational potential energy becomes kinetic energy. A collision passes some energy to the next tile and dissipates some as sound and heat.

Draw a vertical line down through the center of mass. The perpendicular distance from the pivot to that line is the lever arm. Multiply the weight by this distance to get the magnitude of the torque due to gravity. Directly above the pivot the lever arm is zero, even though the center is still some distance from the pivot.

> **Stop and Think**: A 10 cm tile tips without sliding. Sketch possible contact at gaps of 10 and 11 cm. Will contact suffice?

With a wide enough gap the first tile misses its neighbor. With a narrow gap the two touch early. To compare speeds, keep the tiles and surface the same, vary the spacing and time the wave over a fixed distance.

**What did you just discover?** Direct impact requires contact. Even then, the push must take the next tile past its balance point.

### When a small change matters

Measure between facing surfaces. Without slipping, the tile pivots about its lower front corner O. The top front corner sweeps an arc of radius 10 cm, short of 11 cm. If the base slides, O moves and that arc no longer applies. Across a 10 cm gap, where does the 2 cm top edge land?

<details><summary>Check both corners</summary>

![Tile turning about O](../../images/domino-gap.svg)

The edge stands upright from A to B. A horizontal push on the next tile has zero lever arm at floor level A but 2 cm at B. Geometry cannot determine the force.

</details>

People sometimes call such a boundary a tipping point. Specify which condition changes and which outcome you observe.

### Tiles per second or metres per second?

Mark the same point on tiles one and eleven. The ten intervals are twenty centimetres each in row A and ten in B. The distances are two metres and one metre. Assume tall enough tiles for both cascades to reach the end.

In four seconds each covers 10 ÷ 4 = 2.5 intervals per second. In metres per second A gives 2 ÷ 4 = 0.5 and B gives 1 ÷ 4 = 0.25. If B takes two seconds it matches A in distance per second but covers more intervals.

Video also lets you measure one tile’s angular speed in degrees per second. For the moving front, time the same event on each tile, such as the start of its tilt. In 2010 van Leeuwen studied how collisions, friction and spacing affect propagation speed. A steady front requires sustained toppling.

Two links at one minute each take two minutes. At three each they take six. Could four minutes matter for [payment](../society/08-financial-cycles.md#who-bears-the-cost-of-a-default) or [the last bus](../life/07-life-strategy-under-uncertainty.md#will-a-reminder-get-you-home-in-time)? What if it’s a [practice reminder](../life/02-motivation-goals-and-habits.md#how-many-alarms-led-to-practice)?

### If every length quadruples, does the speed quadruple?

Small tiles are 1 cm thick and 10 cm tall, with a clear gap of 2 cm. In a second row all three lengths are four times as large. Both fronts travel steadily. If the small front travels half a metre per second, what do you predict for the large one? Write it down first.

<details><summary>Check the scaled speed</summary>

Try an approximation from Bo-Hua Sun’s 2020 study. Multiply thickness by gap and divide by height. For the small row that gives 1 × 2 ÷ 10 = 0.2 cm. For the large row it gives 4 × 8 ÷ 40 = 0.8 cm. The second length is four times the first.

With gravity and the fitted coefficient unchanged, the model scales speed with the square root of this length. Which positive number times itself makes four? Two. The predicted speed doubles to 1 metre per second. The relation is a fit. It may fail on a different surface.

Write thickness as $d$, clear gap as $s$, height as $h$ and gravitational acceleration as $g$. Convert $ds/h$ to metres. Multiply by $g$ in metres per second squared and take the square root to get metres per second. A fitted coefficient $C$ gives the estimate $v \approx C\sqrt{gds/h}$. The common coefficient and gravity cancel in the speed ratio.

</details>

A 2022 simulation varied friction between tiles and between tiles and table. Sometimes the wave stopped. Check for steady propagation first. [Try measured speeds](frontier.md#how-experts-learn--judge).

Both rows use tiles 10 cm high and 2 cm thick. In A, front face to front face measures 11 cm. In B, the clear gap measures 11 cm. Neither base slips. Which row can you rule out before estimating speed?

<details><summary>Check the ruler endpoints</summary>

A has a clear gap of 11 − 2 = 9 cm. Contact is possible. Toppling still needs checking. In B the gap exceeds the height, so the first tile misses. If a video shows B toppling, check for sliding and recheck the endpoints.

</details>

## A Word from the Author

Ask repeat recipients to raise two hands. Compare hands with people.

## Practical Takeaways

Draw two five-node maps with four transmissions each. Predict who misses out. Have friends [try unaided](../craft/03-learning-and-mastery.md#where-did-you-stall-without-prompts). Pass slips and compare signatures with predictions.

## Summary & Next Steps

In network diffusion, count each listener once across paths. Compare [carbon transfers](05-ecology-and-earth-systems.md).

**Recall**  Draw four transmissions that reach only three new listeners.

## Knowledge check

**Try a new case** Two rows of ten dominoes each take four seconds from the first tilt to the last. Thickness and clear gap are 2 and 18 cm in one row, 1 and 9 cm in the other. Same front speed? Answer unaided, mark the least certain step, and write which distance over which time.

<details><summary>Check and retry</summary>

Ten tiles span nine intervals. Measure from front face to front face. The intervals are 2 + 18 = 20 cm and 1 + 9 = 10 cm.

Over 9 × 20 = 180 cm the average speed is 180 ÷ 4 = 45 cm per second. Over 9 × 10 = 90 cm it is 90 ÷ 4 = 22.5 cm per second. Same interval rate, different speeds.

</details>

**Try again** Two groups of three are fully connected within each group. Only A in the first group and B in the second share a link across groups. At the start of each round everyone with the news tells all their neighbors. How many rounds reach all six from A? From another person in A’s group?

<details><summary>Check the second attempt</summary>

From A, both teammates and B hear in round one. B reaches the remaining two in round two. From a teammate, round one covers only the first group. B hears in round two and the others in round three. Changing the starting point changes the time on the same network.

</details>

**Thinking moves you practiced in this chapter**: Map the routes and count each new recipient once.
