---
description: "Hello World bilingual book, six-path audit and Craft migration"
---

# Tasks — Hello World bilingual book and Craft migration

**synced-to-spec: 2027-01-01**

**Input**: Design documents from `docs/specs/001-general-knowledge/`
**Prerequisites**: plan.md (required), spec.md (required), research.md (incl. Decisions 16a–16d, 17, 20), data-model.md, contracts/, quickstart.md


## Main workspace · 2026-12-30

The 59-pair edition has moved to the main `src/` tree. Use `old/m1/` for the registered 54 pairs and `old/published/` for the earlier public site. Preserve the M1 instruments and scores. The workspace move changes no learner outcome or release decision. Earlier references to a separate candidate describe the migration workspace before 2026-12-30.


## Current review status · 2027-01-01

The audit of `c5130ad` opened Phase 204/205, and [Phase 206](#phase-206) reopened 13 local tasks after the post-edit review. Local repairs T918, T925, T926, T932, T936, T938, T940–T942 and T944–T947 are complete and recorded in [Phase 206 verification](quickstart.md#phase-206--post-edit-verification-2027-01-01); [voice-review.md](voice-review.md) records the 64 linked exercise rows and 75 contextual units. The six-path order is implemented. Remaining unchecked tasks require external evidence or the T258 decision. Earlier verification results describe the tree tested then.

### Earlier review · 2026-12-30

Phases 94–192 record the assembled candidate, the bilingual comparisons, derivations and reader projects. Phases 193–198 cover the [two independent archives](../../../old/README.md), local delivery, recovery, search, incoming links and the [mdBook release procedure](quickstart.md#public-mdbook). The [edition record](quickstart.md#edition-decision) names the exact candidate and the remaining release conditions. Phase 199 promotes the complete book and its tools into the main workspace. The M1 forms remain separate. For T360, T364, T367, T374, T378, T382, T386 and T512, the completed comparisons cover the specified passages, applications and their evidence as editorial judgments. Their earlier counts describe then-open queues. Follow [the 183 original entries](../../../review/attributions.md) to the exact passages, replacements and remaining limits, including old titles and editions that could not be verified. An entire bibliography can have recorded decisions while assertions and source-text questions remain open.

| Outstanding evidence | Where it is required |
|---|---|
| First-hand, language-specific review of revised tasks, examples, 53 teaching models and six transfer chapters | T346, T350 |
| Individual assertions and primary texts beyond the documented checks, including counterevidence and original editions | T354, T358, T371 |
| Paired immediate and day-seven observations from the approved group on the frozen edition | T253, T254 |
| Separate, authorized unfamiliar-problem and calculus studies | T311, T314 |
| Replacement and publication | [T258 on HOLD](quickstart.md#edition-decision). The author requested publication only after the release conditions are met. Keep the M1 materials private. |

## Historical execution order

Use Phases 33–42 below with the existing open checkpoints. Earlier phases preserve the original work and IDs, including TR-01–08 and T069B. Dependencies govern execution across phase numbers. Feature documents below are relative to `docs/specs/001-general-knowledge/`. Source paths are repository-relative. Expand `<lang>` to both zh and en.

**MVP** — T283–T284 and T219, then T252–T254 on one frozen path. Use the active layout and aliases in `src/` while preserving the registered edition in `old/m1/`. The US7 wording study cannot alter pilot material or scoring.

## Historical delivery record

**Approved scope (2026-12-20 D5/D8/D9/D10; 14-chapter scope clarified 2026-12-20)**: the first implementation delivers the **Chinese 数学 path only** — fourteen chapters (original nine + 相似三角形/勾股定理/圆 geometry chapters + 旋转与投影 chapter + 二次 chapter; 反比例函数 woven into 11, 锐角三角函数 woven into 06), `src/zh/math/graph.json`, `src/zh/math/frontier.md`, **10** SVG charts, four Chinese support pages (`introduction`, `learning_path`, `mental_models`, `values`), slice validation, tests, and GitHub Pages workflow. Phases 1–9 (T001–T110) were completed on the 9-chapter slice; Phase 10 (post-review remediation, T111–T115), Phase 11 (14-chapter coverage expansion, T116–T128), and Phase 12 (post-analysis remediation, T129–T139) are COMPLETE (14 chapters validated, 32/32 tests, build green). T069B (repository-owner SC-019 editorial sign-off) was recorded 2026-12-20. **Full-book backlog (2026-12-20)**: Phases 13–17 (T140–T196, 57 tasks) are **complete** — the full book shipped 2026-12-20 (108 chapters, 12 graphs, 12 frontiers, seven support pages per language) — covering English translations (D9), secondary support pages (D10), the other five knowledge paths (D5), and full-book cross-path/bilingual gates. All slice task entries (101 zero-padded T001–T139 tasks plus 8 legacy review tasks TR-01–TR-08; 109 entries) are complete.

**Full-book backlog (Phases 13–17, T140–T196, complete 2026-12-20)**: English translations (D9; Phase 13), secondary support pages `about-hello`/`faq`/`glossary` (D10; Phase 14), the remaining five knowledge paths (D5; Phases 15–16), and full-book cross-path/bilingual gates (SC-006/SC-007 and the six-path/bilingual portions of SC-002/SC-020/SC-022/SC-023/SC-024/SC-025; Phase 17). These were migrated from the retired `TODOS.md` on 2026-12-20 and are **not required for the Chinese math slice checkpoint (T001–T139)**; SC-023 applies to `src/zh/math/frontier.md` only for the slice.

**Tests**: This slice uses a slice-scoped validator, fixture unit tests (26 → 28 after T112 → 14-chapter fixtures after T122 → 32 after Phase 12), and `mdbook build` as automated gates; voice/cognitive-load and reader evidence require an editorial sign-off recorded with the validation run (T069B signed off by the repository owner 2026-12-20).

**Reader-facing constraint (clarification Q5)**: content is plain knowledge content — reader pages MUST NOT include a curriculum-mapping table or claim 初三 curriculum alignment. Curriculum coverage is an author-internal completeness target only (FR-015).

**Multilingual navigation (2026-12-20)**: Phases 18–19 (T197–T210) add the clarified FR-011/SC-007/US6 language menu + dynamic TOC replacement; they follow the completed full-book phases.

**Review-queue consolidated phases (2026-12-25, Phases 20–32, T211–T282; T211–T218 complete 2026-12-25; T220–T229 complete 2026-12-26 (Phase 21); T230–T234, T235–T248, T249–T251, T259–T282 complete 2026-12-26 (Phases 22, 23, 24, 25, 26, 29, 30, 31, 32); T219 commit gate and T252/T255–T257 complete; T253–T254 and T258 externally pending)**: consolidate every open remediation queue into one dependency-ordered list — CEO review 2026-12-24 (docs sync, commit gate, T211+ regeneration, measured reading time, intro rewrite, SC-030 protocol, 118/9 migration), Eng review (R1 label fix, label checks, metaphor alignment, common-sense/04 retitle, ID-rename fold), Devex DX review (validator error contract, break-it-on-purpose example §4.5, freshness guard, docs-sync extension, crash-safety, upgrade runbook), slop-removal round (model-tag linkage, concept-edge rework), the writing-style clarify round (docs/style-guide.md per FR-037, AGENTS.md constitution chain, pyramid editorial pass + validator advisory subset, AI-proof anchors + frontier updates, five-lens persona review, per-content acceptance with the 初三 comprehension bar), and the derivation-chain clarify round (zero-skipped-step rule in FR-016; Phase 29 retrofit). D11 implement order: sync (Phase 20) → commit (T219, user gate) → validator patches (Phase 21) → content passes (Phases 22–24, with Phase 29 riding the Phase 22 wave — same chapter files, one editorial pass) → US7 kernel layer (Phase 25) → persona review + eng re-review (Phase 26) → SC-030 pilot (Phase 27) → 118/9 migration + rename (Phase 28).

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel when files are disjoint.
- **[Story]**: US1–US6 follow spec.md (US6 = multilingual navigation, Phases 18–19); US7 = kernel & independent-capability layer (FR-031–036, Phase 25); legacy review tasks TR-01–TR-08 are complete.
- All paths are relative to the repository root.

## Shared Authoring Rules (all chapter tasks)

Every chapter must follow `docs/specs/001-general-knowledge/contracts/authoring-contract.md` and `contracts/chapter-frontmatter.schema.json`:
- Required frontmatter: `title`, `path`, `lang`, `difficulty`, `order`, `misconceptions` (≥1), `sources` (≥1), `prerequisites` links (`[]` only for chapter 01), `estimated_read_minutes` 1–5, `concepts` (≥1), `assessment_points` (≥1), `models` (≥1), `values` (≥1 canonical slug), `self_check: true` for math.
- Math chapters follow the "reinvent from intuition" template (Constitution VIII Reconstruction Pedagogy): 2–3 recommended (at least 2 enforced) 停下来想一想 blocks, insight naming (`你刚才发现了什么`), formula introduced as "what you just found" + anchor line (忘了…重新走一遍), recall hook, evidentiary label, traceable source, misconception explanation, and close with `## 自己重新发明` plus collapsible reference points and the thinking-moves footer. English math chapters use the English reconstruction markers defined by T140. Implement against `data-model.md` §2 (`Chapter.*`, `Misconception.*`, `Source.*`, `Concept.*`, `KnowledgeCheck.*`, `Formula.*`, `ChartDiagram.*`).
- Non-math chapters (Phases 15–16) follow the standard cognitive-science template (FR-021): 本章适合谁 / 你会学到什么 / 前置要求、路径位置与预计阅读时间 / 开篇引语/故事 / 历史脉络 (with timeline) / 核心概念 / 常见误区 / 实例与图表 / 仁言曰 / 实践应用 / 小结与下一步 / 静态知识检查. Every chapter (all six paths, both languages) also embeds the reconstruction discovery elements (FR-016/Constitution VIII): 2–3 recommended (at least 2 enforced) stop-and-think blocks, insight naming, thinking-moves footer, and a formula anchor line when display formulas exist; Chinese chapters use the zh markers and English chapters use the en markers from T140/Decision 18a. Every chapter ends with a static knowledge check (FR-020/SC-015; non-math: 知识检查 / Knowledge check).
- After Phase 11 renumbering (math): the **order-5 chapter** (05-similar-triangles) carries the mid-path `阶段复习` section with collapsible core points, comprehensive self-check, mastery criteria, and remediation routing; the **order-14 chapter** (14-comprehensive-self-check) is the path-end comprehensive review/self-check with remediation routing. The five remaining paths follow the same review cadence: a stage review section in the order-5 chapter and a path-end comprehensive review chapter within the 8–10-piece budget (FR-023).
- Reader pages present plain knowledge content — no curriculum-mapping table, no 初三 curriculum-alignment claims; curriculum coverage is an author-internal target only.
- No interactive quiz/scoring UI, no runtime AI, no external CDN, no copied passages/structure from 《烧掉数学书，重新发明数学》.
- Every chapter also needs an evidentiary label near each substantive claim, traceable sources (FR-004), ≥1 historical timeline per path (SC-003), cross-references to ≥2 chapters in other paths (SC-006), and models/values listed in the path graph and support pages (FR-025/FR-030).

### Locked Chinese Math Path Outline (14 pieces, 14-chapter scope clarified 2026-12-20)

> **Note**: Orders 01–04 retain their existing file names and content. New: 05 相似, 06 勾股, 07 圆, 08 旋转与投影, 10 二次. Existing 05–09 renumber to 09, 11, 12, 13, 14. 反比例函数 is a section in 11 函数建模; 锐角三角函数 is a closing section in 06 勾股. The existing files must be renamed and internal prerequisites/cross-references updated during implementation.

| Order | File | Difficulty | Required content/visual |
|---|---|---|---|
| 1 | `src/zh/math/01-probability-intuition.md` | foundational | probability intuition; Mermaid `timeline`; `probability-frequency.svg` |
| 2 | `src/zh/math/02-statistics-judgment.md` | foundational | mean/spread, base rates, small-sample pitfalls; formulas |
| 3 | `src/zh/math/03-exponential-growth.md` | intermediate | exponential vs linear; `$y=a(1+r)^t$`; `exponential-growth.svg` |
| 4 | `src/zh/math/04-logarithms.md` | intermediate | logs as inverse; log laws; `log-scale.svg` |
| 5 | `src/zh/math/05-similar-triangles.md` | intermediate | **NEW** similar triangles, proportion, Thales shadow-measuring; `similar-triangles.svg`; includes `阶段复习` (order-5 gate) |
| 6 | `src/zh/math/06-pythagorean-theorem.md` | intermediate | **NEW** Pythagorean theorem, distance, spatial intuition; `pythagorean-squares.svg`; **+ 锐角三角函数 "角与比" closing section** |
| 7 | `src/zh/math/07-circles.md` | intermediate | **NEW** circles, π, arc length, sector area, tangent; `circle-pi.svg` |
| 8 | `src/zh/math/08-rotation-projection.md` | intermediate | **NEW** 旋转 (rotation/central symmetry) + 投影与视图 (parallel/central projection, three views); `rotation-projection.svg` |
| 9 | `src/zh/math/09-logic-argumentation.md` | intermediate | logic, proof, counterexample; symbolic notation (renamed from 05) |
| 10 | `src/zh/math/10-quadratic-families.md` | intermediate | **NEW** 二次根式 + 一元二次方程 + 二次函数; `quadratic-parabola.svg` |
| 11 | `src/zh/math/11-functions-modeling.md` | intermediate | functions as models; domain/assumptions (renamed from 06); **+ 反比例函数 section** |
| 12 | `src/zh/math/12-calculus-rates.md` | advanced | derivative intuition; Mermaid timeline; `derivative-slope.svg` (renamed from 07) |
| 13 | `src/zh/math/13-calculus-accumulation.md` | advanced | accumulation/area intuition; `area-under-curve.svg` (renamed from 08) |
| 14 | `src/zh/math/14-comprehensive-self-check.md` | advanced | path-end comprehensive review; remediation; own self-check; `self_check: true` (renamed from 09) |

**Narrative arc (5 acts)**:
- Act 1 (01–02): 概率与统计 — living with uncertainty
- Act 2 (03–04): 指数与对数 — counter-intuitive growth and its inverse
- Act 3 (05–08): 几何直觉 — similar triangles, Pythagorean theorem, circles, rotation & projection (space and shape)
- Act 4 (09–11): 论证与建模 — logic, quadratic families, functions & modeling (incl. inverse proportion)
- Act 5 (12–14): 微积分与整合 — change, accumulation, synthesis

**New chapter / weave connections to existing path**:
- 05 相似 → 04 对数/尺度思维 (ratio and scale)
- 06 勾股 (+锐角三角函数) → 11 函数 (distance), 12 导数 (tangent slope)
- 07 圆 → 13 积分 (circle area as accumulation of infinitesimal rings)
- 08 旋转与投影 → 07 圆 (rotational symmetry), 05 相似 (projection/位似)
- 10 二次 → 11 函数建模 (model family), 12 导数 (parabola slope)
- 11 反比例函数 section → 04 对数/尺度思维 (contrast: constant product vs constant ratio)

---

## Phase 1: Setup (Shared Infrastructure)

- [X] T001 Install and verify mdBook 0.5.4, `mdbook-katex` 0.10.0, `mdbook-mermaid` 0.17.1, `mdbook-mathpunc` 0.2.0, PyYAML 6.x, and jsonschema 4.x. (`book.toml`)
- [X] T002 [P] Vendor self-hosted KaTeX 0.16.4 CSS/fonts under `assets/css/katex.min.css` and `src/assets/css/fonts/` (fonts under `src/` so mdBook copies them into `book/assets/css/fonts/`).
- [X] T003 [P] Install local Mermaid assets: runtime at `src/assets/js/mermaid.min.js` (copied into `book/assets/js/`) and lazy init at `assets/js/mermaid-init.js`.
- [X] T004 Configure `book.toml`: `[preprocessor.mathpunc] before = ["katex"]`, `[preprocessor.katex]` (`no-css = true`, `throw-on-error = true`), `[preprocessor.mermaid]`, self-hosted KaTeX CSS + local Mermaid JS + existing lang-switch assets.
- [X] T005 Create `src/zh/math/`, `src/zh/` support-page targets, and `src/images/`.

**Checkpoint**: toolchain/assets/config ready; `mdbook build` can resolve all preprocessors.

## Phase 2: Foundational (Blocking Prerequisites)

- [X] T006 Implement slice-scoped `scripts/validate_book.py` with explicit error messages and frontmatter/graph/frontier schema checks using PyYAML + jsonschema.
- [X] T007 Add validator content/integrity checks: path/lang/order, required headings, misconceptions, evidentiary labels, source traceability, recall hook, self-check, Stage Review, comprehensive review, timeline, graph integrity/acyclicity, frontier sections/staleness, support pages, SUMMARY, README, local links/images, formula delimiters, FR-024 metrics.
- [X] T008 Add post-build HTML checks: no raw `$...$`, no MathJax/remote script or CDN, pre-rendered KaTeX markup, referenced images copied, local Mermaid assets referenced.
- [X] T009 Run baseline `mdbook build` after content is present and fix preprocessor/asset path issues.

**Checkpoint**: validator and build pipeline operational.

## Phase 3: User Story 1 (P1) — Chinese Math Path and Core Pages

### Static chart assets

- [X] T010 [P] [US1] Create `src/images/probability-frequency.svg`.
- [X] T011 [P] [US1] Create `src/images/exponential-growth.svg`.
- [X] T012 [P] [US1] Create `src/images/log-scale.svg`.
- [X] T013 [P] [US1] Create `src/images/derivative-slope.svg`.
- [X] T014 [P] [US1] Create `src/images/area-under-curve.svg`.

### Chinese math chapters

- [X] T015 [P] [US1] Author `src/zh/math/01-probability-intuition.md`.
- [X] T016 [P] [US1] Author `src/zh/math/02-statistics-judgment.md`.
- [X] T017 [P] [US1] Author `src/zh/math/03-exponential-growth.md`.
- [X] T018 [P] [US1] Author `src/zh/math/04-logarithms.md`.
- [X] T019 [P] [US1] Author `src/zh/math/05-logic-argumentation.md` (incl. Stage Review).
- [X] T020 [P] [US1] Author `src/zh/math/06-functions-modeling.md`.
- [X] T021 [P] [US1] Author `src/zh/math/07-calculus-rates.md`.
- [X] T022 [P] [US1] Author `src/zh/math/08-calculus-accumulation.md`.
- [X] T023 [P] [US1] Author `src/zh/math/09-comprehensive-self-check.md`.

### Path metadata and support pages

- [X] T033 [US1] Create `src/zh/math/graph.json` covering all chapter concepts, mental models, and assessment points with acyclic prerequisite/related edges.
- [X] T034 [P] [US1] Create `src/zh/math/frontier.md` with valid frontier frontmatter, 3 questions, industry progress, expert learning, sources, and `as_of`.
- [X] T051 [P] [US1] Create `src/zh/introduction.md` with reading guide, path map, static AI-era loop, and factual-claims guide.
- [X] T052 [P] [US1] Create `src/zh/values.md` covering all seven canonical values with cases and reflection prompts.
- [X] T053 [US1] Audit `values` frontmatter in `src/zh/math/*.md` against `values.md`.
- [X] T054 [P] [US1] Update `src/README.md` for the Chinese-only slice with no `/en/` links.
- [X] T055 [US1] Rewrite `src/SUMMARY.md` with the four Chinese support pages, nine math chapters in order, and math `frontier.md`; remove placeholder chapters.
- [X] T056 [US1] Run `mdbook build` and `python3 scripts/validate_book.py`; fix chapter/schema/template/graph/frontier/render errors until green.

## Phase 4: User Story 2 (P2) — Facts, Evidence, and Misconceptions

- [X] T058 [P] [US2] Audit evidentiary labels, inline source references, and misconception explanations across `src/zh/math/*.md`; fix gaps.
- [X] T061 [US2] Re-run `python3 scripts/validate_book.py` and `mdbook build`; confirm each chapter has ≥1 label, source, and misconception explanation.

## Phase 5: User Story 3 (P3) — Models and Navigation

- [X] T062 [US3] Create `src/zh/mental_models.md` covering every model used by chapters, cross-disciplinary notes, and inversion/checklists.
- [X] T063 [US3] Audit `models` frontmatter in `src/zh/math/*.md` and align with `src/zh/mental_models.md` (cross-path links are deferred to the full-book phase).
- [X] T067 [US3] Link `mental_models.md` from `src/SUMMARY.md` and `src/zh/introduction.md`.
- [X] T068 [US3] Run slice-scoped validator and build; confirm all models are covered and slice links resolve. (`scripts/validate_book.py`)

## Phase 6: User Story 4 (P4) — Reading Experience and Voice

- [X] T069 [P] [US4] Editorial style/cognitive-load pass on `src/zh/math/*.md`: short sentences, short paragraphs, encouraging voice, no forbidden words; remove filler.
- [X] T075 [US4] Record Chinese FR-024 mechanical readability metrics from the validator; run English Flesch-Kincaid only when English chapters exist (deferred by D9). (`quickstart.md`)
- [X] T069B [US4] Obtain and record the repository owner's editorial sign-off for SC-019 voice/cognitive-load review (signed off 2026-12-20). (`quickstart.md`)
- [X] T089 [P] [US4] Add `scripts/mdbook_frontmatter.py`; register `[preprocessor.frontmatter]` before mathpunc so build-time chapters never show raw YAML metadata while source frontmatter stays intact.
- [X] T090 [P] [US4] Add `assets/css/reader-theme.css` for warm paper reader typography, H1 chapter titles, opening-story lede, `仁言曰` callout, recall/self-check cards, tables and charts.
- [X] T091 [P] [US4] Add `theme/pagetoc.css` + `theme/pagetoc.js` and register them in `book.toml`: right-side sticky page TOC at >=1440px, hidden below, linked-heading active state.
- [X] T092 [P] [US4] Adopt hello-rust-inspired mdBook config improvements: `theme/head.hbs` SEO metadata (no analytics/CDNs), repository URL + `fab-github` icon, move KaTeX fonts to `src/assets/css/fonts/` so mdBook copies them, add `scripts/fix_book_urls.py` and workflow step.
- [X] T093 [US4] Extend `scripts/validate_book.py` and `tests/test_validate_book.py` for YAML frontmatter leaks, chapter H1/title match, custom theme, page TOC assets, canonical .md URLs, KaTeX font assets and external-resource rules.
- [X] T094 [P] [US4] Revise all nine Chinese math chapters: visible H1, authorial first-person/self-questioning voice, plain-language first-use term explanations, examples before abstraction; keep required headings, formulas, evidence labels, sources, timelines and self-checks.
- [X] T095 [US4] Update quickstart, authoring contract, data model, design doc and AGENTS for frontmatter handling, custom reader UI, page TOC, fonts and docs/specs layout.
- [X] T096 [US4] Fix `book.toml`: add `site-url = "/hello-world/"`, set `no-section-label = true`, order `frontmatter` before `mathpunc`/`mermaid` and `mermaid` before `mathpunc`, and remove eager `mermaid.min.js` from `additional-js`.
- [X] T097 [US4] Rewrite `src/SUMMARY.md` with level-1 Part Titles (`中文 · 开始阅读`, `中文 · 数学路径`) and label README `总览`; keep all 15 targets in approved order.
- [X] T098 [US4] Move Mermaid runtime to `src/assets/js/mermaid.min.js`; make `assets/js/mermaid-init.js` lazy-load it only on pages with diagrams.
- [X] T099 [US4] Extend `scripts/validate_book.py` and `tests/test_validate_book.py` for SUMMARY Part Titles/order/duplicates, 404 `<base href="/hello-world/">`, and lazy Mermaid init/runtime checks (25 tests).
- [X] T100 [US4] Update quickstart/contract/design/AGENTS, rebuild in a clean output dir, and verify sidebar Part Titles, no auto-numbers, lazy Mermaid, 404 base and right-side page TOC in Playwright.
- [X] T101 [US4] Revise FR-024/SC-019 in `spec.md`, `authoring-contract.md`, `plan.md`, `research.md`, and design doc: retire the rigid Chinese ≤20-character cap; require natural plain-language paragraphs, causal explanation, concrete examples, no performative intimacy or empty slogans.
- [X] T102 [US4] Rewrite all nine math chapters (`src/zh/math/01`–`09`) in the approved pilot's natural plain-Chinese voice while preserving frontmatter, required sections, formulas, sources, timelines, images, stage reviews and self-checks.
- [X] T103 [US4] Rewrite `src/zh/math/frontier.md`, `src/zh/introduction.md`, `src/zh/learning_path.md`, `src/zh/mental_models.md`, `src/zh/values.md`, and `src/README.md` in natural plain language while preserving required links, tables, model IDs, value keys, checklists, Mermaid diagrams and frontier sources.
- [X] T104 [US4] Replace the old >20-character readability ratio in `scripts/validate_book.py` with FR-024 natural-prose metrics (mean sentence length, ≤12-char short ratio, >60-char long ratio) and add a fragmented-prose warning test (26 tests).
- [X] T105 [US4] Update AGENTS/quickstart verification metrics; run validator, tests, clean build, and confirm rewritten pages follow the natural-prose thresholds with no warnings.

## Phase 7: User Story 5 (P5) — Multi-Level Learning Paths and Mastery Loop

- [X] T076 [US5] Verify chapter `difficulty` values match the locked outline and progression. (`src/zh/math/`)
- [X] T077 [P] [US5] Create `src/zh/learning_path.md` with prerequisites, difficulty, estimated read time, checkpoints, Mermaid graph, mastery criteria, remediation routing, and printable checklist.
- [X] T079 [US5] Ensure Stage Review (05) and path-end review (09) include mastery criteria and prerequisite-based remediation routing. (`src/zh/math/`)
- [X] T081 [US5] Link `learning_path.md` from `src/SUMMARY.md` and `src/zh/introduction.md`.
- [X] T082 [US5] Run validator and build; confirm mastery-loop artifacts and links resolve. (`scripts/validate_book.py`)

## Phase 8: Polish, Deployment, and Review Remediation

- [X] T084 [P] Offline/static verification: build `book/`, confirm formulas pre-rendered, local KaTeX/Mermaid assets, copied images, no CDN, no runtime AI; check with network disabled if possible.
- [X] T085 [P] Remove placeholder files (`src/zh/chapter_1.md`, `src/en/chapter_1.md`, obsolete dirs) and rebuild.
- [X] T086 Run full `mdbook build`, validator, and unit tests; confirm slice SC subset passes. (`quickstart.md`)
- [X] T087 [P] Frontier freshness audit for `src/zh/math/frontier.md` (`as_of` 2026-12-19, within 12 months; no `reviewed_at`/`historical` needed).
- [X] T088 [P] Update `AGENTS.md` and `docs/specs/001-general-knowledge/quickstart.md` for final commands/versions; preserve manual-additions markers in `AGENTS.md`.
- [X] TR-01 Align `spec.md`, `data-model.md`, `quickstart.md`, and `tasks.md` with the approved slice; record deferrals in `TODOS.md`.
- [X] TR-02 Verify `scripts/validate_book.py` covers every slice failure path with file-specific messages.
- [X] TR-03 Add `tests/test_validate_book.py` fixture tests for valid slice, malformed YAML, schema, graph cycle, raw HTML `$`, missing support page, missing chart.
- [X] TR-04 Fix `assets/js/lang-switch.js` so the Chinese-only slice has no dead `/en/` navigation; README/SUMMARY contain no dead English targets.
- [X] TR-05 Add `.github/workflows/book.yml` with pinned toolchain, validator, tests, artifact upload, and GitHub Pages deploy.
- [X] TR-06 Add post-publish smoke/offline checklist and rollback runbook to `quickstart.md` and the design doc.
- [X] TR-07 Define the minimal reader-evidence protocol (sample, task, pass rule, recording) for SC-001/SC-011 in the design doc and `quickstart.md`.
- [X] TR-08 Verify `mdbook-mermaid` asset layout and pinned preprocessor installs, and record the final `book.toml` configuration in `quickstart.md`.

## Phase 9: Discovery-Style Content & AI-Era Positioning (from CEO + Eng reviews 2026-12-20)

- [X] T106 [US4] Codify the reconstruction methodology (烧掉数学书 style) in `authoring-contract.md` §8.3 and `spec.md` FR-016/FR-024: 停下来想一想 blocks (2-3/chapter), 你刚才发现了什么 reflections, formulas only after discovery, anchor lines, discovery voice.
- [X] T107 [US4] Restructure all nine chapters to discovery/reconstruction style: embed 停下来想一想 prediction blocks at key turning points, reveal surprising facts, introduce formulas as "你刚才发现的东西的数学写法", and add anchor lines tying each formula to its reconstruction scene.
- [X] T108 [US4] Rewrite `src/zh/introduction.md` with the AI-era thesis ("知识随处可搜索，思考无法外包"), 发明者的工具箱 (5 thinking moves), 9 real-life problem table, 7-step invention process, and 3-layer architecture (thinking moves → mental models → values).
- [X] T109 [US4] Add "这一章你练的思考动作" reflections and 初中 knowledge connections to all nine chapters. (`src/zh/math/`)
- [X] T110 [US4] Update `src/zh/learning_path.md` with problem-driven table (问题 + 你发明的工具 + 思考动作 + 初中基础), update `src/README.md` and `src/zh/mental_models.md` framing for AI-era positioning.

## Phase 10: Post-Review Remediation (Polish — from CEO + Eng review findings)

**Purpose**: Cross-cutting validator/test hardening — converts the 5 informational Eng-Review findings (evidence-label looseness, no discovery-element validation, no discovery tests, voice-warning substring fragility, doc drift) into machine-enforced checks. No story label: these tasks serve all stories via the validation gate.

**Independent Test**: `python3 scripts/validate_book.py` reports discovery-element errors/warnings on a fixture chapter missing 停下来想一想 or anchor lines; `python3 -m unittest discover -s tests` grows 26 → 28 and all pass.

- [X] T111 [P] Add discovery-element checks to `scripts/validate_book.py`: require ≥1 停下来想一想 block per chapter (error if missing), require ≥1 anchor line when the chapter contains display formulas (warning if missing). ~20 lines of code.
- [X] T112 [P] Add fixture tests to `tests/test_validate_book.py` for the new discovery-element checks: test_missing_discovery_block_fails, test_missing_anchor_line_warns. ~40 lines, bringing total from 26 to 28 tests.
- [X] T113 [P] Tighten the evidence-label check in `scripts/validate_book.py:233` from bare substring match to require the label term near a claim sentence (e.g., within 2 sentences of a source citation). INFORMATIONAL from eng review, confidence 9/10.
- [X] T114 [P] Improve the voice-warning mechanism (`scripts/validate_book.py:246-248`) from simple substring to word-boundary matching to reduce false positives on 显然/简单/只需 appearing inside quotes. INFORMATIONAL from eng review, confidence 7/10.
- [X] T115 Update `docs/specs/001-general-knowledge/quickstart.md` and `AGENTS.md` with final test count and discovery-element validation commands after T111–T112 land. (T069B editorial sign-off is tracked in Phase 6 above.)

**Checkpoint**: All 5 eng-review findings closed; validator enforces Constitution VIII discovery elements; 28/28 tests green.

## Phase 11: 14-Chapter 初三 Coverage Expansion — 几何 + 旋转投影 + 二次 (clarified 2026-12-20)

**Goal**: Expand the Chinese math path from 9 to 14 chapters: three 初三 geometry chapters (05 相似三角形, 06 勾股定理 + 锐角三角函数 weave, 07 圆), a rotation/projection chapter (08 旋转与投影), a quadratic chapter (10 二次: 二次根式 + 一元二次方程 + 二次函数), and 反比例函数 woven into 11 函数建模. Renumber existing 05→09, 06→11, 07→12, 08→13, 09→14. Update every cross-cutting artifact (SUMMARY, learning_path, graph.json, introduction, README, mental_models, validator, tests, quickstart, AGENTS). This is a cross-story increment: [US1] chapters/content, [US5] learning path, [US3] knowledge graph; unlabeled tasks are cross-cutting infrastructure/docs.

**Independent Test**: `python3 scripts/validate_book.py` passes on the 14-chapter slice (locked outline, order-5 阶段复习 gate on 05-similar-triangles, order-14 综合复习 gate on 14-comprehensive-self-check); `mdbook build` + `fix_book_urls.py` green; all 14 chapter pages return HTTP 200 in `book/`; graph.json validates with new chapter/weave nodes; `python3 -m unittest discover -s tests` green with 14-chapter fixtures.

> **Scope**: Add three geometry chapters and two thematic chapters using the discovery/reconstruction methodology. Renumber existing 05→09, 06→11, 07→12, 08→13, 09→14. Update all cross-references, SUMMARY.md, learning_path.md, graph.json, and validator locked outline. Chapter authoring MUST follow research.md Decision 16a (structure template), 16b (validator constraints), 16c (geometry curriculum scope + verified historical accounts), and 16d (14-chapter expansion decisions, scenes, renumber map, research requirements).

- [X] T116 [P] [US1] Create `src/zh/math/05-similar-triangles.md` (order 5 — inherits the mid-path stage review gate): Thales shadow-measuring scene (停下来: 怎么不爬就测出塔高？→ 同一时刻同一太阳角 → 对应边成比例 → 相似三角形), frontmatter (concepts: similar-triangles-proportion; models: scale-thinking, first-principles; values: curiosity, rationality), formula $\frac{h_1}{s_1}=\frac{h_2}{s_2}$ with anchor "忘了这个比例式，回到影子测高重新走一遍就行", mermaid timeline in 历史脉络. `similar-triangles.svg` chart, thinking moves reflection, 初中 connection (全等三角形/比例). **MUST include `## 阶段复习` section before `## 自己重新发明`** covering chapters 01–05 with `<details>` core points, comprehensive self-check, and remediation routing (补救/回到/前置) — the stage review moves from old 05-logic to this chapter (validator order-5 gate; see research.md Decision 16b). **Factual integrity (research.md 16c)**: Thales story MUST be hedged as 据传说/古代文献记载 — earliest source is Hieronymus of Rhodes via Diogenes Laertius 1.27, NOT Herodotus; do NOT claim Thales proved/invented similar triangles; do NOT specify the Great Pyramid. Curriculum coverage: 比例线段、AA/SAS/SSS 判定、对应线段比=k、周长比=k、面积比=k²、应用测高. Misconceptions: 相似≠全等、SSA 无效、面积比 k² 而非 k、对应关系错配.
- [X] T117 [P] [US1] Create `src/zh/math/06-pythagorean-theorem.md`: diagonal-walking scene (停下来: 走对角线比走两边近多少？→ 三角形三边关系 → 正方形面积验证 → $a^2+b^2=c^2$), frontmatter (concepts: pythagorean-distance; models: first-principles; values: curiosity, prudence), formula with anchor "忘了这条定理，回到走对角线重新走一遍就行", `pythagorean-squares.svg` chart, thinking moves reflection, 初中 connection (正方形面积/乘方运算). **Factual integrity (research.md 16c)**: 《周髀算经》为汉代编成、商高答周公为托名对话 — use 古籍记载的问答/传统说法 framing, NOT "商高发现了勾股定理"; the 弦图 proof belongs to 赵爽 (3rd c. CE 三国吴), not 商高; the 3-4-5 dialogue is a special case, the general rule is in the 陈子 passage. Curriculum coverage: 定理与面积证明、逆定理、勾股数、应用（距离/梯子）、数轴上表示无理数 (课标交叉). Misconceptions: 只适用直角三角形、c 是斜边、平方和≠和平方、已知两边分类讨论. **Weave-in (clarification Q4, research.md 16d)**: add a closing "角与比" section — in a right triangle, side ratios are fixed by the acute angle → 锐角三角函数 (sin/cos/tan) and 特殊角 (30°/45°/60°); scope strictly 初三 acute-angle ratios (no 高中 arbitrary-angle trigonometry).
- [X] T118 [P] [US1] Create `src/zh/math/07-circles.md`: wheel-shape scene (停下来: 方轮子颠簸圆轮子平顺，圆有什么特别？→ 到圆心距离恒定 → 周长/直径=π → 弧长与扇形), frontmatter (concepts: circles-pi-arc-sector; models: first-principles, compounding; values: curiosity, long-termism), formulas $C=2\pi r$, $S=\pi r^2$ with anchor "忘了这两个公式，回到量圆重新走一遍就行", `circle-pi.svg` chart, thinking moves reflection, 初中 connection (基本图形/周长面积), connection to Ch11 积分 (圆面积=无穷窄环累积). **Factual integrity (research.md 16c)**: 刘徽割圆术 original quote "割之弥细，所失弥少…" from 《九章算术注》(c. 263 CE), 徽率 157/50; 祖冲之 bounds and 密率 355/113/约率 22/7 from 《隋书·律历志》; do NOT state "祖冲之算到正24576边形" as fact (later historical inference, not in 隋书) — write "后人推算" or cite only the bounds; Archimedes used 96-gons (223/71 < π < 22/7) and did NOT use the π symbol. "领先世界近千年" must be carefully worded (现存文献中最早精确到小数点后七位). Wheel scene must specify 平路 (constant axle height) to avoid the square-wheel-on-shaped-road counterexample. Curriculum coverage: 圆心角/圆周角/垂径定理、切线、弧长/扇形面积、正多边形与圆. Misconceptions: 弧长vs弦长、πr² vs 2πr 混用、垂径定理建模错位.
- [X] T119 [US1] Rename existing files per the 14-chapter renumber map: `05-logic-argumentation.md` → `09-logic-argumentation.md`, `06-functions-modeling.md` → `11-functions-modeling.md`, `07-calculus-rates.md` → `12-calculus-rates.md`, `08-calculus-accumulation.md` → `13-calculus-accumulation.md`, `09-comprehensive-self-check.md` → `14-comprehensive-self-check.md`. Update all internal frontmatter `order` values, `prerequisites` links, chapter cross-references in body text, and the stage-review internal links.
- [X] T120 [US5] Update `src/SUMMARY.md` with the 14-chapter order; update `src/zh/learning_path.md` table with five new rows/changes (05 相似、06 勾股、07 圆、08 旋转与投影、10 二次; 11 函数建模 + 反比例; renumbered 09/11/12/13/14), update the Mermaid prerequisite chain (01→…→14), update the printable checklist. Do NOT add a curriculum-mapping table (clarification Q5).
- [X] T121 [US3] Update `src/zh/math/graph.json`: add concept/model/assessment nodes for the new chapters (05 相似, 06 勾股, 07 圆, 08 旋转与投影, 10 二次) and optional weave concepts (反比例函数 in 11, 锐角三角函数 in 06); update prerequisite edges for the renumbered chain (04→05→06→07→08→09→10→11→12→13→14), keep related edges.
- [X] T122 Update `scripts/validate_book.py` locked outline and chapter count (9→14); **change the end-of-path review gate from `order == 9` to `order == 14`** (after renumbering, order 9 is 09-logic-argumentation which has no 综合复习; mid-path 阶段复习 stays at order 5 — see research.md Decision 16b/16d); update `tests/test_validate_book.py` fixtures for 14-chapter slice; run full validator and tests.
- [X] T123 [P] [US1] Create five SVG charts: `src/images/similar-triangles.svg` (shadow-measuring diagram), `src/images/pythagorean-squares.svg` (squares on triangle sides), `src/images/circle-pi.svg` (circle with radius/diameter/π annotation), `src/images/rotation-projection.svg` (rotation + three views), `src/images/quadratic-parabola.svg` (parabola with vertex/axis of symmetry).
- [X] T124 [US1] Update `src/zh/introduction.md` chapter table with five new/changed rows (问题 + 工具 + 思考动作 + 初中基础) and the five-act structure; update `src/README.md` and `src/zh/mental_models.md` if model attributions change.
- [X] T125 Update `docs/specs/001-general-knowledge/quickstart.md` and `AGENTS.md` with 14-chapter structure, new SVG charts, updated test count.
- [X] T126 [P] [US1] Create `src/zh/math/08-rotation-projection.md` (order 8): "转着看世界" scene (拿一个杯子转着看全它 → 旋转的要素：旋转中心/方向/角度 → 中心对称、旋转对称 → 投影：平行投影（影子）与中心投影（位似）→ 三视图). Frontmatter (concepts: rotation-projection; models: first-principles, inversion; values: curiosity, prudence). 停下来想一想 blocks, 你刚才发现了什么 reflections, formula/anchor lines, mermaid timeline if verified historical material is used, `rotation-projection.svg` chart, thinking moves reflection, 初中 connection (圆/相似/投影). Reference research.md 16d: curriculum scope (中心对称、旋转对称、坐标旋转、平行投影/中心投影、三视图; 长对正/高平齐/宽相等), misconceptions (旋转三要素缺一、中心对称≠轴对称、三视图虚实线). Facts and any historical claims MUST be verified at authoring (16c rules apply).
- [X] T127 [P] [US1] Create `src/zh/math/10-quadratic-families.md` (order 10): "平方关系的三个面孔" scene (抛物线 from 投篮/喷泉/桥拱 → 什么时候高度等于某个值 → 一元二次方程 → 根 → 二次根式). Topics: 二次根式 (化简/运算/√2 √3), 一元二次方程 (解法、判别式、根的情况), 二次函数 (图像/顶点/对称轴/开口/最值); frontmatter (concepts: quadratic-families; models: first-principles, compounding; values: curiosity, rationality); 停下来想一想 blocks, 你刚才发现了什么 reflections, formula/anchor lines, mermaid timeline if verified historical material is used (Galileo projectile / conic history — verify before use), `quadratic-parabola.svg` chart, thinking moves reflection, 初中 connection (乘方/面积/勾股). Reference research.md 16d: misconceptions (判别式与根的情况、配方法、顶点式 vs 一般式、对称轴误判).
- [X] T128 [US1] Weave 反比例函数 into `src/zh/math/11-functions-modeling.md` as a section ("积不变的变化"): vt=s / 长×宽定值 scene → y=k/x graph (双曲线) → k sign vs quadrants → monotonicity; reference research.md 16d. Connects to 04 对数/尺度思维 (contrast: constant product vs constant ratio) and 03 指数 (ratio growth).

**Checkpoint**: 14 chapters validated, all cross-references correct, graph integrity, five new SVGs (10 total), learning path/summary/introduction/README/mental_models consistent, tests and build green.

## Phase 12: Post-Analysis Remediation (/speckit.analyze 2026-12-20)

**Purpose**: Close the `/speckit.analyze` findings — constitution Content Standards gap (insight naming + thinking-moves footer not machine-enforced), discovery-block minimum (FR-016 2–3), reader-facing curriculum constraint, and cross-artifact sync (8–14 budget, 14-chapter counts, stale filenames/terminology, readability/timing acceptance criteria).

**Independent Test**: `python3 scripts/validate_book.py` errors on fixtures missing insight naming, thinking-moves footer, a second 停下来想一想 block, or containing curriculum/textbook references; `python3 -m unittest discover -s tests` grows 28 → 32 and all pass; spec/plan/tasks/data-model/contract/research/quickstart/AGENTS agree on 14 chapters, 8–14 budget, 32 tests, 41 graph nodes / 49 edges, 10 SVGs, and plain-knowledge reader pages.

- [X] T129 [P] Validator: require ≥2 停下来想一想 blocks per chapter (error `missing discovery block … need at least 2`), require insight naming (`你刚才发现了什么`) and thinking-moves footer (`这一章你练的思考动作`) — closing the Constitution Content Standards gap. Tests: `test_single_discovery_block_fails`, `test_missing_insight_naming_fails`, `test_missing_thinking_moves_footer_fails` (28 → 31). (`scripts/validate_book.py`)
- [X] T130 [P] Validator: forbid curriculum/textbook/alignment references in reader pages (`课标|教材对照|课程对照|人教版|北师大版|苏科版|苏教版|沪教版|中考|初三|考纲`) per FR-015/Q5; test `test_curriculum_reference_in_reader_page_fails` (31 → 32); neutralized textbook references in `05-similar-triangles.md` (人教版 clause) and `07-circles.md` (现行教材选学 clause).
- [X] T131 [US4] Sync `spec.md`: FR-005/FR-023 8–14 budget; FR-015 reader constraint wording (no named standards/textbook editions); FR-016 key-formula anchor + ≥2 blocks enforcement; SC-002 (FR-024 prose metrics as the Chinese readability measure); SC-008 (≤5 minutes); SC-019 (path-level metrics); Content Gaps math row; 2026-12-19 clarification supersession note; Updated date.
- [X] T132 Sync `plan.md`, `data-model.md`, `contracts/authoring-contract.md`: 5 new chapters / 5 new SVGs (10 total); 41 nodes / 49 edges; 32 tests; `阶段复习` terminology; path-end review `14-comprehensive-self-check.md` (order 14); 8–14 budget; reader-constraint bullet; implemented status refresh.
- [X] T133 Sync `quickstart.md`, `research.md`, `AGENTS.md`: 14-chapter topic clusters; doc dates; supersession markers (16d over 16b, final graph counts); recorded post-remediation validation run; test counts.
- [X] T134 Add Principle VIII (Reconstruction Pedagogy) to `.specify/templates/plan-template.md` Constitution Check (constitution v1.1.0 follow-up).
- [X] T135 Run clean `mdbook build` + `fix_book_urls.py` + `validate_book.py` (14 chapters, 0 warnings) + `unittest` (32/32); verify reader-page curriculum constraint and new discovery checks.
- [X] T136 Sync `docs/designs/hello-world-ai-era-general-knowledge-book.md` to the final 14-chapter Chinese-only slice scope: add Current Scope note; update 8–14 budget, 14 chapters / 10 SVGs / four support pages, `01`–`14`, slice evaluation subset (SC-002 / SC-023 qualifiers), Next Steps, Assignment, and voice/UI counts.
- [X] T137 Sync `TODOS.md` stale references: nine → fourteen Chinese chapters; T116–T128; slice-scoped plan/tasks note.
- [X] T138 Constitution v1.1.1 (PATCH): clarify VIII anchor-line scope to key formula clusters, precisify Content Standards machine-enforced discovery elements, mark plan-template sync resolved in Sync Impact Report. (`.specify/memory/constitution.md`)
- [X] T139 Remove stray `src/.SUMMARY.md.swp`; add `*.swp`/`*.swo` to `.gitignore`; re-run clean build + `fix_book_urls.py` + validator (14 chapters, 0 warnings) + 32/32 tests.

**Checkpoint**: All Phase 12 findings and follow-up syncs closed; 32/32 tests green; validator OK with 0 warnings.

## Phase 13: English Translation of the Math Slice (D9; full-book backlog — complete)

**Goal**: Mirror the validated Chinese math slice under `src/en/` — 14 chapters, `graph.json`, `frontier.md`, and four slice support pages — restore bilingual navigation, and extend the validator with zh/en parity checks and English readability metrics.

**Independent Test**: `python3 scripts/validate_book.py` passes with `src/zh/math/` and `src/en/math/` both present; English math chapters satisfy the English reconstruction checks (T140 markers); zh/en parity covers slugs, graph node/edge IDs, frontier structure, and support pages; English Flesch-Kincaid Grade Level ≤ 12 is reported (SC-002); `mdbook build` + `scripts/fix_book_urls.py` are green; unit tests include the new parity/FK fixtures.

- [X] T140 [P] [US4] Confirm and apply the documented bilingual reconstruction markers in `contracts/authoring-contract.md` §8.3 and `research.md` (Decision 18a) for all six paths: Chinese markers (`停下来想一想`, `你刚才发现了什么`, `忘了…重新走一遍`, `这一章你练的思考动作`, `自己重新发明`) for `zh` chapters and English markers (`Stop and Think`, `What did you just discover?`, `If you forget this formula, walk back through … and rebuild it`, `Thinking moves you practiced in this chapter`, `Reinvent It Yourself`) for `en` chapters; non-math chapters use the standard `知识检查` / `Knowledge check` closing check.
- [X] T141 [P] [US4] Translate all 14 math chapters to `src/en/math/01-probability-intuition.md` … `14-comprehensive-self-check.md`, preserving slugs, `order`, `difficulty`, the prerequisite chain, `concepts`/`assessment_points`/`models`/`values` IDs, `estimated_read_minutes`, formulas, SVG charts, Mermaid timelines, collapsible reference points, the order-5 stage review, and the order-14 path-end review; frontmatter `lang: en`, `self_check: true`; follow `data-model.md` `Chapter.*`, `Formula.*`, `ChartDiagram.*`, `KnowledgeCheck.*`.
- [X] T142 [P] [US1] Create `src/en/math/graph.json` (same node/edge IDs, types, and prerequisite/related/cross_path edges as zh; localized titles/descriptions) and `src/en/math/frontier.md` (frontier frontmatter `lang: en`; 2–3 questions, industry progress, expert learning, sources, `as_of` parity with zh; freshness via `reviewed_at` or `historical: true` when stale); follow `data-model.md` `KnowledgeGraph.*`, `GraphNode.*`, `GraphEdge.*`, `FrontierPerspective.*`.
- [X] T143 [P] [US4] Author English slice support pages `src/en/introduction.md`, `src/en/learning_path.md`, `src/en/mental_models.md`, and `src/en/values.md`, mirroring zh content (path map, prerequisite/difficulty/read-time/checkpoint tables, Mermaid chain, mastery criteria, remediation routing, printable checklist, model/value keys) with `/en/` links; follow `data-model.md` `KnowledgePath.*`, `MentalModel.*`, `ValuesTheme.*`, `MasteryLoop.*`.
- [X] T144 [US4] Update `src/SUMMARY.md` with `# English · Start Reading` and `# English · Math Path` Part Title sections listing the overview/support pages, 14 chapters, and `en/math/frontier.md`; update `src/README.md` for bilingual entry; restore `assets/js/lang-switch.js` (`/zh/` ↔ `/en/` at path level) and update `theme/head.hbs` + `scripts/fix_book_urls.py` for per-section language metadata and `/en/` canonical/OG `.html` URLs.
- [X] T145 [US4] Extend `scripts/validate_book.py` and `tests/test_validate_book.py`: validate English math chapters (English markers/self-check/template), English support pages, zh↔en parity (slugs/order/difficulty/prerequisites, graph node/edge ID sets, frontier structure, support-page sets), and English Flesch-Kincaid Grade Level ≤ 12 (SC-002); add passing + failure fixtures and record the new test count.
- [X] T146 [US4] Sync `docs/specs/001-general-knowledge/{spec,plan,data-model,quickstart,contracts/*,research}.md`, `AGENTS.md`, and the design doc for the bilingual math slice; record the validation run and readability metrics (Chinese FR-024 + English FK).

**Checkpoint**: English math slice complete and parity-validated; bilingual navigation works; zh/en readability metrics recorded.

## Phase 14: Secondary Supporting Pages — about-hello, FAQ, Glossary (D10; full-book backlog — complete)

**Goal**: Author `about-hello.md`, `faq.md`, and `glossary.md` for both `zh` and `en`, link them from navigation, and enforce the seven-supporting-page contract.

**Independent Test**: Every language has all seven supporting pages; `src/SUMMARY.md` lists them; the validator requires them, checks glossary term anchors and the FAQ feedback link, and verifies zh/en support-page parity; tests cover the new failure paths.

- [X] T147 [P] [US2] Author `src/zh/about-hello.md` (required H2 sections per contract §2.8: 使命、愿景、来历、适合谁、如何阅读、价值主张), `src/zh/faq.md` (阅读流程、静态书无 AI 导师/无测验、证据标签、自测与复习、反馈与勘误; feedback section MUST contain a `反馈表单` link to `#feedback-form-placeholder` until the external form is published, per SC-005/contract §2.8), and `src/zh/glossary.md` (canonical evidence terms `已确立的事实` / `科学理论` / `假说` / `被证伪的伪科学` with dedicated headings/stable anchors + core method terms, plain-language definitions, links to chapters) following contract §2.8.
- [X] T148 [P] [US2] Author English `src/en/about-hello.md`, `src/en/faq.md`, and `src/en/glossary.md` with parity per contract §2.8 (Mission/Vision/Origin/Who This Is For/How to Read/Value Proposition; labeled `feedback form` link/placeholder; same canonical glossary term keys/anchors: `established fact`, `scientific theory`, `hypothesis`, `debunked pseudoscience`; equivalent section structure, English FK ≤ 12).
- [X] T149 [US4] Add all seven supporting pages per language to the `src/SUMMARY.md` start-reading sections and link them from `introduction.md` and `src/README.md` (both languages); ensure `lang-switch.js` handles the new pages and update `contracts/authoring-contract.md` supporting-page listing.
- [X] T150 [US2] Extend `scripts/validate_book.py` and tests: require all seven supporting pages per language, about-hello required H2 sections, glossary canonical term anchors/links, FAQ labeled feedback link/placeholder, and zh/en support-page parity per contract §2.8; add fixtures and record the new test count.

**Checkpoint**: Seven supporting pages exist in both languages, are linked from SUMMARY/introduction, and are validator-enforced.

## Phase 15: Remaining Five Knowledge Paths — Chinese Authoring & Metadata (D5; full-book backlog — complete)

**Goal**: Author the five remaining paths in Chinese — `philosophy` (思想), `society` (社会), `life` (人生), `common-sense` (生活), `nature` (自然) — each with 8–10 pieces (including the order-5 stage review section and a path-end comprehensive review chapter), `graph.json`, `frontier.md`, and support-page integration.

**Scope requirements**: Standard cognitive-science template (FR-021) with a historical timeline per path (SC-003); evidence labels and traceable sources (FR-004); ≥1 explained misconception per chapter (FR-007); static knowledge check with collapsible reference points (FR-020); prerequisites + estimated_read_minutes 1–5 (FR-022); cross-references to ≥2 chapters in other paths (SC-006); graph nodes for concepts/models/assessment points and valid edges (SC-022); frontier page (SC-023); mastery-loop artifacts (SC-024); models/values metadata (SC-020/SC-025); no interactive quiz/runtime AI/CDN. Blog-seed topics plus the spec Content Gaps (science method/evidence, philosophy basics/ethics/epistemology, physics basics/evolution/biology fundamentals, happiness/relationships/meaning) must be represented. All piece slugs/titles/orders come from T151.

- [X] T151 [US1] Lock the five-path outlines in `research.md` (new Decision 19) and `plan.md`: per path an 8–10 piece table (order, file slug, title, difficulty, topics/misconceptions, reconstruction anchor scene, timeline, model/value tags, cross-path links), including the order-5 stage-review location and the path-end comprehensive-review chapter. Seed topics — philosophy: 思维框架、实事求是、认知偏见、心件、斯多葛、多面共存思维 + scientific method/logic/evidence + philosophy basics/ethics/epistemology; society: 货币从哪里来、债务、金融周期、信息传播史、复式记账、信息素养; life: ABZ 理论、冰山模型、认知突围、复盘、领导力、知识类别、知识沟 + happiness/relationships/meaning; common-sense: 平衡生活、第二大脑、写作、协同办公、真实性; nature: 系统之美、复杂性、蚂蚁旋涡、网络科学、地图≠疆域、多米诺效应、流行病 + physics basics/evolution/biology fundamentals.
- [X] T152 [P] [US1] Author the 8–10 Chinese `philosophy` chapters under `src/zh/philosophy/` per T151: frontmatter schema, standard template (FR-021), reconstruction discovery elements (2–3 recommended, at least 2 enforced `停下来想一想` blocks, `你刚才发现了什么`, `这一章你练的思考动作`), ≥1 explained misconception (FR-007), evidence labels + traceable sources (FR-004), static `知识检查` with `<details>` (FR-020), recall/spaced-review hook, ≥1 Mermaid timeline (SC-003), stage review in the order-5 chapter (collapsible core points + comprehensive self-check), and path-end comprehensive review chapter (FR-023). Follow `data-model.md` `Chapter.*`, `Misconception.*`, `Source.*`, `Concept.*`, `KnowledgeCheck.*`.
- [X] T153 [US3] Create `src/zh/philosophy/graph.json` per `contracts/graph.schema.json` (concept/mental_model/assessment_point nodes; prerequisite/related/cross_path edges with valid targets; acyclic prerequisites; Mermaid graph data matching `graph.json` for path-level rendering); every chapter `concepts`/`assessment_points` resolves. Follow `data-model.md` `KnowledgeGraph.*`, `GraphNode.*`, `GraphEdge.*`, `AssessmentPoint.*`.
- [X] T154 [P] [US3] Create `src/zh/philosophy/frontier.md` per FR-028 and `frontier-frontmatter.schema.json`: 2–3 frontier academic questions with consensus/dispute boundaries + strongest arguments, industry/practice progress per question, expert learning/judging, sources, freshness via `as_of` within 12 months OR `reviewed_at` ≤12 months old OR `historical: true`. Follow `data-model.md` `FrontierPerspective.*`.
- [X] T155 [US5] Integrate `philosophy` into `src/zh/learning_path.md` (prerequisites, difficulty, read time, checkpoints, mastery criteria, remediation routing via graph edges, printable checklist), `src/zh/mental_models.md` (models + cross-disciplinary/inversion checklist), `src/zh/values.md` (cases + reflection prompts), and `src/zh/introduction.md` (six-path overview); verify cross-path references to/from other paths (SC-006). Follow `data-model.md` `MasteryLoop.*`, `MentalModel.*`, `ValuesTheme.*`, `KnowledgePath.*`.
- [X] T156 [P] [US1] Author the 8–10 Chinese `society` chapters under `src/zh/society/` per T151: frontmatter schema, standard template (FR-021), reconstruction discovery elements (2–3 recommended, at least 2 enforced `停下来想一想` blocks, `你刚才发现了什么`, `这一章你练的思考动作`), ≥1 explained misconception (FR-007), evidence labels + traceable sources (FR-004), static `知识检查` with `<details>` (FR-020), recall/spaced-review hook, ≥1 Mermaid timeline (SC-003), stage review in the order-5 chapter, and path-end comprehensive review chapter (FR-023). Follow `data-model.md` `Chapter.*`, `Misconception.*`, `Source.*`, `Concept.*`, `KnowledgeCheck.*`.
- [X] T157 [US3] Create `src/zh/society/graph.json` per `contracts/graph.schema.json` (nodes, valid prerequisite/related/cross_path edges, acyclic prerequisites, Mermaid graph data matching `graph.json`); every chapter `concepts`/`assessment_points` resolves. Follow `data-model.md` `KnowledgeGraph.*`, `GraphNode.*`, `GraphEdge.*`, `AssessmentPoint.*`.
- [X] T158 [P] [US3] Create `src/zh/society/frontier.md` per FR-028 and the frontier schema (2–3 frontier questions, industry progress, expert learning, sources, freshness via `as_of` within 12 months OR `reviewed_at` ≤12 months old OR `historical: true`). Follow `data-model.md` `FrontierPerspective.*`.
- [X] T159 [US5] Integrate `society` into the four Chinese support pages (`learning_path.md`, `mental_models.md`, `values.md`, `introduction.md`) with mastery-loop artifacts and cross-path references (SC-006/SC-024). Follow `data-model.md` `MasteryLoop.*`, `MentalModel.*`, `ValuesTheme.*`, `KnowledgePath.*`.
- [X] T160 [P] [US1] Author the 8–10 Chinese `life` chapters under `src/zh/life/` per T151: frontmatter schema, standard template (FR-021), reconstruction discovery elements (2–3 recommended, at least 2 enforced `停下来想一想` blocks, `你刚才发现了什么`, `这一章你练的思考动作`), ≥1 explained misconception (FR-007), evidence labels + traceable sources (FR-004), static `知识检查` with `<details>` (FR-020), recall/spaced-review hook, ≥1 Mermaid timeline (SC-003), stage review in the order-5 chapter, and path-end comprehensive review chapter (FR-023). Follow `data-model.md` `Chapter.*`, `Misconception.*`, `Source.*`, `Concept.*`, `KnowledgeCheck.*`.
- [X] T161 [US3] Create `src/zh/life/graph.json` per `contracts/graph.schema.json` (nodes, valid prerequisite/related/cross_path edges, acyclic prerequisites, Mermaid graph data matching `graph.json`); every chapter `concepts`/`assessment_points` resolves. Follow `data-model.md` `KnowledgeGraph.*`, `GraphNode.*`, `GraphEdge.*`, `AssessmentPoint.*`.
- [X] T162 [P] [US3] Create `src/zh/life/frontier.md` per FR-028 and the frontier schema (2–3 frontier questions, industry progress, expert learning, sources, freshness via `as_of` within 12 months OR `reviewed_at` ≤12 months old OR `historical: true`). Follow `data-model.md` `FrontierPerspective.*`.
- [X] T163 [US5] Integrate `life` into the four Chinese support pages (`learning_path.md`, `mental_models.md`, `values.md`, `introduction.md`) with mastery-loop artifacts and cross-path references (SC-006/SC-024). Follow `data-model.md` `MasteryLoop.*`, `MentalModel.*`, `ValuesTheme.*`, `KnowledgePath.*`.
- [X] T164 [P] [US1] Author the 8–10 Chinese `common-sense` chapters under `src/zh/common-sense/` per T151: frontmatter schema, standard template (FR-021), reconstruction discovery elements (2–3 recommended, at least 2 enforced `停下来想一想` blocks, `你刚才发现了什么`, `这一章你练的思考动作`), ≥1 explained misconception (FR-007), evidence labels + traceable sources (FR-004), static `知识检查` with `<details>` (FR-020), recall/spaced-review hook, ≥1 Mermaid timeline (SC-003), stage review in the order-5 chapter, and path-end comprehensive review chapter (FR-023). Follow `data-model.md` `Chapter.*`, `Misconception.*`, `Source.*`, `Concept.*`, `KnowledgeCheck.*`.
- [X] T165 [US3] Create `src/zh/common-sense/graph.json` per `contracts/graph.schema.json` (nodes, valid prerequisite/related/cross_path edges, acyclic prerequisites, Mermaid graph data matching `graph.json`); every chapter `concepts`/`assessment_points` resolves. Follow `data-model.md` `KnowledgeGraph.*`, `GraphNode.*`, `GraphEdge.*`, `AssessmentPoint.*`.
- [X] T166 [P] [US3] Create `src/zh/common-sense/frontier.md` per FR-028 and the frontier schema (2–3 frontier questions, industry progress, expert learning, sources, freshness via `as_of` within 12 months OR `reviewed_at` ≤12 months old OR `historical: true`). Follow `data-model.md` `FrontierPerspective.*`.
- [X] T167 [US5] Integrate `common-sense` into the four Chinese support pages (`learning_path.md`, `mental_models.md`, `values.md`, `introduction.md`) with mastery-loop artifacts and cross-path references (SC-006/SC-024). Follow `data-model.md` `MasteryLoop.*`, `MentalModel.*`, `ValuesTheme.*`, `KnowledgePath.*`.
- [X] T168 [P] [US1] Author the 8–10 Chinese `nature` chapters under `src/zh/nature/` per T151: frontmatter schema, standard template (FR-021), reconstruction discovery elements (2–3 recommended, at least 2 enforced `停下来想一想` blocks, `你刚才发现了什么`, `这一章你练的思考动作`), ≥1 explained misconception (FR-007), evidence labels + traceable sources (FR-004), static `知识检查` with `<details>` (FR-020), recall/spaced-review hook, ≥1 Mermaid timeline (SC-003), stage review in the order-5 chapter, and path-end comprehensive review chapter (FR-023). Follow `data-model.md` `Chapter.*`, `Misconception.*`, `Source.*`, `Concept.*`, `KnowledgeCheck.*`.
- [X] T169 [US3] Create `src/zh/nature/graph.json` per `contracts/graph.schema.json` (nodes, valid prerequisite/related/cross_path edges, acyclic prerequisites, Mermaid graph data matching `graph.json`); every chapter `concepts`/`assessment_points` resolves. Follow `data-model.md` `KnowledgeGraph.*`, `GraphNode.*`, `GraphEdge.*`, `AssessmentPoint.*`.
- [X] T170 [P] [US3] Create `src/zh/nature/frontier.md` per FR-028 and the frontier schema (2–3 frontier questions, industry progress, expert learning, sources, freshness via `as_of` within 12 months OR `reviewed_at` ≤12 months old OR `historical: true`). Follow `data-model.md` `FrontierPerspective.*`.
- [X] T171 [US5] Integrate `nature` into the four Chinese support pages (`learning_path.md`, `mental_models.md`, `values.md`, `introduction.md`) with mastery-loop artifacts and cross-path references (SC-006/SC-024). Follow `data-model.md` `MasteryLoop.*`, `MentalModel.*`, `ValuesTheme.*`, `KnowledgePath.*`.

**Checkpoint**: Five Chinese paths authored (8–10 pieces each), graphs/frontiers valid, and all five reflected in the Chinese support pages.

## Phase 16: Remaining Five Knowledge Paths — English Translations (D5/D9; full-book backlog — complete)

**Goal**: Translate the five new paths (chapters, `graph.json`, `frontier.md`) into English and integrate each into the English support pages, preserving zh/en parity.

**Independent Test**: `src/en/{philosophy,society,life,common-sense,nature}/` mirror their Chinese sources in slugs/order/difficulty/prerequisites/graph IDs/frontier structure; English chapters pass the standard-template and FK ≤ 12 checks; English support pages cover all paths.

- [X] T172 [P] [US4] Translate the 8–10 `philosophy` chapters to `src/en/philosophy/` (same slugs/order/difficulty/prerequisites/frontmatter IDs, English standard-template headings, English reconstruction markers from T140, evidence labels/sources, timeline, knowledge check, stage/path-end reviews); English FK ≤ 12. Follow `data-model.md` `Chapter.*`, `Formula.*`, `ChartDiagram.*`, `KnowledgeCheck.*`.
- [X] T173 [US3] Create `src/en/philosophy/graph.json` (node/edge ID parity with zh; localized labels) and `src/en/philosophy/frontier.md` (frontier schema, `lang: en`, matching questions/sources/`as_of` structure; freshness via `reviewed_at` or `historical: true` when stale). Follow `data-model.md` `KnowledgeGraph.*`, `FrontierPerspective.*`.
- [X] T174 [US5] Integrate `philosophy` into the English support pages (`learning_path.md`, `mental_models.md`, `values.md`, `introduction.md`), the English `src/SUMMARY.md` section, and cross-path links parity.
- [X] T175 [P] [US4] Translate the 8–10 `society` chapters to `src/en/society/` (same slugs/order/difficulty/prerequisites/frontmatter IDs, English standard-template headings, English reconstruction markers from T140, evidence labels/sources, timeline, knowledge check, stage/path-end reviews); English FK ≤ 12. Follow `data-model.md` `Chapter.*`, `Formula.*`, `ChartDiagram.*`, `KnowledgeCheck.*`.
- [X] T176 [US3] Create `src/en/society/graph.json` (node/edge ID parity with zh; localized labels) and `src/en/society/frontier.md` (frontier schema, `lang: en`, matching structure; freshness via `reviewed_at` or `historical: true` when stale). Follow `data-model.md` `KnowledgeGraph.*`, `FrontierPerspective.*`.
- [X] T177 [US5] Integrate `society` into the English support pages, the English `src/SUMMARY.md` section, and cross-path links parity.
- [X] T178 [P] [US4] Translate the 8–10 `life` chapters to `src/en/life/` (same slugs/order/difficulty/prerequisites/frontmatter IDs, English standard-template headings, English reconstruction markers from T140, evidence labels/sources, timeline, knowledge check, stage/path-end reviews); English FK ≤ 12. Follow `data-model.md` `Chapter.*`, `Formula.*`, `ChartDiagram.*`, `KnowledgeCheck.*`.
- [X] T179 [US3] Create `src/en/life/graph.json` (node/edge ID parity with zh; localized labels) and `src/en/life/frontier.md` (frontier schema, `lang: en`, matching structure; freshness via `reviewed_at` or `historical: true` when stale). Follow `data-model.md` `KnowledgeGraph.*`, `FrontierPerspective.*`.
- [X] T180 [US5] Integrate `life` into the English support pages, the English `src/SUMMARY.md` section, and cross-path links parity.
- [X] T181 [P] [US4] Translate the 8–10 `common-sense` chapters to `src/en/common-sense/` (same slugs/order/difficulty/prerequisites/frontmatter IDs, English standard-template headings, English reconstruction markers from T140, evidence labels/sources, timeline, knowledge check, stage/path-end reviews); English FK ≤ 12. Follow `data-model.md` `Chapter.*`, `Formula.*`, `ChartDiagram.*`, `KnowledgeCheck.*`.
- [X] T182 [US3] Create `src/en/common-sense/graph.json` (node/edge ID parity with zh; localized labels) and `src/en/common-sense/frontier.md` (frontier schema, `lang: en`, matching structure; freshness via `reviewed_at` or `historical: true` when stale). Follow `data-model.md` `KnowledgeGraph.*`, `FrontierPerspective.*`.
- [X] T183 [US5] Integrate `common-sense` into the English support pages, the English `src/SUMMARY.md` section, and cross-path links parity.
- [X] T184 [P] [US4] Translate the 8–10 `nature` chapters to `src/en/nature/` (same slugs/order/difficulty/prerequisites/frontmatter IDs, English standard-template headings, English reconstruction markers from T140, evidence labels/sources, timeline, knowledge check, stage/path-end reviews); English FK ≤ 12. Follow `data-model.md` `Chapter.*`, `Formula.*`, `ChartDiagram.*`, `KnowledgeCheck.*`.
- [X] T185 [US3] Create `src/en/nature/graph.json` (node/edge ID parity with zh; localized labels) and `src/en/nature/frontier.md` (frontier schema, `lang: en`, matching structure; freshness via `reviewed_at` or `historical: true` when stale). Follow `data-model.md` `KnowledgeGraph.*`, `FrontierPerspective.*`.
- [X] T186 [US5] Integrate `nature` into the English support pages, the English `src/SUMMARY.md` section, and cross-path links parity.

**Checkpoint**: All six paths exist in both languages with graph/frontier/support-page parity.

## Phase 17: Full-Book Integration, Cross-Path Gates & Final Validation (full-book backlog — complete)

**Goal**: Integrate all six paths in both languages, close the full-book success criteria (SC-001–SC-025), extend the validator/tests to full-book scope, and sync all docs.

**Independent Test**: Clean `mdbook build` → `fix_book_urls.py` → `validate_book.py` (six paths × two languages, 0 warnings) → unit tests all green; full-book gates recorded.

- [X] T187 [US4] Finalize `src/SUMMARY.md` (bilingual Part Titles and ordered sections for all six paths — start-reading/support pages, path chapters, and frontier pages for zh and en; every chapter/frontier/support page listed exactly once) and `src/README.md` (bilingual overview linking both languages and all six paths).
- [X] T188 [US3] Update `src/zh/mental_models.md` and `src/en/mental_models.md` to cover all six paths' mental models, cross-disciplinary connections, and inversion/checklists (FR-025/SC-020); audit `models` frontmatter across every chapter in both languages (≥1 each, listed in the overview and resolving to path graph nodes). Follow `data-model.md` `MentalModel.*`.
- [X] T189 [US4] Update `src/zh/values.md` and `src/en/values.md` for all six paths (cases + reflection prompts) and update `introduction.md`/`learning_path.md` in both languages for the full book (six-path map, prerequisite/difficulty/read-time/checkpoint tables, level grouping per SC-009, mastery criteria, remediation routing, printable checklists); audit `values` frontmatter in all chapters (FR-030/SC-025). Follow `data-model.md` `ValuesTheme.*`, `MasteryLoop.*`, `KnowledgePath.*`.
- [X] T190 [US3] Ensure every chapter has explicit body links to ≥2 chapters in different paths (FR-008/SC-006); `cross_refs` frontmatter and graph `related`/`cross_path` edges are optional metadata and must resolve when present; verify cross-path targets resolve in both languages. Follow `data-model.md` `Chapter.cross_refs` and `GraphEdge.target_path`.
- [X] T191 [US2] Full-book evidence/factual audit: every chapter has evidence labels near claims, traceable sources, ≥1 explained misconception, contested topics presented with evidentiary weight (not false equivalence), and pseudoscience handled per FR-004/SC-005 and the edge cases; fix gaps across both languages.
- [X] T192 [P] Extend `scripts/validate_book.py` to full-book scope: all six paths × both languages; expected path sets and piece counts (non-math 8–10, math 14); non-math standard-template structure checks; **reconstruction checks for every chapter in both languages** (2–3 recommended, at least 2 enforced stop-and-think blocks, insight naming, thinking-moves footer, formula anchor lines when display formulas exist; zh/en markers per Decision 18a); every-chapter static knowledge-check gate (FR-020/SC-015); all seven support pages per language per contract §2.8 (about-hello required H2 sections, glossary anchors/links, FAQ feedback link/placeholder, zh/en parity); bilingual parity (slugs/order/difficulty/prerequisites/graph IDs+edges/frontier structure/support-page sets); SC-006 body cross-path links (metadata resolve when present); mental_models/values coverage; mastery-loop artifacts; path-level rendered Mermaid graph nodes/edges match `graph.json` (SC-022); frontier freshness via `as_of` within 12 months OR `reviewed_at` ≤12 months old OR `historical: true`; SC-002 ≥90% chapter readability + SC-019 path-level FR-024 aggregate + English FK ≤12 + forbidden voice terms; full post-build HTML invariants (both languages, no raw delimiters, no CDN, local assets, lazy Mermaid, 404 base, canonical `.html`, per-language metadata). Validate against all `data-model.md` entities and rules 1–20.
- [X] T193 [P] Update `tests/test_validate_book.py`: valid six-path bilingual fixture + failure fixtures for each new validator check (path counts, non-math template, bilingual parity, cross-path links, supporting pages/§2.8 contract, Mermaid graph match, frontier freshness via reviewed_at/historical, English FK/readability); all tests green; record final test count.
- [X] T194 Run clean `mdbook build` → `python3 scripts/fix_book_urls.py` → `python3 scripts/validate_book.py` (all six paths, zh + en, 0 warnings) → `python3 -m unittest discover -s tests -v`; record readability metrics (SC-002 ≥90% chapter threshold + SC-019 path-level FR-024; English FK per chapter/path) and smoke-check all built pages in both languages (navigation, search, right-side TOC, lazy Mermaid, charts, 404, offline assets).
- [X] T195 Sync docs to full-book shipped state: `spec.md` (remove slice/deferral qualifiers, update Approved scope/status and Updated date), `plan.md`, `data-model.md`, `contracts/*`, `research.md` (decisions/outlines), `quickstart.md`, `AGENTS.md`, and `docs/designs/hello-world-ai-era-general-knowledge-book.md`; record final counts (paths/chapters/graphs/frontiers/tests) and full-gate results.
- [X] T196 Final full-book editorial gate review: record SC-014 (standalone paths, values modeled, recall hooks), SC-016 (chapter template coverage), SC-019 (bilingual voice/cognitive load), SC-024 (mastery routing), SC-025 (values case/reflection coverage), and SC-001/SC-011 full-book self-check evidence-protocol notes; mark all Phase 13–17 tasks complete after verification.

**Checkpoint**: All six paths ship in Chinese and English; all T140–T196 tasks checked; full-book gates recorded.

## Phase 18: User Story 6 — Switch Language and Keep Place (Priority: P1)

**Goal**: Implement the rust-lang.org/zh-CN/ and wiki-style language menu, dynamic active-language sidebar TOC replacement, equivalent-page switching, missing-translation fallback, and root-page language selection.

**Independent Test**: From a chapter or supporting page, open the language menu, choose another language, and verify the equivalent page opens with only the selected language's TOC in the DOM; verify fallback and root-page behavior via `tests/test_language_nav.mjs` and browser smoke.

### Tests for User Story 6

- [X] T197 [P] [US6] Create failing Node core tests in `tests/test_language_nav.mjs` using `node:test` (no npm dependencies) for language detection, registry entries, route-index capture, exact/nearest/home resolution, root selection, query preservation/hash dropping, and TOC replacement model; cover `data-model.md` `LanguageRoute.resolution`, `LanguageRoute.query`, `TocReplacementRule.routeIndex`, and `Language.homePath`.
- [X] T198 [US6] Create `assets/js/language-nav-core.js` pure module (browser global + CommonJS export) for active-language detection, language registry, route-index capture, exact/nearest/home resolution, and active-language `<ol>` replacement model; follow `data-model.md` `Language.code`, `Language.label`, `Language.shortLabel`, `Language.htmlLang`, `Language.homePath`, `Language.tocPrefix`, `LanguageRoute.currentLang`, `LanguageRoute.targetLang`, `LanguageRoute.currentRelativePath`, `LanguageRoute.targetPath`, `LanguageRoute.resolution`, `LanguageRoute.query`, `TocReplacementRule.activeLang`, `TocReplacementRule.neutralEntries`, `TocReplacementRule.fullTocSnapshot`, `TocReplacementRule.routeIndex`, `TocReplacementRule.removedLanguages`, `TocReplacementRule.preservedState`, and `contracts/navigation-contract.md` §1/§3.4.
- [X] T199 [US6] Update `assets/js/lang-switch.js` to inject the accessible language menu into `.right-buttons`/menu bar: native labels, `aria-haspopup`/`aria-expanded`/`aria-current`, active-language marker, root no-active state, keyboard/pointer navigation, Escape close and focus return; follow `data-model.md` `LanguageMenuState.languages`, `LanguageMenuState.activeCode`, `LanguageMenuState.open`, `LanguageMenuState.items` and `contracts/navigation-contract.md` §2/§3.3.
- [X] T200 [US6] Update `assets/js/lang-switch.js` for mdBook 0.5 dynamic TOC replacement: wait for `#mdbook-sidebar`/`mdbook-sidebar-scrollbox`, capture the full rendered `<ol class="chapter">` snapshot and route index, replace language-page TOC with neutral root + active-language rows, preserve `scrollTop`, active link, `path_to_root` hrefs, fold handlers, and `.on-this-page` rows; keep full TOC on root; follow `data-model.md` `TocReplacementRule.fullTocSnapshot`, `TocReplacementRule.routeIndex`, `TocReplacementRule.neutralEntries`, `TocReplacementRule.activeLang`, `TocReplacementRule.removedLanguages`, `TocReplacementRule.preservedState` and `contracts/navigation-contract.md` §3.2.
- [X] T201 [US6] Update `assets/js/lang-switch.js` language-switch click resolution: exact target page, nearest same-path chapter by order, then target-language home; root page → target-language `introduction.html`; drop localized hash and preserve query; follow `data-model.md` `LanguageRoute.currentLang`, `LanguageRoute.targetLang`, `LanguageRoute.currentRelativePath`, `LanguageRoute.targetPath`, `LanguageRoute.resolution`, `LanguageRoute.query`, `Language.homePath` and `contracts/navigation-contract.md` §3.4.
- [X] T202 [P] [US6] Update `assets/css/lang-switch.css` for language-menu popup, active marker, focus-visible state, responsive layout, and pre-replacement visibility guard/timeout so bilingual TOC does not flash; keep menu/mobile usable per `contracts/navigation-contract.md` §2/§3.2.
- [X] T203 [US6] Update `book.toml` `[output.html] additional-js` to load `assets/js/language-nav-core.js` before `assets/js/lang-switch.js` (deterministic order); keep existing Mermaid and page-TOC scripts unchanged.
- [X] T204 [P] [US6] Extend `scripts/validate_book.py` built-HTML checks: every built HTML page links language-navigation script/CSS; every supported language has a built `introduction.html` home; keep existing per-language metadata/asset checks; follow `data-model.md` §7 validation rules 1–2 and `contracts/navigation-contract.md` §4.
- [X] T205 [US6] Update `tests/test_validate_book.py` with valid and failure fixtures for the new built-HTML language-nav asset/home checks; keep all existing fixtures green and record the new total test count (depends on T204).
- [X] T206 [US6] Update `.github/workflows/book.yml` to add `actions/setup-node@v4` (Node 20) and run `node --test tests/test_language_nav.mjs` alongside the existing `mdbook build`/`fix_book_urls.py`/`validate_book.py`/Python unittest steps.
- [X] T207 [US6] Run clean verification: `mdbook build` → `python3 scripts/fix_book_urls.py` → `python3 scripts/validate_book.py` → `python3 -m unittest discover -s tests -v` → `node --test tests/test_language_nav.mjs`; fix failures and record results in `docs/specs/001-general-knowledge/quickstart.md`.

**Checkpoint**: User Story 6 works independently: language menu, active-language DOM-only TOC, exact/nearest/home switch, root selection, and automated tests pass.

## Phase 19: Polish & Cross-Cutting Concerns — Multilingual Navigation

**Purpose**: Browser smoke validation, documentation sync, and final cross-cutting checks for Phase 18.

- [X] T208 [P] Run the `docs/specs/001-general-knowledge/quickstart.md` §9 browser smoke checklist (zh/en TOC DOM, menu labels/current marker, exact switch, root selection, fallback, active link/fold/scroll/on-this-page, keyboard Escape/focus, mobile, no console errors/CDN); record results in `quickstart.md`.
- [X] T209 [P] Sync shipped documentation: update `AGENTS.md` (multilingual navigation commands/behavior), `docs/designs/hello-world-ai-era-general-knowledge-book.md`, and `docs/specs/001-general-knowledge/plan.md` status/record to reflect dynamic TOC replacement implementation; keep `contracts/navigation-contract.md` and `data-model.md` §7 aligned.
- [X] T210 Final verification: run `git diff --check`, confirm no runtime dependency/CDN was added, verify all Phase 18–19 checkboxes and data-model citations are complete, and update `docs/specs/001-general-knowledge/tasks.md` checkboxes/records.

**Checkpoint**: Multilingual navigation is implemented, documented, browser-smoke verified, and all T197–T210 tasks are complete.

## Phase 20: Consolidated Docs Sync & Style Canon (D11 step 1 — sync; 2026-12-25)

**Purpose**: One-shot downstream sync of every 2026-12-24/25 spec decision (CEO T4 + devex T4 + clarify FR-037) — spec stays the sole authority; every artifact below derives from it and carries `synced-to-spec:` stamps (validator check lands in T228).

- [X] T211 [P] Sync `docs/specs/001-general-knowledge/research.md`: record the 2026-12-24/25 sessions as decisions (D2 SC-030 numeric gate, D3 budgets + reading-speed constants, R1 naming, kernel boundary notes, six-path projection verification, canonical vocabulary, slop↔style boundary, devex DX decisions, clarify round); add VSI comparison receipts and AI-proof receipts as sourced research notes.
- [X] T212 [P] Bump `docs/specs/001-general-knowledge/contracts/authoring-contract.md` to v2.7: extend §8 with the pyramid × reconstruction unified rules (FR-021 two section shapes, SCQA opening, claim headings), Feynman restatement + 初三 bar + jargon density (FR-024), signature-voice boundary (SC-019); fix the frontmatter field-set contradiction and the orphan-check overclaim; add the R1 naming note and a v2.7 changelog.
- [X] T213 [P] Sync `docs/specs/001-general-knowledge/data-model.md`: SC-008 measured reading-time constants (zh ~350 chars/min, en ~200 words/min; `estimated_read_minutes` demoted to hint), §7 validation rules for the queued checks (unlisted-markdown, label uniqueness/consistency, freshness stamps, pyramid advisory subset, model-tag linkage report, kernel-page budgets), and the `docs/style-guide.md` entity per FR-037.
- [X] T214 [P] Sync `docs/specs/001-general-knowledge/plan.md`: mark the full book + multilingual navigation shipped, record the 2026-12-24/25 decision gates and the D11 implement sequence, map Phases 20–28 to US4/US2/US3/US7.
- [X] T215 [P] Sync `docs/specs/001-general-knowledge/quickstart.md`: §8 SC-030 pilot protocol skeleton (fixed thresholds, no post-hoc resets), the canonical-pipeline warning (stop live `mdbook serve`; build → fix_book_urls → validate), and a truthful §10 invariants list.
- [X] T216 Create `docs/style-guide.md` per FR-037: the six style sources (烧掉数学书 reconstruction kernel, 穷查理 dialogue-friendly tone, blog 仁言曰/five-part pattern, Feynman restatement, slop red-lines, plain-voice jargon budget), the pyramid × reconstruction structure in contributor terms, do/don't examples drawn from the slop-removal receipts, and Feynman restatement worked examples; every section carries `synced-to-spec:` stamps (entity per data-model.md, T213).
- [X] T217 Regenerate `AGENTS.md`: reference `.specify/memory/constitution.md` (the eight principles, esp. VIII Reconstruction Pedagogy, III Plain Language, VI Reader Enjoyment), present the entry→authority reading chain (AGENTS.md → constitution → spec.md → docs/style-guide.md → contracts/authoring-contract.md), include the canonical vocabulary (spec Session 2026-12-25) and current commands; remove the stale `.spec.md.swp` reference.
- [X] T218 Add the toolchain upgrade runbook to `docs/specs/001-general-knowledge/quickstart.md` (devex T6): pinned-version policy, known breakage surfaces (mathpunc shim, mdbook #2634/#2142), post-bump verify sequence (after T215 — same file).
- [X] T219 Local baseline for the book and `plan.md` recorded in `45b7f1704f80a41dbf3e8ba6867f21fa65137ab1`. No push. Identify the tested revision separately if corrections follow.

**Checkpoint**: All downstream artifacts agree with spec.md; freshness stamps in place (checked in T228); worktree committed with user approval.

## Phase 21: Validator Error Contract & DX Patches (D11 step 3 — patches)

**Purpose**: Make `validate_book.py` a first-class contributor tool (devex T1/T5, CEO T6/T7, eng T2, pyramid/model-tag advisory subset). Same-file tasks run in the listed order.

- [X] T220 Error-contract patch (devex T1/D5-B) in `scripts/validate_book.py` (+ `scripts/fix_book_urls.py`, `scripts/mathpunc_compat.py`): file:line numbers and fix hints on the ~15 hottest content checks, a single verdict line `OK — 0 errors, N warnings (advisory)`, `--help` flag documentation, aligned ERROR/WARN prefixes across the three scripts, documented exit codes (0 ok / 1 findings / 2 crash).
- [X] T221 Update `tests/test_validate_book.py` fixtures for the error contract (line-number presence, verdict line, flag help, prefix alignment); keep all existing fixtures green and record the new test count (depends on T220).
- [X] T222 Crash-safety + `--verbose` in `scripts/validate_book.py` (devex T5/D8): top-level exception handler with a compact trace (or log path), exit 2 on unexpected failure, `--verbose` full detail, crash-fixture test in `tests/test_validate_book.py`.
- [X] T223 Measured reading time in `scripts/validate_book.py` (CEO T7): compute per-chapter minutes from the language constants (data-model.md SC-008 per T213); demote frontmatter `estimated_read_minutes` to a hint; flag over-ceiling chapters as warnings with the one-time SC-008 re-baseline rule.
- [X] T224 Unlisted-markdown check in `scripts/validate_book.py` (CEO T6 remainder): flag any `.md` under `src/` that is neither in `SUMMARY.md` nor a canonical dir/page (orphan-recurrence guard; the 18 stubs were deleted 2026-12-25); fixtures in `tests/test_validate_book.py`.
- [X] T225 Label checks in `scripts/validate_book.py` (eng T2): zh/en Part-label pairwise uniqueness and README/introduction/learning_path vs PART_LABELS consistency; fixtures in `tests/test_validate_book.py`.
- [X] T226 Pyramid advisory subset in `scripts/validate_book.py` (FR-021): chapter-opening operational-preview presence (你会学到什么 capability-promise pattern), a heading-claim pattern report, and a suspicious-first-sentence report (question/transition/scene-clause openers in argument sections) — warning-level, advisory; fixtures in `tests/test_validate_book.py`.
- [X] T227 Model-tag↔body linkage report in `scripts/validate_book.py` (slop-removal T1a): heuristic warning when a frontmatter `models` tag has no anchor (English ID or zh name) in the chapter body; fixtures in `tests/test_validate_book.py`.
- [X] T228 Freshness guard in `scripts/validate_book.py` (devex T3/D10): `synced-to-spec:` stamp presence and spec-version match on `AGENTS.md`, `contracts/authoring-contract.md`, `quickstart.md`, `tasks.md`, and `docs/style-guide.md`, with a fix hint (depends on the T216/T217 artifacts).
- [X] T229 Break-it-on-purpose worked example in `docs/specs/001-general-knowledge/quickstart.md` §4.5 (devex T2/D6): three seeded mistakes, verbatim upgraded validator output (post-T220), fixes, and exit-code semantics (depends on T220).

**Checkpoint**: `mdbook build → fix_book_urls.py → validate_book.py` gives line-numbered, fix-hinted, single-verdict output; all fixture tests green.

## Phase 22: User Story 4 — Voice & Reading Experience Pass (Priority: P1 content)

**Goal**: Every chapter meets the pyramid × reconstruction unified structure (FR-021) and the plain-voice rules (FR-024); the introduction delivers the four entry modes (FR-034).

**Independent Test**: validator advisory reports (T226) come back clean or explicitly waived; editorial acceptance (T234) records 初三-bar verdicts for all 108 chapters + support pages.

- [X] T230 [US4] Pyramid editorial pass, Chinese chapters (`src/zh/**`, 54 chapters): argument sections (历史脉络/核心概念 H3/仁言曰/小结) get topic-sentence first lines (math H3s are the priority — 2026-12-25 audit: ~33–50% conform), 你会学到什么 bullets become capability promises ("读完你能自己重新推导出 X"), headings state claims not category words; reconstruction sections (开篇/常见误区/实例/实践应用) stay as-is per FR-021(b).
- [X] T231 [P] [US4] Pyramid editorial pass, English chapters (`src/en/**`, 54 chapters) — mirror of T230.
- [X] T232 [P] [US4] Rewrite `src/zh/introduction.md`, `src/en/introduction.md`, `src/zh/learning_path.md`, `src/en/learning_path.md` (CEO T8 + FR-034): six paths + nine support pages, four entry modes (内核先行/地图先行/问题先行/线性), four-layer progress; retire the 十四篇 legacy copy (introduction:97).
- [X] T233 [US4] Reader-facing OS-metaphor alignment to SC-029 in `src/{zh,en}/philosophy/05-stoicism-control.md` and `src/{zh,en}/common-sense/08-comprehensive-review.md`: at most one metaphor per book with a boundary note (borrow the "系统是拿来用的，不是拿来一次做对的" grounding) (after T230/T231 — same files).
- [X] T234 [US4] Editorial acceptance sweep per SC-019/FR-024: for each of the 108 chapters + support pages, record the four-layer acceptance verdict (machine checks / editorial voice+slop+pyramid semantics / 初三 comprehension bar with Feynman restatement present / SC-030 sampling pending); log in `docs/specs/001-general-knowledge/research.md`.

**Checkpoint**: US4 verifiable standalone — advisory reports clean, acceptance log complete, intro/entry modes live in both languages.

## Phase 23: User Story 2 — Evidence & Modern Proof Examples (Priority: P2 content)

**Goal**: The latest AI proof/deduction research enters the book through existing mechanisms only (clarify Q5 = A): worked examples in chapters + frontier entries, evidence-labeled and sourced.

**Independent Test**: anchor chapters carry evidence labels + frontmatter sources for every AI-proof claim; frontier pages list the entries with sources; no new page/section types appear.

- [X] T235 [US2] Add 2–4 AI-proof anchor examples to math proof chapters and philosophy logic/epistemology chapters (bilingual; exact chapters chosen from `graph.json` coverage): the AlphaProof trust mechanism (kernel-checked stepwise proof ≅ student re-derivation — fits the 你刚才发现了什么 slot), the IMO 2024 silver → 2025 official gold → 2026 perfect arc (generation vs verification separation), with FR-036 honesty (formal validity ≠ faithful translation); evidence labels + frontmatter `sources` per contracts/authoring-contract.md §3.
- [X] T236 [P] [US2] Update `src/{zh,en}/math/frontier.md` and `src/{zh,en}/philosophy/frontier.md` with AI proof/deduction entries: AlphaProof (Nature 2025), AlphaGeometry (Nature 2024), FunSearch (Nature 2024), GNoME (Nature 2023), Lean/mathlib ecosystem scale, 2026 critiques (Klowden & Tao; Bastounis et al.) — each with sources.

**Checkpoint**: US2 verifiable standalone — anchors and frontier entries present, sourced, evidence-labeled; validator green.

## Phase 24: User Story 3 — Models & Navigation Hygiene (Priority: P1 pre-pilot)

**Goal**: Naming collisions fixed (R1), chapter titles honest, model tags anchored, prerequisite edges consistent — all measurable by the T225/T227 checks.

**Independent Test**: T225 label checks green with the new 实践·Practice pair; T227 linkage report clean after the teach-or-untag pass; learning_path tables match graph.json edges.

- [X] T237 [US3] Apply the R1 label fix (default pair 实践·Practice) across the ~10 label surfaces (eng T1 file list): `src/SUMMARY.md`, `scripts/validate_book.py` PART_LABELS, `src/README.md`, `src/{zh,en}/introduction.md`, `src/{zh,en}/learning_path.md`, `src/{zh,en}/common-sense/frontier.md`, chapter self-references, `src/{zh,en}/mental_models.md`, `src/{zh,en}/values.md`, `src/{zh,en}/about-hello.md`; final pair confirmed at sync; verify with T225.
- [X] T238 [US3] Retitle the mismatched `src/{zh,en}/common-sense/04-collaboration.md` (office-flavored title vs student-group body, eng T4); update `src/SUMMARY.md` and `src/{zh,en}/common-sense/graph.json` labels (graph fields per data-model.md §4).
- [X] T239 [US3] Model-tag teach-or-untag editorial pass over the 58 flagged zh tags (42 strong/16 weak heuristic) + the en mirror audit: teach-with-anchor (term introduced + Feynman restatement) or untag; rerun T227 until clean.
- [X] T240 [US3] Concept-edge rework (FR-035 debt; receipt: `src/zh/learning_path.md` prereq table says math/09←04 but `src/zh/math/graph.json` says 08→09): reconcile prerequisite tables with graph.json edges across all six paths, bilingual.

**Checkpoint**: US3 verifiable standalone — label/linkage/graph checks green in both languages.

## Phase 25: User Story 7 — Kernel & Independent-Capability Layer (FR-031–036; pilot prerequisite)

**Goal**: The 5+1 kernel becomes reader-facing: `world_logic.md` + `independent_capability.md` in both languages within D3 budgets, with the One-Page Kernel Checklist and the 7↔5 ownership map.

**Independent Test**: new pages build, pass D3 budget gates (measured via T223 constants), pass parity and checklist-element gates (T247); SC-030 can run on the 108 chapters + kernel/loop pages.

- [X] T241 [P] [US7] Author `src/zh/world_logic.md` (D3: ≤4,500 zh chars): the 5+1 kernel multi-lens map with microkernel framing, scenario fields (FR-033 verbs), the One-Page Kernel Checklist H3 (20 prompts + 7 loop steps + ≤8 misjudgment links, hard cap 35 per FR-032(g)), and the 阅读路径与延伸阅读 H2 (optional, never required).
- [X] T242 [P] [US7] Author `src/en/world_logic.md` (D3: ≤3,000 en words) — parity with T241.
- [X] T243 [P] [US7] Author `src/zh/independent_capability.md` (D3: ≤7,000 zh chars): the practice/verification loop protocol with Life-scenario preconditions and substitute protocols, path projects as six-field blocks with scenario verbs, HITL framing.
- [X] T244 [P] [US7] Author `src/en/independent_capability.md` (D3: ≤4,500 en words) — parity with T243.
- [X] T245 [P] [US7] Write the explicit 7↔5 ownership map (spec Session 2026-12-24) into `src/{zh,en}/mental_models.md`: the old seven canonical models → five invariants + loop steps, adding the game/incentive model ID for society content.
- [X] T246 [US7] Integrate the new pages: `src/SUMMARY.md`, `src/README.md`, `src/{zh,en}/learning_path.md` entries + frontmatter per data-model.md §2 (depends on T241–T244).
- [X] T247 [US7] Validator additions in `scripts/validate_book.py` (+ `tests/test_validate_book.py`): world_logic/independent_capability presence, D3 budget gates via measured constants, checklist element counts, bilingual parity.
- [X] T248 [US7] Full verification: `mdbook build → fix_book_urls.py → validate_book.py → unittest → node --test`; record results in `docs/specs/001-general-knowledge/quickstart.md`.

**Checkpoint**: US7 verifiable standalone — kernel/loop pages live in both languages, budgets and parity green.

## Phase 26: Persona Review, Positioning & Eng Re-Review (cross-cutting)

**Purpose**: The clarify Q4 five-lens red-team review and the D11 eng re-review checkpoint (the devex verdict requires T1–T4 remediation landed: Phases 20–21 + docs).

- [X] T249 Five-lens persona red-team review (马斯克=工程第一性拆解、芒格=思维模型格栅、巴菲特=概率与决策、爱因斯坦=从零物理推导、初三学生=target-reader comprehension lens): each lens reads 3–4 sampled chapters; honest strengths/gaps/non-goals; report recorded in `docs/specs/001-general-knowledge/research.md` (dated review appendix).
- [X] T250 Write the positioning statement into `docs/specs/001-general-knowledge/spec.md`: the VSI verdict — same audience gap as Oxford VSI, opposite rhetorical method (reconstruction vs expert summary), stronger structural discipline (pedagogy + knowledge graphs + bilingual parity that VSI lacks); honest gaps (single-topic expert depth; real-reader validation pending SC-030).
- [X] T251 Run the `/plan-eng-review` re-review checkpoint after Phases 20–25 land; record the verdict and append any new remediation tasks back into this file.

**Checkpoint**: positioning statement in spec; eng re-review verdict recorded; no unresolved P1 findings.

## Phase 27: SC-030 Pilot (D2 numeric gate)

**Purpose** — Test one path of the frozen 108-chapter edition with the shared kernel guide and fixed SC-030 rules.

- [X] T252 [US1] After T219 and T284, freeze the path, revision, eight keyed questions, verification card, misconception probes, unseen transfer case and scoring sheet in `quickstart.md` §8 (SC-030).
**Editorial follow-up completed** — [Seven simulated perspectives](pilot/simulation.md) and five bilingual math corrections verified before enrollment. Use the updated source fingerprint in §8. Simulated cases do not count toward T253.

**Baseline model reassessment completed** — Of 19 held pairs, 15 passed reassessment. The final four passed after rewriting their core cases and graph criteria. See [Decision 34D](research.md#baseline-judgments--t284) for prior scores and limits. T285 owns their later placement.

**Pre-enrollment self-check review completed** — [FR-016(d) paired ledger](independent-review.md). Math 14 pairs, Philosophy 8, Nature 8, Society 8, Life 8 and Practice 8. M1 forms and scoring are unchanged. Reassess changed target chapters under T299–T300 after the pilot gate.

**Synthetic rehearsal only** — [Paired scoring and calculus counterexamples](pilot/rehearsal.md) exercise the frozen rules. T253 and T254 remain pending real observations.

**M1 checkpoint** — [Administration and scoring](quickstart.md#8-sc-030-pre-registered-reader-pilot-numeric-gate) and [form hashes](pilot/M1.sha256) are frozen. The remaining T253 batches are enrollment with anonymous labels, baseline probes and timed reading, immediate responses, then day-seven retest and separate transfer. Keep the denominator fixed across batches.

**Pre-migration review completed** · [54 deletion tests, seven simulated checks and scope of formal verification](pre-migration-review.md). Repaired Math 09 and Nature 01/03 before distribution. Rebuilt both M1 packages. No enrollment or promotion to the target edition.

Preparation for T253 · `python3 scripts/pack_m1_reader.py` builds the offline reader archive for use after the pre-test. Keep it separate from the [facilitator worksheet](pilot/host.html) for anonymous pairing and per-chapter medians. This optional print aid sits outside the five frozen M1 forms. No observations collected.

- [X] T321 [US1] Add the optional [M1 arithmetic cross-check](pilot/checks.md) with version, pairing, timing, denominator, deviation and simulation tests. This preparation supplies no T253 observations or T254 verdict.
- [ ] T253 [US1] Administer T252 to 8–12 anonymous 初三 readers. Record paired immediate and day-7 results, observed times and separate transfer in `quickstart.md` §8. Arrange external recruitment only with authorization.
- [ ] T254 [US1] Apply all four SC-030 rules to T253 in `quickstart.md` §8 and record the verdict in `spec.md`. Missing data means pending. Failure requires correction and repeat under unchanged thresholds.

**Checkpoint**: pilot verdict recorded; baseline replacement requires a recorded pass.

## Phase 28: 118/9 Candidate Migration & ID Rename

**Purpose** — Coordinate 118 chapters with nine guides per language in `src/`. Keep release pending.

- [X] T255 In the isolated candidate, inventory old URLs and fragments. T285 locks successor slugs and dispositions against `plan.md` and `research.md` Decision 34. Include all moved pages beyond the 18 known legacy pages.
- [X] T256 Integrate Phases 35–41 into `src/SUMMARY.md`, `src/README.md` and both local candidate language trees together after the story checks. Reconcile aliases, labels and counts. Keep the previous edition available.
- [X] T257 Verify the candidate with `scripts/validate_book.py`, `tests/test_validate_book.py` and `tests/test_language_nav.mjs`. Include stale labels, missing aliases, cyclic prerequisites, wrong-language redirects and count drift as negative cases.
- [ ] T258 After Phase 42 record release or hold in `quickstart.md`. Sync `AGENTS.md` and `docs/style-guide.md` to the verified edition. Do not imply publication or a pilot pass without evidence.

**Exit condition (pending)**: T258 records evidence for the entire candidate after Phase 42.

## Phase 29: 零跳步推导链过账（2026-12-25 derivation-chain clarify；执行与 Phase 22 内容过账同批——同文件一次编辑）

**Purpose**: Retrofit the zero-skipped-step rule (FR-016, 2026-12-25 clarify) into existing chapters per the audit receipts (calculus chapters 0/3 and 0/4 numeric antecedents), bilingual; fix the two companion defects (stale chapter pointers, faded-completion operationalization).

- [X] T259 [US4] Zero-skip retro for the calculus chapters `src/{zh,en}/math/12-calculus-rates.md` and `src/{zh,en}/math/13-calculus-accumulation.md`: rewrite the worked examples as fully numeric chains — difference quotient computed from two real points plus a Δx = 0.1/0.01/0.001 convergence sequence; real rectangle sums plus a narrowing sequence plus a numeric FTC cross-check (verify 32 by rectangles); name every algebra move (expand ½g(t+h)² fully; divide-by-h and take-limit as separate named steps); add a numeric chain re-walk to the chapter self-checks (math/03 is the in-repo exemplar; per the FR-016 zero-skipped-step clause).
- [X] T260 [US4] Zero-skip retro for remaining math chapters per audit + machine report: `src/{zh,en}/math/01-probability-intuition.md` gets a frequency convergence sequence (n=10→0.7, n=100, n=1000) and a calculator-checkable 实例; other chapters follow the T262 advisory report.
- [X] T261 [US4] Zero-skip retro for non-math core formulas (FR-016 tier): `src/{zh,en}/nature/01-systems-beauty.md` adds a t=0/10/20-min stock table for the stock-accumulation relation; society/common-sense quantitative chapters per the core-formula tier (the 1–2 formulas carrying the chapter's key argument).
- [X] T262 Validator heuristic in `scripts/validate_book.py` (+ `tests/test_validate_book.py`): in math chapters, display formulas containing lim/Σ/derivative/integral notation must be preceded in-section by a numeric antecedent (a 3+ element sequence with 10× spacing, or a digit-bearing arithmetic chain); derivation-verb self-check answers must contain at least one digit — advisory warnings per the FR-016 verification split (follows the Phase 21 error-contract conventions).
- [X] T263 Companion fixes: stale chapter pointers in `src/{zh,en}/math/13-calculus-accumulation.md` (L50/L110/L152) and `src/{zh,en}/math/14-comprehensive-self-check.md` (mermaid L110-111, L201) — old "07/08 章" references left by renumbering; and operationalize faded completion in `docs/specs/001-general-knowledge/contracts/authoring-contract.md` §8.3 (the spec 章节重建 Q&A mandate, never operationalized; chapters implement it via T259/T260).

**Checkpoint**: machine advisory report clean or explicitly waived; calculus worked examples calculator-checkable end to end; both languages green.

## Dependencies & Execution Order

- Setup blocks Foundational; Foundational blocks content validation.
- Charts (T010–T014, T123) and support pages can be authored in parallel with chapters; chapters must exist before graph/frontier and final validation.
- US2–US5 pass over US1 content in order, but can be run immediately after content lands.
- Deployment workflow (TR-05) can be authored in parallel; final validation (T056/T086) runs after all content and assets exist.
- Phase 9 (T106–T110) is complete; Phase 10 (T111–T115) can run in parallel with Phase 11.
- Phase 11 (14-chapter expansion): T116–T118, T126, T127 (new chapters) and T123 (SVGs) are parallel. T119 (renumber) must complete before T120 (SUMMARY/learning_path), T121 (graph), T128 (反比例 weave into the renamed 11-functions-modeling). T122 (validator) runs last after all files exist. T124–T125 are documentation updates after everything lands.
- Phase 12 (post-analysis remediation): T129–T130 (validator/tests) and T131–T134 (spec/plan/contract/quickstart/template sync) are independent; T135–T139 (full validation, design/constitution sync, cleanup) run last.
- Full-book backlog (Phases 13–17, T140–T196, complete): Phase 13 (English math) and Phase 14 (secondary support pages) follow the Chinese math slice; Phase 15 depends on T151 (locked five-path outlines), and Phase 16 starts per path once its Chinese path exists (T172 after T152, T175 after T156, T178 after T160, T181 after T164, T184 after T168). Phase 17 depends on Phases 13–16; T192–T196 run after all content, graphs, and frontiers exist. The retired `TODOS.md` content now lives in these phases.
- Multilingual navigation (Phases 18–19, T197–T210): T197 (failing Node tests) runs first; T198 creates the pure core module; T199–T201 depend on T198; T202, T203, T204, and T206 can run in parallel after T198; T205 depends on T204; T207 runs after T198–T206; T208–T210 run after T207.
- Review-queue consolidation (Phases 20–29, T211–T263; Phase 20 complete; D11 order): Phase 20 sync (T211–T217 parallel across distinct files; T218 after T215 — same file — all complete 2026-12-25) → T219 commit (user approval gate) → Phase 21 validator patches (same-file sequence T220 → T221 → T222–T228; T228 needs the T216/T217 artifacts; T229 needs T220) → Phases 22–24 content passes (US4/US2/US3 run in parallel per story; T231 mirrors T230; T233 after T230/T231 — same files; T237 verifies with T225; T239 verifies with T227) → Phase 25 US7 kernel pages (T241–T245 parallel; T246 after T241–T244; T247–T248 last) → Phase 26 (T249–T251 need Phases 20–25) → Phase 27 pilot (needs T241–T248 kernel/loop pages + T252 protocol; R1 label fix T237 is pre-pilot) → Phase 28 migration (strictly post-pilot per D2).
- Zero-skip retrofit (Phase 29, T259–T263, 2026-12-25 clarify): executes with the Phase 22 content wave (same chapter files — one editorial pass per chapter covers pyramid + zero-skip + acceptance); T262 follows the Phase 21 error-contract conventions; T263's contract part (faded-completion rule) precedes T259/T260 chapter implementation; T259 is the highest-priority content task in the wave (worst audit receipts).

### Multilingual Navigation Mapping (Phases 18–19)

| Task | US | Phase served |
|---|---|---|
| T197 | US6 | Failing Node core tests for language detection, route resolution, TOC replacement model |
| T198–T201 | US6 | Pure core module, accessible language menu, dynamic TOC replacement, route/fallback/root behavior |
| T202–T203 | US6 | Menu/TOC CSS and deterministic script loading |
| T204–T206 | US6 | Built-HTML validator checks, fixture tests, CI Node test step |
| T207 | US6 | Clean build/validator/Python/Node verification |
| T208–T210 | — | Browser smoke, docs sync, final cross-cutting verification (Polish) |

### User Story Mapping (Phase 11)

| Task | US | Phase served |
|---|---|---|
| T116–T118, T126, T127, T123, T124, T128 | US1 | Explore a Knowledge Topic from Foundation to Breadth (math path content) |
| T119 | US1 | Path restructure (renumbering, cross-references) |
| T120 | US5 | Multi-Level Learning Paths (learning_path/SUMMARY) |
| T121 | US3 | Navigate Across Knowledge Domains (graph.json) |
| T122, T125 | — | Cross-cutting validation infrastructure / docs (polish) |
| T111–T115 | — | Phase 10 Polish (validator hardening, tests, doc sync) |
| T131–T133 | US4 | Cross-artifact spec/plan/contract/quickstart sync (post-analysis) |
| T129–T130, T134–T135 | — | Phase 12 validator/test hardening, template sync, final validation |
| T136–T139 | — | Phase 12 follow-up doc/constitution sync, cleanup, final validation |

### Full-Book Backlog Mapping (Phases 13–17, complete)

| Task | US | Phase served |
|---|---|---|
| T140–T146 | US4/US1/US3 | English math slice translation, bilingual parity, readability metrics |
| T147–T150 | US2 | Secondary supporting pages (about-hello, FAQ, glossary) |
| T151–T171 | US1/US3/US5 | Five Chinese paths: outlines, chapters, graphs, frontiers, support-page integration |
| T172–T186 | US4/US3/US5 | Five English paths: translation, graph/frontier parity, English support pages |
| T187–T191 | US4/US3/US2 | Full-book SUMMARY/README, mental_models/values/learning_path, cross-path links, evidence audit |
| T192–T196 | — | Full-book validator/tests, final validation, docs sync, editorial gates |

### Review-Queue Consolidated Mapping (Phases 20–32; T211–T218, T220–T229, T230–T251, T259–T282 complete; T219 and T252/T255–T257 complete; T253–T254 and T258 externally pending)

| Task | US | Phase served |
|---|---|---|
| T211–T218 | — | Consolidated docs sync + style canon (docs/style-guide.md) + AGENTS.md constitution chain (cross-cutting) — complete 2026-12-25 |
| T219 | — | Commit checkpoint (user approval gate, CEO T3) |
| T220–T229 | — | Validator error contract, crash-safety, measured reading time, unlisted-markdown/label/freshness/pyramid/model-tag checks, worked example §4.5 (cross-cutting infrastructure) |
| T230–T234 | US4 | Pyramid editorial pass, intro/entry-modes rewrite, OS-metaphor alignment, editorial acceptance sweep |
| T235–T236 | US2 | AI-proof modern examples + math/philosophy frontier updates |
| T237–T240 | US3 | R1 label fix, common-sense/04 retitle, model-tag teach-or-untag, concept-edge rework |
| T241–T248 | US7 | world_logic + independent_capability pages, One-Page Kernel Checklist, 7↔5 ownership map, integration gates |
| T249–T251 | — | Five-lens persona review, spec positioning statement, /plan-eng-review re-run checkpoint — complete 2026-12-26 |
| T252–T254 | — | SC-030 pre-registered pilot (protocol, execution, verdict) |
| T255–T258 | — | 118/9 migration + common-sense ID rename (post-pilot) |
| T259–T263 | US4 | Zero-skipped-step derivation-chain retrofit (calculus chapters first, math/03 exemplar) + stale chapter pointers + faded-completion operationalization |
| T264–T269 | US1/US4/US7 | Phase 30 Convergence: SC-008 tiered re-baseline, path practice project blocks + learning_path entries, canonical Content Ownership Map (Decision 33), gated path-project heading check, about-hello progression, status reconciliation — complete 2026-12-26 |
| T270–T274 | US1/US4/US7 | Phase 31 Hamming methodology intake (representation shift, prepared-mind/failure narratives, three retrieval hooks, validity/redundancy, fundamentals admission test) — complete 2026-12-26 |
| T275–T282 | US1/US2/US3/US4/US5 | Phase 26 review remediation: stale counters, contract H3, content/attribution fixes, evidence labels, tag integrity, 初三 glosses, reconstruction/decision completions, cleanup — complete 2026-12-26 |

---

## Implementation Strategy

### Implementation history through Phase 203

- Phases 1–11 (T001–T128) are **complete**: the 14-chapter Chinese math slice is built, validated (validator OK, 32/32 tests, build green), and review-cleared (CEO + Eng).
- Phase 12 (T129–T139, post-analysis remediation + follow-up sync) is **complete**: 4 fixture tests added (28→32); validator enforces ≥2 停下来想一想 blocks, insight naming, thinking-moves footer, and the reader-page curriculum constraint; spec/plan/data-model/contracts/research/quickstart/AGENTS synced.
- T069B (repository owner SC-019 editorial sign-off) was recorded 2026-12-20.
- Phases 13–17 (T140–T196, 57 tasks) are **complete** (full book shipped 2026-12-20): English math slice (Phase 13), secondary support pages (Phase 14), the remaining five paths in Chinese (Phase 15) and English (Phase 16), and full-book integration/validation gates (Phase 17).
- Phases 18–19 (T197–T210, multilingual navigation) are **complete** (2026-12-20).
- Phase 20 (T211–T218, docs sync, 2026-12-25) and Phase 21 (T220–T229, validator error contract + advisory/guard checks + §4.5 worked example, 2026-12-26) are **complete**; Phase 22 (T230–T234, pyramid editorial pass + intro/entry-modes rewrite + acceptance sweep) and Phase 29 (T259–T263, zero-skip retrofit + T262 heuristic + contract §8.3) are **complete** (2026-12-26); Phases 23–24 (T235–T240, AI-proof anchors + frontier updates + R1 label fix + common-sense/04 retitle + model-tag teach-or-untag + concept-edge rework), Phase 25 (T241–T248, world_logic + independent_capability support pages, One-Page Kernel Checklist, 7↔5 ownership map, integration + validator gates), Phase 26 (T249–T251, five-lens persona red-team review + positioning statement + engineering re-review checkpoint) and Phase 30 Convergence (T264–T269, SC-008 tiered re-baseline + path practice project blocks + canonical Content Ownership Map + gated heading check + about-hello progression + status reconciliation), Phase 31 Hamming Methodology Intake (T270–T274, representation-shift naming + prepared-mind/failure narratives + three retrieval hooks + capability validity/redundancy extensions + fundamentals-test labels) and Phase 32 Phase-26 remediation (T275–T282, stale counters + contract third H3 + attribution/evidence/tag/gloss/decision-loop/cleanup fixes) are **complete** (2026-12-26); T219 (commit gate), T252 and T255–T257 are complete; within Phases 27–28, T253–T254 and T258 remain externally pending (T253/T254 need authorized reader observations; T258 needs the recorded decision), and later external tasks T311, T314, T346, T350, T354, T358 and T371 remain open. D11 was the original sequence. The local migration preceded pilot observations. M1 remains frozen and the public replacement is on hold.

### Incremental Delivery (completed 2026-12-20)

1. **Phase 10 — validation hardening** (T111–T115): done — discovery checks + tests (26→28), tightened evidence-label/voice matching, quickstart/AGENTS sync.
2. **Phase 11 — 14-chapter expansion** (T116–T128): done — 5 new chapters, 2 weave-ins, renumbering, SUMMARY/learning_path/graph.json/introduction/README/mental_models, 5 new SVGs (10 total), validator 14-chapter outline + order-14 gate.
3. **Phase 12 — post-analysis remediation** (T129–T139): done — validator/test hardening, cross-artifact sync, design/constitution sync, swap cleanup.
4. **STOP and VALIDATE**: `mdbook build` → `fix_book_urls.py` → `validate_book.py` (14 chapters) → `unittest` (32 tests) → smoke check all 14 pages.

### Parallel Example: User Story 1 (Phase 11 Step A)

```bash
# Launch all new chapter tasks together (different files, no dependencies):
Task: "Create src/zh/math/05-similar-triangles.md (T116)"
Task: "Create src/zh/math/06-pythagorean-theorem.md (T117)"
Task: "Create src/zh/math/07-circles.md (T118)"
Task: "Create src/zh/math/08-rotation-projection.md (T126)"
Task: "Create src/zh/math/10-quadratic-families.md (T127)"
Task: "Create five SVG charts in src/images/ (T123)"
```

### Full-Book Delivery Order (complete, Phases 13–17)

1. **Phase 13 — English math slice** (T140–T146): define English markers → translate chapters/graph/frontier/support pages → SUMMARY/lang-switch → validator/tests → docs/metrics.
2. **Phase 14 — secondary support pages** (T147–T150): about-hello/FAQ/glossary zh + en → navigation → validator/tests.
3. **Phase 15 — five Chinese paths** (T151–T171): lock outlines (T151) → author each path + graph + frontier + support-page integration (per-path 4-task groups).
4. **Phase 16 — five English paths** (T172–T186): translate each path once its Chinese counterpart exists → English support-page integration.
5. **Phase 17 — full-book integration** (T187–T196): SUMMARY/README, mental_models/values/learning_path, cross-path links, evidence audit → full-book validator/tests → final build/metrics/smoke → docs sync → editorial gates.

### Multilingual Navigation Delivery Order (Phases 18–19)

1. **Phase 18 — User Story 6** (T197–T207): write failing Node core tests → create `language-nav-core.js` → wire menu, dynamic TOC replacement, and route/fallback behavior in `lang-switch.js` → CSS/book.toml → validator/fixture tests/CI → clean build/validate/tests.
2. **Phase 19 — Polish** (T208–T210): browser smoke per `quickstart.md` §9 → sync AGENTS/design/plan docs → final diff/no-CDN/task-record check.

### Parallel Opportunities

- Phase 10 tasks T111–T114 are `[P]` (disjoint files: validator vs tests vs docs).
- Phase 11 chapter tasks T116, T117, T118, T126, T127 and SVG task T123 are `[P]` (distinct files).
- Phase 11 T120, T121, T128 can run in parallel after T119.
- Phase 10 and Phase 11 are fully independent streams.
- Phase 12: T129–T130 (validator/tests) and T131–T134 (docs/template) are independent streams; T135 runs last.
- Phase 13: T141, T142, T143 (chapters/graph/frontier/support pages) can run in parallel after T140; T144–T146 follow.
- Phase 14: T147 and T148 can run in parallel; T149–T150 follow.
- Phase 15: after T151, the five paths (T152–T155, T156–T159, T160–T163, T164–T167, T168–T171) are independent; within a path the chapter group runs before its graph/frontier/support integration.
- Phase 16: the five translation groups can run in parallel after their Chinese path exists; Phase 17 tasks T187–T191 are independent streams, with T192–T196 last.
- Phase 18: T197 (tests) first; T198 core; T199–T201 depend on T198; T202/T203/T204/T206 can run in parallel; T205 after T204; T207 last. Phase 19: T208/T209 parallel after T207; T210 last.

---

## Notes

- `[P]` = different files, no dependencies on incomplete tasks.
- Phase 12 (T129–T139) was added after `/speckit.analyze` on 2026-12-20; Phase 12 tasks are complete. Phases 13–17 (T140–T196) are the migrated full-book backlog (complete 2026-12-20). The old `TODOS.md` was retired on 2026-12-20; earlier completed-task notes mentioning it (TR-01, T137) record the file's history before retirement.
- `[US*]` labels map tasks to spec.md user stories (US1–US5); Phase 10 and cross-cutting infra tasks are unlabeled (Polish).
- Completed task entries (101 zero-padded T001–T139 tasks plus 8 legacy review tasks TR-01–TR-08; 109 entries) are marked `[X]` and preserved for traceability; do not renumber them. Phases 13–19 (T140–T210), the Phase 20 docs-sync tasks (T211–T218), the Phase 21 validator tasks (T220–T229), the Phase 22 content-pass tasks (T230–T234), the Phase 23–24 content/hygiene tasks (T235–T240), the Phase 25 kernel-layer tasks (T241–T248), the Phase 26 review tasks (T249–T251), the Phase 29 zero-skip tasks (T259–T263), and the Phase 30 Convergence tasks (T264–T269), the Phase 31 Hamming Methodology Intake tasks (T270–T274), and the Phase 32 Phase-26 remediation tasks (T275–T282) are also complete `[X]`; see Current review status and Phase 204 for reopened work. The external evidence and decision tasks remain open.
- Every chapter (all six paths, both languages) must follow `contracts/authoring-contract.md` §8.3 (reconstruction methodology; Decision 18a bilingual markers) and the validator's discovery-element + knowledge-check checks; non-math chapters follow the standard cognitive-science template (FR-021) and embed the reconstruction elements inside it.
- All factual/historical claims in new chapters must follow research.md Decision 16c/16d (hedge legends, cite verified primary sources); the five-path outlines in Decision 19 must cite verified sources per path.
- Reader-facing pages present plain knowledge content — no curriculum-mapping table, no 初三 curriculum-alignment claims (clarification Q5, FR-015).
- Multilingual navigation tasks T197–T210 were added on 2026-12-20 (Phases 18–19) and are complete (`[X]`); they implement FR-011/SC-007/US6 with dynamic TOC replacement per `contracts/navigation-contract.md` and `research.md` Decision 21.

## Phase 30: Convergence

Convergence run 2026-12-26 (after Phases 20–21 completed): gaps found between spec/plan and the current tree that no open task owned. One task per actionable finding, HIGH → LOW.

- [X] T264 [US4] Record the formal SC-008 one-time re-baseline decision and rationale from the 2026-12-26 measured baseline (all 108 chapters exceed the 5.0-minute ceiling) — new ceiling or layered reading-time tiers — in `docs/specs/001-general-knowledge/spec.md` (SC-008) and `docs/specs/001-general-knowledge/quickstart.md` §8, before the SC-030 pilot; thresholds frozen afterward per D2 per SC-008 (missing)
- [X] T265 [US7] Integrate the independent-capability layer into existing chapters: add the compact `## 路径实践项目` / `## Path Practice Project` block (≤6 fields: scenario 在哪儿用 verb gloss + goal, deliverable, success criteria, feedback source, link to the full brief in `independent_capability.md`) to every path-end review chapter after `## 小结与下一步` / `## Summary & Next Steps` and before the closing comprehensive-review/self-check section (12 existing chapters: `src/{zh,en}/{philosophy,society,life,common-sense,nature}/08-comprehensive-review.md` and `src/{zh,en}/math/14-comprehensive-self-check.md`; math reuses `自己重新发明` with no competing block), embed the compact `**实践反馈**` / `**Practice feedback**` prompt inside the existing `## 实践应用` / `## Practical Takeaway` of new/reshaped content modules, and list the projects/checkpoints in `learning_path.md` (honor Decision 23g's order-9 sequencing note) per FR-033, SC-027 (missing)
- [X] T266 [US7] Author the canonical Content Ownership Map (FR-035 key entity / SC-029): a single canonical MECE map covering `math` and all 14 math modules, all non-math chapters/modules, all nine support pages, kernel/capability entities, every model ID (legacy seven lenses, `feedback-loops` single-ID resolution, `metacognitive-calibration` vs `epistemic-calibration` boundary, verification ownership split, `map-is-not-territory` guard), every practice loop/checklist, and all cross-cutting progressions — one primary home + boundary note + concept-based prerequisite link per item, carrying the explicit 7↔5 mapping (T245 links it); record in `research.md` (or `plan.md`) and run the SC-029 editorial/structural verdict per FR-035, SC-029 (missing)
- [X] T267 [US7] Add the `## 路径实践项目` / `## Path Practice Project` heading-presence check to `scripts/validate_book.py` (+ fixtures in `tests/test_validate_book.py`) per `contracts/authoring-contract.md` L161 (planned, not built) and the T247 validator additions; add the check only after the Decision 22 order-9/final-order-9 structure lands (never against the 8-chapter baseline, Decision 23g) per FR-033, SC-027 (missing)
- [X] T268 [US4] Extend `src/zh/about-hello.md` and `src/en/about-hello.md` with the explicit four-level reader progression (了解世界 → 认知世界 → 理解世界 → 独立判断与行动) and the six-path/nine-support-page framing — T232 rewrites only `introduction.md` and `learning_path.md` per FR-034, SC-028 (partial)
- [X] T269 [US4] Reconcile stale status labels/counters with the completed state: `tasks.md` Phase 13–17 headings (L256, L272, L285, L315, L339), the L560 mapping heading and L650 note still say `open`; L22 and the L571 mapping header omit that T220–T229/Phase 21 are complete; `AGENTS.md` L5 `Last updated` and L63 `Open work` still list docs sync/validator patches as open (open = T219 commit gate + T230–T269); `plan.md` L13/L25 still say `44 Python tests` per FR-037(d) (partial)

---

## Phase 31: Hamming Methodology Intake (2026-12-26 spec sync)

**Purpose**: apply the Session 2026-12-26 Hamming clarifications (FR-016 representation shift; FR-021/FR-032(d) prepared-mind + failures; FR-029 three retrieval hooks; FR-033 model/simulation validity + redundancy + worth-solving; FR-035 fundamentals admission test) without new paths/pages/frontmatter/validator gates. Editorial; bilingual.

- [X] T270 [US1] Representation-shift pass: where a concept becomes clearer under a change of representation (e.g., `math/04-logarithms` multiplication→addition, `math/08-rotation-projection`, frequency/scale examples in `nature`/`common-sense`), name the shift explicitly (what becomes easier, what is lost, how to return to the original scene) in the chapter body and thinking-moves footer; add at most one linked "换个表示" check to `world_logic.md` inside the existing ≤8 misjudgment quota (hard cap 35 unchanged); zero new page/path/frontmatter (FR-016; Session 2026-12-26).
- [X] T271 [US4] Prepared-mind + instructive-failure narratives: in chapter `历史脉络` sections and `world_logic.md` history-of-ideas threads, show the preparation/prior hooks that made at least one turning point recognizable and name instructive failed/superseded attempts where the record supports it (dated/status-labeled; no lone-genius/hero myths); editorial pass, bilingual (FR-021, FR-032(d)).
- [X] T272 [US4] Three retrieval hooks: add the three hooks — simplest case, fundamental invariant/model, one other context — to stage self-tests / chapter-end review checkpoints and `learning_path.md` checkpoints where absent; keep the 108-chapter budget; no new frontmatter field (FR-029(b)).
- [X] T273 [US7] Extend `independent_capability.md` (zh/en) per Session 2026-12-26: outcome 1 adds the worth-solving check (important / testable / durable); verification protocol and science/engineering cards add model/simulation validity (assumptions, input quality, why the model should track reality) plus at least one internal redundancy check (conservation, bound, cross-method, independent reproduction); record the "You get what you measure" caution (metrics stay paired with editorial acceptance; no new numeric gate) (FR-033; SC-027).
- [X] T274 [US7] Fundamentals admission test: apply Hamming's durable + derivable test to the canonical Content Ownership Map when authored in T266 (record fundamental vs vocabulary/reference per item; long-lived inert material → sources/backlog; fashionable-but-underivable → exclude), and note the disposition rules in contract/style guide (FR-035; SC-029).

**Checkpoint**: the Session 2026-12-26 Hamming intake is reflected in book content (or explicitly recorded as editorial backlog) without changing chapter/support-page budgets, path IDs, or the static boundary.


---

## Phase 32: Phase 26 Review Remediation (T249 lens findings + T251 engineering verdict, 2026-12-26)

**Purpose**: resolve the content P1/P2 findings of the five-lens red-team review (T249) and the two P2 documentation-drift findings of the engineering re-review (T251). Editorial, bilingual, verify-before-edit; no new paths/pages/frontmatter/validator gates. Line numbers are snapshots from the 2026-12-26 review — re-locate before editing.

- [X] T275 [US5] Reconcile stale test/warning counters that T269 misses (verify line numbers at edit time): `spec.md` L11 ("44 tests" → 77 Python + 12 Node), `AGENTS.md` L53/L79/L90 ("65 tests", "tests 44→65" → 77), `quickstart.md` L270–L310/L363/L495/L497 (historical Phase-21 "392 warnings" baseline vs current 108; "44 Python tests"/"65 Python tests" → 77), `plan.md` L7/L9/L25 ("65 Python + 12 Node tests"/"44 Python tests" → 77), `data-model.md` L9 ("44 Python fixture tests" → 77); label historic vs current baselines rather than erasing history; refresh `synced-to-spec:` stamps if any carrier is edited (T228).
- [X] T276 [US4] Complete contract §2.10 required-H3 enumeration: add the third required `world_logic.md` H3 `### 一页纸内核检查表` / `### One-Page Kernel Checklist` between the kernel H3 and the derivation H3, matching FR-032(g) and validator `WORLD_LOGIC_H3` order; note the FR-032(g) checklist requirement; keep the v2.9 stamp/version convention.
- [X] T277 [US2] Fix confirmed content/attribution errors from T249 (bilingual parity + sources): `nature/02-complexity.md` L46/L87/L127 — credit alignment/cohesion/separation to Reynolds (1987) boids as a simulation model, keep Potts (1984) for turn propagation and Bialek et al. (2012) for the 6–7-neighbor empirical finding, replace the "所有编队模式"/"all formation patterns" overclaim, reconcile the two rule lists, fix "三只规则"; `nature/06-domino-effect-physics.md` L87 — fix the 8-tile / 1.5⁸ off-by-one (9 tiles or 1.5⁷ ≈ 85 cm/0.85 m) and cite one quantitative relation from Eckhouse (2020); `common-sense/07-life-systems.md` L125 — replace "两周"/"two weeks" with the chapter's own 66-day (≈2-month) evidence; `society/03-financial-cycles.md` L88 — re-source the 2008 case (Kindleberger 1978 = pattern source; add a post-2008 source e.g. FCIC 2011) in both languages; `society/01-money-from-where.md` zh L48 — "下一" → "下一个人"; `math/03-exponential-growth.md` L54/L64 — add a one-line pure-thickness idealization note for 12/27 folds (real paper limit ~7–8 folds). Update frontmatter `sources` and evidence labels as needed.
- [X] T278 [US2] Evidence-label and overclaim sweep on T249-sampled chapters: replace/remove unsupported "已确立的事实 / 科学理论 / established facts" boilerplate at `life/02` L51, `life/04` L122, `math/01` L113/L123, `math/02` L107/L141/L151, `society/04` L52 (and the associated "impossible" overclaim), and any remaining sampled spots; verify or remove the Taleb-on-Graunt attribution at `math/02` L64; reword `en/life/04` L84/L105 promissory/unfalsifiable claims as conditional/empirical statements; trim `common-sense/07` L41 "60%" to its sourced value if needed; adjust `society/01` L83 central-bank phrasing to match the acceptance account L46–48.
- [X] T279 [US3] Model-tag integrity and boundaries (coordinate with T266): `life/02` `first-principles` (drop/demote or add actual decomposition); `society/03` `inversion` (add an explicit backward exercise or drop the tag); `common-sense/07` claim the inversion at L85 and drop the `first-principles` assertion at L133; add one-sentence domain boundaries for compounding (`common-sense/07` 1.01³⁶⁵ ≈ upper bound + saturation; `society/03` cycle = feedback loop, compounding only expansion) and counter-model notes (`society/03` EMH/random-walk boundary; `life/02` over-situationism/unfalsifiability caution); do not mint `incentives-and-games` — note the `mental_models.md` L88 gap as T266 input.
- [X] T280 [US1] 初三 comprehension blockers and term glosses from T249: `math/04` — add quotient/power-rule 轮数 walkthroughs after L116 (or soften L37's promise), define `ln` (base e≈2.718) and 常用底 (=10) at L166–168, add a clause for 32倍 origin (`10^1.5≈31.6`) at L55, explain `p_0`/factor 20 in the dB example L162; `society/02` — plain glosses for 负债/净资产/现金流 at L84 and 基准利率/市场供求/违约风险/通胀预期 at L54; `philosophy/03` — define 启发式/基础比率 before use (L54/L74) and align self-test Q2 (L115) with the text; `nature/03` — one-line feedback/emergence reminder at L24; keep bilingual parity and budgets.
- [X] T281 [US1] Reconstruction and decision-loop completions from T249: `society/04` — add a compact 4-row transaction-archetype table after L72 showing A=L+E preservation and distinguish Σ借=Σ贷 by construction from the invariant with content; `math/08` — add the one-line distance-preservation check for the 90° map and derive the n-gon rotation rule; `math/01` + `math/02` — resolve the class-choice at `math/02` L52 and add a 3-line repeated-bet micro-case (odds/expected value/risk of ruin) in `math/01` L161–165 without adding pages; `en/life/04` — add decision-quality-vs-outcome quality + prediction-before-outcome logging + survivorship bias note. Keep bilingual parity and budgets.
- [X] T282 [US4] Editorial cleanup from T249: remove duplicate `Answer from intuition before reading on.` lines (`en/math/08` L58/L94/L149; `en/math/14` L64/L151) — keep one per stop-and-think and only for question prompts; label units (m/s) in `math/12` tables L90–92/L128–130; split overloaded paragraphs (`society/02` L68, `nature/03` L84, `philosophy/03` L64); clarify `en/math/08` L130 "scale drawing is the most regular case of central projection" against the L140 lamp boundary. Snapshot line numbers before edits; do not change budgets.

**Checkpoint**: the Phase 26 review findings are resolved or explicitly dispositioned; no new chapter/support-page budgets, path IDs, or validator gates are added.


## Phase 33 — Setup

**Goal** — Separate the frozen edition from the proposed edition.

**Independent check** — Reproduce 54 chapters in each language with quickstart §12.

**Parallel work** — Inventory languages separately before reconciliation.

- [X] T283 Index actual chapters, revisions, paired slugs and graph criteria in `research.md` Decision 34D. Resolve missing or duplicate counterparts. FR-014, SC-010. See `data-model.md` `Edition.revision`, `Edition.language`, `Edition.stage`, `Edition.chapters`.

## Phase 34 — Foundational audit

**Goal** — Verify the baseline before choosing questions.

**Independent check** — Per language check 48 content judgments and six transfer reviews. Exclude disputed items.

**Work batches** — Each path has its own evidence, score check and unscored review. The parent task closes after reconciliation.

- ✓ [math](baseline-audit/math.md) · 13 pass, 0 hold per language
- ✓ [philosophy](baseline-audit/philosophy.md) · 7 pass, 0 hold per language
- ✓ [nature](baseline-audit/nature.md) · 7 pass, 0 hold per language
- ✓ [society](baseline-audit/society.md) · 7 pass, 0 hold per language
- ✓ [life](baseline-audit/life.md) · 7 pass, 0 hold per language
- ✓ [common-sense](baseline-audit/common-sense.md) · 7 pass, 0 hold per language
- ✓ Reconcile paired answers and graph criteria, refresh the inventory and verify the build.

- [X] T284 Compare each model with a rival, score the baseline and reconcile examples, sources, answers and graphs. Record failures, repairs and transfer cases in `research.md` §34D. Apply FR-031, SC-026 and `quickstart.md` §12. Freeze the corrected revision before T252. See `data-model.md` `ModuleValueClaim.path`, `ModuleValueClaim.order`, `ModuleValueClaim.slug`, `ModuleValueClaim.value_claim`, `ModuleValueClaim.primary_model_id`, `ModuleValueClaim.secondary_model_ids`, `ModuleValueClaim.named_alternative`, `ModuleValueClaim.evidence_status`, `ModuleValueClaim.scope_limits`, `ModuleValueClaim.failure_mode`, `ModuleValueClaim.disposition`, `ModuleValueClaim.edition`, `ModuleValueClaim.owner`, `ModuleValueClaim.scores`, `ModuleValueClaim.rival_case`, `ModuleValueClaim.source`, `ModuleValueClaim.checks`, `ModuleValueClaim.verdict`, `Review.edition`, `Review.path`, `Review.chapter`, `Review.models`, `Review.transfer_task`, `Review.reasoning`, `Review.remediation`, `Review.project`.

### Execution batches for large tasks

Keep the existing IDs and dependencies. Record the last verified batch beside its parent. Complete a parent only when all its batches pass.

| Parent | Smallest reviewable batch | Completion check |
|---|---|---|
| T252–T254 | Freeze items, then record immediate observations, then paired day-seven observations | Keep collection separate from scoring. Apply all four rules. |
| T285, T295–T296 | One path, then one disputed claim at a time | Source, rival, limits, answer and criterion agree in both languages. |
| T286–T289, T292–T293 | One bilingual teaching pair, then its review after the path is ready | Check the reconstruction and answer before proceeding to the next pair. |
| T290–T291 | One legacy route family at a time | Test exact target, fragment and language fallback. |
| T294, T297–T300 | One paired page or graph per batch | Check links, ownership, parity and reading load locally, then across paths. |
| T256–T258, T301–T302 | Integrate navigation, check times, build, verify and record verdict in dependency order | Preserve each result and release only after all required checks. |

## Phase 35 — US1 · Understand a topic (P1)

**Goal** — Rebuild around concrete questions after T255.

**Independent check** — A newcomer reconstructs a result, states a boundary and solves an unseen case within one path.

**Parallel work** — T286–T289 own separate directories after T285.

- [X] T285 [US1] Use the deletion tests to resolve overlaps (Philosophy 04 and Life 06 into Craft 03, Nature 03 into the emergence case). Lock 53 target model comparisons and six reviews per language in `research.md` §34D. Finalize T255 destinations after assigning one teaching home per mechanism and document each old topic’s disposition. FR-001, FR-002, FR-003, FR-005, FR-010, FR-031, SC-001, SC-003, SC-014, SC-026. See `data-model.md` `KnowledgePath.id`, `KnowledgePath.title`, `KnowledgePath.chapters`, `KnowledgePath.difficulty_range`, `KnowledgePath.has_timeline`, `KnowledgePath.has_mid_review`, `KnowledgePath.has_path_end_review`, `KnowledgePath.graph_file`, `KnowledgePath.frontier_page`, `KnowledgePath.mastery_loop`.
- [X] T286 [P] [US1] Revise `src/<lang>/math/` within 14 slots. Work through sampling, discrete counterexamples, optimization, signed change and initial costs. Retain numeric reconstruction, offline figures and final transfer. Check the domain in 09, distinguish feasible maxima from root counts in 10 and test independent differentiation separately from tangent reading in 12. FR-015, FR-016, FR-017, FR-018, FR-019, SC-011, SC-012, SC-013. See `data-model.md` `Formula.delimiter`, `Formula.latex_source`, `Formula.caption`, `ChartDiagram.kind`, `ChartDiagram.source_path`, `ChartDiagram.mermaid_source`, `ChartDiagram.alt_text`, `ChartDiagram.data_source`.
- [X] T287 [P] [US1] Rebuild `src/<lang>/philosophy/` per plan.md. In 3–4 contrast predictions, confirmation, bias and causal inference. Separate empirical and ethical premises. FR-039.
- [X] T288 [P] [US1] Rebuild `src/<lang>/nature/`. Connect conservation, mechanics, genetics and ecology to cases. Preserve the separate cue and passage comparisons from the revised ant case. In 7 compare signal and perception and test a model limit. FR-039.
- [X] T289 [P] [US1] Rebuild `src/<lang>/society/`. Place market failures at 3, institutions and historical change at 5, credit at 6. Vary a group rule without inferring a stable trait. Check the credit mechanism separately from the equity calculation. FR-039.

## Phase 36 — US6 · Keep place across languages (P1)

**Goal** — Preserve bookmarks and bilingual navigation.

**Independent check** — Old authenticity and collaboration links open Life 1 and Craft 7. Switch language and return offline and under the hosted prefix.

**Parallel work** — T290 and T291 own separate files after T285. Verify against T294.

- [X] T290 [P] [US6] Generate compatibility pages in `scripts/fix_book_urls.py` from the T255 inventory finalized in T285 per `contracts/navigation-contract.md` §5. Cover fragments, split destinations, relative links, canonical metadata and exclusion from search and counts. FR-011, SC-031. See `data-model.md` `LegacyRoute.language`, `LegacyRoute.old_url`, `LegacyRoute.fragment`, `LegacyRoute.destination`, `LegacyRoute.secondary_links`.
- [X] T291 [P] [US6] Adapt `assets/js/language-nav-core.js` and `assets/js/lang-switch.js` using `tests/test_language_nav.mjs`. Verify equivalent, nearest and home routes, keyboard operation and active-only contents. FR-011, SC-007. See `data-model.md` `Language.code`, `Language.label`, `Language.shortLabel`, `Language.htmlLang`, `Language.homePath`, `Language.tocPrefix`, `LanguageRoute.currentLang`, `LanguageRoute.targetLang`, `LanguageRoute.currentRelativePath`, `LanguageRoute.targetPath`, `LanguageRoute.resolution`, `LanguageRoute.query`, `LanguageMenuState.languages`, `LanguageMenuState.activeCode`, `LanguageMenuState.open`, `LanguageMenuState.items`, `TocReplacementRule.activeLang`, `TocReplacementRule.neutralEntries`, `TocReplacementRule.fullTocSnapshot`, `TocReplacementRule.routeIndex`, `TocReplacementRule.removedLanguages`, `TocReplacementRule.preservedState`.

## Phase 37 — US7 · Personal judgment and useful work (P1)

**Goal** — Distinguish revised choices from revised artifacts.

**Independent check** — Give both US7 prompts without labels. Record routes and reasons. Follow up on identical choices and verify both evidence types.

**Parallel work** — T292 and T293 own disjoint paths. T294 joins them.

- [X] T292 [P] [US7] Rewrite `src/<lang>/life/` as four pairs covering self and motivation, emotion and experience, lifespan and relationships, choice and responsibility. Move authenticity and habits here. Require a prediction, observation and revised choice. FR-039, SC-032.
- [X] T293 [P] [US7] Build `src/<lang>/craft/` in FR-038 order with one artifact. Cover retrieval in 3, writing in 4, prototype and stage review in 5, quality in 6, negotiation in 7, AI verification in 8 and revision plus retest in 9. Distinguish user and solo trials. FR-033, SC-031. See `data-model.md` `ProjectTrial.path`, `ProjectTrial.question`, `ProjectTrial.output`, `ProjectTrial.observation`, `ProjectTrial.revision`, `ProjectTrial.criterion`, `ProjectTrial.trial_type`, `ProjectTrial.retest`, `PracticeFeedbackPrompt.prediction_or_action`, `PracticeFeedbackPrompt.external_feedback_signal`, `PracticeFeedbackPrompt.internal_feedback_signal`, `PracticeFeedbackPrompt.revise_and_retest`.
- [X] T294 [US7] Link projects and entry modes in `src/<lang>/independent_capability.md`, `world_logic.md`, `introduction.md` and `about-hello.md`. Preserve the kernel and offline alternatives. Record US7 results in `quickstart.md` §12. FR-026, FR-032, FR-033, FR-034, SC-021, SC-027, SC-028, SC-031. See `data-model.md` `WorldLogicLensMap.layers`, `WorldLogicLensMap.mechanisms`, `WorldLogicLensMap.kernel`, `WorldLogicLensMap.path_lenses`, `WorldLogicLensMap.history_of_ideas_threads`, `WorldLogicLensMap.reading_paths`, `WorldLogicLensMap.further_reading`, `WorldLogicLensMap.limits_and_position`, `CapabilityFramework.outcomes`, `CapabilityFramework.practice_feedback_loop`, `CapabilityFramework.verification_protocol`, `CapabilityFramework.domain_cards`, `CapabilityFramework.taste_rubric`, `CapabilityFramework.templates`, `CapabilityFramework.limits_safety`, `PathPracticeProject.path`, `PathPracticeProject.project_title`, `PathPracticeProject.goal`, `PathPracticeProject.deliverable`, `PathPracticeProject.constraints`, `PathPracticeProject.success_criteria`, `PathPracticeProject.external_feedback_sources`, `PathPracticeProject.internal_reflection`, `PathPracticeProject.timebox`, `PathPracticeProject.ai_use_rule`, `PathPracticeProject.safety_privacy`, `PathPracticeProject.anchor`.

## Phase 38 — US2 · Evaluate evidence (P2)

**Goal** — Prevent overclaiming.

**Independent check** — Trace nine FR-039 rows to sources, questions, answers and criteria in each language. Reject causal leaps.

**Parallel work** — Compare sources separately before merging T295.

- [X] T295 [US2] Complete bilingual records in `research.md` §34D. Repair both texts and answer keys. Recheck intention versus planning efficacy and recall versus resumption. FR-004, FR-007, FR-039, SC-004, SC-005, SC-032. See `data-model.md` `EvidenceCheck.row`, `EvidenceCheck.language`, `EvidenceCheck.passage`, `EvidenceCheck.claim`, `EvidenceCheck.source`, `EvidenceCheck.population`, `EvidenceCheck.design`, `EvidenceCheck.outcome`, `EvidenceCheck.alternative`, `EvidenceCheck.limits`, `EvidenceCheck.contrary_findings`, `EvidenceCheck.question`, `EvidenceCheck.answer`, `EvidenceCheck.criterion`, `EvidenceCheck.counterpart`, `Source.citation`, `Source.supports`, `Misconception.statement`, `Misconception.why_it_feels_right`, `Misconception.correct_model`, `Misconception.why_wrong`, `Concept.name`, `Concept.explanation`, `Concept.evidentiary_status`, `Concept.related_concepts`, `Concept.id`.
- [X] T296 [US2] Refresh `src/<lang>/<path>/frontier.md` pages. Check primary sources, contrary findings, dates and boundaries between consensus and dispute. FR-028, SC-023. See `data-model.md` `FrontierPerspective.title`, `FrontierPerspective.path`, `FrontierPerspective.lang`, `FrontierPerspective.kind`, `FrontierPerspective.as_of`, `FrontierPerspective.reviewed_at`, `FrontierPerspective.sources`, `FrontierPerspective.historical`, `FrontierPerspective.frontier_questions`, `FrontierPerspective.industry_progress`, `FrontierPerspective.expert_learning`.

## Phase 39 — US3 · Navigate across paths (P3)

**Goal** — Keep links and concepts consistent.

**Independent check** — Follow two cross-path links per chapter and compare diagrams to data. No dangling edge or prerequisite cycle.

**Parallel work** — T297 and T298 use the same approved ownership map.

- [X] T297 [P] [US3] Rebuild `src/<lang>/<path>/graph.json` and corresponding diagrams. Verify endpoints and bilingual IDs. Update all three schemas in `contracts/` and both graph path enums for craft. FR-008, FR-014, FR-027, SC-006, SC-010, SC-022. See `data-model.md` `KnowledgeGraph.path`, `KnowledgeGraph.lang`, `KnowledgeGraph.nodes`, `KnowledgeGraph.edges`, `KnowledgeGraph.updated`, `GraphNode.id`, `GraphNode.type`, `GraphNode.label`, `GraphNode.chapter`, `GraphNode.criteria`, `GraphNode.description`, `GraphEdge.source`, `GraphEdge.target`, `GraphEdge.type`, `GraphEdge.target_path`.
- [X] T298 [P] [US3] Reconcile `src/<lang>/mental_models.md`, `values.md`, `faq.md` and `glossary.md`. Link teaching homes, seven lenses and five invariants. Add the incentives model and update `research.md`. FR-009, FR-025, FR-030, FR-035, SC-020, SC-025, SC-029. See `data-model.md` `MentalModel.id`, `MentalModel.name`, `MentalModel.short_definition`, `MentalModel.examples`, `MentalModel.chapter_refs`, `MentalModel.inversion`, `MentalModel.checklist`, `ValuesTheme.slug`, `ValuesTheme.display_name`, `ValuesTheme.description`, `ValuesTheme.cases`, `ValuesTheme.reflection_prompts`.

## Phase 40 — US4 · Read with understanding (P4)

**Goal** — Keep the voice accessible.

**Independent check** — Readers can restate a new term, finish a faded example and state evidence limits. Check prose metrics and bilingual assumptions.

**Parallel work** — Review languages separately before comparing examples.

- [X] T299 [US4] In each bilingual pair, hide the key and test FR-016(d) with the quickstart §12 record. Review `src/zh/` and `src/en/` against `docs/style-guide.md` and authoring §§8/11. Repair skipped steps, jargon, unsupported claims and repeated filler. FR-006, FR-012, FR-016, FR-021, FR-024, FR-036, FR-037, SC-002, SC-016, SC-019. See `data-model.md` `Chapter.title`, `Chapter.path`, `Chapter.lang`, `Chapter.difficulty`, `Chapter.order`, `Chapter.misconceptions`, `Chapter.sources`, `Chapter.prerequisites`, `Chapter.estimated_read_minutes`, `Chapter.concepts`, `Chapter.assessment_points`, `Chapter.models`, `Chapter.values`, `Chapter.cross_refs`, `Chapter.self_check`, `Chapter.evidentiary_labels`, `Chapter.recall_hook`, `Chapter.template_sections`, `Chapter.knowledge_check`, `StyleGuide.content`, `StyleGuide.structure_rules`, `StyleGuide.examples`, `StyleGuide.worked_examples`, `StyleGuide.stamp`.

## Phase 41 — US5 · Check mastery (P5)

**Goal** — Make progress and remediation visible.

**Independent check** — Follow a missed check to its prerequisite, retry an unseen problem and reconcile three time estimates.

**Parallel work** — Review paths separately before T301 updates both indexes.

- [X] T300 [US5] Recheck formal statements against both texts and keys, including range, signs, units, attainable cases and counterexamples. Verify the independent case, confidence prompt, wrong-turn explanation and retry under FR-016(d) and SC-019. Revise `src/<lang>/learning_path.md` and chapter self-checks. Reconcile difficulty, reviews, retrieval prompts, criteria and remediation with prerequisites. FR-013, FR-020, FR-022, FR-023, FR-029, SC-009, SC-015, SC-017, SC-018, SC-024. See `data-model.md` `LearningLevel.level`, `AssessmentPoint.id`, `AssessmentPoint.label`, `AssessmentPoint.chapter`, `AssessmentPoint.criteria`, `AssessmentPoint.prerequisite_ids`, `MasteryLoop.assessment_points`, `MasteryLoop.mastery_criteria`, `MasteryLoop.remediation_routing`, `MasteryLoop.progress_checklist`, `KnowledgeCheck.kind`, `KnowledgeCheck.prompt`, `KnowledgeCheck.reference_points`, `KnowledgeCheck.answer_guidance`.
- [X] T301 [US5] Run `python3 scripts/sync_reading_times.py` and verify with `--check`. Compare prose with frozen tiers. Keep observed time separate. FR-012, SC-008, SC-017. See `data-model.md` `ReadingTimeConstants.zh_chars_per_minute`, `ReadingTimeConstants.en_words_per_minute`, `ReadingTimeConstants.math_ceiling_min`, `ReadingTimeConstants.non_math_ceiling_min`.

## Phase 42 — Polish and release checks

**Goal** — Verify the integrated candidate after T256 and T257.

**Independent check** — A clean build and both suites pass. Quickstart §12 records distinct results for both editions and all legacy links.

**Parallel work** — Offline navigation and editorial review can share a fixed build.

- [X] T302 Stop mdBook watchers. Check estimates, run `mdbook build`, `python3 scripts/fix_book_urls.py`, `python3 scripts/validate_book.py`, Python discovery and Node navigation tests. Verify SC-031 routes, fragments and offline fallback for every move. Record results in `quickstart.md` §12. Hold on unresolved failures.

## Pre-migration corrections · 2026-12-27

- [X] T303 [US1] Correct the integral, rebuild its bounds and derivation, and remove unsupported conclusions in both languages.
- [X] T304 [US4] Test and enforce quoted prompts, answer pairing and order before display formulas.
- [X] T305 [US1] Compare 54 bilingual chapter pairs and record reconstruction actions and limits in [the review ledger](reconstruction-review.md).
- [X] T306 [US5] Exercise the kernel on a new assembly problem, check the arithmetic and identify what requires independent observation.

The four editorial tasks do not complete T253 or T254. Distribution is paused. No replacement of pilot paths until SC-030 passes.

## Capability corrections before enrollment

- [X] T307 [US1] Derive outcomes and compare the 54 deletion rows with the independent cases. Correct bilingual discovery, geometry, history, credit and accumulation examples under FR-016/031/036. See reconstruction-review.md.
- [X] T308 [US4] Validate source and rendered discovery pairs and enforce nonblank assessment criteria under SC-019/022. Cover hidden, malformed and target inventory fixtures.
- [X] T309 [US6] Preserve the active location, normalize pretty URLs, honor the 404 base and size language controls. Inventory before locking ownership and routes under FR-011.
- [X] T310 [US7] Align project evidence with chosen actions and record the independent kernel comparison design. No observations or pilot verdict inferred.
- [X] T311a [US7] Prepare [three staged cases, blinded scoring and local reporting](t311/README.md). Check the editorial predictions and test scripts/kernel_study.py with synthetic records only.
- [ ] T311 [US7] When a separate reader study is authorized, compare unaided, domain-only and kernel-assisted work per reconstruction-review.md. Report the delayed unfamiliar task separately from SC-030. No change to migration prerequisites.

- [X] T312 [US4] Close T308 gaps for missing chapter HTML, hidden pairs, empty labels and mixed fence delimiters. Reconcile active revision notes without changing M1. Independent of enrollment. Verified on 108 rendered chapters, 103 Python tests and 14 Node tests.

- [X] T313 [US1] Separate M1 Q7/Q8 reporting, [calculus reconstruction](pilot/reconstruction/README.md) and T311 transfer and revision. Synthetic regression only. No change to SC-030.
- [ ] T314 [US1] After separate authorization, pretest and lock the two calculus forms, collect independent paired observations and report by concept and order. Keep outside T253–254 and T311.
- [X] T315 [US2] Check 96 teaching records against source names and positions. Repair the bilingual flock model, survey, logic examples and linked review. See [evidence and limits](evidence-review.md).
- [X] T316 [US7] Run [five omissions and six cross-domain cases](kernel-stress.md) as editorial counterexamples only.
- [X] T317 [US4] Verify two bilingual ledgers and 108 rendered independent exercises via scripts/check_independent.py. Check visible prompts, confidence cues and closed keys.
- [X] T318 [US5] Extend scripts/verify_claims.py to 95 scoped cases covering all 54 chapter IDs and T313 X/Y. Verify source revision and reject missing chapter models.
- [X] T319 [US2] Recheck anchoring, bias training, replication outcomes and network examples against [primary reports and review evidence](evidence-review.md). Align bilingual Philosophy 03/05/08, its frontier and Nature 04. Test conditional counts and synchronous forwarding with tests/test_reasoning_examples.py. This baseline repair does not close T296.
- [X] T320 [US2] Correct bilingual Society 04 and adjacent reviews, Life 05/08 and Practice 04. Reconcile source records, graph labels, navigation and [evidence boundaries](evidence-review.md). Add five scoped solver checks and inspect six rendered pages.

## Active dependencies and delivery strategy

- Baseline MVP → T283 → T284 and T219 (both required) → T252 → T253 → T254. A failed or incomplete pilot keeps the baseline in place.
- Candidate only → T255 → T285 → T286–T289 and T292–T293 → T294. T290–T291 can start from T285 and must be exercised after T294.
- T294 → T295 → T296 → T297 and T298 → T299 → T300 → T301. Merge after US6 checks and all seven story increments. Use a candidate workspace to avoid a mixed edition.
- T256 → T257 → T302 → T258. A failed release check keeps the prior edition available. Commit and publication remain user-controlled.

## Phase 43: Convergence

- [X] T322 [US4] HIGH F1. In `scripts/check_independent.py` check visible case text separately from the marker, confidence question and summary. Extend `tests/test_independent.py` with missing and hidden case text in both languages, retain the Math 12 variant and recheck all 108 rendered chapters. Leave semantic adequacy to editorial review per FR-016(d), T317 (partial)
- [X] T323 [US6] HIGH F2. Resolve the language relative to the explicit book root on error pages in `assets/js/lang-switch.js` and `assets/js/language-nav-core.js`. In `tests/test_language_nav.mjs` verify that switching to English from `/hello-world/lost/zh/missing.html` with base `/hello-world/` reaches `/hello-world/en/introduction.html`. Retain valid language-prefixed paths, local files and pretty URLs per FR-011, SC-007, T309 (partial)
- [X] T324 [US6] MEDIUM F3. Use the supplied language registry consistently through URL construction in `assets/js/language-nav-core.js`. Extend `tests/test_language_nav.mjs` with a test-only third language. Switching from `/hello-world/fr/learning_path.html` to English must resolve to `/hello-world/en/learning_path.html` without adding a published language per FR-011, plan: Language registry and menu (partial)
- [X] T325 [US1] MEDIUM F4. Enforce the YYYY-MM-DD input contract for finished, now and later in `scripts/check_m1.py`. Extend `tests/test_check_m1.py` to reject compact and ISO week dates as input errors, preserve valid calendar dates and keep missing observations pending. Keep the frozen instrument, thresholds, manual verdict and migration order unchanged per SC-030, T321 and pilot/checks.md (partial)

## Phase 44: Offline study checks

- [X] T326 [US7] Reconcile T311 assignments, scores and optional [session records](t311/README.md) by arm and phase. Test wrong dates, excluded answers, missing entries and mixed declared data kinds. Synthetic checks only.
- [X] T327 [US1] Check T314 [session records](pilot/reconstruction/README.md) by concept and order. Distinguish a valid blank answer from a missing or assisted response. Test inconsistent dates and keep M1 separate.
- [X] T328 [US5] Test pilot and target inventories in temporary fixtures, reject mixed paths, and isolate archived M1 material-drift tests while retaining the live source check. No T255 inventory, candidate migration or release work.

T311 and T314 remain open for independent observations. T253–254 govern replacement at T258. No research results or migration approval follow from these offline checks.

## Phase 45 — Pre-enrollment corrections and graph checks

- [X] T329 [US1] Preserve initial values and signed changes through Math 13–14. Separate rectangle estimates from exact amounts. Correct the historical example and distinguish calculus checks on the learning map.
- [X] T330 [US2] Correct the two Society 03 inferences and leverage assumptions. Replace the unsupported Philosophy 04 comparison with a test on a fresh notice.
- [X] T331 [US7] Separate Nature 06 measurement, Life 06 fallback decisions and Practice 08 handoff tests. Align both languages and supporting briefs without renaming paths.
- [X] T332 [US3] Validate node ownership, prerequisite chapter routes, directed typed edges and multiplicity in each learning map. Test mutations in both languages.
- [X] T333 [US5] Update translated claims and the [review record](current-text-review.md), reconcile the two ledgers, and refresh the corrected source fingerprint before enrollment. Keep the M1 instrument frozen.

T253–254, T311 and T314 still require reader evidence. The release decision remains conditional on SC-030.

## Phase 46 — Candidate first

- [X] T334 Isolate the local target under `candidate/`. Preserve the frozen baseline and the M1 registration. T255 inventory in `legacy.json`.
- [X] T335 Assemble 14 + 5 × 9 per language with local graphs, support routes, project briefs and reading estimates. This is a review draft. Keep model acceptance and outcome evidence open.
- [X] T336 Check bilingual slug coverage, HTML, navigation and earlier disclosure of verbatim answers in the new non-math cases. Run `python3 scripts/check_candidate.py` after building.
- [X] T337 Review the [assembled text](../../../REVIEW.md) for loss of explanatory depth, rival models, evidence, missing mechanisms, translation and independent transfer. Complete T285–T302 on the candidate. Resolve nonmatching anchors by topic before T258. Keep SC-030 and all real reader findings distinct.

## Phase 47 — Candidate depth and independent reasoning

- [X] T338 Restore worked reasoning and counterexamples across 45 non-math pairs and selected math chains. Record coverage and remaining omissions in the [edition comparison](../../../REVIEW.md). Sync both candidate reading indexes and check estimates separately from reader observations.
- [X] T339 Separate 53 unlabelled [prompts](../../../review/questions.md) from the [model comparisons](../../../review/models.md). Record limits on the five decision frameworks.
- [X] T340 Walk through six review chapters, seven simulated perspectives and two new [transfer cases](../../../review/transfer.md). Exclude these exposed cases from unseen reader studies.
- [X] T341 Bind review results to the 118 chapter files. Run scripts/check_review.py and scripts/test_review.py after the candidate build.
- [X] T342 Separate P08 action feasibility from L06 comparison across time. Reassess five conditional tasks under FR-031 in the [model ledger](../../../review/models.md). Independent acceptance stays open.

## Phase 48 — Repair migration omissions

- [X] T343 Reconcile the [old sections](../../../review/sections.md) with bilingual destinations. Recover missing reasoning and counterexamples in the candidate. Refresh estimates and edition fingerprints.
- [X] T344 Replace heading-name guesses with reviewed routes. Check 82 old pages and 1,380 fragments with the rendered pages and offline navigation scripts. Verify representative routes at 390 and 1536 pixels.
- [X] T345 Separate the five rule-dependent problems from the other 48. Preserve the prior decision on predicting values. Add checks for unsupported promotion, missing fragments and wrong language.
- [ ] T346 Independently audit the new conditional tasks, merged examples, historical evidence and remediation coverage under T337. Exclude exposed questions from all unseen transfer studies. SC-030 and release remain pending.

## Phase 49 — Reconstruct and retry

- [X] T347 Review [history and exercise coverage](../../../review/history.md) for all 40 original non-math pairs. Restore selected primary examples and preserve explicit reasons for consolidation. Add a nonuniform probability derivation to S07.
- [X] T348 Give all 59 bilingual chapters a distinct second attempt with a separately hidden answer. Derive [Chinese](../../../review/retry-zh.md) and [English](../../../review/retry-en.md) practice sheets without chapter cues. Keep solutions in separate files.
- [X] T349 Test selected countermodels and arithmetic for the five conditional tasks and technical examples. Guard prompts, collapsed answers and sheet drift with scripts/check_reconstruction.py. Review the rendered calculus and entropy examples at two widths.
- [ ] T350 Obtain independent evidence under T346 for the revised edition. Exclude the exposed exercises from reader outcome tests. No authorization for distribution or substitution of the baseline is implied.

## Phase 50 — Teaching and evidence harness

- [X] T351 Rewrite learning goals, summary claims, retrieval tasks and thinking moves in 45 non-math pairs. Supply C03 materials, split P02 inferences, bound L04 arithmetic and preserve alternate L05 motives.
- [X] T352 Revisit Nature and Life frontier overclaims, reconcile Society and Nature chapter counts, and guard 12 frontier dates and fingerprints.
- [X] T353 Introduce FR-040–043 and SC-033–034, six sample claims, negative fixtures and the offline [workflow](../../../review/workflow.md).
- [X] T355 Rework the bilingual M12 speed comparison and M13 continuous output example. Screen inline formulas for stray escapes and run the local browser check on both widths.
- [ ] T354 Extend claim-level source and preservation records beyond the six samples, including linked keys and contrary evidence. Record independent language-specific outcomes under T346/T350 and the unresolved cases in T337. Retain the existing study and release decisions.

## Phase 51 — T354 evidence accounting

- [X] T356 Link [59 second-attempt records](../../../review/checks.md) to bilingual questions and keys with separate calculations, conditional inferences, value premises or proposed tests. Add negative fixtures for stale translations, missing rivals and mislinked answers.
- [X] T357 Inventory both editions, record [nine external checks](../../../review/sources.json), restore three empirical contrasts and document [open units](../../../review/workflow.md).
- [ ] T358 Continue T354. Split the remaining passages into individual assertions, reconcile first attempts and source differences, review contrary evidence and record retention or justified loss. Separate language-specific independent judgments under T346/T350. No learner evidence supplied.

## Phase 52 — T358 mathematics review

- [X] T359 Recompute the first application cases for 14 math pairs. Repair logarithmic axes and domain, derive the rectangle bounds and connect the accumulation quotient to the instantaneous rate. Record [warrants and exceptions](../../../review/math-evidence.md). Check printed numerical tables and the four plotted rectangles in the offline suite.
- [X] T360 Continue T358 with the remaining mathematical assertions, historical sources, five other paths and support pages. Distinguish the 14 reviewed application cases from unreviewed conceptual questions and independent assessments.

## Phase 53 — T360 applied cases and natural science evidence

- [X] T361 Review [45 non-math first applications](../../../review/applications.md) across both languages. Complete the R1 inventory alongside 14 math cases. Check for sufficient premises, competing explanations and explicit limits.
- [X] T362 Check both rounds of closed solutions in source and HTML. Reconcile 90 non-math graph criteria, add negative fixtures for stage reviews and wrong-language links, and exercise both solutions at two widths in ten pairs.
- [X] T363 Add eight scoped natural science [source records](../../../review/sources.json) alongside two earlier N02 records. Reconcile the tank example, observation windows, carbon stores, perception comparisons and domino gaps.
- [X] T364 Continue T360 with the outstanding paragraph-level evidence and conceptual questions, original citation differences, contrary findings, and multilingual support pages. Track independent expert and learner evidence separately.

## Phase 54 — T364 bibliography differences

- [X] T365 Classify the [105 differing references per language](../../../review/citations.tsv). Check occurrence counts and cited destinations separately for each language. Keep raw queue export available on ledger drift.
- [X] T366 Restore bounded bilingual examples in N02, C04 and S06. Link the three sources to the claims and add negative fixtures for missing, duplicate and unrelated records.
- [X] T367 Continue T364 with the 59 unresolved references and 16 uncertain or related items per language. Compare original claims against successor passages even for the 27 likely same works and exact matches. Review contrary evidence, conceptual questions and supporting pages separately.

## Phase 55 — T367 editorial dispositions and evidence boundaries

- [X] T368 Record bilingual section destinations and separate editorial actions for all [105 changed occurrences](../../../review/citations.tsv) per language. Verify the designated destinations of [78 exact occurrences](../../../review/exact-citations.tsv) per language. Keep source identity separate from argument preservation.
- [X] T369 Restore six additional source-backed examples across C03, L01, L02, N06 and P03. Check the original matching experiment, conditions on a power law and the scope of research on adult performance.
- [X] T370 Repair evidence labels, inference cards, model assumptions and unsupported learning guarantees in five paired support pages. Add negative fixtures for stale bilingual sections, related editions and misplaced exact citations.
- [ ] T371 Finish T367 at claim level. Check the original passages and missing counterarguments behind the historical 55 unmatched sources and 14 related items per language. Reconcile later dispositions through T462 and T588 against review/related-editions.md and the current evidence ledger before counting outstanding cases. Audit rewritten and exact matches against source texts, remaining conceptual questions and support passages. Independent expert and learner outcomes remain separate.

## Phase 56 — T371 mathematics questions

- [X] T372 Review 55 numbered end questions and 12 stage questions per language in [the math ledger](../../../review/math-evidence.md). Repair circular keys, missing conditions, continuous versus discrete time, and bounded growth examples.
- [X] T373 Recheck Malthus and Verhulst in M03. Add two source records and regression checks for ordered questions, hidden answers, sampled numbers and rendered stage keys.
- [X] T374 Continue T371 with the non-math stage questions, remaining supporting pages and original-to-successor claim comparisons. Verify the M03 OECD chapter attribution. Keep unreviewed citations and independent outcomes open.

## Phase 57 — T374 stage questions and compounding

- [X] T375 Review [60 non-math question pairs](../../../review/stages.md). Replace the 20 repeated pairs with changed cases. Check linked chapter order, bilingual alignment and folded answers.
- [X] T376 Check the M03 OECD attribution against the original volume, withdraw the unsupported chapter reference and reconcile both bibliographies. Repair the compounding examples in the graph, mental models and values.
- [X] T377 Add negative fixtures for repeated prompts, repeated answers, missing folds and misdirected links. Exercise both stage reviews of all six paths in the local browser check.
- [X] T378 Continue T374 with remaining support claims, particularly world logic and learning paths. Compare original and successor arguments for all citation groups. The M03 withdrawal increases unmatched references to 56 per language, including that documented withdrawal. Keep expert and reader outcomes separate.

## Phase 58 — T378 local checkpoints and kernel evidence

- [X] T379 Replace vague checkpoints and missing context with 59 paired tasks and six folded keys per language. Compare the table, chapter metadata, checklist and answer order. Test derivative and accumulation calculations.
- [X] T380 Revise the five layers and eight mechanisms. Separate three attempts from their keys and check the queue, grouped rates and alternative token rules. Exercise both support pages at two browser widths.
- [X] T381 Compare the original society 07 and 08 claims on North and Ostrom with S05, S09 and world logic. Record limits in [the audit](../../../review/kernel-paths.md). Two North occurrences move from open to work. Unmatched references now number 54 per language.
- [X] T382 Continue T378 on the remaining original-to-candidate arguments, counterevidence, support claims and sources, including the other citation groups. The 54 unmatched and 14 related references per language are only part of the audit. Independent review and reader gates remain separate.

## Phase 59 — T382 open textbook checks

- [X] T383 Compare eight bilingual chapter pairs against ten OpenStax sections, ProbabilityCourse and the Cambridge chapter record. Revise M01, P02, S02, L03, C03 and N04. Record the limits of M12 and M13 in [the audit](../../../review/open-texts.md).
- [X] T384 Bind twelve additional claims to both passages and source URLs. Recalculate the coin tails, test the two-to-three-flip counterexample and distinguish individual and gene-copy counts. Reject a mismatched source URL.
- [X] T385 Check 25 chapter pairs at 390 and 1536 pixels, rerun the candidate harness and verify frozen M1 checksums.
- [X] T386 Continue T382 with the remaining claims and original citations. Prioritize causal claims and real-world outcomes requiring research beyond textbook definitions. Track independent audit and reader evidence separately.

## Phase 60 — T386 inference checks and original sources

- [X] T387 Revise M02 in both languages. Separate observed scores from teaching effects, test equal summaries with different pass counts, derive both screening fractions and check the historical claims on regression, Fisher and frequency formats.
- [X] T388 Restore two original references in L07 and C07. Distinguish the company account from the proposed tests. Link eight new records in [the second audit](../../../review/open-texts.md). Per language 52 references remain unmatched and 14 related.
- [X] T389 Recompute M02 examples in the candidate harness and include all three pairs in the 28-pair browser sample at both widths. Verify the unchanged M1 files.
- [X] T390 Continue T386. Compare learning and memory claims with original experiments, especially the gap between remembering an intention, resuming a task and performing it independently. Keep the broader citation audit and reader gates open.

## Phase 61 — T390 learning evidence

- [X] T391 Compare five research claims with reported tasks, cues and outcomes. Restore L07.intent, use the English Zeigarnik text with its translation limit, update C03 and C03.resume and add C03.transfer. Record [the evidence and limits](../../../review/memory-evidence.md). Per language 51 original references remain unmatched and 14 related.
- [X] T392 Separate field recognition from copying errors. Add the incomplete racket identifier and folded check in both languages. Check the five inference limits, negative fixtures and both browser widths. M1 files unchanged.
- [X] T393 Continue T386 on motivation and feedback. Trace the original mindset claim to its candidate passage, compare achievement outcomes and competing reviews, and distinguish class averages from individual recommendations. Keep the broader T382 audit and reader gates open.

## Phase 62 — T393 motivation and feedback

- [X] T394 Trace original life 03 to C03. Recover the definition and time constraint, compare the trial and competing reviews and distinguish a group estimate from an individual promise. Record the publisher match as work, with first-edition verification outstanding. Per language 50 references remain unmatched and 14 related.
- [X] T395 Revise L02 and C03 in both languages. Separate autonomy from song selection, intention from action, and feedback from subsequent unaided performance. Add [six bounded claims](../../../review/motivation-evidence.md).
- [X] T396 Reject swapped review identifiers, check 29 chapter pairs at both widths, run the candidate harness and verify M1 files.
- [X] T397 Continue T382 on the original society 01–03 sources. Separate historical accounts of money from accounting mechanisms and check what gold convertibility and corporate bankruptcy examples establish. Keep independent and reader gates open.

## Phase 63 — T397 money, credit and financial cycles

- [X] T398 Compare the original society 01–03 examples with S06 and S08. Separate credit before coins from a universal origin claim. Restore the scope of gold conversion and US public company bankruptcy. Record [five new claims and one recheck](../../../review/money-evidence.md). Per language 45 references remain unmatched and 14 related.
- [X] T399 Require inference limits for all five new claims and test missing limits. Check the two revised pairs at both browser widths.
- [X] T400 Run the candidate harness and verify the M1 checksums. Keep independent review and reader results open.
- [X] T401 Continue T382 on the remaining society 02–03 works. Trace Mishkin, Kindleberger, Minsky and the Financial Crisis Inquiry Commission to specific claims. Distinguish an illustrative sequence from historical evidence and competing accounts of the crisis.

## Phase 64 — T401 crisis evidence

- [X] T402 Trace the four original references in [the financial evidence review](../../../review/money-evidence.md). Keep the later Kindleberger excerpt classified as related. Per language 42 references remain unmatched and 14 related.
- [X] T403 Revise S06 and S08 in both languages. Compare promised and received amounts, identify refinancing needs, and contrast the majority report with a specific dissent.
- [X] T404 Require four inference limits, recompute both examples and run the harness, both browser widths and M1 checksum checks. Independent and reader gates remain open.
- [X] T405 Continue T382 on society 05–06 and candidate S07. Check the media history editions, Shannon’s scope, and whether readers can distinguish multiple reports from independent evidence.

## Phase 65 — T405 media and independent evidence

- [X] T406 Trace the four society 05–06 references in [the media review](../../../review/media-evidence.md). Keep the ambiguous edition related. Per language 41 references remain unmatched and 14 related.
- [X] T407 Revise both versions of S07. Separate selection from truth and belief from sharing. Add a library case with a hidden answer requiring a source check and a possible counterexample.
- [X] T408 Guard four inference limits and recompute question costs and entropy. Run the candidate harness, both browser widths and M1 checksums. Reader performance and independent review remain open.
- [X] T409 Continue T382 on nature 01–03. Check Senge, Holland, Strogatz, Couzin and the ant-mill references against N01–02. Distinguish simulation rules, observations, experiments and competing explanations for collective behavior.

## Phase 66 — T409 systems and collective behavior

- [X] T410 Check the original nature 01–03 references and add [seven evidence records and three rechecks](../../../review/collective-evidence.md). Keep the 1936 citation unresolved. Per language 37 references remain unmatched and 14 related.
- [X] T411 Revise both languages of N01 and N02. Compare valve and vehicle rules. Reveal the moving circle after a prediction. Distinguish the outcomes measured in the firefly and fish experiments.
- [X] T412 Guard ten inference limits. Recompute both examples and run the candidate harness, both browser widths and M1 checksum checks. Independent review and reader studies remain open.
- [X] T413 Continue T382 on nature 04–06. Trace network evidence, maps and prediction, and the conflicting domino references. Separate observed scaling from modelling assumptions and distinguish the two Walker attributions.

## Phase 67 — T413 networks and prediction

- [X] T414 Audit the eleven original references in [the network review](../../../review/network-evidence.md). Record the Walker misattribution and replace the unconfirmed Epstein title. Per language 34 references remain unmatched and 13 related.
- [X] T415 Revise N06, N07 and S07 in both languages. Recheck P05. Add nine bounded records and recheck N06.degree. Separate a conditional scaling prediction from direct measurements.
- [X] T416 Recompute bridge counts and domino scaling, run the harness and check 33 pairs at both browser widths. Verify M1 checksums. Independent review and reader studies remain open.
- [X] T417 Continue T382 on nature 07–08 and their successor chapters. Audit the explanatory scope of evolution and network analogies, the original bibliographic attributions and what the cumulative review actually tests. Keep independent and reader gates open.

## Phase 68 — T417 evolution and cumulative review

- [X] T418 Trace original nature 07–08 references and document [what the eight review items test](../../../review/evolution-review.md). Per language 33 old references remain unmatched and 12 related.
- [X] T419 Revise N04, N06 and N09 in both languages. Add the beetle photo and garden comparisons before their folded solutions. Clarify the limits of population averages. Keep the original eight items unchanged.
- [X] T420 Check seven claim limits, enumerate copy counts and recompute the garden totals. Run the candidate harness, both browser widths and M1 checksums. Independent review and reader studies remain open.
- [X] T421 Continue T382 on original philosophy 01–03. Check the Kahneman and Daston/Galison references and compare candidate claims about fast judgment, bias and objectivity against the scope and replication evidence of the studies they rely on.

## Phase 69 — T421 judgment and objectivity

- [X] T422 Trace four old references per language to two works. Document [evidence and limits](../../../review/judgment-evidence.md). 29 unmatched and 12 related references remain per language.
- [X] T423 Revise bilingual P01, P02 and P04. Restore the jacket comparison and distinguish accuracy from anchoring. Preserve the original study questions and grading.
- [X] T424 Check four claim boundaries, recompute jacket errors, run the candidate harness, test 35 pairs at two widths and verify M1 checksums. Independent review and reader studies remain open.
- [X] T425 Continue T382 on original philosophy 04–05. Check claims about deliberate practice and transfer against the cited research. Compare the control distinction in Epictetus with its modern adaptations and identify which practical advice needs separate evidence.

## Phase 70 — T425 practice, transfer and control

- [X] T426 Trace original philosophy 04–05 through C03, C04 and P08. Record [the formal correction and interpretive limits](../../../review/practice-evidence.md). Per language 28 unmatched and 12 related references remain.
- [X] T427 Correct both practice estimates and distinguish practice definitions. Add a fresh-reader comparison and an execution check. Separate Epictetus §§1 and 5, Irvine’s adaptation and the classroom exercise.
- [X] T428 Check the corrected correlations and reader denominators. Run the candidate harness, both browser widths on 37 pairs and M1 checksums. Independent review and reader studies remain open.
- [X] T429 Continue T382 on original philosophy 06–07. Check the move from multiple viewpoints to fairness in Rawls, and distinguish falsifiability, confirmation, auxiliary assumptions and model-dependent claims about published findings. Trace the Kuhn, Lakatos and argument references before deciding what to restore.

## Phase 71 — T429 fairness and scientific inference

- [X] T430 Trace the original philosophy 06–07 references. Document [inference limits and the 2022 correction](../../../review/fairness-evidence.md). Per language 25 references remain unmatched and 12 related.
- [X] T431 Restore the argument reference and distinguish the roles of anomalies and new predictions in Kuhn and Lakatos. Add bilingual clock, base-rate and reservation comparisons to P03 and P06.
- [X] T432 Check nine claim limits, recompute expected hits, run the candidate harness, test 39 pairs at two widths and verify M1 checksums. Independent review and reader studies remain open.
- [X] T433 Continue T382 on original philosophy 08 and its successor review. Trace the Russell and Nisbett references, compare cumulative tasks with the reasoning taught across the path and check which independent transfer claims the existing items can support. Preserve study questions and grading.

## Phase 72 — T433 cumulative reasoning

- [X] T434 Trace Russell and Nisbett in original philosophy 08. Record [the scope of all eight prompts](../../../review/philosophy-review.md) and differences from the old review. Per language 23 references remain unmatched and 12 related.
- [X] T435 Add the bilingual library reply before instruction. Separate length and familiarity in the reading comparison. Check four source boundaries and the reversal in remaining work.
- [X] T436 Run the candidate harness, browser checks on 39 pairs at two widths and M1 checksums. Keep reader and independent studies open.
- [X] T437 Continue T382 on original common-sense 01–03 and their successors. Trace energy management, note-taking and writing advice to sources. Distinguish personal routines from tested effects on recall, reasoning and finished work.

## Phase 73 — T437 learning and writing

- [X] T438 Trace original common-sense 01–03. Record [the source and transfer limits](../../../review/craft-learning.md) of claims on breaks, note-taking and writing. Per language 19 references remain unmatched and 11 related.
- [X] T439 Check eight new records and the existing chronotype boundary. Recompute proofreading totals in C03 and distinguish writer recall from reader action in C04.
- [X] T440 Run the candidate harness, test 39 pairs at two widths and verify M1 checksums. Reader studies and independent review remain open.
- [X] T441 Continue T382 on original common-sense 04–05. Check division of labour and coordination costs, the scope of company anecdotes, and the distinctions among self-presentation, privacy, indifference to truth and deception in the successor chapters.

## Phase 74 — T441 coordination and privacy

- [X] T442 Trace original common-sense 04–05. Record [the evidence and limits](../../../review/coordination-privacy.md), including the five parameters in Nissenbaum (2022). Per language 17 references remain unmatched and 10 related.
- [X] T443 Check seven new records and the memo boundary. Recompute serial and parallel cases in C07 and contrast privacy, mistakes, deception and indifference in L08.
- [X] T444 Run the candidate harness, test 40 bilingual pairs at two widths and verify M1 checksums. Reader studies and independent review remain open.
- [X] T445 Continue T382 on original common-sense 06–07. Trace Simon, Newport, Clear and Duhigg. Compare the attention and habit advice with empirical evidence on interruptions, context cues and time to automaticity. Distinguish personal routines from tested findings.

## Phase 75 — T445 energy, leadership, attention and habits

- [X] T446 Revisit original common-sense 01, 06–07, its frontier references and life 05. Document [the evidence and limits](../../../review/energy-leadership.md). Per language eight references remain unmatched and ten related.
- [X] T447 Restore bilingual energy and leadership exercises, test competing explanations and separate advice from empirical claims in L02, L05, L07 and C08. Check eleven new claim records and two existing limits.
- [X] T448 Run the candidate harness, exercise 41 pairs and the six learning-path links per language at both widths, and verify M1 checksums. Keep independent and reader gates open.
- [X] T449 Continue T382 on original common-sense 08 and the craft review. Trace Allen and Csikszentmihalyi. Compare task capture, focused work, flow and quality of delivery. Check whether the original attention, leadership and energy exercises have usable transfer opportunities without changing study questions or scoring.

## Phase 76 — T449 craft review

- [X] T450 Trace Allen and Csikszentmihalyi and document [the original and successor review limits](../../../review/craft-review.md). Per language six references remain unmatched and ten related.
- [X] T451 Check six bounded claims. Add the bilingual radio handoff, a false completion signal and a two-version record while preserving the formal questions and scoring.
- [X] T452 Run the candidate harness, exercise 41 pairs at both widths and verify M1 checksums. Independent review and reader studies remain open.
- [X] T453 Continue T382 on original life 02 and its successors. Trace Ecochallenge, Meadows and Kahneman. Check the iceberg model against rival explanations and evidence needed to infer motives, patterns and structural causes.

## Phase 77 — T453 iceberg reasoning

- [X] T454 Trace Ecochallenge, Meadows and Kahneman. Record [the scope of each source](../../../review/iceberg-evidence.md), including two OpenStax sections. Per language four references remain unmatched and ten related.
- [X] T455 Correct the bilingual reversal of the conditional. Check five new claim records, one existing limit and both meeting denominators. Add a second case separating authorship and submission.
- [X] T456 Run the candidate harness, exercise 41 pairs and eight learning-path links per language at both widths, and verify M1 checksums. Keep independent and reader gates open.
- [X] T457 Continue T382 on original life 04 and 06. Trace the cited after-action review manual and Nonaka and Takeuchi. Compare reflection, testing a revised assumption, sharing an explanation and demonstrating a skill without prompts.

## Phase 78 — T457 reflection and handoff

- [X] T458 Record [the two source checks](../../../review/reflection-evidence.md). FM 6-0 is related and the OUP book matches. Two unmatched references and eleven related references remain per language.
- [X] T459 Separate elapsed time from deadline changes in L04 and explanation from unaided simulation in C03. Bind both claims to local inference limits.
- [X] T460 Run the candidate harness, check 42 bilingual chapter pairs at both widths and verify M1 checksums. Independent and reader gates remain open.
- [X] T461 Continue T382 with the two unmatched references. Check the Nisbett subtitle in original philosophy 04 and the OECD chapter attribution in original math 03. Verify the arguments independently of bibliographic similarity.

## Phase 79 — T461 attribution and growth

- [X] T462 Document [two replacement sources](../../../review/attribution-evidence.md). All 106 differences per language have dispositions. Thirteen related entries do not establish the original references.
- [X] T463 Correct the attribution of mindware in P09 and test spontaneous comparison. Derive growth of the gain in M03, distinguish the first daily advantage from overtaking, and check both examples independently.
- [X] T464 Run the candidate harness, 42 browser pairs at both widths and M1 checksums. Reader and independent gates stay open.
- [X] T465 Continue T382 and T386 with the related nature references. Recheck the original Schneirla, Epstein and Walker attributions and distinguish observed ant movement, predictive model tests and idealized domino calculations from broader claims.

## Phase 80 — T465 nature evidence

- [X] T466 [Recheck three attributions](../../../review/nature-recheck.md). Keep all three related. Document the differing maze results, fixed pivot assumption and holdout comparison.
- [X] T467 Add bilingual exercises in N02, N06 and N07, bind four sources to inference limits and test the comparisons.
- [X] T468 Run 87 candidate Python and 16 Node tests, check 42 pairs at both widths and verify M1 checksums. Independent review and reader studies remain open.
- [X] T469 Continue T382 and T386 on the two related society references. Check Kindleberger and Briggs & Burke edition claims. Compare a historical credit narrative with competing mechanisms and separate media chronology from evidence of diffusion.

## Phase 81 — T469 credit and media evidence

- [X] T470 [Check the two edition discrepancies](../../../review/society-recheck.md). Keep both related. Separate historical context from the three new bounded claims.
- [X] T471 Add bilingual tests of alternative explanations for fewer approvals and a later broadcast. Recompute the approval mix and check the independent script in both languages.
- [X] T472 Run 89 candidate Python and 16 Node tests, check 42 pairs at both widths and verify M1 checksums. Keep reader and independent gates open.
- [X] T473 Continue T382 and T386 on the related frontier sources. Trace Barabási’s Network Science and the Lean reference. Check which conclusions follow from network statistics and what a formal proof checker can certify about a real-world claim.

## Phase 82 — T473 formal and empirical checks

- [X] T474 [Restore the Lean source and check Network Science](../../../review/frontier-proof.md). Keep the old network title related. Extend claim checks to the two frontier pairs.
- [X] T475 Restore the integer example, add two school population completions and test the frontier link. Enumerate the six contact orders and all 401 possible counts of additional supporters.
- [X] T476 Run 92 candidate Python and 16 Node tests, check 42 chapter pairs and two frontier pairs at both widths and verify M1 checksums. No Lean execution or reader study.
- [X] T477 Continue T382 and T386 with the candidate’s cross-page references. Check whether linked examples exist and still match the claims in all six frontier pairs and the world kernel pages. Prioritize missing examples and changed assumptions after migration.

## Phase 83 — T477 cross-page references

- [X] T478 [Review six frontier pairs and both kernel pages](../../../review/cross-references.md). Replace obsolete society chapter references, restore the fare exercise and qualify the Twitter finding.
- [X] T479 Check 12 exercise targets per language, the 34 kernel prompts and six project return links. Test example content in its linked section and recompute the fare.
- [X] T480 Run 97 candidate Python and 16 Node tests, 42 chapter pairs and six frontier pairs at both widths, and M1 checksums. Leave independent and reader gates open.
- [X] T481 Continue T382 and T386 on the society frontier. Verify claims of consensus and forecasts about digital currencies, media regulation and inequality. Distinguish dated observations, competing mechanisms and judgments. Recheck both languages before refreshing the page date.

## Phase 84 — T481 society frontier

- [X] T482 [Review the society frontier pair](../../../review/society-frontier.md). Check the survey population, scope of the elections guidance and income definitions. Correct the publisher and separate forecasts from observations.
- [X] T483 Add five evidence records and check both languages against the 104-bank survey and the two-household example.
- [X] T484 Verify 98 Python and 16 Node tests, browser checks at 390 and 1536 px, M1 checksums and temporary local preview. Keep independent review and reader gates open.
- [X] T485 Continue T382 and T386 on the mathematics frontier. Check PISA and AI education sources, especially what students can do after tools are withdrawn. Review both languages before refreshing the date.

## Phase 85 — Craft context and original examples

- [X] T486 Compare five sections in each of 54 original chapter pairs with registered destinations. [Index rewritten sections](../../../review/context-diff.md) separately from semantic verdicts.
- [X] T487 [Revisit the eight original Practice chapters](../../../review/craft-context.md) and repair the nine bilingual Craft chapters. Reconcile the locked bin, book code, duty card and second handoff draft. Restore background, transfer examples and seven bounded source records.
- [X] T488 Check the new sequence and sources, run 100 candidate Python tests and 16 Node tests, browser widths 390 and 1536, M1 checksums and 18 local preview pages. Independent and reader gates remain open.
- [X] T489 Continue T486 in the other five paths. Compare the actual prerequisites, examples and applications in both languages, starting with the changed mathematics examples. Document lost reasoning separately from editorial corrections and changed wording.

## Phase 86 — Version roles and mathematics

- [X] T490 Record the read-only registered original and the candidate as the sole editorial target. Verify the 162-file baseline and M1 forms without resetting the working tree.
- [X] T491 [Review changes in mathematics](../../../review/math-context.md), add a cubic rate example and reconstruct a curved-rate integral. Preserve the assessed exercises. Check T485 claims against the trial, review and OECD framework.
- [X] T492 Verify 102 Python and 16 Node tests, 390 and 1536 px browser checks and six local preview pages. Keep T489 open for remaining semantic review and all independent reader gates open.

## Phase 87 — Philosophy migration review

- [X] T493 [Compare the eight original philosophy chapters with nine candidate pairs](../../../review/philosophy-context.md). Revisit the missing historical context and daily exercises. Record six sources and their inference limits.
- [X] T494 Clarify the game reset, switching and qualification rules. Recalculate four strategies and distinguish matching frequencies from separating risk. Restore the argument map and job-change example.
- [X] T495 Verify 105 Python tests and 16 Node tests, browser widths 390 and 1536 with the two new folded examples, 18 preview pages and M1 preflight. No reader outcomes inferred.
- [X] T496 Continue T489 with Nature. Compare the original and candidate mechanisms, units, diagrams and experiments. Reconstruct missing conditions before updating bilingual pages. Society, Life and remaining cross-path review stay open.

## Phase 88 — Nature mechanisms

- [X] T497 Recover reinforcing feedback and compare changing the clock with changing the water level. Replay ice, carbon, signal and stability examples. See the [nine paired cases](../../../review/nature-context.md).
- [X] T498 Verify quantities, diagrams, 110 Python tests and 16 Node tests at this stage. Check both languages at 390 and 1536 px.

## Phase 89 — Candidate preservation and missing premises

- [X] T499 Document how topic merges can lose reasoning under T335–T336. Connect FR-041 to the [migration review procedure](../../../review/workflow.md) and the separate claim audit.
- [X] T500 [Compare Society and Life](../../../review/social-life-context.md) against the old eight chapters each. Restore the scoring, exam and future-letter cases with alternative explanations. Recalculate trade, leverage and deposits. Add negotiation to Craft 07.
- [X] T501 Move or restate premises in 29 pairs. Check the 108 original chapter entries, 118 candidate openings and 11 paired reasoning examples separately from edition fingerprints. Test missing steps, ordering, footer leakage and stale migration data.
- [X] T502 Record local checks in [quickstart §12](quickstart.md). Reconcile implementation tasks with candidate evidence. T489 covered editorial comparisons across six paths. Independent claim coverage and reader effectiveness remain open under T337, T346, T350 and T354.

## Phase 90–91 — Carry forward reviewed text

- [X] T503 Restore five paired sets of retrieval exercises, mastery checks and remediation. Restore 20 learning-path headings and 14 renamed bookmarks. Check 844 retained and 1,380 moved headings, including 144 offline destination links.
- [X] T504 Separate unaided recall from reopening a draft and recognizing a venue from verifying a trip. Recheck C03.resume and L07.intent against the sources in [memory evidence](../../../review/memory-evidence.md).
- [X] T505 Carry forward [65 original blocks in nine paired examples](../../../review/reused.json). Verify their order within the destination sections and provide a private comparison of original blocks and successor sections. T337 and independent outcomes stay open.
- [X] T506 Merge seven further bilingual cases into existing chapters. Preserve 40 source blocks and connect them to changed conditions, worked comparisons and counterexamples. Verify all 14 local pages and the [original passages in their new sections](../../../review/reused.json).
- [X] T507 Reuse 42 original passages across five more bilingual examples on sorting, starting work, lending, permission and network reach. Preserve the old opening links and distinguish the observations from the conclusions they support.
- [X] T508 Organize the [Chinese](../../../src/zh/learning_path.md) and [English](../../../src/en/learning_path.md) checklists around 19 questions across six paths. Connect related examples through nine starting points while retaining chapter order, prerequisites and practice keys.

## Phase 92 — FR-041 bilingual passage and counterexample review

- [X] T509 Trace selected derivations and cases from all 54 original chapter pairs in the [passage register](../../../review/reused.json). Compare the discrete item bill and continuous rate calculation in Math 13. Distinguish existing matches from new prose.
- [X] T510 Reconnect one application per former practice chapter and [56 misconception prompts](../../../review/misconceptions.md) from 40 original non-math chapters with counterexamples in both languages. Check the legacy section routes.
- [X] T511 Search all 6,329 original blocks within language, separate repeated text and markup, and surface split passages in the private comparison. Keep semantic review open. See [workflow](../../../review/workflow.md).
- [X] T512 Continue T337 and T354 by comparing the remaining source claims, evidence, worked examples and keys with their full bilingual destinations. Record the exact premise, counterexample and teaching effect before accepting a correction or removal. Text matches and sample coverage cannot close T346 or T350.

## Phase 93 — FR-041 bilingual checks and worked examples

- [X] T513 Map the [40 pairs of non-math checks](../../../review/practice-transfer.md) to the learning paths. Keep the 129 foundation questions and 40 transfer prompts per language separate from their answers. Document corrections and leave M1 unchanged.
- [X] T514 Reconnect [40 pairs of example sections](../../../review/worked-transfer.md) to specific headings. Add 36 bilingual examples or groups and use four existing explanations. Restore the tank calculation and compare the balance sheets after two equal payments.
- [X] T515 Check legacy links, nested answer visibility, reading times, both viewport sizes and the candidate text against the pre-edit snapshot. Record the [scope of comparison](../../../review/workflow.md). T512 remains open for individual claims and supporting material beyond these examples.

## Phase 94 — FR-041 · Compare the three texts

- [X] T516 Freeze the [earlier candidate](../../../review/early.json) independently of the 54-pair original. Trace the original, early and current passages in both directions through the [reading tables](../../../review/reading/README.md). Keep splits, moves and new material identifiable.
- [X] T517 Check all 688 original groups against the 1,045 groups of the merged text, including the 406 that lead to several destinations. Use [the local comparison](../../../review/workflow.md) to reproduce the links. Keep the 759 registered verbatim blocks separate from editorial judgments about an argument. T256, T337, T512.
- [X] T518 Compare the [original citation groups](../../../review/attributions.md), [early citation changes](../../../review/early-sources.md), [non-math stage questions](../../../review/stages.md), [mathematical cases](../../../review/math-evidence.md) and [nine supporting pages](../../../review/reading/guides.md). Record evidence limits for T360–386 including the withdrawn OECD chapter and mismatched attributions. T371 remains open for source-text work.
- [X] T519 Build reproducible, reversible excerpts for each language and version. Locate evidence and limitations separately. Preserve open individual and independent reviews when the evidence does not decide them. Verify all 677 linked reference positions and their questions against the rendered text.

## Phase 95 — FR-016, FR-041 · Restore the reader's reasoning

- [X] T520 Recover missing conditions, numerical steps, rival explanations and changed cases. Use the [first and second attempts](../../../review/attempts.md) and [model comparisons](../../../review/models.md) for T299, T300 and T337. Distinguish practice from results.
- [X] T521 Recompute signed rates and bounds, supply the endpoint argument and test what fails without it. Replay the [136 named formal claims](../../../review/proofs/claims.md) with their assumptions. Check the [empirical corrections](research.md#decision-34d--three-versions-and-five-observations--2026-12-28) by checking the affected comparison and its limits.
- [X] T522 Provide optional reading pauses, the one-card decision, the paper trial and the photography task. Connect the handoff, revision and later re-test to the printable project sheet in both languages. Keep exposed [simulations](../../../review/transfer.md) separate from SC-030, T311 and T314.
- [X] T523 Reconcile worked cases and separate criteria, recovery routes, cross-path links, prerequisites and estimates. Preserve the [five fields of each project brief](contracts/authoring-contract.md). Check that the next reader can locate the project from its chapter and scenario.

## Phase 96 — Local practice and access

- [X] T524 Recheck the 59 applications and their 59 changed cases outside the surrounding paragraphs. Supply missing premises such as the bus counts, reprint rule, common scale, delivery time and trial criterion. Generate method-free numbering, separate question files and keys outside the book. Keep both languages in the same order. See [practice instructions](quickstart.md#local-review-of-the-merged-draft--2026-12-28).
- [X] T525 Supply MathML with visual equations, preserve bookmarks and check single-case printing, keyboard access, small screens, source links and the isolated build. Verify the M1 fingerprint and record the [hold](quickstart.md#local-review-of-the-merged-draft--2026-12-28).

## Phase 97 — Publication changes and counterevidence

- [X] T526 Reconcile explicit DOI, PubMed and PMC references across the three drafts with an [offline publication index](../../../review/notices.tsv). Distinguish duplicate identifiers, linked corrections, in-place corrections and title searches. Record the scope of the CSV comparison in the [editorial notes](../../../review/notices.md).
- [X] T527 Separate the two outcomes in the coin study, the two publication notices in the feed study and the two comparison groups in the diffusion study. Provide a bilingual exercise in changing one observation and defending both answers. Keep source-level limitations open under T371.
- [X] T528 Check local identity links in the candidate harness. Exercise reordered references, malformed data, DOI aliases, duplicate notices and missing identifiers. Keep the optional CSV input outside the ordinary offline build.

## Phase 98 — Independent attempts before explanations

- [X] T529 Give readers a chance to separate rival logarithm rules, reconstruct a missing corner, compare ribbon with cloth and test an inverse relation. Preserve existing bookmarks. Check the new numerical cases in each language.
- [X] T530 Replace leading prompts with observable decisions in the original group assignment, barter, family discussion, weekend, rehearsal and planning cases. Revisit the hypotheses and limits in the first attempt and the explanation.
- [X] T531 Record [reasons for revising 55 previously registered passages](../../../review/rewritten.tsv). Keep them separate from literal reuse. Match the original line to the revised same-language excerpt in the local comparison and test missing, duplicate and misdirected records.

## Phase 99 — What a cited section actually supports

- [X] T532 Compare 99 bilingual OpenStax positions to 81 current source pages. Preserve the reasons for two other section choices in the [comparison](../../../review/openstax.md). Narrow the development claim and give precise sources for testimony, soundness and the moment arm.
- [X] T533 Add two independent bilingual attempts before revealing the solution. In N03 recalculate the same observation with two rounded constants. In P02 construct a counterexample with both premises true. Preserve the original explanations and further exercises.
- [X] T534 Check one-to-one coverage of source positions and exact section links in the comparison. Recompute the threshold case and enumerate all four schedules. Check that the reader can attempt each before the answer opens. Record source support separately from independent review and study outcomes.

## Phase 100 — Reconstruct what a view count measures

- [X] T535 Read the two published corrections to the feed study, identify the affected figures and columns and distinguish a conditional estimate from recovered observations. Keep the authors' expectations separate from independent replication. See [publication changes](../../../review/notices.md).
- [X] T536 In both [Chinese](../../../src/zh/society/frontier.md) and [English](../../../src/en/society/frontier.md), reconstruct three counts, correct a proposed AI summary and give two histories consistent with one aggregate. Check both references and the hidden answer.

## Phase 101 — Derive a bound with incomplete records

- [X] T537 Keep the [five worked readings](../../../src/zh/world_logic.md#最小内核五个不变量与一个成长循环) behind the reader's first attempt. Route the next shift through the bilingual learning paths. Ask for a form before supplying the time slips.
- [X] T538 In [statistics](../../../src/zh/math/02-statistics-judgment.md#lunch-log) compare two possible histories, change the deadline, and ask another person to use the form. Recompute the totals and bounds in both languages. An exercise about handoff provides no evidence of an actual handoff.
- [X] T539 Check both directions of the waiting-time bounds, the alternate publication schedule, the non-unique view count and the heat estimates. Replay all [143 statements](../../../review/proofs/claims.md) and inspect the axiom reports. Keep realistic inputs, original sources and reader outcomes outside the formal result.

## Phase 102 — Read further with a question

- [X] T540 Compare chapter and frontier bibliographies against local evidence bindings in both languages. Preserve the inherited titles. Check [other editions and available material](../../../review/workflow.md#从一条阅读建议查到原书).
- [X] T541 Supply [65 chapter prompts](../../../review/further.json) and six frontier prompts in each language. Make the question specific to the local problem. Keep suggestions out of the numbered evidence list.
- [X] T542 Check bilingual coverage, the rendered links, labels, questions and reader controls. Include the extra publication identifiers in the [offline check](../../../review/notices.md). No new independent evidence or learner outcomes follow from a link.

## Phase 103 — Recovery of a missing step

- [X] T543 Check diagram descriptions, show the half-chord construction and restore the intermediate square in both languages. Record [the two further wording changes](../../../review/rewritten.tsv) separately from the 759 literal passages.
- [X] T544 In [rates](../../../src/zh/math/12-calculus-rates.md) ask which interval the reading belongs to. Compare a rising speed with a constant speed and a shifted initial reading. In [accumulation](../../../src/zh/math/13-calculus-accumulation.md) derive the endpoint bound from the actual pipe. Recompute both cases.
- [X] T545 In [cooperation](../../../src/zh/society/05-institutions-and-cooperation.md) distinguish merging report entries from changing how people earn points. Check two authors with the same idea. Follow the change into the local exercise, graph, answer and comparison.

## Phase 104 — Look behind the summary

- [X] T546 Revisit [the ant observations](../../../review/nature-recheck.md#用原文校正摘要) in the 1944 paper. Distinguish the displacement from the duration and the observed deaths from a complete count. Keep the abstract available for comparison and test both languages.
- [X] T547 Compare the published lecture and the older title. In N07 keep two journeys compatible with the new records even after one prediction wins. In P08 separate the historical aim in the bathing example from the proposed classroom decision.
- [X] T548 In C03 apply the stopping rule from [the English account](../../../review/memory-evidence.md) to a recall list. Distinguish reporting an activity from recalling its details and resuming it. Preserve the edition qualification.

## Phase 105 — Recreate the comparison

- [X] T549 In N04 return to [the recorded observations](../../../review/nature-recheck.md#n04-蛾不见了观察者看到了什么). Account for six years of releases, distinguish a disappearance from a witnessed event, and compare the group proportions in two different seasons. Recompute each in the bilingual questions.
- [X] T550 Give the reader enough information to construct two trajectories from the same endpoint speeds. Test both answers. In M01, M03, M04 and M10 align the bilingual checks on relative frequency, the unit conversion, the position on the rule and the real square root.
- [X] T551 Recheck the changed chapter, source questions, application, graph and local navigation. Preserve the limits on independent review, testing and release.

## Phase 106 — Ask for something the reader can inspect

- [X] T552 In C05 and C07 ask for a pair of sightlines and two honest completion messages. In L06 and L08 separate a prior commitment from an invitation and an access right from the timing of a handoff. In P04 define which measure counts before choosing a queue.
- [X] T553 Retain the original four bilingual paragraphs from the slow motion example. Ask for two measurements with units before showing the example. In [N09](../../../src/zh/nature/09-comprehensive-review.md) produce two sets of visits and misses for the same observations. Recompute the two changes before allowing repeat sightings.

## Phase 107 — Restore a thread split across paths

- [X] T554 Connect the original mindware cases across P05, C04 and P09. Test telling, doing, adopting a practice on a fresh task, and choosing another tool when no method was required. Keep the [original placements](../../../review/reading/philosophy.md) in view.
- [X] T555 Restore [the original book and the authors' account](../../../review/practice-evidence.md#三份稿子哪条反馈对下一稿有用) alongside the separate music research. Add a bilingual check on turning feedback into a revision. Reconcile the bibliography and verify that the original entry points to both meanings of practice.

## Phase 108 — Check what each question gives the reader

- [X] T556 Review the 220 paired thinking stops. In N02 let the driver continue through the first round in which the last car can move. In N09 distinguish a device controlled by its sensor from one controlled by a timer.
- [X] T557 In P06 count setup time for each group that must assemble its own equipment. In P08 promise an update only where opening is still uncertain. In L08 check custody and authority separately from physical possession of the key.

## Phase 109 — Let the reader choose a second test

- [X] T558 Add a [different meter](../../../src/zh/learning_path.md#meter-retry) and [the same check in English](../../../src/en/learning_path.md#meter-retry). Ask for a prediction, a new interval and a log that another cyclist can fill out before opening the check. Connect M12 to the exercise and the worked check back to the proof.
- [X] T559 Extend [the formal checks](../../../review/proofs/claims.md) to the two sighting histories in N09, the two speed curves in M10, accidental agreement in M12, the new meter and the short-window bound in M13. Replay all 151 named theorems against the pinned Mathlib. Preserve the distinction between a model and a physical measurement.
- [X] T560 Recompute the example with rational arithmetic, test the closed answer and return link in both languages, and recheck passage locations, derivative steps and both builds. Keep exposed exercises out of unseen tests. T346, T350 and the study and release decisions remain open.

## Phase 110 — Keep a question and its insight in view together

- [X] T561 Repair the editorial links to the support-page list, feedback, the flashlight, news outside the group, stages of a crisis and handoff. Check all 759 registered passages on the right page and inside a linked scope. Test a misplaced but still intact paragraph.
- [X] T562 In both languages compare each of the 116 original prompt and insight pairs. Keep the exact locations of 259 blocks and record the changed examples and reasons for the other 205, including 32 already reviewed. Make both halves searchable together in [the local comparison](../../../build/passages.html).
- [X] T563 Restore the open choice of tools in M05 and let the reader test a third shape before viewing the counterexample in M06. In L07 and C04 restore the student's own time comparison and article recall. In P03, P08 and L06 recover a reason to change one's mind, an everyday concern and a delayed second judgment. In S07 and S08 distinguish records from outcomes and connect a fee to the separate comparison with compounding.
- [X] T564 Exercise the links, negative cases, uncovered and folded explanations, and same-language retrieval at both viewport sizes. Check both versions of each affected page. Independent verification remains separate.

## Phase 111 — Trace the earlier candidate from its own questions

- [X] T565 Repair the L03 attachment, L07 rental and L09 attendance entries. Trace each language's 195 earlier pairs to the current exercises. Show the two destinations of the mismatched P01 exercise and the combined forecast questions in P05. Check question order, language and the destination of the insight separately.
- [X] T566 Start a second project on the [back of the card](../../../src/zh/craft/01-choosing-problems.md#own-problem). Keep the worked example and take the personal prediction to C09. Ask for a first attempt, an observed action, one change and a new trial. Keep failed and unassisted trials distinguishable.
- [X] T567 Test the local [three-edition comparison](../../../build/comparison.html) and the C01 → C09 → learning path → C01 route in both languages. Verify that redirecting the earlier L07 prompt to the background fails. Keep assessment material private and the release on hold.

## Phase 112 — Does the same total imply the same people?

- [X] T568 Restore the earlier deposit question in [Society 9](../../../src/zh/society/09-comprehensive-review.md#押金让人更守约了吗) and [its English counterpart](../../../src/en/society/09-comprehensive-review.md#did-a-deposit-change-behavior). Link the early prompt and insight to S09.claim. Keep the five-minute rule and the question about an individual’s attendance separate.
- [X] T569 Ask the reader to disprove the AI claim with names before showing the table. Check all 2,025 pairs of absence lists and all three overlap counts. Compare the two waiting lists by both admissions and success rate. Check the limits of each inference.
- [X] T570 Replay the three [S09 theorems](../../../review/proofs/claims.md) and test both folded answers in both languages. Recheck the 221 stops per language and keep this exposed case outside the reader studies.

## Phase 113 — Can a reader build and challenge a measuring rule?

- [X] T571 Keep the [original rate project](../../../src/zh/independent_capability.md#路径实践项目简报数学) and extend the M12 rounding problem with an optional [two-photo card](../../../src/zh/learning_path.md#speed-card) and [English exercise](../../../src/en/learning_path.md#speed-card). Take a prediction before supplying the motion model. Let the reader choose and collect only one pair, build the card and state when it must be withheld.
- [X] T572 Independently recompute the examples and prove the general rule and its limits in [Calculus](../../../review/proofs/real/Calculus.lean). Show why the other pair cannot supply the guarantee. Check the added observation, the cubic alternative and the changed time stamp. Self-checks may not supply the next volunteer’s response.
- [X] T573 Check the two language routes and the six independently closed parts of the project, small screens and project-only printing. Retain the M1 release hold and study exclusions.

## Phase 114 — Recover the question, the solution and a way to check it

- [X] T574 Check the 55 numbered math questions and 13 changes of conditions per language through the [old and new chapter ends](../../../review/math-context.md#核对数学章末的问题和答案). Preserve 45 prompts as written and document the ten changes. Trace all substantive blocks in the first exercises and keys. Add the 74 missing explanations to the private comparison without counting the two previously documented chord solutions twice.
- [X] T575 Show which long-run result the dice argument misuses. Work the mirror ratio in the fifth geometry question. In the last math chapter use actual ordered lists to reverse a prediction and return the expanded numerator to the derivative definition. Check both languages against the relevant sources and recalculate.
- [X] T576 Test the original and revised question numbers, changed cases, folded keys, counterexamples and same-language destinations. Keep the reinvention tasks distinct from the 59 new retry exercises per language, the frozen M1 pilot and any unseen study.

## Phase 115 — Does a moved question still have the right answer?

- [X] T577 Review [40 non-math practice sets](../../../review/practice-transfer.md) per language. Compare all 129 questions, including the old unnumbered review. Record which language required the missing interest convention and why a reader still has to provide an example.
- [X] T578 Connect all four parts of each set to the original. Keep 68 same-slot blocks per language, follow one old brush example to both destinations, and record the remaining 91 changes per language in [the comparison](../../../review/rewritten.tsv). Count a list of answers as one block even when several questions are answered.
- [X] T579 Test the destination and role of each revised block in each language. Check both local preview links against their source headings before building. Verify the compiled sites and the private comparison. Keep published pages, exposed tasks and independent outcomes separate.

## Phase 116 — Can the reader start without seeing the solution?

- [X] T580 Separate prompts from names, answer links and worked results in the two introductions and all six path reviews. State what a reader should produce before checking. Exercise open and closed states in both languages.
- [X] T581 Restore an independent step before the differential quotient in M12 and test an answer against a constraint in L05 and N05. Check that the changed question is still answerable with the key folded.
- [X] T582 Check M02, N01 and S06 against the earlier reasoning and the [history of credit](../../../review/money-evidence.md). Supply an alternative distribution, a second flow measurement and another same-day entry. Separate records of credit from claims about the origin of money.
- [X] T583 Trace 56 additional source blocks and their reasons in [the comparison](../../../review/rewritten.tsv), update the chapter records, and retest the local questions and answer visibility.

## Phase 117 — Can the reader check the claim against the source?

- [X] T584 Read the two-language questions and keys for 680 records and revise 159 entries across the six paths and guides. Record the [scope and examples](../../../review/workflow.md#查证题能否自己复算). Check the original reporting period, release date, costs, denominators and units where they affect the answer.
- [X] T585 Return to the primary tables and figures for M02 and the learning path. Distinguish Galton’s prose count from Table I, grouped medians from individual forecasts, and intermediaries from transfers on completed chains. Keep the discrepant counts visible.
- [X] T586 Reconstruct contact with a tile of finite thickness in N06. Add a scale drawing, check the force arm at first contact in the stated model and give a gap the diagonal alone cannot settle.
- [X] T587 Replay the five additional [math and nature proofs](../../../review/proofs/claims.md), check their assumptions against the bilingual paragraphs and exercise the built pages on narrow and wide screens. Keep external evidence, formal deductions and observed reader outcomes separate.

## Phase 118 — Which conclusion survives a different source?

- [X] T588 Trace [eleven related occurrences per language](../../../review/related-editions.md) to the original passages and present evidence. Preserve the original distinction between a model and a later investigation in S08. Add 48 same-language block decisions. Do not count a duplicate attribution as independent support.
- [X] T589 Restore the question left in a draft in C03. Compare two different summary measures. Separate who received a message from who read it in L04. Test a reversed comparison in P09 and a competing explanation in P08, N07, S07 and S08.
- [X] T590 Ask for a rule that grows forever without taking the lead. Prove a daily gain bound, eventual overtaking, two counterexamples and a sufficient lower bound in M03. Replay all 172 named Lean results with their reported dependencies.
- [X] T591 Recount the endpoints in the network example independently of a conflicting sentence. Add checks for the mistaken endpoint, the task summary, the roster reversal and the folded examples. Distinguish the book’s constructed examples from the research.

## Phase 119 — Where did the second example go?

- [X] T592 Follow the 19 restored bibliography items in each language back to their uses. Compare the bank deposit and inherited variation examples in place. Add 34 [specific revision reasons](../../../review/rewritten.tsv) for the other seventeen pairs. Keep original observations distinct from new exercises.
- [X] T593 Recheck both predicted counts against the [published table](../../../review/philosophy-context.md) and leave the answer closed. Count outcomes for an independent small trial. Supply two competing predictions for the unobserved degree in [the network exercise](../../../review/network-evidence.md).
- [X] T594 Fix destinations for the feedback, traffic, extra interest and retrieval examples and the earlier candidate’s timed work, outcome prediction, melting, lateral reading and glossary links. Recount 1,379 links across 688 original groups. Recheck both languages.
- [X] T595 Test that unique retained sentences lead to a corresponding passage from both input editions. Exercise omitted, repeated, changed and language-specific examples. Document [which omissions still need individual review](../../../review/reading/README.md). This detects some misdirected comparisons and never decides truth.

## Phase 120 — Can another person use the result?

- [X] T596 Connect both introductions and learning paths to the stage photo problem. Keep the next board layout under a separate cover. Ask for a trial, a revised promise and an original problem. Verify the change from fixed marks to reusable stickers by enumeration and [Lean](../../../review/proofs/Applied.lean).
- [X] T597 Check the units in Graunt’s argument against chapter XI and index item 74. Compare a death count with a count of families losing someone, reproduce two estimates and construct a case in which both agree and both fail.
- [X] T598 Preserve the old five-score example verbatim, test how much a maximum can tell us, make each of the growth challenges available without its predecessor’s solution, and let the slide rule run out of room. Check the physical alignment against the figure.
- [X] T599 Trace the remaining distinct changed or relocated blocks from M01–04 in both languages. Add 251 individual editorial explanations and a filter for missing ones. Keep exact copies, repeated passages, evidence quality and independent review separate.

## Phase 121 — Can a reader reject both models and design a better test?

- [X] T600 Keep the tower and tile constructions and the original circle argument. Ask which measurement is independent. Separate silhouette, column count, maximum height and layers in the seven-cube design, with and without an upper gap.
- [X] T601 Move the factor hint after the conjecture. Compare two predicted heights with a third reading. Explicitly separate the units of interval and speed error. Work out the endpoint jump counterexample, then let a reader request a clue without opening the entire antiderivative calculation.
- [X] T602 Let the reader construct a triangle where either piece works, and state who picked the initial triangle. Add eight proofs covering shared assumptions, projections, integer examples, measurement and the two branches. Replay 181 named theorems with Lean 4.24.0 and check their axiom reports.
- [X] T603 Trace another 670 original blocks in M05–14 and the mathematics frontier. Including earlier rounds, 1,135 entries have location-specific reasons, 841 blocks have exact text on their routed page and nine recurring fragments require separate handling. This inventory does not give a semantic or a learner verdict.

## Phase 122 — Can a new editor use the work and defend the claim?

- [X] T604 Connect the energy log, a searchable note, proofreading, deadlines and the conditions on a promise across Life and Craft. Keep the examples of courage and food distinct in the account of Aristotle’s mean. Test which words still identify a form after a second blue form moves beside it.
- [X] T605 Recover the joint review of the first five practical abilities. Give a new editor two versions and five walks. Ask for an accurate, permitted caption, a half-hour plan and an independent reconstruction. A change in the people as well as the drawing limits attribution.
- [X] T606 Keep the observation that would contradict a predicted drop in clips. Compare a closed book and an open one, and link the test from the frontier. Require a fresh return procedure before the loan slip appears. Check its disclosure order and the destination of the trial links in both languages.
- [X] T607 Record 474 further location-specific reasons across the eight original Practice chapters and their frontier. Of 788 blocks, 556 now have explanations, 164 have exact matches on the routed page and the other 68 are recurring material or layout. Keep separate the old daily exercise, the new product test and the requirement for real users.

## Phase 123 — Can you tell the histories apart?

- [X] T608 Restore the painted markings and invite a designated critic. Use a second history and a request for evidence in both versions of the traffic task. Cover the states of all four cars under simultaneous updates.
- [X] T609 Distinguish a projection from the path of a tipping corner and give the floor bound. Separate the 1931 conference from the later publication of the map analogy. Clarify when rotational energy is excluded in the speed examples.
- [X] T610 Replay the seven additional named Lean theorems on traffic, sequence limits and two-day probability scores with the full proof set. Keep their assumptions available in the index.
- [X] T611 Trace 377 changed or moved passages from the original Nature chapters and frontier in both languages to the revised explanations, cases and exercises. Record editorial reasons and limits separately from expert decisions.

## Phase 124 — Which mistake would change your decision?

- [X] T612 Preserve rehearsal, framing, questioning, checking for bias and executable promises in a single paper task. Check both binding directions by enumeration. Check the concealed solution and the order of the pages in both languages.
- [X] T613 Add a separate student perspective to the teacher and test evidence on classroom discussion. Contrast two votes in favor of a prize. Check whether more submissions imply more writers and distinguish a count from its cause.
- [X] T614 Clarify the unit of estimation error, the admission rule versus actual attendance and the cost of delayed transition to future generations. Replay seven further Lean theorems including the 150-second crossover in clearing return slips, the counterexample and binding cases.
- [X] T615 Trace 328 distinct original locations across both languages of Philosophy to the revised material and document the limits of each editorial decision. Retain the conditions on independent retrieval, adjudication and pilot evidence.

## Phase 125 — Who took the action, and what evidence distinguishes the accounts?

- [X] T616 Separate the token holder, payer, and recipient. Restore the supplier obligation and test two times on the same date. Reinstate the finding and participant limits of the lateral reading comparison.
- [X] T617 Construct the two-slip case and test a change in detection or penalty. Restore the privacy and access questions with fictional records and the competing price, quantity and cost explanations with receipts.
- [X] T618 Prove eleven additional statements for the Society exercises. Replay all 206 named Lean statements and check the dependencies. Narrow the wording of the one-change exercise to one message in one size group.
- [X] T619 Trace 372 revised or moved passages in the two languages from the original Society chapters and frontier. Check receipt counts and income cases with the keys closed and open. Record the editorial limits separately from outcomes.

## Phase 126 — Help someone take over without guessing their motives

- [X] T620 Connect checking the cause and planning the next move in one deadline problem. Check the remaining time, the shared connection, hand delivery and timing with a different cutoff. Verify both chapter links and concealed answers.
- [X] T621 Distinguish an unrecognized exception from lack of delegated authority. Extend the display trial to ask what the person can do, what they prefer and what the back row can actually see. Revisit the controlled leadership comparison and feedback studies.
- [X] T622 Compare a missing score with an unchanged average and a mean that must rise. Enumerate 1,331 possible triples. Replay the eleven new Lean results on these exercises and their supporting calculations, 217 in all.
- [X] T623 Trace 365 original Life passages across both languages into their current examples, the restored links and the alternative explanations. Keep self-reports, demonstrations and editorial judgments separate from evidence about readers.

## Phase 127 — Reconstruct a rule, then try to disprove it

- [X] T624 Keep the initial prediction, restore a way back from a forgotten growth formula to repeated multiplication, and check a delayed ribbon example. Keep whole dots distinct from continuous length.
- [X] T625 Retain the origins, readings and earlier subject links. Reconstruct both trends among newcomers, add an explicit unknown category and trace the change from practice to Craft.
- [X] T626 Rebuild average rates on either side of five seconds and the nonzero difference quotient. Preserve identical readings in two counterexamples. Check monotonicity, a fourth reading and rounding. Replay all 227 Lean results with axiom checks.
- [X] T627 Trace 162 changed bilingual passages across the introduction, About and FAQ. Check both language builds and the concealed explanations in both viewport sizes. Leave unaided reader outcomes open.

## Phase 128 — Make the record and the action depend on the question

- [X] T628 Recheck the published toss protocol and counts, then keep the paper and preprint linked as one study. Construct the largest possible separation in four catches. Rebuild a lunch count using one switch of lines.
- [X] T629 Keep all seven cross-domain entries and all 48 model links. Add two testable route predictions, a deadline and a changed destination to the school map. Clarify negative scores and unfilled demand.
- [X] T630 Disambiguate the postal scale reading, start of lunch and correction frequencies. Ask for a written instruction that handles the order of weighing. Replay 239 Lean results, including the limits of what the scale can guarantee.
- [X] T631 Trace 156 bilingual glossary, model and values passages including corrected inferences. Check the worked examples, hidden answers, tables and both viewports. Keep reported measurements and decisions separate from evidence of learning.

## Phase 129 — Recover a second question, a delayed observation and a usable design

- [X] T632 Restore all three calculus remediation links, correct the unnecessary positive-integer restriction and distinguish the historical visual theory from the role of photoreceptors. Keep both independent sources and the original optic problem.
- [X] T633 Construct alternative beginner rosters. Check all 2,025 unrestricted and 81 stratified pairs of assignments. Preserve the difference between a comparison compatible with counts and an actual causal conclusion.
- [X] T634 Trace initial, displayed and delayed counts, predict divergence, test a card across starts and add eight formal claims. Replay all 247 Lean results. Reconnect the five levels to a woodland task with 1,296 allocation checks and evidence for the limits of inferring interaction from proximity.
- [X] T635 Trace 141 changed guide passages with bilingual destinations. Check offline builds, the four new reveals and the nested woodland questions at both widths. Preserve the guide limits, six paths and locked reader instruments.

## Phase 130 — Put the independent attempt ahead of the draft and the retry key

- [X] T636 Move the AI draft after the reader’s title and invented rosters, restore the missing class-size argument with its assumptions, remove the later visible answer and retain the distinction between independent checking and repeated agreement.
- [X] T637 Ask for four-strip designs compatible with the same two-strip record. Compare the school paper’s claims to the original reference, the formal statement and its preconditions. Keep the research paper and preprint separate.
- [X] T638 Derive both average speeds and the exact numerical gap at three seconds. Hide the four-second calculation separately. Preserve six project briefs, a concrete end point for the library log, everyday use and the resolution limit for observation rates.
- [X] T639 Record 199 changed independent-capability passages across the two languages. Verify 336 Python tests, 16 navigation tests, both viewport sizes in Chromium and the original and early edition links. No pilot, transfer or independent expert verdict follows.

## Phase 131 — Require a distinct destination or an explanation for each original paragraph

- [X] T640 Account for 152 frequently repeated introductions and other recurring passages in context. Compare the statements that follow each template, including the two uses in the quadratic calculation.
- [X] T641 Distinguish eight same-page collisions in the two languages. Connect the hidden exponent to the logarithmic notation, the triangle criteria to their proofs and the Pythagorean conjecture to the numerical trials.
- [X] T642 Bind each original prose passage to one retained position or to an explained revision. Follow all 142 original disclosures through their contents. Expose the corresponding filters in the local comparison.
- [X] T643 Reject missing answers, heading-only replacements, a reused position and a misplaced formula. Verify 340 Python tests, 16 Node tests and desktop and narrow-screen reading. Keep the study instruments unchanged.

## Phase 132 — Read both drafts through the eyes of the person running the desk

- [X] T644 Normalize the seven English chapter labels for Life, Society and Nature across links, tables of contents and graph labels. Preserve the page paths and the archived labels.
- [X] T645 Trace the 361 changed passages at this checkpoint across all nine Craft chapters and the frontier. Include the wrong-box situation, alternate entry, card mistaken for a receipt, missing order IDs and consent to try the umbrella task.
- [X] T646 Restore the queue and single-card constraint, retain both uses of a link in the note exercise, test a third sign design, distinguish fixing a register to a desk from understanding the instructions and ask whom to consult before passing an item on.
- [X] T647 Add contextual matches, bilingual explanations, destination highlights and negative tests for ambiguous, repeated and heading-only lookups. Verify the separated C08 caption key, 344 Python tests, 16 navigation tests and reading at both widths. Keep the formal pilot separate.

## Phase 133 — Edit a plausible AI draft against the evidence after writing independently

- [X] T648 Read the 2026 essay and planted-error experiments alongside the existing professional-writing and mathematics evidence. Check the original methods, exclusions, corrections metadata and shared authorship in the [research notes](../../../review/frontier-questions.md).
- [X] T649 Add a bilingual editorial exercise that preserves the true opening sentence while testing the time, scale, reference group and outcome. Keep two separate disclosures. Continue to the delayed brush task without supplying the loan slip.
- [X] T650 Repair the preconditions in the payment example and update the application graph, key, reference ledger, publication records and cross-edition comparison. Replay the six new claims about projections, hypotheses, group contrasts and denominators with Lean, 253 in total.
- [X] T651 Build and check both languages, including 344 tests, 16 navigation tests and the two-step editing exercise at both widths. These studies and formal results cannot replace any local reader observations.

## Phase 134 — Distinguish a rule from the observations that fit it

- [X] T652 Trace the early candidate through both rebuilt calculus chapters and the introduction to probability. Distinguish hypotheses about the coin from the claim that it owes a tail.
- [X] T653 Keep the conversion and both speed bounds visible. Check the readings at a corner and what survives rounding.
- [X] T654 Preserve the integral sandwich, add the twelve-liter discrepancy when only the last two minutes are refined and check the jump at the endpoint. Link the calculus reference and record both new formal checks.
- [X] T655 Replay all 255 Lean results and run the offline suite. Keep student outcomes, external assessment and promotion open.

## Phase 135 — Carry one numerical question across statistics, growth and logarithms

- [X] T656 Account for changed questions and examples across the three chapter pairs, including the table totals, the increment after the crossover and the repeated introduction to a formula.
- [X] T657 Give the two rules shared first observations, recover the comparison after the crossover and check division by zero in the test for a multiplier.
- [X] T658 Compute the first posting date twice and test a rounding proposal. Qualify the evenly spaced samples used to estimate effective sound pressure.
- [X] T659 Recheck both builds for the candidate languages, the 6,329 original positions and the changes against the early candidate. Keep the independent decisions open.

## Phase 136 — Check the geometry behind three drawings and one new measurement

- [X] T660 Locate the changed examples and prompts in both languages of M05–07, including the anomalous drawing scale, the missing measurement and the conjecture before the proof.
- [X] T661 Distinguish the eye and the tree, the initial and resized rectangle, the pivot and the moving edge. Keep the conjecture separate from what a reader actually guessed.
- [X] T662 Add a subtractive case of the angle theorem and an annulus problem. Use two disk areas to quantify the error rather than using that check as proof of the input formula.
- [X] T663 Replay 259 Lean results including the two balances, the error on one ring, the sum for n rings and the tolerance condition. Run both candidate language checks and keep the independent gates open.

## Phase 137 — Keep an independent attempt ahead of the key

- [X] T664 Align the two starting drawings and ask for the missing view before editing a draft. Trace chapters 8–11, with one physical copy of the duplicated sum-versus-product explanation and both earlier groups accounted for.
- [X] T665 Use the possible inputs to the prime claim to explain the choice of a factor. Keep the truth-table questions outside the answer and the counterexample rows inside.
- [X] T666 Build a root bound digit by digit. Compare two possible arches using different rulers, then try two shorter equal steps of the cooling model with an explicitly limited intermediate reading.
- [X] T667 Replay all 262 formal results including the common-reading criterion, the numerical arch cases and the decimal checks. Run the offline suite and retain separate human judgments.

## Phase 138 — Recover the calculations a review presupposes

- [X] T668 Finish locating changes across the 15 mathematical page pairs. Separate retrieval, pairing by preference, assisted performance and independent work.
- [X] T669 Replace an instruction to differentiate with a numerical trial, the nonzero quotient, a limit and a proposed fourth rule. Keep the discovery visible outside the first bus log.
- [X] T670 Write the press exercise in both languages. Separate an estimate of 192 sheets from the condition on downtime. Provide a changed booking for the next day.
- [X] T671 Replay 266 formal results including three display claims and both press limits. Check both widths, hides and reveals, 344 candidate Python tests and 16 navigation tests. Keep reader studies open.

## Phase 139 — Keep a way back to the question that motivated a concept

- [X] T672 Check the bilingual changes in P01 and P02. Distinguish the time on a clock at the bell from the eventual total and keep the reader free to reject either inference.
- [X] T673 Restore the links in C05 through the rehearsal example, including the order of rest, taking notes and handling a promise.
- [X] T674 Compare source and destination pages across the early and merged texts, counting repeated destinations once per source. Include tests for a dropped route and the wrong language.
- [X] T675 Check 533 Chinese and 539 English earlier destinations, chapter links and the new argument prompts. Record remaining semantic questions separately.

## Phase 140 — Connect questions, evidence and further practice in both directions

- [X] T676 Check the P03 and P04 edits against the two earlier books. Distinguish queue time and service, the assumed change without reading and the observed scores, and timing from cause.
- [X] T677 Restore paths into money, practice and cost comparisons at the relevant examples. Check incoming reading links across both languages.
- [X] T678 Use each practice card’s return links to offer further attempts at chapter ends. Include the path checklist for all nonmath chapters and a route from each final review to its frontier.
- [X] T679 Check 42 chapter and card connections per language and test the two shared cases, including a delayed diagram render. Keep the question visible and the answer closed.

## Phase 141 — Ask when an earlier decision ceases to work

- [X] T680 Locate P05–07 changes. Restore the forecast timing and the distinction between a shared rule and the outcome of an actual draw.
- [X] T681 Ask for the fewest changed slips. Retain the neighboring losing case and a further question with a new threshold.
- [X] T682 Replay 275 formal results. Include countermodels for the earlier judgments, both possible forecast records and all six boxes at two thresholds. Keep these model checks separate from claims about observations.
- [X] T683 Enumerate pairs of slips independently in the test suite. Test the bilingual task with its key closed and review the reveal. Retain the reader checks.

## Phase 142 — Check a changed mind against real figures and a real objection

- [X] T684 Trace the remaining philosophy changes in the chapter, review and frontier. Preserve current actions, the effect of an added condition and the reason for revising a proposal.
- [X] T685 Recover 72.2% and 58.8% from the results section. Disclose the old abstract and the correction without treating the mirror as a second study.
- [X] T686 Calculate both the point difference and the relative reduction. Add a bilingual question about checking a quotation and verify that the printed fractions stay in the key.
- [X] T687 Check the source binding, publication record, bilingual paths and both practice sheets. Leave independent audit and learning outcomes open.

## Phase 143 — Carry a reasoning step to another setting

- [X] T688 Reconnect the Craft examples to the relevant reasoning in both languages. Preserve the original problem and the opportunity to make something.
- [X] T689 In philosophy, give the reader a destination with a specific follow-up question about the claim or the evidence.
- [X] T690 Keep the first seven mathematics lenses usable for a second attempt in another field. Hide each follow-up with the first worked case.
- [X] T691 Check bilingual destinations against the previous page map and verify that the anchors exist in the rendered book.

## Phase 144 — Test the conditions behind prices, choices and production

- [X] T692 Recover the two uses of a work period and compare hand-feeding to automatic operation. Recheck both language versions of the example.
- [X] T693 Ask what a sale count omits at closing. Test smaller price steps, overshooting and two different queue lengths with identical receipts.
- [X] T694 Check consent and the price of lost practice time. Distinguish the adjacent booking and listening comparisons. Replace the obsolete economics department link with the relevant page of Coase’s paper.
- [X] T695 Verify the change in the production limit at both endpoints and two intermediate quantities. Replay the 283 indexed Lean results including the philosophy correction arithmetic.

## Phase 145 — Give the reader a second way to check a social claim

- [X] T696 Trace the group-work comparison and the receipts in S05 and S06. Keep unknown motives open and construct a stall that still sells the same goods.
- [X] T697 Check the alternative broadcast sequence, the audience overlap, and the question path for uneven probabilities. Preserve the opportunity to revise a real notice.
- [X] T698 In S08 and S09 check the equity denominator, refinancing, permission to enter and a missing group. Map the anonymous court log to the deliverable itself.
- [X] T699 Check the hidden second mean and source scope in the frontier. Replace two failed source destinations for the bamboo text and hypotenuse drawing and recheck the reader questions.

## Phase 146 — Check opportunity, readiness and consent separately

- [X] T700 Trace L01 and L02 to both versions. Test two records with zero questions and distinguish the cue, a start and a finished performance. Recheck the habit estimates against the research.
- [X] T701 Restore the alternatives for an unanswered message and for a replay of a lost match in L03–04. Verify which observations can actually settle a disagreement.
- [X] T702 In L05 give peers a way to record changed minds. Distinguish ability to take over from consent, and build the latest departure backwards including time to board.
- [X] T703 Exercise hidden answers for the race report, stall, production and waiting-time cases in both languages. Check the assessment examples and revision records.

## Phase 147 — Preserve the reason to change a choice in the Life path

- [X] T704 Trace the concert and changed-tour cases in both languages. Ask what a second rating would have to measure before inferring a reversal.
- [X] T705 Recheck the two resale comparisons and the time assumed by the exit offer in L07. Keep the limits of the sleep study next to the comparison. In L08 write two replies that fail for different reasons.
- [X] T706 Retain ordinary days and compare two sequences of waiting times. Explain the break-even point for organising materials. Check that time alone cannot establish absorption.
- [X] T707 Separate the later scale-floor answer from the first attempt. Run the arithmetic and disclosure tests in both languages. Extend the proof index for rental and drawing time.

## Phase 148 — Expose the measurement that distinguishes two mechanisms in Nature

- [X] T708 Compare the valve at the same initial level with and without a delay, then compare a timer to a working level sensor at a second level.
- [X] T709 Read pages 8 and 12 of Schneirla separately. Distinguish duration, displacement and observation of individual ants. Restore the test of cue persistence and both controls for following.
- [X] T710 In N03 distinguish outside moisture from melted ice. Check the 333 and 334 estimates and contrast the hot-water comparison with a mixture of two portions of liquid. In N04 preserve the family and arrival counts and distinguish the sample behind 26%.
- [X] T711 In N05 check both starting stocks before and after replacing the internal transfer with an export. Separate the mass of carbon in a leaf from the woodland budget and the two tests of nutrient balance.

## Phase 149 — Keep a second model alive until observations separate it

- [X] T712 Check the difference between a proportion threshold and a count in N06. Recompute the two-round reach of the liaison and a group member from the edges.
- [X] T713 In N07 retain the possible error in each column. Record judgments independently and separate a repeated reading, calibration at one point and a prediction at the next.
- [X] T714 Separate an energy shortfall, equality and a surplus in N08. Try two starts and three rounds after changing just the removal threshold. Recalculate the same cases outside the prose.
- [X] T715 In N09 recover the observer handover, check fixed routes against the 2015 report and preserve the other field’s tests. In the frontier vary both the strength and delay of feedback and reproduce the reversal.

## Phase 150 — Preserve the question behind a reading link

- [X] T716 Keep the two percentage calculations apart. Restore a concrete glossary entry for each scenario using the same records. Link the kernel question to that example.
- [X] T717 In the kernel, keep missed time apart from improvement, include reversal of feedback and assumptions about choice, and retain the test on a different day. Verify the scope of the optical and governance examples.
- [X] T718 Restore direct routes for split topics including external notes, habit backup, broadcast permission, network diffusion and severity. Test the links in each language after building.
- [X] T719 Reject substitutions by a sidebar, a wrong language or a self-reference when a distinct route exists. Record checks and limitations and replace stale block references in the guide rationale with the current section mapping.

## Phase 151 — What can the same record establish?

- [X] T720 Compare the four dated accounts on the author’s page. Preserve their approximate counts and incomplete works. Have readers vary the overlap while keeping the annual totals fixed.
- [X] T721 On the FAQ page, fix the common time in the limit argument. Compare the two smooth predictions on both sides of a rounding boundary and repeat with a small bias. Verify the arithmetic with exact fractions.
- [X] T722 Use the introduction to separate a statement about a mean, a change for each student and a causal effect. Keep the four paths into the book and the seven steps distinct.
- [X] T723 Have an editor distinguish the two denominators for a majority. For the correction slip give both a safe cutoff and an upper cutoff for uncertainty, then check the endpoints in both languages.

## Phase 152 — Recover the conditions of each test

- [X] T724 Restore the connection from the earlier seven steps to the two attendance bounds and the next-day three-event count. Confirm that an alternative signature does not verify the original assertion.
- [X] T725 Check the introductory definition of confounding against the two effects of a new teacher. Separate a missed day’s cost from the average for days that actually met. Recheck both languages and the source questions.
- [X] T726 On the model page keep selection and lasting changes separate after a program ends. In the forecast exercise distinguish the observation from the stated probability, and specify which cards move in the visual test.
- [X] T727 Verify both competing motion laws remain forward on the required interval. Check the velocity guarantee with a changed time, and preserve the nonzero increment in each language.

## Phase 153 — Ask for a rule another person can use

- [X] T728 Reconsider the same two-page draw from the other author’s side, derive the limit for any single inspection at the given penalty and leave room for a new rule. Check the payoff sums.
- [X] T729 Give the forest desk five staggered loans. Find a feasible typed assignment and a plausible first loan that blocks the last. Restore feasibility by changing a return time and test the inspection delay. Enumerate the possible assignments independently.
- [X] T730 Finish the same-language passage explanations for the six paths, frontiers and nine guides. Reconcile the 10,906 earlier blocks with 3,504 same-text matches, 4,245 editorial links and 3,157 labels. Keep 6,329 original blocks under their own checks.
- [X] T731 Make missing earlier explanations an error even for a whole missing page. Show category counts per page and verify search, one prior split and the last guide edits. State the distinction between traceability, truth and learner evidence.

## Phase 154 — Test the limit written on a handoff note

- [X] T732 Fix the inspection lottery before either author acts. At the forest desk keep every loan fifteen minutes and ask for a maximum tolerable inspection and the first failing request. Compare both language versions and enumerate allowed assignments.
- [X] T733 For arbitrary finite positive-duration requests prove the exact capacity condition with half-open intervals. For typed loans check ten pairs and the changed return time. Keep the two hypotheses separate.
- [X] T734 Check both incentive calculations, strict increase of both competing distance laws and centimetre rounding with and without a common bias. Run Lean and inspect the full axiom report for the 292 named propositions at this stage.
- [X] T735 Preserve the original IFRS link and provide the open paragraph in the Australian compilation. Identify eight parallel destinations by their actual roles in each language and check the bindings offline.

## Phase 155 — Keep the misconception and the response together

- [X] T736 Recover the precise early English N06 misconception. Give the four-person result after six transmissions and state the missing link assumption. Limit the N09 conclusion to communication between teams. Recount 3,505 earlier same-text blocks and 4,244 edited blocks.
- [X] T737 Use a known reference to name measurement error after the reader calculates. Add the VIM definition and a signed cancellation case to N07 in both languages. Keep all previous source IDs.
- [X] T738 Align C03’s recognition, recall and performance claim with both chapters. Check all 77 declared misconceptions per language for their place in the section and a separate response. Exercise missing, displaced and mathematical cases.
- [X] T739 Recheck the candidate reading budgets, anchored models and bilingual explanations. Keep explanations subject to editorial review regardless of the structural result.

## Phase 156 — Follow each half of a relocated argument

- [X] T740 Recover exact later destinations for the shop, editing, weather and log examples. Separate three earlier English transfer questions from unrelated ranges in chapter openings and history.
- [X] T741 In each language identify supplementary positions for 34 earlier candidate passages and five original blocks. Trace the integral sign, the price example, the upload example and the proofreading comparison across their local explanations.
- [X] T742 Use the same positions for the private HTML review and the sentence export. Check the destination block for a uniquely retained sentence. Reject a missing secondary explanation, a header or an unrelated block.
- [X] T743 Replay both directions. Verify positions across 31,757 blocks and 94,149 review excerpts at this stage. Preserve all authorship, independent judgment and reader-outcome distinctions.

## Phase 157 — Give the reader enough evidence to disagree

- [X] T744 Reconstruct the card position, hand and viewing angle for C05. In C06 retain a seven-second withdrawal separately from correct response times. Check completion with and without help at the path frontier.
- [X] T745 Restore the 127-viewer denominator and all seven withdrawals from Gross’s footnote 4. Keep his two findings on the same paper with two distinct questions. Validate source order, paragraph markers, return links and individual checks.
- [X] T746 Correct the zero-transition test for growth, require a width and scale before area conversion and make the general altitude proof independent of knowing the numerical hypotenuse. Supply S05’s counts before revealing deductions.
- [X] T747 Compare group and person weights in S03 against Rondeau et al. Table 2. Test a new gap choice at the Nature frontier and a time-order rebuttal at the Philosophy frontier. Preserve the distinction between proposed observations, existing research and actual reader work.

## Phase 158 — Let learners discover the limit of a rule

- [X] T748 Provide four bilingual problem entries, access to the data before evaluating an AI draft, and a paper check for the reversed booklet. Check targets at mobile and desktop widths. Keep answer and citation return counts distinct when multiple questions refer to one passage.
- [X] T749 Remove the magnification clue from the independent counterexample. Check the timing for simultaneous starts and reuse. Specify a single photographic beat, both endpoints and which allowance may change. Give a definite prediction to refute in the paper-strip task.
- [X] T750 Revisit misconception explanations, including hypotenuse selection, impossible heights, the location of a rotation, the interval of a rate and a dry day under an 80% forecast. Restore a same-hours comparison for production and a test of payment eligibility. Track the specific reason for changing the old M06 passage in both drafts.
- [X] T751 Prove when two ways of averaging coincide for two positive benefits. Construct two three-person records with the same totals and both reported averages. Check both directions of the calculation, enumerate feasible examples and replay the 298 named Lean results with axiom reports. Keep independent evidence open.

## Phase 159 — Connect the reference to the decision it can change

- [X] T752 Locate the two dimensions of goods in the lecture, monitoring and participation in the original table and the fishing rotation in the case. Correct the source destination in both Society chapters and retain the qualification on the facing page.
- [X] T753 Identify the 1984 appraisal distinction and its scope separately from the film study. Supply both languages with a way to test whether a later deadline addresses the stakes for each writer.
- [X] T754 Restore the conditional transition after the rejected flight predictions. Compute the two possible exposure times and give the reader a way to change the verdict with a better clock. Verify both intervals with exact arithmetic and Lean.
- [X] T755 Distinguish fixed requirements per batch from fixed total hours. Derive a case in which a combined saving cannot be divided as whole years, give a half-year alternative and verify the boundary with enumeration and Lean. Keep the new cases out of held-out tests.

## Phase 160 — Let the learner decide what would count as a test

- [X] T756 Keep the four method lists in both languages, remove the timing hint from the visible promise and test closed, keyboard and rereading behavior. Preserve cross-edition mappings to the lists and all subsequent reasoning.
- [X] T757 In the existing source records and local comparison, connect selected premises, calculations and limits to exact sentences. Retain separate pointers for direct citation cues. Reject ambiguous matches, missing translations and unrecognized roles.
- [X] T758 Recheck the unit counts in the matching study. Ask the reader to choose between 21 studies, 42 outcomes and 101 estimates. Recalculate the 11 positive crossover patterns with the right denominator.
- [X] T759 Let the reader choose a more precise thermometer or a later observation. Bound the multiplier before rounding and check both predictions including a reading that fits neither. Recheck the arithmetic, Lean propositions and local manuscript comparisons.

## Phase 161 — Handing a real question across paths

- [X] T760 Keep the return, donation and desk log identifiable from the first report through handoff. Require a check against the physical book before dropping it and a separate end-of-shift check. Keep the independent work option.
- [X] T761 Test an initially lucky card by changing only the intended return. Separate author hints from new evidence. Show why no fixed choice on the old inputs always works, including the analogy with counting visitors.
- [X] T762 Design a short card for four books. Challenge the same limit with five, distinguish two missing-answer cases and construct twelve rows. Check the exact minimum, the printed examples and whole-round link with Lean and bilingual exercises.
- [X] T763 Review the main Craft examples against their sources. Carry the experimental groups, excluded cases and scale through both readings. Keep applications and inferences separate from what the sources report.

## Phase 162 — What survives a disagreement inside one source

- [X] T764 Compare a claim about the gorilla with the two events combined, agree on the actual denominator and distinguish the article’s wording from our calculation.
- [X] T765 Rebuild all sixteen cells of the original attention paper. Find two possible group breakdowns consistent with the same pooled result. Let the reader draft a headline, disclose the disagreement and say what to request next.
- [X] T766 Check the calculations independently with Lean and exact intervals, preserving uncertainty about the experiment itself. Restore chapter links to the specific section and test both closed answers.
- [X] T767 Bind key steps across the nine Philosophy chapters. Keep the tennis adaptation separate from a new example and check what the rain threshold and chunk limits imply. Keep quoted questions, times and inline labels with their correct excerpts in the local comparison.

## Phase 163 — Check who improved and what actually changed

- [X] T768 Check the main Society examples in both languages against their references. Distinguish a two-page inventory of resources and debts from the debit and credit sides of an account.
- [X] T769 Check the Life examples and the conditions around outcome bias, team leadership, sleepiness and observed performance. Let learners reverse the final team rankings while preserving the gains.
- [X] T770 Compare the published discussion with the 57 sets of scores in the public workbook, recalculate the four components and group changes, and let a reader edit the claim. Test ties, missing attempts and the separate assessment. Keep the discrepancy open.
- [X] T771 Check the comparison involving 47 couples against the method and sample. Distinguish interviews offered from interviews completed. Reverse the order of hours and shares in a constructed case. Keep all learning and release decisions separate.

## Phase 164 — Keep the unit of observation intact

- [X] T772 Recover the original comparison across trips and branches in the Nature reading. Check trial design, missing responses and chemical cues against the two papers. Distinguish agreement of separate totals from agreement within a single trip.
- [X] T773 Recount the seventh open run from the supplementary workbook. Ask for bounds on the joint count and a transfer to one desk shift. Prove feasibility at and between the endpoints and the reversal under the stated denominators. Keep the original data outside the build.
- [X] T774 Compare the melting calculation against Table 19 and the scale of standard uncertainty in Table 7 at nearby conditions. Try measuring heat at a different boundary. Separate computed margin, uncertainty and independent observation.
- [X] T775 Trace the first five Nature chapters in both languages. Retain the denominator for direct observations of predation and the local comparisons that could go either way. Check the article and the bilingual source notes at reading width.

## Phase 165 — Give the second reader a way to check the first

- [X] T776 Check the stationary pivot in the domino diagram, the equilibrium and initial motion at a ridge. Keep Euler’s historical crossings distinct from a present-day map and a publication’s title with its surrounding attribution.
- [X] T777 Let the reader choose one occasion to measure after two identical beginnings. Keep the common endpoint in the one-week comparison. Find the interval that rejects both models after two weeks. Review the monitoring and forecast sources and both readings.
- [X] T778 Compare three years of field counts with the deposited share, using the same denominator as the public analysis. Preserve six disagreements in the complete table, including three total differences. Document exactly which question each archive and calculation can answer.
- [X] T779 Stage the independent plot, a plausible submission and the calculation in that order. Check both languages and preserve lineage to earlier pages. Require the learner to design a record that can be checked against a new drawing.

## Phase 166 — When is the cut forced

- [X] T780 Trace the rules to the contest and distinguish the one-turn question. Label both halves of the cut. Rule out a new angle on the line only where the exclusion holds.
- [X] T781 Change the target, test the failed step and let readers design two puzzles. Check the angle argument and its assumptions in Lean, separately from the diagram, geometric existence and the full contest.
- [X] T782 Compare practice and examination denominators with the primary table and the supplementary design. Check review counts and the limits of claims about individual transfer. Carry the result through the relevant chapter and guide links.
- [X] T783 Check the two languages, the visible diagram, the order of answers and the paper comparisons. Keep exposed work outside efficacy judgments.

## Phase 167 — Will someone else check the same entries

- [X] T784 Distinguish a two-week intervention, abstinence, preselection and reported habit formation. Compare the terms in the article, plan draft and public code. Keep the daily records and executed version unresolved.
- [X] T785 Give the next editor a sheet that handles duplicate dates and incomplete logs. Verify which extra dates change the decision for every synthetic pattern without making claims about the trial.
- [X] T786 Correct the timing of training in both languages. Track the case from enrollment through voluntary attendance and the analysis filter. Recover the six cells in the deposited table and calculate the corrected comparison.
- [X] T787 Design two selections of the same size. Bound and then recount the overlap. Verify both answer sequences, distinguish a training example from a study of transfer and link the evidence to the earlier and current readings.

## Phase 168 — Can a reader make a guarantee and test it

- [X] T788 Separate a counterexample to an inference from a claim about real scores. Keep the earlier pair and causal comparisons available after the first attempt. Challenge the learner to construct a three-person case.
- [X] T789 Derive the threshold for any positive number of pupils under the stated assumptions. Check realizability, whole numbers and both sides of the cutoff. Keep the effect of instruction out of the proof.
- [X] T790 Find all the possible post counts under the corrected view rule. Keep the response and the handoff test separate. Verify both sets in Lean and independently enumerate the small examples.
- [X] T791 Join the six paths through a story another person can check. Keep the original record, proposed claim, revised draft and limits on what the proof sheet records. Review the language links and reading order in both editions.

## Phase 169 — Can another reader reconstruct a comparison

- [X] T792 Keep the six assignment entries self-contained. Move the reported exam percentage and hypothetical example behind the denominator question. Check direct navigation, task visibility and source links in Chinese and English.
- [X] T793 Ask the reader to make and minimize a reversal, to add a difficulty level and to try matching group sizes. Enumerate the two small cases and prove the minimum for any number of levels from two up.
- [X] T794 Use first attempts to reconstruct the limits on a change across the same people. Compare all 1,024 completions with the formal bounds. Test a guarantee and two orders of assignment separately.
- [X] T795 Check the guide evidence, including the unit of comparison in the school example and the scope of the open process kit. Preserve link destinations with their titles in sentence review. Keep the revised pages traceable to both earlier editions.

## Phase 170 — What a table can tell the reader

- [X] T796 Recount the published toss cells and compare the two exports and grouped starts. Preserve the protocol and its exceptions. Construct a minimum rearrangement and two calendars under one rule for the total.
- [X] T797 Disaggregate the original geometry sources. Rebuild the task and problem totals, bound both extremes, compare with the figure and test the limits of an invented scoring rule. Check conditional results in Lean.
- [X] T798 Locate history events separately and ignore hidden URL and tag matches. Distinguish source text, conditions and editorial applications in both languages. Retain a full-context view and test it on a phone and desktop.
- [X] T799 Recheck the book's origins and the distinction between inherited and individual changes. Separate handoffs from intermediaries and shortest paths. Recount the delivery table and try every five-person network under the stated rules.

## Phase 171 — Can the learner choose the next observation

- [X] T800 Reconcile both versions of the original domino timing task with the distinction between the whole run and individual stages. Account for the updated bilingual practice records, including the pivot and collision assumptions.
- [X] T801 Keep measurement, lightness, inheritance and detection distinct in the lookup guide. Review linked passage reasoning for the calculus FAQ, the practice guide and the nature and life examples.
- [X] T802 Connect the flock question to two synchronous paper rules. Test the complete forward run, the reverse condition on initial gaps and the separation of both answers. Distinguish the invented rule from the cited model and field observation.
- [X] T803 Require a visible character in an editorial locator even when it spans adjacent tags. Check both readings and preserve original and earlier candidate accounting. No independent assessments or distribution.

## Phase 172 — A usable object and an independent check

- [X] T804 Link personal projects to the original observation about directions. Ask what would make another sign unnecessary, then fold a single sheet, test two seats and redesign setup after a half turn. Check both SVGs and independently folded hints.
- [X] T805 Mark twelve question sets for direct entry in both languages. Test initial navigation, same-page links including after a manual close and unmarked hints, keys and follow-up records. Retain the forty practice sets.
- [X] T806 Compare the four conditions after a correct response in the original retrieval study. Connect that comparison to the four handoff slips. Hold access to files and approval information constant. Revisit the Craft source passages and preserve both editions’ reasons for keeping or changing them.
- [X] T807 Separate the seven-point scale from four attention probes and event counts. Check the 73 to 69 exclusion and the author manuscript’s conflicting denominators. Recompute both tail areas under stated assumptions. Keep the conflict open and make no correction on behalf of the authors.

## Phase 173 — When the same records allow different answers

- [X] T808 Check the P03 survey and absence assumptions against both language versions. Construct reversals and a tie, verify sharp bounds, and synchronize only the associated local explanations. Preserve the pilot, exercises and rubrics.
- [X] T809 Separate disagreement about staffing from attendance in P06. Verify both the strongest argument and the risk of distortion against Govier. Keep the speaker correction as an editorial exercise. Review the reasoning attached to the remaining Philosophy entries.
- [X] T810 Calculate the S03 target after rebates, the complete S04 work frontier for both tools and the S05 cost thresholds. Check Lean statements, discrete cases and the two hidden diagrams. Preserve both older editions and the link to each revised passage.
- [X] T811 Distinguish historical table columns and dated timeline events in the review tools. Require complete cells, adjacent qualifications on the same row and intact events. Check both directions of the S07 message, S06 records and the L01 book date. Preserve the raw unit and the independent audit state.

## Phase 174 — Change the assumption and rebuild the calculation

- [X] T812 Recompute S08 ceilings and leverage in the two languages. Vary collateral and borrowing capacity independently. Preserve the original debt and check the separate simple-interest and real-return assumptions.
- [X] T813 Reconstruct the M01 tail bound with cards and retain the expansion. Check the 101-flip threshold and contrast fixed and shrinking margins. Verify both cases in Lean, including multiplicity, the arbitrary positive tolerance and the odd-count counterexample.
- [X] T814 Let readers build two M02 towns before seeing either outside count. Check both simplified methods on both towns, including a question to separate them. Preserve the original account of the historical approximations.
- [X] T815 Separate growth per person from total net growth in M03. Distinguish a zero starting amount from a measured growth rate. Check the two 47-square snapshots, elapsed-time fractions and mean judgments against the paper. Distinguish published and invented records in M01–03 in both languages.

## Phase 175 — From paper scales to two possible triangles

- [X] T816 Check the old table methods, historical dates and definition of pH against the cited passages. Replace unavailable links with verifiable locators and state the physical qualification.
- [X] T817 Give readers two identical scales to finish, swap and test against a known mark. Explain why exchanging factors can miss a shared error.
- [X] T818 Build eight bilingual A4 practice sheets for local use and verify the lengths, labels and page boundaries. Keep the reader study separate.
- [X] T819 Restore the ambiguous triangle construction in both languages. Test the tangent and missing intersections, recalculate both rows of Biber’s Table 2, bound the number of perfect responses and show every attainable total.

## Phase 176 — Checking what a proof actually certifies

- [X] T820 Show why the same rounded gap can describe a pass or a failure. Give the reader two arguments that calculate ten and require independent evidence before using the converse.
- [X] T821 Use the two recorded bounds to compare the fraction with the table entry for Viète. Preserve the sector derivation and state what has already been cut.
- [X] T822 Separate the OpenStax references for sine and cosine from the tangent quotient. Multiply back at all four axes and repeat after a half turn.
- [X] T823 Check the two translations of the lamp claim against all sixteen assignments. Prove the two weaker certificates and make the missing observation explicit. Separate the two 1936 timeline events in both evidence views.

## Phase 177 — Which reading could change a conclusion?

- [X] T824 Program two half-second segments from a requested distance. Use the allowable midpoint speeds to rule out impossible requests.
- [X] T825 Predict which of twenty receipts could distinguish two fare rules with a tolerance of two. Check the shared boundary and all integer waiting times.
- [X] T826 Retain both directions of the difference quotient and the algebra behind the square. Fit the corner and test a reading beyond impact. Separate the equal-strip formula from the condition for unequal widths and trace the endpoint jump.
- [X] T827 Reject the old triangle using the new log, choose a further measurement and construct three compatible finishes. Verify the arithmetic and the linear-segment assumption. Map the evidence for all fourteen mathematics chapters to the two texts.

## Phase 178 — Recover, challenge and design from the same observations

- [X] T828 Check the remaining citation steps and separate the bilingual simple-interest calculation from the change of contract. Keep each pair traceable across sections and in the local review export. Reject a missing or repeated step and a misaligned topic.
- [X] T829 Restore the arithmetic behind the velocity, bounds, residual and endpoint examples. Expose the two texts together for spot checks on phones and larger screens.
- [X] T830 Offer the four tank cards and a reverse-design challenge in both languages. Preserve first attempts and leave calculation checks closed. Compare three flow graphs and test a checklist against an allowed measuring error.
- [X] T831 Provide independent printable work space, check all ten A4 pages and verify the rate, integral, counterexamples, feasible schedules and reading thresholds under their stated assumptions.

## Phase 179 — Reach an exercise before seeing the answer

- [X] T832 Link six paths, practice and project locations and check at phone and desktop sizes without relying on scripts for navigation.
- [X] T833 Give the illustration handoff eight practice routes. Test the destinations, folded solutions and return trip in both languages.
- [X] T834 Restore the one-line writing constraint, three independent readings of the time boundary and the next-day change in circumstances. Clarify the English handoff roles.
- [X] T835 Ask who joined even with the same teacher. Recover what could be lost by missing the event and change the use of the remaining coins before accepting a strategy.

## Phase 180 — Two people need the same money at different times

- [X] T836 Trace the original role of the friend’s repayment in S06, restore the linked two-person problem and keep both deadlines in view. Specify the allowed vouchers in S02.
- [X] T837 Check the unique split, the delayed unit and the unchanged joint amount in Lean. Bind the additional comparison to the original passage.
- [X] T838 Distinguish a missing question from a missing opportunity. Have readers predict both a total and a particular day’s wait before comparing weeks with the same maximum.
- [X] T839 Vary the exit and trail separately in N02. Distinguish a fair choice each time from an exact count over six trials.

## Phase 181 — Protect the step that makes the conclusion possible

- [X] T840 Restore the paper prediction and construction in M06 before presenting the arithmetic. Check the outer and inner angles.
- [X] T841 Reconstruct a zero symmetric quotient and two incompatible one-sided rates in M12. Audit the printed data in both languages and prove the counterexample under the stated model.
- [X] T842 Replace freehand cross-references to shifting block numbers with registered reading topics. Flag stale references in all three editorial ledgers.
- [X] T843 Extend ordered reasoning checks to all 59 chapter pairs with four additional examples. Remove each of 646 snippets in isolation to check that no other occurrence can stand in for it.

## Phase 182 — From a worked solution to a handoff someone can try

- [X] T844 Make every intermediate class count in M05 constructible. Count partial grid squares in M06. Derive the middle speed from a target in M14 and check an unequal split against both a counterexample and a surviving case.
- [X] T845 Create three local images. Check that dimensions alone and a count alone each leave two candidates. Provide a separate route to the recipient’s files.
- [X] T846 Use the actual files to test a suggested shortcut. Introduce two indistinguishable receipts. Have readers design a new pair, check the choice and the intended meaning separately and repeat with a fresh case.
- [X] T847 Add bilingual detachable paper slips, recipient cards, records and drawing space. Verify eight A4 pages, answer boundaries, image dimensions and mobile access in both languages.

## Phase 183 — Make competing explanations testable with finite evidence

- [X] T848 Restore an independent prediction before the group comparison. Connect the question to World Kernel and the source of the randomization assumption.
- [X] T849 Hold outcomes fixed for each person under a specified assignment rule. Enumerate the signed and absolute gaps, including ties and extremes.
- [X] T850 Construct an alternative that preserves the group mean while changing individual outcomes. Keep the inferential limit with the calculation.
- [X] T851 Verify both languages, physical instructions, reveal order and the finite implications in Lean and Python.

## Phase 184 — Distinguish a repeated calculation from independent evidence

- [X] T852 Check historical rows in both languages, separating the compilation and the content of a work and distinguishing writers who treated related questions.
- [X] T853 Require sources for every historical event, preserve split dates and detect misplaced evidence across translations. Keep simulated minute-by-minute exercises separate.
- [X] T854 Derive both 157 ratios, show how uncertainty carries through and ask whether a separate measurement could discriminate between proposed values.
- [X] T855 Restore the bound needed for the polygon limit. Verify the real-number implications, the reading budgets and both closed attempts in the two editions of the lesson.

## Phase 185 — Recover the denominator hidden from a search result

- [X] T856 Narrow the claim about how researchers handle failures. Keep the principle of reporting a failed prediction without asserting that researchers routinely publish it.
- [X] T857 Compare both published tables. Check eligibility, row and column totals, category definitions, the counterargument and the indexed comment.
- [X] T858 Provide two constructed lists and a separate source check, followed by a handoff exercise. Test the arithmetic, the two reveals and both language versions.
- [X] T859 Recount groups that draw on one edition, both or neither, and cross-page moves. Detect stale totals even if page and topic counts match.

## Phase 186 — From a sentence back to the source

- [X] T860 Return from further reading to the two one-sided averages, 5.9 and 6.1, and the argument for a rate at an instant. Keep the original question in both languages. Clarify the nature review route.
- [X] T861 Locate the roles of historical dates, observed results, proposed tests and calculations in additional bilingual passages. Keep claims about scope separate from the examples that illustrate them.
- [X] T862 Retain the 34-issue intake and identify the later post by date. Have readers make a passable route for one strip but not the other, then mark the difference between a model and what they have actually checked.
- [X] T863 Check 159 in-text links per language against the exact source and statement, including 13 specific destinations. Check 101 reading-list links separately per language. Offer direct comparison links and exercise them on narrow and wide screens. At this checkpoint the candidate suite passed 469 Python and 16 Node tests.

## Phase 187 — Choose the measurement and keep the question in view

- [X] T864 Restore both height calculations in M10, the two individual shares and pooled denominator in S03, the accuracy claim in M02 and the date on the cue in C03. Keep the sources and stages linked.
- [X] T865 Ask for an observation time and a note for a second person before the worked answer. Vary precision and duration. Prove the maximum separation, the strict precision condition and the touching example. Replay all 413 Lean declarations with the axiom reports.
- [X] T866 Keep the 30 directory links and original bookmarks on the shared home page. Restore the missing English reading instructions. Give each of the four goals a direct exercise with its solution initially hidden.
- [X] T867 Preserve 124 explicitly paired bookmarks only on matching pages, without altering M1. Exercise all four routes at 320, 390 and 1536 pixels, including the query, pretty URLs, stale fragments and answer exclusions. Candidate suite at this point passed 473 Python and 16 Node tests.

## Phase 188 — From a known result to a test someone else can use

- [X] T868 Recalculate the reported degrees of freedom, probability and partial effect size in C09.rating under explicit assumptions. Preserve the author copy and two candidate denominators. Keep the discrepancy open.
- [X] T869 Recover the programming practice in OP04.cases through C03 and C06. Preserve a paper solution, two readable Python examples, a lookup for a counting fault and a change of specification. Compare both functions with a prefix count over 1,093 sheets.
- [X] T870 Use the same counting rule for three talks, then four. Separate a possible attendance list from an observed list. Test the questions under all short code assignments. Prove the count identity, shortest test bound, reply conditions and comparison of total questions. Replay 420 named claims with their stated limits.
- [X] T871 Link the original programming passage to both destinations. Recalculate the wording search from the current edition, rank specific passages before related context, and exercise both language routes on narrow screens. Keep all exposed tasks outside unassisted studies.

## Phase 189 — Check who is in the table

- [X] T872 Compare the initial cognitive assessment with the group counts in the first reading analysis. Correct the cohort, the timing and the description of the two-month estimate in both languages.
- [X] T873 Check the second trial’s primary outcome, interval and secondary comparisons against the full report. Have the reader examine the simulated submission before reading the suggested headline.
- [X] T874 Restore the within-school basis and subgroup size of the grade-point estimate in C03. Preserve the randomized comparison, unit, subsequent reviews and limits on personal predictions.
- [X] T875 Record both corrections and their earlier wording. Check that the paired bookmark keeps the count behind the fold, that links go to the specific report pages and that the supporting claims and limitations remain traceable in both languages.

## Phase 190 — Check what the screen actually reports

- [X] T876 Follow the average-score question from both editions to a new editorial decision. Distinguish exact averages, rounded displays and integer-only grades. Keep the six project briefs separate from later exercises and preserve the D3 budgets.
- [X] T877 Show a failed test and build the closest distinguishing pair. Enumerate all 1,002,001 ordered pairs on the tenths grid. Test whether the direction can reverse with three scores. Replay the eight formal claims with their hypotheses and recompute the full 428-theorem index and axiom reports.
- [X] T878 Recover the source and application steps for the named follow-ups across the six paths. Prevent excerpts from counting the same sentence twice. In both languages, review the original context, scope, question and answer alongside each trace.
- [X] T879 Verify numbered blocks and independent expansion in the two texts. Exercise the return jump in a long page and retain the heading and language controls. Keep the tested root and candidate totals separate.

## Phase 191 — Will the product keep a promise to its user?

- [X] T880 Reassess the Craft model and the claims supported by current research on product teams. Retain attention and independent checking. Synchronize FR-038 and the authoring rules.
- [X] T881 Build a bilingual product case from an observed problem to two designs, a concrete handoff and a changed condition. Give the reader the first decision.
- [X] T882 Teach human–automation function allocation in C08. Test a helpful and a misleading proposal, one shared resource, offline recovery and the cost of checking. Preserve earlier cases and retarget both reading maps.
- [X] T883 Connect the nine Craft chapters, the model guide, graph and frontier to the working service. Check a different use context, access, cost and who can stop expansion.
- [X] T884 Reassess the six paths and 53 teaching choices against credible alternatives, current evidence and the value of the examples. Record limits and correct confirmed gaps in both languages.
- [X] T885 Distinguish the stimulus edition, exposed forms and outcomes for the three research protocols. Rehearse replacement and rollback locally. Keep missing external results open under the existing tasks.
- [X] T886 Rebuild, recheck the bilingual cases and compare the frozen and staged editions. Record the release decision and the remaining independent evidence.

## Phase 192 — Can a reader rebuild the reasoning in each domain?

- [X] T887 Trace the foundations, evidence type, applicable result, alternative, counterexample and unaided output through Math and Nature. Test the real prerequisites.
- [X] T888 Apply the same checks to Philosophy and Society. Separate deductions and rules from empirical predictions or causal effects.
- [X] T889 Apply the checks to Life and Craft. Separate norms, observed behavior and operating decisions. Test what someone else can do with the work.
- [X] T890 Rebuild matching chapter prerequisites, graph projections and learning maps in two languages. Check remedy paths and all twelve reviews.
- [X] T891 Verify the revised text, source trails, support pages and frontier examples. Rehearse the candidate at the normal book base after all content changes. Keep independent outcomes separate.

## Phase 193 — Edition boundaries and recovery

- [X] T892 Keep a self-contained [M1 copy](../../../old/m1/inventory.json), separate from the root M1 source and the edited candidate. Resolve `--target` from the location of the tool. Separate the candidate assets and theme from the frozen inputs. Detect links and input drift before building. Check both sites with the same language tests against their own assets.
- [X] T893 Test a missing bookmark with and without scripts. Check the narrow contents frame, the four book-relative destinations and the rendered home links. Preserve the frozen snapshot independently of the candidate fix.
- [X] T894 Rebuild with no cached outputs. Compare the manuscript and web identifiers, exercise all three local deliveries, record outstanding studies and keep public replacement conditional on T258.

## Phase 194 — Reach the reasoning from a search term

- [X] T895 Restore Chinese search using the existing lazy index. Prefer sections that teach a term and retain the English results when the stemmer returns related words.
- [X] T896 Check every indexed destination in the built book. Exercise typing, clearing, input methods, direct URLs, mixed queries, keyboard landing and English alternatives on a narrow and a wide screen.

## Phase 195 — Recover the site readers actually use

- [X] T897 Identify the live site and compare its public files to the corresponding revision. Preserve it under `old/published/` separately from the registered `old/m1/` copy and the editable candidate. Maintain reproducibility without network access.
- [X] T898 Follow the published table of contents and every section bookmark into the candidate. Repair moved sections at their corresponding explanation. Recheck the 108-chapter links independently.
- [X] T899 Validate archive isolation, reconstruction, publication contents and the actual public-to-candidate-to-public rollback locally. Document the revision and correct the recovery procedure. No changes to the hosted edition or the study.
- [X] T900 Keep the existing publication and download paths closed on HOLD. Check the manually recorded T258 decision, the SC-030 result, required independent reviews and the exact candidate and site identifiers before allowing an upload. Exercise the guard offline, including failures. No live operations.

## Phase 196 — Reach the right chapter after an interruption or a shared link

- [X] T901 Reproduce an interrupted search download. Keep the query and allow a localized, keyboard-accessible retry or a fresh request on reopening. Verify both languages with a delayed index.
- [X] T902 Correct the inherited math-only page descriptions. Check individual page titles, languages, task descriptions and destinations against all six paths, supporting pages and frontiers. Preserve canonical URLs, the older two sites and their links. Inspect Chinese quotation marks in the built book and index without changing the reviewed manuscript.
- [X] T903 Rebuild and check clean copies on macOS and Linux. Rehearse again with the revised web output, refresh the HOLD record and keep the registered observations separate.

## Phase 197 — Find a topic after its chapter was merged

- [X] T904 Compare the bare filenames, original titles and primary destinations for the 41 moved pages in each language. Repair misleading chapter starts and separate personal energy management from work scheduling. Keep section-specific routes.
- [X] T905 Check the rendered location or topic choices for bare saved URLs as well as all prior section IDs. Exercise the split with scripts off, offline and under the production base. Recheck both archives, the revised site identity, local rollback and HOLD.

## Phase 198 — One root book after the migration

- [X] T906 Use the existing [mdBook workflow](../../../.github/workflows/book.yml) for checks and delivery. Isolate PR and manual runs from the deployment queue. Keep the registered editing checkout in verification mode even on a push.
- [X] T907 Prepare a standalone root project with identical candidate sources, the active schemas, navigation and reader reference data. Verify that no study documents, private judgments or second manuscript are needed for the build.
- [X] T908 Recompute the promoted manuscript, project inputs and site. Exercise changed sources, replaced HTML, a missing decision, check-only events, a held push and an approved fixture. Keep the real decision on HOLD.
- [X] T909 Rehearse the promotion locally against the current public base and compare the files before and after the move. Document [the one-time switch, later updates and recovery](quickstart.md#public-mdbook). These tasks do not authorize or perform T258.

## Phase 199 — Make the merged manuscript the working book

- [X] T910 Move all 59 pairs, assets, theme, review material, scripts, schemas, book configuration and bookmark map to the repository root. Retire the separate candidate directory. Check the full set of 249 original source files and preserve the local comparison snapshot.
- [X] T911 Point original-edition evidence, archive tests, trial preparation and comparisons to `old/m1/`. Keep the first public website in `old/published/`. Preserve the study instruments, score key, manifests and public recovery instructions.
- [X] T912 Run the root mdBook build, metadata correction, validator, test suites and mobile, desktop and offline reading checks. Compare every generated reader file against the candidate before promotion.
- [X] T913 Exercise the existing Pages workflow locally on a clean public checkout. Compare the current online files with the rollback copy and check the local reading ZIP. See the [verification record](quickstart.md#root-promotion). The production switch remains tracked separately by T258.

## Phase 200 — Content review aac9743: five findings, rebalanced ledgers, release check

Review input: the local report `dist/local/content-review-aac9743.md` (59 pairs checked; six-domain recomputation and source spot checks). The structure stays at six paths; only content and assessment change.

- [X] T914 Society 1: rewrite the Ricardo cloth/wine paragraph in both languages so the sentence names what Portugal chooses and what it gives up before the reversal. Checked against Ricardo (econlib, ch. 7) and OpenStax 2.1.
- [X] T915 Craft 8: point the chapter to a new [studio handoff](../../../src/zh/learning_path.md) exercise on the path page (`#studio-handoff`, expanded to four messages under T924), extend the chapter-8 checkpoint and key with the booking-protection rule, and add the "one more for chapter 8" pointer in the path self-test. The chapter keeps its cap by linking instead of expanding.
- [X] T916 Math 13: move the counterexample check beside the problem (`Check the first two minutes` fold); the sources note stays.
- [X] T917 Math 12: ask for the billed hours at 59→60 and 60→61 minutes, whether money needs the hourly rate, and whether the smooth-curve method applies at the hour mark. Society 8 zh: "延期到再下一周、到时又领到 2 分，乙才刚好够还；只改日期、没有新收入，仍差 2 分" (registered as a revision; the block leaves `review/reused.json`).
- [X] T918 **[Reopened](#phase-206).** The old lead was removed. Review the replacement instructions in all 64 pairs. T940 and T945–T946 must distinguish necessary cues from duplicated work. Original scope follows. Replace the shared prompt in 50 zh chapters and their en pairs with a domain-specific action, and give the 14 practice cards their own actions. `scripts/check_reconstruction.py` strips the trailing action before matching graph `worked_case` criteria; `scripts/test_applications.py` covers it.
- [X] T919 Restore the 32 M1-retained paragraphs that the reading-time work had trimmed, keep every chapter at or under its SC-008 ceiling with cue-safe cuts in unprotected paragraphs, and repoint only the four `review/sources.json` trace cues that enter restored paragraphs. Regenerate `review/source-digests.json`.
- [X] T920 Rebalance the editorial ledgers: six `rewritten.tsv` revisions, 37 remapped and 111 new `early-changes.tsv` rows, `splits.tsv` row 6, the early-comparison table in `review/reading/README.md` and `review/workflow.md`.
- [X] T921 After T923–T927 and T929–T932, refresh the verification record. Run `check_reading --complete --refresh-queues`, `check_evidence`, build → URL fix → validator (0 errors, 0 warnings), harness, unittest and Node suites; write the numbers into `quickstart.md` and `AGENTS.md`. **Parallel split:** the `quickstart.md` note and the `AGENTS.md` note have disjoint write sets and can be drafted by two agents once the numbers exist.
- [X] T922 After T921, run `editions.py verify`, `rehearse` and `publication` locally. Compare the current manuscript and site identifiers with the release record. Record stale identifiers separately from missing evidence. Commit on `001-general-knowledge` after review. Before any public push, check T928. The command reads the manual T258 decision and cannot grant approval.

## Phase 201 — Review of the current working draft (2027-01-01)

T914–T920 describe edits already present in the working tree. The checks below address residual issues found after those edits. Keep the existing M1 manuscript, questions and marking rules unchanged.

- [X] T923 [P1] Repair the bilingual [P02 label exercise](../../../src/zh/philosophy/02-arguments-and-reasoning.md#L195). The prompt asks for a counterexample to a valid inference. Ask whether one can exist with both premises fixed. Explain why it cannot, then give a counterexample under the reversed rule in the retry. Check both keys and the graph criterion.
- [X] T924 **Reopened.** T939 checks authorization and starting state. [P1] Make the [studio handoff](../../../src/zh/learning_path.md#studio-handoff) independently solvable in both languages. Move the verdict on message 3 below the fold. Give the handoff enough information to compare the current and incoming request IDs and verify consent. Distinguish a claimed signature from verified authorization. Test stale, incomplete, verified current and mismatched requests. A blanket refusal and a mistaken cancellation must each fail.
- [X] T925 **[Reopened](#phase-206).** T940 requires a traceable bilingual review record. [P2] Review the 50 chapter pairs and 14 practice cards touched by T918 against their actual questions and keys. Remove the repeated request for a principle in P06, ask for delivery evidence in C08 and match N09 to timed bird-call counts. Preserve unaided first attempts. Record mismatches and verify each revised action has feedback in both languages.
- [X] T926 **[Reopened](#phase-206).** T941 reproduces loss of an added premise. [P2] Narrow the trailing-instruction removal in `scripts/check_reconstruction.py` to a recognized final instruction. Add bilingual tests in `scripts/test_applications.py` proving that an added premise or question after the cue cannot silently disappear from the graph comparison.
- [X] T927 [P2] Read the rendered zh/en versions of T914–T917 with answers closed. Reverse the cloth and wine choice, follow both C08 checkpoint links, find the 12-liter M13 check before the theorem, verify 0 and 1 extra billed hours in M12 and distinguish delayed payment from a second deposit in S08. Record outcomes and remaining discrepancies for T921.
- [X] T928 [P1] Review public visibility of the already tracked pilot and study source files and scoring notes separately from ignored PDFs. Document exposure handling for T253, T311 and T314, including eligibility checks for prior access and what can still count as unseen. Review the outgoing file list before further public distribution. Do not recruit, distribute, change the instruments or rewrite Git history in this task.

### Outstanding evidence and decision order

- T346/T350 cover independent review of the revised edition, including the 53 teaching models and competing explanations. T354/T358/T371 track individual claims, contrary evidence, source changes and bilingual preservation. Keep editorial comparisons separate from independent verdicts.
- T253 → T254 evaluates the registered 108-chapter M1 edition immediately and on day seven. Report the edition actually tested. T311 and T314 are separate studies awaiting authorization.
- T258 remains HOLD with SC-030 PENDING. Check the eight required task IDs in [the publication guard](../../../scripts/pages.py#L10) before any release decision. T921 and T922 cover local verification and integration only.

## Phase 202 — Can readers answer from the information given? (2027-01-01)

Source review of the working draft against FR-016, FR-024 and FR-037. Each language has 59 chapters, 222 marked pauses and 59 retries. These counts check structure only. The findings below refine T925. Keep T923 and T924 open for the logic counterexample and premature studio verdict.

- [X] T929 [P1] Remove unsupported assumptions from [P04](../../../src/zh/philosophy/04-cognitive-biases.md#L188) and [P05](../../../src/zh/philosophy/05-knowledge-and-expertise.md#L218) in both languages. Ask for two possible selection histories and the record that could distinguish them. For the bus table ask which independent record to seek and how to check its origin. Accept “unknown” for the actual selection method and the existence of a second record. Keep the distinction between 12/15 on paper and verified arrivals.
- [X] T930 [P2] Align the added instructions with the worked feedback in [C01](../../../src/zh/craft/01-choosing-problems.md#L156), [C02](../../../src/zh/craft/02-design-and-abstraction.md) and [C04](../../../src/zh/craft/04-writing-and-communication.md). Remove requests to identify an unspecified decision maker or ask how to find one. In C01, ask how many visitors tried to enter and compare 2/20 with 2/2. Check both languages without assuming who approves printing.
- [X] T931 [P2] Review the nine Life prompts and their English counterparts. In [L08](../../../src/zh/life/08-choices-and-responsibility.md#L197) have the reader draft a timely message, check receipt and offer an alternative. Keep a review date where a later observation could change a decision. Across the 50 pairs and 14 cards in T925, retain independent first attempts, remove redundant instructions and show how to check each requested action. Verify the new wording still matches the intended graph case under T926.
- [X] T932 **[Reopened](#phase-206).** [P2] Split the [Craft rehearsal notice](../../../src/zh/learning_path.md#L2613) and [English version](../../../src/en/learning_path.md#L2613) into an unaided handoff, optional hint and separate cost comparison. Move the suggested checks below a closed fold. Give a local key for correcting only Saturday’s room, reaching the two earlier recipients and verifying approval. With equal sending times, compare manual and assisted minutes for two notices (8 vs 16), six (24 vs 24) and eight (32 vs 28). Make the unit of work explicit. Confirm the answer is hidden on first view.

Record the bilingual before-and-after examples under T925 and rerun T921 after edits. No change to the registered study materials or publication decision.

## Phase 203 — Default reading order and a final Craft project (2027-01-01)

Specified linear route (FR-005, FR-034): 数学 Mathematics → 思想 Philosophy → 自然 Nature → 社会 Society → 人生 Life → 创造 Craft. Keep Life independent. The order is an editorial recommendation. Cross-links alone do not establish prerequisites or learner outcomes.

- [X] T933 Recorded the default route and rationale in [spec.md](spec.md) and aligned the plan, authoring contract and derived guidance on 2027-01-01. Keep the world kernel and verification loop available from the opening pages, all four entry modes and independent entry to each path.
- [X] T934 Apply T933 to both language sections in [SUMMARY.md](../../../src/SUMMARY.md), introductions, learning paths, progress lists and reader-facing maps. Move each path with its frontier. Preserve 14 math chapters and nine in each other path per language, chapter order within paths, existing URLs, anchors and graph IDs. Keep both archives and M1 unchanged.
- [X] T935 Review the five transitions in both languages. Show how evidence tests a mathematical prediction, how a natural model can be tested, where feedback analogies need new evidence in society, how institutions affect personal choices and how responsibility shapes a handoff. Keep cross-path references optional. Record one example and one limit for each transition.
- [X] T936 **[Reopened](#phase-206).** T942 separates demand, allocation and feedback. Extend the existing [Craft final project](../../../src/zh/craft/09-deliver-and-review.md) and its English counterpart with a cross-path option using the shared equipment service. Retain the return-desk project. Ask readers to estimate capacity, test a demand assumption, trace feedback, set an allocation rule, assign responsibility and hand off a prototype. Require a prediction before AI advice, a check against original records, a failure condition, revision and a later retry. Distinguish paper rehearsal from observed use.
- [X] T937 Align order-sensitive checks in [validate_book.py](../../../scripts/validate_book.py), related scripts and fixtures with T933. Test both TOCs, previous/next navigation across all five boundaries, equivalent-language switching and direct chapter entry. Preserve historical ID mappings and independent checks for omitted, duplicated or misplaced chapters.
- [X] T938 **[Reopened](#phase-206).** Recheck the repaired cases under T944. After T934–T937, compare both editions of the route against the pre-change inventory of 59 chapter pairs, 12 graphs, 12 frontiers and nine supporting pages per language. Walk the new project with hints closed. Repeat T921 on the final tree before T922 and record results, including unresolved reader evidence. Keep SC-030, T311, T314 and T258 separate.

## Phase 204 — Implementation audit of c5130ad (2027-01-01)

The parent tasks above remain open until their evidence is recorded. Use the existing six paths. Keep T253, T254, T258, T311, T314, T346, T350, T354, T358 and T371 separate from these local repairs.

- [X] T939 [P1] [US2] Repair T924 in both [Chinese](../../../src/zh/learning_path.md#studio-handoff) and [English](../../../src/en/learning_path.md#studio-handoff). State whether each trial resets to B-07 or carries state forward. Transfer the slot, never the old request ID. Supply evidence of consent independent of copying a name. Compare an unverified matching name with a confirmed cancellation. Check the ledger after every message, including one arriving after release. FR-016, FR-024.
- [X] T940 **[Reopened](#phase-206).** [P2] [US4] Close T925 with a linked review of the 50 changed chapter pairs and 14 practice cards. For each language locate the previous instruction, current action and corresponding feedback. Record any unsupported step and its repair. Use existing review rows where possible. Keep this editorial check separate from independent outcomes. FR-042, SC-034.
- [X] T941 **[Reopened](#phase-206).** [P1] [US2] Repair T926 in `scripts/check_reconstruction.py`. Check each complete permitted instruction against its case or separate the case from the instruction explicitly. In `scripts/test_applications.py` append “，假设标签已经脱落” and “, assuming the label fell off” inside P02’s final sentence. Both mutations must fail or alter the compared case. Preserve valid cues and test added sentences too. FR-043, SC-033, `data-model.md` `GraphNode.criteria`.
- [X] T942 **[Reopened](#phase-206).** [P1] [US7] Repair T936 in both Craft 09 chapters at `#equipment-service`. Give one falsifiable prediction about demand and a separate double-booking check. Close the feedback loop by showing how a measured result informs the next allocation, including when to keep the rule, and what is measured again. Replace “an unread person” with “someone who has not read the chapter”. Include a paper-only walkthrough with no invented user observations. FR-033, FR-041, SC-034.
- [X] T943 [P2] [US3] Reconcile the edition states and constrained fields in `data-model.md` §§1–2 and 8–9 with the implemented route and the frozen M1 exception. Verify implementing references for `KnowledgePath.chapters`, `Chapter.order`, `GraphNode.criteria` and `ProjectTrial.trial_type`. Check any remaining stale line links after reordering. Keep the 108-chapter pilot and 118-chapter manuscript distinct. FR-005, FR-031.
- [X] T944 **[Reopened](#phase-206).** [P2] After T939–T943 and T945–T947 repeat the affected T921 checks on a clean build and close T938 only with new evidence in [quickstart](quickstart.md). Record the exact revision, bilingual case outcomes, negative fixtures, route boundaries, inventory and current edition identifiers. Report release eligibility separately. Leave the historical T922 record intact. FR-043, SC-033.

## Phase 205 · Recurring bilingual voice review (2027-01-01)

[Audit and examples](style-audit.md) · [SC-019 review rule](spec.md#recurring-bilingual-voice-review). Use T940’s records for overlapping passages.

- [X] T945 **[Reopened](#phase-206).** [P1] [US2] Repair the bilingual proofreading and transmission cases in `src/{zh,en}/learning_path.md` (A1–A2). With answers hidden, require readers to identify missing data before seeing hypothetical totals. Test that a nonuniform distribution with the same mean is accepted. Check feedback and retry in both languages. FR-016, SC-019.
- [X] T946 **[Reopened](#phase-206).** [P2] [US4] With T941, resolve A3–A4 in the 50 chapter pairs and 14 card pairs. Record keep/change and why for each in T940. Remove duplicate requests and chapter bookkeeping. Retain independent attempts and confidence cues. Test a valid natural cue and a changed premise in each language. Close T918 only after T940 and T945–T946 pass. FR-024, FR-043, SC-033.
- [X] T947 **[Reopened](#phase-206).** [P2] [US4] Complete the contextual review beyond those prompts. Index all 59 chapter pairs, six frontier pairs, nine support pairs and the root landing page. Reuse T940 and T942 findings. Check headings, captions, examples, transitions and feedback for translation drift, generic claims and answers given away. Apply the [writing review](style-audit.md#写作方法与适用边界). Record what the reader knows and what judgment remains. For recurring cases note the changed decision or retrieval purpose. For interchangeable openings compare alternatives and explain the choice. Link repairs or reasoned exceptions and identify any unreviewed pages before closure. FR-037, SC-019.

## Phase 206

**2027-01-01 · Post-edit review.** Apply [evidence and independent judgment](spec.md#evidence-and-independent-judgment). The following are acceptance details for reopened tasks, not duplicate work items. T924/T939 and T943 stay complete. Preserve the verified cancellation sequence, edition constraints and existing reader protocols.

| Owner | Bilingual repair and evidence required before closure |
|---|---|
| T940 → T925 | Recheck the 50 chapter pairs and 14 practice cards in `voice-review.md`. Link each first attempt, concealed feedback, changed retry and negative check in each language. Nature 09 must ask for a plan and a disconfirming observation before the retry supplies counts. Check 6/10 versus 4/5 calls per minute and distinguish call rate from bird abundance. Craft 04 asks for retelling criteria before an actual trial. |
| T945 | Keep the corrected proofreading and transmission feedback. Verify hidden totals, 1/1 versus 6/12 without a causal scheduling claim, and two possible histories averaging one including 2, 0 and six ones. Change the retry so it does not repeat the worked distribution. In Craft 01 ask whether to reprint and what evidence could change that choice before giving hypothetical attempt counts. In Craft 08 ask what would establish delivery. Withhold signed receipts until feedback and give the retry its own evidence. |
| T946 → T932 | Inspect both rendered theatre handoffs at `learning_path.md:2619`. Replace the three decisions in the visible summary with a neutral invitation and remove chapter bookkeeping from the opening. In Math 07 request a labelled drawing and reasoning. Conceal the perpendicular and explain why 4 dm is only half of 8 dm. Test that restoring each cue fails review. |
| T946 → T918 | Math 10, Nature 03/08, Society 03 and Life 08 must allow uncertainty. Check both languages, retaining already valid cues. Remove repetitive instructions where the situation already elicits the action. Reject any instruction that mandates marking every answer confident. |
| T947 | Review all 75 indexed units in context. Math 13 must ask which rate applies and why in both languages. Show how a linear rise gives 4 L/min and 23 L, while delaying the rise gives 3 L/min on average and 19 L. Life 07 needs an end date and an example of a logged burden that would change the commitment. Replace compressed phrases such as “批改期”, “交样” and “Agree your trial end”. Record natural rewrites and preserve valid existing prose. |
| T942 → T936 | Craft 09 opens with resources and constraints. Let readers choose a time-bounded demand prediction and allocation rule before an optional folded paper example. Retry with changed demand. Track requests, conflicting confirmations and waits or wasted trips separately. Show when to revise and when to retain the rule, then measure again. Log one newcomer who has not read the chapter and a different newcomer the next day, or mark the trial untested. |
| T941 → T926 | In `scripts/check_reconstruction.py` separate instructions explicitly or match only known complete instructions. In `scripts/test_applications.py` include “标签脱落了，圈出最拿不准的一步。” and “The label fell off, so mark the least certain step.” alongside existing P02 cases. Each must change the criterion or fail. Preserve valid cues. Require a linked negative fixture or explicit failure check per revised exercise per language, including cards and projects. |
| T944 → T938 | After the repairs, compare the actual diff against the inventory, including changes beyond the 64 pairs. Reject missing language checks, stale links and prior false passes. Recheck rendered closed solutions and run the T921 pipeline. Record counts, exceptions, revision and results in quickstart. Close parent tasks only with matching evidence. Keep T258 on hold pending its own decision. |

## Phase 207 · 独立研究的本地准备

- [X] T948 [US7] 修复 T311 领域材料迁移链接，核对两组共用的思想第三章和内核组增读的两个小节。[材料版本核对](study-preflight.md)分别覆盖 T311 分阶段材料和 T314 两卷、数学第 11–13 章。测试清单换用、章节缺失和版本变化。
- [X] T949 [US1] 在两套汇总的场次核对中检查实际首测与计划日期。用合成记录验证晚一天首测、首日缺席、答卷丢失及分题配对。执行 `python3 -m unittest discover -s tests -p 'test_*study*.py'`。
- T311、T314 仍待各自授权、独立预试、正式版本封存、两场真实作答、盲评与结果报告。T948、T949 仅验证本地准备，不代替研究。

## Phase 208 · 交接与设备分配复核

- [X] T950 [US2] Recheck T924/T939. Separate the initial B-07 decision from the outgoing call to the recorded extension. Keep the fourth message neutral. Compare verified release with failed verification in the key in both languages.
- [X] T951 [US7] Recheck T936/T942/T947. Limit each projector to one group per slot. Require an independent demand prediction and allocation before the paper example. Distinguish booking conflicts, unused capacity and wasted trips. Retest with five simultaneous requests and conceal the allocation limit.
- [X] T952 [US4] Recheck T938/T944. Reject reversed callbacks, early release disclosures, example leaks and open panels in scripts/test_phase206.py. Check the built first view, summaries and hidden feedback on four pages in scripts/test_routes.mjs. See [local results](quickstart.md#phase-208).

## Phase 209 · 能从给定记录推出什么

- [X] T953 [US2] 复核 T939、T950。双语交班题分开回拨核验与批准，第四条分别检查待批准和已释放分支。反例删掉待批准状态或批准条件，见 scripts/test_phase206.py 和 scripts/test_routes.mjs。
- [X] T954 [US7] 复核 T942、T951。五组按申请先后排列，给出改期限制。对比两种规则，并改变 B 的限制。删去约束、替代分配或重排结果应触发双语回归检查。
- [X] T955 [US4] 将 [53 个模型的案例反查和六条来源复核](../../../review/decision-audit.md) 对应到 model-trials.md 题号及 sources.json 记录。仅计编辑推演。第 19 题英文读数是否相异有歧义，保留原题和评分，独立复核时须接受明确条件的推理并在下一版研究材料定稿前处理。
- T337 追踪 T354、T358、T371 的未决事项。六条分句的复核不能外推至全部 726 个来源记录。还需核原文、反证、双语改写及省略理由，尤其是 related-editions.md 中每种语言 11 个非同版条目。T346、T350 独立复核另记。

## Phase 211 · 审计修复与复核（2027-01-02）

- [X] T956 [US4] 按两个并行只读审阅（T354/T358 证据与反例；T371 双语保全 + 53 个模型复核）修复 P2 措辞缺陷：中文 math/01 补“假设”限定、math/01 的惠更斯来源改为传记页并重核 reader 问题、en society/07 恢复“地图不是疆域”专名、en math/12 表头补差商记号、philosophy/06 英文补第九章“后果与义务”术语对、craft/08 英文补“理由写在背面”。重跑全套验证（validator 0/0、check_reading、check_evidence、harness、unittest 160、Node 17）。模型标签 M1–M8 与 P3 项留待下一编辑轮；T258 仍 HOLD。
