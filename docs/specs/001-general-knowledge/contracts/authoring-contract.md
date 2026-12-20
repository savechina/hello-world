# Content Authoring Contract

**Feature**: `001-general-knowledge` | **Version**: 2.1 | **Date**: 2026-12-20

Machine-checkable interface contract for authors and future tooling. Normative keywords: MUST, SHOULD, MAY.

## 1. File locations and naming

- Chapters MUST live at `src/<lang>/<path>/<NN>-<slug>.md`.
  - `<lang>` ∈ `{zh, en}` (extensible).
  - `<path>` ∈ `{philosophy, society, self-life, common-sense, natural-world, math}`.
  - `<NN>` is a zero-padded order number (`01`, `02`, …), matching frontmatter `order`.
  - `<slug>` is lowercase ASCII kebab-case.
- Each path MUST have `src/<lang>/<path>/graph.json` (canonical; `.yml` permitted by spec) and `src/<lang>/<path>/frontier.md`.
- Supporting pages per language MUST live at: `src/<lang>/{about-hello,introduction,learning_path,faq,glossary,mental_models,values}.md`.
- Static images MUST live under `src/images/` and be referenced with relative paths (e.g., `../../images/parabola.svg`).
- `src/SUMMARY.md` MUST list every chapter, review page, frontier page, and supporting page under its language section in order. Part Titles MUST use level-1 `#` headings (`##`/`###` are ignored by mdBook); the Chinese slice uses `# 中文 · 开始阅读` and `# 中文 · 数学路径`, with README labeled `总览`.

## 2. Frontmatter

Every chapter MUST begin with YAML frontmatter conforming to `contracts/chapter-frontmatter.schema.json`. Immediately after the closing `---` delimiter, the chapter body MUST start with a visible `# H1` whose text exactly matches frontmatter `title`; `scripts/mdbook_frontmatter.py` strips the leading YAML block at build time so source metadata is never rendered to readers.

Required keys: `title`, `path`, `lang`, `difficulty`, `order`, `misconceptions` (≥1), `sources` (≥1 credible source), `prerequisites` (relative links; `[]` allowed for a first chapter), `estimated_read_minutes` (integer 1–5), `concepts` (≥1 graph node id), `assessment_points` (≥1 graph node id), `models` (≥1), `values` (≥1 from canonical list: `rationality`, `integrity`, `curiosity`, `empathy`, `critical-thinking`, `long-termism`, `prudence`).
Conditional: `math` chapters MUST set `self_check: true`.
Optional: `cross_refs`.

Every substantive claim MUST be traceable to a credible source — cited inline (e.g., footnote/link) or listed in the chapter's `sources` frontmatter; no unsourced claims (FR-004, Constitution IV).

`frontier.md` MUST conform to `contracts/frontier-frontmatter.schema.json` (`title`, `path`, `lang`, `kind: frontier`, `as_of` ISO date, `sources` ≥1, optional `historical`).

### 2.1 Cognitive science design (Constitution I)

- **Progressive disclosure**: chapters are ordered foundation → breadth; later chapters build on earlier ones.
- **Retrieval practice**: every chapter ends with a static non-graded knowledge check; `math` uses the "自己重新发明" format.
- **Spaced repetition**: every chapter includes a short recall/review hook to an earlier chapter; every path has a mid-path stage review and a path-end comprehensive review.
- **Dual coding**: pair abstract ideas with concrete examples and, where useful, diagrams/formulas.

### 2.2 Chapter templates (FR-021)

**Standard template (non-math paths):**
1. 本章适合谁 / Who this is for
2. 你会学到什么 / What you will learn
3. 前置要求、路径位置与预计阅读时间 / Prerequisites, path position & estimated reading time
4. 开篇引语/故事 / Opening quote or story
5. 历史脉络 / Historical context (with timeline)
6. 核心概念 / Core concept (progressive; one concept per paragraph)
7. 常见误区 / Common misconceptions
8. 实例与图表 / Examples, formulas & diagrams
9. 仁言曰 / 作者说
10. 实践应用 / Practical takeaway
11. 小结与下一步 / Summary & next steps
12. 知识检查 / Knowledge check (static, non-graded)

**Math path template ("reinvent from intuition"):**
1. 本章适合谁 / 你会学到什么 / 前置要求、路径位置与预计阅读时间
2. 从一个直觉问题或日常现象开始（开篇引语/故事）
3. 历史脉络：直觉如何误导人们（含时间线）
4. 核心概念：从直觉一步步重新发明（自问自答/对话体可选）
5. 常见误区：为什么错直觉感觉对、为何失败
6. 实例、公式与图表
7. 仁言曰 / 作者说 + 实践应用
8. 小结与下一步
9. 自己重新发明 / Reinvent It Yourself（静态知识检查）

### 2.3 Path metadata and review cadence (FR-022/FR-023)

- `prerequisites` MUST list prior chapter links; `estimated_read_minutes` MUST be 1–5.
- `learning_path.md` MUST display each chapter's prerequisites, difficulty, estimated read time, and checkpoints aligned with learning objectives/knowledge check; include static printable progress checklists per path (FR-029).
- Each path MUST include a mid-path stage review **section** at the end of the `order: 5` chapter (or closest midpoint): collapsible core points + comprehensive self-check.
- Each path MUST include a path-end comprehensive review/self-check chapter (counts within the 8–14-piece budget; math: `14-comprehensive-self-check.md`, order 14).
- Both reviews use static retrieval prompts (no interactive quiz UI).

### 2.4 Knowledge graph and assessment points (FR-027)

- `graph.json` MUST conform to `contracts/graph.schema.json`.
- Nodes MUST cover `concept`, `mental_model`, and `assessment_point`; edges MUST use `prerequisite`, `related`, or `cross_path` (with `target_path`).
- Every chapter MUST reference ≥1 `concept` and ≥1 `assessment_point` resolving to this path's graph nodes; every node's `chapter` must exist.
- Prerequisite edges MUST be acyclic; `cross_path` targets MUST exist in the target path graph.
- A Mermaid diagram rendered from the graph data MUST be included at path level (e.g., in the path's front matter/review or `learning_path.md`).

### 2.5 Frontier & Expert Perspective (FR-028)

- `frontier.md` (per path) MUST contain:
  - **2–3 Frontier Academic Questions**, each with consensus/dispute boundary and strongest arguments;
  - **Industry & Practice Progress** for each question (latest developments);
  - **How Experts Learn & Judge** (methods/habits/signals);
  - **Sources** and an `as_of` ISO date.
- If `as_of` is older than 12 months, the page MUST be reviewed or explicitly marked `historical: true`.
- Chapters MAY link to related frontier questions.

### 2.6 Mastery loop (FR-029)

Every path MUST provide a static mastery loop:
1. chapter assessment points (frontmatter/graph);
2. stage self-test mastery criteria (explain in own words / re-derive / give an example);
3. remediation guidance mapping unmet criteria back to relevant prerequisite chapters via graph edges, then returning to the stage self-test;
4. static printable progress checklist (Markdown checkboxes) in `learning_path.md`.

No runtime tracking or AI-driven dynamic path is required in Phase 1.

### 2.7 Mental models and universal values (FR-025/FR-030)

- Every chapter MUST list ≥1 `models` entry; all model names MUST appear in `mental_models.md` (cross-path latticework overview with cross-disciplinary connections and inversion/checklists).
- Every chapter MUST list ≥1 `values` entry from the canonical list; `values.md` MUST summarize the values themes with cases and reflection prompts.
- Values MUST be modeled through reasoning, never preached (FR-009).

## 3. Evidentiary labels and sources (FR-004)

Claims MUST be labeled as one of: **established fact**, **scientific theory**, **hypothesis**, or **debunked pseudoscience**. Consistency of terms is mandatory. Every substantive claim MUST be traceable to a cited source. Labels should be woven into natural sentences (e.g., "这在学界已是确立的事实") rather than stamped as bold prefixes with a separate "来源：" line; sources should likewise be integrated into the sentence flow. The four label terms and source traceability remain mandatory — only the presentation format is guided.

## 4. Misconceptions (FR-007)

Each chapter MUST name the misconception in frontmatter `misconceptions` AND in the body explain:

1. what people get wrong,
2. why it feels intuitive, and
3. the correct mental model.

## 5. Formulas (FR-018, `math` path mandatory; elsewhere optional)

- Inline: `$...$` — e.g. `$a^2 + b^2 = c^2$`.
- Display: `$$...$$` on its own block.
- Chinese text inside math MUST use KaTeX text mode: `$\text{速度} = \frac{\text{路程}}{\text{时间}}$`.
- Delimiters MUST be balanced; no lone `$`.
- MUST NOT use `\(...\)`, `\[...\]`, or MathJax/CDN scripts.
- Formula must be pre-rendered at build time by `mdbook-katex`; built HTML must contain rendered KaTeX markup and no raw delimiters.
- Avoid unescaped `*`/`_` inside math; author clean LaTeX.

## 6. Charts and diagrams (FR-019, `math` path mandatory; elsewhere optional)

- **Static images**: SVG preferred (PNG allowed); commit under `src/images/`; include descriptive alt text: `![alt](path)`.
- **Mermaid text diagrams**: fenced ```` ```mermaid ```` blocks; used for historical timelines, flow/relationship diagrams. Source stays in Markdown.
- No interactive charting libraries (Chart.js, Plotly runtime, etc.).
- Data charts SHOULD cite a data source in the caption.
- Each path MUST include a historical timeline; Mermaid preferred (SC-003).

## 7. Knowledge checks / self-checks (FR-017/FR-020)

- Every chapter MUST end with a static, non-graded active-recall/knowledge-check prompt (collapsible `<details>` reference points/answers allowed); no interactive quiz system, scoring, or quiz UI.
- `math` chapters MUST use the "自己重新发明 / Reinvent It Yourself" self-check format (FR-017).
- `math` path MUST end with a comprehensive self-check.
- Stage and path-end reviews MUST include comprehensive self-checks (FR-023).

## 8. Style, cognitive load, and voice (FR-015/FR-016/FR-024)

- "Reinvent from intuition": start from intuition/first principles, derive concepts, avoid jargon and rote formulas.
- Dialogue/self-questioning exposition (对话体) MAY be used across any path when it helps move the reasoning forward; restrained humor allowed; do not copy 《烧掉数学书，重新发明数学》's chapter structure or passages. Decorative rhetorical questions or performative asides MUST NOT replace explanation.
- **Plain-language explanation**: write as if explaining the idea to a curious friend in plain Chinese, not as a textbook summary or motivational speech. On first use, each technical term MUST be paired with an everyday phrase or concrete example before or alongside its formal notation; concrete examples SHOULD precede abstract definitions. Explain the chain from a familiar situation to the concept; do not merely list conclusions. Each math chapter's core concept SHOULD include at least one explicit self-questioning exchange (`你可能会问：…`) or equivalent direct dialogue that advances the derivation.
- **Reader UI / visual style**: use the custom `assets/css/reader-theme.css` and `theme/pagetoc.*`; visible chapter H1 titles, `开篇` story ledes, `仁言曰` callouts and static self-check cards MUST remain recognizable; right-side page TOC derives from H1–H4 headings inside the content, so heading text MUST be meaningful out of context. Do not hard-code visual styling in Markdown and do not add external assets/CDNs.
- **Natural prose and pacing**: write coherent paragraphs, usually 2–5 complete sentences each, with one main idea per paragraph. There is NO rigid Chinese sentence-length ceiling: the former ≤20-character cap is retired because it produced fragmented AI-style staccato prose. Chinese sentences should be complete and explanatory, commonly averaging around 25–35 characters; avoid both a high share of very short fragments (≤12 characters) and genuinely tangled sentences (>60 characters). Do NOT put every sentence on its own line or stack slogan-like fragments. Descriptive subheadings or visual breaks every 200–300 characters/words remain welcome for navigation, but not at the cost of coherent explanation. Summaries at chapter, path, and book levels; progressive complexity.
- **Voice**: encouraging, supportive, non-textbook; use "你/我们" and plain everyday language; first-person asides only when genuinely useful, never performative intimacy ("它骗过很多人，也骗过我") or empty aphorisms. Acknowledge difficulty, celebrate small wins, and avoid "显然/简单/只需" and "obviously/simply/just". `仁言曰` should make a concrete, grounded point rather than a generic moral slogan.
- Values (FR-009/FR-030): model intellectual honesty, curiosity, empathy, critical thinking, and related themes through reasoning and examples; never preach.

### 8.1 Math path (FR-015)

- Start from Grade 9 knowledge; no above-curriculum prerequisites; not exam-drill or score-ranking oriented.
- Each piece derives concepts from first principles and ends with a self-check.

### 8.2 Other paths — quantitative/logical/formal content (FR-016)

- Where a chapter covers quantitative, logical, or formal material, apply the same intuition-first, no-jargon style.
- Other narrative chapters follow plain language and conciseness; self-checks optional unless the chapter contains formal content.

### 8.3 Reconstruction methodology (Burn Math Book style)

The book does NOT explain concepts to the reader. It guides the reader to DISCOVER concepts from their own experience. The difference:

- **Explanatory (OLD)**: Author presents a scenario → author explains the principle → formula appears → reader understands.
- **Reconstruction (NEW)**: Author presents a scenario → reader makes a prediction → reader's prediction is wrong or incomplete → reader discovers why → the pattern emerges → formula appears as "what you just discovered".

#### Required elements in every chapter

1. **停下来想一想 blocks** (2–3 per chapter; at least 2, validator-enforced): At key turning points where the reader's intuition is about to be challenged, insert:

   ```markdown
   > **停下来想一想**：[Question that triggers the reader's intuition]
   > 凭直觉先答，别急着往下看。
   ```

   These go in the 开篇 and 核心概念 sections. The question MUST be answerable from the reader's own experience, not from prior math knowledge.

2. **你刚才发现了什么 reflections**: After each 停下来 block, reveal the reader's likely prediction, then the surprising fact, then name the insight:

   ```markdown
   大多数人的直觉是...[likely prediction]。
   但实际上...[surprising fact]。

   **你刚才发现了什么**：[the insight the reader just had, stated plainly]
   ```

3. **Formula placement rule**: Formulas appear ONLY AFTER the reader has discovered the pattern through the guided questions. The formula MUST be introduced with phrasing like "你刚才发现的东西，用数学写下来就是：" — NOT "公式是：" or "定义是：".

4. **Anchor lines**: After each key formula (formula cluster), add one line tying it to its reconstruction path (every chapter with display formulas must have at least one; validator-enforced):

   ```markdown
   忘了这条公式，回到[具体场景]重新走一遍就行。
   ```

5. **Voice**: Use "你试试看" / "你猜猜" / "先写下一个数" — NOT "我给你解释" / "让我们来看" / "下面介绍". The reader is the protagonist; the author is a guide who poses questions and reveals surprises.

#### What this is NOT

- NOT a quiz or test — the 停下来 blocks have no right/wrong scoring.
- NOT interactive software — everything is static Markdown.
- NOT dialogue-heavy Socratic method — questions are brief and embedded in flowing prose.
- NOT removing the 12-section template — the reconstruction happens WITHIN the existing structure.

## 9. Path-level requirements

- 8–14 knowledge pieces per path (non-math paths 8–10; math path 14 per FR-015; review chapters count within the budget if separate; `frontier.md` does not).
- Reader-facing pages present plain knowledge content — MUST NOT claim 初三 curriculum alignment, name curriculum standards/textbook editions (e.g., 课标, 人教版), or include a curriculum-mapping table (FR-015; validator-enforced).
- ≥1 historical timeline per path.
- Mid-path stage review + path-end comprehensive review/self-check per path.
- Cross-references to related chapters in other paths where relevant.
- Per-path `graph.json` and `frontier.md`.
- Supporting pages per language: `about-hello`, `introduction`, `learning_path`, `faq`, `glossary`, `mental_models`, `values`.

## 10. Build invariants (testable)

| Check | Expected |
|---|---|
| `mdbook build` | exits 0 |
| Chapter frontmatter | validates against chapter JSON Schema; matches directory path/lang/order; required keys present; list fields ≥1 where required |
| `math` chapters | `self_check: true`, closing self-check section present |
| Every chapter | ≥1 misconception explanation, evidentiary labels, traceable source(s), recall hook, cognitive-template sections, knowledge check |
| Each knowledge path | ≥1 historical timeline; mid-path stage review (order 5); path-end comprehensive review/self-check |
| `graph.json` | validates against graph schema; all chapter `concepts`/`assessment_points` resolve; no dangling refs; prerequisite edges acyclic; cross-path edges valid |
| `frontier.md` | validates against frontier schema; required sections; `as_of` present; stale >12 months flagged or `historical: true` |
| Mastery loop | assessment points, criteria, remediation routing to valid prerequisites, static progress checklist in `learning_path.md` |
| Mental models / values | every chapter has ≥1 `models`/`values`; all models/values listed in `mental_models.md` / `values.md` |
| Built HTML | no raw `$...$` / `$$...$$`; no `MathJax.js` or CDN formula script; rendered KaTeX markup present |
| Images | all referenced image paths exist and are copied |
| Mermaid | source blocks retained in Markdown; `src/assets/js/mermaid.min.js` copied to `book/assets/js/mermaid.min.js`; `assets/js/mermaid-init.js` linked and lazy-loads the runtime only on diagram pages; no external CDN |
| SUMMARY | level-1 Part Titles only; README (`总览`), support pages, ordered chapters and frontier are all listed once in the approved order; committed targets exist; no `/en/` entries in the Chinese slice |
| Prose style | natural connected paragraphs (usually 2–5 sentences); no rigid ≤20-character cap or staccato fragment style; average Chinese sentence length ≥20 characters, ≤30% sentences of ≤12 characters, ≤15% sentences over 60 characters; plain-language chain of explanation; no 显然/简单/只需 |
| Readability | ≥90% of chapters meet SC-002 metric (English Flesch-Kincaid Grade ≤ 12; Chinese standard readability index at high-school-accessible level) |
| Editorial gates | SC-014 (standalone paths, values, recall), SC-019 (voice/cognitive load), SC-024 (mastery routing), SC-025 (values modeled not preached) |
