---
title: "Epidemics, Evolution, and Biology Basics: Spread, Selection, and Adaptation"
path: nature
lang: en
difficulty: advanced
order: 7
prerequisites: ["06-domino-effect-physics.md"]
estimated_read_minutes: 8
concepts: [epidemic-spread, natural-selection, r0]
assessment_points: [explain-r0-and-selection]
models: [probabilistic-thinking, compounding]
values: [rationality, critical-thinking]
misconceptions:
  - "Viruses actively become weaker to spread better"
sources:
  - "Davies & Davies (2010). Origins and evolution of antibiotic resistance. https://doi.org/10.1128/MMBR.00016-10"
  - "Anderson, Roy M. & May, Robert M., Infectious Diseases of Humans: Dynamics and Control (1991)"
  - "Dawkins, Richard, The Selfish Gene (1976)"
---

# Epidemics, Evolution, and Biology Basics: Spread, Selection, and Adaptation

## Who This Is For

In [04-network-science.md](04-network-science.md) you learned how network structure determines spread. This chapter brings the same thinking to the biological domain: how do epidemics spread through populations? How do viruses and bacteria evolve? How does natural selection shape life? If you have the foundation from the first six chapters and basic probability intuition, you can follow along.

## What You Will Learn

- After this chapter, you will be able to say precisely what R0 means: how many people one infected person infects on average — a multiplier, not a speed.
- Calculate the immunity threshold under random mixing and complete protection. Explain why vaccine coverage can differ.
- You will be able to state natural selection's three conditions, and re-derive antibiotic resistance from them without attributing any purpose to bacteria.

## Prerequisites, Path Position & Estimated Reading Time

Prerequisites: [06-domino-effect-physics.md](06-domino-effect-physics.md).
This is chapter 7 of the Nature path, difficulty advanced, estimated reading time 8 minutes.

## Opening

In early 2020, a novel coronavirus began spreading globally. The news talked about R0 every day — "R0 is about 2.5," "R0 dropping below 1 means it can be controlled." You may have heard this term but were not sure what it really means.

> **Stop and Think**: If a virus has R0 = 3, what does that mean? Is it "after three days, infections triple," or "each infected person infects three people on average"? Answer from intuition before reading on.

You might confuse these two meanings. R0 (basic reproduction number) means: under conditions of no intervention and everyone susceptible, the average number of people one infected person infects during their entire infectious period. R0 = 3 means one infected person infects 3 people on average, those 3 each infect 3, becoming 9, then 27... This is exponential growth (which you learned about in the [math path's exponential growth chapter](../math/03-exponential-growth.md)). "Probabilistic thinking" is already at work here: "infects 3 people on average" does not mean every person infects exactly 3 — some infect nobody, some infect dozens. R0 is an expected value, and individual outcomes swing widely around it.

**What did you just discover?** R0 counts the average new infections per case in a fully susceptible population under specified conditions. To estimate growth per day, you also need the time between generations.

> Recall: In [04-network-science.md](04-network-science.md) you learned that network structure determines spread patterns. The size of R0 depends on two factors: the virus's inherent transmissibility, and the population's network structure (contact frequency and density).

## Historical Context

The starting point of mathematical epidemic models is the SIR model proposed by Kermack and McKendrick in 1927 — dividing the population into Susceptible, Infected, and Recovered, using differential equations to describe the transitions between the three. This model remains the foundation of epidemiology today. The concept of R0 goes back even further — Ronald Ross proposed a similar concept in 1911 while studying malaria transmission. The theory of natural selection was independently proposed by Darwin and Wallace in 1858–1859, later reinterpreted by Richard Dawkins in *The Selfish Gene* (1976) from the "gene's eye view," becoming the standard narrative of modern evolutionary biology. These findings are established facts in their respective fields (Source: Anderson & May, 1991; Dawkins, 1976).

## Core Concepts

### When do new cases start to decline?

Suppose people mix at random, immunity blocks infection completely and other conditions stay fixed. With R0 = 3 and two thirds immune, each case produces 3 × 1/3 = 1 new case on average. This average is the effective reproduction number. Expected new cases per generation stay level while transmission continues.

For R0 above 1, the susceptible share must be $1/R_0$ to bring the average to 1. Subtract that share from the whole to get the immunity threshold $1-1/R_0$. Above it, new cases decline on average in this model.

> **Stop and Think**: If R0 = 2, what proportion of the population needs to be immune to reach herd immunity? Calculate from intuition before reading on.

The threshold is $1-1/2=1/2$. At half immune, each case still produces one new case on average. At 60% immune, 40% remain susceptible and 2 × 0.4 = 0.8 falls below one.

**What did you just discover?** The threshold separates growth from decline. Contact patterns and protection vary, so this immune fraction cannot be read directly as a vaccination target.

Check the time unit on a paper tree. Start with one dot at generation zero. Each dot connects to two new dots in the next generation. The next three rows contain 2, 4 and 8 new dots. Draw a row every two days and generation three falls on day six. Draw one every four days and it falls on day twelve.

The counts match but the dates differ. Real intervals vary and generations may overlap. A generation number alone cannot tell you the date.

### Natural Selection: Variation, Heredity, and Selection

Some differences between individuals can be inherited. When a difference affects reproductive success, the proportions of traits in a population can change across generations. This is one form of natural selection.

Resistance provides one example. A population may already contain heritable differences in resistance. In some environments those differences affect contributions to later generations. The proportion with resistance may rise without every individual becoming resistant (Source: Davies & Davies, 2010).

Return to the generation diagram. How many individuals are in the next generation? How many have a particular trait? Even when totals match, the mix can differ.

## Common Misconceptions

**Misconception: Viruses actively become weaker to spread better.**

People often assume "to spread further, a virus will actively become less lethal — because if the host dies, it cannot spread." This sounds reasonable, but evolution has no "purpose." Viruses do not mutate "in order to" do anything — mutation is random, and selection is blind.

Predicting that severity must decrease assumes evolution has a fixed direction. Environments and populations change. A change in spread alone cannot establish whether symptoms will become milder or more severe.

The correct model is: virus evolution has no direction, only "spreads better in the current environment." Lethality is a byproduct of evolution, not a goal.

## Examples, Formulas & Diagrams

**Example 1. Counting by generation.**
Suppose almost everyone is susceptible and each case produces three new cases on average. Starting with one case, the expected new counts over three generations are 3, 9 and 27. Including the first case gives 1 + 3 + 9 + 27 = 40 in total. The analogy with compounding is limited. Each generation supplies the starting count for the next. A generation may take several days. As susceptibility falls, multiplying by three loses accuracy.

**Example 2: Antibiotic resistance.**
Suppose a few bacteria in a population already resist an antibiotic. When the drug inhibits susceptible bacteria, resistant ones have a better chance to leave descendants. Over generations their share can rise. Compare the offspring left by each group (Davies and Davies, 2010).

## A Word from the Author

The most important lesson epidemics and evolution teach is: biological systems have no purpose, only mechanisms. Viruses do not mutate "in order to" do anything, bacteria do not "actively" adapt — they only follow the path they are on under the influence of random mutation and selection pressure. Understanding this lets you avoid many misleading personifications like "the virus is evolving" or "the bacteria are adapting."

## Practical Takeaways

- On a chart, check whether the vertical axis counts new cases per day, current infections or all cases to date.
- Antibiotics: Do not overuse antibiotics — every unnecessary antibiotic use creates selection pressure, accelerating the evolution of resistance.
- Information consumption: When you hear "the virus is becoming weaker," remember evolution has no purpose — there is no necessary inverse relationship between lethality and transmissibility.

## Summary & Next Steps

For transmission, distinguish new cases per generation, cumulative cases and elapsed time. For natural selection, ask how inherited differences affect reproductive success. In both models, check whether conditions have changed.

You can also look at [information literacy](../society/06-information-literacy.md) and [knowledge types and gaps](../life/06-knowledge-types-and-gaps.md) to see how spread and selection appear in information and social systems.

## Knowledge check

1. What does R0 mean? Which is easier to control — R0 = 3 or R0 = 1.5? Why?
2. What is the herd immunity threshold formula? When R0 = 4, what proportion of the population needs to be immune?
3. How does antibiotic resistance arise? Explain using the three conditions of natural selection.

**Try a new case** In a simple model there are eight new cases per generation. Each case leads to one more on average. Has transmission stopped? Work alone and mark the step you feel least sure about.

<details>
<summary>Reference points</summary>

1. R0 is the basic reproduction number — how many people one infected person infects on average. R0 = 1.5 is easier to control because it is closer to the critical point R0 = 1, requiring less intervention.
2. With random mixing and complete protection, $1-1/4=75\%$ is the threshold. Each case still generates one new case on average.
3. Individuals can differ in resistance. If the difference is heritable and affects reproductive success in that environment, the proportion with resistance can change.

**Check and retry** Eight new cases still occur per generation. Revisit incidence versus the running total. Try an average of 0.5 instead. The next generation then has 8 × 0.5 = 4 expected new cases.

</details>

---

**Thinking moves you practiced in this chapter**: Guess first, then verify + Uncover hidden assumptions

Separate an average from individual outcomes. What timing information would you need to compare speeds?

---

When you are ready, check off your progress in your copy of the [learning checklist](../learning_path.md); if you are stuck, go back to [06-domino-effect-physics.md](06-domino-effect-physics.md) to review tipping points and positive feedback.
