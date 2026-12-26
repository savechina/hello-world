---
title: "Scientific Method, Logic, and Evidence"
path: philosophy
lang: en
difficulty: advanced
order: 7
prerequisites:
  - "06-multi-perspective-thinking.md"
estimated_read_minutes: 9
concepts: [scientific-method]
assessment_points: [evaluate-research-claim]
models: [first-principles, probabilistic-thinking]
values: [integrity, critical-thinking]
misconceptions:
  - "Science is absolute truth"
sources:
  - "Stanford Encyclopedia of Philosophy, Confirmation. https://plato.stanford.edu/entries/confirmation/"
  - "Popper, The Logic of Scientific Discovery (English edition, 1959)"
  - "Ioannidis, J. P. A. (2005). Why Most Published Research Findings Are False. PLoS Medicine, 2(8), e124."
  - "Klowden & Tao (2026). arXiv 2603.26524."
  - "Bastounis et al. (2026). arXiv 2610.08144."
  - "Kuhn, T. S. (1962). The Structure of Scientific Revolutions. University of Chicago Press."
  - "Lakatos, I. (1970). Falsification and the Methodology of Scientific Research Programmes. In I. Lakatos & A. Musgrave (Eds.), Criticism and the Growth of Knowledge. Cambridge University Press."
---

# Scientific Method, Logic, and Evidence

## Who This Is For

You have learned multi-perspective thinking. But when you face a "study finds" news headline, how do you judge whether it is reliable? This chapter is about: understanding the core logic of the scientific method, knowing how to assess the weight of evidence, and understanding that science is not absolute truth but a process of getting closer to the truth.

## What You Will Learn

- You will be able to walk through the hypothetico-deductive method and say what each step tests.
- You will be able to tell deductive reasoning from inductive reasoning and explain why one conclusion is necessary while the other is only probable.
- You will be able to weigh evidence by sample size, control groups, correlation versus causation, and reproducibility.
- You will be able to explain why science gives "the best explanation so far" rather than absolute truth.

## Prerequisites, Path Position & Estimated Reading Time

Prerequisites: [06-multi-perspective-thinking.md](06-multi-perspective-thinking.md).
This is path chapter 7, difficulty advanced, estimated reading time 9 minutes.
Recall: the last chapter covered steelmanning and value conflicts. This chapter asks: when you face a "study finds" headline, how do you judge whether it is reliable?

## Opening

You see a news headline: "Study finds drinking coffee extends lifespan by 5 years." Do you believe it?

> **Stop and Think**: How would you judge whether this "study finds" is reliable? List a few points you would check first, then read on.
> Answer from intuition before reading on.

You might say "look at which study it is," but what specifically do you check? Here you can use first principles to break "reliable" down into its most basic parts: How large was the sample? How was the control group designed? Correlation or causation? Can it be replicated? These questions determine the weight of evidence.

**What did you just discover?** Judging whether a "study finds" is reliable is not about the headline — it is about the weight of evidence: sample, control group, correlation vs causation, reproducibility.

## Historical Context

The core of the scientific method is the hypothetico-deductive method: first propose a hypothesis, then derive testable predictions, then use experiments or observations to test the predictions. If the predictions are confirmed, the hypothesis temporarily stands. If they are falsified, the hypothesis needs to be revised or abandoned. Popper proposed in *The Logic of Scientific Discovery* (1934) that falsifiability is the demarcation criterion for science: a theory must be able to be refuted by evidence, otherwise it is not science (Source: Popper, 1934, *The Logic of Scientific Discovery*).

This demarcation criterion itself grew out of an earlier failure. The logical positivists of the Vienna Circle (1920s–1930s) had tried to make verifiability the demarcation criterion for science — a proposition was meaningful only if it could in principle be confirmed by experience. But universal scientific laws (such as "all metals conduct electricity") cannot be finally verified by any finite number of observations, yet a single counterexample can overturn them; verifiability as a demarcation criterion failed. Popper's falsifiability was a response to that failure. Later work in the history and philosophy of science (Kuhn, 1962; Lakatos, 1970) then showed that scientists do not in fact abandon a theory on a single counterexample — theories are always tested together with auxiliary assumptions, and when a counterexample appears, the auxiliary assumptions are usually adjusted before the core theory is given up. Falsifiability is better read as a normative tool than as a description of scientific practice.

## Core Concepts

### The Hypothetico-Deductive Method Tests Guesses by Their Predictions

The core of the scientific method is the hypothetico-deductive method:
1. **Observe a phenomenon**: notice a pattern or anomaly.
2. **Propose a hypothesis**: give a possible explanation.
3. **Derive predictions**: if the hypothesis is correct, what should we observe.
4. **Test predictions**: use experiments or observations to test the predictions.
5. **Revise or accept**: if predictions are confirmed, the hypothesis temporarily stands; if falsified, the hypothesis needs to be revised or abandoned.

### Deduction Is Necessary; Induction Is Only Probable

Deductive reasoning goes from general to specific: if all humans are mortal (major premise), Socrates is human (minor premise), then Socrates is mortal (conclusion). The conclusion of deductive reasoning is necessary — as long as the premises are correct, the conclusion must be correct.

Inductive reasoning goes from specific to general: observing 1000 white swans, inducing "all swans are white." The conclusion of inductive reasoning is probable — even if the premises are correct, the conclusion may be wrong (the existence of black swans refutes "all swans are white").

The scientific method mainly uses inductive reasoning, so scientific conclusions are not absolute truth but "the best explanation so far." This is also where probabilistic thinking comes in: induction does not give you "certainly right" or "certainly wrong" — it gives you a degree of confidence, and the stronger the evidence, the higher the confidence.

> **Stop and Think**: If someone tells you "this theory has been proven," how would you respond?
> Think first, then read on.
> Answer from intuition before reading on.

Your flashlight is dark. The battery might be flat or the bulb might be broken. Pressing the switch again and seeing darkness fits both explanations. If changing only the battery restores the light, which explanation gains support?

**What did you just discover?** An outcome both explanations predict equally well does little to distinguish them. An outcome more likely under one gives it relative support. Check whether you also tightened a loose contact when replacing the battery.

### Weight of Evidence Rests on Sample, Controls, and Replication

Judging whether a "study finds" is reliable requires looking at the weight of evidence:
1. **Sample size**: the larger the sample, the more reliable the conclusion.
2. **Control group**: is there a control group? Are the control group and experimental group the same in all conditions except the intervention?
3. **Correlation vs causation**: two variables being correlated does not mean one causes the other.
4. **Reproducibility**: can other researchers replicate this result?

Ioannidis (2005) pointed out in *Why Most Published Research Findings Are False* that most published research findings are probably false, due to small samples, poor control group design, publication bias, and other reasons (Source: Ioannidis, 2005, *PLoS Medicine* 2(8): e124). This does not mean science is untrustworthy — it means a single study is not enough to settle a question. Multiple independent studies replicating the result are needed.

Machine checking gives this ruler a modern version: write a proof as stepwise statements a machine can check, and the Lean kernel verifies each step. Two 2026 critique studies (Klowden & Tao, arXiv 2603.26524; Bastounis et al., arXiv 2610.08144) point out that formal validity is not a faithful translation of the original problem, and a headline claim is not the detail an insider sees. This is an established fact (source: Klowden & Tao 2026): after every step is checked, you still ask whether what was checked is the original question.

## Common Misconceptions

**Misconception: Science is absolute truth.**

This feels right because the word "science" sounds authoritative. But science is not absolute truth — it is a process of continuous correction. Newtonian mechanics was revised by relativity, geocentrism was overturned by heliocentrism, "all swans are white" was refuted by black swans. The power of science is not in "always being right" but in "being falsifiable" — a theory that can be refuted by evidence is science. The correct model is: science is not absolute truth but "the best explanation so far," always ready to be replaced by a better explanation.

## Examples, Formulas & Diagrams

**Example 1: Judging a "study finds."**
"Drinking coffee extends lifespan by 5 years" → check: how large was the sample? (If only 100 people, the conclusion is unreliable.) How was the control group designed? (Did they control for diet, exercise, and other factors?) Correlation or causation? (People who drink coffee may have other healthier lifestyle habits.) Can it be replicated? (Did other researchers get the same result?)

**Example 2: Deductive reasoning.**
All humans are mortal (major premise), Socrates is human (minor premise), therefore Socrates is mortal (conclusion). If premises are correct, the conclusion must be correct.

**Example 3: Inductive reasoning.**
Observing 1000 white swans, inducing "all swans are white." If premises are correct, the conclusion may be correct, but the existence of black swans refutes the conclusion.

## A Word from the Author

Science is not absolute truth — it is a process of getting closer to the truth. Its power is not in "always being right" but in "being falsifiable." When facing "study finds," do not rush to believe or disbelieve — first look at the weight of evidence: sample, control group, correlation vs causation, reproducibility. Learning to judge evidence is more important than memorizing any conclusion.

## Practical Takeaways

- When you see "study finds," first ask: how large was the sample? Was there a control group? Correlation or causation? Can it be replicated?
- Understand the difference between deductive and inductive reasoning: deduction is necessary, induction is probable.
- Scientific conclusions are not absolute truth but "the best explanation so far."
- A single study is not enough to settle a question — multiple independent studies replicating the result are needed.

## Summary & Next Steps

Judging a research claim means testing the method behind it: the hypothetico-deductive method, the difference between deduction and induction, and the weight of evidence. This chapter rebuilt those ideas from the "study finds" headline, and together they are the key to judging whether a study is reliable.

The next chapter, [08-comprehensive-review.md](08-comprehensive-review.md), is the comprehensive review of the philosophy path, connecting all eight chapters into a map. You can also look at [../nature/02-complexity.md](../nature/02-complexity.md) to see how complexity emerges wholes from local rules, or [../society/06-information-literacy.md](../society/06-information-literacy.md) to see how information literacy helps you judge in noise.

## Knowledge check

Close the book and try to answer these questions. Do not aim for perfect answers — write your own version first, then compare with the reference points.

1. What is the core of the scientific method? How many steps?
2. What is the difference between deductive and inductive reasoning? Give an example of each.
3. Why is "science is absolute truth" a misconception?

<details>
<summary>Reference points</summary>

1. The core of the scientific method is the hypothetico-deductive method: observe → hypothesis → predict → test → revise or accept.
2. Deductive reasoning goes from general to specific, and the conclusion is necessary; inductive reasoning goes from specific to general, and the conclusion is probable.
3. Ask which alternatives the test distinguishes. A weak test can miss counterexamples. Compare how likely the outcome was under each explanation.

</details>

---

**Thinking moves you practiced in this chapter**: Evaluate evidence + distinguish reasoning types

Your intuition said "science is absolute truth." Now you know the power of science is not in "always being right" but in "being falsifiable." Learning to judge evidence is more important than memorizing any conclusion.

---

When you meet the criteria, check off in your copy of the [learning checklist](../learning_path.md); if stuck, review along the prerequisite chain.
