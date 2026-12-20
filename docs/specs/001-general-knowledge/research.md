# Phase 0 Research — Hello World General Knowledge Book

**Feature**: `001-general-knowledge` | **Date**: 2026-12-19

All Technical Context unknowns are resolved below.

## Decision 1: Book engine — mdBook static HTML

- **Decision**: Keep and extend the existing mdBook project (`book.toml`, `src/`, `assets/`).
- **Rationale**: Already present in the repo and matches the spec assumption "delivered as an mdbook (static HTML), readable in any browser." mdBook supports preprocessors, SUMMARY.md navigation, and `additional-js`/`additional-css` (already used for the language switch). No migration needed.
- **Alternatives considered**: Docusaurus/VitePress/custom static site — rejected: new JS toolchain, no stated benefit, would discard existing `book.toml` and language-switch assets.
- **Notes**: Local mdBook is v0.4.52; latest is v0.5.4. Pin compatible preprocessor versions and verify a clean build in quickstart.

## Decision 2: Formula rendering — `mdbook-katex` at build time

- **Decision**: Use the `mdbook-katex` v0.10.0 preprocessor; author inline formulas with `$...$` and display formulas with `$$...$$`; set `no-css = true` and self-host KaTeX CSS/fonts so there is zero runtime CDN dependency; apply `mdbook-mathpunc` v0.2.0 before katex to prevent Chinese punctuation line breaks; Chinese text inside formulas uses KaTeX text mode `\text{...}`.
- **Rationale**: Satisfies FR-018 and SC-012 (offline/weak-network readability, no runtime JS/CDN). Pre-renders to static HTML/CSS at build time. `$`/`$$` delimiters are standard for authors/learners. The preprocessor replaces formulas before the Markdown renderer sees `*`/`_`, avoiding emphasis corruption.
- **Alternatives considered**:
  - mdBook built-in MathJax (`mathjax-support = true`): loads MathJax 2.7.1 from cdnjs at read time (fails offline/weak networks; CDN hardcoded in template), old renderer (Edge bug), `\(...\)`/`\[...\]` delimiters, Markdown can mangle `*`/`_` inside formulas. Rejected after user clarified offline/weak-network requirement.
  - Self-hosted MathJax 3: works offline but still client-side JS and larger configuration surface.
  - Formula images: not machine-readable, breaks search/copy, rejected.
- **Sources**: Context7 mdBook docs (`mathjax-support`, delimiters); mdBook source `crates/mdbook-html/front-end/templates/index.hbs`; `mdbook-katex` README/config; `mdbook-mathpunc`; KaTeX Unicode support docs.

## Decision 3: CJK math typography

- **Decision**: Add `mdbook-mathpunc` preprocessor with `before = ["katex"]`; require `\text{中文}` inside formulas for CJK text.
- **Rationale**: Prevents line breaks between inline formulas and Chinese punctuation, and KaTeX only supports CJK in text mode (system-font fallback). This is required for readable Chinese math pieces.
- **Alternatives considered**: Rely on manual non-breaking spaces — fragile, not enforceable.

## Decision 4: Charts and diagrams — static SVG/PNG + `mdbook-mermaid`

- **Decision**:
  - Static SVG/PNG images (function curves, data charts) committed under `src/images/` and referenced with Markdown image syntax.
  - Text diagrams (historical timelines, flow/relationship diagrams) authored as ```` ```mermaid ```` blocks using `mdbook-mermaid` v0.17.1, installed with local copied assets (`mdbook-mermaid install`) so no CDN is needed.
  - No interactive charting libraries.
- **Rationale**: Matches FR-019 and SC-013; non-interactive reading experience; Mermaid source stays in Markdown (machine-readable, versionable); static images need no JS.
- **Alternatives considered**: Chart.js/Plotly interactive charts — rejected (interactivity not required, adds JS/runtime); Mermaid-only — insufficient for function graphs/data plots; `mdbook-lini` / `mdbook-plotly` — not needed for Phase 1.
- **Note**: Mermaid renders client-side JS; offline requires local assets and JS enabled. Static images need neither.

## Decision 5: Content layout, bilingual structure, and new pages

- **Decision**: Language-first layout `src/<lang>/<path>/<NN>-<slug>.md`, with `lang ∈ {zh, en}` and `path ∈ {philosophy, society, self-life, common-sense, natural-world, math}`. `SUMMARY.md` keeps per-language sections. Each language has seven supporting pages: `about-hello`, `introduction`, `learning_path`, `faq`, `glossary`, `mental_models`, `values`. Each path directory contains `graph.json` (canonical) and `frontier.md`; static images in `src/images/`.
- **Rationale**: Extends existing `src/zh`, `src/en`, `SUMMARY.md` pattern and language-switch (FR-011); path mapping follows existing directories and spec table (`math/`); supporting pages and path metadata cover FR-022/FR-025/FR-028/FR-030.
- **Alternatives considered**: Path-first (`src/<path>/<lang>/`) — rejected: existing language folders and switch flow are language-first; `SUMMARY.md` organizes per language.
- **Note**: Existing empty root-level path dirs (`src/philosophy`, etc.) are superseded by `src/<lang>/<path>/` and removed during implementation.

## Decision 6: Content structure and frontmatter

- **Decision**: Each chapter begins with YAML frontmatter: `title`, `path`, `lang`, `difficulty` (`foundational|intermediate|advanced`), `order`, `misconceptions` (≥1), `sources` (≥1 credible source), `prerequisites` (relative links; may be empty for first chapter), `estimated_read_minutes` (integer 1–5), `concepts` (≥1), `assessment_points` (≥1), `models` (≥1), `values` (≥1 from canonical values list), `cross_refs` (optional list), `self_check` (boolean; required `true` for `math` path). Body follows the applicable cognitive-science chapter template and includes misconceptions, evidentiary labels, traceable citations, a short recall/review hook to an earlier chapter, and a closing knowledge check (math: "自己重新发明").
- **Rationale**: Satisfies FR-004, FR-007, FR-013, FR-014, FR-020–FR-022, FR-025, FR-027, FR-030, SC-010/SC-015–SC-017/SC-020; frontmatter is the machine layer, body is human-readable.
- **Alternatives considered**: No frontmatter (rely on SUMMARY/filenames) — rejected: not machine-readable enough; heavy JSON sidecar files — rejected: duplication/drift (graph.json is the only sidecar for graph data).

## Decision 7: Delivery order and first deliverable

- **Decision**: Deliver the 数学 path first (9 pieces zh + mirror en: 8 content chapters + `09-comprehensive-self-check.md`), together with formula rendering, charts/diagrams, validation infrastructure, and the AI-era metadata; then build out the other five paths.
- **Rationale**: User clarification "先补充数学知识"; math path has no blog source and best validates the "reinvent from intuition" template + rendering pipeline end-to-end.
- **Alternatives considered**: Start with blog-derived paths — rejected: user explicitly prioritized math.

## Decision 8: Validation approach

- **Decision**: Four layers:
  1. Build gate: `mdbook build` exits 0 (with preprocessors installed).
  2. `scripts/validate_book.py` (Python 3.11+; PyYAML + jsonschema):
     - chapter frontmatter against `contracts/chapter-frontmatter.schema.json`, path/lang/order vs directory/filename, ≥1 misconception/sources/concepts/assessment_points/models/values; `self_check: true` for `math`; balanced `$`/`$$`; images exist; SUMMARY coverage; local links resolve;
     - per-path `graph.json` against `contracts/graph.schema.json`; graph integrity: no dangling node/chapter refs, prerequisite edges acyclic, every chapter's `concepts`/`assessment_points` resolve;
     - `frontier.md` against `contracts/frontier-frontmatter.schema.json`; required sections and `as_of` date present; `as_of` older than 12 months flagged for review or marked historical;
     - required chapter template sections per path type (FR-021), cognitive-load/voice checks (SC-019), ≥1 Mermaid `timeline` per path (SC-003), ≥1 non-graded knowledge-check section per chapter (FR-020), recall hooks (SC-014);
     - mastery-loop artifacts (assessment points, mastery criteria, remediation routing, static progress checklist in `learning_path.md`) per path (FR-029/SC-024).
  3. Post-build HTML checks: no raw `$...$`/`$$...$$`, no MathJax/CDN script, pre-rendered KaTeX markup; Mermaid source retained in Markdown and local `mermaid.min.js`/`mermaid-init.js` configured with no external CDN; referenced images copied.
  4. Editorial gates (SC-002/SC-014/SC-019/SC-024/SC-025): readability metrics (English Flesch-Kincaid Grade ≤ 12; Chinese standard readability index at high-school-accessible level), values modeled not preached, each path standalone, spaced-review hooks present, voice/dialogue review, content freshness reviews.
- **Rationale**: Testable, low-dependency, offline; aligns with SC-001–SC-025 and constitution Writing Workflow step 5.
- **Alternatives considered**: Manual spot-check only — rejected (no regression guard); mdbook-linkcheck — optional, not required for Phase 1.

## Decision 9: Scope of formula/chart usage

- **Decision**: 数学 path MUST use formulas and charts/diagrams; other five paths MAY use them where valuable (data charts, science diagrams, Mermaid timelines) without per-piece requirement.
- **Rationale**: User clarification; consistent with SC-003 (each path has a historical timeline) and preserves flexibility for narrative paths.
- **Relationship to timelines**: FR-019 says Mermaid use is optional for non-math paths; SC-003 requires a historical timeline per path. Validator prefers Mermaid but accepts an equivalent historical-timeline artifact for non-math paths (to keep FR-019 "MAY" and SC-003 consistent); math uses Mermaid timeline. (Contracts/validator wording should say "Mermaid preferred".)

## Decision 10: Non-interactive feedback, level lookup, and knowledge checks

- **Decision**:
  - SC-005 feedback: post-launch optional external feedback form linked from FAQ; no feedback UI in the static build.
  - SC-009 level lookup: static `learning_path.md` grouped by foundational/intermediate/advanced with prerequisites, difficulty, estimated read time, and checkpoints (FR-022); no interactive filter required.
  - FR-020 knowledge checks: static, non-graded active-recall prompts at every chapter end; collapsible `<details>` reference points/answers allowed; no interactive quiz/scoring UI; math uses "自己重新发明" self-check.
- **Rationale**: Preserves the reading-only static-book constraint and clarifications (no interactive quiz).
- **Alternatives considered**: Interactive feedback widget / client-side difficulty filter / quiz engine — rejected: contradicts static assumption and adds unnecessary JS state.

## Decision 11: Cognitive-science chapter templates, cognitive load, voice

- **Decision**:
  - Non-math paths use the standard template: 本章适合谁 → 你会学到什么 → 前置要求/路径位置/预计阅读时间 → 开篇引语/故事 → 历史脉络 → 渐进核心概念 → 常见误区 → 实例与图表 → 仁言曰 → 实践应用 → 小结与下一步 → 知识检查.
  - 数学 path uses a dedicated "reinvent from intuition" template integrating the same required elements around first-principles derivation: self-assessment/objectives/prerequisites → intuitive question/story → how intuition led people astray (history + timeline) → step-by-step reinvention core concept → misconceptions → examples/formulas/diagrams → 仁言曰 + practical takeaway → summary/next → 自己重新发明.
  - FR-024 natural prose + voice guidance: one main idea per paragraph with connected complete sentences; no rigid Chinese ≤20-character cap; avoid staccato ≤12-character fragments and tangled >60-character sentences; plain-language causal explanations, optional dialogue, no performative intimacy or empty slogans; summaries at chapter/path/book levels; progressive complexity; supportive non-textbook voice.
- **Rationale**: Adopts hello-rust docs cognitive science practices and user clarifications; reduces cognitive load, supports retrieval practice and engagement.
- **Alternatives considered**: Keep only blog 5-part prose or inclusive math-only style — rejected; not enough cognitive scaffolding.

## Decision 12: Learning-path metadata, stage reviews, mastery loop

- **Decision**:
  - Every chapter frontmatter includes `prerequisites` and `estimated_read_minutes` (1–5); `learning_path.md` shows prerequisites, difficulty, estimated reading time, and checkpoints.
  - Every path includes: per-chapter recall hooks; a mid-path stage review section at the end of the `order: 5` chapter (closest midpoint) with collapsible core points + comprehensive self-check; and a path-end comprehensive review/self-check chapter counting within the 8–10-piece budget.
  - Mastery loop artifacts: assessment points in frontmatter/graph; stage self-test mastery criteria (explain in own words / re-derive / example); remediation routing from unmet criteria to prerequisite chapters via graph edges; static printable progress checklist (Markdown checkboxes) in `learning_path.md` per path.
- **Rationale**: Directly implements spaced repetition/retrieval practice and mirrors hello-rust `review-basic`/`review-advance` + skill-tree checkpoints, while staying static and offline.
- **Alternatives considered**: No mid-review, math-only path-end review, or runtime mastery tracking — rejected by user clarifications; runtime tracking conflicts with Phase 1 static scope.

## Decision 13: Static AI-era learning layer — per-path knowledge graph + assessment points

- **Decision**: Canonical graph file per path: `src/<lang>/<path>/graph.json` conforming to `contracts/graph.schema.json`:
  - nodes: `concept` / `mental_model` / `assessment_point` (id, label, chapter, optional criteria/description);
  - edges: `prerequisite`, `related`, `cross_path` (with target path for cross-path links);
  - chapters reference nodes via frontmatter `concepts`/`assessment_points`; Mermaid graph rendered from the same data is included at path level.
  - Phase 1 includes content + metadata only; no online AI service/dynamic personalization/tutor (FR-026/SC-021).
- **Research basis** (2026 methods): AI "three-question" learning method — extract consensus mental models, identify frontier controversies, generate discriminating tests + follow-up gap diagnosis; knowledge-graph + LLM adaptive learning research (e.g., ACL 2026 PersonaPath; AAAI 2026 KnowLP; 2026 KG-LLM KLAP) shows prerequisite-aware graphs + master states improve path coherence/efficiency; retrieval practice/spaced repetition studies (2026 systematic reviews/RCTs) show durable gains from structured active recall.
- **Rationale**: Makes the book machine-ready for future AI-era learning features while remaining a static book; per-path graph is easier to author/validate than a global graph; edges support prerequisite remediation and cross-path latticework.
- **Alternatives considered**: global single graph — rejected for Phase 1 authoring/validation complexity (can be derived by merging per-path graphs later); runtime AI/KG service — rejected (Phase 1 static); Mermaid-only — rejected (not machine-readable enough).

## Decision 14: Frontier & Expert Perspective + freshness

- **Decision**: Each path gets `frontier.md` (path companion page, not counted as a knowledge piece) with frontmatter `title`, `path`, `lang`, `kind: frontier`, `as_of` (ISO date), `sources` (≥1), optional `historical: true`. Required sections: Frontier Academic Questions (2–3, each with consensus/dispute boundary + strongest arguments), Industry & Practice Progress (latest per question), How Experts Learn & Judge (methods/habits/signals). Stale content (`as_of` > 12 months) is flagged by validator/editorial review for review or explicit historical labeling.
- **Rationale**: Implements AI "three-question" method's second question and expert-learning perspective; freshness metadata is required for credibility in static books.
- **Alternatives considered**: per-chapter frontier sections everywhere — rejected (repetition/maintenance bloat); global frontier page — rejected (loses path-specific context).

## Decision 15: Mental models latticework and universal values thread

- **Decision**:
  - `mental_models.md` per language (FR-025) summarizes core models across all six paths plus selected classic Poor Charlie's Almanack models (inversion, circle of competence, incentives, opportunity cost, margin of safety, compounding, second-order thinking, probabilistic thinking), forming a curated ~20–30-model index; every chapter annotates `models` (≥1).
  - `values.md` per language + `values` frontmatter (≥1 from canonical list: rationality, integrity, curiosity, empathy, critical-thinking, long-termism, prudence) makes values a cross-path thread; modeled through reasoning, not preaching (FR-030).
- **Rationale**: Delivers the Poor Charlie's Almanack-style cross-disciplinary latticework and long-term value transmission (user clarifications); machine-readable tags support search/review; no new 7th path needed.
- **Alternatives considered**: New 7th path for mental models or values — rejected (fragments existing paths; adds 8–10 new pieces); implicit-only approach — rejected (not machine-readable, hard to review).

## Resolved unknowns

| Technical Context item | Resolution |
|---|---|
| Language/Version | Markdown + YAML frontmatter + JSON graphs + TOML; Python 3.11+ (PyYAML 6.0.3, jsonschema 4.x) validation; mdBook 0.4.52+ (target 0.5.4 compatible) |
| Primary Dependencies | mdBook, mdbook-katex 0.10.0, mdbook-mermaid 0.17.1, mdbook-mathpunc 0.2.0, PyYAML 6.0.x, jsonschema 4.x |
| Storage | Repo files; `src/<lang>/<path>/`, `src/<lang>/*.md`, `src/images/`; per-path `graph.json`; built `book/` |
| Testing | `mdbook build` + `scripts/validate_book.py` (chapter/graph/frontier schemas, integrity, templates, readability) + HTML invariant checks + editorial SC-014/019/024/025 review |
| Target Platform | Static HTML, any modern browser, zh/en, offline formulas/images (Mermaid local JS) |
| Project Type | mdBook documentation site |
| Performance Goals | <5 min read per piece; no runtime math typesetting; deterministic offline build |
| Constraints | Phase 1 static only (no online AI/dynamic personalization/tutor); build-time KaTeX; non-interactive charts; traceable sources; `as_of` freshness ≤12 months |
| Scale/Scope | 6 paths × 8–14 pieces (math path: 14, final); math path first (zh); 7 supporting pages per language; per-path graph + frontier |

## Decision 16: Geometry expansion — chapter structure template and validator constraints (2026-12-20)

> 注：16a/16b 是 12 章方案时的快照；当日澄清会话已把范围扩至 14 章（见 16d）。凡与 16d 冲突的数量（章节数、节点数、终章门槛 order 12）以 16d 为准。

**Context**: FR-015 amended to add junior-high geometry (相似三角形 05, 勾股定理 06, 圆 07); existing 05–09 renumber to 08–12. New chapters must be structurally indistinguishable from the existing nine and pass `scripts/validate_book.py`.

- **Decision**: Reuse the established chapter template exactly; renumber via Phase 11 T119; update validator gates for the 12-chapter slice.
- **Rationale**: Structural consistency is machine-checked; any deviation fails validation or breaks cross-references.
- **Alternatives considered**: Appending geometry as 10–12 without renumbering — rejected (breaks the five-act narrative arc and the 圆→积分 callback); new template variant for geometry — rejected (fragmentation).

### 16a. Chapter structural template (extracted from existing chapters)

**Frontmatter** (exact 14-key order; `kind` and `as_of` are frontier-only fields, NOT chapter fields; `path` is the path id `math`, not a file path):

```yaml
---
title: "对数：把乘法世界压成加法"        # must match H1 exactly
path: math                               # path id, not file path
lang: zh
difficulty: intermediate                 # foundational|intermediate|advanced
order: 5                                 # must match filename prefix
prerequisites: ["04-logarithms.md"]      # [] for order 1; relative filenames
estimated_read_minutes: 4                # integer 1–5
concepts: [similar-triangles-proportion] # kebab-case ids, ≥1
assessment_points: [measure-by-similarity] # kebab-case verb-noun, ≥1, must exist as graph nodes
models: [scale-thinking, first-principles] # existing model ids, ≥1
values: [curiosity, rationality]         # canonical list, ≥1
self_check: true
misconceptions:                          # ≥1, bold-echoed in body
  - "相似就是全等"
sources:                                 # ≥1, "Author, Title (Year)"
  - "Stewart, Precalculus: Mathematics for Calculus (2015)"
---
```

**H2 heading sequence** (12 required, exact order; validator checks substring in H2):

本章适合谁 → 你会学到什么 → 前置要求 → 开篇 → 历史脉络 → 核心概念 → 常见误区 → 实例 → 仁言曰 → 实践应用 → 小结与下一步 → 自己重新发明

Conditional additions: `## 阶段复习：…` inserted before `## 自己重新发明` in the order-5 chapter; final chapter adds `## 路径综合复习` with `### 综合自测` and `### 补课路线`.

**Discovery elements (exact markup)**:
- 停下来想一想 (2–3 per chapter): single-line blockquote `> **停下来想一想**：<问题>…凭直觉先答，别急着往下看。`
- 你刚才发现了什么 (after each discovery): standalone bold paragraph `**你刚才发现了什么**：<insight>`
- Formula intro: `你刚才发现的东西，用数学写下来就是：` then `$$…$$`, then anchor line
- Anchor line: plain paragraph `忘了这条公式，回到<场景>重新走一遍就行。` (validator regex `忘了.*重新走一遍`)
- Recall hook (≥1): blockquote `> 回忆一下：…`
- Closing footer: `**这一章你练的思考动作**：<moves>` + learning-path link `[学习路径页](../learning_path.md)`

**Cross-references**: sibling `[04-logarithms.md](04-logarithms.md)`; support `[学习路径页](../learning_path.md)`; model `[尺度思维](../mental_models.md#scale-thinking-尺度思维)（scale-thinking）`; images `![alt](../../images/name.svg)` + optional `图：…` caption. All links relative, no `./` prefix.

**Citations**: evidence labels (已确立的事实/科学理论/假说/被证伪的伪科学) woven into prose; `来源：Author, Title (Year)` after examples; substring 来源/参考 required.

**SUMMARY.md**: `# 中文 · 数学路径` Part Title; links `- [NN 中文标题](zh/math/NN-slug.md)`; title = frontmatter title with NN prefix.

**graph.json**: concept nodes kebab-case noun (`similar-triangles-proportion`); assessment verb-noun with Chinese `criteria` ("能用自己的话…"); mental-model nodes with `description`, `chapter` = primary chapter (a model may be listed in multiple chapters' frontmatter but its node has one chapter). Prerequisite edges concept→concept chain across chapters; related edges attach models/assessments to concepts. Current (at 16a authoring time): 29 nodes, 31 edges (11 prerequisite, 20 related); geometry adds ~9 nodes. 最终（16d 后）：41 nodes, 49 edges。

**learning_path.md**: table `| 章 | 问题 | 你发明的工具 | 难度 | 预计阅读 | 前置 | 检查点 |`; difficulty Chinese labels 基础/中等/进阶; Mermaid `flowchart TD` chain with dashed `-.->` links to final chapter; `- [ ]` progress checklist.

### 16b. Critical validator constraints discovered (MUST address in T119–T122)

1. **Order-5 gate moves to new 05-similar-triangles**: validator requires the order-5 chapter to contain `阶段复习`, `<details`, and remediation routing (补救/回到/前置). T116's chapter MUST include a `## 阶段复习` section covering chapters 01–05 (the old 05-logic's stage review relocates). T116 task text currently omits this — authoring prompts must add it.
2. **Order-9 gate becomes false-positive after renumbering**: validator's `order == 9` check (综合复习/综合自测 + remediation) would target 09-functions-modeling, which has no such section. T122 MUST change the end-of-path gate from order 9 to order 12 (mid-path stays order 5).（已由 16d 更新：最终 14 章，终章门槛为 order 14）
3. **Hardcoded outline**: `EXPECTED_CHAPTERS`, `EXPECTED_SUMMARY_LINKS`, chapter count, and Part-title checks in `validate_book.py` are hardcoded for the 9-chapter slice — all must be updated (T122) after files are renamed (T119).
4. **Renumber-sensitive prose**: introduction.md/README.md/learning_path.md say 九章/九篇/九个/四幕; frontier.md references chapter numbers (e.g. "第 05 章练过的动作" referring to logic, which becomes 08); mental_models.md model-to-chapter tables need new chapter references. All must update (T120/T124).
5. **Frontmatter corrections**: `kind` and `as_of` are frontier-only — geometry chapter frontmatter must NOT include them; `estimated_read_minutes` is 1–5 integer; all six list fields must be non-empty.
6. **Mermaid timeline**: each path needs ≥1 `timeline` block; chapters 01–07 each include one in 历史脉络 (08 lacks it, allowed). New geometry chapters SHOULD include a timeline matching chapters 01–07's pattern.

### 16c. 初三 geometry curriculum scope + historical verification (librarian research, 2026-12-20)
**Governing standard**: 《义务教育数学课程标准（2022年版）》；教材为 2024 审定版（人教版/北师大版），旧版（2013 审定）章节号有差异。2022 课标关键变化：垂径定理由选修改为必学；切线长定理仍为选学（标 *）；圆内接四边形对角互补为必学；黄金分割为必学。

**Curriculum subtopic scope** (per 2024 人教版 unless noted):

| Topic | Required subtopics | Notes |
|---|---|---|
| 相似三角形 | 比例线段、黄金分割、平行线分线段成比例、相似多边形、AA/SAS/SSS 判定、性质（对应线段比=k、周长比=k、面积比=k²）、应用（测高/河宽/视线遮挡）、位似与坐标缩放 | 人教版九下 27 章；北师大九上第四章（4.5* 判定证明为选学；4.6 利用相似测高含影子/镜面反射法） |
| 勾股定理 | 定理 a²+b²=c²、面积证明（赵爽弦图/拼图）、逆定理、勾股数、应用（距离/最短路径/梯子/折叠）、在数轴上表示无理数（课标交叉主题） | 人教版旧版八下 17 章；2024 新版八下 20 章（20.1 定理及应用/20.2 逆定理及应用）；北师大八上第一章 |
| 圆 | 圆/弦/弧/圆心角/圆周角、垂径定理、弧弦圆心角关系、圆周角定理及推论、圆内接四边形、点与圆/直线与圆位置关系、切线判定与性质、切线长定理（*选学）、内切圆与内心/外接圆与外心、正多边形与圆、弧长与扇形面积、圆锥侧面积（教材应用） | 人教版九上 24 章；北师大九下第三章（3.7* 选学） |

**Historical anecdotes — VERIFIED accounts (Constitution IV Factual Integrity gate)**:

1. **Thales 测金字塔** — MUST be hedged as 据传说/古代文献记载：
   - Herodotus does NOT contain the story (mentions Thales only at 1.74 日食, 1.75 改道哈尔ys斯河, 1.170)
   - Earliest source: Hieronymus of Rhodes (公元前3世纪, 已佚), preserved in Diogenes Laertius《名哲言行录》1.27 (等影法: 影长=身高时刻)
   - Plutarch《七贤宴》147a: 立杆于影子末端, 两三角形由太阳光线构成, 塔高:杆长 = 影:影 (比例法, 但原文未用"相似三角形"术语)
   - Pliny《博物志》36.82 (等影法)
   - 人教版教材自身用"据传说"——本书沿用同一措辞。不得写"希罗多德记载"; 不得写"泰勒斯发明/证明了相似三角形"; 不得特指大金字塔 (古籍说"金字塔"复数); 无确切年代
2. **勾股定理 / 商高** — MUST区分 3-4-5 特例与一般定理:
   - 《周髀算经》为汉代编成 (约公元前1世纪, 非一人一时之作); 商高答周公为托名对话, 商高其人史无确证
   - 原文"故折矩，以为勾广三，股修四，径隅五" = 3-4-5 **特例**, 非一般定理
   - 一般规则在同书陈子段: "勾股各自乘，并而开方除之"
   - 赵爽 (公元3世纪, 三国吴)《周髀算经注》勾股圆方图/"弦图"给出面积证明 — 弦图证明归赵爽, 不归商高
   - 本书措辞: "古籍记载的问答"/"传统说法", 不写"商高发现了勾股定理"
3. **π / 祖冲之** — MUST NOT 状态未证细节:
   - 刘徽 (约公元263年)《九章算术注》割圆术: "割之弥细，所失弥少，割之又割，以至于不可割，则与圆合体而无所失矣"; 徽率 157/50 ≈ 3.14
   - 祖冲之 (429–500, 南北朝): 《隋书·律历志》记 3.1415926 < π < 3.1415927, 密率 355/113, 约率 22/7
   - "正24576边形" 是**后人推算** (若用刘徽割圆术需 6×2¹² 边), 《隋书》原文未记边数 — 本书不得写"祖冲之算到正24576边形"为事实; 应写"后人推算"或只引区间结果
   - Archimedes《圆的度量》命题3: 内接+外切正96边形, 223/71 < π < 22/7; 从正六边形出发四次二分角; 未使用 π 符号 (π 符号为18世纪才引入)
   - "领先世界近千年"慎用: 写"现存文献中最早精确到小数点后七位的记录; 欧洲到15–16世纪才达到相当精度 (al-Kashi 1424, Viète 1593)"

**Best reconstruction scenes** (ranked, grounded in textbook examples):

| Chapter | Primary anchor scene | Reconstructs | Secondary scenes |
|---|---|---|---|
| 05 相似 | 影子测高 (同时刻太阳平行光线 → 对应边成比例) — 教材 27.2.3/北师大4.6 官方例子 | AA 判定、相似比、比例式 | 地图/户型图缩放 (相似比 k、面积比 k²); 照片放大 (相似图形); 镜面反射测高 (拓展) |
| 06 勾股 | 走对角线 (矩形场地 A→B, 直角边 vs 斜边; 3-4-5 网格发现 → 面积验证) | 定理 a²+b²=c²、距离 | 梯子靠墙 (5m 梯、底 3m、高 4m); 电视尺寸 55 寸=对角线而非宽度 (兴趣钩子) |
| 07 圆 | 为什么车轮是圆的 (平路上轮轴高度恒定 ← 到圆心距离恒等; 须限定"平路", 方轮在特殊路面也能平 — 避免绝对化) | 圆的定义、圆心/半径 | 切披萨 (圆心角/扇形/弧长); 钟表指针 (弧长∝圆心角); 自行车轮转一圈=周长 (π); 破损圆盘/拱桥 (垂径定理: 弦+矢高→半径) |

**Documented 初三 misconceptions** (feed chapter 常见误区 sections):

- 相似: ①相似≠全等 (全等是 k=1 特例); ②SSA 不能判定相似 (SAS 须夹角); ③面积比误写为 k 而非 k²; ④对应关系错配 (重叠图形远难于分离图形: 研究 Biber 2020 显示分离图形 92% 正确率 vs 重叠 53%, 重叠 AA 题 44%); ⑤"所有矩形都相似"为假 (需对应边成比例); ⑥平行线比例式混用 (AD/DB=AE/EC vs AD/AB=AE/AC)
- 勾股: ①定理只适用直角三角形; ②c 必须是斜边 (最长边); ③平方和 (a²+b²) 误算为和平方 (a+b)²; ④已知两边求第三边须分类讨论 (3,5 → 第三边 4 或 √34); ⑤逆定理要求最长边作 c
- 圆: ①弧长 (曲线) vs 弦长 (直线段) 混淆; ②面积公式 πr² 与周长公式 2πr 混用; ③垂径定理直角三角形建模时半径/弦心距/半弦对应错位; ④扇形面积两种公式 (nπR²/360 = ½lR) 不知何时用哪个

**Zhaozhou Bridge caveat**: 若用赵州桥作垂径定理场景, 须用准确数据 (隋代李春, 主拱为圆弧拱非半圆, 跨度 37.02m, 矢高 7.23m) 或改用通用"破损圆盘"场景规避数据风险。

### 16d. 14-chapter 初三 coverage expansion (2026-12-20 clarifications, Session 2026-12-20)

**Context**: Clarification session (5 Q/A) closed the remaining 初三 curriculum gaps after the 12-chapter geometry plan. Final path: **14 chapters**.

- **Decision**: 2 new thematic chapters + 2 weave-ins:
  - **New chapter 08 — 旋转与投影** (`src/zh/math/08-rotation-projection.md`, order 8): 旋转 (旋转中心/方向/角度、中心对称、旋转对称) + 投影与视图 (平行投影/中心投影、三视图). Unified "转着看世界" scene: pick up an object and turn it to see all sides — 旋转 + 三视图 from one scene. Placed right after 07 圆 (rotational symmetry) and 05 相似 (shadow = projection; 位似 = central projection). `rotation-projection.svg`.
  - **New chapter 10 — 二次** (`src/zh/math/10-quadratic-families.md`, order 10): 二次根式 + 一元二次方程 + 二次函数. Unified "平方关系的三个面孔" scene: 抛物线 from real motion (投篮/喷泉/桥拱) → "什么时候高度等于某个值" → 方程 → 根 → √. Placed after 09 逻辑 and right before 11 函数建模 (concrete curve model → general function-as-model). `quadratic-parabola.svg`.
  - **Weave: 锐角三角函数** into `06-pythagorean-theorem.md` closing "角与比" section (直角三角形中边长比只由角决定 → sin/cos/tan; 初三范围 only, no 高中任意角三角函数).
  - **Weave: 反比例函数** into `11-functions-modeling.md` section (积为常数 vt=s / 长×宽=定值 → 双曲线; 象限与增减性).
- **Rationale**: thematic grouping keeps the 14-chapter budget disciplined; scenes precede formalism per Constitution VIII; placement follows narrative dependencies (旋转↔圆对称; 二次↔导数抛物线斜率; 反比例↔函数家族).
- **Alternatives considered**: pure weave-in of all 6 topics (rejected — quadratic block deserves a chapter); 3 new chapters (rejected — 反比例 too thin for a chapter; 15-chapter bloat); placing 二次 after 函数建模 (rejected — concrete-before-abstract discovery order).
- **Renumber map** (supersedes the 12-chapter map in 16b/T119): old `05-logic`→`09`, old `06-functions`→`11`, old `07-derivative`→`12`, old `08-integral`→`13`, old `09-comprehensive`→`14`. New: `05-similar`, `06-pythagorean`, `07-circles`, `08-rotation-projection`, `10-quadratic-families`. Unchanged: `01`–`04`.
- **Validator gates**: mid-path 阶段复习 stays at **order 5** (05-similar-triangles); end-of-path 综合复习 gate moves to **order 14** (not 12 as in the earlier plan; not 9 as in the current validator).
- **Reader-facing constraint (clarification Q5)**: content is plain knowledge content; NO curriculum-mapping table in `learning_path.md` or any reader page; NO reader-facing claim of 初三 curriculum alignment. Curriculum coverage is an author-internal completeness target only (FR-015 amended).

**Research still required at authoring for the two new chapters** (apply the 16c factual-integrity rules):

- **08 旋转与投影**: curriculum scope (中心对称、旋转对称、坐标旋转、平行投影/中心投影、三视图的画法与规则); scene validation (杯子转着看 / 三视图 of 常见物体); misconception list (旋转中心/方向/角度的三要素、中心对称 vs 轴对称、三视图中看不见的棱用虚线、长对正/高平齐/宽相等); historical material (only if verified — 工程制图/画法几何 history, avoid unverified attributions).
- **10 二次**: curriculum scope (二次根式化简与运算、一元二次方程解法与判别式、二次函数图像/顶点/开口/对称轴/最值); scene validation (抛物线 from projectile/arch; 面积/边长问题; √2/√3 from squares); misconception list (判别式与根的情况、配方法、顶点式 vs 一般式、二次函数对称轴误判); historical material (Galileo projectile — verify; conic sections history — verify; avoid routine "抛物线与工程" unverified claims).
- **06 锐角三角函数 weave**: sin/cos/tan definitions from right-triangle sides; 特殊角 (30°/45°/60°); scope limited to 初三 acute-angle ratios.
- **11 反比例 weave**: y=k/x graph (双曲线), k sign vs quadrants, monotonicity; connects to 04 对数/尺度 and 03 反比例 vs 正比例 contrast.
