---
title: "Mathematics · Frontier & Expert Perspective"
path: math
lang: en
kind: frontier
as_of: "2026-12-26"
historical: false
sources:
  - "OECD (2023). PISA 2022 Assessment and Analytical Framework. DOI: 10.1787/dfe0bf9c-en"
  - "Pepin, B., Buchholtz, N., Salinas-Hernández, U. (2025). A Scoping Survey of ChatGPT in Mathematics Education. Digital Experiences in Mathematics Education, 11, 9-41. DOI: 10.1007/s40751-025-00172-1"
  - "Walkington, C. (2025). The implications of generative artificial intelligence for mathematics education. School Science and Mathematics. DOI: 10.1111/ssm.18356"
  - "Awang, A. A., Yusop, F. D., Danaee, M. (2025). Current practices and future direction of artificial intelligence in mathematics education: A systematic review. DOI: 10.29333/iejme/16006"
  - "AlphaProof (2025). Nature, Nov 2025: each reasoning step independently verified by the Lean kernel"
  - "AlphaGeometry (2024). Nature 625; and AlphaGeometry 2"
  - "FunSearch (2024). Nature"
  - "GNoME (2023). Nature 623/624"
  - "Klowden & Tao (2026). arXiv:2603.26524"
  - "Bastounis et al. (2026). arXiv:2610.08144"
  - "Google DeepMind (2025). Gemini with Deep Think at the IMO. https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/"
---

# Mathematics · Frontier & Expert Perspective

This page records the questions still being debated, with information current to December 2026. It does not give standard answers. It draws the line between what has consensus, what is still disputed, and what the strongest arguments are on each side. When I put this page together, I wrote only what has sources. Speculation without sources does not go up here. Reading the fourteen chapters first and then coming back to this page will give you more from it.

## Frontier Academic Questions

### Question 1: How far is AI mathematical reasoning from "really understanding"?

**Consensus boundary**: Google DeepMind reported that an advanced Gemini system reached the gold-medal standard on the 2025 International Mathematical Olympiad problems. The result describes that system and that problem set.

**Dispute boundary**: How much reasoning carries over when the conditions change? Change one assumption and ask the system to identify the first step that fails.

**Strongest arguments compared**:

- Strongest argument for: a difficult solution that survives independent checking supplies usable reasoning on that problem.
- Strongest argument against: the preprint by Bastounis and colleagues illustrates a translation risk. A checked statement can differ from the question originally asked.
- The cautious judgment right now: generation belongs to the model, verification to the kernel, and the question "does it really understand" stays with the human. Treat AI as a draft partner, and never let the model be its own judge.

Behind this question is the move practiced in Chapter 09: in a chain of reasoning, one wrong step and the conclusion is unreliable. AI's chains of reasoning are the same.

### Question 2: Will generative AI in the classroom raise or weaken students' math learning?

**Consensus boundary**: The consensus is about use. AI is good at instant feedback, adapting problems, and walking students through a problem step by step. Many classroom reports support these uses; see Pepin et al. (2025) and Awang et al. (2025). That is, the question "can it be used to help teach" has a basically yes answer.

**Dispute boundary**: The long-term effect is where the real dispute lies. A randomized controlled trial of about a thousand high-school students found that unguarded GPT-4 tutoring lowered later exam scores by 17%, with students using it as a crutch. A meta-analysis covering 62 studies reported positive effects. The two conclusions pull against each other. Walkington (2025) points out this split, and also reminds us that only 3 of the studies in the meta-analysis were about math, so the evidence base is thinner than the numbers look.

**Strongest arguments compared**:

- Strongest argument for: multiple studies show gains in scores, higher-order thinking, and motivation.
- Strongest argument against: negative transfer in the randomized experiment, and passive acceptance of AI answers.
- The cautious judgment right now: the design details of the tool matter more than the tool itself.

Chapter 11 said a model only works under the conditions written down. Treating AI as an all-purpose teaching tool is the same kind of mistake as using a formula past its domain.

### Question 3: In the AI era, what should math literacy actually measure?

**Consensus boundary**: The OECD's PISA 2022 framework gives a clear definition. Math literacy is an individual's ability to reason mathematically, construct and interpret models in real-world situations. It includes deductive and inductive reasoning, and also the modeling cycle of translating a situation into math. This is a framework consensus at the level of scientific theory, published in 2023.

**Dispute boundary**: The framework itself is stable, but the testing methods are changing. The dispute is: when computing tools are at hand, should procedural fluency still carry a high weight? One side argues for tilting toward modeling and judgment, leaving computation to tools. The other side worries that basic skills will be hollowed out, and reasoning will lose its foundation. The academic world has no agreed-on mix yet, which is why assessment bodies in different countries are still trying things out.

**Strongest arguments compared**:

- Strongest argument for: real work depends more on modeling and judgment.
- Strongest argument against: once the intuition is gone, turning the tool off brings you back to zero.
- The cautious judgment right now: learn the hand-built intuition first, then talk about using tools.

The modeling cycle PISA tests — translate reality into math, compute, then translate back — is exactly the core move of Chapter 11.

## Industry & Practice Progress

For Question 1, compare human grading of olympiad solutions with AlphaProof’s use of Lean to check formal proofs. For the latter, translate the formal statement back into ordinary language and compare each assumption with the original problem.

Corresponding to Question 2: classroom pilots have shifted focus from "can we use it" to "how do we use it without hurting learning." The mainstream approach is to block direct answers and require the AI to ask before it tells. Teacher training and usage guidelines are also being put on the agenda; see Awang et al. (2025) for the systematic review.

Corresponding to Question 3: assessment bodies in several countries are studying new item types that allow tool use. The PISA framework has already made modeling and reasoning the main dimensions, providing a public base for later reform. The share of real-situation items keeps rising in the field.

## How Experts Learn & Judge

**Methods**: When an expert gets a conclusion, they first estimate the order of magnitude, then work it out by hand. If the magnitudes do not match, something is wrong with the understanding. They also re-derive the conclusion themselves instead of copying it. When they meet a new tool, they build a few small examples to test it, and see how it does on problems with known answers.

**Habits**:

- When reading a conclusion, look for the source first.
- After using a model, go back and check its assumptions.
- Record the cases where your own judgment was wrong.

**Signals**: Experts slow down and think again when the following signals appear.

1. The conclusion rests on a single source.
2. The model refuses to explain its intermediate steps.
3. Accuracy is high, but it falls apart when the problem type changes.
4. The data update date is earlier than the conclusion date.

Learning to spot these signals lasts longer than any formula. Formulas go out of date. The way of judging "is this evidence hard enough" does not.

Estimating order of magnitude, re-deriving conclusions, checking assumptions — these three habits run through the whole math path.

## Sources

- OECD (2023). *PISA 2022 Assessment and Analytical Framework*.
  DOI: [10.1787/dfe0bf9c-en](https://doi.org/10.1787/dfe0bf9c-en)
- Pepin, B., Buchholtz, N., Salinas-Hernández, U. (2025).
  *A Scoping Survey of ChatGPT in Mathematics Education*.
  DOI: [10.1007/s40751-025-00172-1](https://doi.org/10.1007/s40751-025-00172-1)
- Walkington, C. (2025).
  *The implications of generative artificial intelligence for mathematics education*.
  DOI: [10.1111/ssm.18356](https://doi.org/10.1111/ssm.18356)
- Awang, A. A., Yusop, F. D., Danaee, M. (2025).
  *Current practices and future direction of artificial intelligence in mathematics education: A systematic review*.
  DOI: [10.29333/iejme/16006](https://doi.org/10.29333/iejme/16006)
- AlphaProof (2025). *Nature*, Nov 2025.
  Trust mechanism: each reasoning step independently verified by the Lean kernel.
- AlphaGeometry (2024). *Nature* 625; and AlphaGeometry 2.
- FunSearch (2024). *Nature*.
- GNoME (2023). *Nature* 623/624.
- Klowden & Tao (2026).
  arXiv: [2603.26524](https://arxiv.org/abs/2603.26524)
- Bastounis et al. (2026).
  arXiv: [2610.08144](https://arxiv.org/abs/2610.08144)
- [Google DeepMind, 2025 Olympiad report](https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/)

Back to the main entry, see [Introduction](../introduction.md).
To see the progress and checkpoints for this path, see [Learning path](../learning_path.md).
