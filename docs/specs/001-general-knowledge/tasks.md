---
description: "Hello World bilingual book, six-path audit and Craft migration"
---

# Tasks — Hello World bilingual book and Craft migration

**synced-to-spec: 2026-12-26**

**Input**: Design documents from `docs/specs/001-general-knowledge/`
**Prerequisites**: plan.md (required), spec.md (required), research.md (incl. Decisions 16a–16d, 17, 20), data-model.md, contracts/, quickstart.md

## Current execution order

Use Phases 33–42 below with the existing open checkpoints. Earlier phases preserve the original work and IDs, including TR-01–08 and T069B. Dependencies govern execution across phase numbers. Feature documents below are relative to `docs/specs/001-general-knowledge/`. Source paths are repository-relative. Expand `<lang>` to both zh and en.

**MVP** — T283–T284 and T219, then T252–T254 on one frozen path. Do not apply the target chapter layout or aliases until SC-030 passes. The US7 wording study cannot alter pilot material or scoring.

## Historical delivery record

**Approved scope (2026-12-20 D5/D8/D9/D10; 14-chapter scope clarified 2026-12-20)**: the first implementation delivers the **Chinese 数学 path only** — fourteen chapters (original nine + 相似三角形/勾股定理/圆 geometry chapters + 旋转与投影 chapter + 二次 chapter; 反比例函数 woven into 11, 锐角三角函数 woven into 06), `src/zh/math/graph.json`, `src/zh/math/frontier.md`, **10** SVG charts, four Chinese support pages (`introduction`, `learning_path`, `mental_models`, `values`), slice validation, tests, and GitHub Pages workflow. Phases 1–9 (T001–T110) were completed on the 9-chapter slice; Phase 10 (post-review remediation, T111–T115), Phase 11 (14-chapter coverage expansion, T116–T128), and Phase 12 (post-analysis remediation, T129–T139) are COMPLETE (14 chapters validated, 32/32 tests, build green). T069B (repository-owner SC-019 editorial sign-off) was recorded 2026-12-20. **Full-book backlog (2026-12-20)**: Phases 13–17 (T140–T196, 57 tasks) are **complete** — the full book shipped 2026-12-20 (108 chapters, 12 graphs, 12 frontiers, seven support pages per language) — covering English translations (D9), secondary support pages (D10), the other five knowledge paths (D5), and full-book cross-path/bilingual gates. All slice task entries (101 zero-padded T001–T139 tasks plus 8 legacy review tasks TR-01–TR-08; 109 entries) are complete.

**Full-book backlog (Phases 13–17, T140–T196, complete 2026-12-20)**: English translations (D9; Phase 13), secondary support pages `about-hello`/`faq`/`glossary` (D10; Phase 14), the remaining five knowledge paths (D5; Phases 15–16), and full-book cross-path/bilingual gates (SC-006/SC-007 and the six-path/bilingual portions of SC-002/SC-020/SC-022/SC-023/SC-024/SC-025; Phase 17). These were migrated from the retired `TODOS.md` on 2026-12-20 and are **not required for the Chinese math slice checkpoint (T001–T139)**; SC-023 applies to `src/zh/math/frontier.md` only for the slice.

**Tests**: This slice uses a slice-scoped validator, fixture unit tests (26 → 28 after T112 → 14-chapter fixtures after T122 → 32 after Phase 12), and `mdbook build` as automated gates; voice/cognitive-load and reader evidence require an editorial sign-off recorded with the validation run (T069B signed off by the repository owner 2026-12-20).

**Reader-facing constraint (clarification Q5)**: content is plain knowledge content — reader pages MUST NOT include a curriculum-mapping table or claim 初三 curriculum alignment. Curriculum coverage is an author-internal completeness target only (FR-015).

**Multilingual navigation (2026-12-20)**: Phases 18–19 (T197–T210) add the clarified FR-011/SC-007/US6 language menu + dynamic TOC replacement; they follow the completed full-book phases.

**Review-queue consolidated phases (2026-12-25, Phases 20–32, T211–T282; T211–T218 complete 2026-12-25; T220–T229 complete 2026-12-26 (Phase 21); T230–T234, T235–T248, T249–T251, T259–T282 complete 2026-12-26 (Phases 22, 23, 24, 25, 26, 29, 30, 31, 32); T219 commit gate + T252–T258 open)**: consolidate every open remediation queue into one dependency-ordered list — CEO review 2026-12-24 (docs sync, commit gate, T211+ regeneration, measured reading time, intro rewrite, SC-030 protocol, 118/9 migration), Eng review (R1 label fix, label checks, metaphor alignment, common-sense/04 retitle, ID-rename fold), Devex DX review (validator error contract, break-it-on-purpose example §4.5, freshness guard, docs-sync extension, crash-safety, upgrade runbook), slop-removal round (model-tag linkage, concept-edge rework), the writing-style clarify round (docs/style-guide.md per FR-037, AGENTS.md constitution chain, pyramid editorial pass + validator advisory subset, AI-proof anchors + frontier updates, five-lens persona review, per-content acceptance with the 初三 comprehension bar), and the derivation-chain clarify round (zero-skipped-step rule in FR-016; Phase 29 retrofit). D11 implement order: sync (Phase 20) → commit (T219, user gate) → validator patches (Phase 21) → content passes (Phases 22–24, with Phase 29 riding the Phase 22 wave — same chapter files, one editorial pass) → US7 kernel layer (Phase 25) → persona review + eng re-review (Phase 26) → SC-030 pilot (Phase 27) → 118/9 migration + rename (Phase 28).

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
- [ ] T219 Record the user-controlled baseline commit for the book and `plan.md`. Never auto-commit. Identify the tested revision separately if corrections follow.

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

- [ ] T252 [US1] After T219 and T284, freeze the path, revision, eight keyed questions, verification card, misconception probes, unseen transfer case and scoring sheet in `quickstart.md` §8 (SC-030).
- [ ] T253 [US1] Administer T252 to 8–12 anonymous 初三 readers. Record paired immediate and day-7 results, observed times and separate transfer in `quickstart.md` §8. Arrange external recruitment only with authorization.
- [ ] T254 [US1] Apply all four SC-030 rules to T253 in `quickstart.md` §8 and record the verdict in `spec.md`. Missing data means pending. Failure requires correction and repeat under unchanged thresholds.

**Checkpoint**: pilot verdict recorded; the migration gate is decided by data, not opinion.

## Phase 28: 118/9 Migration & ID Rename (post-pilot only)

**Purpose** — Coordinate 118 chapters with nine existing guides per language after SC-030 passes.

- [ ] T255 After T254 passes, lock old URLs, fragments, successor slugs and dispositions against `plan.md` and `research.md` Decision 34. Include all moved pages beyond the 18 known legacy pages.
- [ ] T256 Integrate Phases 35–41 into `src/SUMMARY.md`, `src/README.md` and both language trees together after the story checks. Reconcile aliases, labels and counts. Keep the previous edition available.
- [ ] T257 Verify the candidate with `scripts/validate_book.py`, `tests/test_validate_book.py` and `tests/test_language_nav.mjs`. Include stale labels, missing aliases, cyclic prerequisites, wrong-language redirects and count drift as negative cases.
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

### Review-Queue Consolidated Mapping (Phases 20–32; T211–T218, T220–T229, T230–T251, T259–T282 complete; T219 commit gate + T252–T258 open)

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

### Current state (full book + multilingual navigation complete; Phases 1–26 and 29–32 complete; T219 commit gate + Phases 27–28 open)

- Phases 1–11 (T001–T128) are **complete**: the 14-chapter Chinese math slice is built, validated (validator OK, 32/32 tests, build green), and review-cleared (CEO + Eng).
- Phase 12 (T129–T139, post-analysis remediation + follow-up sync) is **complete**: 4 fixture tests added (28→32); validator enforces ≥2 停下来想一想 blocks, insight naming, thinking-moves footer, and the reader-page curriculum constraint; spec/plan/data-model/contracts/research/quickstart/AGENTS synced.
- T069B (repository owner SC-019 editorial sign-off) was recorded 2026-12-20.
- Phases 13–17 (T140–T196, 57 tasks) are **complete** (full book shipped 2026-12-20): English math slice (Phase 13), secondary support pages (Phase 14), the remaining five paths in Chinese (Phase 15) and English (Phase 16), and full-book integration/validation gates (Phase 17).
- Phases 18–19 (T197–T210, multilingual navigation) are **complete** (2026-12-20).
- Phase 20 (T211–T218, docs sync, 2026-12-25) and Phase 21 (T220–T229, validator error contract + advisory/guard checks + §4.5 worked example, 2026-12-26) are **complete**; Phase 22 (T230–T234, pyramid editorial pass + intro/entry-modes rewrite + acceptance sweep) and Phase 29 (T259–T263, zero-skip retrofit + T262 heuristic + contract §8.3) are **complete** (2026-12-26); Phases 23–24 (T235–T240, AI-proof anchors + frontier updates + R1 label fix + common-sense/04 retitle + model-tag teach-or-untag + concept-edge rework), Phase 25 (T241–T248, world_logic + independent_capability support pages, One-Page Kernel Checklist, 7↔5 ownership map, integration + validator gates), Phase 26 (T249–T251, five-lens persona red-team review + positioning statement + engineering re-review checkpoint) and Phase 30 Convergence (T264–T269, SC-008 tiered re-baseline + path practice project blocks + canonical Content Ownership Map + gated heading check + about-hello progression + status reconciliation), Phase 31 Hamming Methodology Intake (T270–T274, representation-shift naming + prepared-mind/failure narratives + three retrieval hooks + capability validity/redundancy extensions + fundamentals-test labels) and Phase 32 Phase-26 remediation (T275–T282, stale counters + contract third H3 + attribution/evidence/tag/gloss/decision-loop/cleanup fixes) are **complete** (2026-12-26); T219 (commit gate) and Phases 27–28 (T252–T258) are **open**: D11 order — commit (T219, user gate) → SC-030 pilot (Phase 27) → 118/9 migration (Phase 28).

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
- Completed task entries (101 zero-padded T001–T139 tasks plus 8 legacy review tasks TR-01–TR-08; 109 entries) are marked `[X]` and preserved for traceability; do not renumber them. Phases 13–19 (T140–T210), the Phase 20 docs-sync tasks (T211–T218), the Phase 21 validator tasks (T220–T229), the Phase 22 content-pass tasks (T230–T234), the Phase 23–24 content/hygiene tasks (T235–T240), the Phase 25 kernel-layer tasks (T241–T248), the Phase 26 review tasks (T249–T251), the Phase 29 zero-skip tasks (T259–T263), and the Phase 30 Convergence tasks (T264–T269), the Phase 31 Hamming Methodology Intake tasks (T270–T274), and the Phase 32 Phase-26 remediation tasks (T275–T282) are also complete `[X]`; the open set is T219 (commit gate) plus T252–T258 (Phases 27–28).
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
- ✓ [philosophy](baseline-audit/philosophy.md) · 3 pass, 4 hold per language
- ✓ [nature](baseline-audit/nature.md) · 4 pass, 3 hold per language
- ✓ [society](baseline-audit/society.md) · 4 pass, 3 hold per language
- ✓ [life](baseline-audit/life.md) · 2 pass, 5 hold per language
- ✓ [common-sense](baseline-audit/common-sense.md) · 3 pass, 4 hold per language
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

- [ ] T285 [US1] Lock 53 target model comparisons and six reviews per language in `research.md` §34D. Nominate one teaching home per mechanism and document each old topic’s disposition. FR-001, FR-002, FR-003, FR-005, FR-010, FR-031, SC-001, SC-003, SC-014, SC-026. See `data-model.md` `KnowledgePath.id`, `KnowledgePath.title`, `KnowledgePath.chapters`, `KnowledgePath.difficulty_range`, `KnowledgePath.has_timeline`, `KnowledgePath.has_mid_review`, `KnowledgePath.has_path_end_review`, `KnowledgePath.graph_file`, `KnowledgePath.frontier_page`, `KnowledgePath.mastery_loop`.
- [ ] T286 [P] [US1] Revise `src/<lang>/math/` within 14 slots. Work through sampling, discrete counterexamples, optimization, signed change and initial costs. Retain numeric reconstruction, offline figures and final transfer. FR-015, FR-016, FR-017, FR-018, FR-019, SC-011, SC-012, SC-013. See `data-model.md` `Formula.delimiter`, `Formula.latex_source`, `Formula.caption`, `ChartDiagram.kind`, `ChartDiagram.source_path`, `ChartDiagram.mermaid_source`, `ChartDiagram.alt_text`, `ChartDiagram.data_source`.
- [ ] T287 [P] [US1] Rebuild `src/<lang>/philosophy/` per plan.md. In 3–4 contrast predictions, confirmation, bias and causal inference. Separate empirical and ethical premises. FR-039.
- [ ] T288 [P] [US1] Rebuild `src/<lang>/nature/`. Connect conservation, mechanics, genetics and ecology to cases. In 7 compare signal and perception and test a model limit. FR-039.
- [ ] T289 [P] [US1] Rebuild `src/<lang>/society/`. Place market failures at 3, institutions and historical change at 5, credit at 6. Vary a group rule without inferring a stable trait. FR-039.

## Phase 36 — US6 · Keep place across languages (P1)

**Goal** — Preserve bookmarks and bilingual navigation.

**Independent check** — Old authenticity and collaboration links open Life 1 and Craft 7. Switch language and return offline and under the hosted prefix.

**Parallel work** — T290 and T291 own separate files after T255. Verify against T294.

- [ ] T290 [P] [US6] Generate compatibility pages in `scripts/fix_book_urls.py` from T255 per `contracts/navigation-contract.md` §5. Cover fragments, split destinations, relative links, canonical metadata and exclusion from search and counts. FR-011, SC-031. See `data-model.md` `LegacyRoute.language`, `LegacyRoute.old_url`, `LegacyRoute.fragment`, `LegacyRoute.destination`, `LegacyRoute.secondary_links`.
- [ ] T291 [P] [US6] Adapt `assets/js/language-nav-core.js` and `assets/js/lang-switch.js` using `tests/test_language_nav.mjs`. Verify equivalent, nearest and home routes, keyboard operation and active-only contents. FR-011, SC-007. See `data-model.md` `Language.code`, `Language.label`, `Language.shortLabel`, `Language.htmlLang`, `Language.homePath`, `Language.tocPrefix`, `LanguageRoute.currentLang`, `LanguageRoute.targetLang`, `LanguageRoute.currentRelativePath`, `LanguageRoute.targetPath`, `LanguageRoute.resolution`, `LanguageRoute.query`, `LanguageMenuState.languages`, `LanguageMenuState.activeCode`, `LanguageMenuState.open`, `LanguageMenuState.items`, `TocReplacementRule.activeLang`, `TocReplacementRule.neutralEntries`, `TocReplacementRule.fullTocSnapshot`, `TocReplacementRule.routeIndex`, `TocReplacementRule.removedLanguages`, `TocReplacementRule.preservedState`.

## Phase 37 — US7 · Personal judgment and useful work (P1)

**Goal** — Distinguish revised choices from revised artifacts.

**Independent check** — Give both US7 prompts without labels. Record routes and reasons. Follow up on identical choices and verify both evidence types.

**Parallel work** — T292 and T293 own disjoint paths. T294 joins them.

- [ ] T292 [P] [US7] Rewrite `src/<lang>/life/` as four pairs covering self and motivation, emotion and experience, lifespan and relationships, choice and responsibility. Move authenticity and habits here. Require a prediction, observation and revised choice. FR-039, SC-032.
- [ ] T293 [P] [US7] Build `src/<lang>/craft/` in FR-038 order with one artifact. Cover retrieval in 3, writing in 4, prototype and stage review in 5, quality in 6, negotiation in 7, AI verification in 8 and revision plus retest in 9. Distinguish user and solo trials. FR-033, SC-031. See `data-model.md` `ProjectTrial.path`, `ProjectTrial.question`, `ProjectTrial.output`, `ProjectTrial.observation`, `ProjectTrial.revision`, `ProjectTrial.criterion`, `ProjectTrial.trial_type`, `ProjectTrial.retest`, `PracticeFeedbackPrompt.prediction_or_action`, `PracticeFeedbackPrompt.external_feedback_signal`, `PracticeFeedbackPrompt.internal_feedback_signal`, `PracticeFeedbackPrompt.revise_and_retest`.
- [ ] T294 [US7] Link projects and entry modes in `src/<lang>/independent_capability.md`, `world_logic.md`, `introduction.md` and `about-hello.md`. Preserve the kernel and offline alternatives. Record US7 results in `quickstart.md` §12. FR-026, FR-032, FR-033, FR-034, SC-021, SC-027, SC-028, SC-031. See `data-model.md` `WorldLogicLensMap.layers`, `WorldLogicLensMap.mechanisms`, `WorldLogicLensMap.kernel`, `WorldLogicLensMap.path_lenses`, `WorldLogicLensMap.history_of_ideas_threads`, `WorldLogicLensMap.reading_paths`, `WorldLogicLensMap.further_reading`, `WorldLogicLensMap.limits_and_position`, `CapabilityFramework.outcomes`, `CapabilityFramework.practice_feedback_loop`, `CapabilityFramework.verification_protocol`, `CapabilityFramework.domain_cards`, `CapabilityFramework.taste_rubric`, `CapabilityFramework.templates`, `CapabilityFramework.limits_safety`, `PathPracticeProject.path`, `PathPracticeProject.project_title`, `PathPracticeProject.goal`, `PathPracticeProject.deliverable`, `PathPracticeProject.constraints`, `PathPracticeProject.success_criteria`, `PathPracticeProject.external_feedback_sources`, `PathPracticeProject.internal_reflection`, `PathPracticeProject.timebox`, `PathPracticeProject.ai_use_rule`, `PathPracticeProject.safety_privacy`, `PathPracticeProject.anchor`.

## Phase 38 — US2 · Evaluate evidence (P2)

**Goal** — Prevent overclaiming.

**Independent check** — Trace nine FR-039 rows to sources, questions, answers and criteria in each language. Reject causal leaps.

**Parallel work** — Compare sources separately before merging T295.

- [ ] T295 [US2] Complete bilingual records in `research.md` §34D. Repair both texts and answer keys. Recheck intention versus planning efficacy and recall versus resumption. FR-004, FR-007, FR-039, SC-004, SC-005, SC-032. See `data-model.md` `EvidenceCheck.row`, `EvidenceCheck.language`, `EvidenceCheck.passage`, `EvidenceCheck.claim`, `EvidenceCheck.source`, `EvidenceCheck.population`, `EvidenceCheck.design`, `EvidenceCheck.outcome`, `EvidenceCheck.alternative`, `EvidenceCheck.limits`, `EvidenceCheck.contrary_findings`, `EvidenceCheck.question`, `EvidenceCheck.answer`, `EvidenceCheck.criterion`, `EvidenceCheck.counterpart`, `Source.citation`, `Source.supports`, `Misconception.statement`, `Misconception.why_it_feels_right`, `Misconception.correct_model`, `Misconception.why_wrong`, `Concept.name`, `Concept.explanation`, `Concept.evidentiary_status`, `Concept.related_concepts`, `Concept.id`.
- [ ] T296 [US2] Refresh `src/<lang>/<path>/frontier.md` pages. Check primary sources, contrary findings, dates and boundaries between consensus and dispute. FR-028, SC-023. See `data-model.md` `FrontierPerspective.title`, `FrontierPerspective.path`, `FrontierPerspective.lang`, `FrontierPerspective.kind`, `FrontierPerspective.as_of`, `FrontierPerspective.reviewed_at`, `FrontierPerspective.sources`, `FrontierPerspective.historical`, `FrontierPerspective.frontier_questions`, `FrontierPerspective.industry_progress`, `FrontierPerspective.expert_learning`.

## Phase 39 — US3 · Navigate across paths (P3)

**Goal** — Keep links and concepts consistent.

**Independent check** — Follow two cross-path links per chapter and compare diagrams to data. No dangling edge or prerequisite cycle.

**Parallel work** — T297 and T298 use the same approved ownership map.

- [ ] T297 [P] [US3] Rebuild `src/<lang>/<path>/graph.json` and corresponding diagrams. Verify endpoints and bilingual IDs. Update all three schemas in `contracts/` and both graph path enums for craft. FR-008, FR-014, FR-027, SC-006, SC-010, SC-022. See `data-model.md` `KnowledgeGraph.path`, `KnowledgeGraph.lang`, `KnowledgeGraph.nodes`, `KnowledgeGraph.edges`, `KnowledgeGraph.updated`, `GraphNode.id`, `GraphNode.type`, `GraphNode.label`, `GraphNode.chapter`, `GraphNode.criteria`, `GraphNode.description`, `GraphEdge.source`, `GraphEdge.target`, `GraphEdge.type`, `GraphEdge.target_path`.
- [ ] T298 [P] [US3] Reconcile `src/<lang>/mental_models.md`, `values.md`, `faq.md` and `glossary.md`. Link teaching homes, seven lenses and five invariants. Add the incentives model and update `research.md`. FR-009, FR-025, FR-030, FR-035, SC-020, SC-025, SC-029. See `data-model.md` `MentalModel.id`, `MentalModel.name`, `MentalModel.short_definition`, `MentalModel.examples`, `MentalModel.chapter_refs`, `MentalModel.inversion`, `MentalModel.checklist`, `ValuesTheme.slug`, `ValuesTheme.display_name`, `ValuesTheme.description`, `ValuesTheme.cases`, `ValuesTheme.reflection_prompts`.

## Phase 40 — US4 · Read with understanding (P4)

**Goal** — Keep the voice accessible.

**Independent check** — Readers can restate a new term, finish a faded example and state evidence limits. Check prose metrics and bilingual assumptions.

**Parallel work** — Review languages separately before comparing examples.

- [ ] T299 [US4] Review `src/zh/` and `src/en/` against `docs/style-guide.md` and authoring §§8/11. Repair skipped steps, jargon, unsupported claims and repeated filler. FR-006, FR-012, FR-016, FR-021, FR-024, FR-036, FR-037, SC-002, SC-016, SC-019. See `data-model.md` `Chapter.title`, `Chapter.path`, `Chapter.lang`, `Chapter.difficulty`, `Chapter.order`, `Chapter.misconceptions`, `Chapter.sources`, `Chapter.prerequisites`, `Chapter.estimated_read_minutes`, `Chapter.concepts`, `Chapter.assessment_points`, `Chapter.models`, `Chapter.values`, `Chapter.cross_refs`, `Chapter.self_check`, `Chapter.evidentiary_labels`, `Chapter.recall_hook`, `Chapter.template_sections`, `Chapter.knowledge_check`, `StyleGuide.content`, `StyleGuide.structure_rules`, `StyleGuide.examples`, `StyleGuide.worked_examples`, `StyleGuide.stamp`.

## Phase 41 — US5 · Check mastery (P5)

**Goal** — Make progress and remediation visible.

**Independent check** — Follow a missed check to its prerequisite, retry an unseen problem and reconcile three time estimates.

**Parallel work** — Review paths separately before T301 updates both indexes.

- [ ] T300 [US5] Revise `src/<lang>/learning_path.md` and chapter self-checks. Reconcile difficulty, reviews, retrieval prompts, criteria and remediation with prerequisites. FR-013, FR-020, FR-022, FR-023, FR-029, SC-009, SC-015, SC-017, SC-018, SC-024. See `data-model.md` `LearningLevel.level`, `AssessmentPoint.id`, `AssessmentPoint.label`, `AssessmentPoint.chapter`, `AssessmentPoint.criteria`, `AssessmentPoint.prerequisite_ids`, `MasteryLoop.assessment_points`, `MasteryLoop.mastery_criteria`, `MasteryLoop.remediation_routing`, `MasteryLoop.progress_checklist`, `KnowledgeCheck.kind`, `KnowledgeCheck.prompt`, `KnowledgeCheck.reference_points`, `KnowledgeCheck.answer_guidance`.
- [ ] T301 [US5] Run `python3 scripts/sync_reading_times.py` and verify with `--check`. Compare prose with frozen tiers. Keep observed time separate. FR-012, SC-008, SC-017. See `data-model.md` `ReadingTimeConstants.zh_chars_per_minute`, `ReadingTimeConstants.en_words_per_minute`, `ReadingTimeConstants.math_ceiling_min`, `ReadingTimeConstants.non_math_ceiling_min`.

## Phase 42 — Polish and release checks

**Goal** — Verify the integrated candidate after T256 and T257.

**Independent check** — A clean build and both suites pass. Quickstart §12 records distinct results for both editions and all legacy links.

**Parallel work** — Offline navigation and editorial review can share a fixed build.

- [ ] T302 Stop mdBook watchers. Check estimates, run `mdbook build`, `python3 scripts/fix_book_urls.py`, `python3 scripts/validate_book.py`, Python discovery and Node navigation tests. Verify SC-031 routes, fragments and offline fallback for every move. Record results in `quickstart.md` §12. Hold on unresolved failures.

## Active dependencies and delivery strategy

- Baseline MVP → T283 → T284 and T219 (both required) → T252 → T253 → T254. A failed or incomplete pilot leaves migration closed.
- Only after PASS → T255 → T285 → T286–T289 and T292–T293 → T294. T290–T291 can start from T255 and must be exercised after T294.
- T294 → T295 → T296 → T297 and T298 → T299 → T300 → T301. Merge after US6 checks and all seven story increments. Use a candidate workspace to avoid a mixed edition.
- T256 → T257 → T302 → T258. A failed release check keeps the prior edition available. Commit and publication remain user-controlled.
