---
title: "Domino Effects and Physics Basics: Energy, Force, and Tipping Points"
path: nature
lang: en
difficulty: advanced
order: 6
prerequisites: ["05-map-is-not-territory.md"]
estimated_read_minutes: 7
concepts: [domino-effect, energy-transfer, critical-point]
assessment_points: [explain-domino-physics]
models: [compounding, first-principles]
values: [curiosity, prudence]
misconceptions:
  - "The domino effect is only a metaphor, not physics"
sources:
  - "van Leeuwen, J. M. J. (2010). The domino effect. American Journal of Physics 78(7), 721–727."
  - "Sun, Bo-Hua (2020). Scaling law for the propagation speed of domino toppling. AIP Advances 10(9), 095124."
  - "Walker, Jearl (2006). The Flying Circus of Physics."
  - "Walker, James, The Flying Circus of Physics (2006)"
---

# Domino Effects and Physics Basics: Energy, Force, and Tipping Points
From a distance a row of toppling dominoes looks like a wave. Up close, one tile turns around its bottom edge and strikes its neighbor. What would you measure in each view?
## Who This Is For

You have probably heard the term "domino effect" — one thing triggers a chain reaction, growing bigger and bigger. But you might think this is only a metaphor. Actually, domino toppling is a real physical process involving energy transfer, torque, and tipping points. This chapter helps you understand the domino effect from a physics perspective, while connecting it to the feedback loops and emergence you learned earlier. If you have the foundation from the first four chapters and basic physical intuition (force, energy), you can follow along.

## What You Will Learn

- After this chapter, you will be able to explain toppling in physics terms: stored height becomes motion, and gravity's lever arm turns each tilt into more speed.
- Explain how spacing affects whether a tile can reach its neighbor.
- Distinguish rotation, propagation and positive feedback.

## Prerequisites, Path Position & Estimated Reading Time

Prerequisites: [05-map-is-not-territory.md](05-map-is-not-territory.md).
This is chapter 6 of the Nature path, difficulty advanced, estimated reading time 7 minutes.

## Opening

Film equally spaced dominoes in slow motion. Mark every tenth interval. Suppose tiles 1, 11 and 21 begin moving at 0, 1 and 2 seconds.

> **Stop and Think**: If one tile speeds up as it rotates, must the wave along the row speed up too?

Both sections span ten gaps in one second. A single tile can rotate faster as it falls while the wave covers both sections at the same average speed.

**What did you just discover?** Angular speed measures how far a tile turns per second. Wave speed measures how far the leading edge travels per second.

> Recall [feedback loops](01-systems-beauty.md). Follow the arrows from the first tile to the last. Which arrow leads back to the start?

## Historical Context

Dominoes as a game originated in China's Song Dynasty "bone tiles," later spreading to Europe and becoming popular in the 18th century. But as a physics research subject, it attracted scientific attention in the late 20th century. Physicists discovered that domino toppling involves rigid body mechanics, collision theory, and energy conservation — a seemingly simple but actually rich physical system. In 2010, van Leeuwen analyzed the mechanics of domino toppling in the *American Journal of Physics* and derived how propagation speed depends on domino width, height, and spacing; in 2020, Sun used directed dimensional analysis and experimental data to fit the scaling relation $v \propto \sqrt{\delta\lambda g/h}$ (λ spacing, δ thickness, h height). These are checkable physical models and fits — a scientific theory-level quantitative account (Source: van Leeuwen, 2010; Sun, 2020; Walker, 2006).

## Core Concepts

### How gravity turns a tile once its center of mass passes the pivot

Assume the bottom edge does not slip. The center of mass rises slightly at first. Once it passes above the pivot, gravity helps the tile fall. As the center drops, gravitational potential energy becomes kinetic energy. A collision passes some energy to the next tile and dissipates some as sound and heat.

Draw a vertical line down through the center of mass. The perpendicular distance from the pivot to that line is the lever arm. Multiply the weight by this distance to get the magnitude of the torque due to gravity. Directly above the pivot the lever arm is zero, even though the center is still some distance from the pivot.

> **Stop and Think**: What happens if the gap between dominoes gets larger? What if the gap is too small? What if the gap is too large? Answer from intuition before reading on.

With a wide enough gap the first tile misses its neighbor. With a narrow gap the two touch early. To compare speeds, keep the tiles and surface the same, vary the spacing and time the wave over a fixed distance.

**What did you just discover?** Direct impact requires contact. Even then, the push must take the next tile past its balance point.

### When a small change matters

Place two tiles barely within reach. Move the second a little farther away. The first moves almost exactly as before, yet it misses. That boundary is a threshold for contact.

People sometimes call such a boundary a tipping point. Specify which condition changes and which outcome you observe.

## Common Misconceptions

**Misconception: The domino effect is only a metaphor, not physics.**

A row of tiles can suggest how one company’s failure might affect another. To test the analogy, look in the accounts. Who owes whom, and when is payment due?

Reasoning from first principles starts with what you can check. Look for contact and forces between tiles, contracts and cash between firms. A chain of arrows alone establishes neither amplification nor feedback.

## Examples, Formulas & Diagrams

**Example 1: Scaling up domino size.**
Start with a 5 cm tile and make each one 1.5 times as tall as its predecessor. The next two measure 7.5 and 11.25 cm. This is compounding. Each step multiplies the previous result by the same factor. Eight multiplications give the ninth tile a height of about $5 \times 1.5^8 \approx 128$ cm. We designed this [exponential growth](../math/03-exponential-growth.md) into the heights. Whether the chain works still needs testing.

**Example 2: Social dominoes.**
Suppose a late payment from A leaves B short of money to pay C. With enough cash in reserve, B could still pay C on time. Compare the amount due with the cash available before predicting whether the chain will continue.

## A Word from the Author

When someone predicts a chain reaction, I look for the link most likely to break. One firm with enough cash to pay its bills could change the rest of the story.

## Practical Takeaways

- Risk assessment: When you see an event that "might trigger a chain reaction," first ask about critical conditions — is the degree of connection high enough? Has the gap exceeded the critical value?
- Draw debts among three companies. Does any arrow lead back to the first?
- When learning, find a step that stalled. Review its prerequisite and try that step again.

## Summary & Next Steps

Once the center of mass passes the pivot, gravity can speed up rotation. To measure propagation, time the wave over equal distances. To identify feedback, look for a path back to the starting point.

The next chapter, [07-epidemics-evolution-biology.md](07-epidemics-evolution-biology.md), brings the same thinking to the biological domain: how do epidemics spread? How does evolution shape life? You can also look at [financial cycles](../society/03-financial-cycles.md) and [life systems](../common-sense/07-life-systems.md) to see how tipping points and positive feedback appear in social and life systems.

## Knowledge check

1. How does gravity turn a tile after its center passes the pivot? Does this show the wave speeds up?
2. What is a "tipping point"? Give an example that is not from physics.
3. What is the relationship between the domino effect and positive feedback?

**Try a new case** In two rows of dominoes, the eleventh tile starts moving four seconds after the first. A friend says the fronts travel equally fast on average. How would you check? Give your reasons and rate your confidence.

<details>
<summary>Reference points</summary>

1. Gravity exerts torque through a lever arm. Potential energy becomes kinetic energy as the center falls. Measure the wave separately.
2. A threshold separates outcomes. If a class requires ten registrations, the tenth signup changes whether it runs.
3. A one-way chain has no closed loop. Positive feedback requires an effect that returns and reinforces the initial change.

**Check and retry** Both fronts cross ten gaps. If you counted only tiles, revisit the marks in the opening and measure the distance from the first to the eleventh tile. Suppose the distances are 2 m and 1 m. Divide each by 4 s to get 0.5 and 0.25 m/s. Try 2 s for the second row. Now 1 ÷ 2 gives 0.5 m/s, matching the first row.

</details>

---

**Thinking moves you practiced in this chapter**: Guess first, then verify + Push to extremes

Widen a gap until one tile misses the next and you have found a limit of the chain reaction.

---

When you are ready, check off your progress in your copy of the [learning checklist](../learning_path.md); if you are stuck, go back to [05-map-is-not-territory.md](05-map-is-not-territory.md) to review model boundaries.
