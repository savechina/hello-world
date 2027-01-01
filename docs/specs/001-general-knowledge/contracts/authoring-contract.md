# Content Authoring Contract

**Feature**: `001-general-knowledge` | **Version**: 2.14 | **Date**: 2026-12-30

**Freshness**: `synced-to-spec: 2027-01-01`

Machine-checkable interface contract for authors and future tooling. Normative keywords: MUST, SHOULD, MAY.

**Linear reading and practice · 2027-01-01.** Use Math → Philosophy → Nature → Society → Life → Craft for linear navigation. Keep direct entry to every path. Let readers attempt each case before seeing hints or verdicts. Check every requested action against its evidence and feedback in both languages. Preserve both Craft project options under FR-033.

For every prose review apply the [SC-019 bilingual voice check](../spec.md#recurring-bilingual-voice-review) and [style handbook §4](../../../style-guide.md). Include the visible question and its feedback in the same review record.

**Changelog**
- **v2.11**: Added edition boundaries, six-path audit and outcome checks in §11.
- **v2.10 (2026-12-26)**: Phase 32 remediation — completed the §2.10 / §2.8 required-H3 enumeration with the third `world_logic.md` H3 `### 一页纸内核检查表` / `### One-Page Kernel Checklist` between the kernel H3 and the derivation H3 (FR-032(g), matching validator `WORLD_LOGIC_H3`), and spelled out the §8.5 fundamentals-test disposition labels (`fundamental` / `vocabulary/reference` / `sources/backlog` / `exclude`) recorded in Decision 33 (T274/T276). No new validator gate or budget change.
- **v2.9 (2026-12-26)**: Hamming methodology intake (spec Session 2026-12-26) — added §8.5 (representation-shift naming, fundamentals admission test, prepared-mind/failure narratives, three retrieval hooks, model/simulation validity + internal redundancy, worth-solving framing, "You get what you measure" caution) tied to FR-016/FR-021/FR-029/FR-032/FR-033/FR-035; editorial rules only, no new validator gate/frontmatter/chapter budget.
- **v2.8 (2026-12-26)**: completed the §8.3 faded-completion operationalization into the full worked example → faded completion → self-check progression per the spec 章节重建 Q&A mandate (FR-036/FR-016): a corrective answer MUST follow each reveal immediately, and the chapter-end self-check MUST carry a from-numbers chain re-walk tied to the named steps plus a model answer or self-assessment criteria and a confidence/self-score prompt; recorded the T262 zero-skip machine heuristics (numeric-first antecedent before lim/Σ/derivative/integral display formulas in math chapters; digit presence in derivation-verb self-check answers) as live advisory warnings in `scripts/validate_book.py`.
- **v2.7 (2026-12-25)**: extended §8 with §8.4 style-canon rules — pyramid × reconstruction unified structure (FR-021: SCQA opening + operational apex preview, two sanctioned section shapes, claim headings, vertical Q&A), Feynman restatement of every taught term + 初三 comprehension bar + jargon-density review (FR-024), zero-skipped-step chain continuity trio (FR-016: numeric-first, named moves, chain re-walk, tiered scope), signature-voice vs AI-slop red-lines (SC-019), and the FR-037 style-canon reading chain; operationalized worked example → faded completion (渐变完成) in §8.3 (FR-036 / spec 章节重建 Q&A); fixed the §2.11 practice-project field set (scenario verb gloss, no timebox — timebox lives on the linked brief, per FR-033); fixed the §2.11 validator overclaim (the orphan/unlisted-markdown check is queued as T224, not built); added the R1 `common-sense` display-label naming note in §1.


## Main workspace · 2026-12-30

The 59-pair edition has moved to the main `src/` tree. Use `old/m1/` for the registered 54 pairs and `old/published/` for the earlier public site. Preserve the M1 instruments and scores. The workspace move changes no learner outcome or release decision. Earlier references to a separate candidate describe the migration workspace before 2026-12-30.


## 1. File locations and naming

- Chapters MUST live at `src/<lang>/<path>/<NN>-<slug>.md`.
  - `<lang>` ∈ `{zh, en}` (extensible).
  - Use `math`, `philosophy`, `nature`, `society`, `life` and the edition-specific sixth ID below.
  - `<NN>` is a zero-padded order number (`01`, `02`, …), matching frontmatter `order`.
  - `<slug>` is lowercase ASCII kebab-case.
- **Edition boundary**: keep 实践 / Practice (`common-sense`) in the pilot through SC-030. Migrate to 创造 / Craft (`craft`) in both languages together. Apply navigation contract §5.
- Each path MUST have `src/<lang>/<path>/graph.json` (canonical; `.yml` permitted by spec) and `src/<lang>/<path>/frontier.md`.
- Supporting pages per language MUST live at: `src/<lang>/{about-hello,introduction,learning_path,faq,glossary,mental_models,values}.md` in the baseline, with the Decision 23 target set adding `world_logic.md` and `independent_capability.md` (nine total).
- Static images MUST live under `src/images/` and be referenced with relative paths (e.g., `../../images/parabola.svg`).
- `src/SUMMARY.md` MUST list every chapter, review page, frontier page, and supporting page under its language section in order. Part Titles MUST use level-1 `#` headings (`##`/`###` are ignored by mdBook); the Chinese slice uses `# 中文 · 开始阅读` and `# 中文 · 数学路径`, with README labeled `总览`.

## 2. Frontmatter

Every chapter MUST begin with YAML frontmatter conforming to `contracts/chapter-frontmatter.schema.json`. Immediately after the closing `---` delimiter, the chapter body MUST start with a visible `# H1` whose text exactly matches frontmatter `title`; `scripts/mdbook_frontmatter.py` strips the leading YAML block at build time so source metadata is never rendered to readers.

Required keys: `title`, `path`, `lang`, `difficulty`, `order`, `misconceptions` (≥1), `sources` (≥1 credible source), `prerequisites` (relative links; `[]` allowed for a first chapter), `estimated_read_minutes` (positive integer, rounded up per language), `concepts` (≥1 graph node id), `assessment_points` (≥1 graph node id), `models` (≥1), `values` (≥1 from canonical list: `rationality`, `integrity`, `curiosity`, `empathy`, `critical-thinking`, `long-termism`, `prudence`).
Conditional: `math` chapters MUST set `self_check: true`.
Optional: `cross_refs`.

Every substantive claim MUST be traceable to a credible source — cited inline (e.g., footnote/link) or listed in the chapter's `sources` frontmatter; no unsourced claims (FR-004, Constitution IV).

`frontier.md` MUST conform to `contracts/frontier-frontmatter.schema.json` (`title`, `path`, `lang`, `kind: frontier`, `as_of` ISO date, optional `reviewed_at` ISO date, `sources` ≥1, optional `historical`).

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

Both templates apply to every chapter in both languages (`zh`/`en`). The standard template does **not** replace the reconstruction elements in §8.3: non-math chapters embed those discovery elements inside the 12-section structure, and every chapter ends with a static knowledge check (§7).

### 2.3 Path metadata and review cadence (FR-022/FR-023)

- `prerequisites` MUST list prior chapter links; `estimated_read_minutes` MUST equal the SC-008 prose estimate rounded up separately per language. Run `python3 scripts/sync_reading_times.py` to align chapter text, metadata and index. Chapter sources are rendered after the body by the frontmatter preprocessor.
- `learning_path.md` MUST display each chapter's prerequisites, difficulty, estimated read time, and checkpoints aligned with learning objectives/knowledge check; include static printable progress checklists per path (FR-029).
- In the candidate, keep the branch order in [the domain review](../../../../review/domains.md), chapter prerequisites, graph edges and learning table aligned. Record the step the reader needs. Preserve the linear contents and a shorter entry by problem. Route an error back to the step that would fix it. Test both language versions of the changed case before opening the comparison. A changed primary model needs its own comparison and seven scores, even if an earlier trial remains useful for a secondary skill.
- Each path MUST include a mid-path stage review **section** at the end of the `order: 5` chapter (or closest midpoint): collapsible core points + comprehensive self-check; the order-5 chapter may be a content chapter carrying this section. The review covers chapters 1–5 and routes remediation through graph prerequisite edges.
- Count the final review within the chapter budget. Math ends at `14-comprehensive-self-check.md`. The candidate’s Craft project ends at `09-deliver-and-review.md`. The other four non-math paths end at `09-comprehensive-review.md`. Preserve the frozen edition’s original addresses.
- Both reviews use static retrieval prompts (no interactive quiz UI).

### 2.4 Knowledge graph and assessment points (FR-027)

- `graph.json` MUST conform to `contracts/graph.schema.json`.
- Nodes MUST cover `concept`, `mental_model`, and `assessment_point`; edges MUST use `prerequisite`, `related`, or `cross_path` (with `target_path`).
- Every chapter MUST reference ≥1 `concept` and ≥1 `assessment_point` resolving to this path's graph nodes; every node's `chapter` must exist.
- Each declared concept and assessment belongs to its chapter. Project prerequisite edges between distinct chapters onto the earlier chapter links in frontmatter and require the same pairs. Prerequisite edges MUST be acyclic; `cross_path` targets MUST exist in the target path graph.
- In `learning_path.md`, include one Mermaid flowchart in each path’s H2 section alongside its chapter table. Match `graph.json` (SC-022) with one statement per line. Use `n_normalized_id["label"]`, replacing punctuation in IDs with underscores. Keep source and target in order. Use `-->` for prerequisite, `-.->` for related, and `==>` for cross_path with target `n_path__n_id`. Do not rely on line order.

### 2.5 Frontier & Expert Perspective (FR-028)

- `frontier.md` (per path) MUST contain:
  - **2–3 Frontier Academic Questions**, each with consensus/dispute boundary and strongest arguments;
  - **Industry & Practice Progress** for each question (latest developments);
  - **How Experts Learn & Judge** (methods/habits/signals);
  - **Sources** and an `as_of` ISO date.
- If `as_of` is older than 12 months, the page MUST either carry `reviewed_at` (ISO date, no older than 12 months) or set `historical: true`. The validator checks this freshness rule.
- Chapters MAY link to related frontier questions.

### 2.6 Mastery loop (FR-029)

Every path MUST provide a static mastery loop:
1. chapter assessment points (frontmatter/graph);
2. stage self-test mastery criteria (explain in own words / re-derive / give an example);
3. remediation guidance mapping unmet criteria back to relevant prerequisite chapters via graph edges, then returning to the stage self-test;
4. static printable progress checklist (Markdown checkboxes) in `learning_path.md`.

No runtime tracking or AI-driven dynamic path is required in Phase 1.

### 2.7 Mental models and universal values (FR-025/FR-030/FR-031)

- Every chapter MUST list ≥1 `models` entry; all model names MUST appear in `mental_models.md` (cross-path latticework overview with cross-disciplinary connections and inversion/checklists).
- Decisions 22 and 34: each content module MUST have one primary **best-fit** model recorded in `research.md` Decision 34, with secondary models, named alternative, evidence status, scope/limits, and failure mode. “Best” means best-fit for the stated reader outcome/audience vs a named alternative; never an absolute claim about the field.
- A primary model MUST pass the five-part model test (simulation, counterfactual leverage, structural correspondence, scope/falsifiability, generativity). Facts, skills, values, and metaphors MUST NOT be labeled as primary models; metaphors (iceberg, domino, ant mill, map-is-not-territory, second brain) are examples unless they pass all five tests.
- Every model ID used in a chapter MUST resolve to a `type: "mental_model"` node in that path's graph; if reused across paths, each path graph that annotates it MUST contain a matching node. Both languages MUST have identical model-ID sets and nodes/edges.
- Every `mental_models.md` entry SHOULD document definition, what it explains/predicts, evidence status (strong/moderate/contested/normative-practical), scope, limitations/failure modes, and related chapters. Primary models used only as generic lenses without explanatory work MUST be flagged in editorial review.
- Every chapter MUST list ≥1 `values` entry from the canonical list; `values.md` MUST summarize the values themes with cases and reflection prompts.
- Values MUST be modeled through reasoning, never preached (FR-009).

### 2.8 Supporting pages (full-book; FR-025/FR-030/FR-032/FR-033/SC-005/SC-027)

Every language MUST provide all baseline supporting pages listed in §1; the Decision 23 target adds `world_logic.md` and `independent_capability.md` (nine total). In addition to `introduction.md`, `learning_path.md`, `mental_models.md`, and `values.md`:

- **`about-hello.md`** MUST contain H2 sections: `使命` / `Mission`, `愿景` / `Vision`, `来历` / `Origin`, `适合谁` / `Who This Is For`, `如何阅读` / `How to Read`, and `价值主张` / `Value Proposition`.
- **`faq.md`** MUST cover reading flow, the static-book boundary (no AI tutor, no interactive quiz), evidentiary labels, self-checks/review, feedback/errata. It MUST contain a feedback section with a Markdown link labeled `反馈表单` (zh) / `feedback form` (en). Until the external form is published, the target MUST be the explicit placeholder `#feedback-form-placeholder`; later it MUST be an external `https://` URL. The validator checks the labeled link, not the external availability.
- **`glossary.md`** MUST define the canonical evidence terms with dedicated headings and stable anchors: `已确立的事实` / `established fact`, `科学理论` / `scientific theory`, `假说` / `hypothesis`, and `被证伪的伪科学` / `debunked pseudoscience`, plus core method terms. At least one chapter or support page MUST link to each canonical term anchor.
- **`world_logic.md`** (Decision 23 target) MUST contain the H2 sections: `如何使用这张地图` / `How to Use This Map`, `世界的五个层次` / `Five Layers of the World`, `跨层机制` / `Cross-Layer Mechanisms`, `六条路径作为镜片` / `Six Paths as Lenses`, `思想史脉络` / `History-of-Ideas Thread`, `阅读路径与延伸阅读` / `Reading Pathways and Further Reading`, and `局限、争论与你的位置` / `Limits, Disagreements, and Your Position`. It MUST be a multi-lens map, not a grand unified theory or seventh path; mechanisms carry evidence status/scope/limits/failure modes and rival/contested framing; path links use path/concept anchors, not chapter numbers; history-of-ideas threads use problem → prior answer → turning point → rival → present consensus/debate with disclosed selection criteria, named omissions, ≥1 non-Western/global thread, and no fixed canon or whig/presentism/first-discoverer myth; no worldview preaching; path independence preserved. Under H2 #1, Decision 24 adds three required H3s, in order: `### 最小内核：五个不变量与一个成长循环` / `### The Minimal Kernel: Five Invariants and One Growth Loop`, then `### 一页纸内核检查表` / `### One-Page Kernel Checklist` (the FR-032(g) static checklist), then `### 从内核重新发明细节` / `### Rediscovering Details from the Kernel` (see §2.10).
- **`independent_capability.md`** (Decision 23 target) MUST contain the H2 sections: `独立能力地图` / `Independent Capability Map`, `实践与反馈循环` / `Practice and Feedback Loop`, `验证 AI 输出` / `Verifying AI Outputs`, `分领域验证卡` / `Domain Verification Cards`, `品味与判断` / `Taste and Judgment`, `可打印清单与模板` / `Printable Checklists and Templates`, and `边界与安全` / `Limits and Safety`. It MUST define eight observable outcomes mapped to sections/self-checks; the practice-feedback loop; AI-output verification protocol (provenance/citations, independent reproduction, verifiable-vs-unfalsifiable/value distinction, stop/escalation rules, appropriate reliance, never model-as-ground-truth, dated/status labels); domain cards for math proof, science experiment, social/causal + historical/factual claims, philosophy argument, life/common-sense decision, and engineering/CPU design; a diagnostic taste rubric (validity gate, exemplars, no weighted score, taste not contrarian preference); printable static checklists/templates and six path project briefs; and limits/safety/no-runtime-AI boundary.

The validator enforces page presence, required headings, glossary anchors/links, FAQ feedback link, and zh/en support-page parity (T150; Decision 23 extends checks to nine pages and the new-page H2 skeletons/link/checklist markers).

### 2.9 Six-path module value and model gate (FR-031/SC-026, Decisions 22 and 34)

- Every content module MUST have one row in `research.md` Decision 34 with: one optimal value claim; one primary best-fit model and secondary model(s); named alternative; evidence status (`strong`/`moderate`/`contested`/`normative-practical`); scope, limitations, and failure mode; baseline disposition (`keep`/`reshape`/`merge`/`move`/`retire`/`new`).
- Module value is scored on seven criteria (durable transfer; explanatory/predictive power; decision leverage; evidence status; prerequisite/threshold value; misconception remediation; cognitive-load/scope economy). A module ships only with weighted score ≥20/27, no zero criterion, and a primary model passing the five-part test.
- The five-part model test is: simulation, counterfactual leverage, structural correspondence, scope/falsifiability, generativity. A metaphor or brand name MUST NOT be the primary model; use it as an example with limits.
- FR-039 and Decision 34 govern ownership. Apply Decision 22b only where consistent. Link to the primary explanation from other paths.
- No new frontmatter fields are required. The matrix and `mental_models.md` documentation are editorial contracts; `scripts/validate_book.py` enforces structural invariants (chapter counts/order, model-node existence, documentation coverage, graph/Mermaid match, parity, reviews) but does not semantically judge “best-fit.”
- Decision 22 target structure: five non-math paths × 9 chapters per language (8 content + order-9 comprehensive review); the order-5 content chapter carries the stage-review section; total 118 chapters with math unchanged. The seven canonical values and seven existing canonical model IDs remain valid, with new domain model IDs added per Decision 22.

### 2.10 World-logic, lens, history-of-ideas, and minimal-kernel layer (FR-032/SC-027; Decisions 23/24)

- **Minimal kernel (Decision 24)**: `world_logic.md` H2 #1 MUST include three H3s in this exact order (matching validator `WORLD_LOGIC_H3`): (1) `### 最小内核：五个不变量与一个成长循环` / `### The Minimal Kernel: Five Invariants and One Growth Loop`; (2) `### 一页纸内核检查表` / `### One-Page Kernel Checklist` immediately after the kernel H3; (3) `### 从内核重新发明细节` / `### Rediscovering Details from the Kernel`. The kernel is five cross-cutting invariants — constraints/flows; causality/feedback; variation/selection; agency/strategic interaction; information/models/meaning — plus one human growth/verification loop (frame → independent model/prediction → act/test → external feedback → internal reflection/calibration → revise → spaced re-test). It is a reading method, not a grand theory, seventh path, new support page, frontmatter field, or parallel taxonomy.
- **One-Page Kernel Checklist (FR-032(g); H3 #2 above)**: the checklist MUST immediately follow the kernel H3 under H2 #1, use printable Markdown checkboxes (`- [ ]`), stay non-graded/static, and target ~27–35 durable items — 20 invariant questions (five invariants × four prompts per invariant: core question, evidence/counterexample, limit/failure mode, action/re-test), 7 loop checkboxes, and at most 8 linked misjudgment/verification checks (hard cap 35) — with every row linking out to a path/concept anchor or support page rather than re-teaching; the 80-year lifespan wording appears only as usage context, never as an 80-item requirement.
- Use the three FR-005 pairs in the target edition. Show each approved path name exactly once. Keep all entry modes independent.
- Any detail must be derivable/rediscoverable from repeated kernel application; details that cannot be re-derived are reference/backlog, not new path/chapter sprawl. Map the four supplemental invariants (physical/energy; evolution/complex systems; games/incentives; history/institutions) onto existing cross-layer mechanisms and the four capabilities (framing; falsification/inversion; cross-layer grounding; metacognition/calibration) onto the eight capability outcomes as annotations; no duplicate lists.
- `introduction.md` offers a fourth reading mode, `kernel-first`, alongside map-first/problem-first/linear, cross-linking the kernel H3; `world_logic.md` remains inside Start Reading, no new Part Title.

- Keep `world_logic.md` as a shared guide without a graph, frontier or numbered sequence.
- The page MUST frame “world operating logic” as a multi-lens map of recurring mechanisms, explicitly not a single grand theory or a summary of a specific book. Each mechanism MUST carry evidence status, scope, limitations/failure modes, and rival/contested framing (e.g., evolution/selection consensus vs emergence/complexity contested terminology vs contested macro cycles).
- The six path lenses MUST link by path/concept/anchors, not chapter numbers; they must preserve path independence (FR-010/SC-014) and avoid preaching a worldview (FR-009). Include limits, disagreements, a reader-position prompt, and optional further reading; external links must not be required for understanding.
- History-of-ideas threads MUST use five beats (problem → prior answer → turning point → rival → present consensus/debate), disclose selection criteria and omissions, include ≥1 non-Western/global thread, and avoid fixed-canon/authority treatment, whig history, presentism, and “first/discoverer” myths. Keep this editorial/spot-check rather than brittle keyword matching.
- Reuse existing mental-model/values vocabulary (`mental_models.md`, `values.md`) and reconstruction/thinking-moves vocabulary; do not create a parallel model list or a competing pedagogy.

### 2.11 Practice-feedback, AI verification, and independent taste (FR-033/SC-027; Decision 23)

- Full protocols, domain cards, checklists/templates, and six path project briefs MUST live on `independent_capability.md`; chapter/review additions are compact pointers/prompts to protect SC-008 tiered reading-time and readability budgets. No runtime AI, online service, interactive quiz/scoring, or required external tool/link.
- Every path’s final review chapter MUST include a compact `## 路径实践项目` / `## Path Practice Project` block before its closing knowledge check/self-check, displaying five compact fields as a small table — scenario 在哪儿用 (one verb gloss from 向内生长/向外创造/安顿日常, never a noun label that collides with path names), goal, deliverable, success criteria, and feedback source. Include a link in the scenario field to the full brief in `independent_capability.md#...`; timebox, AI-use rules, safety/privacy notes, and other details stay on the linked brief, not in the block (FR-033). `learning_path.md` lists the projects/checkpoints. Add after Decision 22’s order-9/final-order-9 structure (or in the same implementation wave), never against the 8-chapter baseline.
- New/reshaped content modules MUST include one compact practice-feedback prompt inside the existing `## 实践应用` / `## Practical Takeaway` (bold lead-in `**实践反馈**` / `**Practice feedback**`; do not rename the heading). Prompt pattern: independent prediction/question → small action/experiment → external feedback (person/data/test/benchmark/primary source; solitary fallback) → internal reflection (signal not truth) → revision/re-test. Baseline backfill is tracked separately; math integrates with `自己重新发明`/`Reinvent It Yourself` rather than adding a competing practice block.
- AI-output verification protocol MUST include: independent-first/spec/success criteria; decompose claims/definitions/assumptions/provenance/citations; domain checks (proof steps, units/conservation/bounds/counterexamples, experiment controls/replication, causal identification, tests/formal/differential tests/constraints); independent reproduction/tool/person/model-family; distinguish verifiable vs unfalsifiable vs value claims; stop/escalation rules; appropriate reliance (accept verified, reject unverified, know when to defer to experts); never treat another model output as ground truth. Examples carry status/date labels and no promise of instant expert verification.
- Taste is diagnostic and domain-specific: validity is a pass/fail gate; criteria include explanatory depth, simplicity/elegance, robustness/constraints, evidence quality, fit, problem framing, originality; use exemplar comparison and stated rationale, no weighted total score; taste is built through exemplars and feedback, not contrarian preference. Printable checklists/templates must be print-friendly (avoid `<details>` for worksheets) and carry safety/privacy notes.
- Chapter/review SC-008 tiered reading-time and readability budgets remain; do not duplicate full project worksheets in chapters. Editorial gates confirm static-only/no-preaching/path independence/evidence modesty. `scripts/validate_book.py` today enforces structural support-page headings/links/counts, comprehensive-review/self-check and remediation-routing presence in final review chapters, and bilingual parity — not semantic judgment of capability quality. The `## 路径实践项目` heading-presence check and the orphan/unlisted-markdown check are planned, not built: the unlisted-markdown check (flag any `.md` under `src/` that is neither listed in `SUMMARY.md` nor a canonical dir/page) is queued as T224.

## 3. Evidentiary labels and sources (FR-004)

Claims MUST be labeled as one of: **established fact**, **scientific theory**, **hypothesis**, or **debunked pseudoscience**. Consistency of terms is mandatory. The canonical Chinese terms are `已确立的事实`, `科学理论`, `假说`, and `被证伪的伪科学` (Constitution IV's broader "Speculation"/"Theories" map to `hypothesis`/`假说` and `scientific theory` respectively). Every substantive claim MUST be traceable to a cited source. Labels should be woven into natural sentences (e.g., "这在学界已是确立的事实") rather than stamped as bold prefixes with a separate "来源：" line; sources should likewise be integrated into the sentence flow. The four label terms and source traceability remain mandatory — only the presentation format is guided.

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

## 8. Style, cognitive load, and voice (FR-015/FR-016/FR-021/FR-024/FR-037/SC-019)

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

- Every chapter across all six paths and both languages applies the reconstruction methodology in §8.3; where a chapter covers quantitative, logical, or formal material, the intuition-first, no-jargon style is mandatory (FR-016, Constitution VIII).
- Narrative chapters still follow plain language and conciseness, and embed the discovery elements inside the standard template.
- Every chapter ends with the static non-graded knowledge check required by §7 / FR-020 / SC-015; only the math-specific "自己重新发明 / Reinvent It Yourself" format is conditional on the `math` path.

### 8.3 Reconstruction methodology (Burn Math Book style)

The book does NOT explain concepts to the reader. It guides the reader to DISCOVER concepts from their own experience. The difference:

- **Explanatory (OLD)**: Author presents a scenario → author explains the principle → formula appears → reader understands.
- **Reconstruction (NEW)**: Author presents a scenario → reader makes a prediction → reader's prediction is wrong or incomplete → reader discovers why → the pattern emerges → formula appears as "what you just discovered".

These elements are required in **every chapter** across all six paths and both languages (math and non-math templates alike), and are machine-enforced by `scripts/validate_book.py`:

#### Required elements in every chapter

1. **Stop-and-think blocks** (2–3 per chapter recommended; at least 2 validator-enforced): At key turning points where the reader's intuition is about to be challenged, insert a prediction prompt.

   Chinese (`zh`):
   ```markdown
   > **停下来想一想**：[Question that triggers the reader's intuition]
   > 凭直觉先答，别急着往下看。
   ```

   English (`en`):
   ```markdown
   > **Stop and Think**: [Question that triggers the reader's intuition]
   > Answer from intuition before reading on.
   ```

   These go in the opening and core-concept sections. The question MUST be answerable from the reader's own experience, not from prior specialized knowledge.

   Use a nonempty quoted bold prompt at the start of its own line. Prose reminders and fenced examples do not count. Place a standalone bold insight with its explanation after each question and before the next question or display formula. A later answer cannot fill an earlier gap. Check the reasoning separately against the [review ledger](../reconstruction-review.md).

2. **Insight naming**: After each stop-and-think block, reveal the reader's likely prediction, then the surprising fact, then name the insight.

   Chinese (`zh`): `**你刚才发现了什么**：[insight]`
   English (`en`): `**What did you just discover?** [insight]`

   ```markdown
   大多数人的直觉是...[likely prediction]。
   但实际上...[surprising fact]。

   **你刚才发现了什么**：[the insight the reader just had, stated plainly]
   ```

3. **Formula placement rule**: Formulas appear ONLY AFTER the reader has discovered the pattern through the guided questions. The formula MUST be introduced as "what you just found" (e.g. "你刚才发现的东西，用数学写下来就是：" / "What you just found, written mathematically, is:") — NOT "公式是：" / "The formula is:" or "定义是：" / "The definition is:".

4. **Anchor lines**: After each key formula (formula cluster), add one line tying it to its reconstruction path (every chapter with display formulas must have at least one; validator-enforced):

   Chinese (`zh`): `忘了这条公式，回到[具体场景]重新走一遍就行。`
   English (`en`): `If you forget this formula, walk back through [specific scene] and rebuild it.`

5. **Voice**: Use reconstruction voice — Chinese "你试试看" / "你猜猜" / "先写下一个数"; English "Try it" / "Guess first" / "Write down a number first" — NOT lecture voice ("我给你解释" / "下面介绍" / "Let me explain" / "Below we introduce"). The reader is the protagonist; the author is a guide who poses questions and reveals surprises.

6. **Thinking-moves footer**: Close by naming the thinking moves practiced in the chapter.

   Chinese (`zh`): `**这一章你练的思考动作**：[moves]`
   English (`en`): `**Thinking moves you practiced in this chapter**: [moves]`

7. **Closing self-check**: Every chapter ends with a static non-graded knowledge check (§7). Math chapters use the `## 自己重新发明` / `## Reinvent It Yourself` heading; non-math chapters use `## 知识检查` / `## Knowledge check`.

#### Worked example → faded completion → self-check (quantitative chapters; FR-036/FR-016)

Procedural/quantitative chapters — every `math` chapter and any non-math chapter carrying quantitative, logical, or formal material — MUST run the three-beat progression **worked example → faded completion → self-check** before the reader is asked to apply the chain fully independently:

1. **Worked example**: at least one fully worked example following the numeric-first chain of §8.4 — real numbers, every arithmetic step written out, calculator-checkable (FR-016 clause (a)).
2. **Faded completion (渐变完成)**: at least one **completion problem** where the numeric chain is partially blanked — the blanks progress from numeric steps toward symbolic steps, so the reader finishes the same chain with decreasing support (spec 章节重建 Q&A; Renkl/Atkinson fading). Each blank the reader fills MUST be followed immediately by the corrective answer, so a wrong completion is repaired at the reveal point, never carried into the next step.
3. **Chapter-end self-check**: the closing knowledge check (§7; `## 自己重新发明` / `## Reinvent It Yourself` for math) MUST actually contain, per the spec 章节重建 Q&A mandate and the FR-016 zero-skip clause: (a) at least one chain re-walk task that redoes the worked chain **from numbers**, with prompts tied to the named steps of §8.4 (FR-016 clause (c)); (b) a model answer or explicit self-assessment criteria (collapsible `<details>` reference points), so the reader can judge the attempt instead of self-reporting alone; and (c) a confidence/self-score prompt (e.g., “哪一步你卡住了？给自己的理解打 1–5 分” / "which step tripped you? rate your confidence 1–5"), kept static and non-graded.

Narrative, historical, empirical, and normative chapters keep the same marker slots for honest prediction/counterexample/evidence-claim checks rather than manufactured discovery (FR-036). Machine support (T262, math chapters only, advisory warnings in `scripts/validate_book.py`): a display formula using lim/Σ/derivative/integral notation MUST be preceded in its section by a numeric antecedent, and a self-check answer using a derivation verb (推导/求导/积分/极限 / derive/differentiate/integrate/limit) MUST contain at least one digit; the fading structure itself, corrective-answer placement, and the non-math tier stay editorial-review items. Chapters implement this via tasks T259/T260.

#### What this is NOT

- NOT a quiz or test — the stop-and-think blocks have no right/wrong scoring.
- NOT interactive software — everything is static Markdown.
- NOT dialogue-heavy Socratic method — questions are brief and embedded in flowing prose.
- NOT removing the 12-section standard template — for non-math chapters the reconstruction happens WITHIN the existing structure; math chapters use their dedicated reconstruction template.

### 8.4 Style canon: pyramid × reconstruction, Feynman restatement, zero-skip chains, and voice (FR-021/FR-024/FR-016/SC-019/FR-037)

Style canon note (FR-037): this spec is the sole authority for style; `docs/style-guide.md` is the derived contributor handbook and carries `synced-to-spec:` stamps; any conflict between handbook/contract and the spec is a bug and the spec wins. The reading chain is AGENTS.md → constitution → spec → style-guide → this contract.

**Pyramid × reconstruction unified structure (FR-021).** The pyramid supplies the skeleton and reconstruction the flesh; both templates (§2.2) implement it with zero rewrite of section order:

- **SCQA opening**: every chapter follows concrete scene → counter-intuitive complication → the question the scene provokes → operational apex preview. The 你会学到什么 section MUST state conclusions as capabilities the reader will be able to re-derive (a "读完你能自己重新推导出 X"-style promise) and MUST NOT reveal the derivation.
- **Two sanctioned section shapes**: argument sections (历史脉络, 核心概念 subsections, 仁言曰, 小结) MUST open with a topic sentence stating the section's claim, with supporting arguments grouped without overlap or gaps; reconstruction sections (开篇, 常见误区, 实例, 实践应用) MUST open by naming the question the section will answer and land their claim at the reveal point (你刚才发现了什么 / 正确的模型是).
- **Claim headings**: headings MUST state claims, never bare category words (e.g., "背景", "简介"). Each heading's claim raises a question the body must answer in order; 停下来想一想 sits inside that question–answer gap as the reader's own attempted answer.
- **Verification**: a conservative machine-check subset (operational apex preview present, heading-claim pattern, suspicious-first-sentence reports) plus editorial semantic review for grouping and dialogue quality; the machine subset is queued, not yet in `scripts/validate_book.py`.

**Feynman restatement and the 初三 bar (FR-024).** Every technical term kept because the term itself is the lesson MUST be followed immediately by a Feynman-style plain-language restatement — one or two jargon-free sentences saying the same thing as if telling a friend, plus an everyday example. The 你刚才发现了什么 naming line doubles as that restatement position (existing example: "利息不是'额外收费'，而是时间的价格"). Jargon density is itself an editorial-review item: untaught jargon never appears, deletable jargon gets deleted. The comprehension bar for editorial acceptance of every chapter and support page is "could a 9th grader follow this?" (初三) — the same population as the SC-030 pilot.

**Zero-skipped-step chain continuity (FR-016).** For quantitative, logical, and formal derivations:

- **Numeric-first**: every display formula MUST be preceded by at least one fully numeric worked chain — real numbers, every arithmetic step written out, calculator-checkable (e.g., a difference quotient computed from two real points, then a shrinking sequence Δx = 0.1/0.01/0.001 shown converging; a Riemann sum from real rectangle widths and heights); the symbolic form appears only after the numeric chain is complete.
- **Named moves**: each algebraic step in a derivation is explicitly named (代入/化简/约分/取极限/两边同乘…); no silent jumps; every new symbol is defined at its introduction.
- **Chain re-walk**: the chapter-end self-check MUST include at least one task that re-walks the chain from numbers, with prompts tied to the named steps.
- **Fading and floor**: the numeric chain is the floor of the worked example; faded completions fade numbers into symbols step by step (§8.3); anchor lines lead back to the numeric scene.
- **Expertise-reversal relaxation**: chapters marked review/extension may relax full scaffolding toward faded form (Kalyuga et al. 2003), never below the numeric-first floor.
- **Tiered scope**: `math` chapters require the numeric-first antecedent for EVERY display formula; non-math quantitative chapters require it only for core formulas — the 1–2 carrying the chapter's key argument — never for decorative formulas.
- **Verification**: conservative machine heuristics (numeric antecedent before lim/Σ/derivative/integral display formulas in math chapters; digit presence in derivation-verb self-check answers — advisory warnings, live in `scripts/validate_book.py` since T262) plus editorial semantic review for actually skipped steps, named-move quality, and chain re-walk task substance; the non-math tier stays editorial (§8.3).

**Signature voice vs AI-slop red-lines (SC-019, 2026-12-25 slop round).** Keep the signature voice: reconstruction "让我们" guidance, 仁言曰 teacher's voice, colloquial plain language, and self-question/self-answer. Remove AI slop: journey/puzzle aphorisms (an aphorism position keeps its actionable claim but drops mystical symmetry and empty elevation); template count leakage (stale counts such as math/14's "前八篇"); AI-vocabulary tics (e.g., "crucial" → "central"; zh "至关重要" is idiomatic and stays); title-only slug stubs (no pure-H1 `.md` stub pages under `src/`). Editorial voice review applies this boundary alongside the FR-024 prose metrics (§10).

#### Independent attempt (FR-016(d), FR-020, FR-036, SC-019)

Use the existing static self-check. Keep a guided replay and an unaided case distinct. Change a condition that affects the reasoning. Put any scaffold, key and worked correction after the attempt. Ask for confidence before opening the key. Include one observable check, a likely false step, a precise return point and a retry. Use the domain-appropriate evidence in FR-016(d). Review chapters may reuse the transfer task.

Record chapter, language, prompt location, essential reasoning, check, likely error, recovery, retry and editorial verdict. Compare the paired keys. Hold the item until a reviewer can reproduce the answer from the stated prerequisites and distinguish a tempting wrong answer. A validator pass cannot establish this. No extra heading, metadata or public scoring system is required.

### 8.5 Hamming methodology intake (FR-016/FR-021/FR-029/FR-032/FR-033/FR-035; Session 2026-12-26)

Editorial rules from 《The Art of Doing Science and Engineering》 (zero new paths/pages/frontmatter/machine gates):

- **Representation shift (FR-016)**: where a concept is clearer under a change of representation (coordinates/metric/space/symbol/scale/domain), name the shift explicitly, state what it makes easier and what it loses, and link back to the original scene. Chapter thinking-moves footers may name it alongside the five baseline moves; `world_logic.md` may add at most one linked change-of-representation check inside its existing ≤8 misjudgment quota (hard cap 35 unchanged).
- **Fundamentals admission test (FR-035)**: every concept/model/topic must pass both halves — durability (held up across time and contexts, not current vocabulary) and derivability (the rest of its home material rebuilds from it via standard methods or the kernel's invariants and loop); record one disposition label per item in the Content Ownership Map (`research.md` Decision 33): `fundamental` (passes both halves), `vocabulary/reference` (routing/reference artifact or planned-reshape material), `sources/backlog` (durable but inert), `exclude` (fashionable but underivable).
- **Prepared mind and failures (FR-021/FR-032(d))**: historical-context and history-of-ideas narratives show the preparation/prior hooks that made a discovery recognizable ("luck favors the prepared mind") and name instructive failed/superseded attempts where the record supports it; no lone-genius/hero narrative.
- **Three retrieval hooks (FR-029(b))**: each core concept carries three hooks — simplest case; the fundamental invariant/model it instantiates; one other context where the same structure appears.
- **Model/simulation validity and redundancy (FR-033(c))**: for claims from a model, simulation, or chart, check assumptions, input quality, and why the model should track reality (not authority/computing power), and require at least one internal redundancy check (conservation, bound, cross-method, independent reproduction).
- **Problem selection (FR-033(a))**: "frame the problem" includes a worth-solving check — important, testable, durable — written as self-questions, never ambition preaching.
- **Measurement caution**: "You get what you measure" — metrics can become targets; numeric gates stay paired with the four-layer acceptance chain, never replacing editorial judgment.
- **Not absorbed**: lecture-style looseness/length, graduate-level prerequisites (coding theory/filters/quantum as optional illustrations only), dated 1997 hardware/AI claims without date/status labels, insider/hero persona, fixed canon/booklists.

## 9. Path-level requirements

- 8–14 knowledge pieces per path (non-math paths 8–10; math path 14 per FR-015; review chapters count within the budget if separate; `frontier.md` does not). **Decision 22 target**: each non-math path = 9 chapters per language (8 content + `order: 9` comprehensive review); the `order: 5` content chapter carries the stage-review section; total 118 chapters.
- Reader-facing pages present plain knowledge content — MUST NOT claim 初三 curriculum alignment, name curriculum standards/textbook editions (e.g., 课标, 人教版), or include a curriculum-mapping table (FR-015; validator-enforced).
- ≥1 historical timeline per path.
- Mid-path stage review + path-end comprehensive review/self-check per path.
- Cross-references to related chapters in other paths: every chapter MUST include explicit body links to at least two chapters in different knowledge paths (SC-006/FR-008). `cross_refs` frontmatter is optional metadata; when present, its entries MUST resolve and SHOULD match those cross-path links. Graph `cross_path` edges are optional metadata and MUST resolve when present.
- Per-path `graph.json` and `frontier.md`.
- Supporting pages per language: baseline `about-hello`, `introduction`, `learning_path`, `faq`, `glossary`, `mental_models`, `values`; Decision 23 target adds `world_logic` and `independent_capability` (nine total).
- Decision 23 integration: each path’s final review has a compact `## 路径实践项目` / `## Path Practice Project` block before the closing check; new/reshaped practical-takeaway sections include a compact practice-feedback prompt; full briefs/templates live on `independent_capability.md`; no new chapter/frontmatter fields; static/printable only; path names/IDs deferred.
- Bilingual parity: `zh` and `en` paths mirror slugs, order, difficulty, prerequisites, graph node/edge IDs, frontier structure, and support-page sets.

## 10. Build invariants (testable)

Each numbered chapter must have an HTML counterpart. Within main, require the same number of visible question and explanation pairs as in the source, with visible text after each label in the same paragraph (SC-019).

| Check | Expected |
|---|---|
| Edition inputs | Run `python3 scripts/editions.py verify` from the repository root. The root contains the active book, assets, theme and scripts. Check the inputs under `old/m1/` and `old/published/` against their separate inventories. |
| `mdbook build` | exits 0 |
| Chapter frontmatter | validates against chapter JSON Schema; matches directory path/lang/order; required keys present; list fields ≥1 where required |
| `math` chapters | `self_check: true`, closing self-check section present |
| Every chapter | ≥1 misconception explanation, evidentiary labels, traceable source(s), recall hook, cognitive-template sections, **2–3 recommended (at least 2 enforced) stop-and-think blocks, insight naming, thinking-moves footer, formula anchor line when display formulas exist (zh + en markers), and a static knowledge check** |
| Each knowledge path | ≥1 historical timeline; mid-path stage review (order 5 section + remediation); path-end comprehensive review/self-check (Decision 22 target non-math order 9) |
| Cross-path links | every chapter links explicitly to ≥2 chapters in different paths; `cross_refs`/`cross_path` targets resolve in both languages |
| `graph.json` | validates against graph schema; all chapter `concepts`/`assessment_points` resolve; no dangling refs; prerequisite edges acyclic; cross-path edges valid |
| `frontier.md` | validates against frontier schema; required sections; `as_of` present; if `as_of` >12 months, `reviewed_at` ≤12 months old or `historical: true` |
| Mastery loop | assessment points, criteria, remediation routing to valid prerequisites, static progress checklist in `learning_path.md` |
| Mental models / values | every chapter has ≥1 `models`/`values`; all models/values listed in `mental_models.md` / `values.md`; every chapter `models` ID resolves to a same-path graph `mental_model` node; Decision 22 module matrix primary/secondary models match annotations; model entries document evidence/scope/limits (editorial) |
| Six-path module value/model gate | Decision 22 target: each non-math path has 9 chapters (8 content + order-9 review); every content module has a Decision 34 row with value claim, best-fit primary model, named alternative, evidence status, scope/limits, failure mode, disposition; primary model passes five-part model test (editorial); no absolute “best in field” claims |
| Supporting pages | baseline seven pages per language; Decision 23 target nine (adds `world_logic`, `independent_capability`); `about-hello` required H2 sections; FAQ feedback link label/placeholder; glossary canonical term anchors + links; zh/en parity (§2.8) |
| World-logic / history-of-ideas | `world_logic.md` required H2 skeleton/links/checklist; Decision 24 required H3 minimal kernel (5 invariants + growth loop) and derivation; FR-005 pairs cover all six paths including `math`; layers+mechanisms with evidence/limits/rival framing; six path lenses by path/concept; five-beat history threads with criteria/omissions/non-Western thread/no fixed canon; limits/position; no seventh path, preaching or path dependence; static/optional further reading |
| Reading map | Five invariants and one verification loop. The FR-005 pairs cover every target path once. No additional path or prerequisite. |
| Independent capability / AI verification / taste | `independent_capability.md` required H2 skeleton/checklists/templates; 8 outcomes mapped to self-checks; practice-feedback loop; AI verification protocol/domain cards with provenance/reproduction/stop/escalation/appropriate reliance; diagnostic taste rubric; six path project briefs; status/date labels; static/printable only; no model-as-ground-truth/instant-expert-verification claim |
| Path practice integration | every path final review has compact `## 路径实践项目` / `## Path Practice Project` before closing check; new/reshaped practical-takeaway sections have compact practice-feedback lead-in; full briefs on capability page; `learning_path.md` lists projects/checkpoints; SC-008 tier/readability budget respected; math reuses its self-check without competing practice block |
| Built HTML | no raw `$...$` / `$$...$$`; no `MathJax.js` or CDN formula script; rendered KaTeX markup present |
| Images | all referenced image paths exist and are copied |
| Mermaid | source blocks retained in Markdown; `src/assets/js/mermaid.min.js` copied to `book/assets/js/mermaid.min.js`; `assets/js/mermaid-init.js` linked and lazy-loads the runtime only on diagram pages; no external CDN |
| SUMMARY | level-1 Part Titles only; README, seven support pages, ordered chapters, and frontier listed once per language in the approved order; committed targets exist. Slice mode requires no `/en/` entries; full-book mode requires both language sections |
| Language navigation | language menu lists all supported languages with active marker; sidebar TOC dynamically replaces the rendered bilingual TOC with only the active language's sections (plus neutral root overview) while preserving mdBook active/fold/scroll/on-this-page state; switch resolves equivalent page → nearest same-path page → target-language home; root selection opens target-language home; built HTML links language-nav assets and each language home exists (`contracts/navigation-contract.md`) |
| Missing address in the candidate | Use the default `src/404.md` input outside the contents. Provide four direct book-relative links in the page body. Check the base, both languages, keyboard access and the closed and open no-script contents at 320 px. A fragment-only link would point at the book home. |
| Prose style | natural connected paragraphs (usually 2–5 sentences); no rigid ≤20-character cap or staccato fragment style; average Chinese sentence length ≥20 characters, ≤30% sentences of ≤12 characters, ≤15% sentences over 60 characters; plain-language chain of explanation; no 显然/简单/只需 or obviously/simply/just |
| Readability | ≥90% of chapters meet SC-002 (English Flesch-Kincaid Grade ≤ 12; Chinese FR-024 natural-prose metrics: mean sentence length ≥20 chars, ≤30% ≤12-char, ≤15% >60-char; formulas/tables/diagrams/code exempt); SC-019 path-level FR-024 aggregate also passes |
| Bilingual parity | zh/en mirror slugs, order, difficulty, prerequisites, graph node/edge IDs, frontier structure, and support-page sets |
| Graph render parity | rendered Mermaid graph nodes/edges match `graph.json` (SC-022) |
| Editorial gates | SC-014 (standalone paths, values, recall), SC-019 (voice/cognitive load), SC-024 (mastery routing), SC-025 (values modeled not preached) |

## 11. Editorial acceptance for the target edition

- Apply §2.9 and data-model §8 to each content chapter. In Decision 22a order calculate C1 + 2×C2 + 2×C3 + C4 + C5 + C6 + C7. Record each test separately. A review demonstrates transfer without introducing a primary model.
- For every FR-039 row, begin with a concrete choice. Ask for a prediction before naming the mechanism. Separate what happened from an interpretation and what would change it. Supply an unfamiliar case with answer criteria. Life 1–8 MUST remain understandable without following links. Do not diagnose readers or infer a trait from one action.
- Check the evidence record against the exact claim in each language. Match assumptions, units, reasoning, answer and graph criterion. Record contrary findings and uncertainty where relevant. A textbook topic list cannot substantiate an empirical claim. Keep textbook alignment out of reader prose.
- Carry one artifact through Craft 1–9. For example, have another group use a set of instructions without coaching. At chapter 5 check progress. At chapter 9 retain the self-check and project, show where the trial failed, justify a change and repeat the test. If no user is available, use unseen input or a public case with written criteria and label it independent. Keep a complete offline route without live AI, payment, signup or public release.
- Preserve 实践应用 / Practical Takeaway and 路径实践项目 / Path Practice Project across paths. A personal journal alone cannot pass Craft. A usable artifact alone cannot demonstrate the Life prediction and revised choice.

### 11.1 Delivery details for FR-018, FR-019 and FR-027

- **Formula rendering**: The `mdbook-katex` preprocessor renders `$...$` / `$$...$$` to static HTML/CSS at build time with no runtime JS or CDN; builds require the `mdbook-katex` binary. `mdbook-mathpunc` is applied to prevent line breaks between inline math and Chinese punctuation; Chinese text inside formulas uses KaTeX text mode (`\text{...}`).
- **Charts & diagrams**: Static SVG/PNG images plus `mdbook-mermaid` text diagrams (Mermaid code blocks in Markdown); no interactive charting libraries. Mermaid diagrams require client-side JavaScript to render (offline via local copied assets), while static images need no JS.
- **Knowledge graph (FR-027)**: Each path has a machine-readable graph file (JSON/YAML) with concept/model/assessment nodes and prerequisite/related/cross-path edges; chapters reference nodes via frontmatter; Mermaid diagrams render from the same data.
- Preserve inline and display formula delimiters in source only. Check the offline rendering and absence of leaked delimiters. The graph file and chapter references follow §§1–2. Use the same nodes and edges for the reader diagram.
- Run `python3 scripts/sync_reading_times.py` after chapter prose changes. Verify the three displayed or stored estimates with `python3 scripts/sync_reading_times.py --check`. SC-030 uses timed observations.

### Discovery and assessment integrity · 2026-12-27

Under FR-016 and SC-019 each structured question has one explicit insight. Use ordinary explanatory prose for subsequent steps. Keep questions out of comments, examples and collapsed answers. Check the rendered chapter as well as the source. The author checks whether the setup gives away the result and whether the inference follows. FR-027 requires a nonblank `GraphNode.criteria` for each assessment point. In project checks allow agreement, conflict and inconclusive evidence. Require an observation that can change the next decision.

## Candidate editorial contract (FR-040–043)

Keep FR-016 markers and headings. In each non-math summary, explain the model in the case, then add a chapter-specific **回忆** or **Recall** task before the knowledge check. End with a practiced thinking move. Preserve the ordered C03 card above its first attempt. If that example changes, review both translations and update its sentinel deliberately. See the [workflow](../../../../review/workflow.md) for claim records, independent review and frontier dates. The candidate harness never accepts its own output as a new baseline.

### Craft · product cases under FR-038

State a real use and a way the product could hurt or exclude someone. Have the reader choose a test and write the first version before showing the sample. Trace one request from a user's words to an outcome. Test a collision between two requests, missing data and a handoff. Ask who can change the authoritative record and how people can keep working when a tool is unavailable. Use simulated messages offline and separate artifact quality from user outcomes.

### Candidate migration checks · FR-041

Place the setup in Opening before the first quoted question. Rework an old example with the answer hidden. Record what the new case preserves or corrects and how a different explanation could fit. Compare the two languages before changing the edition digest. See the [review procedure](../../../../review/workflow.md).

### Three editions and an independent attempt · 2026-12-28

- When moving an activity, keep the operation that makes it teachable. In [C06](../../../../src/zh/craft/06-quality-and-taste.md#repeat-rows) the reader can first work by hand, find the shortest failing test, look up a missing default and fix the program. In [the next case](../../../../src/zh/faq.md#talk-log), test what the same alert can establish and write instructions someone else can try. Keep programs legible on a narrow screen and separate checks of the rule, the implementation and the learner.

- Write ongoing revisions in `src/`. Retain useful source prose by default. Check the earlier candidate for any extra case, question, misconception, transfer task or way to verify that the new text would discard. For each change point from the source argument to its bilingual destination, including a moved premise or a deliberately corrected conclusion. Preserve the reader's way to reconstruct it.
- Walk both versions of each problem with the solution closed. A reader should be able to give a first answer, state what would change it, find a mistake or limitation, and try a new case. Record any help. A title, graph, illustration, summary or caption can leak the answer. Make the independent task solvable from its own data or let the reader identify the missing data.
- A source question should give the reader a concrete operation such as checking a denominator, a corrected line or a comparison group. Provide the checkable answer, any boundary and a working way back. Keep explanations and calculations readable offline. A new source or an updated source requires reassessment before the affected page digest can be refreshed.
- Use the five-field candidate project table and keep the full-brief link within the scenario. The original pilot separately lists its link. Reuse the existing static project sheet. Separate the learner's preparation from what a tester sees. Record a solo check and an actual handoff separately.
- Compare `review/reading/`, `attempts.md`, `attributions.md` and `sources.json` against the changed chapter, either guide or a frontier, then use the [local replay](../../../../review/workflow.md). No automatic acceptance, learner tracking or runtime dependency on external services.
