---
title: "Logic and Argument: Making Conclusions Hold Up to Questions"
path: math
lang: en
difficulty: intermediate
order: 9
prerequisites:
  - "08-rotation-projection.md"
estimated_read_minutes: 11
concepts:
  - deductive-logic
  - proof-and-counterexample
assessment_points:
  - evaluate-argument
  - build-counterexample
models:
  - first-principles
  - inversion
values:
  - critical-thinking
  - integrity
self_check: true
misconceptions:
  - "Fluent speech means sound reasoning"
  - "One example is enough to prove a rule"
sources:
  - "Copi, Cohen & McMahon, Introduction to Logic (2016)"
  - "Polya, How to Solve It (1945)"
  - "AlphaProof (2025), Olympiad-level formal mathematical reasoning with reinforcement learning. https://www.nature.com/articles/s41586-025-09833-y"
  - "H. Helfgott, The ternary Goldbach problem. https://publications.mfo.de/bitstream/handle/mfo/429/Snapshot-2014-003-Helfgott.pdf"
  - "Stanford Encyclopedia of Philosophy, Kurt Gödel. https://plato.stanford.edu/entries/goedel/"
---

# Logic and Argument: Making Conclusions Hold Up to Questions

## Who this is for

If you often hear a passage of speech that sounds smooth but cannot say what is actually right about it, this chapter is for you. You do not need to have studied philosophy or formal logic. You need to be willing to take a conclusion apart and look inside. We will give you a plain set of checking tools. The tools themselves are not hard. What is hard is building the habit of using them every time.

## What you will learn

By the end of this chapter, you will be able to break an argument into premises, structure, and conclusion, tell valid from sound, and overturn a universal rule with one counterexample.

- Re-derive the three parts of an argument and check each part in order.
- Separate valid reasoning structure from sound premises, and explain why the two are distinct.
- Overturn a rule that looks like it holds, using a single counterexample.
- Write a chain of reasoning in symbols, so that slippery wording loses its cover.

## Prerequisites

Prior chapter: [08-rotation-projection.md](08-rotation-projection.md). This is chapter 9 in the path, difficulty intermediate, estimated reading time 11 minutes. You used "because" and "therefore" when writing geometry proofs in middle school. This chapter takes that reasoning apart so you can see how it works.

For a wider view of how evidence and method shape what we accept as true, see [../philosophy/07-scientific-method-evidence.md](../philosophy/07-scientific-method-evidence.md), where the same habit of testing conclusions runs through every scientific claim.

## Opening

Your club is heading out. A friend tries three bike lights from a box. They all turn on. “Every light in the box works. Let's go.” The label says it holds four lights.

> **Stop and Think** The box held exactly four lights. Which light would you try next? What could you conclude in each case?
> Answer from intuition before reading on.

If the fourth light turns on, you have checked the whole set. If it stays dark, the first three results still stand, but “all four turned on” is false. Tomorrow's performance is a separate question.

**What did you just discover?** A universal claim says something holds for every member of a set. A member that fails the test is a counterexample. One is enough to refute the claim. Asking which light might fail is [inversion](../mental_models.md#inversion-inversion).

> Recall Chapter 01. Could a run of outcomes settle the next one? Here there is another question. Have you checked the whole set or only part of it?

## Historical context

In the Prior Analytics, Aristotle studied what follows from two premises. In China during the Warring States period, the Mohists also explored how names relate to things. We need to know what a claim ranges over to test it.

By the nineteenth century, Boole and Frege turned reasoning into symbolic calculation. By the end of the nineteenth century, symbolic logic had taken shape, and reasoning could be written as a strict calculus. This is an established fact confirmed in Copi, Cohen, and McMahon's *Introduction to Logic*.

```mermaid
timeline
    title A Timeline of Logic and Argument
    4th century BCE : Aristotle studies syllogisms
    Warring States : Gongsun Long and the Mohists debate names and realities
    1847 : Boole publishes The Mathematical Analysis of Logic
    1879 : Frege's Begriffsschrift lays the foundation for symbolic logic
    1910 : Russell and Whitehead publish Principia Mathematica
    1931 : Gödel publishes the incompleteness theorems
    1936 : Turing defines computability
```

In 1931 Gödel explored the limits of formal proof. A modern version says that a consistent system with effectively enumerable axioms and enough arithmetic leaves some arithmetic statements undecided. Within that system you can prove neither the statement nor its negation. Changing the axioms can change what you can prove.

## Core concepts

### A counterexample must belong to the set

Suppose all four lights pass. A classmate finds a broken light in another box.

> **Stop and Think** Can that light refute “Every light in the first box turned on”? What about “Every light tested today turned on”?
> Answer from intuition before reading on.

The other light falls outside the first set. If you tried it today and it stayed dark, it refutes the second claim.

**What did you just discover?** Fix the set of lights tested today. Let $P(x)$ mean “light $x$ turned on” and let $a$ be the failed light. The sign $\neg$ means “not” and $\forall$ means “for every member.”

Light $a$ stayed dark, so it is false that every light turned on. Write $\vdash$ for “we can deduce” to record that step.

$$\neg P(a) \quad\vdash\quad \neg(\forall x\, P(x))$$

Switch to whole numbers starting at zero. Someone claims that $n^2+n+41$ is prime for every such $n$. A prime is an integer greater than one whose only positive divisors are one and itself. Try $n=40$. Square it, then add 40 and 41.

$$40^2+40+41=1600+40+41=1681=41\times41$$

The extra divisor 41 makes 1681 composite. Since 40 is in the stated set, this one case refutes the claim.

If you forget the symbols, walk back through the light test and rebuild the argument. You can finish checking four lights. There is no last whole number. A proof about all of them needs a reason that covers the entire range.

### An Argument Must Be Checked in Three Parts

Go back to the box. Your friend wants you to believe that every light works. The reason is that all three tested lights worked. Take the argument apart to see where the leap occurs.

Argument = premises + structure + conclusion

Premises are the reasons offered for a conclusion. Structure is how we get from one to the other. Work from first principles. What did you check yourself and what did you assume?

When you check an argument, the order matters. First find the conclusion, and ask yourself "what do they want me to believe?" Then find the premises, and ask "what are they leaning on?" Last, check whether the structure holds. Many arguments that go on and on turn out to be two sides talking past each other's premises, never having lined up the structure.

### Symbols Strip Away the Distracting Wording

Writing an argument in symbols reveals its logical shape without the distracting phrasing. Now you have the feel for taking arguments apart. Try compressing "if it rains, then the ground is wet" into the shortest form you can. How would you write it?

Call "it rains" $P$, call "the ground is wet" $Q$, and write "if ... then ..." as $\to$:

$$P = \text{rain},\quad Q = \text{ground wet}$$

$$P \to Q \qquad (\text{if } P, \text{then } Q)$$

The other symbols follow the same pattern: $\neg P$ means "not raining," $P \land Q$ means "raining and ground wet," $P \lor Q$ means "raining or ground wet (at least one holds)." Once you write it in symbols, the logical shape of a sentence cannot hide. You look at the relations between the symbols, and the wording stops pulling you along.

### Affirming the Antecedent Is a Valid Form

Suppose the ground is exposed to rain. Take “If it rains, the ground gets wet” as a premise. It has rained here. What follows?

"The ground is wet" ($Q$), of course. Written in symbols, this chain is:

$$(P \to Q) \land P \ \vdash\ Q$$

This step is called affirming the antecedent. We confirm the condition and infer the result. An inference is valid if there is no possible case where all the premises hold and the conclusion is false.

Valid is not the same as sound. This is an established fact in logic. Sound asks for one more thing than valid: the premises themselves must be true (Copi et al., 2016).

### Three Questions Decide Whether an Argument Holds

Check the premises, ask whether the conclusion could be false if they were true, then look for a missing assumption. “These are the only three lights in the box” would make the inference valid. It conflicts with the known count of four.

## Common misconceptions

**Misconception one: Fluent speech means sound reasoning.**

A fluent answer can omit a condition. When someone says “I tested them all,” ask which lights they tested.

**Misconception two: One example is enough to prove a rule.**

Three successes settle the question for a box of three if you checked each light once. With a fourth still untested, the same evidence leaves the claim open. Start by naming the set.

## Examples

**Example 1. Supply the missing premise.** If all birds can fly and all penguins are birds, it follows that all penguins can fly. The inference is valid. The first premise is false, so the argument is unsound.

**Example 2. Check the range.** Can every positive even integer be written as a sum of two primes? Try 2. The smallest prime is 2, so the sum is at least 4. The strong Goldbach conjecture concerns **every even integer greater than 2**. The number 2 refutes the first claim and lies outside the conjecture (Source: Helfgott, The ternary Goldbach problem).

For more on how financial claims get tested against evidence, see [../society/03-financial-cycles.md](../society/03-financial-cycles.md), where the same asymmetry between proof and counterexample shows up in every boom-and-bust story.

**Example 3. Denying the antecedent.** Suppose rain implies wet ground. Today it did not rain, but a sprinkler wet the ground. So no rain does not imply dry ground. Write $\nvdash$ for “does not entail.”

$$P \to Q,\ \neg P\ \nvdash\ \neg Q$$

Check the symbols against the scene. With $P$ false and $Q$ true, both premises on the left hold while $\neg Q$ on the right is false.

**Example 4. Checking a machine proof.** It is an established fact that AlphaProof produced formal proofs checked by Lean's kernel (Source: Nature, 2025). If “four lights” becomes “three lights,” a machine could verify a different problem. Compare each premise with the original question.

## Author's note

I try to say what would change my mind before I hear an objection. Otherwise it is easy to change the scope of my claim halfway through the discussion.

## Practical takeaways

- When you receive a conclusion, write it down first, find the premises, and then judge.
- For an if–then argument, write the condition and conclusion. Check which way the arrow points.
- For “all,” fix the set and seek a counterexample. For “usually,” compare proportions.
- In discussion, keep the words "valid" and "sound" apart. Do not mix them.
- When you meet a speech with a lot of force, say the three questions to yourself: premises, structure, hidden premises.

## Summary and next steps

Define the set and separate the cases you checked from those still open. Then write down the premises and conclusion. Try to make all the premises true and the conclusion false. If you can, you have exposed a gap.

In the next chapter, [10-quadratic-families.md](10-quadratic-families.md), we turn to the family of square relations: starting from a parabola, we see how equations, functions, and roots grow from the same stem.

## Reinvent It Yourself

Close the book. Do not look ahead. Use your own words to finish the tasks below. This is not scored. It only checks whether you can rebuild on your own.

1. Draw the relation between "valid" and "sound" from scratch, and mark the difference.
2. Without looking at the book, write the symbolic form of affirming the antecedent, and say the reason out loud.
3. Find a slogan you hear often. Rewrite it as $P \to Q$, and find the hidden premise.
4. Find a counterexample to "for all $n$, $n^2+1$ is prime," and show the calculation.
5. A classmate says that both rotation and projection preserve length.
   Give a case that tests the claim.

**Try a new case** All choir members may enter the rehearsal room. Lin has permission to enter. Must Lin be a choir member? Give your reasoning and mark how sure you are.

<details>
<summary>Reference points</summary>

1. Sound implies valid, not the other way around. Sound = valid structure + all premises true.
2. $(P \to Q) \land P \vdash Q$: when the premises are true, the conclusion must be true. This is affirming the antecedent.
3. Example: "expensive phones all have good signal" becomes $P \to Q$; hidden premise: price stands for antenna design.
4. When $n=3$, $3^2+1=10$, which is composite. The claim is overturned.
5. Rotate a pencil about its center and its length stays fixed. Project along its axis and both ends land on the same point.

**Check and retry** Lin could be a teacher with permission who does not sing in the choir. Check the direction of the implication. Try the rule “Only choir members may enter.” Permission now implies membership.

</details>

---

**Thinking moves you practiced in this chapter**: find a counterexample + pull out hidden assumptions

All three tested lights did turn on. You can now point to the gap between “these three” and “the whole box.”

---

Mark your progress on the [learning path page](../learning_path.md) when you are ready. If something does not hold, follow the prerequisite chain back to patch it, then come back.
