---
description: "Task list for Hello World — Chinese Math Path slice + open full-book backlog (Phases 13–17)"
---

# Tasks: Hello World — Chinese Math Slice + 14-Chapter 初三 Coverage Expansion + Open Full-Book Backlog (Phases 13–17)

**Input**: Design documents from `/Users/weirenyan/CodeRepo/funspace/hello-world/docs/specs/001-general-knowledge/`
**Prerequisites**: plan.md (required), spec.md (required), research.md (incl. Decision 16a–16d), data-model.md, contracts/, quickstart.md

**Approved scope (2026-12-20 D5/D8/D9/D10; 14-chapter scope clarified 2026-12-20)**: the first implementation delivers the **Chinese 数学 path only** — fourteen chapters (original nine + 相似三角形/勾股定理/圆 geometry chapters + 旋转与投影 chapter + 二次 chapter; 反比例函数 woven into 11, 锐角三角函数 woven into 06), `src/zh/math/graph.json`, `src/zh/math/frontier.md`, **10** SVG charts, four Chinese support pages (`introduction`, `learning_path`, `mental_models`, `values`), slice validation, tests, and GitHub Pages workflow. Phases 1–9 (T001–T110) were completed on the 9-chapter slice; Phase 10 (post-review remediation, T111–T115), Phase 11 (14-chapter coverage expansion, T116–T128), and Phase 12 (post-analysis remediation, T129–T139) are COMPLETE (14 chapters validated, 32/32 tests, build green). T069B (repository-owner SC-019 editorial sign-off) was recorded 2026-12-20. **Full-book backlog (2026-12-20)**: Phases 13–17 (T140–T196, 57 tasks) are **open** — migrated from the retired `TODOS.md` on 2026-12-20 — covering English translations (D9), secondary support pages (D10), the other five knowledge paths (D5), and full-book cross-path/bilingual gates. All slice tasks (T001–T139; 109 tasks) are complete.

**Full-book backlog (Phases 13–17, T140–T196, open)**: English translations (D9; Phase 13), secondary support pages `about-hello`/`faq`/`glossary` (D10; Phase 14), the remaining five knowledge paths (D5; Phases 15–16), and full-book cross-path/bilingual gates (SC-006/SC-007 and the six-path/bilingual portions of SC-002/SC-020/SC-022/SC-023/SC-024/SC-025; Phase 17). These were migrated from the retired `TODOS.md` on 2026-12-20 and are **not required for the Chinese math slice checkpoint (T001–T139)**; SC-023 applies to `src/zh/math/frontier.md` only for the slice.

**Tests**: This slice uses a slice-scoped validator, fixture unit tests (26 → 28 after T112 → 14-chapter fixtures after T122 → 32 after Phase 12), and `mdbook build` as automated gates; voice/cognitive-load and reader evidence require an editorial sign-off recorded with the validation run (T069B signed off by the repository owner 2026-12-20).

**Reader-facing constraint (clarification Q5)**: content is plain knowledge content — reader pages MUST NOT include a curriculum-mapping table or claim 初三 curriculum alignment. Curriculum coverage is an author-internal completeness target only (FR-015).

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel when files are disjoint.
- **[Story]**: US1–US5 follow spec.md; review tasks are from the CEO plan review (T1–T8).
- All paths are relative to the repository root.

## Shared Authoring Rules (all chapter tasks)

Every chapter must follow `docs/specs/001-general-knowledge/contracts/authoring-contract.md` and `contracts/chapter-frontmatter.schema.json`:
- Required frontmatter: `title`, `path`, `lang`, `difficulty`, `order`, `misconceptions` (≥1), `sources` (≥1), `prerequisites` links (`[]` only for chapter 01), `estimated_read_minutes` 1–5, `concepts` (≥1), `assessment_points` (≥1), `models` (≥1), `values` (≥1 canonical slug), `self_check: true` for math.
- Math chapters follow the "reinvent from intuition" template (Constitution VIII Reconstruction Pedagogy): ≥2 停下来想一想 blocks, insight naming (`你刚才发现了什么`), formula introduced as "what you just found" + anchor line (忘了…重新走一遍), recall hook, evidentiary label, traceable source, misconception explanation, and close with `## 自己重新发明` plus collapsible reference points and the thinking-moves footer. English math chapters use the English reconstruction markers defined by T140.
- Non-math chapters (Phases 15–16) follow the standard cognitive-science template (FR-021): 本章适合谁 / 你会学到什么 / 前置要求、路径位置与预计阅读时间 / 开篇引语/故事 / 历史脉络 (with timeline) / 核心概念 / 常见误区 / 实例与图表 / 仁言曰 / 实践应用 / 小结与下一步 / 静态知识检查. Chapters with quantitative/logical/formal material apply intuition-first, no-jargon style (FR-016).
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

- [X] T001 Install and verify mdBook 0.5.4, `mdbook-katex` 0.10.0, `mdbook-mermaid` 0.17.1, `mdbook-mathpunc` 0.2.0, PyYAML 6.x, and jsonschema 4.x.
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
- [X] T068 [US3] Run slice-scoped validator and build; confirm all models are covered and slice links resolve.

## Phase 6: User Story 4 (P4) — Reading Experience and Voice

- [X] T069 [P] [US4] Editorial style/cognitive-load pass on `src/zh/math/*.md`: short sentences, short paragraphs, encouraging voice, no forbidden words; remove filler.
- [X] T075 [US4] Record Chinese FR-024 mechanical readability metrics from the validator; run English Flesch-Kincaid only when English chapters exist (deferred by D9).
- [X] T069B [US4] Obtain and record the repository owner's editorial sign-off for SC-019 voice/cognitive-load review (signed off 2026-12-20).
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

- [X] T076 [US5] Verify chapter `difficulty` values match the locked outline and progression.
- [X] T077 [P] [US5] Create `src/zh/learning_path.md` with prerequisites, difficulty, estimated read time, checkpoints, Mermaid graph, mastery criteria, remediation routing, and printable checklist.
- [X] T079 [US5] Ensure Stage Review (05) and path-end review (09) include mastery criteria and prerequisite-based remediation routing.
- [X] T081 [US5] Link `learning_path.md` from `src/SUMMARY.md` and `src/zh/introduction.md`.
- [X] T082 [US5] Run validator and build; confirm mastery-loop artifacts and links resolve.

## Phase 8: Polish, Deployment, and Review Remediation

- [X] T084 [P] Offline/static verification: build `book/`, confirm formulas pre-rendered, local KaTeX/Mermaid assets, copied images, no CDN, no runtime AI; check with network disabled if possible.
- [X] T085 [P] Remove placeholder files (`src/zh/chapter_1.md`, `src/en/chapter_1.md`, obsolete dirs) and rebuild.
- [X] T086 Run full `mdbook build`, validator, and unit tests; confirm slice SC subset passes.
- [X] T087 [P] Frontier freshness audit for `src/zh/math/frontier.md` (`as_of` within 12 months or `historical: true`).
- [X] T088 [P] Update `AGENTS.md` and `docs/specs/001-general-knowledge/quickstart.md` for final commands/versions; preserve manual-additions markers in `AGENTS.md`.
- [X] T1 Align `spec.md`, `data-model.md`, `quickstart.md`, and `tasks.md` with the approved slice; record deferrals in `TODOS.md`.
- [X] T2 Verify `scripts/validate_book.py` covers every slice failure path with file-specific messages.
- [X] T3 Add `tests/test_validate_book.py` fixture tests for valid slice, malformed YAML, schema, graph cycle, raw HTML `$`, missing support page, missing chart.
- [X] T4 Fix `assets/js/lang-switch.js` so the Chinese-only slice has no dead `/en/` navigation; README/SUMMARY contain no dead English targets.
- [X] T5 Add `.github/workflows/book.yml` with pinned toolchain, validator, tests, artifact upload, and GitHub Pages deploy.
- [X] T6 Add post-publish smoke/offline checklist and rollback runbook to `quickstart.md` and the design doc.
- [X] T7 Define the minimal reader-evidence protocol (sample, task, pass rule, recording) for SC-001/SC-011 in the design doc and `quickstart.md`.
- [X] T8 Verify `mdbook-mermaid` asset layout and pinned preprocessor installs, and record the final `book.toml` configuration in `quickstart.md`.

## Phase 9: Discovery-Style Content & AI-Era Positioning (from CEO + Eng reviews 2026-12-20)

- [X] T106 [US4] Codify the reconstruction methodology (烧掉数学书 style) in `authoring-contract.md` §8.3 and `spec.md` FR-016/FR-024: 停下来想一想 blocks (2-3/chapter), 你刚才发现了什么 reflections, formulas only after discovery, anchor lines, discovery voice.
- [X] T107 [US4] Restructure all nine chapters to discovery/reconstruction style: embed 停下来想一想 prediction blocks at key turning points, reveal surprising facts, introduce formulas as "你刚才发现的东西的数学写法", and add anchor lines tying each formula to its reconstruction scene.
- [X] T108 [US4] Rewrite `src/zh/introduction.md` with the AI-era thesis ("知识随处可搜索，思考无法外包"), 发明者的工具箱 (5 thinking moves), 9 real-life problem table, 7-step invention process, and 3-layer architecture (thinking moves → mental models → values).
- [X] T109 [US4] Add "这一章你练的思考动作" reflections and 初中 knowledge connections to all nine chapters.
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

- [X] T129 [P] Validator: require ≥2 停下来想一想 blocks per chapter (error `missing discovery block … need at least 2`), require insight naming (`你刚才发现了什么`) and thinking-moves footer (`这一章你练的思考动作`) — closing the Constitution Content Standards gap. Tests: `test_single_discovery_block_fails`, `test_missing_insight_naming_fails`, `test_missing_thinking_moves_footer_fails` (28 → 31).
- [X] T130 [P] Validator: forbid curriculum/textbook/alignment references in reader pages (`课标|教材对照|课程对照|人教版|北师大版|苏科版|苏教版|沪教版|中考|初三|考纲`) per FR-015/Q5; test `test_curriculum_reference_in_reader_page_fails` (31 → 32); neutralized textbook references in `05-similar-triangles.md` (人教版 clause) and `07-circles.md` (现行教材选学 clause).
- [X] T131 [US4] Sync `spec.md`: FR-005/FR-023 8–14 budget; FR-015 reader constraint wording (no named standards/textbook editions); FR-016 key-formula anchor + ≥2 blocks enforcement; SC-002 (FR-024 prose metrics as the Chinese readability measure); SC-008 (≤5 minutes); SC-019 (path-level metrics); Content Gaps math row; 2026-12-19 clarification supersession note; Updated date.
- [X] T132 Sync `plan.md`, `data-model.md`, `contracts/authoring-contract.md`: 5 new chapters / 5 new SVGs (10 total); 41 nodes / 49 edges; 32 tests; `阶段复习` terminology; path-end review `14-comprehensive-self-check.md` (order 14); 8–14 budget; reader-constraint bullet; implemented status refresh.
- [X] T133 Sync `quickstart.md`, `research.md`, `AGENTS.md`: 14-chapter topic clusters; doc dates; supersession markers (16d over 16b, final graph counts); recorded post-remediation validation run; test counts.
- [X] T134 Add Principle VIII (Reconstruction Pedagogy) to `.specify/templates/plan-template.md` Constitution Check (constitution v1.1.0 follow-up).
- [X] T135 Run clean `mdbook build` + `fix_book_urls.py` + `validate_book.py` (14 chapters, 0 warnings) + `unittest` (32/32); verify reader-page curriculum constraint and new discovery checks.
- [X] T136 Sync `docs/designs/hello-world-ai-era-general-knowledge-book.md` to the final 14-chapter Chinese-only slice scope: add Current Scope note; update 8–14 budget, 14 chapters / 10 SVGs / four support pages, `01`–`14`, slice evaluation subset (SC-002 / SC-023 qualifiers), Next Steps, Assignment, and voice/UI counts.
- [X] T137 Sync `TODOS.md` stale references: nine → fourteen Chinese chapters; T116–T128; slice-scoped plan/tasks note.
- [X] T138 Constitution v1.1.1 (PATCH): clarify VIII anchor-line scope to key formula clusters, precisify Content Standards machine-enforced discovery elements, mark plan-template sync resolved in Sync Impact Report.
- [X] T139 Remove stray `src/.SUMMARY.md.swp`; add `*.swp`/`*.swo` to `.gitignore`; re-run clean build + `fix_book_urls.py` + validator (14 chapters, 0 warnings) + 32/32 tests.

**Checkpoint**: All Phase 12 findings and follow-up syncs closed; 32/32 tests green; validator OK with 0 warnings.

## Phase 13: English Translation of the Math Slice (D9; full-book backlog — open)

**Goal**: Mirror the validated Chinese math slice under `src/en/` — 14 chapters, `graph.json`, `frontier.md`, and four slice support pages — restore bilingual navigation, and extend the validator with zh/en parity checks and English readability metrics.

**Independent Test**: `python3 scripts/validate_book.py` passes with `src/zh/math/` and `src/en/math/` both present; English math chapters satisfy the English reconstruction checks (T140 markers); zh/en parity covers slugs, graph node/edge IDs, frontier structure, and support pages; English Flesch-Kincaid Grade Level ≤ 12 is reported (SC-002); `mdbook build` + `scripts/fix_book_urls.py` are green; unit tests include the new parity/FK fixtures.

- [ ] T140 [P] [US4] Define and document the English math reconstruction markers in `contracts/authoring-contract.md` §8.3 and `research.md` (Decision 18a): English `Stop and Think` blocks (≥2 per chapter), `What did you just discover?` insight lines, formula introduction + anchor-line pattern (`If you forget this formula, walk back through … and rebuild it`), thinking-moves footer, and `Reinvent It Yourself` self-check; Chinese markers remain for `zh` chapters, English markers are used for `en` chapters.
- [ ] T141 [P] [US4] Translate all 14 math chapters to `src/en/math/01-probability-intuition.md` … `14-comprehensive-self-check.md`, preserving slugs, `order`, `difficulty`, the prerequisite chain, `concepts`/`assessment_points`/`models`/`values` IDs, `estimated_read_minutes`, formulas, SVG charts, Mermaid timelines, collapsible reference points, the order-5 stage review, and the order-14 path-end review; frontmatter `lang: en`, `self_check: true`.
- [ ] T142 [P] [US1] Create `src/en/math/graph.json` (same node/edge IDs, types, and prerequisite/related/cross_path edges as zh; localized titles/descriptions) and `src/en/math/frontier.md` (frontier frontmatter `lang: en`; 2–3 questions, industry progress, expert learning, sources, `as_of` parity with zh).
- [ ] T143 [P] [US4] Author English slice support pages `src/en/introduction.md`, `src/en/learning_path.md`, `src/en/mental_models.md`, and `src/en/values.md`, mirroring zh content (path map, prerequisite/difficulty/read-time/checkpoint tables, Mermaid chain, mastery criteria, remediation routing, printable checklist, model/value keys) with `/en/` links.
- [ ] T144 [US4] Update `src/SUMMARY.md` with `# English · Start Reading` and `# English · Math Path` Part Title sections listing the overview/support pages, 14 chapters, and `en/math/frontier.md`; update `src/README.md` for bilingual entry; restore `assets/js/lang-switch.js` (`/zh/` ↔ `/en/` at path level) and update `theme/head.hbs` + `scripts/fix_book_urls.py` for per-section language metadata and `/en/` canonical/OG `.html` URLs.
- [ ] T145 [US4] Extend `scripts/validate_book.py` and `tests/test_validate_book.py`: validate English math chapters (English markers/self-check/template), English support pages, zh↔en parity (slugs/order/difficulty/prerequisites, graph node/edge ID sets, frontier structure, support-page sets), and English Flesch-Kincaid Grade Level ≤ 12 (SC-002); add passing + failure fixtures and record the new test count.
- [ ] T146 [US4] Sync `docs/specs/001-general-knowledge/{spec,plan,data-model,quickstart,contracts/*,research}.md`, `AGENTS.md`, and the design doc for the bilingual math slice; record the validation run and readability metrics (Chinese FR-024 + English FK).

**Checkpoint**: English math slice complete and parity-validated; bilingual navigation works; zh/en readability metrics recorded.

## Phase 14: Secondary Supporting Pages — about-hello, FAQ, Glossary (D10; full-book backlog — open)

**Goal**: Author `about-hello.md`, `faq.md`, and `glossary.md` for both `zh` and `en`, link them from navigation, and enforce the seven-supporting-page contract.

**Independent Test**: Every language has all seven supporting pages; `src/SUMMARY.md` lists them; the validator requires them, checks glossary term anchors and the FAQ feedback link, and verifies zh/en support-page parity; tests cover the new failure paths.

- [ ] T147 [P] [US2] Author `src/zh/about-hello.md` (使命「理解世界，向上而生」、愿景、来历、适合谁、如何阅读、价值主张), `src/zh/faq.md` (阅读流程、静态书无 AI 导师/无测验、证据标签、自测与复习、上线后反馈表单链接占位 per SC-005、勘误与参与方式), and `src/zh/glossary.md` (canonical evidence terms 确立的事实 / 科学理论 / 假说 / 已被推翻的伪科学 + core method terms, plain-language definitions, links to chapters) following the supporting-page contract.
- [ ] T148 [P] [US2] Author English `src/en/about-hello.md`, `src/en/faq.md`, and `src/en/glossary.md` with parity (same glossary term keys/anchors, equivalent section structure, English FK ≤ 12).
- [ ] T149 [US4] Add all seven supporting pages per language to the `src/SUMMARY.md` start-reading sections and link them from `introduction.md` and `src/README.md` (both languages); ensure `lang-switch.js` handles the new pages and update `contracts/authoring-contract.md` supporting-page listing.
- [ ] T150 [US2] Extend `scripts/validate_book.py` and tests: require all seven supporting pages per language, glossary term anchors/links, FAQ feedback link, about-hello sections, and zh/en support-page parity; add fixtures and record the new test count.

**Checkpoint**: Seven supporting pages exist in both languages, are linked from SUMMARY/introduction, and are validator-enforced.

## Phase 15: Remaining Five Knowledge Paths — Chinese Authoring & Metadata (D5; full-book backlog — open)

**Goal**: Author the five remaining paths in Chinese — `philosophy` (思想), `society` (社会), `self-life` (人生), `common-sense` (生活), `natural-world` (自然·科学) — each with 8–10 pieces (including the order-5 stage review section and a path-end comprehensive review chapter), `graph.json`, `frontier.md`, and support-page integration.

**Scope requirements**: Standard cognitive-science template (FR-021) with a historical timeline per path (SC-003); evidence labels and traceable sources (FR-004); ≥1 explained misconception per chapter (FR-007); static knowledge check with collapsible reference points (FR-020); prerequisites + estimated_read_minutes 1–5 (FR-022); cross-references to ≥2 chapters in other paths (SC-006); graph nodes for concepts/models/assessment points and valid edges (SC-022); frontier page (SC-023); mastery-loop artifacts (SC-024); models/values metadata (SC-020/SC-025); no interactive quiz/runtime AI/CDN. Blog-seed topics plus the spec Content Gaps (science method/evidence, philosophy basics/ethics/epistemology, physics basics/evolution/biology fundamentals, happiness/relationships/meaning) must be represented. All piece slugs/titles/orders come from T151.

- [ ] T151 [US1] Lock the five-path outlines in `research.md` (new Decision 19) and `plan.md`: per path an 8–10 piece table (order, file slug, title, difficulty, topics/misconceptions, timeline, model/value tags, cross-path links), including the order-5 stage-review location and the path-end comprehensive-review chapter. Seed topics — philosophy: 思维框架、实事求是、认知偏见、心件、斯多葛、多面共存思维 + scientific method/logic/evidence + philosophy basics/ethics/epistemology; society: 货币从哪里来、债务、金融周期、信息传播史、复式记账、信息素养; self-life: ABZ 理论、冰山模型、认知突围、复盘、领导力、知识类别、知识沟 + happiness/relationships/meaning; common-sense: 平衡生活、第二大脑、写作、协同办公、真实性; natural-world: 系统之美、复杂性、蚂蚁旋涡、网络科学、地图≠疆域、多米诺效应、流行病 + physics basics/evolution/biology fundamentals.
- [ ] T152 [P] [US1] Author the 8–10 Chinese `philosophy` chapters under `src/zh/philosophy/` per T151: frontmatter schema, standard template (FR-021), ≥1 explained misconception (FR-007), evidence labels + traceable sources (FR-004), static knowledge check with `<details>` (FR-020), recall/spaced-review hook, ≥1 Mermaid timeline (SC-003), stage review in the order-5 chapter (collapsible core points + comprehensive self-check), and path-end comprehensive review chapter (FR-023).
- [ ] T153 [US3] Create `src/zh/philosophy/graph.json` per `contracts/graph.schema.json` (concept/mental_model/assessment_point nodes; prerequisite/related/cross_path edges with valid targets; acyclic prerequisites; Mermaid graph data for path-level rendering); every chapter `concepts`/`assessment_points` resolves.
- [ ] T154 [P] [US3] Create `src/zh/philosophy/frontier.md` per FR-028 and `frontier-frontmatter.schema.json`: 2–3 frontier academic questions with consensus/dispute boundaries + strongest arguments, industry/practice progress per question, expert learning/judging, sources, `as_of` within 12 months (or `historical: true`).
- [ ] T155 [US5] Integrate `philosophy` into `src/zh/learning_path.md` (prerequisites, difficulty, read time, checkpoints, mastery criteria, remediation routing via graph edges, printable checklist), `src/zh/mental_models.md` (models + cross-disciplinary/inversion checklist), `src/zh/values.md` (cases + reflection prompts), and `src/zh/introduction.md` (six-path overview); verify cross-path references to/from other paths (SC-006).
- [ ] T156 [P] [US1] Author the 8–10 Chinese `society` chapters under `src/zh/society/` per T151: frontmatter schema, standard template (FR-021), ≥1 explained misconception (FR-007), evidence labels + traceable sources (FR-004), static knowledge check with `<details>` (FR-020), recall/spaced-review hook, ≥1 Mermaid timeline (SC-003), stage review in the order-5 chapter, and path-end comprehensive review chapter (FR-023).
- [ ] T157 [US3] Create `src/zh/society/graph.json` per `contracts/graph.schema.json` (nodes, valid prerequisite/related/cross_path edges, acyclic prerequisites, Mermaid graph data); every chapter `concepts`/`assessment_points` resolves.
- [ ] T158 [P] [US3] Create `src/zh/society/frontier.md` per FR-028 and the frontier schema (2–3 frontier questions, industry progress, expert learning, sources, `as_of` within 12 months or `historical: true`).
- [ ] T159 [US5] Integrate `society` into the four Chinese support pages (`learning_path.md`, `mental_models.md`, `values.md`, `introduction.md`) with mastery-loop artifacts and cross-path references (SC-006/SC-024).
- [ ] T160 [P] [US1] Author the 8–10 Chinese `self-life` chapters under `src/zh/self-life/` per T151: frontmatter schema, standard template (FR-021), ≥1 explained misconception (FR-007), evidence labels + traceable sources (FR-004), static knowledge check with `<details>` (FR-020), recall/spaced-review hook, ≥1 Mermaid timeline (SC-003), stage review in the order-5 chapter, and path-end comprehensive review chapter (FR-023).
- [ ] T161 [US3] Create `src/zh/self-life/graph.json` per `contracts/graph.schema.json` (nodes, valid prerequisite/related/cross_path edges, acyclic prerequisites, Mermaid graph data); every chapter `concepts`/`assessment_points` resolves.
- [ ] T162 [P] [US3] Create `src/zh/self-life/frontier.md` per FR-028 and the frontier schema (2–3 frontier questions, industry progress, expert learning, sources, `as_of` within 12 months or `historical: true`).
- [ ] T163 [US5] Integrate `self-life` into the four Chinese support pages (`learning_path.md`, `mental_models.md`, `values.md`, `introduction.md`) with mastery-loop artifacts and cross-path references (SC-006/SC-024).
- [ ] T164 [P] [US1] Author the 8–10 Chinese `common-sense` chapters under `src/zh/common-sense/` per T151: frontmatter schema, standard template (FR-021), ≥1 explained misconception (FR-007), evidence labels + traceable sources (FR-004), static knowledge check with `<details>` (FR-020), recall/spaced-review hook, ≥1 Mermaid timeline (SC-003), stage review in the order-5 chapter, and path-end comprehensive review chapter (FR-023).
- [ ] T165 [US3] Create `src/zh/common-sense/graph.json` per `contracts/graph.schema.json` (nodes, valid prerequisite/related/cross_path edges, acyclic prerequisites, Mermaid graph data); every chapter `concepts`/`assessment_points` resolves.
- [ ] T166 [P] [US3] Create `src/zh/common-sense/frontier.md` per FR-028 and the frontier schema (2–3 frontier questions, industry progress, expert learning, sources, `as_of` within 12 months or `historical: true`).
- [ ] T167 [US5] Integrate `common-sense` into the four Chinese support pages (`learning_path.md`, `mental_models.md`, `values.md`, `introduction.md`) with mastery-loop artifacts and cross-path references (SC-006/SC-024).
- [ ] T168 [P] [US1] Author the 8–10 Chinese `natural-world` chapters under `src/zh/natural-world/` per T151: frontmatter schema, standard template (FR-021), ≥1 explained misconception (FR-007), evidence labels + traceable sources (FR-004), static knowledge check with `<details>` (FR-020), recall/spaced-review hook, ≥1 Mermaid timeline (SC-003), stage review in the order-5 chapter, and path-end comprehensive review chapter (FR-023).
- [ ] T169 [US3] Create `src/zh/natural-world/graph.json` per `contracts/graph.schema.json` (nodes, valid prerequisite/related/cross_path edges, acyclic prerequisites, Mermaid graph data); every chapter `concepts`/`assessment_points` resolves.
- [ ] T170 [P] [US3] Create `src/zh/natural-world/frontier.md` per FR-028 and the frontier schema (2–3 frontier questions, industry progress, expert learning, sources, `as_of` within 12 months or `historical: true`).
- [ ] T171 [US5] Integrate `natural-world` into the four Chinese support pages (`learning_path.md`, `mental_models.md`, `values.md`, `introduction.md`) with mastery-loop artifacts and cross-path references (SC-006/SC-024).

**Checkpoint**: Five Chinese paths authored (8–10 pieces each), graphs/frontiers valid, and all five reflected in the Chinese support pages.

## Phase 16: Remaining Five Knowledge Paths — English Translations (D5/D9; full-book backlog — open)

**Goal**: Translate the five new paths (chapters, `graph.json`, `frontier.md`) into English and integrate each into the English support pages, preserving zh/en parity.

**Independent Test**: `src/en/{philosophy,society,self-life,common-sense,natural-world}/` mirror their Chinese sources in slugs/order/difficulty/prerequisites/graph IDs/frontier structure; English chapters pass the standard-template and FK ≤ 12 checks; English support pages cover all paths.

- [ ] T172 [P] [US4] Translate the 8–10 `philosophy` chapters to `src/en/philosophy/` (same slugs/order/difficulty/prerequisites/frontmatter IDs, English standard-template headings, evidence labels/sources, timeline, knowledge check, stage/path-end reviews); English FK ≤ 12.
- [ ] T173 [US3] Create `src/en/philosophy/graph.json` (node/edge ID parity with zh; localized labels) and `src/en/philosophy/frontier.md` (frontier schema, `lang: en`, matching questions/sources/`as_of` structure).
- [ ] T174 [US5] Integrate `philosophy` into the English support pages (`learning_path.md`, `mental_models.md`, `values.md`, `introduction.md`), the English `src/SUMMARY.md` section, and cross-path links parity.
- [ ] T175 [P] [US4] Translate the 8–10 `society` chapters to `src/en/society/` (same slugs/order/difficulty/prerequisites/frontmatter IDs, English standard-template headings, evidence labels/sources, timeline, knowledge check, stage/path-end reviews); English FK ≤ 12.
- [ ] T176 [US3] Create `src/en/society/graph.json` (node/edge ID parity with zh; localized labels) and `src/en/society/frontier.md` (frontier schema, `lang: en`, matching structure).
- [ ] T177 [US5] Integrate `society` into the English support pages, the English `src/SUMMARY.md` section, and cross-path links parity.
- [ ] T178 [P] [US4] Translate the 8–10 `self-life` chapters to `src/en/self-life/` (same slugs/order/difficulty/prerequisites/frontmatter IDs, English standard-template headings, evidence labels/sources, timeline, knowledge check, stage/path-end reviews); English FK ≤ 12.
- [ ] T179 [US3] Create `src/en/self-life/graph.json` (node/edge ID parity with zh; localized labels) and `src/en/self-life/frontier.md` (frontier schema, `lang: en`, matching structure).
- [ ] T180 [US5] Integrate `self-life` into the English support pages, the English `src/SUMMARY.md` section, and cross-path links parity.
- [ ] T181 [P] [US4] Translate the 8–10 `common-sense` chapters to `src/en/common-sense/` (same slugs/order/difficulty/prerequisites/frontmatter IDs, English standard-template headings, evidence labels/sources, timeline, knowledge check, stage/path-end reviews); English FK ≤ 12.
- [ ] T182 [US3] Create `src/en/common-sense/graph.json` (node/edge ID parity with zh; localized labels) and `src/en/common-sense/frontier.md` (frontier schema, `lang: en`, matching structure).
- [ ] T183 [US5] Integrate `common-sense` into the English support pages, the English `src/SUMMARY.md` section, and cross-path links parity.
- [ ] T184 [P] [US4] Translate the 8–10 `natural-world` chapters to `src/en/natural-world/` (same slugs/order/difficulty/prerequisites/frontmatter IDs, English standard-template headings, evidence labels/sources, timeline, knowledge check, stage/path-end reviews); English FK ≤ 12.
- [ ] T185 [US3] Create `src/en/natural-world/graph.json` (node/edge ID parity with zh; localized labels) and `src/en/natural-world/frontier.md` (frontier schema, `lang: en`, matching structure).
- [ ] T186 [US5] Integrate `natural-world` into the English support pages, the English `src/SUMMARY.md` section, and cross-path links parity.

**Checkpoint**: All six paths exist in both languages with graph/frontier/support-page parity.

## Phase 17: Full-Book Integration, Cross-Path Gates & Final Validation (full-book backlog — open)

**Goal**: Integrate all six paths in both languages, close the full-book success criteria (SC-001–SC-025), extend the validator/tests to full-book scope, and sync all docs.

**Independent Test**: Clean `mdbook build` → `fix_book_urls.py` → `validate_book.py` (six paths × two languages, 0 warnings) → unit tests all green; full-book gates recorded.

- [ ] T187 [US4] Finalize `src/SUMMARY.md` (bilingual Part Titles and ordered sections for all six paths — start-reading/support pages, path chapters, and frontier pages for zh and en; every chapter/frontier/support page listed exactly once) and `src/README.md` (bilingual overview linking both languages and all six paths).
- [ ] T188 [US3] Update `src/zh/mental_models.md` and `src/en/mental_models.md` to cover all six paths' mental models, cross-disciplinary connections, and inversion/checklists (FR-025/SC-020); audit `models` frontmatter across every chapter in both languages (≥1 each, listed in the overview and resolving to path graph nodes).
- [ ] T189 [US4] Update `src/zh/values.md` and `src/en/values.md` for all six paths (cases + reflection prompts) and update `introduction.md`/`learning_path.md` in both languages for the full book (six-path map, prerequisite/difficulty/read-time/checkpoint tables, level grouping per SC-009, mastery criteria, remediation routing, printable checklists); audit `values` frontmatter in all chapters (FR-030/SC-025).
- [ ] T190 [US3] Ensure every chapter cross-references ≥2 chapters in different paths (explicit links + `cross_refs`/`related`/`cross_path` graph edges where applicable; FR-008/SC-006) and verify cross-path edges resolve to real targets in both languages.
- [ ] T191 [US2] Full-book evidence/factual audit: every chapter has evidence labels near claims, traceable sources, ≥1 explained misconception, contested topics presented with evidentiary weight (not false equivalence), and pseudoscience handled per FR-004/SC-005 and the edge cases; fix gaps across both languages.
- [ ] T192 [P] Extend `scripts/validate_book.py` to full-book scope: all six paths × both languages; expected path sets and piece counts (non-math 8–10, math 14); non-math standard-template structure checks; math reconstruction checks limited to math; all seven support pages per language; bilingual parity (slugs/order/difficulty/prerequisites/graph IDs+edges/frontier structure/support-page sets); SC-006 cross-path checks; mental_models/values coverage; mastery-loop artifacts; English FK + Chinese FR-024 per path; frontier freshness; full post-build HTML invariants (both languages, no raw delimiters, no CDN, local assets, lazy Mermaid, 404 base, canonical `.html`).
- [ ] T193 [P] Update `tests/test_validate_book.py`: valid six-path bilingual fixture + failure fixtures for each new validator check (path counts, non-math template, bilingual parity, cross-path links, support pages, English FK, readability); all tests green; record final test count.
- [ ] T194 Run clean `mdbook build` → `python3 scripts/fix_book_urls.py` → `python3 scripts/validate_book.py` (all six paths, zh + en, 0 warnings) → `python3 -m unittest discover -s tests -v`; record readability metrics (Chinese FR-024 per path, English FK per chapter/path) and smoke-check all built pages in both languages (navigation, search, right-side TOC, lazy Mermaid, charts, 404, offline assets).
- [ ] T195 Sync docs to full-book shipped state: `spec.md` (remove slice/deferral qualifiers, update Approved scope/status and Updated date), `plan.md`, `data-model.md`, `contracts/*`, `research.md` (decisions/outlines), `quickstart.md`, `AGENTS.md`, and `docs/designs/hello-world-ai-era-general-knowledge-book.md`; record final counts (paths/chapters/graphs/frontiers/tests) and full-gate results.
- [ ] T196 Final full-book editorial gate review: record SC-014 (standalone paths, values modeled, recall hooks), SC-016 (chapter template coverage), SC-019 (bilingual voice/cognitive load), SC-024 (mastery routing), SC-025 (values case/reflection coverage), and SC-001/SC-011 full-book self-check evidence-protocol notes; mark all Phase 13–17 tasks complete after verification.

**Checkpoint**: All six paths ship in Chinese and English; all T140–T196 tasks checked; full-book gates recorded.

## Dependencies & Execution Order

- Setup blocks Foundational; Foundational blocks content validation.
- Charts (T010–T014, T123) and support pages can be authored in parallel with chapters; chapters must exist before graph/frontier and final validation.
- US2–US5 pass over US1 content in order, but can be run immediately after content lands.
- Deployment workflow (T5) can be authored in parallel; final validation (T056/T086) runs after all content and assets exist.
- Phase 9 (T106–T110) is complete; Phase 10 (T111–T115) can run in parallel with Phase 11.
- Phase 11 (14-chapter expansion): T116–T118, T126, T127 (new chapters) and T123 (SVGs) are parallel. T119 (renumber) must complete before T120 (SUMMARY/learning_path), T121 (graph), T128 (反比例 weave into the renamed 11-functions-modeling). T122 (validator) runs last after all files exist. T124–T125 are documentation updates after everything lands.
- Phase 12 (post-analysis remediation): T129–T130 (validator/tests) and T131–T134 (spec/plan/contract/quickstart/template sync) are independent; T135–T139 (full validation, design/constitution sync, cleanup) run last.
- Full-book backlog (Phases 13–17, T140–T196, open): Phase 13 (English math) and Phase 14 (secondary support pages) follow the Chinese math slice; Phase 15 depends on T151 (locked five-path outlines), and Phase 16 starts per path once its Chinese path exists (T172 after T152, T175 after T156, T178 after T160, T181 after T164, T184 after T168). Phase 17 depends on Phases 13–16; T192–T196 run after all content, graphs, and frontiers exist. The retired `TODOS.md` content now lives in these phases.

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

### Full-Book Backlog Mapping (Phases 13–17, open)

| Task | US | Phase served |
|---|---|---|
| T140–T146 | US4/US1/US3 | English math slice translation, bilingual parity, readability metrics |
| T147–T150 | US2 | Secondary supporting pages (about-hello, FAQ, glossary) |
| T151–T171 | US1/US3/US5 | Five Chinese paths: outlines, chapters, graphs, frontiers, support-page integration |
| T172–T186 | US4/US3/US5 | Five English paths: translation, graph/frontier parity, English support pages |
| T187–T191 | US4/US3/US2 | Full-book SUMMARY/README, mental_models/values/learning_path, cross-path links, evidence audit |
| T192–T196 | — | Full-book validator/tests, final validation, docs sync, editorial gates |

---

## Implementation Strategy

### Current state (slice complete; full-book backlog open)

- Phases 1–11 (T001–T128) are **complete**: the 14-chapter Chinese math slice is built, validated (validator OK, 32/32 tests, build green), and review-cleared (CEO + Eng).
- Phase 12 (T129–T139, post-analysis remediation + follow-up sync) is **complete**: 4 fixture tests added (28→32); validator enforces ≥2 停下来想一想 blocks, insight naming, thinking-moves footer, and the reader-page curriculum constraint; spec/plan/data-model/contracts/research/quickstart/AGENTS synced.
- T069B (repository owner SC-019 editorial sign-off) was recorded 2026-12-20.
- Phases 13–17 (T140–T196, 57 tasks) are **open**: the full-book backlog migrated from the retired `TODOS.md` on 2026-12-20 — English math slice (Phase 13), secondary support pages (Phase 14), remaining five paths in Chinese (Phase 15) and English (Phase 16), and full-book integration/validation gates (Phase 17). They are not required for the Chinese math slice checkpoint.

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

### Full-Book Delivery Order (open, Phases 13–17)

1. **Phase 13 — English math slice** (T140–T146): define English markers → translate chapters/graph/frontier/support pages → SUMMARY/lang-switch → validator/tests → docs/metrics.
2. **Phase 14 — secondary support pages** (T147–T150): about-hello/FAQ/glossary zh + en → navigation → validator/tests.
3. **Phase 15 — five Chinese paths** (T151–T171): lock outlines (T151) → author each path + graph + frontier + support-page integration (per-path 4-task groups).
4. **Phase 16 — five English paths** (T172–T186): translate each path once its Chinese counterpart exists → English support-page integration.
5. **Phase 17 — full-book integration** (T187–T196): SUMMARY/README, mental_models/values/learning_path, cross-path links, evidence audit → full-book validator/tests → final build/metrics/smoke → docs sync → editorial gates.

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

---

## Notes

- `[P]` = different files, no dependencies on incomplete tasks.
- Phase 12 (T129–T139) was added after `/speckit.analyze` on 2026-12-20; Phase 12 tasks are complete. Phases 13–17 (T140–T196) are the migrated full-book backlog (open). The old `TODOS.md` was retired on 2026-12-20; earlier completed-task notes mentioning it (T1, T137) record the file's history before retirement.
- `[US*]` labels map tasks to spec.md user stories (US1–US5); Phase 10 and cross-cutting infra tasks are unlabeled (Polish).
- Completed tasks (T001–T139; 109 tasks) are marked `[X]` and preserved for traceability; do not renumber them. Pending full-book tasks (T140–T196; 57 tasks) are marked `[ ]`.
- Every new math chapter must follow `authoring-contract.md` (§8.3 reconstruction methodology) and the validator's discovery-element checks; every non-math chapter must follow the standard cognitive-science template (FR-021) with FR-016 intuition-first style for quantitative/logical/formal material.
- All factual/historical claims in new chapters must follow research.md Decision 16c/16d (hedge legends, cite verified primary sources); the five-path outlines in Decision 19 must cite verified sources per path.
- Reader-facing pages present plain knowledge content — no curriculum-mapping table, no 初三 curriculum-alignment claims (clarification Q5, FR-015).
