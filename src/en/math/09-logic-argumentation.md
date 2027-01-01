---
title: "Logic and Argument: Making Conclusions Hold Up to Questions"
path: math
lang: en
difficulty: intermediate
order: 9
prerequisites:
  - "02-statistics-judgment.md"
estimated_read_minutes: 16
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
  - "The Lean Language Reference, Elaboration and Compilation. https://lean-lang.org/doc/reference/latest/Elaboration-and-Compilation/"
  - "Smithsonian, How Things Fly, penguins. https://howthingsfly.si.edu/ask-an-explainer/i-know-birds-can-fly-why-not-penguins"
  - "OpenStax, Contemporary Mathematics §2.7, Logical Arguments. https://openstax.org/books/contemporary-mathematics/pages/2-7-logical-arguments"
  - "OpenStax, Introduction to Philosophy §5.4, Types of Inferences. https://openstax.org/books/introduction-philosophy/pages/5-4-types-of-inferences"
  - "Open Logic Project, The Material Conditional. https://builds.openlogicproject.org/open-logic-complete.pdf"
  - "Stanford Encyclopedia of Philosophy, The Church-Turing Thesis. https://plato.stanford.edu/archives/spr2026/entries/church-turing/index.html"
  - "Stanford Encyclopedia of Philosophy, Gödel’s Incompleteness Theorems. https://plato.stanford.edu/entries/goedel-incompleteness/"
  - "Stanford Encyclopedia of Philosophy, Principia Mathematica. https://plato.stanford.edu/entries/principia-mathematica/"
  - "Stanford Encyclopedia of Philosophy, Frege, chronological catalog. https://plato.stanford.edu/entries/frege/catalog.html"
  - "Stanford Encyclopedia of Philosophy, Gottlob Frege, §2.2.2 Quantified Statements. https://plato.stanford.edu/entries/frege/"
  - "Stanford Encyclopedia of Philosophy, George Boole. https://plato.stanford.edu/entries/boole/"
  - "Stanford Encyclopedia of Philosophy, School of Names. https://plato.stanford.edu/entries/school-names/index.html"
  - "Stanford Encyclopedia of Philosophy, Mohist Canons. https://plato.stanford.edu/entries/mohist-canons/"
  - "Stanford Encyclopedia of Philosophy, Aristotle's Logic, The Syllogistic. https://plato.stanford.edu/entries/aristotle-logic/"
  - "Copi, Cohen & McMahon, Introduction to Logic (2016)"
  - "Polya, How to Solve It (1945)"
  - "AlphaProof (2025), Olympiad-level formal mathematical reasoning with reinforcement learning. https://www.nature.com/articles/s41586-025-09833-y"
  - "H. Helfgott, The ternary Goldbach problem. https://publications.mfo.de/bitstream/handle/mfo/429/Snapshot-2014-003-Helfgott.pdf"
  - "Stanford Encyclopedia of Philosophy, Kurt Gödel. https://plato.stanford.edu/entries/goedel/"
---

# Logic and Argument: Making Conclusions Hold Up to Questions

## Who this is for

When someone says “I checked everything,” what would you ask next? Even if every check on the list is real, the conclusion might go too far. Identify the step you doubt.

## What you will learn

By the end of this chapter, you will be able to break an argument into premises, structure, and conclusion, tell valid from sound, and overturn a universal rule with one counterexample.

- Re-derive the three parts of an argument and check each part in order.
- Distinguish a valid inference from a sound argument. Name the facts that still need checking.
- Refute a universal claim with a counterexample.
- Write a chain of reasoning in symbols, so that slippery wording loses its cover.

## Prerequisites

For practice with counterexamples, revisit [Statistics](02-statistics-judgment.md). Can you find two different distributions with the same mean? Chapter 9 of 14 is at the intermediate level. Estimated reading time: 16 minutes. Recall two objects with matching outlines. Did that mean the objects were identical?

## Opening

Your club is about to leave. A friend tries three of the four bike lights in a box, one by one. All three turn on. “Every light in the box works. Let’s go.” One light remains at the bottom.

> **Stop and Think** Keep the three results exactly as recorded. Write two different endings. Is your friend right in both? What single check would tell them apart?

If the fourth light turns on, you have checked the whole set. If it stays dark, the first three results still stand, but “all four turned on” is false. Tomorrow's performance is a separate question.

**What did you just discover?** A universal claim says something holds for every member of a set. A member that fails the test is a counterexample. One is enough to refute the claim. Asking which light might fail is [inversion](../mental_models.md#inversion-inversion).

> Recall Chapter 01. Could a run of outcomes settle the next one? Here there is another question. Have you checked the whole set or only part of it?

## Historical context

In the *Prior Analytics*, Aristotle examined what conclusions follow from two premises in a syllogism. During China’s Warring States period, later Mohists studied names and what they refer to. Gongsun Long was also known for disputation. Do “the lights I tested” and “the lights in the box” name the same set?

In the nineteenth century Boole used algebra to study logic. His *Mathematical Analysis of Logic* appeared in 1847. Frege’s *Begriffsschrift* appeared in 1879. These dates are established facts. Frege could express both “every” and “there exists” in notation different from ours.

<a id="one-light"></a>Can you express “At least one light came on” using only “every light” and negation? Someone offers “Not every light came on.” Write your version. Draw a box of lights that could distinguish the two claims.

<details><summary>Check what each “not” covers</summary>

With all four on, “At least one came on” holds but “Not every light came on” fails. With all four dark, the verdicts reverse. Testing only three bright and one dark would let both pass.

First deny “At least one came on.” That gives “Every light stayed dark.” Deny that whole sentence to get “Not every light stayed dark.” Frege expressed existence using universal statements and negation, without a separate symbol for existence.

</details>

```mermaid
timeline
    title A Timeline of Logic and Argument
    4th century BCE : Aristotle studies syllogisms
    Warring States : Gongsun Long on names : Later Mohists on names and things
    1847 : Boole publishes The Mathematical Analysis of Logic
    1879 : Frege publishes Begriffsschrift
    1910 to 1913 : Three volumes of Principia Mathematica appear
    1931 : Gödel publishes the incompleteness theorems
    1936 : Rosser refines the incompleteness result : Turing models computation with machines
```

In 1931 Gödel studied the limits of formal proof. State the starting assumptions as axioms and specify the allowed steps. You can now check a proposed proof. Does this mean the rules settle every question?

A rough version of the first incompleteness theorem incorporates Rosser’s 1936 improvement. Suppose a formal system has axioms a procedure can enumerate, includes enough basic arithmetic and cannot derive a contradiction. Some arithmetic statements then have neither a proof nor a disproof within it. Changing axioms can change what is provable. Our finite puzzle with four lights does not need this theorem.

## Core concepts

### A counterexample must belong to the set

Suppose all four lights pass. A classmate finds a broken light in another box.

> **Stop and Think** Can that light refute “Every light in the first box turned on”? What about “Every light tested today turned on”?
> Answer from intuition before reading on.

The other light falls outside the first set. If you tried it today and it stayed dark, it refutes the second claim.

**What did you just discover?** Fix the set of lights tested today. Let $P(x)$ mean “light $x$ turned on” and let $a$ be the failed light. The sign $\neg$ means “not” and $\forall$ means “for every member.”

Light $a$ stayed dark, so it is false that every light turned on. Write $\vdash$ for “we can deduce” to record that step.

$$\neg P(a) \quad\vdash\quad \neg(\forall x\, P(x))$$

A classmate puts 0, 1 and 2 into $n^2+n+41$ and gets 41, 43 and 47. He claims every whole number starting at zero gives a prime. A prime is an integer greater than one with exactly two positive divisors, one and itself. Do those three tests settle it? Try to decide the claim on paper. Explain your first step.

<details><summary>A hint if you need a different approach</summary>

Write the first two terms as $n(n+1)$. Could this product share a divisor with the last term? Look for a divisor greater than one and smaller than the final result.

</details>

<details><summary>Check one way to choose a number</summary>

Switch to whole numbers starting at zero. Someone claims that $n^2+n+41$ is prime for every such $n$. A prime is an integer greater than one whose only positive divisors are one and itself. Try $n=40$. Square it, then add 40 and 41.

$$40^2+40+41=1600+40+41=1681=41\times41$$

The extra divisor 41 makes 1681 composite. Since 40 is in the stated set, this one case refutes the claim.

Why 40? It makes the second factor $n+1$ equal to 41. Set the first factor $n$ to 41 instead. The product is $41×42$, and adding another 41 gives $41\times43$. At zero the result is only 41.

</details>

If you forget the symbols, walk back through the light test and rebuild the argument. You can finish checking four lights. There is no last whole number. A proof about all of them needs a reason that covers the entire range.

### An Argument Must Be Checked in Three Parts

Go back to the box. Your friend wants you to believe that every light works. The reason is that all three tested lights worked. Take the argument apart to see where the leap occurs.

Argument = premises + structure + conclusion

Premises are the reasons offered for a conclusion. Structure is how we get from one to the other. Work from first principles. What did you check yourself and what did you assume?

I start with the conclusion. What am I being asked to believe? Copy out the statements offered in support. Then repeat the light test. Keep those premises and try to make the conclusion false.

### Symbols Strip Away the Distracting Wording

“If it rains, the ground gets wet.” Fix the place and observation period. Try pairing weather and ground conditions in four records. For rain, write one row with wet ground and another with dry ground. Do the same for no rain. Which record directly breaks the promise?

Only the second has the condition met and the promised result missing. Give each statement a letter. Each can be true or false.

$$P = \text{rain},\quad Q = \text{ground wet}$$

Draw an arrow from the condition to the result. Call $P$ the antecedent and $Q$ the consequent.

$$P \to Q \qquad (\text{if } P, \text{then } Q)$$

A truth table lists every assignment of truth values. In classical propositional logic this arrow rules out exactly one row, a true antecedent and a false consequent.

| Rain P | Wet ground Q | $P \to Q$ |
|---|---|---|
| True | True | True |
| True | False | False |
| False | True | True |
| False | False | True |

Neither dry-weather row breaks the conditional. A sprinkler could account for the third row. That row tells you neither that rain caused wet ground nor what will happen next time it rains.

$\neg P$ means no rain. $P \land Q$ means rain and wet ground. $P \lor Q$ means rain or wet ground, including both. The last two expressions are both true in the first row.

### Affirming the Antecedent Is a Valid Form

Suppose the ground is exposed to rain. Take “If it rains, the ground gets wet” as a premise. It has rained here. What follows?

Cross out the two rows with no rain. The row with rain and dry ground breaks the first premise, so cross it out too. Only the first row remains. The ground is wet. Write both premises to the left of the deduction sign.

$$(P \to Q) \land P \ \vdash\ Q$$

This is modus ponens, or affirming the antecedent. An inference is valid when there is no possible case with all premises true and the conclusion false.

Keep “If it rains, the ground gets wet.” Does dry ground imply no rain? Does wet ground imply rain? Does no rain imply dry ground? Each time, cross out rows that violate a premise. Can any remaining row refute the conclusion?

<details><summary>Compare the rows you crossed out</summary>

| Second premise | Proposed conclusion | Which row has true premises and a false conclusion? |
|---|---|---|
| Dry ground | No rain | None. Row two breaks the first premise, leaving only row four |
| Wet ground | Rain | Row three allows wet ground without rain |
| No rain | Dry ground | Row three allows the sprinkler |

The first move, denying the consequent or modus tollens, is valid too. The other two, affirming the consequent and denying the antecedent, are invalid. Under the assumed conditional, $P$ is sufficient for $Q$ and $Q$ is necessary for $P$. Even in “It rained only if the ground is wet,” the arrow runs from rain to wet ground.

</details>

Who checked the premises? A sound argument has a valid inference and true premises. Invalid means the reasons do not guarantee the conclusion. The fourth light might still turn on.

### Three Questions Decide Whether an Argument Holds

Check the premises, look for a case with true premises and a false conclusion, then try to supply a missing assumption. Suppose all I tell you is that three distinct lights from the box passed. Add “Those three are the entire contents” and you have a valid argument for the whole box. Now uncover the packing list. It held four lights, so the added premise is false and the argument unsound.

## Common misconceptions

**Misconception one: Fluent speech means sound reasoning.**

A fluent answer can omit a condition. When someone says “I tested them all,” ask which lights they tested.

**Misconception two: One example is enough to prove a rule.**

Three successes settle the question for a box of three if you checked each light once. With a fourth still untested, the same evidence leaves the claim open. Start by naming the set. If the claim is “At least one turns on,” a single working light from the box settles it. To refute that claim you would have to rule out all four.

## Examples

**Example 1. Check the premises.** Suppose all birds fly and all penguins are birds. It follows that all penguins fly. The inference is valid. Penguins are flightless birds, which falsifies the first premise and makes the argument unsound.

**Example 2. Check the range.** Can every positive even integer be written as a sum of two primes? Try 2. The smallest prime is 2, so the sum is at least 4. In his account of the ternary problem, Helfgott distinguishes two claims. The strong Goldbach conjecture asks whether **every even integer greater than 2** is a sum of two primes. The number 2 refutes our opening claim but lies outside the conjecture.

Test the claim that a borrower with positive equity can always pay on time. Which numbers in [Financial Cycles](../society/08-financial-cycles.md) refute it? Compare a balance sheet with the cash available on the due date.

**Example 3. Denying the antecedent.** Suppose rain implies wet ground. Today it did not rain, but a sprinkler wet the ground. So no rain does not imply dry ground. Write $\nvdash$ for “does not entail.”

$$P \to Q,\ \neg P\ \nvdash\ \neg Q$$

Check the symbols against the scene. With $P$ false and $Q$ true, both premises on the left hold while $\neg Q$ on the right is false. Contrast denying the consequent. Given the same conditional and a false $Q$, we can rule out $P$.

**Example 4. Check a machine proof.** A 2025 paper in *Nature* describes AlphaProof. Experts translated the five non-geometry problems from the 2024 International Mathematical Olympiad into Lean. AlphaProof solved three of them. It produced formal proofs checked by Lean's kernel. Whether the statements capture the intended problems needs a separate check.

<a id="two-certificates"></a>Back to the box. You must sign “All four lit up in this test.” You have records for A, B and C only. Two proofs have passed a checker.

One says, “Given that A, B and C lit up, the first three lit up.” The other says, “Given that A, B and C lit up, and that D lit up, all four lit up.”

Does either proof justify signing? Circle every difference from the records or the claim on the form. Write a statement you could hand over.

<details><summary>Line up the records, premises and conclusion</summary>

Try leaving D dark. All three records still hold. The claim on the form fails. The first proof dropped a light from the goal. The second kept the goal but added “D lit up” to the premises. Even with D dark, “If all four lit up, all four lit up” remains true.

I can sign “A, B and C confirmed in this test. D still to check.” To fill that last box I need D’s actual result. Can rerunning either proof supply it?

</details>

## Author's note

I try to say what would change my mind before I hear an objection. Otherwise it is easy to change the scope of my claim halfway through the discussion.

## Practical takeaways

Someone claims that any two positive integers have a sum smaller than their product. Give a supporting example and a counterexample. If you can change one condition, how would you make a true statement? Circle the change.

<details><summary>Check the counterexamples and prove a repair</summary>

Consider the claim that the sum of any two positive integers is less than their product. Three and four give seven below twelve. This checks one pair. Two and two give equality at four, refuting strict inequality. If the claim changes to “no greater than”, one and two give three above two. A changed claim may need a different counterexample.

Can you keep the strict inequality and narrow the range? Try integers at least 3. For 3 and 4, the product exceeds the sum by $12-7=5$. Subtract 1 from each number before multiplying. You get $2\times3=6$, exactly one more.

Expand $(a-1)(b-1)$ to get $ab-a-b+1$. Subtract 1 from both sides. The product minus the sum is $ab-(a+b)=(a-1)(b-1)-1$. Each factor is at least 2, so the difference is at least $2\times2-1=3$. It is positive throughout the revised range.

That condition is stronger than necessary. Try 2 and 3. If both numbers are at least 2, each factor is at least 1 and the difference cannot be negative. Equality requires both factors to be 1, so both numbers must be 2. If either number is 1, the sum exceeds the product by 1. Can you now list exactly which positive pairs give strict inequality?

Compare your version. The strict inequality holds exactly when both numbers are at least 2 and they are not both 2. Turn this into a challenge for a friend. Say what kind of counterexample you would accept before seeing their pair.

</details>

- When you receive a conclusion, write it down first, find the premises, and then judge.
- For an if–then argument, write the condition and conclusion. Check which way the arrow points.
- For “all,” fix the set and seek a counterexample. For “usually,” compare proportions.
- In discussion, keep the words "valid" and "sound" apart. Do not mix them.
- When you meet a speech with a lot of force, say the three questions to yourself: premises, structure, hidden premises.

## Summary and next steps

Define the set and separate the cases you checked from those still open. Then write down the premises and conclusion. Try to make all the premises true and the conclusion false. If you can, you have exposed a gap.

Try [projection](08-rotation-projection.md). Can a shallow box and a deep one have identical front outlines? Carry that habit into [Quadratics](10-quadratic-families.md). Does every quadratic equation have two distinct real solutions? Which one would you test first?

## Cross-path connections

In [Evidence and Science](../philosophy/03-evidence-and-science.md) could a measurement error explain an unexpected result? In [Information, Media and Networks](../society/07-information-media-and-networks.md) does a statement repeated ten times have ten independent sources? Draw the links before counting.

## Reinvent It Yourself

Close the book. Do not look ahead. Use your own words to finish the tasks below. This is not scored. It only checks whether you can rebuild on your own.

1. Draw the relation between "valid" and "sound" from scratch, and mark the difference.
2. Without looking at the book, write the symbolic form of affirming the antecedent, and say the reason out loud.
3. Find a slogan you hear often. Rewrite it as $P \to Q$, and find the hidden premise.
4. Find a counterexample to "for all positive integers $n$, $n^2+1$ is prime," and show the calculation.
5. A classmate says that both rotation and projection preserve length.
   Give a case that tests the claim.

**Try a new case** All choir members may enter the rehearsal room. Qing has permission to enter. Must Qing be a choir member? Give your reasoning and mark how sure you are.

<details>
<summary>Reference points</summary>

1. Sound implies valid, not the other way around. Sound = valid structure + all premises true.
2. $(P \to Q) \land P \vdash Q$. Suppose $Q$ were false. Since $P$ is true, this would make the conditional false, contradicting the first premise. So $Q$ must be true.
3. “Buy an expensive phone and you will get reception.” Let $P$ mean you bought one and $Q$ mean you have reception. Write $P \to Q$. Does price determine antenna design? Does the area have network coverage? In a tunnel without coverage, even a costly phone loses service.
4. When $n=3$, $3^2+1=10$, which is composite. The claim is overturned.
5. Rotate a pencil about its center and its length stays fixed. Project along its axis and both ends land on the same point.

**Check and retry** Qing could be a teacher with permission who does not sing in the choir. Check the direction of the implication. Try the rule “Only choir members may enter.” Permission now implies membership.

</details>

**Try again** Only registered people are eligible to collect a key. Yu registered. Must she be eligible? Now add “Everyone registered is eligible.” Must she already have collected a key?

<details><summary>Check the second attempt</summary>

The first rule takes you from eligibility to registration. A registrant still waiting for approval could be ineligible. The second rule does establish Yu’s eligibility. She might still have left before collecting the key. Check her collection record or obtain evidence that every registrant collected a key.

</details>

---

**Thinking moves you practiced in this chapter**: find a counterexample + pull out hidden assumptions

All three tested lights did turn on. You can now point to the gap between “these three” and “the whole box.”

---

Mark your progress on the [learning path page](../learning_path.md) when you are ready. If something does not hold, follow the prerequisite chain back to patch it, then come back.
