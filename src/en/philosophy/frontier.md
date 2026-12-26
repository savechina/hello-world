---
title: "Philosophy · Frontier & Expert Perspective"
path: philosophy
lang: en
kind: frontier
as_of: "2026-12-26"
historical: false
sources:
  - "Kahneman, D. (2011). Thinking, Fast and Slow. Farrar, Straus and Giroux."
  - "Nisbett, R. E. (2009). Intelligence and How to Get It. W. W. Norton & Company."
  - "Ioannidis, J. P. A. (2005). Why Most Published Research Findings Are False. PLoS Medicine, 2(8), e124."
  - "AlphaProof (2025). Nature, Nov 2025: each reasoning step independently verified by the Lean kernel"
  - "Klowden & Tao (2026). arXiv:2603.26524"
  - "Bastounis et al. (2026). arXiv:2610.08144"
---

# Philosophy · Frontier & Expert Perspective

This page records questions still under debate, with information current as of December 2026. It does not give standard answers — it only draws the line between what has consensus, what is still disputed, and what the strongest arguments on each side are. When compiling this page, I only wrote statements with sources; unsourced speculation is not included. Reading the eight chapters first and then coming back will bring greater rewards.

## Frontier Academic Questions

### Question 1: Can cognitive biases be "trained away"?

**Consensus boundary**: By 2025, most researchers agree on one thing: cognitive biases are automatic brain mechanisms and cannot be eliminated through a single learning episode. Kahneman admitted in *Thinking, Fast and Slow* (2011) that despite studying biases for decades, he still makes them. These observations are established facts (Source: Kahneman, 2011, *Thinking, Fast and Slow*).

**Dispute boundary**: Can biases be reduced through long-term training? The field is divided here. One camp argues that deliberate practice and feedback can reduce biases in specific domains; the other points out that biases do not transfer between domains — reducing biases in one domain does not help in another. Nisbett (2009) argued in *Intelligence and How to Get It* that statistical thinking and scientific methods can be taught and transferred, but the evidence remains contested.

**Strongest arguments compared**:

- Strongest argument for: training in specific domains does reduce biases in those domains.
- Strongest argument against: biases do not transfer between domains, so training effects are limited.
- Current prudent judgment: training can reduce biases in specific domains, but do not expect a permanent fix.

Behind this question are the moves practiced in chapters 03 and 04: knowing about biases does not stop you from making them, but deliberate practice lets you catch them faster when you do.

### Question 2: How severe is the reliability crisis in scientific research?

**Consensus boundary**: The consensus is that the problem exists. Ioannidis (2005) pointed out in *Why Most Published Research Findings Are False* that most published research findings are probably false, due to small samples, poor control group design, publication bias, and other reasons (Source: Ioannidis, 2005, *PLoS Medicine* 2(8): e124). This observation is an established fact, and subsequent large-scale research has confirmed the reproducibility crisis. On the side of remedies, 2024–2026 added a new case: shifting part of the "verification" from human judgment to machines. In AlphaProof (Nature, Nov 2025), every step of the reasoning is verified independently by the Lean kernel — generation belongs to the model, verification to the kernel — which is the machine version of the same idea behind open science's demand for transparent, reproducible methods.

**Dispute boundary**: How severe is the crisis? One camp argues that most research findings are indeed unreliable and that research methods and publication mechanisms need thorough reform; the other points out that Ioannidis' model assumed extreme conditions, and the real situation is not that bad, and that the reproducibility crisis is mainly concentrated in psychology and medicine, with other fields having fewer problems. The new machine-verification road is itself being examined: Klowden & Tao (arXiv 2603.26524) show that headline results and insider detail are two different things — a formally valid proof is not the same as a faithful translation of the content — and Bastounis et al. (arXiv 2610.08144) challenge the evaluation claims of such systems systematically. In other words, checkable does not mean checked, and formal validity does not mean faithful translation.

**Strongest arguments compared**:

- Strongest argument for: large-scale reproducibility studies show many published findings cannot be replicated; and the Lean kernel's step-by-step independent checking turns "which step is trustworthy" into a question a machine can answer.
- Strongest argument against: Ioannidis' model assumed extreme conditions; the real situation is not that bad; and formal validity does not equal faithful translation (Klowden & Tao, 2026; Bastounis et al., 2026).
- Current prudent judgment: a single study is not enough to settle a question; machine verification can block "wrong steps" but not "unfaithful translation" — both layers need checking.

Behind this question is the move practiced in chapter 07: evaluate the weight of evidence — look at sample, control group, correlation vs causation, reproducibility.

### Question 3: Can philosophy training improve everyday decision quality?

**Consensus boundary**: The consensus is that philosophy training improves critical thinking ability. Multiple studies show that students who study philosophy and logic perform better on critical thinking tests (Source: Nisbett, 2009, *Intelligence and How to Get It*, Chapter 8).

**Dispute boundary**: Can philosophy training transfer to everyday decision-making? One camp argues that the core moves of philosophy training (building frameworks, identifying facts, checking biases, evaluating evidence) can transfer to any domain; the other points out that philosophy training mainly improves critical thinking in academic settings, and everyday decisions are more influenced by emotions, habits, and environment, so the effect of philosophy training is limited.

**Strongest arguments compared**:

- Strongest argument for: the core moves of philosophy training are general and can transfer.
- Strongest argument against: everyday decisions are more influenced by emotions and habits, so philosophy training effects are limited.
- Current prudent judgment: philosophy training can improve thinking ability, but deliberate practice is needed to transfer it to everyday decisions.

Behind this question are the moves practiced in chapters 04 and 08: converting declarative knowledge into procedural knowledge requires deliberate practice.

## Industry & Practice Progress

Corresponding to Question 1: EdTech products have begun introducing "bias training" modules, using gamification to help users identify and counter cognitive biases. Effect evaluations show that biases in specific domains can indeed be reduced, but transfer effects are limited.

Corresponding to Question 2: The academic community is promoting the open science movement, requiring research pre-registration, data sharing, and method transparency to improve research reproducibility. More and more journals require authors to share raw data and analysis code. Meanwhile, a new thread has come from AI proof research: the Lean kernel's step-by-step independent verification (AlphaProof, Nature, Nov 2025) shows what "every step is checkable" looks like, and similar mechanisms are being discussed for checking argument steps. The 2026 critiques followed right along — Klowden & Tao's (arXiv 2603.26524) "title vs insider detail" and Bastounis et al.'s (arXiv 2610.08144) critique of evaluation claims — reminding everyone that machine-verification results must also be read with a weight-of-evidence mindset.

Corresponding to Question 3: More and more companies and schools are introducing philosophy training courses, teaching employees and students critical thinking. Effect evaluations show that philosophy training does improve thinking ability, but long-term practice is needed to transfer it to everyday decisions.

## How Experts Learn & Judge

**Methods**: When experts receive a conclusion, they first check the source and weight of evidence, then judge the reliability of the conclusion. They also re-derive the argument themselves rather than copying it. When encountering a new viewpoint, they first build the steelman version, then decide whether to agree.

**Habits**:

- When reading a conclusion, first find the source.
- After using a model, go back and check its assumptions.
- Record cases where their own judgment was wrong.

**Signals**: When the following signals appear, experts slow down and think again.

1. The conclusion relies entirely on a single source.
2. The sample is too small, or there is no control group.
3. Correlation is treated as causation.
4. The research cannot be replicated.

Learning to recognize these signals is more durable than memorizing any conclusion, because conclusions become outdated, but the way to judge "is this evidence hard enough" does not.

Check sources, evaluate evidence, re-derive arguments — these three habits run through the entire philosophy path.

## Sources

- Kahneman, D. (2011). *Thinking, Fast and Slow*. Farrar, Straus and Giroux.
- Nisbett, R. E. (2009). *Intelligence and How to Get It*. W. W. Norton & Company.
- Ioannidis, J. P. A. (2005). *Why Most Published Research Findings Are False*. PLoS Medicine, 2(8), e124.
- AlphaProof (2025). *Nature*, Nov 2025.
  Trust mechanism: each reasoning step independently verified by the Lean kernel.
- Klowden & Tao (2026).
  arXiv: [2603.26524](https://arxiv.org/abs/2603.26524)
- Bastounis et al. (2026).
  arXiv: [2610.08144](https://arxiv.org/abs/2610.08144)

Back to the main entry, see [Introduction](../introduction.md).
To see the progress and checkpoints for this path, see [Learning Path](../learning_path.md).
