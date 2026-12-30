# Phase 0 Research — Hello World General Knowledge Book

**Feature**: `001-general-knowledge` | **Date**: 2026-12-20

**synced-to-spec: 2026-12-30**

For the target edition apply Decision 34 first. Decisions 19 and 33 document shipped material. Decision 22 supplies candidates subject to the corrections below.


## Main workspace · 2026-12-30

The 59-pair edition has moved to the main `src/` tree. Use `old/m1/` for the registered 54 pairs and `old/published/` for the earlier public site. Preserve the M1 instruments and scores. The workspace move changes no learner outcome or release decision. Earlier references to a separate candidate describe the migration workspace before 2026-12-30.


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

- **Decision**: Language-first layout `src/<lang>/<path>/<NN>-<slug>.md`, with `lang ∈ {zh, en}` and `path ∈ {philosophy, society, life, common-sense, nature, math}`. `SUMMARY.md` keeps per-language sections. Each language has seven supporting pages: `about-hello`, `introduction`, `learning_path`, `faq`, `glossary`, `mental_models`, `values`. Each path directory contains `graph.json` (canonical) and `frontier.md`; static images in `src/images/`.
- **Rationale**: Extends existing `src/zh`, `src/en`, `SUMMARY.md` pattern and language-switch (FR-011); path mapping follows existing directories and spec table (`math/`); supporting pages and path metadata cover FR-022/FR-025/FR-028/FR-030.
- **Alternatives considered**: Path-first (`src/<path>/<lang>/`) — rejected: existing language folders and switch flow are language-first; `SUMMARY.md` organizes per language.
- **Note**: Existing empty root-level path dirs (`src/philosophy`, etc.) are superseded by `src/<lang>/<path>/` and removed during implementation.

## Decision 6: Content structure and frontmatter

- **Decision**: Each chapter begins with YAML frontmatter: `title`, `path`, `lang`, `difficulty` (`foundational|intermediate|advanced`), `order`, `misconceptions` (≥1), `sources` (≥1 credible source), `prerequisites` (relative links; may be empty for first chapter), `estimated_read_minutes` (integer 1–5), `concepts` (≥1), `assessment_points` (≥1), `models` (≥1), `values` (≥1 from canonical values list), `cross_refs` (optional list), `self_check` (boolean; required `true` for `math` path). Body follows the applicable cognitive-science chapter template and includes misconceptions, evidentiary labels, traceable citations, a short recall/review hook to an earlier chapter, and a closing knowledge check (math: "自己重新发明").
- **Rationale**: Satisfies FR-004, FR-007, FR-013, FR-014, FR-020–FR-022, FR-025, FR-027, FR-030, SC-010/SC-015–SC-017/SC-020; frontmatter is the machine layer, body is human-readable.
- **Alternatives considered**: No frontmatter (rely on SUMMARY/filenames) — rejected: not machine-readable enough; heavy JSON sidecar files — rejected: duplication/drift (graph.json is the only sidecar for graph data).

## Decision 7: Delivery order and first deliverable

- **Decision**: Deliver the 数学 path first (14 pieces zh per Decision 16d; English mirror in Phase 13), together with formula rendering, charts/diagrams, validation infrastructure, and the AI-era metadata; then build out the other five paths. (Supersedes the earlier 9-piece/8-content/`09-comprehensive-self-check.md` scope.)
- **Rationale**: User clarification "先补充数学知识"; math path has no blog source and best validates the "reinvent from intuition" template + rendering pipeline end-to-end.
- **Alternatives considered**: Start with blog-derived paths — rejected: user explicitly prioritized math.

## Decision 8: Validation approach

- **Decision**: Four layers:
  1. Build gate: `mdbook build` exits 0 (with preprocessors installed).
  2. `scripts/validate_book.py` (Python 3.11+; PyYAML + jsonschema):
     - chapter frontmatter against `contracts/chapter-frontmatter.schema.json`, path/lang/order vs directory/filename, ≥1 misconception/sources/concepts/assessment_points/models/values; `self_check: true` for `math`; balanced `$`/`$$`; images exist; SUMMARY coverage; local links resolve;
     - per-path `graph.json` against `contracts/graph.schema.json`; graph integrity: no dangling node/chapter refs, prerequisite edges acyclic, every chapter's `concepts`/`assessment_points` resolve;
     - `frontier.md` against `contracts/frontier-frontmatter.schema.json`; required sections and `as_of` date present; `as_of` older than 12 months requires `reviewed_at` (≤12 months old) or `historical: true`;
     - required chapter template sections per path type (FR-021), cognitive-load/voice checks (SC-019), ≥1 Mermaid `timeline` per path (SC-003), ≥1 non-graded knowledge-check section per chapter (FR-020), recall hooks (SC-014);
     - mastery-loop artifacts (assessment points, mastery criteria, remediation routing, static progress checklist in `learning_path.md`) per path (FR-029/SC-024).
  3. Post-build HTML checks: no raw `$...$`/`$$...$$`, no MathJax/CDN script, pre-rendered KaTeX markup; Mermaid source retained in Markdown and local `mermaid.min.js`/`mermaid-init.js` configured with no external CDN; referenced images copied.
  4. Editorial gates (SC-002/SC-014/SC-019/SC-024/SC-025): readability metrics (English Flesch-Kincaid Grade ≤ 12; Chinese FR-024 natural-prose metrics — mean sentence length, short/long-sentence ratios), values modeled not preached, each path standalone, spaced-review hooks present, voice/dialogue review, content freshness reviews.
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

- **Decision**: Each path gets `frontier.md` (path companion page, not counted as a knowledge piece) with frontmatter `title`, `path`, `lang`, `kind: frontier`, `as_of` (ISO date), optional `reviewed_at` (ISO date), `sources` (≥1), optional `historical: true`. Required sections: Frontier Academic Questions (2–3, each with consensus/dispute boundary + strongest arguments), Industry & Practice Progress (latest per question), How Experts Learn & Judge (methods/habits/signals). Stale content (`as_of` > 12 months) MUST carry `reviewed_at` (≤12 months old) or `historical: true`; validator checks this rule.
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
| Constraints | Phase 1 static only (no online AI/dynamic personalization/tutor); build-time KaTeX; non-interactive charts; traceable sources; frontier freshness: `reviewed_at` ≤12 months or `historical: true` |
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
- **11 反比例 weave**: y=k/x graph (双曲线), k sign vs quadrants, monotonicity; connects to 04 对数/尺度 and 03 指数增长 (ratio growth) versus 11 反比例 (constant product) contrast.

## Decision 17: Full-book validation gates and analyze remediation (2026-12-20)

**Context**: `/speckit.analyze` found a CRITICAL Constitution VIII enforcement gap (non-math quantitative/logical/formal chapters could bypass the reconstruction gate) plus contract/spec drift and task traceability issues. This decision defines the gates applied by Phases 13–17 and by `scripts/validate_book.py` in full-book mode.

- **Decision**:
  - **Scope**: six paths × two languages; math = 14 chapters; each non-math path = 8–10 chapters including an order-5 stage-review section and a path-end comprehensive-review chapter.
  - **Templates**: math chapters use the dedicated reconstruction template; non-math chapters use the 12-section standard cognitive-science template.
  - **Reconstruction gate (all chapters, both languages)**: every chapter MUST contain 2–3 recommended (at least 2 enforced) stop-and-think blocks, insight naming, thinking-moves footer, and — when display formulas (`$$`) exist — at least one formula anchor line. Chinese and English marker forms are defined in Decision 18a. This closes the Constitution Content Standards gap for non-math quantitative/logical/formal chapters.
  - **Knowledge-check gate**: every chapter ends with a static non-graded knowledge check (FR-020/SC-015); math uses `自己重新发明` / `Reinvent It Yourself`, non-math uses `知识检查` / `Knowledge check`. The old contract §8.2 "self-checks optional" wording is retired.
  - **Cross-path gate**: every chapter contains explicit body links to ≥2 chapters in different knowledge paths in both languages (FR-008/SC-006); `cross_refs` frontmatter and graph `cross_path` edges are optional metadata and MUST resolve when present. Slice deferral of SC-006 is explicitly recorded in `spec.md`.
  - **Evidence/source gate**: four canonical labels (established fact / scientific theory / hypothesis / debunked pseudoscience; Chinese: 已确立的事实 / 科学理论 / 假说 / 被证伪的伪科学) appear near a traceable source citation; ≥1 misconception explanation per chapter. Constitution IV's broader “Speculation” maps to `hypothesis`/`假说` and “Theories” to `scientific theory`; the canonical terms are consistent across spec/contract/glossary.
  - **Bilingual parity gate**: zh/en mirror slugs, order, difficulty, prerequisites, graph node/edge ID sets, frontier structure, and support-page sets.
  - **Support-page gate**: seven pages per language (`about-hello`, `introduction`, `learning_path`, `faq`, `glossary`, `mental_models`, `values`); `about-hello` required H2 sections, glossary term anchors/links, and FAQ labeled feedback link/placeholder checked per contract §2.8.
  - **Path metadata gates**: per-path `graph.json` integrity (all chapter concepts/assessments/models resolve; prerequisite edges acyclic; cross-path edges valid), rendered Mermaid graph matches `graph.json`, `frontier.md` schema/sections/freshness (`reviewed_at` or `historical: true`), mastery-loop artifacts, mental-models/values coverage.
  - **Readability gate**: Chinese FR-024 natural-prose metrics; English Flesch-Kincaid Grade Level ≤ 12; SC-002 ≥90% chapter threshold plus SC-019 path-level FR-024 aggregate; results recorded; forbidden voice terms include `显然/简单/只需` and `obviously/simply/just`.
  - **Build invariants**: offline KaTeX/Mermaid assets, no CDN/runtime AI, no raw formula delimiters, no visible YAML frontmatter, `.html` canonical/OG URLs, `/hello-world/` 404 base, per-language metadata.
- **Rationale**: Aligns plan/tasks/contract with the non-negotiable constitution and removes the slice-only assumptions before full-book authoring; every gate is testable in the existing Python validator/test harness.
- **Alternatives considered**: keeping reconstruction checks math-only — rejected (Constitution VIII/Content Standards conflict); relying on editorial review for non-math discovery elements — rejected (not machine-enforced); deferring gates to Phase 17 — rejected (would let Phase 15–16 author content that later fails).
- **Analyze remediation map**: D1 → all-chapter reconstruction gate; F1 → contract §8.2/§7 aligned; F2 → SC-006 slice deferral + full-book gate; F3 → US3 wording aligned to SC-006; F4/F5 → plan/data-model annotations fixed; F6 → six-path assumption fixed; F7 → legacy task IDs renamed `TR-01`–`TR-08`; F8 → canonical hypothesis/假说 mapping recorded in Decision 17 and contract §3; B1 → FR-030 canonical seven values; E1–E5 → constrained-field citation matrix added to `tasks.md`.

## Decision 18: Bilingual reconstruction markers and standard-template embedding (2026-12-20)

### 18a. Reconstruction markers (all paths, both languages)

| Element | Chinese (`zh`) | English (`en`) |
|---|---|---|
| Stop-and-think block (≥2 per chapter) | `停下来想一想` | `Stop and Think` |
| Insight naming | `你刚才发现了什么` | `What did you just discover?` |
| Formula anchor line (when display formulas exist) | `忘了…重新走一遍` | `If you forget this formula, walk back through … and rebuild it` |
| Thinking-moves footer | `这一章你练的思考动作` | `Thinking moves you practiced in this chapter` |
| Math closing self-check | `自己重新发明` | `Reinvent It Yourself` |
| Non-math knowledge check | `知识检查` | `Knowledge check` |

- **Decision**: Apply the markers above to every chapter across all six paths and both languages; `scripts/validate_book.py` selects the marker set by `lang`.
- **Rationale**: Removes the math-only ambiguity and gives authors/validators an exact, testable contract for both languages.
- **Alternatives considered**: English-only math markers with Chinese-only non-math markers — rejected (bilingual paths need symmetric machine checks).

### 18b. Embedding in non-math standard template

- **Decision**: Non-math chapters keep the 12-section standard template and embed 2–3 recommended (at least 2 enforced) stop-and-think blocks (in the opening and core-concept sections), insight naming after each block, and the thinking-moves footer near the close; formula anchor lines are required when display formulas appear. No separate discovery-element template is added for non-math paths.
- **Rationale**: Preserves FR-021's standard cognitive-science template while satisfying Constitution VIII/FR-016 for quantitative/logical/formal content and the Content Standards machine gate.
- **Alternatives considered**: a third dedicated template for non-math quantitative chapters — rejected (template fragmentation and validation complexity).

## Decision 20: Analyze remediation pass 2 (2026-12-20)

**Context**: Re-running `/speckit.analyze` after the first gate remediation identified frontier freshness inconsistency, readability wording drift, evidentiary terminology drift, supporting-page underspecification, cross-refs metadata ambiguity, missing Mermaid-match coverage, stale research statements, and a 2–3 vs ≥2 wording ambiguity.

- **Frontier freshness**: add optional `reviewed_at` (ISO date) to `frontier-frontmatter.schema.json`/data-model; stale pages (`as_of` >12 months) MUST carry `reviewed_at` ≤12 months old or `historical: true`. Plan Gate 9, T154/T158/T162/T166/T170, T192, contract §2.5/§10, and quickstart align.
- **Readability**: canonical gate is SC-002 ≥90% chapters + SC-019 path-level FR-024 aggregate; Chinese uses FR-024 metrics (mean ≥20 chars, ≤30% ≤12-char, ≤15% >60-char), English uses FK ≤12; forbidden voice terms include `显然/简单/只需` and `obviously/simply/just`.
- **Evidence terminology**: canonical labels are `established fact`/`scientific theory`/`hypothesis`/`debunked pseudoscience` and `已确立的事实`/`科学理论`/`假说`/`被证伪的伪科学`; T147 and US2 are aligned; Constitution IV's broader terms map to the canonical labels (no constitution amendment).
- **Supporting pages**: contract §2.8 defines `about-hello` required H2 sections, FAQ labeled feedback link/placeholder, and glossary canonical evidence-term headings/anchors; T147–T150 implement and validate.
- **Cross-path metadata**: body explicit links to ≥2 different-path chapters are mandatory (SC-006); `cross_refs` and graph `cross_path` edges are optional metadata and must resolve when present.
- **Mermaid match**: validator must compare path-level rendered Mermaid graph nodes/edges against `graph.json`; T192/T193 cover this (SC-022).
- **Stop-and-think count**: 2–3 recommended; at least 2 validator-enforced; spec/contract/plan/tasks use consistent wording.
- **Research cleanup**: Decision 7 updated to 14-chapter scope with supersession note; Decision 8/Resolved unknowns use FR-024 metrics and reviewed_at/historical freshness; remediation map records F8.

**T151 status**: Decision 19 below was produced before Phase 15 authoring and is locked for Phases 15–16. It remains the shipped baseline record; the planned post-ship non-math reorganization is specified in **Decision 22 (2026-12-22)**, which supersedes these five-path outlines for future authoring.

## Decision 19: Locked five-path outlines (T151, 2026-12-20)

> **Superseded for future non-math authoring by Decision 22 (2026-12-22).** Kept unchanged below as the shipped baseline for the 2026-12-20 full book.

**Decision**: Each remaining path has **8 chapters** (within the 8–10 budget). Order 5 carries the mid-path `阶段复习` / `Stage review` section; order 8 is the path-end comprehensive review chapter. Every chapter uses the 12-section standard template plus embedded reconstruction elements (2–3 recommended, at least 2 enforced), ≥1 explained misconception, canonical evidence labels near traceable sources, a static knowledge check, a recall hook, and explicit body links to ≥2 chapters in other paths. All paths reuse the seven canonical mental-model IDs and seven canonical values so `mental_models.md` / `values.md` can aggregate them cleanly.

### `philosophy` — 思想

| Order | Slug / title | Difficulty | Topics & misconceptions | Anchor scene | Timeline | Models / values | Cross-path links |
|---|---|---|---|---|---|---|---|
| 1 | `01-thinking-frameworks.md` 思维框架：先搭架子再找答案 | foundational | 框架、问题分解、假设；误区“想得多就是会思考” | 收拾一间乱房间：先分类还是先买收纳盒 | ch2 | `first-principles`, `map-is-not-territory` / `curiosity`, `rationality` | society/01, life/02 |
| 2 | `02-seek-truth-from-facts.md` 实事求是：从事实出发 | foundational | 事实与观点、可检验陈述、确认偏误；误区“我看到的当然就是事实” | 两人争论“这家店好不好吃” | ch2 Mermaid timeline | `probabilistic-thinking`, `first-principles` / `integrity`, `rationality` | society/06, nature/05 |
| 3 | `03-cognitive-biases.md` 认知偏见：判断的捷径何时会出错 | intermediate | 锚定、可得性、代表性；误区“知道偏见就不会再犯” | 先看标价再看折扣，判断贵不贵 | ch1 | `probabilistic-thinking`, `inversion` / `critical-thinking`, `prudence` | society/06, math/02 |
| 4 | `04-mindware.md` 心件：装在脑子里的工具 | intermediate | 心件、程序性知识、刻意练习；误区“懂了原理就自然会做” | 第一次学骑车：知道平衡不等于会骑 | ch1 | `first-principles`, `compounding` / `curiosity`, `long-termism` | life/04, common-sense/02 |
| 5 | `05-stoicism-control.md` 斯多葛：分清可控与不可控 | intermediate | 控制二分、判断与情绪、逆境练习；误区“斯多葛就是忍着不说” | 堵车迟到：哪些事还能改变 | ch5 stage review | `inversion`, `first-principles` / `prudence`, `rationality` | life/07, common-sense/01 |
| 6 | `06-multi-perspective-thinking.md` 多面共存思维：同时拿住几种视角 | advanced | 多视角、钢人论证、价值冲突；误区“换位思考就是放弃立场” | 一场家庭争论里每个人的理由 | ch1 | `inversion`, `map-is-not-territory` / `empathy`, `critical-thinking` | society/07, life/05 |
| 7 | `07-scientific-method-evidence.md` 科学方法、逻辑与证据 | advanced | 科学方法、演绎/归纳、证据权重、伦理与认识论基础；误区“科学就是绝对真理” | 一则“研究发现”新闻该怎么读 | ch7 | `first-principles`, `probabilistic-thinking` / `integrity`, `critical-thinking` | nature/02, society/06 |
| 8 | `08-comprehensive-review.md` 哲学综合复习：基础、伦理与认识论 | advanced | 哲学基础、伦理、认识论与全路径整合；误区“哲学只是空谈” | 把八个问题重新排成一张地图 | ch8 review | `first-principles`, `inversion`, `map-is-not-territory` / `rationality`, `integrity`, `curiosity` | life/08, society/08 |

### `society` — 社会

| Order | Slug / title | Difficulty | Topics & misconceptions | Anchor scene | Timeline | Models / values | Cross-path links |
|---|---|---|---|---|---|---|---|
| 1 | `01-money-from-where.md` 货币从哪里来：从物物交换到信用 | foundational | 货币起源、信用、交易成本；误区“货币天然就是金银” | 校园小卖部：没有零钱怎么交易 | ch2 Mermaid timeline | `map-is-not-territory`, `first-principles` / `curiosity`, `rationality` | philosophy/02, nature/04 |
| 2 | `02-debt-and-promises.md` 债务：把未来借到今天 | foundational | 债务、利息、承诺、违约；误区“借来的钱不是收入” | 同学借橡皮：什么时候该写借条 | ch1 | `compounding`, `probabilistic-thinking` / `integrity`, `prudence` | philosophy/05, life/01 |
| 3 | `03-financial-cycles.md` 金融周期：繁荣为什么会转向收缩 | intermediate | 信贷周期、杠杆、预期、泡沫；误区“涨了就会一直涨” | 班级积分兑换：先宽松后收紧 | ch3 | `compounding`, `inversion` / `prudence`, `long-termism` | nature/06, philosophy/03 |
| 4 | `04-double-entry-bookkeeping.md` 复式记账：账平了，还会漏记吗？ | intermediate | 资产=负债+权益、借贷、复式记账；误区“记账就是记流水” | 书摊进货：为什么借贷平衡仍可能漏记 | ch1 | `first-principles`, `map-is-not-territory` / `integrity`, `rationality` | life/04, common-sense/04 |
| 5 | `05-information-diffusion-history.md` 信息传播史：从口传到网络 | intermediate | 口传、印刷、广播、互联网、算法分发；误区“信息越多越接近真相” | 一条消息在班级里传三遍 | ch5 stage review + Mermaid timeline | `scale-thinking`, `map-is-not-territory` / `curiosity`, `critical-thinking` | philosophy/07, nature/04 |
| 6 | `06-information-literacy.md` 信息素养：在噪声中判断 | advanced | 来源、交叉验证、基础比率、 misinformation；误区“转发多就是真的” | 家族群里的一条“健康提醒” | ch1 | `probabilistic-thinking`, `inversion` / `critical-thinking`, `prudence` | philosophy/03, nature/07 |
| 7 | `07-institutions-and-cooperation.md` 制度与协作：社会如何解决问题 | advanced | 制度、激励、公共品、信任、博弈；误区“靠道德就能解决所有协作问题” | 小组作业里谁都想搭便车 | ch1 | `first-principles`, `inversion` / `empathy`, `integrity` | philosophy/06, common-sense/04 |
| 8 | `08-comprehensive-review.md` 社会综合复习：从交易到制度 | advanced | 货币、债务、周期、记账、信息与制度整合；误区“社会问题只有一个原因” | 用一张因果图重画本路径 | ch8 review | `map-is-not-territory`, `first-principles`, `probabilistic-thinking` / `rationality`, `integrity`, `empathy` | philosophy/08, nature/08 |

### `life` — 人生

| Order | Slug / title | Difficulty | Topics & misconceptions | Anchor scene | Timeline | Models / values | Cross-path links |
|---|---|---|---|---|---|---|---|
| 1 | `01-abz-planning.md` ABZ 理论：为不确定准备三种计划 | foundational | ABZ 计划、备选路径、可逆决策；误区“有 A 计划就不需要 B/Z” | 规划一次可能取消的周末出行 | ch2 | `probabilistic-thinking`, `inversion` / `prudence`, `long-termism` | philosophy/01, common-sense/07 |
| 2 | `02-iceberg-model.md` 冰山模型：看见水面下的部分 | foundational | 冰山模型、表面事件与深层结构、系统视角；误区“看见行为就看见原因” | 同学突然发火：水面下有什么 | ch1 | `map-is-not-territory`, `first-principles` / `empathy`, `curiosity` | philosophy/04, nature/01 |
| 3 | `03-cognitive-breakthrough.md` 认知突围：拆掉看不见的边界 | intermediate | 心智模型、认知边界、舒适区、反馈；误区“做不到是因为不够努力” | 学游泳时先怕水还是先学动作 | ch1 | `first-principles`, `inversion` / `curiosity`, `critical-thinking` | philosophy/03, common-sense/02 |
| 4 | `04-after-action-review.md` 复盘：从经历中提取知识 | intermediate | 复盘四步、事实与解释、可迁移经验；误区“复盘就是写检讨” | 一次考试失利后的复盘 | ch1 | `compounding`, `first-principles` / `integrity`, `rationality` | society/04, common-sense/03 |
| 5 | `05-leadership.md` 领导力：影响他人与承担责任 | intermediate | 领导力、责任、授权、反馈；误区“领导力就是发号施令” | 小组项目没人愿意当负责人 | ch5 stage review | `inversion`, `map-is-not-territory` / `empathy`, `integrity` | philosophy/06, society/07 |
| 6 | `06-knowledge-types-and-gaps.md` 知识类别与知识沟：知道自己知道什么 | advanced | 显性/隐性知识、元认知、知识沟、学习迁移；误区“读过就等于学会” | 看懂菜谱和真正炒出一盘菜 | ch1 | `map-is-not-territory`, `compounding` / `curiosity`, `critical-thinking` | common-sense/02, philosophy/07 |
| 7 | `07-happiness-relationships-meaning.md` 幸福、关系与意义：生活的三个支点 | advanced | 幸福、关系、意义、注意力分配；误区“幸福就是一直开心” | 一个普通周末的时间分配 | ch1 | `compounding`, `marginal-thinking` / `empathy`, `long-termism` | philosophy/05, common-sense/01 |
| 8 | `08-comprehensive-review.md` 人生综合复习：把选择放回时间里 | advanced | ABZ、冰山、认知、复盘、领导力、知识与幸福整合；误区“人生有一个标准答案” | 给三年后的自己写一页计划 | ch8 review | `probabilistic-thinking`, `inversion`, `compounding` / `rationality`, `curiosity`, `long-termism` | philosophy/08, common-sense/08 |

### `common-sense` — 生活

| Order | Slug / title | Difficulty | Topics & misconceptions | Anchor scene | Timeline | Models / values | Cross-path links |
|---|---|---|---|---|---|---|---|
| 1 | `01-balanced-life.md` 平衡生活：能量、节奏与取舍 | foundational | 能量管理、节奏、取舍、恢复；误区“平衡就是每件事都做一半” | 一天里学习、运动、休息怎么排 | ch2 | `marginal-thinking`, `map-is-not-territory` / `prudence`, `long-termism` | life/07, philosophy/05 |
| 2 | `02-second-brain.md` 第二大脑：把记忆交给系统 | foundational | 外部记忆、收集-整理-表达、检索；误区“记在脑子里才叫记住” | 找一份上周存的资料却找不到 | ch1 | `map-is-not-territory`, `compounding` / `curiosity`, `rationality` | life/06, philosophy/04 |
| 3 | `03-writing-to-think.md` 写作：把想法说清楚 | intermediate | 写作即思考、结构、例子、修改；误区“写不好是因为文笔差” | 向同学解释一个刚学会的概念 | ch1 | `first-principles`, `inversion` / `critical-thinking`, `integrity` | life/04, society/05 |
| 4 | `04-collaboration.md` 小组协作：让分工可追踪 | intermediate | 分工、接口、记录、反馈；误区“开会就是协作” | 小组做海报：谁来改最后一版 | ch1 | `first-principles`, `map-is-not-territory` / `empathy`, `integrity` | society/07, life/05 |
| 5 | `05-authenticity.md` 真实性：做自己与值得信赖 | intermediate | 真实性、一致性、边界、信任；误区“真实就是想到什么说什么” | 朋友圈里该展示哪一个自己 | ch5 stage review | `inversion`, `map-is-not-territory` / `integrity`, `empathy` | philosophy/06, life/03 |
| 6 | `06-tools-and-attention.md` 信息与工具：不被工具牵着走 | advanced | 注意力、默认设置、工具边界、数字环境；误区“工具越多效率越高” | 手机通知如何切走一下午 | ch1 | `marginal-thinking`, `inversion` / `prudence`, `critical-thinking` | society/06, nature/04 |
| 7 | `07-life-systems.md` 生活系统：习惯、环境与选择 | advanced | 习惯回路、环境设计、反馈、复利；误区“改变靠意志力就行” | 把水杯放在桌上，多喝水 | ch1 | `compounding`, `first-principles` / `long-termism`, `rationality` | life/01, nature/01 |
| 8 | `08-comprehensive-review.md` 生活综合复习：把方法放回日常 | advanced | 平衡、第二大脑、写作、协作、真实、工具与系统整合；误区“生活方法越复杂越高级” | 设计一套自己能坚持的日常流程 | ch8 review | `marginal-thinking`, `map-is-not-territory`, `compounding` / `prudence`, `integrity`, `curiosity` | life/08, society/08 |

### `nature` — 自然

| Order | Slug / title | Difficulty | Topics & misconceptions | Anchor scene | Timeline | Models / values | Cross-path links |
|---|---|---|---|---|---|---|---|
| 1 | `01-systems-beauty.md` 系统之美：看见反馈回路 | foundational | 系统、存量流量、反馈回路、延迟；误区“因果是一条直线” | 空调为什么一会儿冷一会儿热 | ch2 Mermaid timeline | `map-is-not-territory`, `compounding` / `curiosity`, `prudence` | society/03, life/02 |
| 2 | `02-complexity.md` 复杂性：从局部规则到整体涌现 | foundational | 复杂性、涌现、自组织、尺度；误区“复杂结果一定来自复杂设计” | 鸟群没有指挥也能一起转向 | ch1 | `scale-thinking`, `map-is-not-territory` / `curiosity`, `critical-thinking` | philosophy/07, society/05 |
| 3 | `03-ant-mill.md` 蚂蚁旋涡：群体行为的陷阱 | intermediate | 蚂蚁旋涡、局部规则、正反馈、群体盲从；误区“个体聪明群体就一定聪明” | 蚂蚁绕圈走到力竭 | ch1 | `inversion`, `map-is-not-territory` / `critical-thinking`, `prudence` | society/06, common-sense/06 |
| 4 | `04-network-science.md` 网络科学：连接决定传播 | intermediate | 节点、边、中心度、弱连接、传播；误区“连接越多越重要” | 流感在班级座位表上怎么传开 | ch1 | `scale-thinking`, `probabilistic-thinking` / `curiosity`, `rationality` | society/05, common-sense/06 |
| 5 | `05-map-is-not-territory.md` 地图不是疆域：模型与真实 | intermediate | 模型、抽象、边界、误差；误区“模型对了就能预测一切” | 地铁图很准，为什么不能当地图走路 | ch5 stage review | `map-is-not-territory`, `first-principles` / `integrity`, `prudence` | philosophy/02, society/04 |
| 6 | `06-domino-effect-physics.md` 多米诺效应与物理基础：能量、力与临界 | advanced | 多米诺效应、能量传递、力、临界点、物理基础；误区“多米诺只是比喻，不是物理” | 一排骨牌为什么越倒越快 | ch1 | `compounding`, `first-principles` / `curiosity`, `prudence` | society/03, common-sense/07 |
| 7 | `07-epidemics-evolution-biology.md` 流行病、演化与生物基础：传播、选择与适应 | advanced | 流行病传播、R0、演化、选择、生物基础；误区“病毒会为了传播主动变弱” | 一个班级里感冒怎么传开 | ch1 | `probabilistic-thinking`, `compounding` / `rationality`, `critical-thinking` | society/06, life/06 |
| 8 | `08-comprehensive-review.md` 自然综合复习：物理、生物与复杂性 | advanced | 系统、复杂性、网络、模型、物理与生物基础整合；误区“科学就是记住结论” | 用一张图重画本路径 | ch8 review | `map-is-not-territory`, `first-principles`, `scale-thinking` / `curiosity`, `integrity`, `rationality` | society/08, philosophy/08 |

**Locked**: these slugs/titles are the canonical Phase 15–16 authoring targets. Any change requires updating Decision 19, `plan.md`, `SUMMARY.md`, graphs, frontiers, support pages, and validator fixtures together. The post-ship reorganization supersedes these target outlines via Decision 22; the supersession must still update the same coupled artifacts.

## Full-book implementation record (2026-12-20)

Phases 13–17 completed: 108 chapters across six paths × two languages, 12 graphs, 12 frontiers, seven supporting pages per language, bilingual SUMMARY and per-language metadata, full-book `scripts/validate_book.py` gates, and 41 fixture tests. Final validation: `mdbook build` → `python3 scripts/fix_book_urls.py` → `python3 scripts/validate_book.py` OK with 0 warnings; `python3 -m unittest discover -s tests` 41/41; Chinese FR-024 mean 27.8 chars (<=12: 16.9%, >60: 4.7%); English FK 54/54 chapters ≤12 (mean 8.5).

## Decision 21: Multilingual navigation — active-language TOC and language menu (2026-12-20)

**Context**: The full book ships with bilingual content in one mdBook, but the legacy `assets/js/lang-switch.js` targets `#sidebar` (mdBook 0.4) while mdBook 0.5.4 renders `#mdbook-sidebar` and populates `<mdbook-sidebar-scrollbox>` from the generated `toc-*.js` custom element. The sidebar therefore shows both language sections and the legacy toggle does not reliably inject. Clarifications require a rust-lang.org/zh-CN/ and wiki-style language menu, current-language-only TOC, equivalent-page switching, and deterministic fallback.

- **Decision**:
  - Keep `src/SUMMARY.md` bilingual and perform language navigation client-side in `assets/js/lang-switch.js` (plus optional pure-logic module `assets/js/language-nav-core.js`) and `assets/css/lang-switch.css`.
  - Maintain a small supported-language registry: `{code, label, shortLabel, htmlLang, homePath, tocPrefix}`. Initial entries: `zh` (`简体中文` / `中文`, `zh-CN`, `zh/introduction.html`, `zh/`), `en` (`English` / `EN`, `en`, `en/introduction.html`, `en/`). Future languages add one registry entry.
  - Inject an accessible language menu into the mdBook menu bar listing every supported language; mark the active language with `aria-current`; root/bilingual page has no active language. Use native links/buttons, visible focus, `aria-haspopup`/`aria-expanded`, Escape-to-close, and focus return.
  - Integrate with mdBook 0.5 by waiting for/observing `mdbook-sidebar-scrollbox` / `#mdbook-sidebar` after the TOC custom element inserts its `<ol class="chapter">`. Capture the full rendered TOC snapshot and a full-language route index in memory, then on language pages build a new `<ol>` containing only the neutral root overview (`index.html`) + the active language's `li.chapter-item` rows and replace the scrollbox content. Cloned links retain processed `path_to_root` hrefs and `.active`; preserve `scrollTop`; reattach `.chapter-fold-toggle` handlers; if `.on-this-page` header rows already exist, move them after the new active link (otherwise mdBook's `DOMContentLoaded` handler inserts them into the new DOM). On the bilingual root page keep the full TOC and mark no active language. Keep the full route index for fallback even after other-language nodes are removed.
  - Resolve switch targets from the captured full route index: (1) exact equivalent relative path in the target language; (2) if absent, nearest available translated page in the same knowledge path by numeric chapter order (tie → lower order; non-numbered path page → first available path page); (3) target language home (`/<lang>/introduction.html`, or first available target-language TOC entry). On the root page, selecting a language opens that language's home/introduction page. Drop localized heading hashes on switch; preserve the path and query string when present.
  - Keep the right-side page TOC (`theme/pagetoc.js`) unchanged; it is generated from the active page's headings and therefore follows the active language automatically.
  - Prevent bilingual TOC flash with a short pre-replacement visibility guard/timeout; ensure no-JS/slow paths still reveal the sidebar.
  - Test pure navigation logic with Node's built-in `node:test` (`tests/test_language_nav.mjs`, dev/test only, no npm dependency); extend `validate_book.py`/fixture tests to check built HTML links the language-nav assets and each language home exists; add manual/browser scenarios to `quickstart.md`.
- **Rationale**: mdBook has a single `SUMMARY.md` per book; client-side TOC replacement preserves one build, one search index, existing bilingual validation, and static GitHub Pages hosting. Replacing the rendered TOC removes other-language nodes from the DOM (cleaner accessibility/DOM) while reinitializing mdBook state; deriving route availability from the captured TOC avoids extra fetches/manifests and works offline (`file://`). A language registry makes future languages a one-entry change. Observing mdBook 0.5's custom sidebar avoids the legacy `#sidebar` failure mode.
- **Alternatives considered**:
  - Hiding other-language nodes with CSS/`hidden` only: rejected after the user asked for dynamic replacement; hiding leaves bilingual nodes in the DOM and requires visibility workarounds, while replacement gives a clean active-language tree at the cost of reinitializing mdBook state (handled above).
  - Separate mdBook build per language: rejected (duplicate config/builds, split search, more CI/deploy complexity, validator changes).
  - Custom mdBook preprocessor generating per-language sidebars: rejected (new Rust/Python build component, higher maintenance, still needs a single source for both languages).
  - CSS-only filtering of TOC links: rejected (cannot reliably hide `.part-title` text rows, cannot provide menu/fallback/accessibility state, leaves bilingual DOM).
  - Server-side language redirects: rejected (static GitHub Pages, no runtime server; root page remains a bilingual landing page).
  - Fetching target URLs with `HEAD` for fallback: rejected (fails on `file://`, adds latency/races, unnecessary because the captured TOC route index already contains all routes).
- **Out of scope**: filtering mdBook's global search index by language, persisting the last chosen language across visits, and authoring new language content. These are deferred and do not block FR-011/SC-007.

**Resolved unknowns**: mdBook 0.5 DOM target (`#mdbook-sidebar` + `mdbook-sidebar-scrollbox`), full-TOC snapshot/route index before replacement, mdBook state reinitialization (active link, fold handlers, scroll, on-this-page), fallback ordering, root-page behavior, and test strategy (Node core tests + Python built-HTML checks + browser smoke).

## Decision 22: Non-math content reorganization and module value/model audit (2026-12-22)

**Context**: The user asked to reorganize the newly added non-math content and evaluate whether each module's optimal value point is worth learning and whether it is the best mental model in its domain. The shipped baseline matches Decision 19 exactly: 40 non-math chapters per language (5 paths × 8 chapters: 7 content + path-end review), all using the 12-section template and the same seven canonical model IDs (`first-principles`, `map-is-not-territory`, `probabilistic-thinking`, `inversion`, `compounding`, `scale-thinking`, `marginal-thinking`). The audit found:

- All 85 model annotations across the 40 non-math chapters use only those seven IDs, but four IDs account for 79% of annotations; `scale-thinking` and `marginal-thinking` are used only four times each. Several annotations are label-fitting rather than explanatory (e.g., `first-principles` in the domino-physics chapter; natural-selection content in the epidemics/evolution bundle).
- Domain-canonical models are missing or thin: opportunity cost/scarcity/incentives, supply and demand, institutions/collective action, argument anatomy, ethics/value pluralism, decision under uncertainty, learning science (retrieval/spacing), self-determination/wellbeing, natural selection, energy/entropy, and tipping points.
- Weak, redundant, or misnamed shipped modules: `life/03-cognitive-breakthrough` (fuzzy pop-psych core), `nature/03-ant-mill` (near-duplicate of systems/complexity examples), `nature/06-domino-effect-physics` (physics syllabus with weak model fit), `nature/07-epidemics-evolution-biology` (three topics bundled; selection off-model), `common-sense/04-collaboration` (office-flavored title, student-group body), `society/05-information-diffusion-history` (history narrative, thin model fit). Four-chapter information and cooperation clusters, plus three threshold-heavy chapters, create duplication pressure.
- The “seven models hold up all six paths” framing is internally consistent but not a defensible claim of domain-best models. It is a small Munger-style latticework, not an argued domain-optimal taxonomy.
- Existing defects that must be cleaned with the reorganization: 14/40 English chapters link to Chinese `mental_models.md` anchors that do not exist on English headings; CJK leaks in five English chapters; three English SUMMARY titles drifted from frontmatter titles; nature frontier missing `historical` consistency; untracked stale `src/en/natural-world/` and `src/en/self-life/` directories; existing full-book work is uncommitted.

**Decision**: Reorganize the five non-math paths into **9 chapters per language each** — 8 content modules + 1 path-end comprehensive review (`order: 9`), with the `order: 5` content module also carrying the required `## 阶段复习` / `## Stage review` section (collapsible core points + comprehensive self-check + remediation via graph prerequisite edges). Math stays at 14 chapters. Target total: **118 chapters** (59 per language: math 14 + 5 × 9), within FR-005's 8–10 non-math budget. Create FR-031 / SC-026 for the module value and model-fit gate. Keep the seven canonical values and add **no new chapter frontmatter fields**; expand the model vocabulary through per-path `graph.json` `mental_model` nodes + `mental_models.md` documentation. Each module's value claim, primary/secondary models, evidence status, limits, and disposition are recorded in the matrix below and are an editorial contract, not a new schema field.

### 22a. Evaluation rubric and “best-fit” rule

**Value test** (is the module worth a reader's time?): score each candidate 0–3 on seven criteria; weights in parentheses. A content module ships only if it scores **≥20/27 weighted** (Decision 34 corrects the denominator) with no criterion at 0, and its primary model passes the five-part test below; otherwise it is reshaped, merged, moved, retired, or replaced.

| Criterion | Operational question | Weight |
|---|---|---|
| C1 Durable transfer | Does the deep structure apply in ≥3 contexts a year later, not just the chapter's example? | ×1 |
| C2 Explanatory / predictive power | Can it answer ≥2 “what if X changes?” questions and predict a surprising outcome? | ×2 |
| C3 Decision leverage | Does it change a consequential personal, civic, or work decision or reduce a recurring costly error? | ×2 |
| C4 Evidence status | Is it consensus/replicated, moderate, contested, or normative/practical philosophy? Are provenance and uncertainty stated? | ×1 |
| C5 Prerequisite / threshold value | Does it unblock ≥2 later modules or transform how the reader sees the domain? | ×1 |
| C6 Misconception remediation | Does it displace a specific common wrong model and satisfy dissatisfaction + intelligible/plausible/generative conditions? | ×1 |
| C7 Cognitive-load / scope economy | Is the core teachable in one short chapter with simple-to-complex staging, and what was cut to make room? | ×1 |

**“Best mental model in the domain” is not an absolute claim.** The book will say “best-fit for this stated reader outcome and audience, compared with a named alternative.” Every primary model must pass all five tests; otherwise it is a fact, skill, value, or metaphor rather than a mental model:

| Test | Pass condition |
|---|---|
| Simulation | The reader can mentally run the model forward and derive an outcome |
| Counterfactual leverage | It answers at least one “if X changed, Y would…” question |
| Structural correspondence | Relations map to the target system, not just surface resemblance |
| Scope / falsifiability | It commits to predictions and has stated failure conditions or limits |
| Generativity | It supports new inferences beyond the facts it was built from |

**Disposition vocabulary**: `keep` (retain core, light edit), `reshape` (same slot, new framing/model), `merge` (fold into another module), `move` (move to another path), `retire` (drop standalone; preserve valuable material as section/example), `new` (not in shipped baseline). **Evidence status labels** used below: `strong` (consensus or meta-analytic), `moderate` (context-dependent/limited), `contested` (mixed or replication-limited), `normative` (philosophical/practical, not empirical law).

### 22b. Path charters and ownership matrix

| Path | Charter (what it owns) | Primary question |
|---|---|---|
| `philosophy` 思想 | Knowing, reasoning, evaluating evidence, ethics and deciding | How should I know, judge, and choose? |
| `society` 社会 | Coordination through markets, money, institutions, and information | How do groups cooperate, conflict, and create prosperity? |
| `life` 人生 | Self-knowledge, motivation, emotion, relationships, meaning, personal strategy | How can I understand myself and live well? |
| `common-sense` 生活 | Evidence-based everyday effectiveness: learning, attention, writing, systems, tools, collaboration, negotiation | What practical methods actually help in daily life? |
| `nature` 自然 | Physical and living systems: energy/matter, evolution, ecology, networks, models, stability | How does the natural world work and change? |

**Single-home ownership**: the following overlaps are resolved explicitly; other paths may only apply/cross-link a model, not re-teach it.

| Overlap | Primary owner | Other path role / boundary |
|---|---|---|
| Formal logic / proof vs everyday argument | `math/09` owns formal deduction/argument form; `philosophy/02` owns claim–reason–assumption, validity vs soundness, steelmanning, and everyday/public arguments | Cross-link; philosophy avoids symbolic proof drill and math avoids repeating public-argument techniques |
| Decision under uncertainty | `philosophy/07` owns normative decision theory (expected value, risk, reversibility); `life/07` owns personal/career strategy heuristics (ABZ, real options, scenario planning) | Life explicitly labels ABZ as a practitioner heuristic; society/01 owns opportunity cost as economic choice |
| Evidence vs scientific models | `philosophy/03` owns epistemic justification, causal inference, evidence quality, replication; `nature/07` owns scientific modeling, measurement, uncertainty, nature of science | Neither repeats a generic “scientific method” chapter; cross-link |
| Heuristics/biases vs misinformation vs calibration | `philosophy/04` owns heuristics-and-biases/ecological rationality; `society/07` applies misinformation/prebunking; `life/01` applies self-calibration | No repeated bias taxonomy; each teaches its application |
| Learning science vs self-knowledge | `common-sense/01` owns retrieval/spacing/interleaving/feedback/fluency illusions; `life/01` owns self-knowledge, traits, tacit/explicit knowledge, calibration | Life does not teach study techniques; common-sense does not teach personality theory |
| Motivation/habits vs personal systems | `life/02` owns motivation, SDT, habit formation/cue mechanism; `common-sense/05` owns external planning, checklists, time management, planning fallacy | Cross-link; habit mechanisms only in life, tools only in common-sense |
| Environment cues / stress | `life/03` owns psychological emotion regulation/stress/resilience; `common-sense/02` owns attention/energy environment (sleep, movement, notifications, friction) | Cross-link; no medical claims |
| Relationships/conflict vs negotiation | `life/05` owns personal relationships, listening, boundaries, interpersonal conflict; `common-sense/08` owns instrumental negotiation (BATNA, interests vs positions) | Cross-link; no duplicate conflict chapter |
| Writing vs personal knowledge system | `common-sense/03` owns generative writing/explaining to think; `common-sense/04` owns capture/organization/retrieval/external memory | Cross-link; no re-teaching retrieval basics from module 01 |
| Trade/growth vs institutions vs market failure | `society/04` owns specialization, comparative advantage, productivity, GDP measurement; `society/05` owns institutions, game theory, collective action, Ostrom; `society/06` owns externalities, public goods, commons failure, government failure | Institutions as a growth condition in 04 cross-refs 05; commons appears as a failure case in 06 with Ostrom as counterpoint |
| Information/media vs biological contagion | `society/07` owns media/information diffusion, misinformation, prebunking; `nature/06` owns network mechanisms, R0, epidemic/biological contagion | Cross-link; distinct examples and mechanisms |
| Systems/complexity/tipping | `nature/01` owns stocks/flows/feedback/delay; `nature/02` owns emergence/self-organization/scale; `nature/08` owns tipping points, hysteresis, resilience, regime shifts | Ant mill is an example in 02, not a separate module; domino is an example, not a physics syllabus |
| Ethics vs personal meaning/wellbeing | `philosophy/06` owns normative ethics and value pluralism; `life/06` owns personal meaning, values, and wellbeing | Cross-link; no duplicate ethical theory in life |
| Authenticity/trust (retired standalone) | `life/05` relationships and `life/06` values/wellbeing absorb trust/integrity; `common-sense/06` applies team trust | No standalone authenticity chapter |

### 22c. Revised module matrix

The tables below are the authoritative value/model evaluation. `Bridge` means the primary model is a heuristic/framework or practical philosophy rather than a settled empirical law; it still passes the model test for its stated purpose but carries the stated limits.

#### `philosophy` — 思想 (9 chapters: 8 content + order-9 review)

| Order | Slug / title (zh / en) | Optimal value point (why worth learning) | Primary best-fit model (secondary) | Evidence / limits | Baseline disposition |
|---|---|---|---|---|---|
| 1 | `01-problem-framing.md` 问题拆解：先把问题问对 / Problem Framing | Turn a vague worry into an answerable question; surface assumptions and decompose before answering | `problem-framing` (`first-principles`) | Normative problem-solving practice; not an empirical law. Limits: framing heuristics can oversimplify; alternative: answer-first with iterative revision | reshape old `01-thinking-frameworks`; stop treating “first principles” as automatic label |
| 2 | `02-arguments-and-reasoning.md` 论证与推理 / Arguments and Reasoning | Evaluate everyday/public arguments: claim–reason–assumption, validity vs soundness, steelmanning, hidden assumptions | `argument-anatomy` (`steelmanning`) | Logic/argumentation consensus; formal-logic-only far transfer is weak (Nisbett 1987; Moore 2004; Monteiro 2019). Limits: generic “critical thinking” transfer is contested; teach situated examples | new + partial old `06-multi-perspective` and logic portions of old `07`; boundary with `math/09` |
| 3 | `03-evidence-and-science.md` 证据与科学方法：我们怎样知道 / Evidence and Scientific Method | Judge evidence quality, causal vs correlational claims, replication, uncertainty; read “a study says” critically | `causal-inference` (`evidence-evaluation`, `probabilistic-thinking`) | Strong methodological consensus; evidence hierarchies are context-dependent. Limits: not a single recipe; alternative: testimony/consensus when direct evaluation is impractical | merge old `02-seek-truth-from-facts` + old `07-scientific-method-evidence` (evidence half); boundary with `nature/07` |
| 4 | `04-cognitive-biases.md` 认知偏见：判断的捷径何时会出错 / Cognitive Biases | Recognize systematic intuitive shortcuts and when they fail; knowing biases does not immunize you | `heuristics-and-biases` (`probabilistic-thinking`, `inversion`) | Strong but replication-limited in places; heuristics are often ecologically rational (Gigerenzer 2010/2022). Limits: bias blind spot; avoid a pop list. Alternative: heuristics-first ecological rationality | keep old `03-cognitive-biases`; reframe from “bias list” to heuristics-and-biases |
| 5 | `05-knowledge-and-expertise.md` 知识、证词与专长 / Knowledge and Expertise | Decide when to trust testimony/experts, how to weigh disagreement, and calibrate confidence; **contains order-5 stage review + remediation** | `epistemic-calibration` (`testimony-and-expertise`, `map-is-not-territory`) | Philosophical/epistemic consensus; calibration training effects are modest. Limits: expertise is domain-specific; alternative: institutional verification | new; absorbs “mindware/procedural gap” material only where it serves calibration; stage review covers 1–5 |
| 6 | `06-ethics-and-values.md` 伦理与价值冲突：怎样面对“应该” / Ethics and Value Pluralism | Reason about right/wrong and competing values; understand consequentialist, duty, virtue lenses; steelman moral disagreement | `value-pluralism` (`moral-frameworks`, `steelmanning`) | Normative/practical philosophy, not empirical law; disciplinary consensus on frameworks. Limits: frameworks are lenses, not algorithms; alternative: single-rule moralism | merge old `06-multi-perspective-thinking` with new ethics core; retire its standalone slot |
| 7 | `07-decisions-under-uncertainty.md` 不确定性下的决策 / Decisions Under Uncertainty | Use expected value, base rates, risk, and reversibility to choose; distinguish normative decision theory from psychological bias | `expected-value-and-risk` (`decision-reversibility`, `probabilistic-thinking`) | Decision theory normative; descriptive biases well documented. Limits: EV ignores distribution/values; alternative: precautionary rule where catastrophic/irreversible; boundary with `life/07` | new; cross-link `society/01` opportunity cost and `life/07` personal strategy |
| 8 | `08-stoicism-and-practical-wisdom.md` 斯多葛与实践智慧 / Stoicism and Practical Wisdom | Practical philosophy of control, judgment, and character under adversity | `dichotomy-of-control` (`inversion`, `value-pluralism`) | Normative historical tradition (Stoicism); not an outcome-validated therapy. Limits: not passivity; preferred indifferents; avoid “just ignore feelings” | keep old `05-stoicism-control` (renumbered); label as practical philosophy |
| 9 | `09-comprehensive-review.md` 思想综合复习 / Philosophy Comprehensive Review | Integrate, retrieve, and route remediation across all eight modules; invite transfer to new arguments | Integration review (no new primary model) | Retrieval/spaced review evidence; limits: review cannot substitute for practice | keep, move comprehensive review from order 8 to order 9 |

#### `society` — 社会 (9 chapters: 8 content + order-9 review)

| Order | Slug / title (zh / en) | Optimal value point (why worth learning) | Primary best-fit model (secondary) | Evidence / limits | Baseline disposition |
|---|---|---|---|---|---|
| 1 | `01-scarcity-and-choice.md` 稀缺与选择：每个选择都有代价 / Scarcity and Choice | Every choice has an opportunity cost; incentives and marginal thinking explain behavior; foundational economic lens | `opportunity-cost` (`incentives`, `marginal-thinking`) | Strong disciplinary consensus; economists' top “powerful knowledge” pick (Modig 2020). Limits: not all value is monetizable; distribution/values are separate questions; alternative: accounting/budgeting view | new anchor; no shipped equivalent; cross-link `philosophy/07` and `common-sense/05` |
| 2 | `02-markets-and-prices.md` 市场与价格 / Markets and Prices | Prices coordinate dispersed knowledge; supply/demand; competition; unintended consequences of intervention | `supply-and-demand` (`price-signals`, `incentives`) | Strong consensus; folk preconceptions persist after instruction (Busom 2017; Brandts 2021); aggregation/equilibrium is a cognitive sticking point (Leiser & Shemesh 2018). Limits: simple diagrams mislead; power/institutions matter | new; absorb market framing from old `01-money` only where relevant |
| 3 | `03-money-credit-and-debt.md` 货币、信用与债务 / Money, Credit, and Debt | Money as credit/ledger, interest as time value, debt/default, inflation; accounting equation as a stock-flow record | `credit-and-time-value` (`stock-flow-accounting`, `compounding`) | Monetary history is debated (barter myth, chartalism vs commodity views); accounting equation is robust. Limits: avoid gold-standard polemics; double-entry is a model/tool, not the chapter's best model | merge old `01-money-from-where` + `02-debt-and-promises` + accounting section from old `04-double-entry`; retire standalone double-entry slot |
| 4 | `04-trade-and-growth.md` 分工、贸易与增长 / Specialization, Trade, and Growth | Specialization, comparative advantage, productivity, and institutions explain rising living standards; GDP is a measure with limits | `comparative-advantage` (`productivity`, `institutions`) | Trade theory strong; growth empirics and policy are contested. Limits: distribution, market power, environment, measurement; alternative: mercantilist/zero-sum intuition rejected but named | new; institutions as growth condition cross-ref `society/05`; add GDP/measurement caveat in body |
| 5 | `05-institutions-and-cooperation.md` 制度与协作：规则如何让人合作 / Institutions and Cooperation | Rules, credible commitments, incentives, repeated games, and Ostrom principles explain cooperation beyond markets; **contains order-5 stage review + remediation** | `collective-action` (`institutions`, `game-theory`) | Ostrom design principles supported across 91 studies (Cox 2010); configural, not one-size. Limits: context-dependent; no single recipe; alternative: pure moral exhortation rejected | merge old `07-institutions-and-cooperation`; add game theory; stage review covers 1–5 |
| 6 | `06-market-failures.md` 市场失灵：外部性、公共品与公地 / Market Failures | Identify externalities, public goods, commons dilemmas, and government failure; policy trade-offs | `externalities` (`public-goods`, `government-failure`) | Strong theoretical consensus; policy remedies contested; Ostrom commons cases qualify Hardin. Limits: government can fail too; avoid market-vs-state binary; alternative: purely private bargaining (Coase) only with low transaction costs | new; pulls public goods/commons out of old `07`; cross-link `society/05` |
| 7 | `07-information-media-and-networks.md` 信息、媒体与网络 / Information, Media, and Networks | How information spreads through media/networks; source evaluation, misinformation, prebunking; not “more information = truth” | `information-diffusion` (`prebunking`, `evidence-evaluation`) | Inoculation/prebunking improves discernment (Simchon 2025; Lu 2023 d≈−0.36) but attitude effects are mixed; media literacy evidence mixed (Droog 2025). Limits: no blanket skepticism; alternative: source-credibility checklist alone insufficient | merge old `05-information-diffusion-history` + old `06-information-literacy`; boundary with `nature/06` |
| 8 | `08-financial-cycles.md` 金融周期：杠杆、繁荣与收缩 / Financial Cycles | Credit/leverage feedback loops, bubbles, and macro instability; risk is systemic as well as personal | `financial-cycles` (`feedback-loops`, `compounding`) | Historical/empirical evidence real; macro theory is contested/ideological; cannot predict timing. Limits: no deterministic boom/bust law; alternative: efficient-market view; label contested claims | keep old `03-financial-cycles` (renumbered); cross-link `society/03`, `nature/01` |
| 9 | `09-comprehensive-review.md` 社会综合复习 / Society Comprehensive Review | Integrate/retrieve and route remediation across markets, money, growth, institutions, failure, information, and cycles | Integration review (no new primary model) | Retrieval/spaced review evidence; limits: review cannot substitute for civic practice | keep, move comprehensive review from order 8 to order 9 |

#### `life` — 人生 (9 chapters: 8 content + order-9 review)

| Order | Slug / title (zh / en) | Optimal value point (why worth learning) | Primary best-fit model (secondary) | Evidence / limits | Baseline disposition |
|---|---|---|---|---|---|
| 1 | `01-self-knowledge-and-calibration.md` 自知与校准：知道自己知道什么 / Self-Knowledge and Calibration | Build a realistic self-model: traits as dimensions not types (Big Five vs MBTI), explicit/tacit knowledge, calibration; know what you know and do not know | `metacognitive-calibration` (`big-five`, `tacit-explicit-knowledge`) | Big Five is a descriptive taxonomy; MBTI type structure is unsupported (McCrae & Costa 1989; Haslam 2019); calibration training effects are modest. Limits: traits probabilistic, not destiny; personality measures have validity limits; alternative: type-based personality tests | merge old `06-knowledge-types-and-gaps` with new self-knowledge; no duplicate with `common-sense/01` |
| 2 | `02-motivation-goals-habits.md` 动机、目标与习惯 / Motivation, Goals, and Habits | Understand autonomous vs controlled motivation, goal setting, and habit formation; debunk “21 days” and pure willpower | `self-determination` (`habit-formation`, `implementation-intentions`) | SDT has many meta-analyses but mostly cross-sectional (Ryan 2023; caution: SDT proponents); habits form around a median ~66 days with huge variance; implementation intentions d≈0.36 (Sheeran 2024). Limits: modest/contextual effects; alternative: punishment/willpower model rejected; ego-depletion claim is replication-limited (Hagger 2016) | rebuild old `03-cognitive-breakthrough`; retire its comfort-zone taxonomy as core; contested growth-mindset material only with caveats |
| 3 | `03-emotions-stress-and-resilience.md` 情绪、压力与韧性 / Emotions, Stress, and Resilience | Regulate emotion, reappraise, cope with stress, and recover from setbacks; surface behavior is not the whole story | `emotion-regulation` (`appraisal`, `stress-mindset`) | Emotion regulation/reappraisal evidence is robust; stress-mindset interventions are newer/modest (label moderate). Limits: not “just relax”; not clinical therapy; iceberg is a useful example, not the primary model; alternative: suppressions/avoidance | replace old `02-iceberg-model`; use iceberg as a section example; boundary with `common-sense/02` physiological energy |
| 4 | `04-learning-from-experience.md` 复盘：从经历中提取可迁移的知识 / Learning from Experience | Turn experience into transferable knowledge: separate facts from interpretations, identify causes, and test lessons | `experiential-learning` (`after-action-review`, `feedback-loop`) | Practical/organizational evidence; experimental base is modest. Limits: not blame/self-criticism; alternative: intuition-only learning; cross-link `common-sense/01` | keep old `04-after-action-review` (renamed; boundary with learning science) |
| 5 | `05-relationships-and-communication.md` 关系与沟通 / Relationships and Communication | Develop social connection, listening, boundaries, and conflict skills; relationships are a major wellbeing factor; **contains order-5 stage review + remediation** | `social-connection` (`active-listening`, `conflict-resolution`) | Social connection and loneliness evidence is strong; specific communication techniques vary in effect. Limits: not all conflict is resolvable; alternative: individualism/“just communicate” slogans; boundary with `common-sense/08` negotiation | new; absorb elements of old authenticity trust material; stage review covers 1–5 |
| 6 | `06-meaning-values-and-wellbeing.md` 意义、价值与幸福 / Meaning, Values, and Well-Being | Distinguish pleasure from meaning; clarify values and build wellbeing through autonomy, competence, relatedness, relationships, and attention | `eudaimonic-wellbeing` (`hedonic-adaptation`, `self-determination`) | SDT meta-analytic base is strong but mostly cross-sectional; PERMA is a framework with mixed evidence; hedonic adaptation is event-dependent (Diener 2018). Limits: happiness research is contested; not a promise of constant happiness; alternative: hedonic treadmill absolutism | keep old `07-happiness-relationships-meaning` reframed; move relationships content to module 5 but retain meaning/values here |
| 7 | `07-life-strategy-under-uncertainty.md` 不确定中的生活策略 / Life Strategy Under Uncertainty | Plan under uncertainty with options, scenarios, reversible experiments, and fallback paths; ABZ is a useful practitioner heuristic | `real-options` (`scenario-planning`, `expected-value-and-risk`) | Real options useful in strategic/quant contexts; ABZ is a practitioner heuristic, not a validated law; scenario planning is qualitative. Limits: avoid financialization and prediction; alternative: single-plan career/life course; boundary with `philosophy/07` | reshape old `01-abz-planning`; keep ABZ as an example, not the field-best model |
| 8 | `08-influence-leadership-and-responsibility.md` 影响、领导与责任 / Influence, Leadership, and Responsibility | Lead through trust, psychological safety, delegation, feedback, and responsibility for outcomes rather than command | `psychological-safety` (`trust`, `team-coordination`) | Leadership research is contested; psychological safety has moderate field evidence; limits: not a personality trait, context-dependent. Limits: avoid “great man” and charismatic-leader myths; alternative: transactional command | keep old `05-leadership` (renumbered/reframed); boundary with `common-sense/06` coordination |
| 9 | `09-comprehensive-review.md` 人生综合复习 / Life Comprehensive Review | Integrate and retrieve self, motivation, emotion, learning, relationships, meaning, strategy, and responsibility; route remediation | Integration review (no new primary model) | Retrieval/spaced review evidence; limits: review must invite action and reflection, not slogans | keep, move comprehensive review from order 8 to order 9 |

#### `common-sense` — 生活 (9 chapters: 8 content + order-9 review)

| Order | Slug / title (zh / en) | Optimal value point (why worth learning) | Primary best-fit model (secondary) | Evidence / limits | Baseline disposition |
|---|---|---|---|---|---|
| 1 | `01-learning-how-to-learn.md` 学会学习：记忆、练习与反馈 / Learning How to Learn | Use retrieval, spacing, interleaving, and feedback; recognize fluency illusions and debunk learning styles/rereading/highlighting | `retrieval-practice` (`spacing`, `interleaving`, `feedback`) | Strong classroom/meta-analytic evidence: retrieval g≈0.37, spacing g≈0.20, interleaving g≈0.40 (Ruitenburg 2026; Dunlosky 2013; Carpenter 2022); learning styles unsupported by crossover evidence (Pashler 2009; Clinton-Lisell 2024). Limits: effects vary; not “learn anything fast”; alternative: massed rereading | new path anchor; old `second-brain` and `mindware` procedural material cross-link here |
| 2 | `02-attention-energy-and-environment.md` 注意力、精力与环境 / Attention, Energy, and Environment | Design default environments (sleep, movement, notifications, friction) to protect attention and energy | `environment-design` (`cognitive-load`) | Cue/environment evidence strong (Wood & Rünger 2015); sleep/exercise evidence strong; digital-detox evidence mixed. Limits: no medical claims; alternative: pure willpower/“productivity hacks” | reshape old `01-balanced-life` + parts of old `06-tools-and-attention`; boundary with `life/03` stress and `life/02` habits |
| 3 | `03-writing-to-think.md` 写作与解释：把想法说清楚 / Writing and Explaining to Think | Writing/explaining forces organization, retrieval, and awareness of gaps; teach structure, examples, revision | `generation-effect` (`retrieval-practice`) | Generation/self-explanation/protégé effects are moderate; “writing-to-learn” evidence is mixed depending on task. Limits: not grammar/style course; alternative: passive reading/notes | keep old `03-writing-to-think`; boundary with `common-sense/04` |
| 4 | `04-personal-knowledge-system.md` 个人知识系统：第二大脑与检索 / Personal Knowledge System | Capture, organize, retrieve, and externalize memory; use tools with awareness that cognitive offloading can reduce internal retention | `cognitive-offloading` (`external-memory`, `retrieval-practice`) | Offloading improves immediate performance but can harm later retention (evidence mixed; recent AI-era memory research); PKM systems like PARA/Second Brain lack controlled validation. Limits: tool tinkering can become procrastination; alternative: memory-only or raw search | reshape old `02-second-brain`; remove brand-first framing; boundary with `common-sense/01`, `common-sense/07` |
| 5 | `05-planning-and-personal-systems.md` 计划与个人系统 / Planning and Personal Systems | Turn intentions into action via implementation intentions, checklists, priorities, and simple task systems; recognize planning fallacy; **contains order-5 stage review + remediation** | `implementation-intentions` (`checklists`, `planning-fallacy`) | Implementation intentions d≈0.36 across 642 tests (Sheeran 2024); time management correlates r≈0.25 with performance (Aeon 2021; modest claims); checklists context-specific; Pomodoro is not strongly proven (Biwer 2023). Limits: modest effects; structural constraints matter; alternative: willpower or “productivity system of the month” | merge old `07-life-systems` external tactics + new time/planning; habit mechanisms stay in `life/02`; stage review covers 1–5 |
| 6 | `06-collaboration-and-coordination.md` 协作与协调：让协作可追踪 / Collaboration and Coordination | Coordinate through roles, interfaces, records, and feedback; make work traceable; not “more meetings” | `team-coordination` (`common-knowledge`, `feedback-loop`) | Team/organizational research supports coordination practices; effect sizes vary. Limits: context-dependent; alternative: heroic individual work; boundary with `society/05` institutions and `life/08` leadership | keep old `04-collaboration`; fix title “协同办公” → 协作主题; body student-group examples stay |
| 7 | `07-tools-ai-and-judgment.md` 工具、AI 与判断 / Tools, AI, and Judgment | Use AI/tools without outsourcing judgment: automation bias, verification, source checking, and attention boundaries | `automation-bias` (`verification-loop`, `cognitive-offloading`) | Automation-bias/overreliance research is evolving (moderate/evolving); evidence changes fast. Limits: no hype; guidelines may age; alternative: tool-maximalism or tool-refusal; cross-link `society/07` | reshape old `06-tools-and-attention` (tools/AI half); move attention/energy half to module 2 |
| 8 | `08-negotiation-and-conflict.md` 谈判与冲突：从立场回到利益 / Negotiation and Conflict | Separate positions from interests, know your BATNA, create value and protect against agreement bias; applies to everyday conflict | `batna` (`interests-vs-positions`) | Negotiation research/practice supports BATNA and interest-based bargaining; modest field evidence; outcomes depend on power/context. Limits: not “win-win always”; alternative: zero-sum haggling; boundary with `life/05` relationships | new; retire standalone authenticity (trust/integrity content moves to `life/05`/`life/06`) |
| 9 | `09-comprehensive-review.md` 生活综合复习 / Living Comprehensive Review | Integrate learning, attention, writing, systems, collaboration, tools, negotiation; route remediation to modules | Integration review (no new primary model) | Retrieval/spaced review evidence; limits: must connect to actual routines | keep, move comprehensive review from order 8 to order 9 |

#### `nature` — 自然 (9 chapters: 8 content + order-9 review)

| Order | Slug / title (zh / en) | Optimal value point (why worth learning) | Primary best-fit model (secondary) | Evidence / limits | Baseline disposition |
|---|---|---|---|---|---|
| 1 | `01-systems-and-feedback.md` 系统与反馈 / Systems and Feedback | See stocks, flows, feedback loops, and delays; explain unintended consequences and why obvious fixes fail | `feedback-loops` (`stocks-and-flows`) | Systems/crosscutting-concepts consensus (NRC/NGSS); systems thinking can become vague if not tied to mechanism. Limits: diagrams can hide agency/politics; alternative: linear cause–effect; boundary with `nature/08` | keep old `01-systems-beauty`; rename for model clarity |
| 2 | `02-complexity-and-emergence.md` 复杂性与涌现 / Complexity and Emergence | Local rules create global order; self-organization, emergence, and scale; explain ant colonies, flocks, cities | `emergence` (`self-organization`, `scale`) | Complexity science consensus on core phenomena; boundaries and terminology are contested. Limits: metaphor risk; alternative: central-designer intuition; ant mill is an example, not a standalone chapter | keep old `02-complexity`; fold old `03-ant-mill` as a section; boundary with `nature/08` |
| 3 | `03-energy-matter-and-transformation.md` 物质、能量与转化 / Matter, Energy, and Transformation | Conservation, energy flows, dissipation/entropy, constraints: how physical change works without formula drills | `energy-conservation` (`entropy-dissipation`, `constraints`) | Physics consensus; energy/entropy are frequently misunderstood. Limits: avoid turning into a forces/torque syllabus; alternative: pure metaphor “energy”; domino is an example, not the model; boundary with `nature/06` | replace old `06-domino-effect-physics`; retain only the physical examples that serve energy/transformation; cross-link `society/08` |
| 4 | `04-evolution-and-genetics.md` 演化与遗传 / Evolution and Genetics | Variation, inheritance, and selection explain adaptation without purpose; genes as information flow; foundation of biology | `natural-selection` (`genetic-inheritance`, `information-flow`) | Evolution is fundamental consensus (AAAS Vision & Change); teleological misconceptions common. Limits: avoid social Darwinism; genetics simplified; alternative: intentional-design/teleology; split from old `07-epidemics-evolution-biology` | new; absorbs evolution half of old `07`; boundary with `nature/05` |
| 5 | `05-ecology-and-earth-systems.md` 生态与地球系统 / Ecology and Earth Systems | Ecosystems and Earth systems exchange matter/energy; cycles, climate, biodiversity, interdependence; **contains order-5 stage review + remediation** | `earth-system-cycles` (`ecosystem-interdependence`, `energy-flow`) | Ecological/Earth-system science robust; local predictions uncertain; climate evidence strong. Limits: policy vs science distinction; alternative: isolated-event view; stage review covers 1–5 | new; pulls ecology/biology-basics from old `07`; cross-link `nature/03`, `nature/06` |
| 6 | `06-networks-and-contagion.md` 网络与传播 / Networks and Contagion | Nodes/edges/hubs/weak ties; diffusion and biological contagion; R0 and threshold logic; why “more connections” is not better | `network-diffusion` (`reproduction-number`, `threshold-effects`) | Network science/epidemiology strong; R0 oversimplifies heterogeneity/behavior. Limits: model assumptions; alternative: single-cause / linear spread; boundary with `society/07` | keep old `04-network-science` + epidemic portion of old `07`; avoid info-diffusion duplication |
| 7 | `07-models-and-uncertainty.md` 模型与不确定性 / Models and Uncertainty | Models are simplifications; map is not territory; measurement, uncertainty, and nature of science; explicit reflection on model limits | `map-is-not-territory` (`scientific-uncertainty`, `nature-of-science`) | Consensus in science studies; nature-of-science needs explicit/reflective instruction (Cofré 2019; Abd-El-Khalick). Limits: not “anything goes”; alternative: model-as-reality; boundary with `philosophy/03` | keep old `05-map-is-not-territory`; add measurement/uncertainty; cross-link `philosophy/03` |
| 8 | `08-tipping-points-and-stability.md` 临界点与稳定性 / Tipping Points and Stability | Thresholds, hysteresis, regime shifts, and resilience: when small changes flip a system; distinguish tipping from ordinary change | `tipping-points` (`hysteresis`, `resilience`, `feedback-loops`) | Strong in ecology/climate/social-ecological systems; prediction is hard/contested. Limits: not all systems tip; domino is an example, not a law; alternative: smooth linear change; boundary with `nature/02` | new; absorbs critical/threshold examples from old `06`/`07`; no standalone domino/ant-mill |
| 9 | `09-comprehensive-review.md` 自然综合复习 / Nature Comprehensive Review | Integrate systems, complexity, energy, evolution, ecology, networks, models, tipping; route remediation | Integration review (no new primary model) | Retrieval/spaced review evidence; limits: review should use cross-domain phenomena | keep, move comprehensive review from order 8 to order 9 |

### 22d. Evidence and claim-strength guardrails

The matrix does not treat “best-fit” as license for overclaiming. The following qualifiers are binding on chapter prose and `mental_models.md` entries:

- **Learning science**: retrieval/spacing are strong; interleaving is moderate/feedback-dependent; learning styles are unsupported; Pomodoro is not strongly proven; “learning pyramid” percentages are not evidence.
- **Psychology/life**: Big Five is a descriptive taxonomy, not destiny; MBTI type structure is unsupported; SDT evidence is substantial but mostly cross-sectional; habit formation has a median around 66 days with huge variance (not a 21-day rule); implementation intentions are modest (d≈0.36); growth mindset effects are small/contested; ego depletion is replication-limited/debunked; stress-mindset evidence is newer/moderate; PERMA and positive-psychology interventions are frameworks with mixed evidence; ABZ is a practitioner heuristic; second-brain/PKM and cognitive offloading have mixed evidence; key “memory offloading” findings must be stated as context-dependent.
- **Society**: opportunity cost/incentives/supply-and-demand/institutions are consensus; economic policy and financial-cycle claims are contested and can carry ideology; do not present one school as settled; economics literacy tests can be ideologically loaded (Nelson & Sheffrin 1991); misinformation inoculation improves discernment, not blanket skepticism or guaranteed attitude change; personal accounting/stock-flow is a model/tool, not a law of economics.
- **Philosophy**: argument anatomy and epistemology are consensus methods; formal-logic-only far transfer and generic “critical thinking” transfer are contested; heuristics are often ecologically rational—do not reduce biases to a pop list; Stoicism is practical/normative philosophy, not an outcome-validated therapy; ethical frameworks are lenses, not algorithms; expected value is normative and can ignore distribution/catastrophic risk.
- **Nature**: evolution by natural selection, energy conservation, ecology/Earth systems, and network mechanisms are consensus; tipping points are real but hard to predict and not universal; R0 simplifies heterogeneity; nature of science must be explicit/reflective, not a single “scientific method” recipe; entropy and energy are commonly misunderstood; “forces” must not turn the module into a formula/torque syllabus.
- **Metaphors**: iceberg, domino, ant mill, “map is not territory”, and “second brain” may appear as examples or entry images, but they are not primary `models` annotations unless they pass the five-part test. Primary `models` entries must name a model, not a metaphor or brand.

### 22e. Baseline → target migration map

| Path | Target module | Source material (baseline) | Disposition |
|---|---|---|---|
| philosophy | 01 problem-framing | old `01-thinking-frameworks` | reshape; first-principles becomes secondary lens |
| philosophy | 02 arguments-and-reasoning | parts of old `06-multi-perspective` + logic portions of old `07` | new/merge; boundary with `math/09` |
| philosophy | 03 evidence-and-science | old `02-seek-truth-from-facts` + science half of old `07` | merge/reshape; evidence/science boundary with `nature/07` |
| philosophy | 04 cognitive-biases | old `03-cognitive-biases` | keep/reframe to heuristics-and-biases |
| philosophy | 05 knowledge-and-expertise | new; calibration and testimony focus; procedural-learning bridge moves to `common-sense/01` | new; stage review covers 1–5 |
| philosophy | 06 ethics-and-values | old `06-multi-perspective` + new ethics core | merge/reshape; retire standalone multi-perspective |
| philosophy | 07 decisions-under-uncertainty | new; parts of old `05-stoicism` control/decision examples | new; cross-link `society/01`, `life/07` |
| philosophy | 08 stoicism-and-practical-wisdom | old `05-stoicism-control` | keep/renumber |
| philosophy | 09 review | old `08-comprehensive-review` | keep/renumber |
| society | 01 scarcity-and-choice | new | new anchor |
| society | 02 markets-and-prices | new; market snippets from old `01-money` | new |
| society | 03 money-credit-and-debt | old `01-money` + old `02-debt` + accounting section from old `04-double-entry` | merge; retire standalone double-entry |
| society | 04 trade-and-growth | new | new; add GDP/measurement caveat; cross-ref `society/05` |
| society | 05 institutions-and-cooperation | old `07-institutions-and-cooperation` | keep/merge with game theory; stage review |
| society | 06 market-failures | new; public-goods/commons parts from old `07` | new; Ostrom counterpoint in 05 |
| society | 07 information-media-and-networks | old `05-information-diffusion-history` + old `06-information-literacy` | merge/reshape |
| society | 08 financial-cycles | old `03-financial-cycles` | keep/renumber |
| society | 09 review | old `08-comprehensive-review` | keep/renumber |
| life | 01 self-knowledge-and-calibration | old `06-knowledge-types-and-gaps` + new personality/calibration | merge/new |
| life | 02 motivation-goals-habits | old `03-cognitive-breakthrough` (minimal salvage) + new SDT/habit content | rebuild; retire comfort-zone taxonomy |
| life | 03 emotions-stress-resilience | old `02-iceberg-model` (example only) + new emotion regulation | reshape; retire iceberg as primary |
| life | 04 learning-from-experience | old `04-after-action-review` | keep/rename |
| life | 05 relationships-and-communication | new; trust/authenticity fragments from old `common-sense/05` | new; stage review |
| life | 06 meaning-values-wellbeing | old `07-happiness-relationships-meaning` | keep/reshape; relationships content moves to 05 |
| life | 07 life-strategy-under-uncertainty | old `01-abz-planning` | reshape; ABZ as example, not best model |
| life | 08 influence-leadership-responsibility | old `05-leadership` | keep/reframe |
| life | 09 review | old `08-comprehensive-review` | keep/renumber |
| common-sense | 01 learning-how-to-learn | new; procedural learning from old `philosophy/04-mindware` | new anchor |
| common-sense | 02 attention-energy-and-environment | old `01-balanced-life` + attention half of old `06-tools-and-attention` | reshape/merge |
| common-sense | 03 writing-to-think | old `03-writing-to-think` | keep |
| common-sense | 04 personal-knowledge-system | old `02-second-brain` | reshape; remove brand-first framing |
| common-sense | 05 planning-and-personal-systems | old `07-life-systems` (external tactics) + new planning/time content | merge/reshape; stage review; habits stay in `life/02` |
| common-sense | 06 collaboration-and-coordination | old `04-collaboration` | keep; rename title only |
| common-sense | 07 tools-ai-and-judgment | tools half of old `06-tools-and-attention` + new AI/verification | reshape |
| common-sense | 08 negotiation-and-conflict | new; old `05-authenticity` trust fragments move to `life/05`/`life/06` | new; retire standalone authenticity |
| common-sense | 09 review | old `08-comprehensive-review` | keep/renumber |
| nature | 01 systems-and-feedback | old `01-systems-beauty` | keep/rename |
| nature | 02 complexity-and-emergence | old `02-complexity` + old `03-ant-mill` import | keep/merge; ant mill becomes a section |
| nature | 03 energy-matter-and-transformation | old `06-domino-effect-physics` physical examples only | replace/reshape; cut torque/mechanics syllabus |
| nature | 04 evolution-and-genetics | evolution half of old `07-epidemics-evolution-biology` | new/reshape |
| nature | 05 ecology-and-earth-systems | new; ecology/biology-basics from old `07` | new; stage review |
| nature | 06 networks-and-contagion | old `04-network-science` + epidemic half of old `07` | merge/reshape |
| nature | 07 models-and-uncertainty | old `05-map-is-not-territory` | keep/reshape; add measurement/uncertainty/nature of science |
| nature | 08 tipping-points-and-stability | threshold examples from old `06`/`07` | new; no standalone domino/ant-mill |
| nature | 09 review | old `08-comprehensive-review` | keep/renumber |

### 22f. Plan, contract, validator, and test impact

- **Scope/artifacts**: `spec.md` FR-031/SC-026; this Decision 22; `plan.md` new reorganization section + Gate 1 refresh; `data-model.md` target counts/Module Value & Model Claim/MentalModel documentation fields + validation rule; `contracts/authoring-contract.md` v2.4 §2.3/§2.7/§2.9/§9/§10; `quickstart.md` §10 review protocol and count sync. `tasks.md` is deferred to `/speckit-tasks` per the existing plan convention.
- **Validator** (`scripts/validate_book.py`): `NON_MATH_CHAPTERS` must list the new 9 slugs per path (lines 40–91), `final_order` must become 9 for non-math (line 611), `ALL_CHAPTERS`/SUMMARY/learning_path expectations follow; order-5 stage-review gate stays and applies to the order-5 content chapter; graph model-node validation stays (lines 679–684); models documentation/coverage stays (lines 831–842); bilingual parity stays (lines 864–903); Mermaid-all-nodes check stays (lines 928–973). `CANONICAL_MODELS` at line 136 is currently dead code: remove it or make its governance explicit; do not claim it enforces model vocabulary. New model IDs require a `type: "mental_model"` node in each path graph where used and exact `mental_models.md` coverage; cross-path reuse repeats nodes per path graph. `validate_path_mermaid` requires all graph nodes/edges; budget readability.
- **No new frontmatter fields**: chapter schema, graph schema, path enums, and `values` enum stay unchanged; model evaluation is editorial in this decision/contract. `graph.json` may carry model descriptions/evidence/limits in existing optional `description` or allowed extra properties, but validator checks structure, not semantic best-fit.
- **Existing defects to fix during migration**: 14/40 English chapters with Chinese mental-model anchors (en `mental_models.md` headings are English); CJK leaks in 5 English chapters; 3 English SUMMARY title drifts (philosophy 02–04); nature `frontier.md` missing `historical` consistency; stale untracked `src/en/natural-world/` and `src/en/self-life/`; empty/unrelated legacy dirs. Add a SUMMARY link-text-vs-title parity check or explicit editorial audit because current validator checks targets/order but not link text. Keep zh/en slugs and order identical so language-nav exact/nearest fallback remains correct. Slug changes break old URLs; no redirect layer is planned (pre-release static book), so state this tradeoff.
- **Tests**: `tests/test_validate_book.py` copies the live `src/` tree, so full-book pass and parity/support/summary/cross-link mutation tests must be updated with the new list/order/titles; `tests/test_language_nav.mjs` hardcodes `life`/`nature` slugs and must update to new filenames.
- **Execution suggestion**: pilot one path (recommended `society` or `nature`) end-to-end through authoring → graph/frontier → support pages → validator/tests → bilingual parity before scaling to the other four. Commit/branch the existing uncommitted baseline first so the reorg diff is reviewable.

### 22g. Alternatives considered

- Keep the current 8-chapter outlines and only relabel models: rejected—would leave missing domain-canonical models, label-fitting annotations, and weak/duplicate modules unresolved.
- Use 10 chapters per path: rejected—adds broad but shallower coverage and more parity/validator burden; 9 (8 content + review) is enough for the core models.
- Add a new seventh path for “mental models”: rejected—fractures paths and contradicts FR-025; expand each path's model vocabulary and the cross-path overview instead.
- Introduce `best_model` or `module_value` frontmatter fields: rejected for now—not required by FR-025/SC-010 and would create silent-pass schema risk (`additionalProperties: true`); editorial matrix + graph/mental_models documentation is sufficient, with a later schema change only if machine-reading becomes necessary.
- Absolute ranking of “best model in field”: rejected—not defensible across contexts; use best-fit + evidence status + named alternative + limitations.
- Keep 7 generic models as mandatory annotations: rejected—creates label-fitting; retain them as cross-path lenses where genuinely explanatory, while allowing domain-specific primary models.

### 22h. Sources (selected; for editorial verification)

- Transfer and knowledge selection: Barnett & Ceci transfer taxonomy (https://pdf.retrievalpractice.org/transfer/Barnett_Ceci_2002.pdf); OECD Curriculum Overload (https://www.oecd.org/en/publications/curriculum-overload_3081ceca-en/full-report.html); Wiggins & McTighe UbD white paper (https://files.ascd.org/staticfiles/ascd/pdf/siteASCD/publications/UbD_WhitePaper0312.pdf); Young & Muller / powerful knowledge (https://www.tandfonline.com/doi/full/10.1080/00220272.2022.2089538).
- Explanatory/decision/causal criteria: Woodward, *Making Things Happen* (https://academic.oup.com/book/4324); SEP causal explanation (https://plato.stanford.edu/entries/causal-explanation-science); Gary 2011 (https://sms.onlinelibrary.wiley.com/doi/full/10.1002/smj.899); Klein NDM (https://psycnet.apa.org/fulltext/2015-45188-002.html); Gentner mental models (https://pages.ucsd.edu/~scoulson/203/mentalmodels.inpress.pdf).
- Misconceptions/sequencing: Vosniadou framework (https://www.sciencedirect.com/science/article/pii/0959475294900183); Chi & Roscoe (https://education.asu.edu/sites/g/files/litvpz656/files/lcl/chiroscoe_1.pdf); Meyer & Land threshold concepts (https://www.tandfonline.com/doi/full/10.11120/plan.2006.00170004); knowledge-space prerequisite structure (https://www.sciencedirect.com/science/article/pii/S0022249621000195); cognitive load (https://link.springer.com/article/10.1007/s10648-023-09782-w).
- Philosophy: APA undergraduate philosophy (https://www.apaonline.org/page/undergraduates); Nisbett et al. 1987 (https://doi.org/10.1126/science.3672116); Moore 2004 (https://www.tandfonline.com/doi/full/10.1080/0729436032000168469); Monteiro et al. 2019 (https://doi.org/10.1111/medu.13872); Gigerenzer & Gaissmaier 2010 (https://www.annualreviews.org/content/journals/10.1146/annurev-psych-120709-145346); Govier/fallacy taxonomy critique (https://informallogic.ca/index.php/informal_logic/article/download/2741/2182).
- Society: Modig 2020 economists' powerful knowledge (https://www.tandfonline.com/doi/full/10.1080/03075079.2020.1716319); Busom et al. 2017 (https://doi.org/10.1080/00220485.2017.1285735); Brandts et al. 2021 (https://doi.org/10.1016/j.joep.2021.102461); Leiser & Shemesh 2018 (https://doi.org/10.1017/s0140525x18000420); Ostrom/Cox et al. 2010 (https://ecologyandsociety.org/vol15/iss4/art38/main.html); Simchon et al. 2025 (https://doi.org/10.1016/j.copsyc.2025.102194); Lu et al. 2023 (https://pmc.ncbi.nlm.nih.gov/articles/PMC10498317/); Nelson & Sheffrin 1991 (https://doi.org/10.1257/jep.5.3.157).
- Life: McCrae & Costa 1989 (https://doi.org/10.1111/j.1467-6494.1989.tb00759.x); Haslam et al. 2019 (https://www.tandfonline.com/doi/full/10.1111/ajpy.12228); Ryan et al. 2023 SDT review (https://selfdeterminationtheory.org/wp-content/uploads/2023/01/2023_RyanDuineveldDiDomenicoEtAl_Meta-1.pdf); Lally/Gardner 2012 (https://bjgp.org/content/62/605/664); Sheeran et al. 2024 implementation intentions (https://www.tandfonline.com/doi/full/10.1080/10463283.2024.2334563); Diener et al. 2018 hedonic adaptation (https://pmc.ncbi.nlm.nih.gov/articles/PMC6329388/); Sisk et al. 2018 growth mindset (https://journals.sagepub.com/doi/10.1177/0956797617739704); Macnamara & Burgoyne 2023 (https://doi.org/10.1037/bul0000352); Hagger et al. 2016 ego depletion (https://journals.sagepub.com/doi/full/10.1177/1745691616652873); Hughes et al. 2013 psychological misconceptions (https://doi.org/10.2304/plat.2013.12.1.20).
- Common-sense: Dunlosky et al. 2013 (https://journals.sagepub.com/doi/10.1177/1529100612453266); Ruitenburg et al. 2026 classroom meta (https://doi.org/10.1007/s10648-026-10225-5); Carpenter et al. 2022 spacing (https://www.nature.com/articles/s44159-022-00089-1); Pashler et al. 2009 learning styles (https://journals.sagepub.com/doi/full/10.1111/j.1539-6053.2009.01038.x); Aeon et al. 2021 time management (https://pmc.ncbi.nlm.nih.gov/articles/PMC7799745/); Patzak et al. 2025 (https://www.frontiersin.org/journals/education/articles/10.3389/feduc.2025.1623228/full); Biwer et al. 2023 Pomodoro (https://bpspsychub.onlinelibrary.wiley.com/doi/full/10.1111/bjep.12593); Wood & Rünger 2015 habits (https://doi.org/10.1146/annurev-psych-122414-033417).
- Nature: NRC Framework crosscutting concepts (https://www.nationalacademies.org/read/13165/chapter/8); NGSS Appendix G (https://www.nextgenscience.org/sites/default/files/resource/files/Appendix%20G%20-%20Crosscutting%20Concepts%20FINAL%20edited%204.10.13.pdf); AAAS Vision & Change (https://www.aaas.org/sites/default/files/2025-07/Vision%20%26%20Change%20A%20Call%20to%20Action%202011_0.pdf); Cofré et al. 2019 nature of science (https://link.springer.com/article/10.1007/s11191-019-00051-3); Abd-El-Khalick review (https://onlinelibrary.wiley.com/doi/10.1002/sce.20460).

### 22i. Lock and supersession

**Locked 2026-12-22 (planned, not implemented)**: these five 9-chapter outlines and the module value/model matrix are the canonical targets for the next `/speckit-tasks` / implementation cycle. Any change must update this Decision 22, `spec.md` FR-031/SC-026, `plan.md`, `data-model.md`, `contracts/authoring-contract.md`, `SUMMARY.md`, `learning_path.md`, `mental_models.md`, both languages' graphs/frontiers, validator constants, and tests together. Decision 19 remains the shipped baseline; Decision 22 supersedes its non-math outlines for future authoring.

## Decision 23: World operating logic, history of ideas, and AI-era independent capability (2026-12-22)

**User direction**: “命名先不调整，待后续补充内容规划后，再调整。” The book’s goal is expanded from content coverage to helping a person shape and revise a worldview, understand the **operating logic of the world** through general-knowledge lenses (references: “世界的运行逻辑”, Oxford Very Short Introductions / 《牛津通识读本》, history of ideas / 《思想史》), learn via guided reinvention and personal life/practice with internal and external feedback, and develop **independent thinking/doing capability** for an AI era — including verification of AI outputs and independent taste/judgment. Examples such as AI solving the Riemann hypothesis or designing CPUs are treated as illustrative future/hard-problem cases, not established absolutes; the book must teach verification literacy and appropriate reliance rather than promise instant expert verification.

**Naming decision D-N1 (deferred)**: No path ID or display-name change in Decision 23; keep `philosophy`, `society`, `life`, `common-sense`, `nature`, `math` and their current labels. The fifth path remains `common-sense` for compatibility. Revisit naming only after supplemental content planning and a pilot; record any future rename as a separate coupled change. Naming is explicitly out of scope here.

### Research synthesis

- **Oxford Very Short Introductions (VSI) as a lens model**: short (~35k-word, ~6-chapter) discipline introductions with a field-defining opening, historicisation, epistemological guidance, live debates, and further reading; series pathways emerge from discipline modules, cross-links, and independent chapter entry points rather than a canonical reading order. VSI’s stated purpose is to help a reader decide whether they need to know more, not to exhaust a field. Critique: chronology-only “paper chain” narration without cause/effect or conceptual analysis fails. ([OUP VSI](https://global.oup.com/academic/content/series/v/very-short-introductions-vsi/?cc=us&lang=en); [OUP 750th VSI](https://corp.oup.com/news/reaching-a-milestone-with-the-750th-very-short-introduction/); [The Fortnightly Review](https://fortnightlyreview.co.uk/2011/12/oup-short-introductions/); [LA Review of Books](https://lareviewofbooks.org/article/vade-mecum-an-introduction-to-introductions/)).
- **History of ideas**: use serial contextualism — follow an idea across contexts but re-contextualize each appearance; continuity vs rupture is an empirical question, not an assumption. Avoid fixed canon/authority treatment; disclose selection criteria and omissions, include non-Western/global threads, and teach problem → prior answer → turning point → rival → present consensus/debate. ([Gordon, “What is Intellectual History?”](https://scholar.harvard.edu/files/pgordon/files/what_is_intell_history_pgordon_mar2012.pdf); [Armitage, “What’s the Big Idea?”](https://scholar.harvard.edu/armitage/files/hei.pdf); [deLusé, *There and Back Again*](https://digitalcommons.unl.edu/cgi/viewcontent.cgi?article=1210&context=nchchip); [Commission on RE 2018](https://religiouseducationcouncil.org.uk/rec/wp-content/uploads/2017/07/1-Final-Report-of-the-Commission-on-RE.pdf); [Cooling 2024](https://www.tandfonline.com/doi/full/10.1080/01416200.2024.2304693)).
- **World operating logic**: use a multi-lens map of levels/mechanisms, not one grand theory. Systems concepts (stocks/flows, feedback, delay) are best introduced through one concrete every-day example before formal diagrams; levels have distinct meanings (organization-chart, container/part-whole, emergent) and level slippage is a major source of misunderstanding; systems-thinking progressions (one loop → many loops; linear → exponential → s-shaped) give a teachable ladder. ([Meadows, *Thinking in Systems* excerpt](https://research.fit.edu/media/site-specific/researchfitedu/coast-climate-adaptation-library/climate-communications/psychology--behavior/Meadows-2008.%20Thinking-in-Systems.pdf); [Wilensky & Resnick, “Thinking in Levels”](http://ccl.northwestern.edu/1999/Wilensky&Resnick_ThinkingLevels.pdf); [Fisher 2023](https://www.frontiersin.org/journals/education/articles/10.3389/feduc.2023.1059733/full)).
- **AI-era independent capability**: overreliance/automation bias and under-reliance are both problems; explanations/trust framing alone do not reliably fix appropriate reliance; verification engagement and domain knowledge are protective; cognitive offloading can improve immediate performance while reducing retention; fluency/explanation length is not evidence; calibration can be trained through probabilistic prediction/self-scoring. Verification must be domain-specific and cost-aware, not blanket skepticism. ([Ha 2026 on XAI and reliance](https://www.tandfonline.com/doi/full/10.1080/10447318.2026.2770976); [Kreijkes et al. 2025 note-taking vs LLM-only RCT](https://doi.org/10.1016/j.compedu.2025.105514); [Barcaui 2025 retention RCT](https://doi.org/10.1016/j.ssaho.2025.102287); [Steyvers et al. 2025 confidence/accuracy](https://www.nature.com/articles/s42256-024-00976-7); [Cabitza et al. 2026](https://doi.org/10.1609/aaai.v40i47.41457)).
- **Status of hard-problem examples (verify at authoring)**: as of planning date, reports of AI-assisted machine-verified Lean work on the Riemann hypothesis (Nov 2026) are pending peer review/human comprehension; autonomous CPU-design prototypes are bounded by narrow specs, academic PDKs and reference-model checks, not commodity high-performance CPU design. Treat both as status-labeled verification cases (“machine verification ≠ understanding”; “spec + reference model + testbench do the catching”). Do not present them as settled facts or “AI alone solved it”; refresh dates/sources before publication. ([Nature RH report](https://www.nature.com/articles/d41586-026-03812-7); [IEEE Spectrum](https://spectrum.ieee.org/riemann-ai-proof); [Design Conductor preprint](https://arxiv.org/abs/2603.08716); [QiMeng CPU preprint](https://arxiv.org/abs/2506.05007)).

**Decision**: add a static cross-path **world-logic and independent-capability layer** consisting of **two support pages per language** plus compact integration into existing chapters/reviews — no seventh path, no path rename, no new chapter files, no new frontmatter fields, no runtime AI or interactive scoring.

- **Support pages**: `src/<lang>/world_logic.md` and `src/<lang>/independent_capability.md`; target support-page set **9 per language** (baseline 7 + 2). Planned Start Reading order: `introduction → learning_path → world_logic → mental_models → values → independent_capability → about-hello → faq → glossary`.
- **World-logic page**: required H2 skeleton and content below; a revisable multi-lens map, explicitly not a grand unified theory or a summary of any single referenced book; six paths as lenses; history-of-ideas thread with criteria/omissions/non-Western thread; optional further reading; limits/position; no fixed canon, no preaching, no path dependence.
- **Independent-capability page**: eight observable outcomes with self-checks; practice-feedback loop; AI-output verification protocol and six domain verification cards; diagnostic taste rubric; printable templates; six path project briefs; limits/safety/static-boundary; status/date-labeled cases; no instant-expert-verification promise.
- **Integration**: every path’s final review chapter gets a compact `## 路径实践项目` / `## Path Practice Project` block before its closing check linking to the full brief in `independent_capability.md`; new/reshaped content modules add a compact practice-feedback prompt inside existing `## 实践应用` / `## Practical Takeaway` (bold lead-in `**实践反馈**` / `**Practice feedback**`; heading unchanged); full protocols/briefs/templates live on the support page to protect chapter 5-minute/readability budgets; baseline backfill is tracked separately. Math integrates with `自己重新发明` / `Reinvent It Yourself` rather than adding a competing practice block.
- **History-of-ideas editorial rule**: each new/reshaped chapter’s `历史脉络` should show the five beats (problem → prior answer → turning point → rival → present consensus/debate) and avoid chronology-only narration; do not retrofit all baseline chapters at once; track backlog. Keep this editorial/spot-check rather than brittle keyword enforcement.
- **No path renames**: D-N1; keep existing IDs/labels (including `common-sense`). No seventh path. No new frontmatter fields.

### 23a. World-logic framework

**Five layers** (crossed by an action/feedback loop; not a rigid hierarchy): physical/energy; living/ecological; mind/behavior; social/institutional; formal/modeled. Each layer links to one or more path lenses and notes “what this layer does not explain.”

**Cross-layer mechanisms** (each must state evidence status, scope, limitations/failure mode, and at least one rival/contested framing):

| Mechanism | Evidence status / framing | Typical path anchors |
|---|---|---|
| Feedback and systems | Strong concepts across disciplines; diagrams can hide agency/politics; avoid grand-system overreach | nature/01, nature/02, society/08, life/02 |
| Energy and constraints | Established physical/thermodynamic principles; metaphor overreach warning | nature/03, nature/05 |
| Evolution and selection | Established in biology; not a universal law for all social change | nature/04, life/02, society/07 |
| Incentives and trade-offs | Strong economic/behavioral core; context/distribution/value trade-offs | society/01, society/02, society/05, society/06 |
| Information and uncertainty | Strong methods; media/ecosystem effects moderate/contested | philosophy/03, society/07, math/01–02, common-sense/07 |
| Networks and scale | Strong network/epidemic core; model assumptions and heterogeneity limits | nature/06, society/07, common-sense/02 |
| Emergence and complexity | Heuristic/contested vocabulary; boundary and definition problems; never a settled grand theory | nature/02, nature/08, society/05 |
| Learning and verification | Retrieval/spacing strong; calibration moderate; AI reliance evidence evolving | common-sense/01, life/04, philosophy/05, independent_capability.md |

**Six path lenses**: for each path state central question, what it explains, evidence style, blind spots, and key models; links must use path/concept/anchors (never chapter numbers/order) so Decision 22 renumbering does not break links. The lens map is a reading overlay, not a competing ownership taxonomy: Decision 22 charters/ownership matrix remain canonical for chapter ownership and model homes; `world_logic.md` cross-links to them.

**History-of-ideas thread**: start with a trans-path problem (e.g., how do we know? how do groups coordinate? how do complex systems change?), show 3–5 contextualized turning points, rival views, and what is still open. Disclose selection criteria and omissions; include ≥1 non-Western/global thread; avoid whig/presentism/first-discoverer myths and fixed canon lists. Further reading is optional (e.g., OUP VSI-style titles, history-of-ideas surveys), not required for comprehension and not a canonical list.

**Reader flow**: keep the page inside Start Reading (no new Part Title); `introduction.md` offers four reading modes (kernel-first, map-first, practice-first, linear; Decision 24 adds kernel-first) and marks both new pages as maps to dip into/return to after the first path; `world_logic.md` links to path charters/frontiers; path-end projects link to `independent_capability.md` anchors.

### 23b. Eight observable capability outcomes

Each outcome maps to a section/self-check and a practice opportunity; these are observable practices, not claimed learning gains/mastery.

| # | Outcome | Observable evidence |
|---|---|---|
| 1 | Frame a problem | Turns a fuzzy need into a question, definitions, constraints, success/falsification criteria |
| 2 | Independent-first answer | Writes a prediction/estimate/proof sketch/plan before consulting AI/experts |
| 3 | Model choice and scope | Names a model, assumptions, scope/limits, rival explanation; distinguishes model/fact/skill/value/metaphor |
| 4 | Domain verification | Executes the appropriate proof/experiment/causal/design verification card; identifies one falsifier/counterexample |
| 5 | Calibration and error log | Records confidence/prediction, compares outcome, diagnoses error mechanism (model/data/execution/assumption) |
| 6 | Practice-feedback iteration | Runs a small action/experiment; uses external feedback plus solitary fallbacks and internal signals; revises/re-tests |
| 7 | Appropriate AI reliance | Uses AI as draft partner; checks provenance/reproduction/counterexamples; knows when to accept, reject, or defer to experts |
| 8 | Taste and judgment | Compares exemplars on validity/depth/simplicity/robustness/evidence/fit/framing/originality; states and revises rationale |

### 23c. Practice-feedback loop

`Independent question/prediction → small action/experiment/artifact → external feedback (person, dataset, test, benchmark, primary source, physical outcome; solitary fallback) → internal reflection (confusion, confidence, emotion, effort — signal not truth) → revised model → spaced re-test/explain`.

Keep it compact inside existing `## 实践应用`/`## Practical Takeaway`; full worksheets live in `independent_capability.md`. External feedback must never be assumed available: include offline fallbacks (test suite, calculation, primary source, checklist, later outcome, peer review exchange when possible) and safety/privacy cautions (personal experiments; high-stakes or medical/mental-health claims require appropriate help). Do not use this loop as a substitute for existing reconstruction markers (stop-and-think, insight naming, thinking-moves) or the static knowledge check.

### 23d. AI-output verification protocol and domain cards

**Protocol** (static, printable):
1. Before consulting: write the problem/spec, success criteria, independent prediction/sketch; classify claim type (fact/math/proof, empirical, social/causal, design, value) and whether it is verifiable.
2. Decompose the output: claims, definitions, assumptions, hidden dependencies, provenance/citations; check that cited sources exist and actually support the claim.
3. Perform domain checks: re-derive proof steps/check definitions/edge cases; units/bounds/conservation/limit cases; experiment design/controls/replication; causal identification/confounders/base rates; tests/testbench/formal/differential checks/timing-power-thermal/PDK constraints; counterexample/strongest rival.
4. Run independent verification: second method, primary data/source, separate tool/person/model family; never use another model output as ground truth; formal/kernel check only establishes what it checks, not human understanding.
5. Apply stop/escalation rules: high stakes/irreversible/expensive → experts/formal review; stop when criteria met/cost exceeds; record unresolved uncertainty; distinguish verifiable from unfalsifiable/value claims.
6. Decide and calibrate: appropriate reliance (accept when verified, reject/flag when unverified, know when to defer), log confidence/outcome/error mechanism, revise and re-test.

**Domain cards** (each includes a falsifier and escalation): math proof; science experiment; social/causal + historical/factual claims (including hallucinated citations); philosophy argument; life/common-sense decision; engineering/CPU design (requirements → RTL/architecture → simulation/formal/differential tests → timing/power/thermal/PDK/limits). Hard-problem cases are status/date-labeled, with durable historical verification cases alongside them; no claim that a novice can verify frontier proofs/commercial CPU designs quickly.

### 23e. Taste and judgment rubric

- **Validity gate**: correctness/truth/constraint satisfaction is pass/fail; taste ranks only among valid options and never substitutes for verification.
- **Diagnostic criteria** (no weighted total score): explanatory depth; simplicity/elegance (trade-off with depth); robustness/edge cases; evidence quality/provenance; fit to constraints/audience/context; problem framing/importance; originality/insight.
- **How cultivated**: compare strong vs weak exemplars (proofs, arguments, explanations, designs, experiments), predict quality before expert verdict, state rationale, revise after feedback. Taste is domain-specific, calibrated by experience/exemplars/feedback; not contrarian preference, not a universal score, and not a substitute for domain knowledge.

### 23f. Path project briefs (full briefs on `independent_capability.md`; compact pointers in final reviews)

| Path | Project goal / deliverable | External feedback | Internal reflection |
|---|---|---|---|
| philosophy | Argument/claim audit: map claim–reasons–assumptions, steelman rival, predict likely objection | Counterexample/peer/source response; later evidence | Confusion/confidence shift; what assumption changed your view |
| society | Local rule/price/institution observation: predict effects, collect public data/observations, draw causal diagram, compare | Data/observed outcomes; peer critique | Surprise vs prior; which incentive/feedback was missed |
| life | Small behavior/relationship/attention experiment with baseline and 7-day or short timebox | Measured outcome/trusted-person feedback; schedule adherence | Energy/emotion/effort signals; what made action easier/harder |
| common-sense | Learning/attention/process experiment (e.g., retrieval vs rereading, attention audit, tool boundary) | Retrieval score, time/attention log, peer/tool feedback | Fluent vs durable learning; which friction cue worked |
| nature | Local phenomenon model/measurement (feedback/cycles/energy/network/ecology) with prediction and simple data | Measurement/physical outcome; replication/peer check | What data contradicted the model; scale/measurement limits |
| math | Independent derivation/verification/teaching of a concept or claim; compare with AI/proof/edge cases | Counterexample/second method/check/computation | Where you skipped a step; which definition/assumption caused error |

Each path’s final review chapter contains only a compact `## 路径实践项目` / `## Path Practice Project` block (goal, small offline-doable deliverable, success criterion, feedback source, timebox, AI-use rule, safety/privacy, link to full brief); `learning_path.md` lists projects/checkpoints. Projects must fit the 5-minute/readability budget; detailed worksheets live on the support page.

### 23g. Sequencing, cleanup, validator/test impact

- **G-W sequencing**: clean/zero baseline defects and remove stale `src/en/natural-world/` and `src/en/self-life/` directories (they contain unreferenced 9-file orphan chapters, no `graph.json`, contradict D-N1, can ship as orphan mdBook files, and are included by rglob support checks) before authoring. Add a validator/test check that no unlisted/orphan markdown exists under `src/<lang>/`. Wave 1 may add the two support pages + support-page-set contract/validator/SUMMARY/tests because they are chapter-count-independent. **Do not author path-end project blocks/practice prompts/history retrofit against the 8-chapter baseline**; Decision 22’s order-9/final-order-9 structural update must land first or in the same wave. Preferred order: clean/zero parity defects → Decision 22 structure/validator update → two support pages + path projects/practice prompts in same rewrite wave → history/readability backlog. If support pages ship first, they link by path/concept and do not cite chapter numbers.
- **Support-page/validator/test changes**: `SUPPORT_PAGES` 7→9 (planned order above), `validate_support` H2 skeleton/link/checklist checks for new pages, `validate_summary` exact order, both language SUMMARY entries, cross-links from introduction/learning_path/faq/about-hello/values/mental_models, all 44 Python fixture tests (including full-book/parity/support/summary tests), `tests/test_language_nav.mjs` route fixtures for new pages, `fix_book_urls.py`/`head.hbs` if per-page metadata, `AGENTS.md`/plan/data-model/quickstart counts. Add final-review `## 路径实践项目` heading check after Decision 22 (`final_order = 9`; do not add against baseline 8 unless optional). Add SUMMARY link-text-vs-title parity check if not already landed with Decision 22. No frontmatter/schema field changes; chapter count remains governed by Decision 22 (9 non-math, 14 math; total 118 target; baseline 108 until implemented).
- **Static/no-AI boundary**: no runtime AI/online service/dynamic personalization/interactive quiz/scoring; no required external tool/link; all protocols/checklists printable static Markdown; avoid `<details>` for worksheets or add print CSS; further reading optional. Existing FR-026/SC-021 and validator built-HTML checks remain.
- **Length/readability**: SC-008 5-minute and SC-002/SC-019 readability budgets remain; full protocols/briefs/templates on support page; chapter/review additions compact; do not duplicate full worksheets in chapters; do not rename `## 实践应用`/`## Practical Takeaway`; math integrates with existing `自己重新发明`.
- **Naming**: D-N1 path IDs/labels unchanged, including `common-sense`; revisit after supplemental content pilot. No new Part Title for the two support pages (place in Start Reading, update exact SUMMARY order).

### 23h. Alternatives considered

- One combined support page: rejected—worldview map (declarative) and independent capability (procedural) have different jobs and would be unwieldy; the capability protocol is long enough to need its own printable handbook.
- A third “AI tips” page: rejected—ages fast, duplicates capability page; fold AI verification into `independent_capability.md` with status/date labels and durable verification cases.
- A seventh “world logic” path: rejected—violates FR-005, recreates a fixed worldview track, contradicts FR-010/FR-009 and Decision 22g; use support-page lens map.
- Embedding only in introduction/mental_models: rejected—introduction already carries the three-layer framework and mental_models is a model index; a synthesis map and procedural handbook need first-class pages.
- New frontmatter fields (`practice_project`, `capability_outcome`, etc.): rejected—FR-031/Decision 22/23 require no new fields; `additionalProperties: true` would silently bypass parity checks; structure via headings/editorial checklist and existing sections.
- Runtime AI verifier/interactive quiz/AI tutor: rejected—violates static Phase 1 boundary and FR-026/SC-021; can be future platform work after content.
- Fixed canon/history-of-ideas survey: rejected—selection arbitrary; use disclosed criteria, contextualized threads, omissions/non-Western thread, no authority treatment.
- Instant “verify any AI output” promise: rejected—full verification is domain-, time-, and stakes-bounded; teach fast triage + how/where to verify + when to escalate.
- Retrofit every chapter in one pass: rejected—large multilingual churn; prioritize Decision 22 new/reshaped modules + support pages + path-end projects, track backlog.

### 23i. Sources (selected)

- VSI: [OUP VSI series](https://global.oup.com/academic/content/series/v/very-short-introductions-vsi/?cc=us&lang=en); [OUP 750th VSI](https://corp.oup.com/news/reaching-a-milestone-with-the-750th-very-short-introduction/); [The Fortnightly Review](https://fortnightlyreview.co.uk/2011/12/oup-short-introductions/); [LA Review of Books](https://lareviewofbooks.org/article/vade-mecum-an-introduction-to-introductions/).
- History of ideas/worldview: [Gordon](https://scholar.harvard.edu/files/pgordon/files/what_is_intell_history_pgordon_mar2012.pdf); [Armitage](https://scholar.harvard.edu/armitage/files/hei.pdf); [deLusé](https://digitalcommons.unl.edu/cgi/viewcontent.cgi?article=1210&context=nchchip); [Commission on RE 2018](https://religiouseducationcouncil.org.uk/rec/wp-content/uploads/2017/07/1-Final-Report-of-the-Commission-on-RE.pdf); [Cooling 2024](https://www.tandfonline.com/doi/full/10.1080/01416200.2024.2304693).
- World-logic/systems: [Meadows excerpt](https://research.fit.edu/media/site-specific/researchfitedu/coast-climate-adaptation-library/climate-communications/psychology--behavior/Meadows-2008.%20Thinking-in-Systems.pdf); [Wilensky & Resnick](http://ccl.northwestern.edu/1999/Wilensky&Resnick_ThinkingLevels.pdf); [Fisher 2023](https://www.frontiersin.org/journals/education/articles/10.3389/feduc.2023.1059733/full).
- AI-era verification/learning: [Ha 2026](https://www.tandfonline.com/doi/full/10.1080/10447318.2026.2770976); [Kreijkes et al. 2025](https://doi.org/10.1016/j.compedu.2025.105514); [Barcaui 2025](https://doi.org/10.1016/j.ssaho.2025.102287); [Steyvers et al. 2025](https://www.nature.com/articles/s42256-024-00976-7); [Cabitza et al. 2026](https://doi.org/10.1609/aaai.v40i47.41457); [Dunlosky et al. 2013](https://journals.sagepub.com/doi/10.1177/1529100612453266).
- Status-labeled AI examples: [Nature RH report](https://www.nature.com/articles/d41586-026-03812-7); [IEEE Spectrum](https://spectrum.ieee.org/riemann-ai-proof); [Design Conductor](https://arxiv.org/abs/2603.08716); [QiMeng](https://arxiv.org/abs/2506.05007). Verify dates/status before publication.

### 23j. Lock and supersession

**Locked 2026-12-22 (planned, not implemented)**: `world_logic.md` + `independent_capability.md` (support pages 7→9), path-end `## 路径实践项目` / `## Path Practice Project` blocks + practice-feedback prompts, history-of-ideas lens, AI verification/taste protocols, and gates G-W1–G-W8. Any change must update this Decision 23, `spec.md` FR-032/FR-033/SC-027, `plan.md`, `data-model.md`, `contracts/authoring-contract.md`, `quickstart.md`, `SUMMARY.md`, support pages, validator, tests, and docs together. Decision 22 remains the structural non-math reorg target; D-N1 keeps all path IDs/names unchanged/deferred, including `common-sense`. **Supplemented by Decision 24 (minimal-kernel overlay and 3-stage reading overlay; no new page/path/rename).**

## Decision 24: Minimal generative kernel and Knowledge Surface overlay (2026-12-22)

**Context**: The user’s principle: “打破学科边界，不是越多越好，从人的成长理解角度，世界最小内核是什么，进行学习理解，可以按最小内核的逻辑，自己重新发现，发明世界运行逻辑的细节。” Breadth is not the goal; a small generative kernel should let a reader derive/rediscover details. The user also proposed a 3-stage × 6-lens Knowledge Surface (Logic & Judgment; Models & Systems; Nature & Engineering; Society & History; Mind & Meaning; Craft & Creation), supplemental invariants (physical/energy, evolution/complex systems, games/incentives, history/institutions), and capabilities (framing, falsification/inversion, cross-layer grounding, metacognition/calibration). A user-provided book catalog scan (high-level thematic input only; no private file details recorded here) showed strength in systems/cybernetics, causality/judgment, economics/institutions, distributed-systems engineering, civilization history, and general introductions; it is thin in formal philosophy/meaning, natural/life sciences beyond math, and arts/language, and contains many work documents/duplicate formats. This supports a minimal-core + gap-focused approach, not topic accretion.

### 24a. Minimal generative kernel (5 invariants + 1 growth loop)

**Decision**: The kernel is **five cross-cutting invariants plus one human growth/verification loop**. It lives as a reading method inside `world_logic.md` under `## 如何使用这张地图` / `## How to Use This Map` (H3 subsections), not as a seventh path, a new support page, a new chapter sequence, or frontmatter fields.

| Invariant | Core question | Generative across domains | Common misconception / limit | What it generates |
|---|---|---|---|---|
| **1. Constraints and flows** | What is fixed? What flows, gets conserved, or dissipates? What is the cost/trade-off? | Thermodynamics/energy; biological metabolism; engineering budgets; economics scarcity/opportunity cost; personal time/attention | “Entropy = mess”; “energy is free”; “everything scales”; “only money is scarce.” Limit: constraints rule out but do not determine outcomes | Nature/engineering feasibility; math optimization; society opportunity cost; common-sense energy/attention |
| **2. Causality and feedback** | What causes what, through what mechanism? What loops/delays/nonlinearities follow? What changes if we intervene? | Homeostasis; ecology/climate; markets/bubbles; control systems; habits/relationships | Correlation = causation; feedback always self-corrects; fixing a knob fixes a system; central design creates all order. Limit: models simplify; observation ≠ intervention; diagrams can hide agency/politics | Models/systems, nature, engineering, society cycles, practice feedback, AI verification (counterfactual checks) |
| **3. Variation and selection** | What variants exist? What selects among them? What is retained/inherited? What path dependence results? | Natural selection/antibodies; markets/tech standards; culture/language; skills; trial-and-error learning | Evolution = progress; “the best always wins”; selection is always intentional; one-shot competition decides all. Limit: descriptive, not normative; drift and context matter | Evolution/ecology, technology diffusion, history/path dependence, craft iteration, AI model training (as a selection process) |
| **4. Agency and strategic interaction** | Who acts/wants what? What incentives and rules shape interaction? Who cooperates, free-rides, or holds power? | Game theory; institutions/Ostrom commons; organizations; negotiation; relationships; markets | People only respond to money; institutions = government only; always win-win or zero-sum; equilibrium = optimal. Limit: agents not always rational/strategic; culture/emotion/values matter; context-bound | Society/history, institutions/incentives, ethics-of-coordination, leadership/negotiation, mechanism design |
| **5. Information, models, and meaning** | What is signal vs noise? What model/assumptions represent reality? What is ignored? Whose values/meaning frame it? | Perception/memory; probability/statistics/information; AI/ML; language/writing/narrative; philosophy/epistemology/ethics; design | “More information = truth”; “model = reality”; “AI understands like humans”; “fluent explanation = correct”; “meaning is purely arbitrary.” Limit: models are approximate maps; facts do not derive values; interpretation is contextual | Logic/evidence, statistics/AI, language/writing, design/aesthetics, mental models, values/meaning |
| **+ Growth/verification loop** | Frame → independent model/prediction → act/test → external feedback → internal reflection/calibration → revise → spaced re-test | Personal learning/decision; science experiment; engineering build/test; writing/revision; AI-use/verification | Learning = receiving answers; confidence = correctness; AI answer = verified truth; failure = fixed identity; feedback = praise/blame. Limit: no guarantee of truth; feedback may be noisy/biased; high stakes require experts/tools | Every chapter’s reconstruction/practice loop; path projects; independent capability; AI verification/taste |

**Why 5+1**: the five invariants preserve distinct ways the world constrains, produces, filters, coordinates, and represents; the loop is the human-growth operator that turns static knowledge into calibrated action. Information/uncertainty cannot be omitted in an AI era; the loop is what makes independent thinking/verification operational. **Fallback**: if learners cannot hold five invariants, collapse to four (constraints/flows; causality/feedback + variation/selection; agency/strategic; information/models/meaning) with the loop unchanged; do not add a sixth content topic.

**“Not more is better” content rule**: any proposed detail/chapter must be derivable from the kernel through repeated application of these invariants and the loop (mechanism, prediction, feedback, counterexample, transfer). Details that cannot be re-derived are reference/appendices, not new path/chapter sprawl. Existing reconstruction markers (`停下来想一想`, insight naming, thinking-moves) are the micro form; the kernel is the macro reading method.

### 24b. Derivation into the six existing paths and 3-stage reading overlay

The proposed 3×6 Knowledge Surface is **not adopted as new path identities now**. It is evaluated as a **reading/growth overlay and deferred lens-name shortlist** under D-N1. The current six path IDs remain unchanged and are already the minimal structural set; the 3×6 labels map to them as follows:

| Stage (spiral) | Proposed lens label (deferred name) | Current path ID (unchanged) | Kernel primitives foregrounded | Coverage gap to strengthen later (no rename now) |
|---|---|---|---|---|
| 1 Cognitive foundation | Logic & Judgment | `philosophy` | Information/models/meaning + agency + loop (inference, evidence, bias, ethics, decision) | Explicit formal/informal logic, calibration/verification |
| 1 Cognitive foundation | Models & Systems | `math` | Constraints/flows + causality/feedback + information/models (formal/quantitative engine) | Information theory, control/feedback, game-theory/formal-verification bridge; current math remains the 14-chapter 初三/ worldview-math vertical slice |
| 2 World picture | Nature & Engineering | `nature` | Constraints/flows + causality/feedback + variation/selection | Engineering/computation as designed systems; physics/chemistry/biology/earth breadth |
| 2 World picture | Society & History | `society` | Agency/strategy + variation/selection + information/institutions | History/time and path-dependence as explicit thread; beyond economics/information |
| 3 Subject transformation | Mind & Meaning | `life` | Information/models/meaning + agency + loop (self, emotion, relationships, values, meaning) | Neuroscience/evolutionary psychology; normative ethics/meaning depth |
| 3 Subject transformation | Craft & Creation | `common-sense` | Loop + constraints/flows + information/models + strategic interaction (learning, writing, tools, collaboration, negotiation) | Design/aesthetics, prototyping/0→1 creation, AI harness/workflow |

**Why overlay only**: (1) current paths already form a 3×2 pair structure: `philosophy`/`math` (cognitive tools) — `nature`/`society` (world picture; can be displayed in either order) — `life`/`common-sense` (subject/action); (2) adopting new names as IDs would rename five paths, drop/absorb `math`, break FR-015/Decision 22/D-N1, and require remapping chapters/graphs/frontiers/URLs/tests; (3) the proposal's gaps (engineering, history/time, creation/aesthetics, formal philosophy/meaning) are real **coverage gaps**, not a reason to rename now; log them as content backlog in this Decision and future content planning. History/time is a cross-cutting diachronic operator (genesis prompt per chapter; history-of-ideas thread) rather than a separate path. Engineering/computation is a designed-system lens (constraints + information + feedback + selection) spanning `nature`, `math`, `common-sense`, and `independent_capability.md`; creation/aesthetics spans `common-sense`/`life`/`philosophy`.
**Stage progression**: Stage 1 (grammar) → Stage 2 (world) → Stage 3 (subject) is a **spiral reading order**, not an orthogonal classification matrix; the verification/reflection loop recurs in every stage. No new Part Title; `introduction.md` gains a fourth reading mode `kernel-first` alongside map-first, practice-first, linear, and `world_logic.md` H3 holds the full kernel/overlay. No new path or support page.
**Kernel placement**: under `world_logic.md` H2 `## 如何使用这张地图` / `## How to Use This Map`, add H3 `### 最小内核：五个不变量与一个成长循环` / `### The Minimal Kernel: Five Invariants and One Growth Loop` and H3 `### 从内核重新发明细节` / `### Rediscovering Details from the Kernel`. Keep the existing seven H2s and two support pages; no third page, no skeleton change.
**Overlap discipline**: four supplemental knowledge invariants from the user’s draft are not new rows: energy/physics → Constraints and flows (and existing Energy and constraints mechanism); evolution/complex systems → Causality and feedback + Variation and selection (existing evolution/emergence mechanisms); games/incentives → Agency and strategic interaction (existing incentives/trade-offs mechanism); history/institutions → Variation/selection + agency over time + history-of-ideas thread. Four capabilities map to existing outcomes: framing → outcome 1; falsification/inversion → outcome 4 + inversion model; cross-layer grounding → outcome 3 + cross-layer mechanisms; metacognition/calibration → outcome 5. Annotate as “kernel four” in the existing tables; do not add parallel lists.

### 24c. Plan/contract/data-model/validator impact

- **Spec**: FR-032 clause (f)/(g) and SC-027 updated; Key Entities `World-Logic Lens Map` carries kernel/overlay fields; Session 2026-12-22 clarifications add 3×6 overlay/minimal-kernel rules. No new FR/SC needed.
- **Plan**: `world_logic.md` content contract adds the two H3s and overlay mapping table; `introduction` adds kernel-first reading mode; add gate G-W9 (minimal-core overlay); no new support page/chapter/path.
- **Contract** (§2.8/§2.10/§10): world_logic H3s required; kernel map must use 5+1, three-stage overlay maps all six unchanged IDs (including math), no new path/rename/parallel taxonomy; editorial/no brittle keyword check.
- **Data model**: extend `WorldLogicLensMap` with `kernel` fields (invariants, growth_loop, stage_overlay, path_id_map, invariant_mechanism_refs, capability_outcome_refs); no new entity/frontmatter; validation rule 22 amended.
- **Quickstart §11**: checklist gains kernel H3/overlay/no-rename/no-new-page checks.
- **Validator/tests**: no new support page or schema change; H3s are editorial (H2 presence already validated when Decision 23 lands); no path enum changes; path naming D-N1 unchanged. Orphan/stale dir and parity cleanup sequencing from Decision 23 still applies.
- **Catalog gap treatment**: log as future content backlog, not auto-add: Technology/Engineering & computation (distributed systems, protocols, architecture, reliability, formal verification); History/time & path dependence; Information/cybernetics as bridge; Creation/design/aesthetics/prototyping; formal philosophy/meaning and natural/life-science breadth. Use the user’s library/catalog only as evidence of interests/gaps; do not copy private titles or restructure paths in this decision.

### 24d. Alternatives considered

- Adopt the 3×6 labels as new path IDs now: rejected—violates D-N1, drops/renames `math`, triggers a huge remap (see Decision 23/22 coupling), and mistakes a reading overlay for an ontology.
- Create a new `kernel.md` support page: rejected—third page contradicts Decision 23 architecture/alternatives; the kernel is a reading method for `world_logic.md`, not a new domain.
- Add a seventh “kernel” path: rejected—FR-005/FR-010; would repeat the worldview-as-content-track error.
- Four-primitive kernel: viable fallback (fold strategic interaction into variation/selection) but loses readability for social/institutional concepts; keep 5+1 with loop.
- Add the four draft invariants/capabilities as new parallel lists: rejected—duplicates existing mechanisms/outcomes; annotate instead.
- Keep expanding topic/paths to fill library gaps: rejected—the user’s point is generativity, not coverage accumulation; gaps enter backlog/derivation, not path proliferation.

### 24e. Sources (selected)

- Suggested by synthesis: Wiggins & McTighe, *Understanding by Design* (big ideas/enduring understandings): https://andymatuschak.org/files/papers/Wiggins,%20McTighe%20-%202005%20-%20Understanding%20by%20design.pdf
- AAAS, *Science for All Americans* (common themes/habits of mind): https://www.aaas.org/resources/science-all-americans
- NRC, *Framework for K-12 Science Education* crosscutting concepts: https://www.nationalacademies.org/read/13165/chapter/8
- Meadows, *Thinking in Systems* and leverage points: https://faculty.washington.edu/stevehar/Meadows.pdf / http://donellameadows.org/archives/leverage-points-places-to-intervene-in-a-system
- Pearl & Mackenzie, *The Book of Why* (ladder of causation): https://bayes.cs.ucla.edu/WHY/why-ch1.pdf
- Holland, complex adaptive systems: https://cacm.acm.org/research/adaptive-computation
- Ostrom, Nobel lecture (commons/institutions): https://www.nobelprize.org/uploads/2018/06/ostrom_lecture.pdf
- Whitehead, *The Aims of Education* (inert ideas) and Bruner structure: https://newrepublic.com/article/104264/the-aims-education; https://infed.org/dir/welcome/jerome-bruner-and-the-process-of-education
- Kolb experiential learning cycle: https://www.torontomu.ca/experiential-learning/faculty-staff/kolbs-el-cycle
- Dunlosky et al. 2013, effective learning techniques: https://journals.sagepub.com/doi/full/10.1177/1529100612453266
- Munger, latticework (contrast: inventory is not the kernel): https://stripe.press/poor-charlies-almanack/chapter-three
- Big History thresholds (narrative/application, not primitive): https://www.oerproject.com/OER-Materials/OER-Media/HTML-Articles/BHP/Unit1/What-Makes-Big-History-Big
- Threshold concepts (transfer/transformative learning): https://sites.utm.utoronto.ca/thresholdconcepts/content/what-are-threshold-concepts

**Caveats**: no single authoritative “world kernel” exists; this is a cross-domain synthesis. Pearl’s ladder is epistemic, not ontology; Ostrom’s principles are domain-bounded; thesis-level “world logic” is a map, not a grand theory. Learning-loop evidence supports retrieval/spacing/feedback but not guaranteed transfer; the 3×6 labels are a teaching overlay, not a validated taxonomy.

### 24f. Lock and supersession

**Locked 2026-12-22 (planned, not implemented)**: Decision 24 supplements Decision 23 and amends FR-032/SC-027 with the 5+1 minimal kernel, H3 placement under `如何使用这张地图`/`How to Use This Map`, the 3-stage × 6-current-path overlay, and D-N1 reaffirmation (no path renames/new path/new support page/frontmatter/chapter budget change). Any change must update this Decision 24, Decision 23j cross-reference, `spec.md` FR-032/SC-027, `plan.md` G-W9/content contract, `data-model.md` WorldLogicLensMap/rule 22, `contracts/authoring-contract.md` §2.8/§2.10/§10, `quickstart.md` §11, and any affected tests/docs together.

## Decision 25: Review sync 2026-12-24 — SC-030 numeric gate (D2), budget re-derivation (D3), R1 naming, kernel boundary notes (2026-12-24)

**Context**: `spec.md` Session 2026-12-24 — Review sync block. The spec is the sole authority; this decision records the approved review-sync outcomes downstream so `research.md` stops being stale (T211).

- **D2 — SC-030 rewritten as a numeric pre-registered pilot gate** (was "不可判"): fixed comprehension item set with a ≥6/8 pass rule; one verification-card task scored accept/reject/defer against a written rubric; misconception pre→post delta ≤0; median measured reading time ≤ the cap computed from the validator's language-specific reading-speed constants; 8–12 初三 readers with anonymous labels (Slice Evidence Protocol anonymity rule); 7-day delayed re-check; items drawn preferentially from `graph.json` `assessment_point` criteria (observable judgments). The gate passes only if all four numeric rules hold; thresholds are fixed before the pilot and MUST NOT be re-declared afterward. The pilot runs on the existing 108 chapters plus only the kernel/loop page, BEFORE the 118-chapter migration and path-ID rename. Static/offline; validation gate, not an in-book score or interactive quiz.
- **D3 — support-page budgets re-derived from the mandated-content inventory** (old caps 3,000/2,000 and 4,000/2,600 retired as arithmetically incompatible with the required content): `world_logic.md` ≤4,500 中文字符 / ≤3,000 英文词; `independent_capability.md` ≤7,000 中文字符 / ≤4,500 英文词; each path project brief ≤300 英文词. Enforced by the validator with language-specific reading-speed constants (temporary values zh ~350 字/分, en ~200 词/分 `[estimated: 成人默读常规值]`, re-settable per SC-008). Chapter duration is computed from actual body length, not frontmatter `estimated_read_minutes`. If the constants make existing chapters broadly exceed the 5-minute promise, a one-time SC-008 baseline re-calibration (layered durations or a new threshold, with recorded rationale) is mandatory before the pilot.
- **R1 — `common-sense` naming decision**: the zh display label 生活 collides with the 人生 path label 人生 (SUMMARY Part titles, frontier labels, introduction adjacent lines, and a `life/07` chapter title containing "生活") — confirmed a reader-facing defect and already caught by existing validation. Pre-pilot: fix the display label (default pair 实践·Practice; candidates 方法·Methods / 技艺·Craft / 日常系统·Everyday Systems; final pair confirmed at sync), touching ~10 label surfaces (SUMMARY, PART_LABELS, README, introduction, learning_path, frontier, chapter self-references, mental_models/values/about-hello). Path ID `common-sense` stays unchanged; the full ID rename (240 references / 79 files including 3 schema enums and ~46 inbound links) is folded into the 118/9 migration and executes post-pilot. New validator checks: zh/en Part-label pairwise uniqueness, plus label consistency of README/introduction/learning_path against PART_LABELS. `common-sense/04` chapter-title mismatch (office-flavored title, student-group body) is fixed with the sync.
- **Kernel boundary notes**:
  - *Microkernel expression*: the 5+1 kernel is expressed in the microkernel sense — the five invariants plus the loop are the only resident mechanisms; the six paths are user-space services (content/policy); the reader is the human-in-the-loop process.
  - *Physics terminology corrections*: the Standard Model contains 3 of the 4 known fundamental interactions (gravity excluded and unquantized); the only experimentally confirmed unification is electroweak (Nobel 1979); grand unification (SU(5)-type) failed on unobserved proton decay (Super-K, τ/B(p→e⁺π⁰) > 2.4×10³⁴ years); no accepted four-force unified theory exists. The five invariants are cross-layer indices of emergent-level laws (Anderson 1972, *More is Different*: each level has new laws; reduction ≠ reconstruction), NOT derivations from fundamental interactions; invariant 1 (constraints/flows) descends from symmetry→conservation (Noether: energy conservation ← time-translation symmetry) and precedes forces; physics = derivation, kernel = dispatch; compactness as an ideal (small rule set → large phenomenology) is this metaphor's only legitimate heuristic; the invariant count is never fitted to a physics analogy (4 ≠ 5).
  - *OS terminology*: use microkernel wording; Linux/BSD are monolithic kernels (not "macro kernel" — non-standard English), MINIX/QNX/L4 are microkernels, XNU/Windows NT are hybrids; "personal in the loop" is a coined phrase — standard family is human-in/on/out-of-the-loop + human-in-command; "edge of chaos" is attributed to Packard (1988) and disputed; complex-systems anchors: Anderson 1972, Nicolis & Prigogine 1989, Holland 1995. Reader-facing OS metaphor appears at most once with an SC-029 boundary note; the two existing reader-facing metaphors (`common-sense/08`, `philosophy/05`) are aligned at sync per SC-029.
  - *Loop preconditions*: the loop's claim is conditional on feedback being available, actions reversible, and trial cost low; in intimate/irreversible domains (marriage, parenting, health, large finances) it runs substitute protocols — small reversible probes, pre-commitment instead of iteration, vicarious feedback (learning from others' outcomes; frontier/expert pages are its material), third-party signals. This clause also covers the isolated 初三 reader's external-feedback gap (2026-12-24 three-scenario reverse audit: 18 cells = 13 strong / 3 medium / 2 weak; weaknesses concentrated in the Life high-commitment core).
  - *Is-ought boundary*: the agency/strategic-interaction invariant gets a boundary note — irreversible decisions = real options / pre-commitment (search domain vs commitment domain), indexed to `life/01` ABZ and the society risk chapter, with no new invariant; the kernel-level is-ought sentence: empirical claims go through the evidence protocol (the loop is the verification route), normative claims through argument and reflective equilibrium, and neither may impersonate the other (method-side mirror of FR-036).
  - *Scenario fields*: the three-scenario axis enters only as a user-space field — FR-033 project briefs and `independent_capability` domain cards gain an "用在哪儿" scenario field whose values are verb phrases 向内生长 Self-inward / 向外创造 Work-outward / 安顿日常 Life-settle, never the nouns 个人/生活 (avoids re-creating the 生活/人生 collision; the scenario boundary itself is a literature-unstable construct — Self/Work/Life are permeable role containers, not mutually exclusive boxes).
  - *7↔5 migration coupling*: the deployed 7-model lattice and the 5+1 invariant kernel cross-cover rather than supersede each other — `first-principles`/`inversion`/`scale-thinking`/`marginal-thinking` are method-actions belonging to the loop's predict/test steps; agency/incentives has no model ID in the deployed registry, so a game/incentive model ID is added at migration to hook the society incentive/institution content; the ownership map MUST carry the explicit 7↔5 mapping or deployed routing breaks when `world_logic` lands.
- **Rationale**: these are the spec's approved 2026-12-24 records (D2/D3/R1 + kernel boundary notes); recording them here keeps plan/contract/downstream syncs anchored to one decision list.
- **Spec authority**: spec Session 2026-12-24 block; SC-030; FR-033/FR-036; SC-008/SC-029; Key Entities `Grade-9 Pilot Evidence`.

## Decision 26: Kernel boundary absorption, falsification condition, reinvention boundary (2026-12-25)

**Context**: spec Session 2026-12-25 — "Kernel boundary absorption, six-path projection verification, canonical vocabulary" (first three Q&As). External model review (2026-12-25) independently reached the same microkernel verdict.

- **Triple negation — the kernel is NOT a full-coverage knowledge taxonomy / compressed executable wiki / pure derivation engine**: any 6-path / 8-domain / scenario×capability matrix is a **lossy projection** — it covers the high-frequency trunk and common intersections only; the long tail (判例 case law, supply chains, clinical judgment, 地方志 local chronicles, tacit crafts) does not enter the catalog and lives in frontier pages and sources. A wiki is a fact-narrative store, not an executable engine; compression would discard falsifiable evidence; analogy ≠ causation. The kernel does not do pure derivation.
- **The kernel's three real functions** — routing (dispatch a question to a path/lens: the `mental_models` dispatch table plus prerequisite/cross-path edges), compression (the five invariants + common failure modes; the beneficiary is the reader's cognitive load, NOT AI context economics), and verification (the loop + evidence grading + falsification conditions) — are already carried by FR-032(i)/(f), FR-025/FR-028, and FR-036 respectively. A fifth metaphor name, "meta-knowledge index layer", is NOT adopted (FR-035 fence: 如无必要勿增实体). An "executable kernel" (accepts input, runs constraints, reports errors, rolls back) is explicitly rejected — it violates the Phase 1 static constraint; the closed loop is executed by the reader (human-in-the-loop), not by a software engine.
- **Reinvention boundary** ("自己重新发明" can / cannot): CAN re-derive structure from known axioms, conservation laws, game structures, and engineering patterns, and perform cross-domain transfer (worked example → faded completion → self-check); CANNOT manufacture empirical facts (unobserved constants, historical events, instantaneous supply/demand) — new facts enter only through `sources` and evidence labels. The physics side was already sealed by FR-032(l) (physics = derivation, kernel = dispatch); the method-side boundary sentence is written into FR-036.
- **Falsification into the loop and criteria**: the loop's test step and `assessment_point` criteria now state "how it can fail / what observation would overturn this", not merely "how it counts as passing" (FR-032(f) carries the sentence); the model side's FR-031 five-part test already includes scope/falsifiability. No new frontmatter field.
- **Spec authority**: spec Session 2026-12-25 Q1–Q3; FR-031/FR-032(f)(l)/FR-035/FR-036.

## Decision 27: Six-path projection verification verdict and audit findings (2026-12-25)

**Context**: spec Session 2026-12-25 Q4 — a structural verification of the six paths as a "high-frequency projection" (receipts on file).

- **Verdict — the six paths hold**: each path has an independent reader task (the introduction's "它回答的问题" table); chapter order difficulty runs foundational → intermediate → advanced monotonically; cross-path body links total **118**, with **26/30 directed path pairs connected** (the 4 missing pairs all point TO `math` — only `nature` links back to mathematics); frontier pages carry open questions (the long-tail entry point); coverage gaps are deliberate, recorded exclusions — literature/art and 国学 at 0 coverage (except a `math/08` perspective/art-history side note), and health/law/history used only as transfer examples.
- **Structural defects found and their dispositions (on record, not new decisions)**:
  - `math/14` "前八篇" 8-chapter template leakage — fixed (11 instances; the English text was already correct).
  - `learning_path` prerequisite table (09's prerequisite = 04) vs `graph.json` (08→09) inconsistency — concept-edge reordering folded into the FR-035 existing tech-debt queue, not a separate decision.
  - `mental_models` dispatch missing the `marginal-thinking` non-math route — fixed (added `common-sense/01` 平衡生活, bilingual).
  - 40 chapters carry 58 `models` tags with no body anchor (heuristic: 42 strong / 16 weak; synonyms cause over-reporting; each needs a per-chapter editorial ruling "teach it or drop it") — queued as a tag↔body linkage check plus an editorial ledger.
  - The 生活/人生 label collision and the `common-sense/04` title mismatch stay in the existing R1 / engineering queues unchanged.
- **Spec authority**: spec Session 2026-12-25 Q4; FR-008/SC-006; FR-028; FR-035.

## Decision 28: Canonical kernel/scenario/entry-mode vocabulary (2026-12-25)

**Context**: spec Session 2026-12-25 Q5 — layering uses the book's business language; OS words are demoted to annotations.

- **Metaphor discipline**: reader-facing OS metaphors stay at ≤1 use with an SC-029 boundary note (current state: `philosophy/05:25` and `common-sense/08:30`, bilingual — 4 spots, 0 boundary notes; queued under the SC-029 sync; the boundary sentence may borrow the grounding line "系统是拿来用的，不是拿来一次做对的").
- **"shell" is NOT an architecture term**: the word appears in no document and is not introduced. The entry-shell function is carried by existing components: entry modes (FR-034 — 内核先行 kernel-first / 地图先行 map-first / 问题先行 problem-first / 线性 linear — not yet implemented; `introduction:97` still holds the stale "十四篇按编号顺序读" draft, rewrite queued in intro-rewrite), the scenario field (FR-033 "在哪儿用"), and the `learning_path` index.
- **Canonical word list** (the sole canonical vocabulary; everything else is annotation or colloquial): 世界内核 **world kernel** (= the five invariants + the verification loop; 微内核/microkernel is only a phrasing annotation), 求证循环 **verification loop**, 场景 **scenario** (向内生长 / 向外创造 / 安顿日常; English: Self-inward / Work-outward / Life-settle), 入口模式 **entry modes**, 路径 **path** ("user-space services" is only an annotation), 透镜 **lens**, 调度 **dispatch** (路由/routing is a synonym annotation).
- **AGENTS.md receipt**: the current AGENTS.md contains zero kernel terminology (8 term groups, 0 hits) — it is regenerated against this word list in the T4 downstream-sync batch (see Decision 30/31).
- **Spec authority**: spec Session 2026-12-25 Q5; FR-033/FR-034/FR-035; SC-029.

## Decision 29: AI-slop removal round and the slop↔personal-style boundary (2026-12-25)

**Context**: spec Session 2026-12-25 Q6 — a same-day bilingual audit of **139 content files**, with snapshots taken before editing (untracked English files had no git baseline).

- **KEEP = signature voice**: reconstruction "让我们" guidance prompts (zh, 4 spots), 仁言曰 teacher's voice, colloquial plain prose, self-question/answer dialogue.
- **REMOVE = AI slop**:
  - Journey/puzzle aphorisms — e.g. the `common-sense/08` 仁言曰 was rewritten bilingually to "系统是拿来用的，不是拿来一次做对的": the aphorism slot keeps its actionable claim and drops the mystifying rhetoric and symmetric elevation.
  - Template leakage — `math/14` "前八篇" 11 instances (receipt shared with Decision 27).
  - AI-frequency vocabulary — `society/frontier` "crucial"→"central"; zh "至关重要" is idiomatic usage and stays.
  - Pure title-slug orphan pages — 18 pure-H1 stubs under `src/en/natural-world` and `src/en/self-life` deleted (zero references; completes the quickstart orphan-directory goal).
- **SC-019 explicitly carries this boundary** in its editorial voice review: signature voice kept, slop patterns removed, aphorism positions keep the actionable claim.
- **Ops receipt (canonical-rebuild pipeline discipline)**: external `mdbook serve`-type watchers rewrite `book/` with a wrong site-url (404 base + canonical `.md` signature — measured twice the same day). After any content edit the canonical pipeline is mandatory — `mdbook build` → `python3 scripts/fix_book_urls.py` → `python3 scripts/validate_book.py` — and watchers must be stopped during editing. Recorded as learning; lands in quickstart with the downstream sync.
- **Spec authority**: spec Session 2026-12-25 Q6; SC-019.

## Decision 30: Contributor-toolchain DX review — DX POLISH (2026-12-25)

**Context**: spec Session 2026-12-25 Q7 (`/plan-devex-review`, 2026-12-25).

- **Product qualifier**: the product under review is the contributor toolchain (the book + validator + spec + process as a whole, not just the static book). **Primary persona**: AI agent author (human supervisor as final reviewer).
- **TTHW target = Competitive**: a new contributor reaches a passing `build` + `validate` in ≤3 retries (Champion ceiling ≤1). The recorded upgrade trigger: after the SC-030 pilot, before the 118/9 migration.
- **Magic moment = break-it-on-purpose worked example** (quickstart §4.5): deliberately break a book and fix it, showing how the validator catches each error.
- **Mode = DX POLISH** (fix friction, do not expand scope). Score 5/10 → 7/10 after remediation. Two CAP6 capability gaps recorded: `content-checks:fix` and `unexpected:trace`.
- **Six-task remediation queue**: T1 (P1) validator error contract upgrade — the ~15 hottest checks gain line numbers + fix hints, a single-line verdict `OK — 0 errors, N warnings (advisory)`, a flags help string, aligned error prefixes; T2 (P1) quickstart §4.5 worked example; T3 (P2) docs freshness guard (`synced-to-spec:` stamps; pain receipts: stale AGENTS.md, all six decisions missing from research docs, entry takes two hops to reach the real docs); T4 (P2) downstream unified sync (AGENTS.md regenerated per the canonical vocabulary, spec priority sentences, §10 invariants made real, flags documentation, §8 SC-030 protocol, R1 naming note, v2.7 changelog); T5 (P3) crash-safety wrapper + `--verbose` (exit 2); T6 (P3) toolchain upgrade runbook.
- **Implementation order (D11)**: downstream sync → commit → T1–T3 patches → `/plan-eng-review` re-review (T1–T4 landed as its precondition) → SC-030 pilot → 118/9 migration and rename. The outside-voice external review was unavailable 5× (host model policy) and is recorded.
- **Spec authority**: spec Session 2026-12-25 Q7; AGENTS.md chain per FR-037(d).

## Decision 31: Writing-style clarify round — pyramid×reconstruction, Feynman plain voice, style canon, persona/VSI, AI-proof intake (2026-12-25)

**Context**: spec Session 2026-12-25 — "写作风格 clarify" (7 Q&As). All clauses below are already written into the spec; this records them downstream.

- **Pyramid × reconstruction unified chapter model (v2)**: not a compromise layering — the two structures are naturally isomorphic at four points: ① the opening four steps (concrete scene → counter-intuitive complication → the question the scene forces → apex preview) ARE the pyramid's situation-complication-question-resolution opening; ② "conclusion first" lands as an **apex preview** — the 你会学到什么 section promises capabilities ("读完你能自己重新推导出 X") without leaking the derivation; ③ pyramid's vertical Q&A and `停下来想一想` are the same mechanism (reader attempts the answer inside the question-answer gap before receiving it); ④ the reveal's 你刚才发现了什么 naming is upward convergence, the formula anchor line is downward reconnection to the scene. FR-021 clauses: sections take two sanctioned shapes — argument sections (历史脉络 / 核心概念 subsections / 仁言曰 / 小结) open with a topic sentence and grouped, non-overlapping support; reconstruction sections (开篇 / 常见误区 / 实例 / 实践应用) open by naming the question and land the claim at the reveal point — **zero rewrite** (chapter-audit receipt: ~83% of content sections already topic-sentence-first; math-chapter H3s at 33–50% are the main ledger item); headings must state claims, never bare category words ("背景"-type banned); verification = conservative machine subset (operational apex preview present, heading-claim pattern, suspicious-first-sentence reports) + editorial semantic review. Pedagogy receipts: Minto's three rules and the delay rule (not answering before the question is posed / not posing before it can be answered — delayed reveal does not violate pyramid); pyramid recursion to section/paragraph level; funnel-paragraph license (claim at sentence end when it needs setup); mixed-chapter precedent (concept-first then story); productive-failure meta-analysis (problem-first before instruction, g≈0.36) — so structural discipline is mandated, not a blanket "conclusions always first" ordering decree.
- **说人话 + Feynman restatement (FR-024)**: everyday plain language first; a technical term is introduced only when the term itself is the lesson, and every kept term is immediately followed by a Feynman-style restatement — one or two jargon-free sentences as if telling a friend, plus an everyday example. The 你刚才发现了什么 naming line doubles as that restatement slot (existing example: "利息不是'额外收费'，而是时间的价格"). Jargon density is itself an editorial-review item: untaught jargon never appears; deletable jargon gets deleted.
- **Style canon home = A+B (FR-037)**: the spec is the sole authority — the style-canon general rules consolidate into FR-037 (pointing at FR-016/FR-024/SC-019 and the three reference models without duplicating clauses); AND `docs/style-guide.md` exists as the derived contributor-facing single style handbook consolidating the six style sources (《烧掉数学书》 reconstruction kernel; 《穷查理宝典》 dialogue tone; blog 仁言曰/five-part pattern; Feynman restatement; slop red line; 说人话 jargon budget) with do/don't examples taken from the slop-removal receipts. Derived relation is one-way: style-guide derives from the spec, carries a `synced-to-spec:` stamp per the T3 freshness guard, regenerates with each downstream sync; spec changes always land first; handbook-vs-spec conflicts are bugs and the spec wins. Creation runs in the T4 sync queue.
- **AGENTS.md constitution chain (FR-037(d))**: AGENTS.md is the first document a contributor (especially an AI agent author) sees; on regeneration it MUST explicitly reference `.specify/memory/constitution.md`'s eight writing principles (especially VIII Reconstruction Pedagogy, III Plain Language, VI Reader Enjoyment) and present the reading chain: AGENTS.md (entry) → constitution (writing principles) → spec (sole authority, incl. FR-037) → `docs/style-guide.md` (derived handbook) → `contracts/authoring-contract.md` (operational detail). Receipts: current AGENTS.md has no constitution reference, zero kernel terms (8 groups, 0 hits), last updated 2026-12-20 — the entry-doc lag the devex review confirmed; fixed in one T4 pass.
- **Persona/VSI validation**: one-time multi-perspective red-team review + a spec positioning statement, across **five lenses** — four expert personas (Musk = engineering first-principles decomposition; Munger = mental-model latticework; Buffett = probability and decisions; Einstein = from-zero physics derivation) PLUS the **初三 student** (the actual target reader, the primary comprehension lens) — each honestly reading 3–4 chapters, producing strengths / gaps / not-doing, with the report stored under `docs/specs` and the positioning statement written into the spec. No permanent, unmeasurable, non-reproducible persona gate. Two add-ons: ① **every content item has acceptance** — the acceptance chain covers all 108 chapters + support pages with zero exemptions: (i) machine checks (validator: template elements, pyramid conservative subset, readability metrics, links, bilingual parity), (ii) editorial review (voice / slop red line / pyramid semantics / jargon density), (iii) grade-9 comprehension bar (Feynman restatement present + editorial judgment "a 初三 student could follow this"), (iv) SC-030 pilot numeric sampling with real 初三 readers; ② the grade-9 bar is written into FR-024's Feynman-restatement criteria. The review task is queued (VSI receipts + chapter-audit material prepared).
- **AI-proof and book intake — zero new constructs, all through existing mechanisms**: three channels for AI-proof material: ① in-text modern examples — 2–4 anchor slots in math proof chapters and philosophy logic/epistemology chapters, labeled by evidence grade + frontmatter `sources` (receipts: AlphaProof's trust mechanism = Lean-kernel stepwise independent verification, the same action as a student re-deriving a theorem step by step — a natural fit for the 你刚才发现了什么 slot; Tao's "title vs insider detail" distinction [Klowden & Tao 2026] is a modern footnote to FR-036's honesty clause; the IMO 2024 silver → 2025 official gold → 2026 perfect arc is a live example of generation-vs-verification separation); ② frontier-page updates — math/philosophy frontiers are the designated home for "latest progress" (AlphaProof/AlphaGeometry 2, FunSearch, GNoME, Lean ecosystem, 2026 critique literature, sources complete); ③ a research.md material note — the AI-proof receipts below. The book mechanism does not move: frontmatter `sources` (currently 60/67 files) + 《书名》 woven into prose (currently 139 instances); concentrated further reading goes to the planned `world_logic.md` reading-paths/further-reading section; NO per-chapter book lists — the standing decisions hold (book lists stay out of reader pages; reading 390+ titles must never be implied to equal a built and tested worldview). Anchor-chapter examples and frontier updates are queued (T4 batch or a small independent task; tasks T235/T236).
- **Spec authority**: spec Session 2026-12-25 写作风格 clarify (7 Q&As); FR-016/FR-021/FR-024/FR-037; SC-019; constitution VIII/III/VI.

## Decision 32: Derivation-chain connectivity clarify — CoT zero-skip (2026-12-25)

**Context**: spec Session 2026-12-25 — "推导链连通性 clarify（CoT 零跳步）" (3 Q&As). Symptom: finishing a calculus worked example still leaves the reader unable to compute a slope-change themselves — the example jumps from numbers straight to symbolic form and the reader never walks the chain with real numbers.

- **Zero-skip trio (written into FR-016)**: ① **numeric-first** — every display formula is preceded by at least one fully numeric worked chain: real numbers, every arithmetic step written out, calculator-checkable (a difference quotient computed from two real points, then a shrinking Δx = 0.1/0.01/0.001 convergence sequence; a Riemann sum from real rectangle widths and heights); the symbolic form appears only after the numeric chain completes. ② **Named steps** — every algebraic move is named (substitute / simplify / cancel / take limit), no silent jumps, new symbols defined where introduced. ③ **Chain self-check** — the chapter self-test must include "re-walk this chain starting from the numbers", with prompts hung on the named steps. Links to existing pieces: the numeric example is the floor of a worked example; fading = numbers gradually fading into symbols; the anchor line = the return to the numeric scene.
- **Pedagogy receipts (as cited in the spec)**: worked-example effect (Sweller & Cooper 1985); self-explanation effect (Chi et al. 1989: strong students 15.3 self-explanations per example vs weak 2.8, r=.81 — readers do not spontaneously self-explain step by step, so the text must build the chain); fading (Renkl/Atkinson 2002/2003/2004: fading alone → near transfer only, fading + step-principle prompts → far transfer — the basis for the chain-self-check clause); step labels (Rittle-Johnson & Star 2007, step-label d≈0.53); CPA meta-analysis (Ebner et al. 2025, Tau-BC≈1.0; K-8 evidence, high-school calculus by principled analogy); Rule of Four (Hughes-Hallett reform calculus: numeric/graphic/symbolic/verbal together); honest null results (Bisson 2019, Fiske 1994: no clean RCT for strict numeric-first ordering — position = converging evidence); expertise-reversal warning (Kalyuga 2003: review/extension chapters may drop to the fading form, never below the numeric-first floor).
- **Tiered scope**: math chapters — every display formula; non-math chapters — only core formulas (the 1–2 carrying the chapter's key argument); decorative formulas get no fabricated example.
- **Chapter audit receipts (same-day, on file)**: `math/12` derivative 0/3 and `math/13` integral 0/4 display formulas have numeric-first chains (combined 0%) — the pathology center; breaks concentrate in "take limit" and "algebraic manipulation" moves (12:78→86 narrative "3秒→3.01秒" with no arithmetic; 12:80,88→90 no Δx convergence sequence before the limit; 12:114 silently expands ½g(t+h)²; 12:116 merges "divide by h" and "take limit" into one step; 12:143,149 pure-symbol self-tests; 13:76→86 "cut 4 / 100 segments" never actually summed; 13:88→90 no narrowing sequence; 13:112→114 FTC with zero numeric verification; 13:130→132 the antiderivative appears from nowhere with the verifiable arithmetic 24+8=32 omitted; 13:165,171 pure-symbol self-tests). `math/01` partial (frequency numbers good, convergence sequence missing, the "二项分布告诉我们17%" example unverifiable); **`math/03` exponential chapter fully compliant = the in-repo exemplar** (number table, 1.01³⁶⁵≈37.8, self-test actually computing 1000×1.1¹⁰≈2594); `nature/01` partial (inflow/outflow rates have numbers, stock accumulation never computed at t=0/10/20 minutes).
- **Two linked defects on the same ledger**: ① stale chapter-number pointers — `math/13:50,110,152` and `math/14:110-111,201` still reference the old "07/08 chapters" after the 14-chapter renumber (the reconstruction navigation itself is broken; pure lint fix); ② three-layer faded-completion gap — the spec's section-reconstruction Q&A mandates worked example + faded completion problem, but constitution VIII and contract §8.3 never operationalized it and the book has ZERO implementations: during the zero-skip retrofit the contract gets the rule first, then chapters implement.
- **One-time retrofit plan (tasks.md Phase 29, bilingual, priority by audit receipt)**: ① `math/12`/`math/13` rewrite worked examples into full numeric chains (difference quotient from two real points + Δx 0.1/0.01/0.001 convergence; rectangle sums actually computed + narrowing sequence + FTC numeric cross-check — verify 32 against a rectangle sum; name the algebra moves: expand ½g(t+h)² in full, split "divide by h" from "take limit"; self-tests gain "re-walk from the numbers"); ② `math/01` add frequency convergence (n=10→0.7, n=100, n=1000) + a verifiable example; ③ `nature/01` add the t=0/10/20 stock mini-table; ④ all other chapters per the machine report; `math/03` is the exemplar and stays untouched. Same batch: the chapter-pointer lint fix (13:50,110,152; 14:110-111,201) and the contract §8.3 operationalization + first implementations in 12/13. Verification per FR-016: machine heuristics (lim/Σ/derivative/integral-class display formulas preceded by a numeric chain; derivation-type self-test answers contain numbers) + editorial semantic review. Executed in the same edit wave as the Phase 22 content passes (one edit per file).
- **Spec authority**: spec Session 2026-12-25 推导链连通性 clarify (3 Q&As); FR-016 zero-skipped-step clause; constitution VIII; `contracts/authoring-contract.md` §8.3.

## Research notes — 2026-12-25 sync

### AI-proof receipts (sourced; spec Session 2026-12-25 写作风格 clarify Q5 — "最新 AI 证明研究与阅读清单书目以什么机制进书")

Material for the three intake channels recorded in Decision 31 (in-text anchor examples → math proof + philosophy logic/epistemology chapters; frontier updates → math/philosophy `frontier.md`; this note → `research.md`). Citations as carried by the spec:

- **AlphaProof** (Nature, Nov 2025) — trust mechanism = Lean kernel verifying each step independently; the same action as a student re-deriving a theorem step by step; a natural fit for the 你刚才发现了什么 slot.
- **AlphaGeometry** (Nature 625, 2024; and AlphaGeometry 2).
- **IMO trajectory**: 2024 silver → 2025 official gold → 2026 perfect score — a live example of generation vs verification separation.
- **FunSearch** (Nature 2024).
- **GNoME** (Nature 623/624, 2023).
- **Lean/mathlib ecosystem scale**: ~300k theorems.
- **2026 critiques**: Klowden & Tao (arXiv 2603.26524) — the "title vs insider detail" distinction, a modern footnote to FR-036's honesty clause; Bastounis et al. (arXiv 2610.08144).

### VSI comparison note (persona/VSI clarify; spec Session 2026-12-25 写作风格 clarify Q6 + spec L100)

- **Positioning vs Oxford Very Short Introductions (VSI)**: same audience gap as VSI, opposite method (reconstruction vs expert survey), stronger structural discipline (VSI carries no pedagogy and no exercises). The honest gaps: single-topic expert depth, and no real-reader validation yet — pending SC-030.
- **Method lessons taken from VSI** (spec L100): short, problem-driven pieces; define the field and its ways of knowing first, then historicize and present the live debates; give further reading; chapters form reading paths through discipline lenses + cross-links rather than encyclopedic coverage or a fixed booklist.

---

## Editorial acceptance sweep — T234 (2026-12-26, Phase 22 + 29 wave)

**Scope**: every content item — 108 chapters (six paths × two languages) + the seven existing support pages per language (14 pages). The two kernel-layer support pages (`world_logic.md`, `independent_capability.md`) do not exist yet (Phase 25, T241–T244) and are out of this sweep.

**Four layers** (spec Session 2026-12-25 writing-style clarify — "every content item has acceptance"):

1. **M — machine checks**: `python3 scripts/validate_book.py` on 2026-12-26 → `OK — 0 errors, 214 warnings (advisory)`; pyramid advisory subset 0 (apex-preview / heading-claim / first-sentence — all 108 chapters); zero-skip advisory 0 (T262 heuristic, all math chapters); template elements, links, frontmatter schema/parity, bilingual parity pass.
2. **E — editorial voice/slop/pyramid(+zero-skip) semantics**: Phase 22 editorial pass (T230–T233) + Phase 29 zero-skip retrofit (T259–T263) applied this wave; the verdict below is this sweep's own editorial review (self-review, not an independent editor).
3. **G — 初三 comprehension bar**: every chapter carries the Feynman plain-language restatement slot (`你刚才发现了什么` / "What did you just discover?") plus everyday examples; editorial judgement: a 初三 reader can follow.
4. **P — SC-030 pilot sampling**: `pending` for every item — real 初三 readers, pre-registered numeric gate (Phase 27, T252–T254).

**Recorded advisory backlog (not failures of this sweep)**: 108 measured reading time over the 5.0-minute ceiling (SC-008 one-time re-baseline decision pending, T264) · 105 model-tag linkage warnings (T239 teach-or-untag pass, Phase 24; T227 has not yet run clean) · 1 R1 zh label near-collision 生活/人生 (T237, Phase 24) · 0 voice warnings (the two comparative `just` occurrences in en/math/03 and en/math/14 were reworded; the voice guard stays active).

**Method note**: cohorts whose worker sessions errored after their edits had landed (zh life/common-sense/nature; en philosophy/society) were verified directly by the main agent (validator + spot editorial review) and their verdicts are recorded here. `en/math/12` was found already FR-016-compliant (verified, zero edits).

### Chapters — Chinese (54)

| File | M | E | G | P | Notes |
|---|---|---|---|---|---|
| `zh/math/01-probability-intuition.md` | pass | pass | pass (Feynman restatement present) | pending | T260 frequency convergence + calculator-checkable example; factual fix: deviation statistic corrected (≥5: >1/3; ≥10: ≈1/18) |
| `zh/math/02-statistics-judgment.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `zh/math/03-exponential-growth.md` | pass | pass | pass (Feynman restatement present) | pending | — |
| `zh/math/04-logarithms.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `zh/math/05-similar-triangles.md` | pass | pass | pass (Feynman restatement present) | pending | — |
| `zh/math/06-pythagorean-theorem.md` | pass | pass | pass (Feynman restatement present) | pending | — |
| `zh/math/07-circles.md` | pass | pass | pass (Feynman restatement present) | pending | — |
| `zh/math/08-rotation-projection.md` | pass | pass | pass (Feynman restatement present) | pending | — |
| `zh/math/09-logic-argumentation.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `zh/math/10-quadratic-families.md` | pass | pass | pass (Feynman restatement present) | pending | — |
| `zh/math/11-functions-modeling.md` | pass | pass | pass (Feynman restatement present) | pending | — |
| `zh/math/12-calculus-rates.md` | pass | pass | pass (Feynman restatement present) | pending | T259 zero-skip numeric chains (h=0.1/0.01/0.001; free-fall table; named moves; re-walk self-check) |
| `zh/math/13-calculus-accumulation.md` | pass | pass | pass (Feynman restatement present) | pending | T259 zero-skip (rectangle sums + FTC numeric cross-check 24+8=32) + T263 pointers (07/08→12/13章) |
| `zh/math/14-comprehensive-self-check.md` | pass | pass | pass (Feynman restatement present) | pending | T263 mermaid chain rewritten to current 01–13 order; pointer 06→11章 fixed; model-tag advisory (T239) |
| `zh/philosophy/01-thinking-frameworks.md` | pass | pass | pass (Feynman restatement present) | pending | — |
| `zh/philosophy/02-seek-truth-from-facts.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `zh/philosophy/03-cognitive-biases.md` | pass | pass | pass (Feynman restatement present) | pending | — |
| `zh/philosophy/04-mindware.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `zh/philosophy/05-stoicism-control.md` | pass | pass | pass (Feynman restatement present) | pending | T233 single OS metaphor kept + boundary note (SC-029); model-tag advisory (T239) |
| `zh/philosophy/06-multi-perspective-thinking.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `zh/philosophy/07-scientific-method-evidence.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `zh/philosophy/08-comprehensive-review.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `zh/society/01-money-from-where.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `zh/society/02-debt-and-promises.md` | pass | pass | pass (Feynman restatement present) | pending | T261 numeric-first interest chain + formula + anchor; model-tag advisory (T239) |
| `zh/society/03-financial-cycles.md` | pass | pass | pass (Feynman restatement present) | pending | T261 numeric-first leverage chain + formula + anchor; model-tag advisory (T239) |
| `zh/society/04-double-entry-bookkeeping.md` | pass | pass | pass (Feynman restatement present) | pending | T261 numeric-first accounting identity + anchor; weekly arithmetic fixed |
| `zh/society/05-information-diffusion-history.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `zh/society/06-information-literacy.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `zh/society/07-institutions-and-cooperation.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `zh/society/08-comprehensive-review.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `zh/life/01-abz-planning.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `zh/life/02-iceberg-model.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `zh/life/03-cognitive-breakthrough.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `zh/life/04-after-action-review.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `zh/life/05-leadership.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `zh/life/06-knowledge-types-and-gaps.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `zh/life/07-happiness-relationships-meaning.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `zh/life/08-comprehensive-review.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `zh/common-sense/01-balanced-life.md` | pass | pass | pass (Feynman restatement present) | pending | — |
| `zh/common-sense/02-second-brain.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `zh/common-sense/03-writing-to-think.md` | pass | pass | pass (Feynman restatement present) | pending | — |
| `zh/common-sense/04-collaboration.md` | pass | pass | pass (Feynman restatement present) | pending | — |
| `zh/common-sense/05-authenticity.md` | pass | pass | pass (Feynman restatement present) | pending | — |
| `zh/common-sense/06-tools-and-attention.md` | pass | pass | pass (Feynman restatement present) | pending | — |
| `zh/common-sense/07-life-systems.md` | pass | pass | pass (Feynman restatement present) | pending | T261 numeric-first 1% compounding chain (day/week/month/year) |
| `zh/common-sense/08-comprehensive-review.md` | pass | pass | pass (Feynman restatement present) | pending | T233 OS metaphor removed (kept only in philosophy/05) |
| `zh/nature/01-systems-beauty.md` | pass | pass | pass (Feynman restatement present) | pending | T261 t=0/10/20-min stock table + numeric-first chain + anchor; model-tag advisory (T239) |
| `zh/nature/02-complexity.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `zh/nature/03-ant-mill.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `zh/nature/04-network-science.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `zh/nature/05-map-is-not-territory.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `zh/nature/06-domino-effect-physics.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `zh/nature/07-epidemics-evolution-biology.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `zh/nature/08-comprehensive-review.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |

### Chapters — English (54)

| File | M | E | G | P | Notes |
|---|---|---|---|---|---|
| `en/math/01-probability-intuition.md` | pass | pass | pass (Feynman restatement present) | pending | T260 frequency convergence + calculator-checkable example; factual fix: deviation statistic corrected (≥5: >1/3; ≥10: ≈1/18) |
| `en/math/02-statistics-judgment.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `en/math/03-exponential-growth.md` | pass | pass | pass (Feynman restatement present) | pending | — |
| `en/math/04-logarithms.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `en/math/05-similar-triangles.md` | pass | pass | pass (Feynman restatement present) | pending | — |
| `en/math/06-pythagorean-theorem.md` | pass | pass | pass (Feynman restatement present) | pending | — |
| `en/math/07-circles.md` | pass | pass | pass (Feynman restatement present) | pending | — |
| `en/math/08-rotation-projection.md` | pass | pass | pass (Feynman restatement present) | pending | — |
| `en/math/09-logic-argumentation.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `en/math/10-quadratic-families.md` | pass | pass | pass (Feynman restatement present) | pending | — |
| `en/math/11-functions-modeling.md` | pass | pass | pass (Feynman restatement present) | pending | — |
| `en/math/12-calculus-rates.md` | pass | pass | pass (Feynman restatement present) | pending | T259 zero-skip verified (already FR-016-compliant; arithmetic python3-checked) |
| `en/math/13-calculus-accumulation.md` | pass | pass | pass (Feynman restatement present) | pending | T259 zero-skip (rectangle sums + FTC 24+8=32) + zh leak fixed; T263 checked |
| `en/math/14-comprehensive-self-check.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `en/philosophy/01-thinking-frameworks.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `en/philosophy/02-seek-truth-from-facts.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `en/philosophy/03-cognitive-biases.md` | pass | pass | pass (Feynman restatement present) | pending | — |
| `en/philosophy/04-mindware.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `en/philosophy/05-stoicism-control.md` | pass | pass | pass (Feynman restatement present) | pending | T233 single OS metaphor kept + boundary note (SC-029); model-tag advisory (T239) |
| `en/philosophy/06-multi-perspective-thinking.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `en/philosophy/07-scientific-method-evidence.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `en/philosophy/08-comprehensive-review.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `en/society/01-money-from-where.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `en/society/02-debt-and-promises.md` | pass | pass | pass (Feynman restatement present) | pending | T261 numeric-first interest chain + formula + anchor; model-tag advisory (T239) |
| `en/society/03-financial-cycles.md` | pass | pass | pass (Feynman restatement present) | pending | T261 numeric-first leverage chain + formula + anchor; model-tag advisory (T239) |
| `en/society/04-double-entry-bookkeeping.md` | pass | pass | pass (Feynman restatement present) | pending | T261 numeric-first accounting identity + anchor; weekly arithmetic fixed |
| `en/society/05-information-diffusion-history.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `en/society/06-information-literacy.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `en/society/07-institutions-and-cooperation.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `en/society/08-comprehensive-review.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `en/life/01-abz-planning.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `en/life/02-iceberg-model.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `en/life/03-cognitive-breakthrough.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `en/life/04-after-action-review.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `en/life/05-leadership.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `en/life/06-knowledge-types-and-gaps.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `en/life/07-happiness-relationships-meaning.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `en/life/08-comprehensive-review.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `en/common-sense/01-balanced-life.md` | pass | pass | pass (Feynman restatement present) | pending | — |
| `en/common-sense/02-second-brain.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `en/common-sense/03-writing-to-think.md` | pass | pass | pass (Feynman restatement present) | pending | — |
| `en/common-sense/04-collaboration.md` | pass | pass | pass (Feynman restatement present) | pending | — |
| `en/common-sense/05-authenticity.md` | pass | pass | pass (Feynman restatement present) | pending | — |
| `en/common-sense/06-tools-and-attention.md` | pass | pass | pass (Feynman restatement present) | pending | — |
| `en/common-sense/07-life-systems.md` | pass | pass | pass (Feynman restatement present) | pending | T261 numeric-first 1% compounding chain (day/week/month/year) |
| `en/common-sense/08-comprehensive-review.md` | pass | pass | pass (Feynman restatement present) | pending | T233 OS metaphor removed (kept only in philosophy/05) |
| `en/nature/01-systems-beauty.md` | pass | pass | pass (Feynman restatement present) | pending | T261 t=0/10/20-min stock table + numeric-first chain + anchor; model-tag advisory (T239) |
| `en/nature/02-complexity.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `en/nature/03-ant-mill.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `en/nature/04-network-science.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `en/nature/05-map-is-not-territory.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `en/nature/06-domino-effect-physics.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `en/nature/07-epidemics-evolution-biology.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |
| `en/nature/08-comprehensive-review.md` | pass | pass | pass (Feynman restatement present) | pending | model-tag advisory (T239) |

### Support pages (7 per language, 14 total)

| Page | M | E | G | P | Notes |
|---|---|---|---|---|---|
| `zh/introduction.md` | pass | pass | pass (Feynman restatement present) | pending | T232 rewrite: six paths, four entry modes (内核先行/地图先行/问题先行/线性), four-layer progress, nine support pages; world_logic/independent_capability named without links (T246 adds entries) |
| `zh/learning_path.md` | pass | pass | pass (Feynman restatement present) | pending | T232 rewrite: four entry modes, four-layer progress, nine support pages; chapter tables/mermaid/checklists kept |
| `zh/mental_models.md` | pass | pass | pass (Feynman restatement present) | pending | baseline text; 7↔5 ownership map pending T245 |
| `zh/values.md` | pass | pass | pass (Feynman restatement present) | pending | baseline text |
| `zh/about-hello.md` | pass | pass | pass (Feynman restatement present) | pending | four-level progression explicit pending T268 (zh has 1 mention, en 0) |
| `zh/faq.md` | pass | pass | pass (Feynman restatement present) | pending | baseline text |
| `zh/glossary.md` | pass | pass | pass (Feynman restatement present) | pending | baseline text |
| `en/introduction.md` | pass | pass | pass (Feynman restatement present) | pending | T232 rewrite: six paths, four entry modes (内核先行/地图先行/问题先行/线性), four-layer progress, nine support pages; world_logic/independent_capability named without links (T246 adds entries) |
| `en/learning_path.md` | pass | pass | pass (Feynman restatement present) | pending | T232 rewrite: four entry modes, four-layer progress, nine support pages; chapter tables/mermaid/checklists kept |
| `en/mental_models.md` | pass | pass | pass (Feynman restatement present) | pending | baseline text; 7↔5 ownership map pending T245 |
| `en/values.md` | pass | pass | pass (Feynman restatement present) | pending | baseline text |
| `en/about-hello.md` | pass | pass | pass (Feynman restatement present) | pending | four-level progression explicit pending T268 (zh has 1 mention, en 0) |
| `en/faq.md` | pass | pass | pass (Feynman restatement present) | pending | baseline text |
| `en/glossary.md` | pass | pass | pass (Feynman restatement present) | pending | baseline text |

**Counts**: 108 chapter rows (54 zh + 54 en) + 14 support-page rows; all M/E/G `pass`, all P `pending`.

---

## Review sync — 2026-12-26 (Phase 23–24 wave; T235–T240)

**Context**: `/speckit-implement` wave after Phase 22 + 29. D11 step 4c content passes: US2 evidence anchors + frontier updates (Phase 23) and US3 models & navigation hygiene (Phase 24). No spec edit was required — the spec remains sole authority; this records the downstream sync receipts (FR-037(d)).

- **R1 label fix confirmed at sync (T237)**: confirmed pre-pilot display pair is **实践·Practice** — zh `中文 · 实践路径`, en `English · Practice Path`. `PART_LABELS` + near-collision guard message updated. Label surfaces synced: SUMMARY Part titles + frontier link labels, README six-path sentence + path links, zh/en introduction path table rows, learning_path section headings, common-sense frontier titles, common-sense chapter self-references (01/05/08) and the path-end review title (`实践综合复习` / `Practice Comprehensive Review`), mental_models + values cross-path lists, about-hello path lists. Path ID `common-sense` unchanged. Fixture tests updated (near-collision warning is now a regression guard for the old pair).
- **common-sense/04 retitle (T238)**: `小组协作：让分工可追踪` / `Group Collaboration: Making Work Trackable` (student-group body). Updated: SUMMARY, learning_path table + checklist, incoming link texts (03, 05, 08, values, society/04, society/07), and both `common-sense/graph.json` `updated` dates set to 2026-12-26 (node labels carried no old-title references — verified).
- **AI-proof anchor examples (T235)**: 4 bilingual anchors with evidence labels + frontmatter sources — `math/09` (AlphaProof: Lean-kernel stepwise verification ≅ student re-derivation; formal validity ≠ faithful translation), `math/06` (IMO 2024 silver → 2025 official gold → 2026 perfect: generation vs verification separation), `philosophy/07` (machine-checkable stepwise verification; Klowden & Tao 2026 title-vs-insider-detail; Bastounis et al. 2026), `philosophy/02` (testable claims need operational definitions: written formal statement + Lean/mathlib ~300k machine-checked theorems). No new pages/sections.
- **Frontier updates (T236)**: `src/{zh,en}/math/frontier.md` (question 1) and `src/{zh,en}/philosophy/frontier.md` (question 2) updated with AlphaProof (Nature, Nov 2025), AlphaGeometry (Nature 625, 2024), FunSearch (Nature 2024), GNoME (Nature 623/624, 2023), Lean/mathlib scale (~300k theorems), Klowden & Tao (arXiv 2603.26524), Bastounis et al. (arXiv 2610.08144) — each with sources; `as_of` 2026-12-26; 3 questions per page; source counts 10/10 (math) and 6/6 (philosophy) parity kept.
- **Model-tag teach-or-untag (T239)**: all 105 `model tag … has no anchor` advisories resolved by TEACH across all six paths (zh + en; no untags — every chapter genuinely applies its tagged model; `models` parity kept). Anchor forms follow the validator heuristic (zh canonical name e.g. 地图不是疆域/第一性原理/逆向思考/概率思维/复利与累积; en literal spaced phrase e.g. "map is not territory", "first principles", "probabilistic thinking", "compounding", "inversion"). Result: 0 model-tag warnings.
- **Concept-edge rework (T240)**: `math/09` prerequisite corrected to `08-rotation-projection.md` (learning_path table, zh/en frontmatter, 前置要求/Prior chapter, self-check item 5 now refers to the rotation-and-projection chapter); `nature` graph inverted edge `positive-feedback-trap → feedback-loops` changed prerequisite → related (03 cannot be a prerequisite of 01). Verified by script: learning_path tables, chapter prerequisites frontmatter, and graph prerequisite edges agree for all 108 chapters (six paths, both languages).
- **Verification (2026-12-26)**: `mdbook build` → `fix_book_urls.py` (137 HTML) → `validate_book.py` = `OK — 0 errors, 108 warnings (advisory)` — all remaining warnings are the 108 measured-reading-time advisories (SC-008 one-time re-baseline, T264); `python3 -m unittest discover -s tests` 70 OK (3 fixtures updated for the fixed state: full-book near-collision assertion now asserts absence; R1 near-collision test injects a 生活路径 regression; stale-frontier fixture uses a regex for `as_of`); `node --test tests/test_language_nav.mjs` 12/12; `git diff --check` clean; freshness stamps unchanged (spec Updated: 2026-12-25).

**Supersedes advisory-backlog lines in the T234 sweep above**: the 105 model-tag and 1 near-collision advisories recorded there are resolved by this wave; the 108 reading-time advisories remain tracked by T264.

---

## Review sync — 2026-12-26 (Phase 25 kernel layer; T241–T248)

**Context**: `/speckit-implement` wave after Phases 22–24. D11 step 5: the 5+1 kernel becomes reader-facing. No spec edit was required (`spec.md` `Updated: 2026-12-25`; freshness stamps remain 2026-12-25); this records downstream sync receipts for FR-032–FR-036 / SC-027–SC-029.

- **New support pages (T241–T244)**: `src/{zh,en}/world_logic.md` (H1 `世界的运行逻辑：多镜片世界观地图` / `The Operating Logic of the World: A Multi-Lens Reading Map`) and `src/{zh,en}/independent_capability.md` (H1 `独立能力：实践、反馈、验证与品味` / `Independent Capability: Practice, Feedback, Verification, and Taste`), both starting at line 1 with H1 (no frontmatter, matching sibling support pages). Required H2 skeleton exact: `world_logic` 7 H2s (`如何使用这张地图` … `局限、争论与你的位置`); `independent_capability` 7 H2s (`独立能力地图` … `边界与安全`).
- **Minimal kernel & checklist (FR-032(f)(g)(i)–(l), Decision 24)**: under `world_logic` H2 #1, three H3s in order — kernel (`最小内核：五个不变量与一个成长循环`), checklist (`一页纸内核检查表`), derivation (`从内核重新发明细节`). Kernel = five invariants (constraints/flows; causality/feedback; variation/selection; agency/strategic interaction; information/models/meaning; each with core question, everyday example, misconception/limit, falsification condition) + one 7-step verification loop, preconditions/substitute protocols for irreversible/high-stakes domains, is-ought boundary, microkernel framing with a compactness-only boundary note (FR-032(i): invariants+loop as only resident mechanisms, six paths as user-space services, reader as human-in-the-loop; terminology-correct physics note at most once: Standard Model = three of four fundamental interactions, electroweak unification 1979, grand unification unproven on proton decay, Anderson 1972 emergent-level indices). **One-Page Kernel Checklist = 33 checkbox items in each language** (20 invariant prompts [5 groups × 4: core question, evidence/counterexample, limit/failure mode, action/re-test] + 7 loop steps + 6 linked misjudgments; target 27–35, hard cap 35); every checkbox row carries a local link to a path/concept anchor or `mental_models.md` / `independent_capability.md` / `values.md` / `glossary.md`; 80-year horizon only as usage wording; checklist uses seven standalone bold group labels.
- **World-logic content (FR-032(b)–(e)(h))**: five layers; eight cross-layer mechanisms (feedback/systems; energy/constraints; evolution/selection; incentives/trade-offs; information/uncertainty; networks/scale; emergence/complexity; learning/verification) each with evidence status, scope/limits, failure mode, rival/contested reading, and kernel mapping; six path lenses by current display names (links by path anchor/frontier, no chapter-number file links; validator forbids numbered chapter links in this page); three-stage reading overlay (认知底座 / 世界图景 / 自我与实践; six unchanged display names only — research-only lens labels not published); two five-beat history-of-ideas threads with selection criteria, omissions, and non-Western threads (Ibn al-Haytham optics + Nyāya pramāṇas; Ostrom commons + waqf/lineage/water governance); optional further reading; limits/disagreements/reader-position; coverage gaps logged; explicit "not a grand unified theory, not a book summary".
- **Independent-capability content (FR-033)**: four-level progression explicit in both new pages (`了解世界 → 认知世界 → 理解世界 → 独立判断与行动` / `Know the world → Make sense of the world → Understand the world → Independent judgment and action`); 8 observable outcomes mapped to self-checks/sections; the same 7-step practice-feedback loop with external feedback + offline fallbacks, internal reflection (signal not truth), Life-scenario preconditions and substitute protocols (small reversible probes, pre-commitment, vicarious feedback, third-party signals), human-in-the-loop framing (reader in command; independence = judgment sovereignty, not refusing AI; reuses the loop in `实践应用` prompts / path projects); AI-output verification protocol (provenance/citations, independent reproduction, verifiable-vs-unfalsifiable-vs-value classification, stop/escalation, appropriate reliance, never model-as-ground-truth; status/date-labeled examples: AlphaProof Nov 2025; Nov 2026 Riemann-hypothesis Lean reports pending peer review; Klowden & Tao arXiv 2603.26524; Bastounis et al. arXiv 2610.08144); six domain verification cards (math proof; science experiment; social/causal/historical-factual; philosophy argument; life/common-sense decision; engineering/CPU design — triage/escalation only, academic-PDK bounded); diagnostic taste rubric (validity gate + 7 criteria, exemplar comparison, no weighted score, domain-specific, not contrarian); printable templates (prediction/confidence log, error log, verification checklist, project sheet, exemplar comparison; static Markdown checkboxes/tables, no `<details>`) and six path project briefs as H4s (`#### Path Practice Project Brief: Math` …; zh `#### 路径实践项目简报：数学` …, each with scenario verb gloss from 向外创造/向内生长/安顿日常; math brief reuses the `自己重新发明` self-check spine, no competing block); limits/safety/static-only boundary.
- **7↔5 ownership map (T245)**: new H2 in `mental_models.md` before `接下来` / `Next` — zh `## 七模型与 5+1 内核的归属图` / en `## Ownership Map: Seven Models and the 5+1 Kernel`; table of 7 deployed models → one primary owner each (the four method-actions `first-principles`/`inversion`/`scale-thinking`/`marginal-thinking` map to loop predict/test steps; `probabilistic-thinking` and `map-is-not-territory` → invariant 5; `compounding` → invariant 2) plus planned/migration ID **`incentives-and-games`** (激励与博弈 / Incentives and Games) for invariant 4 hooking society incentives/institutions content. Gap note: under the deployed registry invariants 1, 3, 4 have no primary model ID; invariant 3 carried by path content; no new chapter/models registry change yet (`CANONICAL_MODELS` unchanged). Cross-cover not supersede; boundary note (models are actions/lenses, not invariants; kernel is a reading method, not a path/page/field/taxonomy); fuller canonical Content Ownership Map remains T266.
- **Integration (T246)**: `SUPPORT_PAGES` 7→9 in FR-034 canonical order (`introduction → learning_path → world_logic → independent_capability → mental_models → values → about-hello → faq → glossary`); SUMMARY, README, introduction (zh/en), learning_path (zh/en) now link `世界内核与思维地图` / `World Kernel and Thinking Map` and `独立能力` / `Independent Capability`; "being added" placeholder notes removed; labels are on support surfaces only (not path display labels). No change to path IDs/display names.
- **Validator & tests (T247)**: `scripts/validate_book.py` adds required H2 order checks, H3 ordering/counts, One-Page Kernel Checklist group/item/link counts (7 groups: 5×4 + 7 + 4–8; total 27–35; every item linked), four-level progression terms, six path display names + no chapter-number links for world_logic, 6 domain-card H3s + printable `- [ ]` + six brief H4s + per-brief English ≤300-word cap, D3 budgets via `measured_reading_units` (`world_logic` 4,500 zh / 3,000 en; `independent_capability` 7,000 zh / 4,500 en), and zh/en support-page heading + checkbox parity (`validate_support_parity`). `tests/test_validate_book.py` 70→77 tests (adds 7 fixture tests). Node language-nav tests unchanged (12/12).
- **Verification (2026-12-26)**: `mdbook build` exit 0 → `fix_book_urls.py` 141 HTML → `validate_book.py` = `OK — 0 errors, 108 warnings (advisory)` (all 108 are existing chapter measured-reading-time advisories; SC-008 re-baseline tracked as T264); `unittest` 77 OK; `node --test` 12/12; `git diff --check` clean. Measured D3 units: world_logic zh 4,474 / en 2,646; independent_capability zh 4,810 / en 2,808; English path briefs 125–192 words each.
- **Still open after this wave**: T219 commit gate (user approval), Phase 26 (T249–T251 persona/VSI positioning + eng re-review), Phase 27 (T252–T254 SC-030 pilot, needs real 初三 readers), Phase 28 (T255–T258 118/9 migration + ID rename, post-pilot), Phase 30 (T264 SC-008 re-baseline decision, T265–T267 in-chapter path projects + heading check + Content Ownership Map, T268–T269 docs stale alignment).

---

## Methodology intake — 2026-12-26 (Hamming, *The Art of Doing Science and Engineering: Learning to Learn*)

**Context**: spec Session 2026-12-26 clarify (zero new paths/pages/frontmatter/validator gates). Hamming's 1997 lecture book (30 lectures; 3rd ed. 1997; preface/orientation: "There is really no technical content in the course… Style of thinking is the center of the course"; "Teachers should prepare the student for the student's future, not for the teacher's past"; subtitle *Learning to Learn*; 30 = You and Your Research) contributes the following rules, all mapped onto existing FRs:

- **Style over content** — technical chapters are illustrative material for transferable thinking style → already FR-016 reconstruction + thinking-moves footer; no new page/entity.
- **Fundamentals admission test (FR-035/SC-029)** — content qualifies only if durable (held up across time/contexts; vocabulary is not fundamentals) and derivable/generative (the rest of its home material rebuilds from it via standard methods or the kernel's invariants and loop); inert long-lived material belongs in sources/backlog; disposition recorded in the Content Ownership Map (T266/T274).
- **Representation shift (FR-016)** — whenever a concept becomes clearer under a change of representation (coordinates/metric/space/symbol/scale/domain: logs turning multiplication into addition; rotation→projection; time↔frequency; probability↔frequency), the chapter names the shift, what it makes easier, what it loses, and links back to the scene; optional named move in the thinking-moves footer; `world_logic.md` may add at most one linked "换个表示" checklist item inside the existing ≤8 misjudgment quota (hard cap 35).
- **Prepared mind + failures (FR-021/FR-032(d))** — history-of-ideas threads and historical context show the preparation/prior hooks that made a turning point recognizable ("luck favors the prepared mind"; Hamming's Pasteur quote) and name instructive failed/superseded attempts where the record supports it; no lone-genius/hero narrative. The dated AI debate lineage (Hamming's Limits of Computer Applications lectures) may serve as a status-labeled anchor.
- **Three retrieval hooks (FR-029(b))** — simplest case; the fundamental invariant/model it instantiates; one other context where the same structure appears (Tukey's hooks reported in Hamming's account of how he learned/remembered).
- **Model/simulation validity + redundancy (FR-033(c))** — "Why should we believe this simulation is relevant to reality?"; validate assumptions/input quality independent of authority or computing power; require at least one internal redundancy check (conservation law, bound, cross-method, independent reproduction; error-correcting redundancy as prototype).
- **Problem selection + craft notes (FR-033(a); editorial)** — worth-solving check (important, testable, durable) inside problem framing; research-craft habits (important problems, long horizon/compound gains, prepared mind, communication, open-door collaboration) recorded as editorial notes, never ambition preaching; "You get what you measure" keeps numeric gates paired with the four-layer acceptance chain (SC-030 unchanged).
- **Not absorbed**: lecture-style looseness/repetition/length; graduate-level technical prerequisites (coding theory, digital filters, quantum mechanics as optional illustrations only); dated 1997 hardware/AI claims as fact (date/status labels required per FR-004); lone-genius/insider Bell Labs authority voice; fixed canon/booklists (further reading stays optional).

**Downstream sync (same day)**: `spec.md` Updated 2026-12-26 (+ Session 2026-12-26 block; FR-016/021/029/032/033/035/037 + Key Entities + SC-027/029), contract v2.9 §8.5, `docs/style-guide.md` §7, quickstart §11 checklist, AGENTS.md Recent Changes, plan/data-model notes, all freshness stamps refreshed to `synced-to-spec: 2026-12-30`, tests freshness literals updated; tasks.md Phase 31 T270–T274 queued (open set: T219 + T249–T258 + T264–T269 + T270–T274).


---

## Five-lens persona red-team review — T249 (2026-12-26, Phase 26)

**Context**: spec Session 2026-12-25 Q6 (persona/VSI validation) and T249. One-time red-team review of the shipped book by five lenses — four expert personas (Musk = engineering first-principles decomposition; Munger = mental-model latticework; Buffett = probability and decisions; Einstein = from-zero physics derivation) plus the **初三学生 target-reader comprehension lens** as the primary lens. Each lens read four sampled chapters in full (20 distinct chapters; 16 zh, 4 en; all six paths sampled — math ×7, society ×3, nature ×2, life ×2, philosophy ×2, common-sense ×1). **Limitation**: all five lenses are simulated AI persona readings, not human expert judgments and not real 初三 readers; real-reader validation remains pending under SC-030 (T253). Findings are recorded as lens output; P1/P2 items are routed to Phase 32 remediation tasks (T277–T282) and must be verified line-by-line before editing.

**Overall verdict**: mean lens score **6.8/10** (Musk 7, Munger 6, Buffett 7, Einstein 7, 初三 7). The reconstruction engine, numeric-first chains and respectful plain-language voice are real and repeatedly verifiable; the recurring weaknesses are claim discipline (boilerplate "established fact" labels, one anachronistic citation, one misattributed simulation model), model-tag integrity (padded tags, unclaimed inversion, missing model boundaries/counter-models), a few factual/arithmetic contradictions, and specific 初三 term blockers.

### Sampling map

| Lens | Sampled chapters (read in full) | Score |
|---|---|---|
| Musk — engineering first-principles decomposition | `src/zh/math/08-rotation-projection.md`; `src/zh/nature/06-domino-effect-physics.md`; `src/zh/society/04-double-entry-bookkeeping.md`; `src/en/math/14-comprehensive-self-check.md` | 7/10 |
| Munger — mental-model latticework | `src/zh/philosophy/01-thinking-frameworks.md`; `src/zh/life/02-iceberg-model.md`; `src/zh/common-sense/07-life-systems.md`; `src/en/society/03-financial-cycles.md` | 6/10 |
| Buffett — probability and decisions | `src/zh/math/01-probability-intuition.md`; `src/zh/math/02-statistics-judgment.md`; `src/zh/society/01-money-from-where.md`; `src/en/life/04-after-action-review.md` | 7/10 |
| Einstein — from-zero physics derivation | `src/zh/math/03-exponential-growth.md`; `src/zh/math/12-calculus-rates.md`; `src/zh/nature/02-complexity.md`; `src/en/math/08-rotation-projection.md` | 7/10 |
| 初三学生 — target-reader comprehension (primary) | `src/zh/math/04-logarithms.md`; `src/zh/nature/03-ant-mill.md`; `src/zh/society/02-debt-and-promises.md`; `src/zh/philosophy/03-cognitive-biases.md` | 7/10 |

### Lens 1 — Musk: engineering first-principles decomposition (7/10)

**Strengths**: anchor-then-rule coordinate rotation in `math/08-rotation-projection.md` L112 → L116 with checkable self-check answers L216 (`(3,4)→(-4,3)`; `(-3,-4)`) and closed arithmetic loops L134/L179 (24 m), L218 (15 m); the confound split in `nature/06-domino-effect-physics.md` L46 ("不是'传得更快'，而是'每一块起步就更快'"); the accounting identity derived from provenance in `society/04-double-entry-bookkeeping.md` L58–68 with a closing ledger L82 (80 = 0 + 80) and 借/贷 flagged as signs L72; the mastery-remediation feedback loop in `en/math/14-comprehensive-self-check.md` L126–148 with a named limit-definition derivation L210, `log₂3≈1.58` L169 and vertex `c−b²/4a` L173.

**Gaps**:
- **P1** — `society/04-double-entry-bookkeeping.md` L72: the dynamic invariant (why every transaction preserves 资产=负债+权益) is asserted, not derived; a transaction-archetype argument (A↔A, A+L+, A+E+, …) is missing. Relatedly L52's "这是已确立的事实" overstates the contested "large-scale financing impossible without double-entry" thesis. L82's example silently treats income as immediate equity although L125 shows borrowing does not touch equity.
- **P2** — `nature/06-domino-effect-physics.md` L87: off-by-one in the flagship example ("8 块骨牌…最后一块高约 1.2 米…1.5⁸≈25 倍"): tile 8 = 5 cm × 1.5⁷ ≈ 85 cm; ~1.2–1.3 m needs the ninth tile. The magnitude story survives, the count does not.
- **P2** — `nature/06` L54 cites Eckhouse 2020 for quantitative relations but quotes no quantity; the spacing mechanism L66 ("倒下的距离短") is half-explained.
- **P2** — `math/08-rotation-projection.md` L112–116 generalizes the 90° map from two anchors without the one-line distance check `√(x²+y²) → √(y²+x²)`; the n-gon rule L108 ("360°/n 的整数倍") is asserted.
- **P3** — `en/math/14` L168: Q2 answer stops at "the spread is different" without the arithmetic-vs-geometric-mean check; duplicate "Answer from intuition before reading on." boilerplate at L64/L151; the learning-styles claim L84 has no named citation.

**Non-goals**: no runnable simulations/interactive widgets (all checks must stay hand-verifiable arithmetic); no escalation to formal-proof rigor; no fabricated numbers for social analogies.

**Highest-leverage improvements**: (1) add a 4-row transaction-archetype table to `society/04` after L72 distinguishing "Σ借=Σ贷 holds by construction" from "A=L+E is the invariant with content"; (2) fix the `nature/06` off-by-one and quote one real constant from Eckhouse 2020.

**Lens limits**: simulated AI persona reading, not a real engineering expert.

### Lens 2 — Munger: mental-model latticework (6/10)

**Strengths**: the iceberg scene in `life/02-iceberg-model.md` L41/L95 is re-read at all four layers with examples L98–101; `map-is-not-territory` does real reframing at L90 ("他脾气差…是凭一角画成的地图"); inversion is actually performed in `common-sense/07-life-systems.md` L85 (designing bad habits out) and incentives surface at `life/02` L80/L101; `society/03-financial-cycles.md` L108–112 carries interpretive content in its cross-links; `mental_models.md` L73–88 records the 7↔5 ownership table.

**Gaps**:
- **P1** — `common-sense/07-life-systems.md` L101 cites "平均需要 66 天，范围从 18 天到 254 天" but L125 promises "坚持两周以后…它已经变成了你的一部分" — internal contradiction.
- **P1** — `society/03-financial-cycles.md` L88 (zh and en): the 2008 crisis case cites "Source: Kindleberger (1978)". Kindleberger can source the pattern/framework, not a 2008 event; the case needs a post-2008 source.
- **P2** — tag padding: `life/02` claims `first-principles` (tag L11) with only an assertion at L117, no decomposition; `society/03` claims `inversion` (L11/L106) but never runs an explicit backward exercise (closest L97); `common-sense/07` claims `first-principles` L133 while doing untagged inversion at L85.
- **P2** — compounding stretched past domain: `common-sense/07` L87–91 uses 1.01³⁶⁵ ≈ 37.78× as a habit forecast with no saturation boundary / `marginal-thinking` counter-model; `society/03` L46 calls the cycle's self-reinforcement "compounding" although cycles reverse (a feedback loop, not monotonic compound growth; the registry's own L68 restricts compounding to expansion).
- **P2** — missing counter-models and overclaims: `society/03` L82 states "Any asset's price fluctuates around value" as flat fact with no EMH/random-walk counter-view and no explanation of why legible cycles persist; `life/02` L51 calls the iceberg framework "科学理论" (a heuristic, not a scientific theory) and never warns that mental-model-layer digging can yield unfalsifiable just-so stories (L105 guards only against excuse-making); `society/03` under-surfaces issuer/lender incentives, and the registry itself admits 不变量4 has no primary model ID (`mental_models.md` L88; planned `incentives-and-games` is migration work).

**Non-goals**: do not mint `incentives-and-games` early or grow an eighth model; do not force per-chapter multi-model checklists (would manufacture tag padding); do not turn `society/03` into an EMH debate (one boundary sentence suffices).

**Highest-leverage improvements**: (1) bounded tag-integrity pass — demote unearned `first-principles` (life/02, common-sense/07), add a 3-line backward exercise or drop `inversion` in society/03, let common-sense/07 claim the inversion it performs at L85; (2) one-sentence model-boundary insertions (1.01³⁶⁵ saturation; cycle-as-feedback-loop) plus the two factual fixes above.

**Lens limits**: simulated AI persona reading, not a real Munger-caliber investor-teacher.

### Lens 3 — Buffett: probability and decisions (7/10)

**Strengths**: evidence-weighting by sample size in `math/01-probability-intuition.md` L137–149 (same 70% frequency: 17.2% at n=10 vs <0.02% at n=100; `176/1024` verified); the base-rate contrast in `math/02-statistics-judgment.md` L145–151 (prevalence 1/1000 → ~9%; 1/100 → 50%), natural-frequency credit to Gigerenzer; dispersion-as-risk L99–107 (same mean 70, range 4 vs 60); `society/01-money-from-where.md` L52–54 treats Menger vs Graeber as a hypothesis-level dispute, L95 Radford POW cigarettes, L103 handles crypto by asking "who accepts it?" (non-promissory); `en/life/04-after-action-review.md` L70–76 separates facts from interpretations and L78–80 names single/double-loop.

**Gaps**:
- **P2** — no completed decision anywhere: `math/01` L163–165 remains fallacy-spotting; `math/02` closes with two questions L159; the class-choice at L52 is never resolved. No expected-value / odds / repeated-bet / risk-of-ruin assembly links frequency, base rate and dispersion into a decision.
- **P2** — boilerplate epistemic certification: "已是确立的事实/广泛接受的科学理论" recurs at `math/01` L113/L123, `math/02` L107/L141/L151 and `en/life/04` L122; `math/02` L64's attribution of Graunt to Taleb's *The Black Swan* could not be verified and needs a spot-check.
- **P2** — soft promissory/unfalsifiable claims in `en/life/04`: L84 ("half a year later a clear gap opens between those who review and those who never do") and L105 ("the same mistakes happen less and less often… because you truly extracted something") lack evidence and are circular.
- **P2** — decision quality vs outcome quality is not distinguished (the three AAR examples L94–101 treat bad outcomes as proof of process error); survivorship bias appears nowhere in the four chapters despite being a core statistics-judgment trap; no "record the prediction before seeing the outcome" habit.
- **P3** — `society/01` L89/L83 leaves issuer incentives (who benefits from over-issue; who bears the cost) unexamined and "central bank promises circulation" sits uneasily with the chapter's own acceptance account L46–48; zh L48 has a missing character ("下一" → "下一个人").

**Non-goals**: no Kelly criterion / portfolio math / personal-finance prescriptions; no market commentary or asset recommendations; no expansion into a full Bayesian-inference chapter.

**Highest-leverage improvements**: (1) close the decision loop inside existing chapters (resolve the class choice in `math/02` L52; add one 3-line repeated-bet micro-case in `math/01` L161–165); (2) replace the certification boilerplate with specific evidential statements, fix zh L48, and reword the AAR promissory lines conditionally.

**Lens limits**: simulated AI persona reading, not a real investor or probability expert.

### Lens 4 — Einstein: from-zero physics derivation (7/10)

**Strengths**: `math/12-calculus-rates.md` L134–144 names every algebra move (代入→展开括号→乘进去→合并同类项→除以h→取极限) after numeric tables L88–94/L126–130 (all values check: 22.05/20.5, etc.); `math/03-exponential-growth.md` L50–66 runs a genuine guess-then-verify thought experiment with verifiable arithmetic (2²⁷ × 0.1 mm ≈ 13,421 m; day-10 crossover 1001 vs 1024; 1.01³⁶⁵ ≈ 37.8 vs 4.65; 1.1¹⁰ ≈ 2594); `en/math/08-rotation-projection.md` L128–130 separates parallel (sun) from central (bulb) projection by ray geometry with the boundary L140/L186; `math/12` L146 states the no-air-resistance limit; `math/03` L56 and `math/12` L82–84 name why intuition fails.

**Gaps**:
- **P1** — `nature/02-complexity.md` L46 attributes "三条规则…就能涌现出…壮观编队" to "Wayne Potts 在 1980 年代的研究" and stamps it "已确立的事实（来源：Potts, 1984; Bialek et al., 2012）". Potts (1984) is the chorus-line turn-propagation study; the alignment/cohesion/separation trio is Reynolds' 1987 *boids* computer model; Bialek et al. 2012 is an empirical 6–7-neighbor topological-interaction study, not evidence that "three rules produce all formation patterns." L87 doubles the overclaim ("所有编队模式" / "all formation patterns") while citing Bialek for a simulation result; the two rule lists (L46 vs L87) do not match; L127 has the typo "三只规则".
- **P2** — `math/03` L54/L64 present 12- and 27-fold paper folding as physical ("厚度就超过 40 厘米") without the idealization note: a real sheet cannot be folded beyond ~7–8 times; 27 folds assumes a pure-thickness, sufficiently long-sheet model.
- **P2** — `nature/02` contains no checkable numeric or reconstructable chain (only traffic-wave speed L90); its "你刚才发现了什么" L48 is a citation-backed assertion, not something the reader derived.
- **P3** — pre-loaded stop-and-think: `math/12` L53 gives away the paradox ("路程÷0 没有意义") inside the question; `nature/02` L44 pre-supplies the 6–7-neighbor count. Units are unlabeled in the `math/12` tables L90–92/L128–130. `en/math/08` L130's "scale drawing is the most regular case of [central projection]" sits in tension with the lamp boundary L140; duplicate "Answer from intuition" lines at L58/L94/L149.

**Non-goals**: do not turn `nature/02` into a quantitative simulation chapter; do not add ε-δ rigor to the calculus chapter; do not bolt on extra physics domains — model-validity boundaries on the existing four examples are the right fix.

**Highest-leverage improvements**: (1) rewrite `nature/02` L44–48 and L86–87 (one file, ~15 lines) to credit Reynolds 1987 for the boids simulation, Potts 1984 for turn propagation, Bialek 2012 for the empirical neighbor finding; soften "all formation patterns"; reconcile the rule lists; fix "三只规则"; (2) one-line folding-idealization note in `math/03` after L54 and unit labels in `math/12` table headers.

**Lens limits**: simulated AI persona reading, not a working physicist or classroom test.

### Lens 5 — 初三学生: target-reader comprehension, primary lens (7/10)

**Strengths**: concrete openings that invite an actual attempt — `nature/03-ant-mill.md` L42–48, `society/02-debt-and-promises.md` L42–48, `philosophy/03-cognitive-biases.md` L44–50; restatable insight lines (`math/04-logarithms.md` L94 "对数就是把'倍数'变成'轮数'" and L112; `nature/03` L68; `society/02` L48/L66; `philosophy/03` L50); the numeric-first debt chain `society/02` L68–70 (2+3+1=6; 6÷100=6%), redoable on paper; respectful peer tone with no curriculum/exam claims (the `math/04` L47 scientific-notation mention is a prior-knowledge bridge, not an alignment claim); self-tests consistently ask for own-words explanation.

**Gaps**:
- **P1** — `math/04-logarithms.md`: L37 promises the reader will derive the definition and three rules themselves, but only the product rule is walked through L106–116; quotient and power rules appear at L118–120 under "你刚才发现的东西"; L186 later admits no complete proof. Example 3 L164–168 uses `ln x` and "常用底" with no gloss (never defined anywhere).
- **P1** — `society/02-debt-and-promises.md` L84 clusters four undefined accounting terms (会计角度 / 负债 / 净资产 / 现金流) in one explanatory sentence; the closing sentence rescues the takeaway but the mechanism is opaque.
- **P2** — `math/04` L55 gives 32倍 with no origin (`10^1.5 ≈ 31.6` is never hinted); L162 uses `p_0` and factor 20 without explanation; L100's "读作：b 的 y 次方等于 x" is confusing for a log equation.
- **P2** — `philosophy/03-cognitive-biases.md`: "启发式" is never glossed (L54/L62/L72); 基础比率 is explained only at L91, after its L74 use; self-test Q2 L115 asks why availability makes you "低估汽车风险" though the text only establishes overestimating plane crashes (L64/L88; answer L122 covers planes only).
- **P2** — `society/02` L54 packs 中央银行 / 基准利率 / 市场供求 / 违约风险 / 通胀预期 into one sentence (hedged but still dense).
- **P3** — `nature/03` L24–60 leans on prerequisite 正反馈/负反馈/涌现 with only a parenthetical gloss at L60; single dense blocks at `society/02` L68 and `nature/03` L84 would be easier split.

**Non-goals**: no 高中 logarithm unit (formal inverse-function theory, log-table interpolation, change-of-base proofs); no curriculum/exam-prep (中考/教材/课标) framing anywhere; do not fix density by inflating length or dumbing down the respectful voice.

**Highest-leverage improvements**: (1) one bounded pass on `math/04`: add 2–3 sentence 轮数 walkthroughs for quotient/power rules after L116 (or soften L37), gloss `ln` and "常用底 = 10", add one clause for 32倍 origin; (2) term-gloss sweep: `society/02` L54/L84, `philosophy/03` L54/L74 and align Q2, plus a one-line feedback reminder in `nature/03` L24.

**Lens limits**: simulated AI persona reading based on the 初三 bar, not a real 15-year-old reader.

### Cross-lens synthesis

1. **Confirmed content errors (verify-then-fix; T277)** — `nature/02` attribution/overclaim/rule-list/typo; `nature/06` off-by-one; `common-sense/07` two-weeks vs 66-days contradiction; `society/03` 2008 source; `society/01` zh L48 missing character; `math/03` paper-folding idealization.
2. **Evidence-label and claim discipline (T278)** — recurring "已确立的事实 / 科学理论 / established facts" boilerplate at `life/02` L51, `life/04` L122, `math/01` L113/L123, `math/02` L107/L141/L151, `society/04` L52, plus `society/01` L83, AAR promissory lines and the unverified Taleb/Graunt attribution; some are historical "established fact" claims that should be replaced with specific evidential statements or sourced.
3. **Model-tag integrity and boundaries (T279)** — `life/02`/`common-sense/07` first-principles padding, `society/03` unearned inversion, `common-sense/07` unclaimed inversion at L85, missing compounding boundaries and counter-models (EMH, over-situationism), under-surfaced incentives + registry's 不变量4 no-ID gap (`mental_models.md` L88). Coordinate with T266 before minting `incentives-and-games`.
4. **Reconstruction and comprehension completions (T280–T281)** — `society/04` transaction-archetype table; `math/04` quotient/power derivations + `ln`/常用底/32倍/dB glosses; `society/02` accounting/econ term glosses; `philosophy/03` 启发式/基础比率 glosses + Q2 alignment; `nature/03` feedback reminder; `math/08` distance check + n-gon derivation; `math/01`–`math/02` decision loop; `en/life/04` decision-vs-outcome + pre-outcome logging + survivorship bias.
5. **Template/cleanup (T282)** — duplicate "Answer from intuition" lines (`en/math/08`, `en/math/14`), unlabeled units in `math/12` tables, overloaded paragraphs (society/02 L68, nature/03 L84, philosophy/03 L64), "scale drawing is the most regular case of central projection" wording, and stale-line checks before edits.

**Spot-check note**: the main agent directly verified the following line citations on 2026-12-26 before recording the report — `common-sense/07` L101/L125; `math/04` L37/L116–120/L164–168/L186; `nature/02` L46/L87/L127; `society/03` L88; `society/02` L54/L84; `society/04` L72; `math/01` L161 and `math/02` L99–107/L157–163; `life/02` L51/L117; `society/01` L48. Other line citations are lens-provided and should be re-checked before editing. **Overall limitation**: these are simulated AI persona reviews, not human expert readings and not SC-030 target-reader data.


---

## Engineering re-review checkpoint — T251 (2026-12-26, Phase 26)

**Context**: T251 — run the `/plan-eng-review` re-review checkpoint after Phases 20–25 land; record the verdict and append any new remediation tasks. The gstack `/plan-eng-review` skill runtime is not available in this session (`~/.claude/skills/gstack/bin/gstack-skill-start` is absent and the skill requires an interactive scope-gate answer); the re-review was performed by the Oracle engineering reviewer with direct inspection of spec/plan/data-model/contract/tasks, `scripts/validate_book.py`, `tests/test_validate_book.py`, `tests/test_language_nav.mjs`, `.github/workflows/book.yml`, kernel pages and `quickstart.md`, plus local verification runs. Content-quality findings belong to T249 above, not this verdict.

- **Verdict: SHIP WITH FIXES — T251 checkpoint PASSES (no P1 engineering blockers).** The spec → contract → data-model → validator → tests chain is coherent; the validator enforces the FR-032(f)(g) kernel gates, support-page parity and freshness stamps correctly; CI runs the canonical build → fix → validate → unittest → node sequence; the 108 remaining warnings are pre-existing measured-reading-time advisories tracked by T264, not new regressions. Fixes are documentation/status reconciliation, not architecture or code changes.
- **Verified evidence (2026-12-26)**: `python3 scripts/validate_book.py` → `OK — 0 errors, 108 warnings (advisory)` (exit 0; ~0.9 s wall for the direct validator run); `python3 -m unittest discover -s tests` → `Ran 77 tests … OK` (~70–90 s); `node --test tests/test_language_nav.mjs` → 12 pass / 0 fail; `git diff --check` clean.
- **Architecture & data flow (holds up)**: single-source-of-truth chain spec (FR-001–037 / SC-001–030) → authoring-contract v2.9 → data-model → validator constants (`SUPPORT_PAGES`, `WORLD_LOGIC_H2/H3`, `PART_LABELS`, `FRESHNESS_CARRIERS`) → tests; CI runs `mdbook build` → `fix_book_urls.py` → `validate_book.py` → Python tests → Node tests (`.github/workflows/book.yml`); kernel pages are in SUMMARY/support lists and enforced by `validate_kernel_page_support` / `validate_support_parity`; `validate_freshness` checks all 5 carriers (all currently `2026-12-26`; `docs/style-guide.md` carries 10 matching stamps).
- **Edge cases & correctness (verified)**: `--skip-html` cleanly bypasses HTML checks (CI builds `book/` first); kernel checklist parsing requires unchecked `- [ ]` linked items (7 groups: 5×4 + 7 + 4–8; 27–35 items), matching FR-032(g); R1 `生活/人生` collision warning no longer fires after the `实践路径` label fix; `final_order = 8` is correct for the pre-migration baseline (order 9 lands with Phase 28); `validate_path_mermaid` matching is conservative (fails only when no block matches) — acceptable.
- **P2 findings (routed)**: (1) **stale test/warning counters** that T269 misses — `spec.md` L11 "44 tests"; `AGENTS.md` L53/L79/L90 "65 tests" / "tests 44→65"; `quickstart.md` L270–L310 (Phase 21 recorded baseline 392 warnings vs current 108), L363, L495/L497 ("44 Python tests" / "65 Python tests"); `plan.md` L7/L9/L25 ("65 Python + 12 Node tests", "44 Python tests"); `data-model.md` L9 ("44 Python fixture tests"); clarify historic vs current baselines → **T275**. (2) **contract §2.10 under-specifies world_logic required H3s**: it lists two H3s but FR-032(g) and `WORLD_LOGIC_H3` require three in order (kernel, One-Page Kernel Checklist, derivation); actual pages comply → **T276**.
- **P3 notes (no new tasks)**: `STAMP_RE` is unanchored — a future prose mention of `synced-to-spec: <old-date>` in a carrier would trigger a false-positive error (currently safe; consider anchoring to line starts); missing failure fixtures for `validate_part_labels` link-label consistency, `validate_path_mermaid` no-match, `WORLD_LOGIC_CHAPTER_LINK_RE`, and `PATH_BRIEF_HEADING` order; dead `CANONICAL_MODELS` constant already flagged in `plan.md` L147 for the Decision 22 migration.
- **Performance/maintainability**: validator fast; minor duplication between `extract_prose_sentences` / `extract_english_sentences` and repeated `rglob("*.md")` in mermaid checks; CI reinstalls four Rust crates per run without caching install artifacts (~5–10 min) but is pinned (`--locked`, pinned Python/Node deps) and deterministic.
- **Checkpoint note**: engineering has **no P1 blockers**. The T249 persona review logged content-level P1 findings; they are confirmed/routed to Phase 32 (T277–T282) and are not silently closed by this engineering verdict. All new remediation tasks are appended to `tasks.md` (Phase 32, T275–T282).


---

## Decision 33: Canonical Content Ownership Map (T266, 2026-12-26)

**Context**: T266 requires the single canonical MECE Content Ownership Map of FR-035 (key entity, spec.md L466) and SC-029 (spec.md L504): one primary home + boundary note + concept-based prerequisite link per item, covering the shipped baseline — 108 chapters (math 14; five non-math paths × 8) in `src/zh/` and `src/en/`, nine support pages per language, the kernel/capability layer (`world_logic.md`, `independent_capability.md`), every model ID, every practice loop/checklist, and all cross-cutting progressions. This map covers the **shipped baseline** and **flags planned items** (Decision 22 118/9 migration, planned model vocabulary, `incentives-and-games`) without minting them. It also carries the T274 hook: each canonical concept/model entry records a first-pass Hamming fundamentals-test disposition; T274 remains open and will review the dispositions and the rule application.

**Column semantics** (used throughout):

- **Primary home** — the single owner that teaches the item; every other surface cross-links, never re-teaches (FR-035). For chapters the primary home is the bilingual file pair (`src/zh/<path>/<slug>.md` + `src/en/<path>/<slug>.md`; slugs identical per language-nav parity).
- **Boundary** — what the item owns vs. what lives elsewhere (cross-link only).
- **Concept prerequisite** — graph-based, not file order: cited as `<source concept> → <target concept>` from the path's `graph.json` `prerequisite` edges. Shipped non-math graphs encode strict 01→…→08 linear chains (concept nodes in file-order shape) — **recorded as technical debt** per FR-035 ("shipped linear chapter-order prerequisite chains are technical debt"); concept-edge rework is queued (T240 / Phase 24 receipts; FR-035 debt clause). Math has 13 concept-node edges including non-linear ones (`functions-as-models → derivative-rate-of-change`; `proof-and-counterexample → quadratic-families`).
- **Disposition** (T274 hook; rules live in FR-035 + contract §8.5 — "Fundamentals admission test": durable + derivable → `fundamental`; durable but inert → `sources/backlog`; fashionable/un-derivable → `exclude`; routing/reference artifacts and planned-reshape material → `vocabulary/reference`): first-pass editorial judgment recorded here; **T274 (Phase 31) reviews these dispositions and is NOT closed by this map**.
- **Models** — chapter frontmatter `models` tags (deployed registry only; all 108 chapters use the seven canonical IDs — verified zh+en).

**Evidence base for this map** (directly verified 2026-12-26): all 54 module filenames + zh/en frontmatter titles; all 12 `graph.json` node/edge sets (zh/en parity confirmed per path); `scripts/validate_book.py` constants (`CANONICAL_MODELS` L251–259, `CANONICAL_VALUES` L241–249, `PART_LABELS` L220–238, `SUPPORT_PAGE_BUDGETS` L194–197, `FOUR_LEVEL_PROGRESSION`, `PATH_BRIEF_MAX_EN_WORDS`); `mental_models.md` zh/en master table (L11–19), thinking-moves (L3), model checklist (L55–61), dispatch entries (L63–71), 7↔5 ownership map (L73–88); `world_logic.md` zh/en H2/H3 skeleton; `independent_capability.md` zh/en H2/H3/H4 skeleton; `learning_path.md` zh section structure (L5–43, per-path tables/checklists); `introduction.md` zh L85–114 (four levels, four entry modes); contract §2.8/§2.9/§2.10/§2.11/§8.5; spec FR-031/033/034/035, SC-026/029; spec Sessions 2026-12-23 (L128–134 model-ID resolutions and budgets) and 2026-12-25 (L154 canonical vocabulary); plan.md D3 (L240–248).

### 33.1 Paths and charters (Decision 22b, shipped display labels)

| Path ID | zh / en display label (PART_LABELS) | Charter (owns) | Primary question | Chapters | Companion artifacts |
|---|---|---|---|---|---|
| `math` | 数学 / Math Path | Formal modeling and inference; the 初三-adjacent worldview toolkit (FR-015) | How can I rebuild quantitative reasoning from intuition? | 14 (order-5 stage review inside 05; order-14 comprehensive self-check) | `graph.json` (18 concepts / 7 models / 49 edges), `frontier.md` |
| `philosophy` | 思想 / Philosophy Path | Knowing, reasoning, evaluating evidence, ethics and deciding | How should I know, judge, and choose? | 8 | `graph.json` (8 concepts), `frontier.md` |
| `society` | 社会 / Society Path | Coordination through markets, money, institutions, and information | How do groups cooperate, conflict, and create prosperity? | 8 | `graph.json` (15 concepts), `frontier.md` |
| `life` | 人生 / Life Path | Self-knowledge, motivation, emotion, relationships, meaning, personal strategy | How can I understand myself and live well? | 8 | `graph.json` (8 concepts), `frontier.md` |
| `common-sense` | 实践 / Practice Path | Evidence-based everyday effectiveness: learning, attention, writing, systems, tools, collaboration | What practical methods actually help in daily life? | 8 | `graph.json` (8 concepts), `frontier.md` |
| `nature` | 自然 / Nature Path | Physical and living systems: energy/matter, evolution, ecology, networks, models, stability | How does the natural world work and change? | 8 | `graph.json` (18 concepts), `frontier.md` |

Boundary: `frontier.md` is a path companion (FR-028: frontier questions / expert methods / `as_of`), not a chapter and not counted in budgets; `graph.json` is the machine-readable companion (FR-027). Path independence holds (FR-010); each path's chapter 01 is a valid entry. R1 display-label fix (实践 for `common-sense`) is shipped; the full ID rename waits for the 118/9 migration (Phase 28).

### 33.2 `math` — all 14 modules (bilingual pairs in `src/zh/math/` + `src/en/math/`)

| # | File (same slug zh+en) | zh / en title | Owns (graph concepts) | Prerequisite (graph edge) | Models | Boundary / cross-links | Disposition |
|---|---|---|---|---|---|---|---|
| 01 | `01-probability-intuition.md` | 概率：从直觉到数数 / Probability: From Intuition to Counting | `probability-foundations` | none (path entry) | probabilistic-thinking | Owns frequency→probability intuition; distributions-as-judgment goes to 02; no formal measure theory | fundamental |
| 02 | `02-statistics-judgment.md` | 统计：从平均数到判断力 / Statistics: From Averages to Judgment | `descriptive-statistics`, `base-rates` | probability-foundations → descriptive-statistics | probabilistic-thinking | Owns averages/dispersion + base-rate misjudgment; bias taxonomy lives in philosophy/03; map-is-not-territory use (average hides risk) cross-links 11 | fundamental |
| 03 | `03-exponential-growth.md` | 指数增长：为什么直觉会低估变化 / Exponential Growth: Why Intuition Underestimates Change | `exponential-growth` | descriptive-statistics → exponential-growth | compounding | Formal home of `compounding`; logarithmic inverse in 04; in-repo zero-skip exemplar (plan.md L266); idealization note for paper-folding queued T277 | fundamental |
| 04 | `04-logarithms.md` | 对数：把乘法世界压成加法 / Logarithms: Turning Multiplication into Addition | `logarithms` | exponential-growth → logarithms | compounding, scale-thinking | Owns order-of-magnitude compression; quotient/power-rule completion + `ln`/常用底 glosses queued T280–T281; dB/earthquake transfers are examples only | fundamental |
| 05 | `05-similar-triangles.md` | 相似：从影子测出塔高 / Similarity: Measuring a Tower from Its Shadow | `similar-triangles-proportion` | logarithms → similar-triangles-proportion | scale-thinking, first-principles | Owns proportion/ratio geometry + stage-review section; distance metric goes to 06 | fundamental |
| 06 | `06-pythagorean-theorem.md` | 勾股定理：从走对角线说起 / The Pythagorean Theorem: Starting from the Diagonal | `pythagorean-distance`, `acute-angle-ratios` | similar-triangles-proportion → pythagorean-distance | first-principles | Owns right-triangle distance + woven acute-angle ratios (curriculum-only scope, FR-015); general circle geometry in 07 | fundamental |
| 07 | `07-circles.md` | 圆：为什么车轮是圆的 / Circles: Why Wheels Are Round | `circles-pi-arc-sector` | pythagorean-distance → circles-pi-arc-sector | first-principles, compounding | Owns circle/arc/sector; compounding's geometric face (area accumulation); rigid rotation goes to 08 | fundamental |
| 08 | `08-rotation-projection.md` | 旋转与投影：转着看世界 / Rotation and Projection: Seeing the World by Turning It | `rotation-projection` | circles-pi-arc-sector → rotation-projection | first-principles, inversion | Owns rigid motion + projection/view; carries inversion's "hidden back side" demo; perspective-art aside only (no other art coverage) | fundamental |
| 09 | `09-logic-argumentation.md` | 逻辑与论证：让结论经得起反问 / Logic and Argument: Making Conclusions Hold Up to Questions | `deductive-logic`, `proof-and-counterexample` | rotation-projection → deductive-logic | first-principles, inversion | Sole owner of formal deduction/proof/counterexample (Decision 22b); everyday claim–reason–assumption belongs to planned philosophy/02 — cross-link only | fundamental |
| 10 | `10-quadratic-families.md` | 二次：平方关系的三个面孔 / Quadratics: Three Faces of Squared Relationships | `quadratic-families` | proof-and-counterexample → quadratic-families | first-principles, compounding | Owns radical/equation/parabola as one family; inverse-proportion is woven into 11, not here | fundamental |
| 11 | `11-functions-modeling.md` | 函数与建模：把现实装进关系里 / Functions and Modeling: Putting Reality into Relationships | `functions-as-models`, `inverse-variation` | quadratic-families → functions-as-models | first-principles, map-is-not-territory | Formal/graph home of `map-is-not-territory` (domain, assumptions); concrete statistical judgment stays in 02 | fundamental |
| 12 | `12-calculus-rates.md` | 微积分（上）：变化率是什么 / Calculus (Part 1): What Is a Rate of Change? | `derivative-rate-of-change` | functions-as-models → derivative-rate-of-change | marginal-thinking | Formal home of `marginal-thinking` (rate side); accumulation in 13; zero-skip numeric-first retrofit = Phase 29 receipt (complete 2026-12-26) | fundamental |
| 13 | `13-calculus-accumulation.md` | 微积分（下）：累积与面积 / Calculus (Part 2): Accumulation and Area | `integral-accumulation` | derivative-rate-of-change → integral-accumulation | compounding, marginal-thinking | Owns area/accumulation + FTC; marginal↔total junction with 12 | fundamental |
| 14 | `14-comprehensive-self-check.md` | 数学路径综合自测：把世界重新看一遍 / Math Path Comprehensive Self-Check: Seeing the World Anew | `math-worldview-synthesis` | integral-accumulation → math-worldview-synthesis | probabilistic-thinking, compounding, first-principles, marginal-thinking | Integration/retrieval only — no new concept; carries the `## 路径实践项目` block (T245) + comprehensive self-check | vocabulary/reference |

FR-031 note: Decision 22's matrix records the five non-math paths only; the required `math` annex (14 rows with value claim / primary model / alternative / evidence / scope) was never appended there. Section 33.2 supplies the map-level math data; appending the formal annex rows to Decision 22 is queued for the 118/9 migration (recorded here, not edited now — T266 appends to research.md only).

### 33.3 Non-math modules — 40 chapters (5 paths × 8, bilingual pairs)

Preamble: per-row prerequisite cites the incoming `graph.json` edge; all five shipped non-math graphs are linear 01→…→08 chains (debt, see preamble). Planned Decision 22 targets are flagged in Boundary; the planned primary model IDs are inventoried in §33.6C. Dispositions judge the **shipped** content's canonical concept.

#### `philosophy` (src/zh/philosophy/ + src/en/philosophy/)

| # | File | zh / en title | Owns (concept) | Prerequisite (edge) | Models | Boundary / planned target | Disposition |
|---|---|---|---|---|---|---|---|
| 01 | `01-thinking-frameworks.md` | 思维框架：先搭架子再找答案 / Thinking Frameworks: Build the Frame First | `framework-thinking` | none (entry) | first-principles, map-is-not-territory | Heuristic framing toolkit; planned reshape to `problem-framing` (22c #1) — decomposition ownership moves there | vocabulary/reference (reshape planned) |
| 02 | `02-seek-truth-from-facts.md` | 实事求是：从事实出发 / Seek Truth from Facts: Start from Evidence | `fact-vs-opinion` | framework-thinking → fact-vs-opinion | probabilistic-thinking, first-principles | Fact-vs-checkable-claim distinction; full evidence theory planned → philosophy/03 (22c #3); shipped co-host of verification split | fundamental |
| 03 | `03-cognitive-biases.md` | 认知偏见：判断的捷径何时会出错 / Cognitive Biases: When Shortcuts Fail | `cognitive-biases` | fact-vs-opinion → cognitive-biases | probabilistic-thinking, inversion | Bias catalog; planned reframe to `heuristics-and-biases` (22c #4); no second bias taxonomy anywhere | fundamental |
| 04 | `04-mindware.md` | 心件：装在脑子里的工具 / Mindware: Tools Installed in Your Brain | `mindware` | cognitive-biases → mindware | first-principles, compounding | Procedural-thinking tools; procedural-learning material planned → common-sense/01 (22e); slot planned → 04-cognitive-biases renumber | vocabulary/reference (reshape planned) |
| 05 | `05-stoicism-control.md` | 斯多葛：分清可控与不可控 / Stoicism: Sorting the Controllable from the Uncontrollable | `stoic-dichotomy-control` | mindware → stoic-dichotomy-control | inversion, first-principles | Control dichotomy as practical philosophy (22d guard: not outcome-validated therapy); planned keep/renumber to 08 with `dichotomy-of-control` primary | fundamental |
| 06 | `06-multi-perspective-thinking.md` | 多面共存思维：同时拿住几种视角 / Multi-Perspective Thinking: Holding Several Views at Once | `multi-perspective-thinking` | stoic-dichotomy-control → multi-perspective-thinking | inversion, map-is-not-territory | Perspective-taking; planned merge: ethics core → 06-ethics-and-values, argument portions → 02 (22e) | vocabulary/reference (merge planned) |
| 07 | `07-scientific-method-evidence.md` | 科学方法、逻辑与证据 / Scientific Method, Logic, and Evidence | `scientific-method` | multi-perspective-thinking → scientific-method | first-principles, probabilistic-thinking | Shipped nearest home of the verification split's evidence-theory slot (planned philosophy/03); modeling/nature-of-science boundary with nature/05–07 | fundamental |
| 08 | `08-comprehensive-review.md` | 哲学综合复习：基础、伦理与认识论 / Philosophy Comprehensive Review: Basics, Ethics, and Epistemology | `philosophy-synthesis` | scientific-method → philosophy-synthesis | first-principles, inversion, map-is-not-territory | Integration only — no new concept | vocabulary/reference |

#### `society` (src/zh/society/ + src/en/society/)

| # | File | zh / en title | Owns (concepts) | Prerequisite (edge) | Models | Boundary / planned target | Disposition |
|---|---|---|---|---|---|---|---|
| 01 | `01-money-from-where.md` | 货币从哪里来：从物物交换到信用 / Where Money Comes From: From Barter to Credit | `money-origin`, `transaction-costs` | none (entry) | map-is-not-territory, first-principles | Money/credit origin; opportunity-cost anchor planned → society/01 scarcity-and-choice (22c); debt detail in 02 | fundamental |
| 02 | `02-debt-and-promises.md` | 债务：把未来借到今天 / Debt: Borrowing from the Future | `debt-and-interest`, `promise-and-default` | transaction-costs → debt-and-interest | compounding, probabilistic-thinking | Interest as time price, default/credit; accounting record in 04; cycles in 03; term-gloss sweep queued T281 | fundamental |
| 03 | `03-financial-cycles.md` | 金融周期：繁荣为什么会转向收缩 / Financial Cycles: Why Booms Turn to Busts | `credit-cycles`, `leverage-and-bubbles` | debt-and-interest → credit-cycles | compounding, inversion | Systemic credit cycles; no timing prediction; EMH/random-walk counter-model note queued T279; zh L48 typo queued T277 | fundamental |
| 04 | `04-double-entry-bookkeeping.md` | 复式记账：账平了，还会漏记吗？ / Double-Entry Bookkeeping: What Can Balanced Books Miss? | `double-entry-bookkeeping`, `accounting-equation` | credit-cycles → double-entry-bookkeeping | first-principles, map-is-not-territory | Stock-flow record tool (22d: tool, not a law); planned merge into society/03 money-credit-and-debt (22e) | vocabulary/reference (merge planned) |
| 05 | `05-information-diffusion-history.md` | 信息传播史：从口传到网络 / A History of Information Diffusion: From Word of Mouth to Networks | `information-diffusion`, `media-evolution` | double-entry-bookkeeping → information-diffusion | scale-thinking, map-is-not-territory | Media history narrative (22 finding: thin model fit); planned merge into society/07 (22c #7) | vocabulary/reference (merge planned) |
| 06 | `06-information-literacy.md` | 信息素养：在噪声中判断 / Information Literacy: Judging in the Noise | `information-literacy`, `source-verification` | information-diffusion → information-literacy | probabilistic-thinking, inversion | Shipped nearest home of the verification split's media/info application slot (planned society/07); 2008 source fix queued T277 | fundamental |
| 07 | `07-institutions-and-cooperation.md` | 制度与协作：社会如何解决问题 / Institutions and Cooperation: How Societies Solve Problems | `institutions`, `cooperation-and-trust` | information-literacy → institutions | first-principles, inversion | Collective action / institutions / cooperation; incentives-and-games hooks this content at migration; market-failure split planned → society/06 | fundamental |
| 08 | `08-comprehensive-review.md` | 社会综合复习：从交易到制度 / Society Comprehensive Review: From Exchange to Institutions | `society-synthesis` | institutions → society-synthesis | map-is-not-territory, first-principles, probabilistic-thinking | Integration only | vocabulary/reference |

#### `life` (src/zh/life/ + src/en/life/)

| # | File | zh / en title | Owns (concept) | Prerequisite (edge) | Models | Boundary / planned target | Disposition |
|---|---|---|---|---|---|---|---|
| 01 | `01-abz-planning.md` | ABZ 理论：为不确定准备三种计划 / ABZ Planning: Preparing Three Plans for Uncertainty | `abz-planning` | none (entry) | probabilistic-thinking, inversion | ABZ = practitioner heuristic (22d); planned reshape to `real-options` primary with ABZ as example (22c #7); metacognitive-calibration planned → life/01-self-knowledge (§33.6B) | vocabulary/reference (reshape planned) |
| 02 | `02-iceberg-model.md` | 冰山模型：看见水面下的部分 / The Iceberg Model: Seeing Below the Surface | `iceberg-model` | abz-planning → iceberg-model | map-is-not-territory, first-principles | Metaphor example only (22d); planned replace by emotions-stress-resilience module (22e) | vocabulary/reference (reshape planned) |
| 03 | `03-cognitive-breakthrough.md` | 认知突围：拆掉看不见的边界 / Cognitive Breakthrough: Breaking Invisible Boundaries | `cognitive-boundary` | iceberg-model → cognitive-boundary | first-principles, inversion | Pop-psych core weak (22 finding); planned rebuild into motivation-goals-habits (`self-determination`, 22c #2) | vocabulary/reference (rebuild planned) |
| 04 | `04-after-action-review.md` | 复盘：从经历中提取知识 / After-Action Review: Extracting Knowledge from Experience | `after-action-review` | cognitive-boundary → after-action-review | compounding, first-principles | Owns the personal AAR practice; learning-science boundary with common-sense/01; instantiates (does not compete with) the practice-feedback loop; planned primary `experiential-learning` (22c #4) | fundamental |
| 05 | `05-leadership.md` | 领导力：影响他人与承担责任 / Leadership: Influencing Others and Taking Responsibility | `leadership-responsibility` | after-action-review → leadership-responsibility | inversion, map-is-not-territory | Trust/responsibility/influence; negotiation stays in common-sense (planned 08); planned reframe `psychological-safety` (22c #8) | fundamental |
| 06 | `06-knowledge-types-and-gaps.md` | 知识类别与知识沟：知道自己知道什么 / Knowledge Types and Gaps: Knowing What You Know | `knowledge-types-and-gaps` | leadership-responsibility → knowledge-types-and-gaps | map-is-not-territory, compounding | Shipped nearest home of metacognitive self-knowledge (planned merge into life/01-self-knowledge-and-calibration, 22e) | fundamental |
| 07 | `07-happiness-relationships-meaning.md` | 幸福、关系与意义：生活的三个支点 / Happiness, Relationships, and Meaning: Three Supports of Life | `happiness-relationships-meaning` | knowledge-types-and-gaps → happiness-relationships-meaning | compounding, marginal-thinking | Meaning/values/wellbeing; relationships content planned move to life/05 (22e); happiness research caution (22d) | fundamental |
| 08 | `08-comprehensive-review.md` | 人生综合复习：把选择放回时间里 / Life Comprehensive Review: Putting Choices Back into Time | `comprehensive-life-review` | happiness-relationships-meaning → comprehensive-life-review | probabilistic-thinking, inversion, compounding | Integration only | vocabulary/reference |

#### `common-sense` (src/zh/common-sense/ + src/en/common-sense/)

| # | File | zh / en title | Owns (concept) | Prerequisite (edge) | Models | Boundary / planned target | Disposition |
|---|---|---|---|---|---|---|---|
| 01 | `01-balanced-life.md` | 平衡生活：能量、节奏与取舍 / Balanced Life: Energy, Rhythm, and Tradeoffs | `energy-management` | none (entry) | marginal-thinking, map-is-not-territory | Energy/rhythm/trade-offs; `marginal-thinking` non-math dispatch entry (2026-12-25 fix); attention design planned split with tools (22e) | fundamental |
| 02 | `02-second-brain.md` | 第二大脑：把记忆交给系统 / The Second Brain: Giving Memory to a System | `external-memory` | energy-management → external-memory | map-is-not-territory, compounding | External memory systems; offloading evidence mixed (22d); retrieval basics planned → common-sense/01 (22c #1) | fundamental |
| 03 | `03-writing-to-think.md` | 写作：把想法说清楚 / Writing to Think: Making Ideas Clear | `writing-as-thinking` | external-memory → writing-as-thinking | first-principles, inversion | Writing as thinking tool; not a style course; boundary with PKM (04) | fundamental |
| 04 | `04-collaboration.md` | 小组协作：让分工可追踪 / Group Collaboration: Making Work Trackable | `collaboration-interfaces` | writing-as-thinking → collaboration-interfaces | first-principles, map-is-not-territory | Roles/interfaces/records; R1 title mismatch queued (T239: 协同办公 → 协作主题); coordination practices durable+derivable | fundamental |
| 05 | `05-authenticity.md` | 真实性：做自己与值得信赖 / Authenticity: Being Yourself and Being Trustworthy | `authenticity-consistency` | collaboration-interfaces → authenticity-consistency | inversion, map-is-not-territory | Personal trust/integrity practice; planned retire standalone — trust content → life/05, life/06 (22e); slot planned → negotiation | vocabulary/reference (retire planned) |
| 06 | `06-tools-and-attention.md` | 信息与工具：不被工具牵着走 / Information and Tools: Not Being Led by Your Tools | `attention-economics` | authenticity-consistency → attention-economics | marginal-thinking, inversion | Shipped nearest home of the verification split's tools/AI application slot (planned common-sense/07 tools-ai-and-judgment); attention half planned → module 02 | fundamental |
| 07 | `07-life-systems.md` | 生活系统：习惯、环境与选择 / Life Systems: Habits, Environment, and Choices | `habit-loops` | attention-economics → habit-loops | compounding, first-principles | Habit/environment design side; habit mechanism ownership planned → life/02 (22b); compounding boundary note queued T279 (1.01³⁶⁵ upper bound + saturation) | fundamental |
| 08 | `08-comprehensive-review.md` | 实践综合复习：把方法放回日常 / Practice Comprehensive Review: Putting Methods Back into Daily Life | `life-system-integration` | habit-loops → life-system-integration | marginal-thinking, map-is-not-territory, compounding | Integration only | vocabulary/reference |

#### `nature` (src/zh/nature/ + src/en/nature/)

| # | File | zh / en title | Owns (concepts) | Prerequisite (edge) | Models | Boundary / planned target | Disposition |
|---|---|---|---|---|---|---|---|
| 01 | `01-systems-beauty.md` | 系统之美：看见反馈回路 / The Beauty of Systems: Seeing Feedback Loops | `feedback-loops`, `stocks-and-flows` | none (entry) | map-is-not-territory, compounding | Sole owner of stocks/flows/feedback; planned primary model ID `feedback-loops` at migration (§33.6B); tipping/regime shifts planned → 08 | fundamental |
| 02 | `02-complexity.md` | 复杂性：从局部规则到整体涌现 / Complexity: From Local Rules to Emergence | `emergence`, `self-organization` | feedback-loops → emergence | scale-thinking, map-is-not-territory | Emergence/self-organization; Potts/Reynolds/Bialek attribution rewrite queued T277; ant mill folds here at migration (22e) | fundamental |
| 03 | `03-ant-mill.md` | 蚂蚁旋涡：群体行为的陷阱 / Ant Mills: Traps of Collective Behavior | `ant-mill`, `positive-feedback-trap` | emergence → ant-mill | inversion, map-is-not-territory | One worked example of the positive-feedback trap; planned fold as section into nature/02 (22e) — no standalone example chapters | vocabulary/reference (merge planned) |
| 04 | `04-network-science.md` | 网络科学：连接决定传播 / Network Science: Connections Shape Spread | `network-structure`, `centrality`, `weak-ties` | ant-mill → network-structure | scale-thinking, probabilistic-thinking | Network structure/diffusion; biological contagion + R0 in 07; media/information application stays society/05–06 | fundamental |
| 05 | `05-map-is-not-territory.md` | 地图不是疆域：模型与真实 / The Map Is Not the Territory: Models and Reality | `model-reality-gap`, `abstraction` | network-structure → model-reality-gap | map-is-not-territory, first-principles | Extended teaching home of `map-is-not-territory` (guard recorded §33.6B); measurement/uncertainty planned addition (22c #7) | fundamental |
| 06 | `06-domino-effect-physics.md` | 多米诺效应与物理基础：能量、力与临界 / Domino Effects and Physics Basics: Energy, Force, and Tipping Points | `domino-effect`, `energy-transfer`, `critical-point` | model-reality-gap → domino-effect | compounding, first-principles | Domino = example, not a physics syllabus (22d); planned replace by energy-matter-transformation module (22e) | vocabulary/reference (replace planned) |
| 07 | `07-epidemics-evolution-biology.md` | 流行病、演化与生物基础：传播、选择与适应 / Epidemics, Evolution, and Biology Basics: Spread, Selection, and Adaptation | `epidemic-spread`, `natural-selection`, `r0` | domino-effect → epidemic-spread | probabilistic-thinking, compounding | Three bundled topics (22 finding); planned split: evolution → nature/04, ecology → nature/05, contagion → nature/06; selection content itself is fundamental | fundamental (split planned) |
| 08 | `08-comprehensive-review.md` | 自然综合复习：物理、生物与复杂性 / Nature Comprehensive Review: Physics, Biology, and Complexity | `path-integration` | epidemic-spread → path-integration | map-is-not-territory, first-principles, scale-thinking | Integration only | vocabulary/reference |

### 33.4 Nine support pages (canonical FR-034 order; bilingual pairs under `src/zh/` + `src/en/`)

Budget column: "recorded" = plan.md D3 (L240–248) + validator-enforced (`SUPPORT_PAGE_BUDGETS`, `PATH_BRIEF_MAX_EN_WORDS`); "proposed" = first recorded here — T266 is the recording vehicle (SC-029 requires caps "recorded in the plan/contract"; wiring the proposed caps into the validator is a later task, not done here). Raw sizes are informational whole-file counts (CJK chars for zh / words for en); the validator measures stripped body.

| # | File | zh / en title | Declared reader job (one job) | Budget cap / source | Raw size zh / en | Boundary | Jump-in role | Disposition |
|---|---|---|---|---|---|---|---|---|
| 1 | `introduction.md` | 导言 / Introduction: How to Read This Book | Orient: what the book is, six paths, four levels, four entry modes, how to read and self-check | proposed ≤4,500 zh chars / ≤3,000 en words (Decision 33; mirrors kernel-page cap) | 3,240 / 2,244 | Not a path; no graph/frontier; carries no teaching that belongs to a chapter | Default entry (linear or mode-selected) | fundamental |
| 2 | `learning_path.md` | 学习路径与进度清单 / Learning Path and Progress Checklist | One printable map: entry modes, four levels, nine pages, per-path tables (prerequisite/difficulty/time/checkpoints), mastery criteria, remediation, progress checklists, project listings | proposed ≤4,500 zh chars / ≤3,000 en words (Decision 33; currently exceeds — raw zh 4,187 ok, en 4,997 words over proposed cap; flagged) | 4,187 / 4,997 | Index/routing only — never re-teaches chapter content; graph edges are the remediation source, not this page | Jump-in at any path start | vocabulary/reference |
| 3 | `world_logic.md` | 世界的运行逻辑：多镜片世界观地图 / The Operating Logic of the World: A Multi-Lens Reading Map | Kernel + multi-lens worldview map: the 5+1 kernel, One-Page Kernel Checklist, layers, mechanisms, path lenses, history-of-ideas, reading paths, limits | recorded ≤4,500 zh / ≤3,000 en (plan.md D3 L244; validator-enforced, PASS) | 5,088 / 3,141 | Not a seventh path; no graph.json/frontier; revisable map, not grand theory; path links by concept anchors, not chapter numbers (validator `WORLD_LOGIC_CHAPTER_LINK_RE`) | Adjacent optional reference (kernel-first entry) | fundamental |
| 4 | `independent_capability.md` | 独立能力：实践、反馈、验证与品味 / Independent Capability: Practice, Feedback, Verification, and Taste | Practice-feedback loop, AI-output verification protocol + 6 domain cards, taste rubric, printable templates, six path project briefs | recorded ≤7,000 zh / ≤4,500 en (plan.md D3 L245; validator-enforced, PASS); each brief ≤300 en words | 5,327 / 3,140 | Not a path; chapters carry ≤6-field project blocks only (contract §2.11) — no worksheet duplication; engineering/CPU card is triage-only scope | Adjacent optional reference (problem-first entry) | fundamental |
| 5 | `mental_models.md` | 思维模型：跨路径格栅 / Mental Models: A Cross-Path Latticework | Cross-path model lattice: master table, unpacking, inversion checklist, transfer dispatch, 7↔5 ownership map | proposed ≤3,000 zh chars / ≤2,000 en words (Decision 33) | 2,108 / 1,701 | Model vocabulary resolves through `graph.json` mental_model nodes + this page (FR-025); not a parallel taxonomy; no duplicate teaching of model content | Optional reference after any chapter | fundamental |
| 6 | `values.md` | 价值观：我们如何一起思考 / Values: How We Think Together | Universal-values thread: the seven canonical values with cases and reflection prompts | proposed ≤2,500 zh chars / ≤1,600 en words (Decision 33) | 1,048 / 949 | Values modeled through reasoning, not preaching (FR-009); the 7 IDs are the validator enum (`CANONICAL_VALUES`) | Optional reference | fundamental |
| 7 | `about-hello.md` | 关于 Hello / About Hello | Project identity: mission, vision, origin, who this is for, how to read, value proposition | proposed ≤3,000 zh chars / ≤2,000 en words (Decision 33) | 2,251 / 1,570 | Required H2 set per contract §2.8; no teaching content | Optional context page | vocabulary/reference |
| 8 | `faq.md` | 常见问题 / Frequently Asked Questions | Reading flow, static-book boundary (no AI tutor / no quiz), evidence labels, self-checks, feedback/errata link | proposed ≤2,500 zh chars / ≤1,600 en words (Decision 33) | 1,364 / 998 | Labeled feedback link (`反馈表单`/`feedback form`, placeholder `#feedback-form-placeholder` until published; validator-checked) | Optional reference | vocabulary/reference |
| 9 | `glossary.md` | 术语表 / Glossary | Canonical evidence terms (`已确立的事实`/`established fact`, `科学理论`/`scientific theory`, `假说`/`hypothesis`, `被证伪的伪科学`/`debunked pseudoscience`) + core method terms with stable anchors | proposed ≤3,000 zh chars / ≤2,000 en words (Decision 33) | 2,197 / 1,439 | Definitions only; every canonical term anchor must be linked from ≥1 chapter/support page (validator-checked) | Optional lookup | vocabulary/reference |

Kernel pair adjacency: pages 3–4 form the adjacent optional reference pair (FR-034; "可以随时跳进去查，但不是读任何路径的前置条件" — learning_path zh L32). No support page is a prerequisite for any path.

### 33.5 Kernel and capability entities

| Entity | zh / en | Primary home (page + heading) | Boundary | Disposition |
|---|---|---|---|---|
| 最小内核 (five invariants) / Minimal Kernel | 最小内核：五个不变量与一个成长循环 / The Minimal Kernel: Five Invariants and One Growth Loop | `world_logic.md` H3 #1 | Reading method, not a seventh path / new page / frontmatter field / parallel taxonomy; invariants are emergent-law indices (Anderson 1972), count never fitted to physics (4≠5); OS words are annotations ≤1 reader-facing use with boundary note | fundamental |
| 不变量 1 约束与流动 / Constraints and flows | same H3, numbered list | `world_logic.md` kernel list | No deployed model ID owns it; `first-principles`/`scale-thinking`/`marginal-thinking` secondarily support — not the primary home (mental_models zh L88) | fundamental |
| 不变量 2 因果与反馈 / Causality and feedback | same H3 | `world_logic.md` kernel list | Primary model link: `compounding` (7↔5 map) | fundamental |
| 不变量 3 变异与选择 / Variation and selection | same H3 | `world_logic.md` kernel list | No model ID; carried by path content (nature evolution/selection, society diffusion/path dependence) — migration gap (§33.6D) | fundamental |
| 不变量 4 能动与策略互动 / Agency and strategic interaction | same H3 | `world_logic.md` kernel list | No deployed model ID; `incentives-and-games` joins at migration (§33.6B) | fundamental |
| 不变量 5 信息、模型与意义 / Information, models, and meaning | same H3 | `world_logic.md` kernel list | Primary model links: `probabilistic-thinking`, `map-is-not-territory` (7↔5 map) | fundamental |
| 求证循环 / Verification loop (7 steps: 框定问题 → 独立建模/预测 → 行动/测试 → 外部反馈 → 内部反思与校准 → 修正模型 → 间隔重测) | same | `world_logic.md` kernel paragraph | Executed by the reader (human-in-the-loop), not software; preconditions (feedback obtainable, action reversible, low test cost) + Life-scenario substitute protocols; is-ought split (empirical → evidence protocol; normative → argument/reflective equilibrium); falsification conditions in test step (FR-032(f)) | fundamental |
| 一页纸内核检查表 / One-Page Kernel Checklist | 一页纸内核检查表 / One-Page Kernel Checklist | `world_logic.md` H3 #2 (immediately after kernel H3) | 33 shipped items (20 invariant prompts = 5×4 + 7 loop steps + 6 linked misjudgment/verification checks; hard cap 35); links out only, no re-teaching; representation-shift link may join within the ≤8 quota (contract §8.5) | vocabulary/reference (routing artifact) |
| 从内核重新发明细节 / Rediscovering Details from the Kernel | same H3 | `world_logic.md` H3 #3 | Derivability rule: formal content rediscoverable via model/assumption chains; empirical/normative linked by evidence/argument (never "intuitively derived facts") | vocabulary/reference |
| 世界的五个层次 / Five Layers of the World | 世界的五个层次 / Five Layers of the World | `world_logic.md` H2 #2 | Revisable editorial frame with evidence status; not an ontology claim | vocabulary/reference |
| 跨层机制 / Cross-Layer Mechanisms | 跨层机制 / Cross-Layer Mechanisms | `world_logic.md` H2 #3 | Every mechanism row maps to ≥1 invariant or the loop (validator-checked); rival framing required | vocabulary/reference |
| 三阶段阅读叠加 / Three-stage reading overlay | (table inside 如何使用这张地图) | `world_logic.md` (zh L80–90) | Spiral reading order (认知底座 → 世界图景 → 自我与实践), not a 3×6 matrix; 3×6 lens names remain research-only (D-N1) | vocabulary/reference |
| 六条路径作为镜片 / Six Paths as Lenses | 六条路径作为镜片 / Six Paths as Lenses | `world_logic.md` H2 #4 | Lens annotations against the kernel; current display names only | vocabulary/reference |
| 思想史脉络 / History-of-Ideas Thread | 思想史脉络 / History-of-Ideas Thread | `world_logic.md` H2 #5 | Five beats (problem → prior answer → turning point → rival → consensus/debate); prepared-mind + instructive-failure rules (FR-032(d)); ≥1 non-Western thread; no fixed canon | vocabulary/reference |
| 阅读路径与延伸阅读 / Reading Pathways and Further Reading | same | `world_logic.md` H2 #6 | Optional further reading; external links never required for understanding | vocabulary/reference |
| 局限、争论与你的位置 / Limits, Disagreements, and Your Position | same | `world_logic.md` H2 #7 | Reader-position prompt; no worldview preaching (FR-009) | vocabulary/reference |
| 独立能力地图 (8 outcomes) / Independent Capability Map | 独立能力地图 / Independent Capability Map | `independent_capability.md` H2 #1 | Eight observable outcomes mapped to sections/self-checks (FR-033(a)); worth-solving check (important/testable/durable) in framing (contract §8.5) | fundamental |
| AI 输出验证协议 / AI-Output Verification Protocol | 验证 AI 输出 / Verifying AI Outputs | `independent_capability.md` H2 #3 | Provenance, independent reproduction, verifiable-vs-unfalsifiable, stop/escalation, appropriate reliance, never model-as-ground-truth; model/simulation validity + ≥1 internal redundancy check (FR-033(c)) | fundamental |
| 六张分领域验证卡 / Six Domain Verification Cards | 分领域验证卡：数学证明 / 科学实验 / 社会因果与历史事实 / 哲学论证 / 人生日常决策 / 工程 CPU 设计 (6× H3) | `independent_capability.md` H2 #4 | Triage scope — no promise of instant expert verification of frontier proofs/CPU designs; engineering/CPU is optional extension, never a prerequisite | fundamental |
| 品味与判断 / Taste and Judgment | 品味与判断 / Taste and Judgment | `independent_capability.md` H2 #5 | Diagnostic: validity gate + exemplar comparison, never weighted score or contrarian preference | fundamental |
| 可打印清单与模板 / Printable Checklists and Templates | 可打印清单与模板 / Printable Checklists and Templates | `independent_capability.md` H2 #6 (5× H3 + briefs H3) | Artifacts only — the knowledge they route to lives elsewhere; print-friendly, safety/privacy notes | vocabulary/reference |
| 六个路径实践项目简报 / Six Path Practice Project Briefs | 路径实践项目简报：数学/思想/社会/人生/实践/自然 (6× H4) | `independent_capability.md` H2 #6 | Chapters carry ≤6-field blocks only (validator `PATH_PROJECT_HEADING`, present in all 6 path-end chapters: math/14 + 5×08); briefs ≤300 en words (validator-enforced) | vocabulary/reference |
| 边界与安全 / Limits and Safety | 边界与安全 / Limits and Safety | `independent_capability.md` H2 #7 | No runtime AI/quiz; solitary-fallback honesty | vocabulary/reference |
| 七个普世价值 / Seven canonical values | `rationality`, `integrity`, `curiosity`, `empathy`, `critical-thinking`, `long-termism`, `prudence` | `values.md` + chapter frontmatter `values` annotations (≥1 per chapter) | Cross-path thread, not a path; enum enforced (`CANONICAL_VALUES`); modeled, not preached | fundamental |

### 33.6 Model ID registry

**A. Deployed registry — the seven canonical lenses** (`scripts/validate_book.py` L251–259 `CANONICAL_MODELS`; `mental_models.md` master table zh/en L11–19; all 108 chapters' frontmatter `models` use only these seven — verified zh+en):

| Model ID | Formal/graph home | Primary teaching | Cross-path applications (dispatch entries, mental_models zh/en L63–71) | 7↔5 role | Disposition |
|---|---|---|---|---|---|
| `probabilistic-thinking` | math graph node [math/01] | math/01 + math/02 | philosophy/02–03, society/06, life/01, nature/04 | Invariant 5 + loop's independent-prediction/confidence step | fundamental |
| `compounding` | math graph node [math/03] | math/03 (+07/10/13) | society/02–03, life/04+07, common-sense/02+07, nature/01 | Invariant 2 + loop's spaced re-test / long-run iteration | fundamental (boundary notes queued T279: saturation upper bound; cycle ≠ compounding) |
| `scale-thinking` | math graph node [math/04] | math/04 (+03/05) | society/05, nature/02+04 | Loop's predict/test step (order-of-magnitude checks); secondary to invariant 1 | fundamental |
| `first-principles` | math graph node [math/09] | math/09 (+05–11) | philosophy/01+05+07, society/04+07, life/03+04, common-sense/03+04+07, nature/06+08 | Loop's frame/independent-model step; secondary to invariant 1 | fundamental (misfit tags queued T279: life/02, common-sense/07 L133) |
| `inversion` | math graph node [math/09] | math/08–09 (+14) | philosophy/03+05+06, society/03+06+07, life/01+03+05+08, common-sense/03+05+06, nature/03 | Loop's test step (counter-questions/counterexamples) | fundamental (society/03 unearned tag queued T279) |
| `map-is-not-territory` | math graph node [math/11] | math/11 (domain/assumptions) + nature/05 (extended lesson) | society/01+04–05+08, life/02+05–06+08, common-sense/01+02+04–05+08, nature/01+03, philosophy/01+06, math/02 | Invariant 5 + loop's revise step | fundamental-with-guard (see B) |
| `marginal-thinking` | math graph node [math/13] | math/12–13 | common-sense/01+06+08, life/07 | Loop's predict/test step (small-step change); secondary to invariant 1 | fundamental |

**B. Near-duplicate resolutions and boundary rules** (spec Session 2026-12-23 L130; FR-031):

1. **`feedback-loops` is the single feedback-loop model ID** (spec L130: "`feedback-loops` 作为唯一的反馈循环模型 ID（消除 `feedback-loop`）"). Deployed status: no `feedback*` model node exists in any shipped `graph.json` or `mental_models.md` (the *concept* nodes `feedback-loops`/`stocks-and-flows` live in the nature graph, owned by nature/01). Planned status: Decision 22c makes `feedback-loops` nature/01's primary at migration; the **singular `feedback-loop` appears only as a secondary model in two 22c rows** (life/04 `experiential-learning` secondaries; common-sense/06 `team-coordination` secondaries) and **must be collapsed into `feedback-loops` at migration**. Disposition: fundamental (durable + derivable from the nature/01 mechanism teaching).
2. **`metacognitive-calibration` (life) vs `epistemic-calibration` (philosophy) stay distinct.** Boundary: `metacognitive-calibration` = confidence in one's own knowledge/performance/memory (planned primary of life/01-self-knowledge-and-calibration, 22c #1; shipped nearest homes: life/06-knowledge-types-and-gaps + learning_path mastery criteria + independent_capability prediction/confidence log). `epistemic-calibration` = testimony, expertise, disagreement, epistemic justification (planned primary of philosophy/05-knowledge-and-expertise, 22c #5; shipped nearest homes: philosophy/07-scientific-method-evidence + independent_capability verification protocol). No merge; cross-link only.
3. **Verification ownership split** (spec L130, four non-competing homes): evidence theory → planned philosophy/03-evidence-and-science (shipped nearest: philosophy/07 + philosophy/02); media/information application → planned society/07-information-media-and-networks (shipped nearest: society/06 + society/05); tools/AI application → planned common-sense/07-tools-ai-and-judgment (shipped nearest: common-sense/06); protocol/triage → shipped `independent_capability.md` (domain cards). None of these is a competing "verification model" home; the protocol is an entity (§33.5), not a model ID.
4. **`map-is-not-territory` guard** (FR-031: "Metaphors … MUST NOT be primary models unless a five-part-test record is attached"): the ID is deployed as a canonical model with its formal home math/11 and extended teaching nature/05; it is a metaphor by origin, so the five-part-test record (simulation / counterfactual leverage / structural correspondence / scope-falsifiability / generativity) must be attached at the migration or the ID is demoted to Bridge/example status. Recorded here as an explicit guard; no reader-page change in this task.
5. **`incentives-and-games`** — planned/migration ID for invariant 4 (agency/strategic interaction); hooks society's incentive/institution content (society/07 planned / society institutions content shipped). Present as the eighth row of the mental_models 7↔5 map (zh/en L86) with "not yet in the deployed registry" label. **Do not mint now** (T279 instruction; hooks invariant 4 note mental_models zh L88). Disposition (planned): fundamental (incentives/games are durable + derivable from institutions content).

**C. Planned Decision 22c model vocabulary (inventory only — not deployed; each planned ID requires graph `mental_model` nodes + `mental_models.md` coverage + the five-part test at migration; near-dup collapses per B):**

| Path | Planned primary model IDs (Decision 22c, one per target module) |
|---|---|
| philosophy | `problem-framing`, `argument-anatomy`, `causal-inference`, `heuristics-and-biases`, `epistemic-calibration`, `value-pluralism`, `expected-value-and-risk`, `dichotomy-of-control` |
| society | `opportunity-cost`, `supply-and-demand`, `credit-and-time-value`, `comparative-advantage`, `collective-action`, `externalities`, `information-diffusion`, `financial-cycles` |
| life | `metacognitive-calibration`, `self-determination`, `emotion-regulation`, `experiential-learning`, `social-connection`, `eudaimonic-wellbeing`, `real-options`, `psychological-safety` |
| common-sense | `retrieval-practice`, `environment-design`, `generation-effect`, `cognitive-offloading`, `implementation-intentions`, `team-coordination`, `automation-bias`, `batna` |
| nature | `feedback-loops`, `emergence`, `energy-conservation`, `natural-selection`, `earth-system-cycles`, `network-diffusion`, `map-is-not-territory`, `tipping-points` |

Secondary model IDs (~45 named secondaries in the 22c rows, e.g., `steelmanning`, `evidence-evaluation`, `price-signals`, `stock-flow-accounting`, `game-theory`, `prebunking`, `big-five`, `habit-formation`, `implementation-intentions`, `after-action-review`, `feedback-loop`*, `scenario-planning`, `spacing`, `interleaving`, `cognitive-load`, `scientific-uncertainty`, `nature-of-science`, `hysteresis`, `resilience`, `reproduction-number`, `stocks-and-flows`) are recorded in Decision 22c rows, which remain the authority; where a secondary appears with singular `feedback-loop` it collapses per B.1. `Integration review (no new primary model)` covers the five planned order-9 review chapters and math/14.

**D. Explicit 7↔5 mapping (carries T245; `mental_models.md` `## 七模型与 5+1 内核的归属图` zh L73–88 / `## Ownership Map: Seven Models and the 5+1 Kernel` en L73–88):**

The deployed seven-model lattice and the planned 5+1 kernel **cross-cover, not supersede**: the seven-model table stays in service; the kernel is the reading spine; no model is dropped. Condensed map (full rows at the anchors above; `incentives-and-games` included as the planned eighth row):

| Model | Primary owner in 5+1 kernel | Secondary |
|---|---|---|
| `probabilistic-thinking` | Invariant 5 (information/models/meaning) | Loop: prediction + confidence calibration |
| `compounding` | Invariant 2 (causality/feedback) | Loop: spaced re-test, long-run iteration |
| `scale-thinking` | Loop: predict/test step | Invariants 1, 3 (secondary) |
| `first-principles` | Loop: frame + independent-model step | Invariants 1, 5 (secondary) |
| `inversion` | Loop: test step | Invariant 2 |
| `map-is-not-territory` | Invariant 5 | Loop: revise step |
| `marginal-thinking` | Loop: predict/test step | Invariant 1 |
| `incentives-and-games` (planned) | Invariant 4 (agency/strategic interaction) | Invariant 3 (repeated-interaction choice) |

**Invariant gaps under the deployed registry** (mental_models zh/en L88; spec Session 2026-12-24 L146): invariants 1, 3, 4 have no primary model ID today — invariant 3 is carried by path content (nature evolution/selection; society diffusion/path dependence), invariant 4 receives `incentives-and-games` at migration, and `first-principles`/`scale-thinking`/`marginal-thinking` only secondarily support invariant 1. Boundary: the seven models are thinking actions and lenses, not the invariants themselves; the kernel is a reading method, not a seventh path / new support page / frontmatter field / parallel taxonomy. The deferral sentence at mental_models zh/en L88 ("a fuller canonical Content Ownership Map … is a later editorial deliverable and does not yet exist") is satisfied by this Decision 33; updating that reader-page sentence is a later sync task (T266 edits research.md only).

### 33.7 Practice loops and checklists (one home each; no duplicate teaching)

| Loop / checklist | Canonical home | Instantiations / consumers | Boundary (no-duplicate-teaching) | Disposition |
|---|---|---|---|---|
| 求证循环 verification loop | `world_logic.md` kernel paragraph | `independent_capability.md` 实践与反馈循环; `learning_path.md` mastery criteria; chapter 实践应用 prompts; path project blocks | Single canonical wording (kernel loop); no page may define a competing loop; preconditions + substitute protocols recorded once (world_logic) | fundamental |
| 实践反馈 prompt pattern (practice-feedback in chapters) | contract §2.11 (bold `**实践反馈**` inside `## 实践应用`) | New/reshaped modules first; baseline backfill tracked separately — sampled baseline chapters (philosophy/01, nature/01) contain 0 prompts today | Never renames the heading; math integrates with 自己重新发明 instead of a competing block | vocabulary/reference (pattern; backfill pending) |
| 路径实践项目 block (path-end project block) | 6 path-end chapters: `math/14` + `philosophy|society|life|common-sense|nature/08-comprehensive-review.md` (zh+en, all present — verified) | Links to the six briefs in independent_capability | ≤6 compact fields; placed AFTER `## 小结与下一步` and BEFORE the comprehensive-review section (validator heading-prefix check); full worksheets stay on the support page | vocabulary/reference (pointer) |
| 预测与置信记录 / Prediction and confidence log | `independent_capability.md` ### 预测与置信记录 | Verification protocol step; mastery-loop confidence scoring (FR-036) | Printable artifact; no runtime tracking | vocabulary/reference |
| 错误日志 / Error log | `independent_capability.md` ### 错误日志 | Calibration loop (FR-033(a)) | Same | vocabulary/reference |
| 验证清单 / Verification checklist | `independent_capability.md` ### 验证清单 | Domain cards 1–6 | Same | vocabulary/reference |
| 项目表 / Project sheet | `independent_capability.md` ### 项目表 | Path projects | Same | vocabulary/reference |
| 范例对比表 / Exemplar comparison table | `independent_capability.md` ### 范例对比表 | Taste rubric practice | Same | vocabulary/reference |
| 掌握标准与补课方式 (mastery criteria + remediation) | `learning_path.md` ## 掌握标准与补课方式 | Per-path mastery loop (FR-029); graph-edge-based remediation routing | Criteria (own words / re-derive / new example) stated once; chapters self-check against them, not restate | fundamental |
| 阶段复习与补救 (stage review + remediation) | `learning_path.md` per-path ### 阶段复习与补救 + each path's order-5 chapter stage-review section (FR-023) | Collapsible core points + self-check + prerequisite-chain return | One mid checkpoint per path (math's single order-5 checkpoint = accepted exception, spec L129/L542) | fundamental |
| 进度清单 (progress checklists) | `learning_path.md` per-path ### 进度清单 + book-level ## 可打印进度清单 | Static Markdown checkboxes | Tracking only — never a runtime feature | vocabulary/reference |
| 知识检查 / 自己重新发明 self-checks | Every chapter (FR-017/FR-020); math format = reinvent-it-yourself | `learning_path.md` checkpoint column | Static, non-graded; model answers + confidence per FR-036 | fundamental |
| 一页纸内核检查表 / One-Page Kernel Checklist | `world_logic.md` ### 一页纸内核检查表 (33 items ≤ 35) | Kernel-first entry; SC-030 pilot usage | Links out only; no copied misjudgment taxonomy | vocabulary/reference |
| 逆向思考与检查清单 (model inversion checklist) | `mental_models.md` ## 逆向思考与检查清单 (7 items, zh/en L51–61) | Before/after each chapter | Restates the seven models as checks — teaches nothing new | vocabulary/reference |
| 三个检索钩子 / Three retrieval hooks | FR-029(b) (contract §8.5): simplest case / fundamental invariant-model instantiated / one other context | Mastery-loop criteria; Phase 31 (T270–T274) posts into chapters/graphs | Hooks reference the kernel/invariants — not a new taxonomy | vocabulary/reference (rule; in-book posting pending Phase 31) |

### 33.8 Cross-cutting progressions

| Progression | Canonical home | Boundary | Concept link |
|---|---|---|---|
| 四层进展 four-level progression (了解世界 → 认知世界 → 理解世界 → 独立判断与行动; en: Know the world → Make sense of the world → Understand the world → Independent judgment and action — validator `FOUR_LEVEL_PROGRESSION`) | `introduction.md` ## 四层进展 + `learning_path.md` ## 四层进展 (also about-hello / world_logic / independent_capability per SC-028) | Self-placement only — not a gate, not a linear prerequisite chain, no runtime UI | Kernel loop is the fourth level's engine |
| 四种入口模式 four entry modes (内核先行 / 地图先行 / 问题先行 / 线性; kernel-first / map-first / problem-first / linear) | `introduction.md` ## 如何阅读 (zh L96–105) + `learning_path.md` ## 四种入口模式 | Paths remain independently readable (FR-010); world_logic/independent_capability are jump-ins, never prerequisites | kernel-first links world_logic kernel H3; map-first links learning_path + mental_models |
| 场景 scenario verb glosses (向内生长 / 向外创造 / 安顿日常; Self-inward / Work-outward / Life-settle) | `world_logic.md` kernel paragraph (preconditions note) + glossary 场景 entry + `independent_capability.md` briefs' 在哪儿用 field | Verb phrases only — never noun labels that collide with path names (R1 rule); scenarios are permeable role containers, not mutually exclusive boxes | Loop preconditions / Life-scenario substitutes |
| FR-034 support-page order (nine pages, kernel pair adjacent) | `learning_path.md` ## 九个支持页 + `SUMMARY.md` Start Reading part | world_logic + independent_capability labeled optional jump-in references (zh L32) | §33.4 |
| 思考动作 thinking moves (先猜再验证 / 推向极端 / 找反例 / 拆假设 / 回到经验 + named representation shift) | `introduction.md` ## 发明者的工具箱 + chapter thinking-moves footers (FR-016) | Representation shift named per contract §8.5 (Phase 31 posts); five baseline moves are the book's shared vocabulary (mental_models zh L3) | Reconstruction markers FR-016 |
| Prepared-mind + instructive-failure narratives | FR-021 historical context + `world_logic.md` 思想史脉络 (contract §8.5) | No lone-genius/hero narrative; dated AI-debate anchors optional | History-of-ideas five beats |
| Hamming fundamentals admission test (durable + derivable) | FR-035 + contract §8.5; **dispositions recorded in this Decision** (§33.2–33.6) | T274 reviews rule application; no new machine gate | All Disposition columns herein |
| 知识图谱 / Mermaid rendering (per-path graph) | `graph.json` per path (12 files) + learning_path Mermaid blocks | Validator: all nodes/edges matched, acyclic prerequisites, frontmatter resolution | Concept prerequisite column herein |

### 33.9 SC-029 editorial/structural verdict (run 2026-12-26)

**Run record (canonical pipeline)**: no `mdbook serve` watcher running (checked before build); initial T266 run detected 12 broken-link errors — `src/zh/learning_path.md` and `src/en/learning_path.md` each carried six project-brief links of the form `../independent_capability.md#路径实践项目简报<路径>` / `../independent_capability.md#path-practice-project-brief-<path>` (the target pages live in the same directory, so `../` resolved to the nonexistent `src/independent_capability.md`; the brief anchors themselves exist in built HTML). The defect was fixed in the same Phase 30 wave (T265 integration: dropped the `../` prefix in the 12 links). Final re-run after T264–T269 and the fix: `mdbook build` OK → `python3 scripts/fix_book_urls.py` OK (141 HTML files normalized) → `python3 scripts/validate_book.py` → **`OK — 0 errors, 0 warnings (advisory)`**; `python3 -m unittest discover -s tests` → **81 tests OK**; `node --test tests/test_language_nav.mjs` → **12 pass / 0 fail**; `git diff --check` clean. T264's tiered SC-008 re-baseline retired the 108 reading-time advisories. The earlier T251 baseline (`OK — 0 errors, 108 warnings`) is superseded by this Phase 30 record.

Clause-by-clause (SC-029, spec.md L504):

1. **Map covers `math` + all 14 math modules** — PASS (§33.2; 14 rows with owns/prerequisite/models/boundary/disposition).
2. **All non-math chapters/modules** — PASS (§33.3; 40 rows across five path tables).
3. **All nine support pages** — PASS (§33.4; nine rows in canonical FR-034 order with reader jobs).
4. **Kernel/capability entities** — PASS (§33.5; 23 entity rows spanning both kernel pages + values thread).
5. **Every model ID incl. legacy 7 + near-duplicate resolution** — PASS (§33.6A/B/C/D: deployed 7 with formal homes and dispatch roles; `feedback-loops` single-ID resolution; calibration pair boundary; verification split; `map-is-not-territory` guard; `incentives-and-games` planned row; planned 22c vocabulary inventoried with collapse rules).
6. **Every practice loop/checklist with no duplicate teaching** — PASS (§33.7; 15 rows, each with one home; the only teaching-free duplication risk — checklist restatements — is bounded to link-out artifacts). Flagged: chapter-level 实践反馈 backfill pending (tracked separately per contract §2.11), three-retrieval-hooks posting pending Phase 31.
7. **Path display labels pairwise unique per language, validator-checked across SUMMARY Part titles / PART_LABELS / README / introduction / learning_path** — PASS (R1 fix shipped: `实践路径`/`Practice Path`; T225 validator checks in place; current run reports no label errors).
8. **Every support page has one declared reader job + explicit budget recorded in plan/contract within caps** — PARTIAL PASS, now closed to proposed-complete: kernel pair + briefs caps were already recorded and validator-enforced (plan.md D3; `SUPPORT_PAGE_BUDGETS`; run PASS); the seven baseline pages had **no recorded caps** — §33.4 records their reader jobs and proposed caps (T266 as the recording vehicle, per task instruction). Machine enforcement of the seven proposed caps is NOT added in this task; `learning_path.md` en raw size (4,997 words) exceeds its proposed cap — trim queued.
9. **Prerequisite edges express concept dependencies, not file order** — DEBT-PASS with record: math graph has 13 concept-node edges (two non-linear); the five non-math graphs are strict 01→…→08 chains — explicitly recorded as technical debt per FR-035, rework queued (T240); this map cites concept edges per row and does not treat file order as prerequisite semantics.
10. **One 初三-accessible / everyday route through kernel → world-logic → independent-capability** — PASS: kernel-first entry (introduction 内核先行) → kernel H3 uses everyday scenes (room-thermostat oscillation; roommate cleaning duty split) → everyday verification route (everyday-decision card, common-sense examples); math remains the only 初三-adjacent path with no curriculum-alignment claim (FR-015); engineering/CPU material is triage-only and never a prerequisite.
11. **Traceable question/scene → path concept → cross-path/kernel lens → practice/project → checklist/reflection without runtime UI** — PASS after the Phase 30 link fix: question entries (introduction ## 十四个来自生活的问题) → chapter concepts (graph nodes) → lens routing (mental_models dispatch + world_logic lenses) → practice (实践应用 / project blocks) → checklists (learning_path + kernel checklist) is walkable today; the 12 project-brief anchor links detected by the initial T266 run were fixed in the same wave (see run record) and the final validator run is `OK — 0 errors, 0 warnings`.
12. **No reader-facing "world OS / personal OS / life system" metaphor as new path/product/entity/complete-system claim** — PASS: the shipped reader-facing kernel expression carries its boundary note in place ("按微内核的说法（这只是紧凑性的比方，不是说本书是软件）" — world_logic zh L20); OS-metaphor alignment of philosophy/05 + common-sense/08 landed in Phase 22 (T230–T234 complete 2026-12-26); this map introduces no metaphor-named entity; canonical vocabulary (AGENTS.md) keeps OS words as annotations.
13. **Each canonical concept/model entry records its fundamentals test (durable + derivable) rather than counting vocabulary as fundamental** — PASS by construction of this Decision: every §33.2–33.6 entry carries a Disposition value under the FR-035/contract §8.5 rules; `vocabulary/reference` is used for artifacts, indexes, and planned-reshape material precisely so current vocabulary is not miscounted as fundamental; **T274 (open) reviews the dispositions**.

**Verdict: SC-029 PASSES on coverage and structure (all clauses 1–7 and 10–13), with one recorded condition**: clause 8 is satisfied at map level via proposed caps for the seven baseline support pages, while validator wiring of those caps and the `learning_path` en trim remain queued; clause 9's concept-edge rework remains queued technical debt (T240). The map itself (this Decision) is complete against every SC-029 coverage item; the final Phase 30 pipeline run is `OK — 0 errors, 0 warnings (advisory)` with `git diff --check` clean.

### 33.10 Lock and supersession

**Locked 2026-12-26 (T266)**: this Decision is the canonical Content Ownership Map for the shipped baseline. It does not mint any planned ID (`incentives-and-games`, Decision 22c vocabulary) and does not modify `mental_models.md` or any src file; the reader-page deferral sentence update and the seven proposed-cap validator wiring are queued as follow-ups (the 12 broken brief-anchor links were fixed in the Phase 30 T265 integration wave). Decision 22 remains authoritative for the 118/9 migration and planned model vocabulary; where Decision 22c uses singular `feedback-loop` as a secondary, the collapse rule in §33.6B.1 governs. Dispositions herein are first-pass; T274 (2026-12-26) reviewed §33.2–§33.7 against FR-035 + contract §8.5 and found every canonical item already carries a disposition label (`fundamental` or `vocabulary/reference`; no shipped item qualified for `sources/backlog` or `exclude`), with the label rules now stated explicitly in contract §8.5 and `docs/style-guide.md` §7.2. Not committed (T219 user gate).

## Decision 34 — Six paths, psychology and migration (2026-12-26)

### A. What belongs where (FR-005, FR-038–039)

**Decision.** Pair Math with Philosophy, Nature with Society and Life with Craft. Keep four entry modes independent of those pairs. Life 1–2 asks how predictions about oneself compare with patterns of behavior, 3–4 revisits an interpretation under stress, 5–6 compares relationships and values across life stages, and 7–8 tests a reversible choice and its consequences for others. Life 9 integrates these without requiring another path. Treat ABZ as a planning heuristic. Craft 1–9 in plan.md replaces the entire proposed common-sense sequence in 22c. Fold negotiation into Craft 7 and personal planning into Life 2/7.

**Rationale.** A reader avoiding a request for help needs to examine an interpretation. A team unable to reuse a draft needs an observable handoff test. These outcomes require different evidence even when both start with a missed deadline.

**Alternatives considered.** A separate psychology path fragments the personal sequence. A generic productivity path leaves no requirement to produce, test and revise work. Keep the shared practice headings on all paths.

Use the [Chinese edition record](https://opac.fzu.edu.cn/bookInfo_01h0667599.html) and [publisher contents](https://www.pearson.com/en-us/subject-catalog/p/psychology-core-concepts/P200000003138) for coverage only. For SC-032 compare the outcome in [Goschke and Kuhl](https://doi.org/10.1037/0278-7393.19.5.1211) (accessibility of intended actions) with the unsupported inference that preparing a backup improves outcomes. In the [review of unfinished tasks](https://www.nature.com/articles/s41599-025-05000-w), separate later recall from resuming an interrupted task. Check population, comparison and uncertainty against the source before authoring either language.

### B. How to select models (FR-031, SC-026)

**Decision.** Evaluate all six paths separately by edition. Use C1–C7 in 22a order. The sum of weights is nine, so the maximum is 27. The smallest whole score meeting the former proportion is ceil(27 × 15 / 21) = 20. A zero or a failed model test still blocks acceptance.

**Rationale.** A memorable case can illustrate a mechanism without explaining it. Test a rival on a new case. For Craft 3, compare delayed unaided production after retrieval with rereading at equal study time, then change the problem. Record errors and prior familiarity. An immediate recognition score cannot decide between them.

**Alternatives considered.** Raw tag counts cannot demonstrate transfer. An unweighted total discards the declared priority of explanation and decision leverage. Leave candidates unscored until evidence is recorded. For Nature 7 test measurement error against model misspecification, keeping the map metaphor as an illustration.

### C. How to preserve saved links (SC-031)

**Decision.** Replace 22e for these shipped files. Each row applies under both language prefixes. Keep additional destinations linked from the primary landing section.

| Old common-sense stem | Primary | Further destination or use |
|---|---|---|
| 01-balanced-life | Life 2 | Life 3 for stress |
| 02-second-brain | Craft 3 | Craft 4 for retrieving sources while drafting |
| 03-writing-to-think | Craft 4 | Compare draft and reader interpretation |
| 04-collaboration | Craft 7 | Handoff and conflict |
| 05-authenticity | Life 1 | Life 6 and Philosophy 6 for values |
| 06-tools-and-attention | Craft 3 | Craft 8 for verification |
| 07-life-systems | Life 2 | Life 7 for planning |
| 08-comprehensive-review | Craft 9 | Life 9 for personal review |
| frontier | Craft frontier | Life frontier for moved topics |

**Rationale.** Navigation resolves the active contents tree only after a page loads. A removed bookmark never reaches it. Generate relative static compatibility pages during postprocessing, outside the contents and search index. Inventory other moved chapters too, including renamed anchors. When a URL survives but its topic changes, reserve it for the old meaning and choose a distinct target slug.

**Alternatives considered.** A prefix substitution misroutes Life topics. Hosting-specific redirects cannot support local files. A second copy of a chapter creates competing canonical pages.

### D. Audit records for implementation

Keep pilot and target records separate. Use the fields and keys in [data-model §8](data-model.md). Import candidate material from 22c by topic and resolve its order against the current plan. For Society, market failures move to 3 and credit moves to 6. Earlier chapter numbers are historical. For Math, retain the 13 teaching slots and use chapter 14 for transfer. For Craft use the nine new slots. No model has passed solely by appearing in the outline.

#### Baseline inventory · T283

[Machine-readable inventory](baseline-inventory.json) pairs the actual filenames under `src/zh/` and `src/en/`. Each entry carries both titles, chapter and graph digests, assessment IDs and criteria, source lists and model tags. The revision is a SHA-256 digest of the sorted path-to-hash map for Markdown, JSON and SVG files under src. It identifies book inputs independently of the user-controlled Git checkpoint. Run `python3 scripts/audit_baseline.py` to check drift. Reassess affected rows before using `--write` to refresh.

Initial working revision `b97fed26a2106ae2052b346056f93767a9da9fbc3a5024e9ca3765fa8a2ea0e6`.

| Path | Teaching pairs | Review pairs | Paired criteria |
|---|---:|---:|---:|
| math | 13 | 1 | 16 |
| philosophy | 7 | 1 | 8 |
| nature | 7 | 1 | 8 |
| society | 7 | 1 | 8 |
| life | 7 | 1 | 8 |
| common-sense | 7 | 1 | 8 |

#### Baseline judgments · T284

Archived T219 input `50c9b1a77edcc1afc9420441aa43ec5aa7da0a0ebf3ea261bea8f6e8faa68454`. Active pre-enrollment revision `5d69619b1782a9e47fae2f01a9f39bffc0c53b1b456b689f8f6e620d886b0bfc`. Both use the same M1 items and scoring rules.

The six linked records form part of Decision 34D. Each count applies separately to zh and en. Each path also has one unscored transfer review per language. Its four lines give a new task, expected reasoning, remediation and project. These are editorial examples. Keep them out of unseen reader tests.

| Baseline path | PASS | HOLD | Teaching chapters on hold |
|---|---:|---:|---|
| [math](baseline-audit/math.md) | 13 | 0 | — |
| [philosophy](baseline-audit/philosophy.md) | 7 | 0 | — |
| [nature](baseline-audit/nature.md) | 7 | 0 | — |
| [society](baseline-audit/society.md) | 7 | 0 | — |
| [life](baseline-audit/life.md) | 7 | 0 | — |
| [common-sense](baseline-audit/common-sense.md) | 7 | 0 | — |
| Total per language | 48 | 0 | 48 assessed |

Each language link identifies the owner, path, order and slug. The heading names the primary mechanism. The paired paragraph gives its reader outcome, rival, discriminating case and failure condition. Join the file path to [the inventory](baseline-inventory.json) for graph criteria, supplementary model tags and the complete source list. The same model-level judgment is shared across equivalent translations. The two rows are linked judgments, not independent replications. The source letter rates support for the core claim only. S means strong, M moderate, C contested and N normative or practical. The number selects a source in the linked chapter, counting from one. The cases are editorial applications, not findings attributed to those authors.

Read the seven digits in §22a order. Add C2 and C3 again. The five bits record simulation, counterfactual leverage, structural correspondence, limits and generativity. Zero marks missing support in the current lesson even where an editor can propose a better example. Require at least 20/27, no zero criterion and 11111. For example, Philosophy 04 initially earned 19 despite passing the five checks. A new editing task now distinguishes the practice needed for a missed cut from the practice needed for a missing explanation. Hold all disputed items and every HOLD chapter out of the pilot. A move or merge describes future placement independently of the score. Long-term transfer is a hypothesis. This review neither replicates every cited study nor measures reader performance.

**Corrections before freezing**

- Math 06 and its frontier distinguish the named 2025 competition result from other systems. Philosophy 02 replaces a floating library count with what a checked proof can establish. See [the competition report](https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/) and [Lean kernel documentation](https://lean-lang.org/doc/reference/latest/External-Kernels/).
- Nature 01 now starts both tank problems at 10 L. After 10 and 20 minutes the two cases give 15/20 L and 22.5/35 L. Society 03 states the financing assumptions behind 25% and Society 04 restores the borrowing question. Adding 50 to both assets and liabilities leaves equity unchanged.
- Society 01 separates a function from a unique historical origin. Society 07 distinguishes shared lighting from a fish stock and tests when a rule helps cooperation. Both graph pairs now match these limits. A better criterion alone does not settle the rival cases.
- Life 06 separates articulation from independent performance using [Polanyi](https://press.uchicago.edu/ucp/books/book/chicago/T/bo6035368.html). Practice 04 tests the handoff after a meeting. Practice 06 corrects the title of [Simon’s 1971 essay](https://gwern.net/doc/design/1971-simon.pdf). These changes leave the current path names intact.

#### Seven simulated perspectives · 2026-12-26

[Seven worked simulations](pilot/simulation.md) extend the five T249 lenses with secondary and university prerequisites. A reader reported difficulty computing a derivative. That observation triggered the review. The seven hypothetical reasoning paths are editorial tests only.

Rechecked both languages against Math 01, 02, 11, 12 and 13 and their graph criteria. The revised examples preserve the assessed mechanisms, including the distinction between a tangent slope and a finite change. Chapter 12 adds a left-hand check, a counterexample and an independent inflow-rate exercise. This first pass retained the projected model scores. See the later reassessment below. The subsequent [independent task review](independent-review.md) covers the 48 teaching pairs and six review pairs. Its unit of review is the changed exercise. Placement decisions remain separate from model fit. Reader comprehension and reading load remain unmeasured. All other decisions carry forward unchanged. T219 preserves the former book, and no reader was enrolled before correction.

#### Reassessment of the 19 held pairs · 2026-12-26

The first pass recorded 29 PASS and 19 HOLD per language. Each of the 19 sections above links to the paired chapters and retains its original score, checks and a reason for the revised decision. The recalculation accepts 15 more pairs for their limited teaching outcomes. Score changes are editorial judgments. The independent self-check and SC-030 remain separate tests. No model revision changes the Math pilot materials.

At that stage four cases remained on hold. Philosophy 06 teaches fair reconstruction of an argument. Life 03 raises a question about a possible competing goal. Life 07 helps a reader inspect priorities. Practice 05 works through consent and disclosure. The four exercises alone did not earn primary model status. T285 still owns placement. No claim about a person's motive, trust or well-being follows from completing these exercises.

##### Scope of the evidence used in reassessment

| Passage | Evidence used | What remains to test |
|---|---|---|
| Philosophy 04 | [Macnamara et al., 2014](https://pubmed.ncbi.nlm.nih.gov/24986855/) synthesized studies across five domains. Practice explained different shares of performance variance. | The audio exercise tests a specific operation. The review does not isolate the cause of a particular pupil’s mistake. |
| Practice 01 | The [2025 review of time of day and performance](https://pubmed.ncbi.nlm.nih.gov/40293205/) covers healthy adults and multiple tasks. | The classroom example uses hypothetical counts. It cannot establish an optimal study hour for adolescents. |
| Practice 02 | [Karpicke and Roediger, 2008](https://pubmed.ncbi.nlm.nih.gov/18276894/) studied vocabulary learning and delayed recall. | Finding a source quickly and reasoning from memory need separate checks. Neither measure here compares software. |
| Practice 07 | [Wood and Rünger, 2016](https://pubmed.ncbi.nlm.nih.gov/26361052/) reviewed repeated behavior in recurring contexts. | An open book may prompt a start without improving completion. Compare both outcomes and note workload. |
| Life 02 | The [Ecochallenge iceberg exercise](https://ecochallenge.org/iceberg-model/) supplies the four questions. | A schedule comparison can weaken a proposed explanation. It cannot directly observe a belief. |
| Nature 05 | The [NWS glossary](https://forecast.weather.gov/glossary.php?word=probability+of+precipitation) defines the location and time window of a precipitation forecast. | A single dry outcome cannot establish calibration. Compare repeated forecasts in the same probability band. |
| Society 01 | [Federal Reserve History](https://www.federalreservehistory.org/essays/gold-convertibility-ends) documents the 1971 change. The [Bank of England](https://www.bankofengland.co.uk/explainers/how-is-money-created) describes loan-created deposits. | Neither source establishes which exchange arrangement came first in any ancient society. |

#### Four revised outcomes · 2026-12-26

The second review left 44 eligible pairs and four holds. The following replacements meet the same §22a threshold for a narrower question in each chapter. Each paired record retains both earlier scores. The original claims about motives, trust, happiness and the power of fair restatement remain unsupported as standalone predictive models.

- Philosophy 06 (21/27) uses [defeasible reasoning](https://plato.stanford.edu/entries/reasoning-defeasible/). An irrelevant gate count leaves the conclusion open. A complete count may contradict it. The exercise tests how reasons change, leaving the funding decision open.
- Life 03 (22/27) uses [COM-B](https://pmc.ncbi.nlm.nih.gov/articles/PMC3096582/). A permission change makes one action possible. File format can still prevent submission. The framework guides a comparison and cannot establish a hidden motive.
- Life 07 (20/27) draws on [Wilson et al., studies 1–3](https://pubmed.ncbi.nlm.nih.gov/10821192/). Compare forecasts for the same time and check either guess against a later report. The student exercise checks mood, without isolating the event's effect or assigning PERMA weights.
- Practice 05 (21/27) applies [Nissenbaum, section C](https://nissenbaum.tech.cornell.edu/papers/Stewardship_of_privacy.pdf#page=14). A public link can violate a private delivery promise even with the same addressee. The verdict concerns conformity to an explicit agreement. It makes no prediction about trust.

The resulting 48 editorial passes per language exclude the six transfer reviews. No editor case enters M1. No score establishes a best model for an entire field, changes the planned placement review or supplies evidence for SC-030.

#### Pre-migration review and pre-distribution errata · 2026-12-26

[Full ledger](pre-migration-review.md) covers all 54 bilingual pairs, including six transfer reviews. Previous PASS labels concern limited outcomes, not every sentence. Math 09 retained its argument criterion after repair of quantifiers, premises, causal wording and the negation in the invalid inference. Nature 01 now states measured outflow. Nature 03 compares two explanations with separate changes to available routes and signals. Both source trees, the inventory and printed revision agree. Historical T219 and the five M1 forms remain unchanged.

For the corrected baseline the editorial solver checked 65 consequences and 39 counterexamples, including exercises, pilot calculations and a separate derivative example. A solver result applies only to the translated premises. The [cross-domain review](evidence-review.md) supplements the ledger of two empirical source checks and the limits of applying them. Reassess target models independently at T285.

## Decision 34D — Candidate editorial evidence

The [chapter comparison](../../../REVIEW.md) tracks the old text, first migration and revised candidate. The [model ledger](../../../review/models.md) retains 48 choices for bounded tasks and limits five to decisions under stated values. P08 and L06 score 19 against a threshold of 20. Keep ownership open. The [walkthroughs](../../../review/transfer.md) use constructed answers, so they cannot establish reader gains, independent reconstruction or an advantage over AI assistance. SC-030 remains pending.

### Candidate reassessment after section recovery

The Phase 47 scores above describe the original tasks. The [revised ledger](../../../review/models.md) asks five narrower questions about the consequences of a stated rule, available action, observable comparison, handoff or threshold. P08 owns possible actions given the resources and permissions. L06 owns comparisons of the same wellbeing dimension across occasions. Neither predicts what people should value. Their revised editorial scores apply only to these new problems. Retain the distinction between 48 bounded choices and five conditional exercises pending independent review.

The [section index](../../../review/sections.md) records consolidation, including topic splits across paths. A working link is insufficient evidence of preserved reasoning. A future edit must separately check the claim, assumptions, intermediate steps, counterexample and an unaided task. Delayed use and handoff still require reader evidence.

### Candidate exercise review after the second attempt

The [history table](../../../review/history.md) separates retained explanations from omitted timelines and superseded examples. The [practice sheets](../../../REVIEW.md) draw from all 59 chapters in each language. They are exposed practice material. Immediate and delayed performance remain unobserved.

The local check enumerates possible choices consistent with the same two L06 observations, tests published priorities in P06, distinguishes resource feasibility in P08 from handoff coverage in L08 and applies an inclusive threshold before ranking in C06. These calculations check editorial translations of the premises. They do not independently establish the assumptions, authorial values, model optimality or learning effects. The historical records and M1 are unchanged.

### Decision 34D follow-up · distinguishing a move from a preserved argument

T335 and T336 can succeed when two sections merge but one explanatory step disappears. See the [five-section inventory](../../../review/context-diff.md) and the [case comparisons](../../../review/social-life-context.md). A missing mechanism, an unsupported inference and a different example require different dispositions. Content checks now run separately from edition fingerprints. The [53 comparisons](../../../review/models.md) are editorial. Independent evaluation remains open.

The candidate `incentives` entry dispatches to Society 05. Byline credit changes the relative reward for writing versus checking scores. Count both activities and check whether the number of matches changed. Chair rotation illustrates a change in opportunity or obligation. It does not isolate a change in motivation. The original seven lenses and five invariants keep their existing roles.

### Decision 34D · T295 paired evidence and answer checks

The [FR-039 record](../../../review/psychology.md) pairs nine teaching contexts with the Chinese and English questions, alternatives and scoring limits. The Life sequence is self-contained. The intervention for a missed cue depends on access and intention. Changing a reminder cannot make a twelve-minute walk fit a ten-minute window. A voluntary return to a file, naming the task and recalling its reasons have separate scores. The Nature question now varies the background while checking the instrument. Mathematics carries through the two possible attendance tables introduced in Philosophy. These are editorial exercises, excluded from unseen tasks and M1.

### Decision 34D · Three versions and five observations · 2026-12-28

Use the [original, early candidate and present text](../../../review/reading/README.md) together. The original supplied stories and intermediate steps. The early candidate added rival explanations, retries and tests by someone else. Keep both contributions where they serve the reader. Follow one argument across sections and both languages. A successful redirect, a word match, a citation and a valid calculation each answer a different question.

| Where the answer can change | What the reader can check | Editorial consequence |
|---|---|---|
| [M12](../../../src/zh/math/12-calculus-rates.md) | A step of −0.1 takes the secant back to the left. The change is −0.59, so the quotient is positive 5.9. The right-hand quotient is 6.1. | Keep the two finite calculations and the argument for a limit. Agreement to one decimal place alone would never establish a derivative. |
| [M13](../../../src/zh/math/13-calculus-accumulation.md) | Two readings can have identical rates inside an interval and disagree at the endpoint. Compare a constant meter with one that jumps by five there. | Supply a bound on a short added strip up to either endpoint before using the equal-increments argument. The [formal account](../../../review/proofs/README.md) checks specified hypotheses. It cannot establish which meter a person observed. |
| [P04](../../../src/en/philosophy/04-cognitive-biases.md) | Compare the [distance item in table 2](https://stanford.edu/~knutson/jdm/klein14.pdf#page=7) with the [publisher's correction](https://doi.org/10.1027/1864-9335/a000373). Sample size changes from 5,362 to 5,372. The direction survives. A separate wording task required another analysis. | Follow the correction to the affected item. Recompute or limit that conclusion before generalizing to other results. |
| [Pfr](../../../src/zh/philosophy/frontier.md) | Compare the [2019 decision study](https://pubmed.ncbi.nlm.nih.gov/31347444/) with its [2020 correction](https://journals.sagepub.com/doi/10.1177/0956797620930211). In a constructed class, 19% fewer than 100 of 200 gives 81 of 200, down 9.5 percentage points. Subtracting 19 points would give 62 of 200. | Keep the two denominators visible. The class is invented. The study involved 290 graduate students, with an outcome on a particular case. |
| [C03](../../../src/en/craft/03-learning-and-mastery.md) | In the [word-pair experiment](https://web.mit.edu/jbelcher/www/learner/retrieval.pdf#page=3) the cue was Swahili, the requested word English. After first success, continued recall practice affected a delayed cued test. [Two reviews](https://pubmed.ncbi.nlm.nih.gov/36326645/) of [mindset interventions](https://pubmed.ncbi.nlm.nih.gov/36227318/) selected different studies and subgroups. | Correct the direction of recall. Ask whether the learner can operate unfamiliar equipment separately. Preserve the distinction between the six highest-rated studies in one review and the other review’s target groups under high fidelity. |
| [Sfr](../../../src/en/society/frontier.md) | The [2025 BIS survey](https://www.bis.org/publications/cpmi-brief-14-setting-foundation-results-2025-bis-survey-tokenisation-retail-central-bank-digital.pdf) counts 82 of 104 central banks investigating one or both forms of digital money. | Distinguish ongoing work on retail and wholesale uses from issuance and everyday payment. Keep the survey year separate from the publication year. |
| [N06](../../../src/en/nature/06-networks-and-contagion.md) | Both a six-person ring and two triangles have six people with two neighbors each. If each person relays to both neighbors, one seed can reach six or three including the seed. | Specify the rule before inferring reach. Reuse the old example when evaluating what a degree distribution leaves out. The [duplicate Walker attribution](../../../review/attributions.md) was combined, while the pivot calculation and its conditions stayed. |

For the reader-facing test use the [five observations in the specification](spec.md#what-counts-as-a-successful-merge--2026-12-28). Keep the first attempt before showing an example, record what would change an answer, then let a second person use the artifact and record the first place they stop. Try a different setting later. These exposed examples support practice only. The pilot, transfer study, calculus study and independent judgments have separate evidence requirements.

### Decision 34e · Who can make a promise in a product? · 2026-12-30

The earlier C08 checked unsupported summaries well. That explains one failure after someone receives advice, but cannot by itself decide which work to delegate or who can authorize a reservation. Retain the comparison of suggestions and both earlier exercises. Use the [four functions of automation](https://www.cs.uml.edu/~holly/91.550/papers/sheridan-autonomy.pdf#page=4) to separate acquisition, analysis, choice and execution. Give every choice a recoverable consequence. The service example lets a reader shorten an exchange without promising the same machine to two people. Function allocation owns these choices, while functional decomposition in C02 defines the work even without automation.

The [UK service standard](https://www.gov.uk/service-manual/service-standard/point-2-solve-a-whole-problem) asks teams to solve a whole problem with other organizations where needed. Its [completion measure](https://www.gov.uk/service-manual/measuring-success/measuring-completion-rate) concerns started digital transactions. In this case we also count people who never get to start one, and look beyond pickup to the actual screening. The [team roles](https://www.gov.uk/service-manual/the-team/what-each-role-does-in-service-team) are guidance for a government service, not a staffing rule for a neighborhood or evidence of product demand.

Dell’Acqua et al., [Organization Science, published online June 12, 2026](https://doi.org/10.1287/orsc.2025.20702), §4.2, [Table 2](https://pubsonline.informs.org/doi/pdf/10.1287/orsc.2025.20702#page=10), note 8. Distinguish 791 workshop completers, 776 with complete data including the post-task survey, and 550 observations in the quality regression. Blinded judges scored proposals. The condition coefficients in column 1 compare each group with unaided individuals. Team plus AI minus team without AI gives 0.392 − 0.245 = 0.147 in control standard deviations using rounded values. The authors report p = 0.242 for this team contrast. It does not establish equality or a gain for all teams. No inference about launch, market demand or sales follows from quality scores. Keep this example separate from the hypothetical community record.

A simulated test can reject a faulty product rule. Actual uptake, cost, benefit and an unaided handoff need independent observations. The frozen root edition, pilot forms, research permissions, thresholds and release decision are unchanged.

### Decision 34f · What survives a change of route? · 2026-12-30

A reader coming straight from a problem may need a missing operation rather than the previous chapter. The [six route comparisons](../../../review/domains.md) give a specific alternative and a new use for each position. Follow a chapter back to the needed operation, forward to its final case and across to the other language. The 53 teaching choices and six final applications have different purposes. The [C08 comparison](../../../review/domains.md#function-allocation-trial) checks assignment of authority on two notices. The earlier four-scan question is still useful for testing unjustified advice. Its score cannot settle who may act.

In Math the same three observations permit different instantaneous velocities. Changing the next observation can distinguish *these* predictions without proving one trajectory unique. In Nature a proposed mechanism needs a measurement that might contradict it. In Philosophy let the reader assign twenty volunteers before explaining random allocation. In Society count teams separately from bookings. A waiting list triggered by cancellations cannot remedy a slot that never had a booking. In Life distinguish a team’s change in performance from its final rank. [Lorinkova et al.](https://leeds-faculty.colorado.edu/dahe7472/Lorinkova%20573.full.pdf#page=8), pp. 580, 586, describe 60 teams of five, performance in the first five rounds and improvement over the later rounds. The two invented score histories in the book illustrate the distinction. In Craft a handoff is tested by a second person trying the actual task. A message in a group chat alone does not show it arrived.

A common exercise in the [cross-path check](../../../review/domains.md#检验能否离开例题) changes the number of recipients while leaving the recorded number of pickups fixed. A useful path changes what one would measure, infer, decide or make. Forcing every lens into every example obscures which one changed the decision. These cases have been seen by the editors. Keep the [three study protocols](quickstart.md#study-editions) and the [decision to replace the live book](quickstart.md#edition-decision) distinct.

### Decision 34g · Which previous book must a rollback restore? · 2026-12-30

A local inventory had been treated as the production reference. The [public contents](https://savechina.github.io/hello-world/toc.html) point to 14 Chinese math chapters, four supporting pages, one frontier and the home page. Rebuilding the [corresponding commit](https://github.com/savechina/hello-world/blob/20daef9228efaf013813a8ef0f061a35c565580f/src/SUMMARY.md) reproduced the live root and all 133 known public files byte for byte. The remaining file in the 134-file build is the local `.nojekyll` marker. The [public inventory](../../../old/published/inventory.json) covers the files produced at that revision. It cannot detect an unknown hosted URL or guarantee that production will stay unchanged.

The 108-chapter bilingual M1 draft has its own review history, original question forms and [source fingerprint](../../../old/m1/inventory.json). Treating it as the live site missed 50 of the 294 published heading IDs. The [new links](../../../review/published-headings.json) preserve the different questions a reader might have asked. For example, the two integration bookmarks open a rectangle bound and the accuracy of a single rectangle respectively. The former introduction distinguished a thinking move, a model and an ethical choice. The current score example makes all three concrete. Keep that distinction separate from the four levels of progress.

Recover public URLs without reinstating known mistakes. The published integral chapter points readers looking for rates to chapter 7, on circles. The candidate points to chapter 12. Its section on the physical meaning of area distinguishes a finite endpoint estimate from accumulation. Check the explanation and the original address together. These editorial comparisons leave the three-manuscript passage counts unchanged in scope. Public bookmark coverage cannot decide claim preservation.

### Decision 34h · What does a shared lesson promise? · 2026-12-30

A link to Craft 08 previously advertised Chinese mathematics even on the English page. Two descriptions and two viewport declarations appeared in ordinary HTML heads. One book-wide description was presented as the subject of every page. Follow the [Open Graph description and address fields](https://ogp.me/), [page-specific descriptions](https://developers.google.com/search/docs/appearance/snippet) and [LearningResource](https://schema.org/LearningResource). Use the opening situation to invite an attempt, then identify the visible learning task separately. A link to the English Craft example now asks whether the projectionist should leave home. No answer is extracted from the exercise. A search or social service may choose its own text.

In the Chinese preview, straight double quotes around Han words could turn into two opening marks. A scan initially located 89 affected lines across 28 pages. On the input side, 109 pairs in 94 lines use this notation. Normalize paired Chinese prose at the presentation step, after assembling reader sections and before building the search index. Keep the three manuscripts, code snippets, diagrams, chapter IDs and mathematical expressions available for comparison.

A simulated interrupted index request left an unusable search control. The browser kept the failed script and mdBook saw the existing ID on reopening. Removing just that failed script makes the native action usable again. For a direct search link and a manual search, check that a retry uses the last query typed, including edits made while the download is pending. This exercise measures navigation and recovery. It cannot validate learner outcomes.

### Decision 34i · Where should a saved chapter open? · 2026-12-30

A saved filename often records a reader’s question. Two earlier chapters now share Society 06. A reader returning to interest needs to see a loan of ten and a repayment of eleven. A reader returning to bookkeeping needs the entries on both sides of a transaction. Sending both to the chapter opening would pass a check for missing pages and fail to recover either example.

Use the [reviewed sections](../../../review/sections.md) and [bilingual routes](../../../legacy.json) for this edition. These supersede the proposed starting pages in Decision 34 where the completed text differs. In particular, Life 08 examines what honesty requires. Life 07 asks whether the reader can sustain a rehearsal schedule. Craft 03 asks how to compare proofreading results within a fixed hour. A reader with a saved link to the former balanced-life chapter can choose between those last two questions. A link to an individual section keeps its own destination.

Of 41 moved pages in each language, 20 now use specific section starts in one or more destinations. The other 21 offer whole chapters or frontier pages. Check the section in context and retain the earlier text in the archive. An address that reaches an example establishes access only. Independent readers still need to check the retained premises and qualifications.
