<!--
## Sync Impact Report
- Version change: 1.1.0 → 1.1.1 (2026-12-20, PATCH clarification)
- Amended sections:
  - VIII. Reconstruction Pedagogy — anchor-line scope clarified to every key formula (formula cluster), matching FR-016 and the authoring contract; machine check: ≥1 anchor line per chapter with display formulas
  - Content Standards — discovery-element gate precisified: ≥2 停下来想一想 blocks, insight naming (你刚才发现了什么), thinking-moves footer (这一章你练的思考动作), and formula anchor lines are machine-enforced by scripts/validate_book.py
- Templates synced:
  - ✅ .specify/templates/plan-template.md — Constitution Check now includes Principle VIII (2026-12-20)
- Removed sections: None
- Follow-up TODOs: None
- Prior amendment (1.0.0 → 1.1.0, 2026-12-20):
  - Added VIII. Reconstruction Pedagogy (重建式发现)
  - Amended III. Plain Language (natural-prose clause; retired rigid sentence-length caps)
  - Amended Content Standards (reconstruction-element + natural-prose gates) and Writing Workflow
-->

# Hello World Constitution

## Core Principles

### I. Cognitive Science Foundation

All content MUST be grounded in established cognitive science and psychology research.
Learning structures must follow evidence-based practices:

- Spaced repetition concepts embedded in chapter design
- Progressive disclosure — introduce concepts before complexity
- Dual coding — pair abstract ideas with concrete examples
- Retrieval practice — include reflection prompts, not just passive reading

**Rationale**: Books built on how humans actually learn outperform
information-dump approaches. Every chapter should feel effortless
because the cognitive load is intentionally managed.

### II. Concise First

Every passage MUST be as short as possible while remaining complete.
Remove filler. Remove redundancy. Remove hedging.

- One idea per paragraph
- Paragraphs under 5 sentences unless complexity demands it
- Chapters scoped to a single learning outcome
- If it can be said in 10 words, do not use 20

**Rationale**: Reader attention is finite. Conciseness respects their time
and improves retention. Verbose explanations create the illusion of
depth without actual understanding.

### III. Plain Language

Write for comprehension, not for impressing. Use simple words.
Short sentences. Active voice.

- Avoid jargon unless the term itself is the subject being taught
- Define technical terms on first use, in-line, not in footnotes
- Use concrete examples before abstract definitions
- Write at or below a high-school reading level
- Write connected explanatory paragraphs — one main idea each,
  usually 2–5 complete sentences; there is NO rigid sentence-length
  cap (mechanical caps produce staccato fragments that read as
  machine-generated)
- Avoid a high share of very short fragments and unnecessarily
  tangled sentences; vary rhythm for flow
- Never use performative intimacy, empty aphorisms, or
  "显然/简单/只需" (obviously/simply/just) — these dismiss the
  reader instead of teaching them

**Rationale**: Knowledge should be accessible. Plain language is not
dumbed-down — it is distilled. The harder the concept, the simpler
the explanation must be. Natural prose respects the reader's
comprehension AND their ear.

### IV. Factual Integrity

All content MUST be truthful and distinguish clearly between:

- **Established facts** — peer-reviewed, reproducible, consensus-backed
- **Theories** — labeled as such, with their evidentiary status
- **Speculation** — explicitly marked, never presented as fact
- **Pseudoscience** — identified and debunked when relevant, never amplified

No cherry-picking studies. No presenting correlation as causation.
No unsourced claims.

**Rationale**: Trust is the foundation of educational content. Once
broken by mixing fact with fiction, it cannot be recovered. Readers
deserve truth, not comfortable falsehoods.

### V. Knowledge Trap Resolution

Identify and preempt common misconceptions before they take root.
Each chapter MUST address:

- What people typically get wrong about this topic
- Why the misconception feels intuitive (and why it fails)
- The correct mental model, stated explicitly

**Rationale**: Unlearning is harder than learning. By surfacing
knowledge traps early, we prevent readers from building on
faulty foundations.

### VI. Reader Enjoyment

Reading MUST be pleasant, not painful. Design for flow:

- Smooth transitions between sections
- Varied sentence rhythm — not monotonous
- Occasional warmth, humor, or humanity where appropriate
- Visual breathing room — whitespace, short sections, clear headings
- No walls of text

**Rationale**: Enjoyable reading gets finished. Finished reading
creates understanding. If the reader quits, nothing was taught.

### VII. Values Advocacy

Content MUST advocate for positive values:

- Intellectual honesty over comfort
- Curiosity over certainty
- Empathy over judgment
- Critical thinking over blind acceptance

Never preach. Model the values through how content is written.

**Rationale**: Education shapes worldview. We choose to shape it
toward truth, openness, and human flourishing.

### VIII. Reconstruction Pedagogy (重建式发现)

Quantitative, logical, and formal content MUST be taught by guided
reconstruction, not explanation. The reader discovers the pattern
from everyday experience before any formula or technical term is
named.

- Chapters open with a concrete real-world scene, not a definition
- At key turning points, a stop-and-think prompt (停下来想一想)
  asks the reader to predict before the text reveals the surprising
  fact — prediction before feedback is what makes the insight stick
- After each discovery, the text names the insight explicitly
  (你刚才发现了什么) so the reader knows what they now possess
- Formulas appear only AFTER the reader has found the pattern,
  introduced as "what you just found" — never as given knowledge
- Every key formula (formula cluster) is followed by an anchor line:
  a recall path back to its discovery scene (忘了这条公式，回到[场景]
  重新走一遍就行), so forgetting the formula never means losing the
  knowledge; every chapter with display formulas must contain at least
  one anchor line (machine-enforced)
- The author's voice poses questions and reveals surprises; the
  reader is the protagonist — reconstruction voice (你试试看 /
  先猜一猜), never lecture voice (我给你讲 / 下面介绍)
- Chapters close by naming the thinking moves the reader just
  practiced (这一章你练的思考动作), building transferable
  meta-skills: 先猜再验证、推向极端、找一个反例、拆出隐藏假设、
  回到经验重建

**Rationale**: In an era when facts are instantly searchable, the
durable skill is rebuilding knowledge from experience — formulas
are forgotten, but the ability to re-derive them is permanent.
Content that hands over conclusions trains retrieval; content that
stages discovery trains thinking. This is the book's reason to
exist.

## Content Standards

All book content MUST pass the following quality gates before merge:

- **Factual check**: Every claim traceable to a credible source
- **Pseudoscience audit**: No uncritical presentation of debunked concepts
- **Readability test**: Passes plain-language review (no unnecessary complexity)
- **Conciseness review**: No passage could be shorter without losing meaning
- **Reconstruction check**: Chapters contain the required discovery elements
  (≥2 stop-and-think blocks, insight naming 你刚才发现了什么, thinking-moves
  footer 这一章你练的思考动作, formula anchor lines) — machine-enforced by
  `scripts/validate_book.py`
- **Natural-prose check**: Passes prose metrics without rigid sentence caps —
  the validator reports mean sentence length and short/long-sentence ratios

## Writing Workflow

Chapter creation follows this sequence:

1. **Outline** — Learning objectives, target misconceptions, key facts, and the discovery scenes that anchor each concept
2. **Draft** — Write following all principles above; stage each discovery (stop-and-think → surprising fact → insight naming) before introducing any formula
3. **Review** — Factual integrity check + readability pass + reconstruction-element pass
4. **Revise** — Address findings, cut unnecessary words, verify every formula has an anchor line
5. **Validate** — mdbook build passes, links resolve, formatting clean, validator discovery-element and prose-metric checks pass

## Governance

This constitution supersedes all other writing and development practices
for this project. Amendments require:

- Proposed change documented in writing
- Reasoning tied to project principles (not personal preference)
- Version bump per semantic versioning:
  - MAJOR: Principle removal or redefinition
  - MINOR: New principle or material expansion
  - PATCH: Clarification, wording, typo fix
- Compliance review: All new chapters MUST be checked against
  these principles before merge

**Version**: 1.1.1 | **Ratified**: 2026-05-23 | **Last Amended**: 2026-12-20 (PATCH: clarified VIII anchor-line scope to key formula clusters; precisified machine-enforced discovery elements; synced plan template with VIII. Prior 1.1.0 MINOR added VIII. Reconstruction Pedagogy, amended III. Plain Language natural-prose clause, added reconstruction/natural-prose gates to Content Standards, updated Writing Workflow)
