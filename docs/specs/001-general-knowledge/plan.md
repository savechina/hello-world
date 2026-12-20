# Implementation Plan: 001-General-Knowledge — 14-Chapter Math Path (初三 Coverage Expansion + Validation Hardening)

**Branch**: `001-general-knowledge` | **Date**: 2026-12-20 | **Spec**: `docs/specs/001-general-knowledge/spec.md`
**Input**: Feature specification from `docs/specs/001-general-knowledge/spec.md` (FR-015 amended 2026-12-20; clarified same day → 14-chapter scope)

**Note**: This plan supersedes the earlier 12-chapter geometry plan. The original 9-chapter slice was implemented and validated (Phases 1–9, T001–T110). The clarifications of 2026-12-20 (5 Q/A, Session 2026-12-20) expanded the math path from 12 to **14 chapters**; this plan covered the full expansion, now implemented and validated (T111–T139 complete). The remaining full-book backlog migrated from the retired `TODOS.md` is tracked in `tasks.md` Phases 13–17 (T140–T196, open).

## Summary

The Chinese math vertical slice (9 chapters, discovery/reconstruction style, AI-era independent-thinking framing) was completed, validated, and review-cleared. The clarifications established the final 14-chapter math path; both remaining work streams were **implemented and validated on 2026-12-20** (32/32 tests; validator OK on 14 chapters; build green):

1. **Phase 10 — Validation hardening (T111–T115, implemented)**: converted the 5 informational Eng-Review findings into code — discovery-element checks (停下来想一想 blocks, formula anchor lines, insight naming, thinking-moves footer) in `scripts/validate_book.py`, tightened evidence-label and voice-warning matching, fixture tests (26→28), quickstart/AGENTS doc sync. Phase 12 (T129–T139) added the remaining machine checks (≥2 blocks, insight naming, thinking-moves footer, reader-page curriculum constraint) and 4 more tests (28→32).
2. **Phase 11 (revised) — 14-chapter 初三 coverage expansion**:
   - **5 new chapters**: geometry `05-similar-triangles.md` (相似), `06-pythagorean-theorem.md` (勾股 + 锐角三角函数), `07-circles.md` (圆); thematic `08-rotation-projection.md` (旋转 + 投影与视图) and `10-quadratic-families.md` (二次根式 + 一元二次方程 + 二次函数)
   - **2 weave-ins**: 锐角三角函数 into `06-pythagorean-theorem.md` as a closing "角与比" section; 反比例函数 into `11-functions-modeling.md` as a section
   - **Renumbering**: old 05→09, 06→11, 07→12, 08→13, 09→14; new chapters slot at 05/06/07 (geometry), 08 (rotation-projection), and 10 (quadratic)
   - **All cross-cutting artifacts**: SUMMARY, learning_path (no curriculum-mapping table per clarification Q5), graph.json, introduction (five-act), README, mental_models, validator (14-chapter outline + order-14 end gate), tests, 5 new SVG charts (3 geometry + 2 thematic; 10 total), quickstart, AGENTS.

Technical approach: identical authoring/validation stack as the existing slice (mdBook 0.5.4 + katex/mermaid/mathpunc preprocessors + PyYAML/jsonschema validator). No new dependencies, no runtime changes.

**Reader-facing constraint (clarification Q5)**: the book presents plain knowledge content — reader pages MUST NOT claim 初三 curriculum alignment and MUST NOT include a curriculum-mapping table. Curriculum coverage is an author-internal completeness target only.

## Full-Book Backlog (open — Phases 13–17, T140–T196)

The 2026-12-20 slice is complete and validated. The remaining full-book scope formerly tracked in `TODOS.md` (retired; migrated into `tasks.md`) is open and is **not** required for the slice checkpoint:

- **Phase 13 (T140–T146) — English math slice**: define English reconstruction markers, translate the 14 chapters, `graph.json`, `frontier.md`, and four support pages, restore bilingual SUMMARY/lang-switch, add zh/en parity + English Flesch-Kincaid checks and tests.
- **Phase 14 (T147–T150) — secondary supporting pages**: `about-hello`, `faq`, `glossary` for zh and en, navigation links, validator/tests.
- **Phase 15 (T151–T171) — five remaining Chinese paths**: lock 8–10-piece outlines (T151, `research.md` Decision 19) for `philosophy`, `society`, `self-life`, `common-sense`, `natural-world`; author chapters (standard template FR-021, stage/path-end reviews), `graph.json`, `frontier.md`, and support-page integration.
- **Phase 16 (T172–T186) — five remaining English paths**: translate each path's chapters, graph, frontier, and integrate into English support pages with zh/en parity.
- **Phase 17 (T187–T196) — full-book integration & gates**: full bilingual SUMMARY/README, mental_models/values/learning_path across six paths, cross-path links (SC-006), evidence audit, full-book validator/tests, final build/metrics/smoke, docs sync, editorial gates.

**Outlines**: T151 produces the locked five-path outlines (Decision 19 in `research.md`) and updates this plan with the per-path tables before authoring starts. No new dependencies or runtime changes are expected: the same mdBook + KaTeX/Mermaid + Python validation stack applies, extended to multi-path and bilingual checks.

## Technical Context

**Language/Version**: Python 3.11+ for validation tooling (local: 3.14.5); content in Markdown (CommonMark + mdBook extensions), YAML frontmatter, JSON knowledge graph, TOML config
**Primary Dependencies**: mdBook 0.5.4; `mdbook-katex` 0.10.0, `mdbook-mermaid` 0.17.1, `mdbook-mathpunc` 0.2.0; local `scripts/mdbook_frontmatter.py`, `scripts/mathpunc_compat.py`; PyYAML 6.0.3, jsonschema 4.x
**Storage**: Repository files only — chapters under `src/zh/math/`, `graph.json`, `frontier.md`, SVGs under `src/images/`, built HTML in `book/` (gitignored). No database.
**Testing**: `python3 -m unittest discover -s tests -v` (32 tests: 14-chapter fixtures after T122 plus Phase 12 remediation tests) + `python3 scripts/validate_book.py` (content + graph + frontier + built-HTML validation)
**Target Platform**: Static site via GitHub Pages (`site-url` `/hello-world/`); fully offline-capable (self-hosted KaTeX 0.16.4 + local Mermaid runtime, lazy-loaded on diagram pages)
**Project Type**: Static book (mdBook) with local Python validation tooling
**Performance Goals**: Build-time only — static HTML, no runtime JS except lazy Mermaid; validator completes in seconds
**Constraints**: No runtime AI service / online dependency / dynamic personalization / interactive quiz UI (spec static-only); all formulas pre-rendered; Chinese in formulas via KaTeX `\text{...}`; reader pages plain knowledge content (no curriculum framing)
**Scale/Scope**: **14** math chapters (13 content + 1 comprehensive self-check) + 4 Chinese support pages + graph.json (41 nodes / 49 edges after expansion) + frontier.md + **10** SVG charts + ~1000 lines of validation Python

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

Verify the plan aligns with project constitution principles:

- [x] **Cognitive Science Foundation**: All new chapters reuse the proven chapter template — 停下来想一想 retrieval prompts, 你刚才发现了什么 naming, progressive disclosure (scene → pattern → formula), anchor-line recall paths.
- [x] **Concise First**: Each new chapter is scoped to one theme (相似测高 / 勾股距离 / 圆的度量 / 转着看世界 / 二次关系的三个面孔); weave-ins are single sections, not bolt-on chapters.
- [x] **Plain Language**: Chapters open with everyday scenes (旋转一个杯子看全它 / 抛物线从哪里来) before any formalism; FR-024 prose rules enforced by validator.
- [x] **Factual Integrity**: New historical material (二次函数/抛物线, 旋转/投影史) MUST be verified before authoring — the 16c rules (hedge legends, distinguish text tradition from historical record, no unverified polygon counts) apply to all new chapters. Evidence labels woven into prose per FR-004.
- [x] **Knowledge Trap Resolution**: Each new chapter must address documented 初三 misconceptions (一元二次方程: 判别式/根的情况分类; 二次函数: 顶点/开口/对称轴; 旋转: 旋转中心与方向、中心对称 vs 轴对称; 三视图: 投影线与虚实线; 反比例: 象限与增减性).
- [x] **Reader Enjoyment**: Five-act narrative arc (不确定性 → 增长 → 几何直觉 → 论证与建模 → 微积分整合) preserved; 抛物线→导数 tangent callback; 圆→积分 ring accumulation callback.
- [x] **Values Advocacy**: Reconstruction methodology (derive, don't retrieve) models curiosity and critical thinking — the book's AI-era thesis.
- [x] **Reconstruction Pedagogy (VIII)**: All new chapters built on the reconstruction template; machine-enforced via validator discovery-element checks (Phase 10 T111).

## Project Structure

### Documentation (this feature)

```text
docs/specs/001-general-knowledge/
├── plan.md              # This file (regenerated 2026-12-20 for 14-chapter scope)
├── research.md          # Phase 0 output (Decisions 1–15 + Decision 16 with 16a/16b/16c/16d)
├── data-model.md        # Phase 1 output (entities generic; directory tree → 14 chapters)
├── quickstart.md        # Phase 1 output (14-chapter sync)
├── contracts/           # authoring-contract.md (§8.3 reconstruction methodology); 3 JSON schemas
└── tasks.md             # Phases 1–12 (Phases 1–11 implemented; Phase 12 = post-analysis remediation)
```

### Source Code (repository root)

```text
src/
├── SUMMARY.md                     # 14-chapter order
├── README.md
├── zh/
│   ├── introduction.md            # five-act structure + 14-chapter table
│   ├── learning_path.md           # problem-driven table + Mermaid chain (14 rows)
│   ├── mental_models.md           # model attributions
│   ├── values.md
│   └── math/
│       ├── 01-probability-intuition.md      # unchanged
│       ├── 02-statistics-judgment.md        # unchanged
│       ├── 03-exponential-growth.md         # unchanged
│       ├── 04-logarithms.md                 # unchanged
│       ├── 05-similar-triangles.md          # NEW (Phase 11)
│       ├── 06-pythagorean-theorem.md        # NEW + 锐角三角函数 "角与比" closing section
│       ├── 07-circles.md                    # NEW (Phase 11)
│       ├── 08-rotation-projection.md        # NEW (clarification Q2: 旋转 + 投影与视图)
│       ├── 09-logic-argumentation.md        # renamed from 05
│       ├── 10-quadratic-families.md         # NEW (clarification Q2: 二次根式 + 一元二次方程 + 二次函数)
│       ├── 11-functions-modeling.md         # renamed from 06 + 反比例函数 section
│       ├── 12-calculus-rates.md             # renamed from 07
│       ├── 13-calculus-accumulation.md      # renamed from 08
│       ├── 14-comprehensive-self-check.md   # renamed from 09 (path-end review, order 14)
│       ├── graph.json             # +new chapter nodes, prerequisite chain 01→…→14
│       └── frontier.md            # check callbacks for renumbered chapters
├── images/                        # 10 SVGs: 5 existing + 3 geometry + 2 thematic (rotation-projection, quadratic-parabola)
└── assets/                        # unchanged
```

**Structure Decision**: Single project (mdBook content + local Python validation tooling), matching the existing repo layout. The 14-chapter expansion inserts five new chapters (three geometry + two thematic) and renumbers the tail; no new directories or top-level structures.

## Complexity Tracking

> No Constitution Check violations — table not applicable.

## Open Research (Phase 0)

All research is consolidated in `research.md`:

- **Decision 16a** (explore agent, complete): chapter structure template — 14-key frontmatter order (`kind`/`as_of` are frontier-only), 12-heading H2 sequence, discovery-element markup formats, graph node/edge conventions.
- **Decision 16b** (explore agent, complete): validator constraints — order-5 阶段复习 gate moves to 05-similar-triangles; end-of-path gate must move from order 9 to **order 14**; hardcoded EXPECTED_CHAPTERS/EXPECTED_SUMMARY_LINKS; renumber-sensitive prose.
- **Decision 16c** (librarian agent, complete): 初三 geometry curriculum scope + verified historical accounts (Thales hedging, 商高/赵爽, 祖冲之 bounds-only) + ranked scenes + misconceptions.
- **Decision 16d** (new, 2026-12-20 clarifications): 14-chapter expansion decisions — thematic grouping (二次家族 chapter, 旋转与投影 chapter, 反比例 weave, 锐角三角函数 weave), exact chapter order, placement rationale, reader-facing plain-content constraint, renumber map, and research requirements (curriculum scope + scene + history verification) for the two new thematic chapters.

No NEEDS CLARIFICATION items remain — all 5 ambiguities were resolved in the 2026-12-20 clarification session (Session 2026-12-20 in spec.md).

## Constitution Check — post-design re-evaluation

*Re-checked after Phase 0 research and Phase 1 design updates. All gates pass:*

- [x] **Cognitive Science Foundation**: templates unchanged; misconception lists from documented 初三 research.
- [x] **Concise First**: five new chapters (three geometry + two thematic); weave-ins are single sections.
- [x] **Plain Language**: scenes precede formalism; prose metrics enforced.
- [x] **Factual Integrity**: 16c hedging rules apply to new chapters; historical claims must be verified at authoring (no unverified attributions).
- [x] **Knowledge Trap Resolution**: misconceptions documented per chapter requirement.
- [x] **Reader Enjoyment**: five-act arc with 抛物线→导数 and 圆→积分 callbacks.
- [x] **Values Advocacy**: reconstruction methodology.
- [x] **Reconstruction Pedagogy (VIII)**: all new chapters use the discovery template; validator-enforced.
