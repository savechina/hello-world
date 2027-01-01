# Implementation Plan — Bilingual six-path book and Craft migration

**Branch**: `001-general-knowledge` | **Date**: 2026-12-30 | **Spec**: `docs/specs/001-general-knowledge/spec.md`
**Input**: [Feature specification](spec.md), including the 2026-12-26 Life and Craft clarification.
**synced-to-spec: 2027-01-01** (FR-001–043, SC-001–034)

**Status (2027-01-01)**. Maintain the 118-chapter candidate locally under FR-001–043 and SC-001–034. Keep the [54-pair baseline review](independent-review.md) and the corrected M1 revision in quickstart §8 separate from the [59-pair candidate](../../../REVIEW.md). The six reviews test transfer. The other 53 pairs compare models. The linear route is implemented. [Phase 206](tasks.md#phase-206) reopened 13 editorial and verification tasks after the Phase 204/205 repairs; local repairs T918, T925, T926, T932, T936, T938, T940–T942 and T944–T947 are complete and verified in [Phase 206 verification](quickstart.md#phase-206--post-edit-verification-2027-01-01), with the [bilingual voice review](voice-review.md) recording the linked 64 exercise rows and 75 contextual units. Earlier [Phase 204 verification](quickstart.md#phase-204--implementation-audit-and-verification-2027-01-01) results are historical. T253–T254, T311, T314, T346, T350, T354, T358 and T371 require separate evidence or independent review; T258 is on hold.

**Route implementation · 2027-01-01.** Apply Math → Philosophy → Nature → Society → Life → Craft to both languages under T934–T938. Keep independent entry and stable links. Check first attempts against feedback under T923–T932 before the final route rehearsal.

**Domain review.** Treat chapter numbering as reading order. Use the actual earlier operation needed by a chapter in the graph, chapter and table. Check routes in both languages, including remedies and alternatives. Keep fixed teaching counts and legacy links. Review the sources and problem choices separately from the graph.

**From user need to a working product.** Rehearse the same request on paper as a user, operator and owner. Compare rival rules on the same requests and make the allocation of work visible. Check what survives a move to a second location. Follow FR-038, keep the old path addresses and compare both languages. Use SC-030 for the original pilot and separate observations for revised editions. A local rehearsal of a build switch cannot grant permission to publish.

**One manuscript and two recovery sources.** Use [src/](../../../src/) for every change to the book. The former candidate tools and review material are in the workspace root. Rebuild the [two archives](../../../old/README.md) independently. The existing mdBook workflow delivers only the validated public output.

**Review after a move.** Trace both the setup and the new application from the same original passage. For [the programming example](../../../review/craft-review.md#repeat-rows), rehearse the rules with paper first. Then check the printed programs against an independent count, follow the changed question into another context and ask which facts the formal model assumes. The private comparison page can retrieve these passages even when no long sentence survives.

**Practice and verification.** Build the 59 existing applications twice, once in their chapter and once without a method hint under `build/`. Use [the same number](quickstart.md#local-review-of-the-merged-draft--2026-12-28) for the first attempt, changed case and two separate key disclosures in both languages. Reproduce the question from rendered content, isolate item 3 in Math 12 and withhold earlier examples. Keep these files private and outside the book. Check that a stand-alone case still supplies its data, units, decision rule and constraints. Use HTML with MathML for the candidate's formulas. Check for lost bookmarks and repeated formula text in page headings.

**Note**: At the 2026-12-20 full-book baseline the book was implemented and validated with: 108 chapters (math 14 + five non-math paths 8 per language), 12 graphs, 12 frontiers, seven supporting pages per language, 44 Python tests plus 12 Node navigation tests (Phase 30 later recorded nine support pages per language, 81 Python + 12 Node tests and 0 warnings); and a clean `mdbook build` → `fix_book_urls.py` → `validate_book.py` run. Phases 1–17 (T001–T196 + legacy `TR-01`–`TR-08`) are complete. This plan retains the full-book quality gates and Decision 19 outlines as the local baseline record. A **multilingual navigation enhancement** (FR-011/SC-007/US6) was clarified, planned, and implemented on 2026-12-20 (T197–T210); see the section below and `contracts/navigation-contract.md`. On 2026-12-22 a **non-math content reorganization** was planned (FR-031/SC-026): all five non-math paths become 9 chapters per language (8 content modules + 1 path-end review; 118 chapters total), with a value claim and best-fit model evaluation for every module; see the section below and `research.md` Decision 22. This describes the December 22 plan. The later local candidate implements the reorganization. The root edition retains its original structure. A **world-logic, history-of-ideas, and AI-era independent-capability layer** was also planned on 2026-12-22 (FR-032/FR-033/SC-027): two new per-language support pages (`world_logic.md`, `independent_capability.md`; target support pages 9), path-end practice projects, and practice-feedback prompts, with path names/IDs explicitly deferred (no rename) and no new path/chapters/frontmatter/runtime AI; see the section below and `research.md` Decision 23. Decision 24 adds a **minimal generative kernel** (five invariants + one growth/verification loop) and a FR-005 pairs mapping the existing six path IDs inside `world_logic.md` (H3 under `如何使用这张地图`), with no new page/path/rename.


## Main workspace · 2026-12-30

The 59-pair edition has moved to the main `src/` tree. Use `old/m1/` for the registered 54 pairs and `old/published/` for the earlier public site. Preserve the M1 instruments and scores. The workspace move changes no learner outcome or release decision. Earlier references to a separate candidate describe the migration workspace before 2026-12-30.


## Summary

T326–328 add optional session reconciliation to the independent studies and isolate historical test fixtures. The [T311](t311/README.md) and [T314](pilot/reconstruction/README.md) score-only commands remain available. Session checks do not certify reader evidence. The live M1 preflight still requires the registered pilot edition. No migration prerequisite changes.

T321 provides an [offline M1 cross-check](pilot/checks.md) for T253–T254. SC-030 governs baseline replacement.

T315–T320 cover [evidence, rendered exercises and formal checks](evidence-review.md) and [kernel stress cases](kernel-stress.md). Keep reader studies separate.

T313 adds [independent calculus diagnostics](pilot/reconstruction/README.md) and separates transfer from revision in T311. Keep both studies outside M1. Report paired outcomes per skill and missing observations without a combined score.

The M1 archive in `old/m1/` is a **full bilingual six-path static book**: 108 chapters (math 14 chapters per language; philosophy, society, life, common-sense, and nature 8 chapters per language), 12 per-path `graph.json` files, 12 `frontier.md` pages, **nine supporting pages per language** (seven baseline + `world_logic` + `independent_capability`), 10 static SVG charts, and a full-book validator with 137 Python tests (including 3 language-navigation built-HTML fixtures, the Phase 21 error-contract/advisory-layer fixtures, Phase 25 kernel-page fixtures, and Phase 30 reading-time-tier/path-project fixtures) plus 16 Node navigation tests. The Chinese math slice was the first vertical slice; Phases 13–17 completed the English mirror, secondary support pages, the five remaining paths, cross-path links, full-book gates, and final validation on 2026-12-20.

The planned non-math reorganization targets **118 chapters** (59 per language: math 14 + 5 non-math paths × 9), retaining 7 canonical values and introducing FR-031/SC-026 for module value and best-fit model quality. It adds one content module per non-math path, replaces/merges weak or overlapping modules, and expands model vocabulary through each path's graph and `mental_models.md` without new frontmatter fields.

### Current implementation sequence (2026-12-26)

The two shared guides and path projects already ship. Follow [Decision 34](research.md) for target ownership and scoring wherever older decisions differ. The following sequence governs the historical phase records below.

Use the [pre-migration review](pre-migration-review.md) when comparing what would be lost by deleting a lesson. Keep its M1 checks scoped to that edition. The offline Z3 command is an editorial tool. Review changed claims in pairs, including the signs, units and examples in both languages. For target Math 12, distinguish reading a tangent from reconstructing a derivative. For the water example in baseline Nature 01 distinguish a supplied flow rate from a guess based on appearance. For Craft 09 require observable use of the revised work.

1. **Freeze and audit.** Preserve the user-controlled T219 baseline. Record 48 content chapters and six reviews per language against its own revision. Check claims, sources, worked answers and graph criteria before selecting pilot items. Correct or exclude unresolved items before locking the set. Record the exact version tested.
2. **Pilot.** Run SC-030 as written in quickstart §8. Keep 实践 / Practice and `common-sense` throughout. Missing data leaves the gate pending. A failed rule requires remediation and a documented repeat before baseline replacement. Test the US7 wording separately without altering pilot material or thresholds.
3. **Prepare isolated bilingual changes now.** Reconcile 53 content rows and six reviews per language with SC-026. For Math 1–2 test denominators and sampling, 9 discrete counterexamples, 10 optimization under constraints, 12–13 rates, signed change and initial values. For Philosophy 3–4 compare evidence and bias, Nature 7 contrast signal and perception, Society 5 vary roles and rules. Introduce exchange, institutions and historical change before credit. For Society, move market failures to 3 and credit to 6. Rebind Decision 22 examples and links by topic. Preserve Society 5 stage review. Life and Craft follow Decision 34 and the table below.
4. **Migrate together.** Replace the path in the contents, both source trees, chapter and frontier metadata, graphs, all three schemas (both graph path enums), validator lists, path patterns, label diagnostics and fixtures. Update the nine guides, home pages, links, model vocabulary and diagrams. Generate compatibility pages per navigation contract §5. Keep the current schema enums until this step.
5. **Release check.** Run quickstart §§5, 9, 10 and 12 on the same candidate. Check SC-031/032 manually alongside automated tests. If navigation, bilingual equivalence or evidence fails, withhold the candidate and keep the tested baseline available. Never publish a mixed edition.

**Pre-design constitution check — PASS.** Existing templates support prediction and retrieval (I), compact chapters and plain explanations (II–III), traceable claims and misconception repair (IV–V), engaging examples and responsible choices (VI–VII), and reconstruction before notation (VIII). No exception or new runtime dependency is required.

Technical approach is unchanged: mdBook 0.5.4 + `mdbook-katex` 0.10.0 + `mdbook-mermaid` 0.17.1 + `mdbook-mathpunc` 0.2.0 + local Python validation (PyYAML + jsonschema). No runtime AI, online dependency, dynamic personalization, or interactive quiz UI is introduced.

## Multilingual Navigation Enhancement (2026-12-20)

**Spec basis**: FR-011, SC-007, User Story 6, Edge Cases (missing target-language page), and the 2026-12-20 clarifications. The book must provide a rust-lang.org/zh-CN/ and wiki-style language menu, show only the active language's sidebar TOC, switch to the equivalent page in the target language, and fall back to the nearest translated page in the same path or the target language home when an equivalent page is missing.

**Implementation record (2026-12-20)**: implemented in `assets/js/language-nav-core.js` + `assets/js/lang-switch.js` + `assets/css/lang-switch.css`, loaded before Mermaid/page-TOC in `book.toml`; `scripts/validate_book.py` checks language-nav assets and built language homes; `tests/test_language_nav.mjs` adds 12 Node tests; `tests/test_validate_book.py` adds 3 built-HTML fixtures (44 Python tests at that 2026-12-20 run; 81 Python tests by Phase 30). Browser smoke verified active-language-only TOC DOM, menu labels/current marker, exact switch, root selection, Escape/focus, and on-this-page preservation; clean build → `fix_book_urls.py` → validator passed.

### Technical approach

- **Single bilingual SUMMARY, client-side language navigation**: Keep `src/SUMMARY.md` bilingual (mdBook supports one SUMMARY; `validate_book.py` already enforces both language sections). Evolve `assets/js/lang-switch.js` and `assets/css/lang-switch.css` into the language menu + dynamic TOC replacement rather than adding a second mdBook build or a custom preprocessor.
- **Active chapter**. mdBook 0.5.4 inserts the contents into `mdbook-sidebar-scrollbox` under `#mdbook-sidebar`. Capture the full index and current chapter’s visible offset before filtering. Restore the offset where possible, the active link, page-heading rows and fold controls after replacement. Keep both languages on the root page.
- **Language menu**. Use a local registry with native labels. Check the active language, keyboard access, returned focus and computed sizes under the installed theme.
- **Switching**. Normalize pretty URLs in both the sidebar and the menu. Use the book base on the error page. Look for an equivalent page, then the nearest entry in the same path and finally the language home. Preserve the query string and forward only the explicitly paired bookmarks defined in the [navigation contract](contracts/navigation-contract.md). Check local files as well as the hosted subdirectory.
- **Right-side page TOC**: `theme/pagetoc.js` already builds from the current page's headings, so it follows the active language automatically; no language filter is added there.
- **Accessibility and no-regression**: Menu uses native links/buttons with visible focus, `aria-haspopup`/`aria-expanded`/`aria-current`, Escape closes, and other-language TOC nodes are removed from the DOM on language pages rather than merely hidden. Replacement must not remove the active-language page, mdBook's dynamic `.header-item` page headings, or the root overview; add a short pre-replacement visibility guard/timeout so the TOC does not flash bilingual content.
- **Out of scope**: filtering mdBook's global search index, remembering a language preference across visits (`localStorage`), server-side redirects, and authoring new language content. These do not block FR-011/SC-007.

### Multilingual navigation gates

1. **G-N1 — Active-language TOC**: On `zh` pages the sidebar DOM contains only the root overview + Chinese sections; on `en` pages only the root overview + English sections; no other-language `.part-title` or chapter link remains in the DOM.
2. **G-N2 — Language menu**: A language menu is present in the menu bar, lists every supported language with native labels, marks the active language, and works with keyboard and pointer; on the bilingual root page no language is falsely marked active.
3. **G-N3 — Equivalent-page switch**: From a chapter/supporting page, selecting another language opens the same relative path in that language (same path/chapter/support page), with that language's TOC and page content.
4. **G-N4 — Fallback and root**: If the exact target page is absent from the full route index, choose the nearest target-language page in the same path by chapter order, then the target-language home; root-page selection opens the target language home.
5. **G-N5 — mdBook 0.5 and offline compatibility**: No legacy `#sidebar` dependency; TOC replacement runs after `mdbook-sidebar-scrollbox` populates and reinitializes active state, fold handlers, scroll position, and on-this-page headers; no CDN/third-party runtime; right-side page TOC and Mermaid/KaTeX behavior unchanged.
6. **G-N6 — Verification**: Node core-function tests cover language detection, exact/nearest/home resolution, and TOC replacement/route-index rules; `validate_book.py` checks built HTML links the language-nav assets and each language home exists; `python3 -m unittest discover -s tests` and `mdbook build → fix_book_urls.py → validate_book.py` pass.

### Planned files

- `assets/js/lang-switch.js` (language registry, menu, TOC snapshot/replacement, mdBook state reinitialization, route resolution; optionally split pure logic into `assets/js/language-nav-core.js`)
- `assets/css/lang-switch.css` (menu, active marker, pre-replacement visibility guard, responsive layout)
- `book.toml` (only if a core script is added to `additional-js`; keep load order deterministic)
- `tests/test_language_nav.mjs` (new Node built-in `node:test` tests for pure navigation logic; dev/test only, no runtime dependency)
- `.github/workflows/book.yml` (add Node setup + language-nav test step)
- `scripts/validate_book.py` + `tests/test_validate_book.py` (built-HTML language-nav checks and fixtures)
- `contracts/navigation-contract.md` (UI/behavior contract), `research.md` Decision 21, `data-model.md` §7, `quickstart.md` §9
- Phases 18–19 implemented bilingual navigation. Phase 27 awaits reader observations. The 59-pair candidate is available locally. Replacement remains gated. See the current implementation sequence above.

## Six-path content reorganization (target edition)

**Spec basis**: FR-005, FR-031–039 and SC-026–032. Decisions 22 and 34 provide candidate models and dispositions.

### Why this reorganization

The 2026-12-22 audit confirmed that the five local non-math paths match Decision 19 but do not support a strong domain-best-model claim:

- all 85 non-math model annotations use only the seven canonical IDs; four IDs account for 79% and two appear only four times each;
- several annotations are label-fitting (e.g., domino physics annotated with `first-principles`; natural-selection content in an epidemics/evolution bundle) and domain-canonical models are missing (opportunity cost, supply/demand, institutions, argument anatomy, ethics, decision under uncertainty, retrieval/spacing, self-determination, natural selection, energy/entropy, tipping points);
- weak or duplicate modules: `life/03-cognitive-breakthrough`, `nature/03-ant-mill`, `nature/06-domino-effect-physics`, `nature/07-epidemics-evolution-biology`, `society/05-information-diffusion-history`; `common-sense/04-collaboration` is misnamed;
- parity defects exist: 14 English chapters use broken Chinese `mental_models.md` fragments, five English chapters contain CJK leaks, three English SUMMARY titles drift, `nature/frontier.md` lacks `historical` consistency, and stale untracked English legacy dirs remain.

**Decision**: replace Decision 19 outlines for future authoring with Decision 22: five non-math paths × 9 chapters per language = 8 content modules + 1 path-end review (`order: 9`); order-5 content chapter carries `## 阶段复习` / `## Stage review` (collapsible core points + comprehensive self-check + remediation via graph prerequisite edges). Math stays 14 chapters. Target total: **118 chapters** (59 per language). Keep seven canonical values; add **no new frontmatter fields**; expand model vocabulary through per-path `graph.json` `mental_model` nodes and `mental_models.md`, with explicit evidence/scope/limits in documentation.

### Evaluation model: worth learning + best-fit model

- **Value test (7 criteria, weighted)**: durable transfer; explanatory/predictive power (×2); decision leverage (×2); evidence status; prerequisite/threshold value; misconception remediation; cognitive-load/scope economy. Module ships only if weighted score **≥20/27** with no zero criterion and passes the model test; otherwise reshape/merge/move/retire/replace.
- **Five-part model test**: simulation; counterfactual leverage (“if X changed…”); structural correspondence; scope/falsifiability; generativity. Distinguish model from fact, skill, value, and metaphor; metaphors (iceberg, domino, ant mill, map-is-not-territory) are examples, not primary model claims unless they pass all five.
- **“Best in domain”**: never absolute; evaluate **best-fit for the stated reader outcome and audience vs a named alternative**, with evidence status, scope, limitations, and failure modes. Evidence tiers: strong / moderate / contested / normative-practical.
- **Ownership** follows FR-039 and Decision 34. Each mechanism has one primary home. Link applications to that explanation.

### Revised outline summary

Candidate slugs and models for both languages follow. Require evidence and rival checks before accepting any candidate. Chapter 5 includes the stage review on every non-math path.

| Path | Order | Slug | Title (zh) | Primary model |
|---|---|---|---|---|
| philosophy | 1 | `01-problem-framing.md` | 问题拆解：先把问题问对 | `problem-framing` |
| philosophy | 2 | `02-arguments-and-reasoning.md` | 论证与推理：让理由支撑结论 | `argument-anatomy` |
| philosophy | 3 | `03-evidence-and-science.md` | 证据与科学方法：我们怎样知道 | `causal-inference` |
| philosophy | 4 | `04-cognitive-biases.md` | 认知偏见：判断的捷径何时会出错 | `heuristics-and-biases` |
| philosophy | 5 | `05-knowledge-and-expertise.md` | 知识、证词与专长（含阶段复习） | `epistemic-calibration` |
| philosophy | 6 | `06-ethics-and-values.md` | 伦理与价值冲突：怎样面对“应该” | `value-pluralism` |
| philosophy | 7 | `07-decisions-under-uncertainty.md` | 不确定性下的决策 | `expected-value-and-risk` |
| philosophy | 8 | `08-stoicism-and-practical-wisdom.md` | 斯多葛与实践智慧 | `dichotomy-of-control` |
| philosophy | 9 | `09-comprehensive-review.md` | 思想综合复习 | integration review |
| society | 1 | `01-scarcity-and-choice.md` | 稀缺与选择：每个选择都有代价 | `opportunity-cost` |
| society | 2 | `02-markets-and-prices.md` | 市场与价格：分散信息如何协调 | `supply-and-demand` |
| society | 3 | `03-market-failures.md` | 市场失灵：外部性、公共品与公地 | `externalities` |
| society | 4 | `04-trade-and-growth.md` | 分工、贸易与增长 | `comparative-advantage` |
| society | 5 | `05-institutions-and-cooperation.md` | 制度变迁与协作（含阶段复习） | `collective-action` |
| society | 6 | `06-money-credit-and-debt.md` | 货币、信用与债务 | `credit-and-time-value` |
| society | 7 | `07-information-media-and-networks.md` | 信息、媒体与网络 | `information-diffusion` |
| society | 8 | `08-financial-cycles.md` | 金融周期：杠杆、繁荣与收缩 | `financial-cycles` |
| society | 9 | `09-comprehensive-review.md` | 社会综合复习 | integration review |
| life | 1 | `01-self-knowledge-and-calibration.md` | 自知与校准：知道自己知道什么 | `metacognitive-calibration` |
| life | 2 | `02-motivation-goals-and-habits.md` | 动机、目标与习惯 | `self-determination` |
| life | 3 | `03-emotions-stress-and-resilience.md` | 情绪、压力与韧性 | `emotion-regulation` |
| life | 4 | `04-learning-from-experience.md` | 复盘：从经历中提取知识 | `experiential-learning` |
| life | 5 | `05-relationships-and-communication.md` | 毕生发展与关系（含阶段复习） | `social-connection` |
| life | 6 | `06-meaning-values-and-wellbeing.md` | 意义、价值与幸福 | `eudaimonic-wellbeing` |
| life | 7 | `07-life-strategy-under-uncertainty.md` | 不确定中的生活策略 | `real-options` |
| life | 8 | `08-choices-and-responsibility.md` | 选择与责任 | `stakeholder-analysis` |
| life | 9 | `09-comprehensive-review.md` | 人生综合复习 | integration review |
| craft | 1 | `01-choosing-problems.md` | 选择问题 | `means-ends-analysis` |
| craft | 2 | `02-design-and-abstraction.md` | 设计与抽象 | `functional-decomposition` |
| craft | 3 | `03-learning-and-mastery.md` | 学习与掌握 | `retrieval-practice` |
| craft | 4 | `04-writing-and-communication.md` | 写作与沟通 | `audience-design` |
| craft | 5 | `05-making-and-engineering.md` | 制作与工程 | `prototype-testing` |
| craft | 6 | `06-quality-and-taste.md` | 质量与品味 | `multi-criteria-decision` |
| craft | 7 | `07-collaboration-and-coordination.md` | 协作与协调 | `team-coordination` |
| craft | 8 | `08-tools-and-ai.md` | 做产品时，哪些事交给 AI？ | `function-allocation` and `automation-bias` |
| craft | 9 | `09-deliver-and-review.md` | 作品交付与复盘 | integration review |
| nature | 1 | `01-systems-and-feedback.md` | 系统与反馈：看见回路、存量与延迟 | `feedback-loops` |
| nature | 2 | `02-complexity-and-emergence.md` | 复杂性与涌现 | `emergence` |
| nature | 3 | `03-energy-matter-and-transformation.md` | 物质、能量与转化 | `energy-conservation` |
| nature | 4 | `04-evolution-and-genetics.md` | 演化与遗传：变异、选择与信息 | `natural-selection` |
| nature | 5 | `05-ecology-and-earth-systems.md` | 生态与地球系统（含阶段复习） | `earth-system-cycles` |
| nature | 6 | `06-networks-and-contagion.md` | 网络与传播：连接、扩散与阈值 | `network-diffusion` |
| nature | 7 | `07-models-and-uncertainty.md` | 模型与不确定性：地图不是疆域 | `measurement-error` |
| nature | 8 | `08-tipping-points-and-stability.md` | 临界点与稳定性：系统何时会翻转 | `tipping-points` |
| nature | 9 | `09-comprehensive-review.md` | 自然综合复习 | integration review |

### Reorganization gates (G-R1–G-R8)

1. **G-R1 Scope**: five non-math paths × 9 chapters per language (8 content + 1 review) = 45 per language; math remains 14; total 118 chapters. Target fits FR-005 8–10; `frontier.md` not counted.
2. **G-R2 Module value**: every content module has one explicit value claim and a Decision 34 audit row; weighted rubric score ≥20/27, no zero criterion; no module retained only for topic popularity or blog coverage.
3. **G-R3 Best-fit model**: every content module names one primary best-fit model passing the five-part test, secondary model(s), named alternative, evidence status, scope/limits, and failure mode; no absolute “best in field” language; metaphors are examples unless they pass all five tests.
4. **G-R4 Ownership/anti-duplication**: Decision 34 ownership enforced, with 22b for unaffected topics; each model has one primary home; overlaps cross-link rather than duplicate; the path charters define what belongs and what does not.
5. **G-R5 Sequence and reviews**: prerequisites form an acyclic DAG; order-5 content chapter includes `## 阶段复习` / `## Stage review` with `<details>` + remedial routing for chapters 1–5; order-9 chapter is path-end comprehensive review for chapters 1–8; each path remains independently readable (FR-010).
6. **G-R6 Migration completeness**: reconcile Decision 22e with Decision 34 and the final slugs. Record the fate of each old topic and URL, including splits and flagged examples.
7. **G-R7 Existing content requirements**: all existing full-book gates remain (FR-016 reconstruction markers, FR-020 static knowledge checks, FR-021 template, FR-025/FR-030 models/values, FR-027/SC-022 graph+Mermaid, FR-028/SC-023 frontier, FR-029/SC-024 mastery loop, FR-008/SC-006 ≥2 cross-path body links, SC-002/SC-019 readability, build invariants).
8. **G-R8 Artifact and test synchronization**: `SUMMARY.md`, `learning_path.md`, `mental_models.md`, `values.md`, `introduction.md`, both languages' `graph.json`/`frontier.md`, validator constants (`NON_MATH_CHAPTERS`, non-math `final_order = 9`, model-node/doc checks), tests (`test_validate_book.py`, `test_language_nav.mjs`), and docs (`AGENTS.md`, contracts, data model, quickstart) updated together; clean baseline parity defects before handoff.

### Planned implementation impact (for `/speckit-tasks`, not this command)

- **Content**: update 45 non-math slots per language plus Math examples and checks within the existing 14 slots. Audit all graphs and frontiers.
- **Supporting pages**: update `SUMMARY.md`, `learning_path.md` (all chapter filenames, prerequisites, checklists, path Mermaid), `mental_models.md` (expanded model vocabulary + value/scope/limits/evidence tables; two-tier cross-path lenses vs domain models), `values.md` (canonical seven values retained), `introduction.md`/`README.md` where counts/lists change, both languages.
- **Graphs/frontiers**: add `mental_model` nodes for every primary/secondary model ID used in each path's chapters (same-path lookup), regenerate path Mermaid diagrams; update frontier questions/sources to reflect reorganized modules; fix nature frontier `historical` consistency and parity.
- **Validator/tests**: update `scripts/validate_book.py` hardcoded `NON_MATH_CHAPTERS` (lines 40–91) and non-math `final_order = 9` (line 611); keep order-5 stage-review gate (lines 612–624); remove or govern dead `CANONICAL_MODELS` (line 136); preserve model node existence (lines 679–684), mental_models coverage (lines 831–842), bilingual parity (lines 864–903), path Mermaid match (lines 928–973), SUMMARY order (lines 975–1046). Add a SUMMARY link-text-vs-title parity check and parity/CJK cleanup audit because the current validator does not catch title drift; update `tests/test_validate_book.py` full-book/parity/support/summary fixtures and `tests/test_language_nav.mjs` life/nature slug fixtures (lines 20–121). Chapter/graph schemas unchanged (no new frontmatter fields).
- **Pre-migration cleanup**: commit/branch the existing uncommitted full-book baseline first; fix 14 broken English mental-model anchors, 5 CJK leaks, 3 SUMMARY title drifts, stale `src/en/natural-world/` and `src/en/self-life/` before or with the migration (the 18 orphan slug stubs under those dirs were deleted 2026-12-25 — remaining cleanup rides the migration); keep zh/en slugs identical (language-nav exact/nearest fallback). Slug changes break old URLs; no redirect layer planned for pre-release static book.
- **Execution order**: pilot one path end-to-end (recommended `society` or `nature`) → validator/tests green → remaining four paths → full bilingual support pages/frontiers/readability/browser smoke → docs sync.
- **Out of scope**: math path content, new runtime/AI features, new frontmatter fields/schema, search-index language filtering, URL redirects.

## World-Logic, History-of-Ideas, and AI-Era Independent Capability (Planned 2026-12-22)

**Spec basis**: FR-032, FR-033, SC-027 and clarifications Session 2026-12-22 — World operating logic, history of ideas, AI-era independent capability, and minimal-kernel overlay. **Authoritative research/matrix**: `research.md` Decisions 23 and 24. **Naming decision** follows FR-005 and FR-038.

### North star and position

The book should help a reader build a **revisable worldview**, understand the **operating logic of the world** through multiple lenses, and develop **independent thinking/doing capability**: frame problems, predict independently, choose models, run practice-feedback loops, verify outputs (including AI-generated answers/proofs/designs), calibrate confidence, and form evidence-based taste. In the AI era, the reader should be able to use AI as a draft partner, verify what can be checked, know when to defer to experts, and retain judgment/responsibility.

The layer is a **static companion**, not a runtime AI product: no online AI, dynamic personalization, interactive quiz/scoring, or new chapter files. It builds on Decision 22's target structure; two support pages are chapter-count-independent, while path-end project/practice integration must wait for the Decision 22 9-chapter/final-order-9 structural update (or be done in the same implementation wave).

### Architecture: two support pages + existing chapter practice

Keep two pages (not one, not three):
- **`src/<lang>/world_logic.md`** — declarative worldview lens map (worldview/world-logic/history-of-ideas/reading routes), no seventh path, no graph/frontier/sequence.
- **`src/<lang>/independent_capability.md`** — procedural capability handbook (outcomes, practice-feedback loop, AI-output verification, domain cards, taste rubric, printable templates, six path project briefs, limits/safety).

Support-page set grows **7 → 9** per language. Planned SUMMARY order within Start Reading: `introduction → learning_path → world_logic → mental_models → values → independent_capability → about-hello → faq → glossary` (update exact order in `SUPPORT_PAGES`, SUMMARY, validator/tests together; no new Part Title). `introduction.md` adds four reading modes (kernel-first, map-first, problem-first, linear) and marks both pages as "use as a map; dip in or return after the first path"; `learning_path.md` links path projects; `faq.md` retains feedback/errata and the static boundary; `about-hello`/`values`/`mental_models` cross-link without duplicating content.

**Decision 24 minimal-kernel overlay**: under `world_logic.md` H2 `## 如何使用这张地图` / `## How to Use This Map`, add H3 `### 最小内核：五个不变量与一个成长循环` / `### The Minimal Kernel: Five Invariants and One Growth Loop` and H3 `### 从内核重新发明细节` / `### Rediscovering Details from the Kernel`. The kernel is five cross-cutting invariants (constraints/flows; causality/feedback; variation/selection; agency/strategic interaction; information/models/meaning) plus one human growth/verification loop (frame → independent model/prediction → act/test → external feedback → internal reflection/calibration → revise → spaced re-test). The FR-005 pairs organize six paths without imposing progression. Coverage gaps stay in the editorial backlog.

#### 1. `world_logic.md` content contract

**Decision 24 H3 additions (under H2 #1 `如何使用这张地图` / `How to Use This Map`)**: `### 最小内核：五个不变量与一个成长循环` / `### The Minimal Kernel: Five Invariants and One Growth Loop` and `### 从内核重新发明细节` / `### Rediscovering Details from the Kernel` — five invariants + growth/verification loop, derivation/rederivation examples, FR-005 pairs mapping to all six edition-specific path IDs, no new page/path/frontmatter.

Required H2 skeleton (zh/en exact):
1. `## 如何使用这张地图` / `## How to Use This Map`
2. `## 世界的五个层次` / `## Five Layers of the World` — physical/energy, living/ecological, mind/behavior, social/institutional, formal/modeled; action/feedback crosses levels
3. `## 跨层机制` / `## Cross-Layer Mechanisms` — feedback/systems, energy/constraints, evolution/selection, incentives/trade-offs, information/uncertainty, networks/scale, emergence/complexity, learning/verification; each with evidence status, scope/limits/failure mode and at least one rival or contested interpretation
4. `## 六条路径作为镜片` / `## Six Paths as Lenses` — each path’s central question, what it explains, evidence style, blind spots, key models; link by path/concept/anchors, **never fragile chapter numbers**
5. `## 思想史脉络` / `## History-of-Ideas Thread` — five beats (problem → prior answer → turning point → rival → present consensus/debate), disclosed selection criteria, named omissions, at least one non-Western/global thread; no fixed canon, whig history, presentism, or “first/discoverer” myth
6. `## 阅读路径与延伸阅读` / `## Reading Pathways and Further Reading` — Oxford VSI-inspired lens/reading routes, optional further reading, no required external links
7. `## 局限、争论与你的位置` / `## Limits, Disagreements, and Your Position` — multiple lenses, fallibilism, no grand unified theory, values link, reflection prompt

Explicit framing: “世界的运行逻辑” is a **multi-lens map of recurring mechanisms**, not a single law or grand theory; distinguish from the referenced book (inspired by, not a summary). Evidence status labels (established/scientific theory/hypothesis/debunked; practical/normative) apply to cross-domain claims; “emergence/complexity” and macro cycles must be framed with their contested status and limits.

#### 2. `independent_capability.md` content contract

Required H2 skeleton (zh/en exact):
1. `## 独立能力地图` / `## Independent Capability Map` — eight observable outcomes, each with a “you can demonstrate…” self-check and section anchor
2. `## 实践与反馈循环` / `## Practice and Feedback Loop` — independent question/prediction → small action/experiment → external feedback (person/data/test/benchmark/primary source; solitary fallbacks; safety/privacy) → internal reflection (signal not truth) → revised model → spaced re-test (map to existing reconstruction/thinking-moves vocabulary)
3. `## 验证 AI 输出` / `## Verifying AI Outputs` — protocol: independent-first/spec/success criteria; decompose claims; check definitions/assumptions/provenance/citations; test units/bounds/counterexamples/reproduction; use independent tool/person/model family; classify verifiable vs unfalsifiable vs value claims; stop/escalation rules; appropriate reliance (accept verified, reject unverified, know when to defer); never use another model output as ground truth; status/date-label cases
4. `## 分领域验证卡` / `## Domain Verification Cards` — math proof; science experiment; social/causal and historical/factual claims; philosophy argument; life/common-sense decision; engineering/CPU design (requirements/RTL/simulation/formal/differential/physical constraints; academic PDK limits); each check has a falsifier and escalation
5. `## 品味与判断` / `## Taste and Judgment` — validity is a gate; diagnostic criteria: explanatory depth, simplicity/elegance, robustness/constraints, evidence quality, fit, problem framing, originality; exemplar comparison, pre-verdict rationale, revision; no weighted score; taste is domain-specific, built through exemplars+feedback, not contrarian preference
6. `## 可打印清单与模板` / `## Printable Checklists and Templates` — prediction/confidence log, error log, verification checklist, project sheet, exemplar comparison; static checkboxes/tables, print-friendly (avoid `<details>` for worksheets), six path project briefs
7. `## 边界与安全` / `## Limits and Safety` — verification is bounded by domain expertise/time/tools; no instant verification of frontier proofs or commercial CPU designs; high-stakes irreversible decisions require experts/formal review; no runtime AI/interactive scoring; examples carry status/date labels

#### 3. Chapter and path integration (no new chapters/frontmatter)

- **Every path’s final review chapter** (math: `14-comprehensive-self-check.md`; non-math after Decision 22: `09-comprehensive-review.md`; baseline 08 until then) MUST include a compact `## 路径实践项目` / `## Path Practice Project` block **before** the closing knowledge check/self-check. It contains goal, a small deliverable, success criterion, feedback source, timebox, and a link to the full project brief in `independent_capability.md#...` (anchors). Keep it compact — no full worksheet duplication; it must not push the chapter past the SC-008 tier/readability budget.
- **Existing `## 实践应用` / `## Practical Takeaway` sections**: new/reshaped content modules MUST include one compact practice-feedback prompt (a prediction/action + an external-feedback signal with fallback + internal reflection prompt), using a bold lead-in (`**实践反馈**` / `**Practice feedback**`) inside the existing H2 — do **not** rename the heading or add a competing math practice block; blend with `自己重新发明`/`Reinvent It Yourself`.
- **`learning_path.md`**: add path-project entries/checkpoints and links to the capability page; preserve chapter filename listing, mermaid block, and checkboxes.
- **Full project briefs/templates** live on `independent_capability.md` (six paths), not in chapter bodies; `world_logic.md` links by path/concept, not chapter order.
- **Backlog**: baseline chapters that are not yet revised get practice-feedback prompts on a tracked rollout, prioritized after Decision 22 new/reshaped modules; do not claim full baseline coverage before the backlog is done.

### World-logic/capability gates (G-W1–G-W9)

1. **G-W1 Scope/naming**: no seventh path; no path rename during the pilot; no new chapter files or frontmatter fields; path charters/order remain Decision 22-compatible; support-page target = 9 per language; math retains 14 slots.
2. **G-W2 World-logic map quality**: `world_logic.md` required H2s; five layers + cross-layer mechanisms; each mechanism has evidence status, scope/limits/failure mode, rival/contested framing; six lens profiles link by path/concept; explicit “not a grand theory / not a summary of the referenced book”; limits/position section; no fixed canon.
3. **G-W3 History-of-ideas guardrails**: five beats per thread; selection criteria disclosed; named omissions; ≥1 non-Western/global thread; no whig/presentism/first-discoverer myth; editorial/spot-check, not brittle keyword enforcement; retrofit prioritized to Decision 22 new/reshaped chapters, not all 170 baseline chapters at once.
4. **G-W4 Independent-capability content**: eight observable outcomes mapped to sections/self-checks; practice-feedback loop includes independent-first, external feedback with solitary fallbacks, internal signal caveat, spaced re-test; AI protocol includes provenance, independent reproduction, verifiable-vs-value distinction, stop/escalation, appropriate reliance, never model-as-ground-truth; six domain cards; taste rubric diagnostic with validity gate/exemplars; status/date labels; no instant-expert-verification promise.
5. **G-W5 Integration/length**: path-end project block exists before closing check in every path final review; new/reshaped practical-takeaway prompts present; full briefs/templates on capability page; chapter SC-008 tier/readability budget respected; no competing math practice block; static/printable only; no interactive quiz/runtime AI/external link dependency; tutorial content is self-contained.
6. **G-W6 Sequencing/cleanup**: remove stale duplicate dirs `src/en/natural-world/` and `src/en/self-life/` (they are unreferenced, lack graphs, can ship as orphan pages, and are included in rglob-based support checks); add a validator/test “no unlisted/orphan markdown under `src/<lang>/`” check; zero baseline parity defects first. Wave 1 may add the two support pages/validator support-page set before Decision 22 because they are chapter-count-independent; **do not** author path-end project blocks/practice prompts/history retrofit against the 8-chapter baseline. Preferred order: clean/zero defects → Wave 1 two support pages + 7→9 support-page contract/validator/tests (or ship with Decision 22) → Decision 22 9-chapter structural update → path projects/practice prompts in same rewrite wave → history/readability backlog.
7. **G-W7 Support-page/validator sync**: update `SUPPORT_PAGES` (7→9, planned order), `validate_support` checks for new H2 skeletons and required anchors/checklists, `validate_summary` exact order, SUMMARY entries both languages, `about-hello`/`introduction`/`learning_path`/`faq` links, all 65 Python fixtures (plus new), `tests/test_language_nav.mjs` route fixtures for new support pages, `fix_book_urls.py`/head metadata if per-page, `plan.md`/`data-model.md`/`quickstart.md`/`AGENTS.md` counts/entities. Add path-project H2 check for final review chapters (after Decision 22 `final_order = 9`; baseline `final_order = 8` if shipped earlier). Add SUMMARY link-text-vs-title parity check if not already landed with Decision 22.
8. **G-W8 Editorial/no-preaching/parity**: world logic must not preach a worldview (FR-009) or make paths dependent on it (FR-010/SC-014); all pages/projects/headings mirrored zh/en; readability/no-voice-ban/static book invariants preserved; external links are optional further reading, never required for understanding; all AI/status examples are dated and caveated.
9. **G-W9 Minimal-kernel overlay**: `world_logic.md` includes the required H3 kernel section (5 invariants + growth/verification loop) and derivation H3; the FR-005 pair map maps all six edition-specific path IDs including `math`; the kernel is explicitly a reading method, not a grand theory/7th path/parallel taxonomy; four supplemental invariants and capabilities annotate existing mechanism/outcome tables (no duplicate lists); no new support page, frontmatter field, or path rename; details are derivable from the kernel; `introduction.md` includes kernel-first reading mode and links to the H3; coverage gaps recorded without restructuring now.

### Planned files/implementation impact

- **New planned support pages**: `src/zh/world_logic.md`, `src/en/world_logic.md`, `src/zh/independent_capability.md`, `src/en/independent_capability.md`; update `src/SUMMARY.md` (both language Start Reading sections), `src/<lang>/learning_path.md` (project links/checkpoints), `src/<lang>/introduction.md` (four reading modes: kernel-first, map-first, problem-first, linear + page links), `src/<lang>/faq.md` (static boundary/errata link), `src/<lang>/about-hello.md`/`values.md`/`mental_models.md` (cross-links), `README.md` if counts/lists change. Decision 24 adds only H3 content inside `world_logic.md` (no new file/page).
- **Chapter/review edits (after Decision 22)**: add compact `## 路径实践项目` / `## Path Practice Project` to six path-end review chapters per language; add practice-feedback lead-in inside practical-takeaway sections of Decision 22 new/reshaped modules; backfill baseline modules on a tracked backlog.
- **Contracts/validator/tests**: contract v2.6 §1 support pages, §2.8 new page headings/requirements, §2.10/§2.11 world-logic/capability rules, §9/§10 rows; data-model planned support pages/entities; `SUPPORT_PAGES` and new support-page checks; orphan-markdown check; final-review project heading check; test fixtures and route tests; quickstart §11 review protocol.
- **Out of scope**: path renames during the pilot, new seventh path, new chapter files/frontmatter fields, runtime AI/interactive tutor/quiz, required online links, changing the math 14-chapter scope.

## Review-Sync Decision Gates (Sessions 2026-12-24/25)

**Spec basis**: spec.md Status + Sessions 2026-12-24 (review sync: SC-030 numeric gate, budget re-derivation, naming decision, kernel boundary notes) and 2026-12-25 (kernel boundary absorption / six-path projection verification / canonical vocabulary; writing-style clarify round; derivation-chain clarify round); FR-031–FR-037, SC-030. These gates the open `tasks.md` Phases 20–29; the authoritative wording lives in spec.md — this section is the plan-side record.

### D2 — SC-030 numeric pre-registered pilot gate (2026-12-24)

SC-030 evaluates one selected path of the frozen 108-chapter edition with the kernel and loop guide. Record the version and keys before enrolling readers. Preserve pilot paths and keep the candidate isolated until the gate passes.

- A strict majority of enrolled readers must each achieve ≥6/8 both immediately and on day 7 on the same fixed eight items from the selected graph.
- A strict majority must both choose the keyed verification action (accept, reject or defer) and justify it against the written evidence rubric.
- The total paired misconception error count after reading minus the count before must be ≤0.
- For every tested chapter, the median observed reading time excluding breaks and separately timed exercises must be ≤12 minutes outside Math or ≤20 minutes in Math. Record actual elapsed times. Missing required observations leave the result pending.
- Use anonymous labels for 8–12 初三 readers. Administer an unseen day-7 transfer item after the fixed questions and report it separately.
- all four numeric rules must hold to pass; **thresholds are fixed before the pilot runs and must not be re-declared afterward**; static/offline, no runtime scoring — a validation gate, not an in-book quiz.

### D3 — Support-page budgets and reading-speed constants (2026-12-24)

Budgets re-derived from the mandated-content inventory (the older 3,000/2,000 and 4,000/2,600 caps are retired as arithmetically incompatible with the mandated sections):

- `world_logic.md`: ≤ **4,500 zh characters / 3,000 en words**;
- `independent_capability.md`: ≤ **7,000 zh characters / 4,500 en words**;
- each path project brief: ≤ **300 en words**.

Use `scripts/sync_reading_times.py` after chapter edits. Derive the estimate from prose length at 350 Chinese characters or 200 English words per minute and round up. Require the metadata, chapter and index to agree. Only observed times count for SC-030.

### R1 — common-sense naming (2026-12-24)

- **Pilot**: preserve the registered 实践 / Practice label and routes.
- **Isolated candidate**: adopt 创造 / Craft and `craft` in both languages per Decision 34. Keep practice as a shared activity.

### Kernel boundary decisions (2026-12-24/25)

- **Microkernel framing** (FR-032(i)): the five invariants + loop are the only resident mechanisms; the six paths are user-space services holding content/policy; the reader is the human-in-the-loop process. Reader-facing OS metaphors appear at most once with a boundary note (SC-029); terminology is corrected (monolithic vs microkernel; "macro kernel" is not standard English; no coined "personal in the loop").
- **Lossy projection** (2026-12-25): any 6-path / 8-domain / scenario×capability matrix is a lossy projection covering only the high-frequency trunk and common intersections — long-tail topics (case law, supply chains, clinical, local gazetteers, tacit crafts) live in frontier/sources, not the catalog. The kernel's three real functions — routing, compression, verification — are absorbed by existing FR-032(i)/(f), FR-025/FR-028, and FR-036 mechanisms; no fifth "meta-knowledge index layer" name is adopted; an "executable kernel" is rejected (Phase 1 static constraint — the loop is executed by the reader, human-in-the-loop, not by software).
- **Canonical vocabulary** (2026-12-25): 世界内核 world kernel, 求证循环 verification loop, 场景 scenario (向内生长 Self-inward / 向外创造 Work-outward / 安顿日常 Life-settle), 入口模式 entry modes, 路径 path, 透镜 lens, 调度 dispatch — OS words demote to annotations only. The AGENTS.md regeneration (T217) must use this vocabulary.
- **Adjacent boundaries**: physics/OS analogy ≤1 use and terminology-correct (Standard Model = three of four fundamental interactions; no observed four-force unification; the invariants are cross-layer indices, not derivations from fundamental interactions); loop preconditions (feedback obtainable, action reversible, low test cost) with substitute protocols for irreversible/high-stakes domains; is-ought separation at kernel level (empirical claims travel the evidence protocol, normative claims travel argument and reflective equilibrium); reinvention re-derives known structure but never manufactures empirical facts (FR-036); loop test steps and assessment-point criteria must state falsification conditions (FR-032(f)).

### Three 2026-12-25 clarify rounds

1. **Writing style**: the pyramid × reconstruction unified model — SCQA four-beat opening (scene → counterintuitive tension → scene-forced question → apex preview), two sanctioned section shapes (argument sections: topic-sentence first with MECE grouping; reconstruction sections: question-first with the thesis at the reveal position), claim-bearing headings (no category-word titles), zero-rewrite baseline from the chapter audit; Feynman plain-language restatement after every taught term with the 初三 comprehension bar (FR-024); style-canon home = **spec as sole authority via new FR-037** plus the derived `docs/style-guide.md` handbook (six style sources, do/don't examples, `synced-to-spec:` stamps) and the AGENTS.md constitution reading chain (T216/T217).
2. **Persona/VSI validation + AI-proofs mechanism** (same session): a one-time **five-lens red-team review** (马斯克 engineering-first-principles, 芒格 mental-model lattice, 巴菲特 probability/decision, 爱因斯坦 from-zero derivation, plus the 初三 target reader as the primary comprehension lens) with a spec positioning statement (Phase 26); a per-content acceptance chain covering every chapter and support page (machine checks → editorial voice/slop/pyramid review → 初三 comprehension bar → SC-030 numeric sampling); AI-proof material enters only through three existing channels — in-body modern examples at math/philosophy anchor slots, math/philosophy frontier updates, and research.md notes — via frontmatter `sources` + woven titles, with no per-chapter bibliographies (Phase 23).
3. **Derivation chain (zero-skipped-step)**: FR-016 gains the zero-skip trio — a fully numeric worked chain before any symbolic form, every algebra move named (substitute/simplify/cancel/take-limit), and a chain re-walk self-check — **tiered in scope** (math chapters: every display formula; non-math quantitative chapters: the 1–2 core formulas carrying the chapter's argument), with an expertise-reversal relaxation for review chapters. One-time bilingual retrofit runs in **Phase 29** riding the Phase 22 content wave (calculus math/12–13 worst audit receipts first; math/03 is the in-repo exemplar; stale chapter-pointer lint and faded-completion contract operationalization T263 ride along).

### Session 2026-12-26 — Hamming methodology intake

《The Art of Doing Science and Engineering》 (Richard Hamming) absorbed with zero new paths/pages/frontmatter/validator gates: representation-shift as a named thinking move (FR-016), fundamentals admission test — durable + derivable (FR-035/SC-029), prepared-mind + instructive-failure history narratives (FR-021/FR-032(d)), three retrieval hooks (FR-029(b)), model/simulation validity + internal redundancy checks and worth-solving problem framing (FR-033), measurement-reification caution (four-layer acceptance unchanged), and dated AI-debate history anchor (optional). Not absorbed: lecture looseness/length, graduate prerequisites, dated 1997 hardware/AI claims without date/status labels, lone-genius/insider persona, fixed canon. Implementation landed in Phase 31 (T270–T274, complete 2026-12-26); downstream docs (contract §8.5, style-guide §7, quickstart §11, AGENTS.md) record the editorial rules and refreshed stamps (2026-12-26).

## D11 implementation sequence (historical mapping through Phase 30)

The DX review's D11 implement order (spec Session 2026-12-25) maps onto the `tasks.md` review-queue consolidation phases as follows (plan-side record, T214):

| Step | Phase / tasks | US | Scope |
|---|---|---|---|
| 1. Sync | Phase 20, T211–T218 | — | One-shot downstream sync of every 2026-12-24/25 decision: research.md decisions, contract v2.7, data-model, **plan.md (this file, T214)**, quickstart, `docs/style-guide.md` (FR-037), AGENTS.md constitution chain, upgrade runbook |
| 2. Commit | T219 | — | User approval gate — never auto-commit |
| 3. Validator patches | Phase 21, T220–T229 | — | Error contract (line numbers, fix hints, verdict line, flags, exit codes), crash-safety/`--verbose`, measured reading time (D3 constants), unlisted-markdown check, label checks (R1, T225), pyramid advisory subset, model-tag linkage report, freshness guard (`synced-to-spec:` stamps), break-it-on-purpose §4.5 worked example |
| 4a. Content pass | Phase 22, T230–T234 | **US4** | Pyramid editorial pass (zh/en), intro/learning_path entry-modes rewrite (FR-034), reader-facing OS-metaphor alignment (SC-029), editorial acceptance sweep with the 初三 bar |
| 4b. Content pass | Phase 23, T235–T236 | **US2** | AI-proof anchor examples in math/philosophy chapters + math/philosophy frontier updates |
| 4c. Content pass | Phase 24, T237–T240 | **US3** | R1 label fix (实践·Practice, pre-pilot), `common-sense/04` retitle, model-tag teach-or-untag, concept-edge rework |
| 4d. Retrofit | Phase 29, T259–T263 | **US4** | Zero-skipped-step derivation-chain retrofit — **rides the Phase 22 wave** (same chapter files, one editorial pass per chapter); T259 calculus first; T262 validator heuristic follows Phase 21 error-contract conventions; T263 contract §8.3 faded-completion operationalization precedes chapter implementation |
| 5. Kernel layer | Phase 25, T241–T248 | **US7** | `world_logic.md` + `independent_capability.md` (D3 budgets), One-Page Kernel Checklist H3 (20 prompts + 7 loop steps + ≤8 misjudgment links, hard cap 35), explicit **7↔5 ownership map** in `mental_models.md`, integration + validator budget/checklist/parity gates |
| 6. Reviews | Phase 26, T249–T251 | — | Five-lens persona red-team + spec positioning statement; `/plan-eng-review` re-review after Phases 20–25 land |
| 7. Pilot | Phase 27, T252–T254 | — | SC-030 pre-registered pilot (D2): protocol in quickstart §8, 8–12 初三 readers, four numeric rules, go/no-go recorded in spec + quickstart |
| 8. Migration | Phase 28, T255–T258 | — | 118/9 migration + common-sense ID rename — **original D2 sequencing, superseded for local integration only** (the R1 display-label fix already landed pre-pilot in Phase 24; T255 inventories old links and T285 locks destinations after ownership review) |

Sequencing constraints (from `tasks.md` Dependencies): Phase 20 files are disjoint (T218 after T215 — same file); Phase 21 is a same-file sequence (T220 → T221 → T222–T228; T228 needs T216/T217 artifacts; T229 needs T220); Phases 22–24 run in parallel per story; Phase 29 executes with the Phase 22 wave; Phase 26 needs Phases 20–25; Phase 27 needs the Phase 25 kernel/loop pages + T252 protocol and the pre-pilot R1 label fix (T237); Phase 28 is strictly post-pilot.

**Convergence queue (`tasks.md` Phase 30, T264–T269; appended 2026-12-26 by `/speckit-converge`)**: six gaps found after Phases 20–21 that no open task owned — the SC-008 formal re-baseline decision (T264; before the SC-030 pilot), chapter-side path-project blocks + practice-feedback prompts (T265), the canonical MECE Content Ownership Map + SC-029 verdict (T266), the `## 路径实践项目` heading-presence validator check (T267), the `about-hello.md` four-level progression (T268), and stale status-label/counter reconciliation (T269). T265/T267 follow Decision 23g's order-9 sequencing (with the Phase 28 migration); T268 rides the Phase 22 intro/entry-modes rewrite; T269 is docs hygiene.

## Full-Book Quality Gates (authoritative; machine-enforced by `scripts/validate_book.py`)

These gates resolve the `/speckit.analyze` findings and apply to Phases 13–17. The Chinese math slice remains valid; full-book mode validates all six paths in both languages.

1. **Scope**: six paths × two languages (`zh`, `en`); `math` has 14 chapters; each non-math path has 8–10 chapters including an order-5 stage-review section and a path-end comprehensive-review chapter. The planned Decision 22 reorganization targets **9 chapters per non-math path** (8 content + order-9 review) and total **118 chapters**; `frontier.md` is a path companion, not counted in the chapter budget.
2. **Chapter templates (FR-021)**: math chapters use the dedicated "reinvent from intuition" template; non-math chapters use the 12-section standard cognitive-science template. Both templates apply in both languages.
3. **Reconstruction gate — every chapter, both languages (FR-016, Constitution VIII)**: every chapter contains 2–3 recommended (at least 2 enforced) stop-and-think blocks, insight naming, a thinking-moves footer, and at least one formula anchor line whenever display formulas (`$$`) appear. Non-math chapters embed these elements inside the standard template. Marker sets are language-specific: Review the changed case separately from guided replay under FR-016(d). T299 checks the reasoning and T300 verifies the prompt, corrective feedback and retry in both languages. Record findings per chapter using quickstart §12.
   - `zh`: `停下来想一想`, `你刚才发现了什么`, `这一章你练的思考动作`, `忘了…重新走一遍`
   - `en`: `Stop and Think`, `What did you just discover?`, `Thinking moves you practiced in this chapter`, `If you forget this formula, walk back through … and rebuild it`
4. **Knowledge-check gate (FR-020/SC-015)**: every chapter ends with a static non-graded knowledge check (collapsible `<details>` allowed); math uses `自己重新发明` / `Reinvent It Yourself`, non-math uses `知识检查` / `Knowledge check`. The old contract wording that made non-math self-checks optional is retired.
5. **Cross-path gate (FR-008/SC-006)**: every chapter includes explicit body links to ≥2 chapters in different knowledge paths in both languages; `cross_refs` frontmatter and graph `cross_path` edges are optional metadata and MUST resolve when present. The Chinese math slice defers SC-006 explicitly to the full-book phase.
6. **Evidence & misconceptions (FR-004/FR-007/SC-004/SC-005)**: four canonical evidence labels (`已确立的事实`/`科学理论`/`假说`/`被证伪的伪科学`; `established fact`/`scientific theory`/`hypothesis`/`debunked pseudoscience`) appear near a traceable source citation; every chapter explains ≥1 misconception from frontmatter; every chapter has traceable `sources`. Constitution IV's broader “Speculation” maps to `hypothesis`/`假说` and “Theories” to `scientific theory`.
7. **Bilingual parity**: `zh`/`en` mirror slugs, order, difficulty, prerequisites, graph node/edge ID sets, frontier structure, and support-page sets.
8. **Supporting pages**: baseline seven pages per language (`about-hello`, `introduction`, `learning_path`, `faq`, `glossary`, `mental_models`, `values`) per contract §2.8; Decision 23 target adds `world_logic` and `independent_capability` (nine per language); `about-hello` required H2 sections, glossary canonical evidence-term anchors/links, and FAQ labeled feedback link/placeholder (`#feedback-form-placeholder` until published) are validated.
9. **Path metadata**: per-path `graph.json` validates (all chapter `concepts`/`assessment_points`/`models` resolve; prerequisite edges acyclic; `cross_path` edges valid); rendered path-level Mermaid graph nodes/edges match `graph.json` (SC-022); `frontier.md` has 2–3 questions, industry progress, expert learning, sources, and freshness via `as_of` within 12 months OR `reviewed_at` ≤12 months old OR `historical: true`; mastery-loop artifacts (assessment points, mastery criteria, remediation routing, static checklist in `learning_path.md`) exist; all models/values are documented in `mental_models.md`/`values.md`.
10. **Readability**: SC-002 ≥90% of chapters pass (English Flesch-Kincaid Grade Level ≤ 12; Chinese FR-024 natural-prose metrics: mean sentence length ≥20 chars, ≤30% sentences ≤12 chars, ≤15% sentences >60 chars; formulas/tables/diagrams/code blocks exempt); SC-019 path-level FR-024 aggregate passes; forbidden voice terms include `显然/简单/只需` and `obviously/simply/just`; results recorded.
11. **Build invariants**: `mdbook build` exits 0; no raw `$...$`/`$$...$$` in built HTML; no MathJax/external CDN; pre-rendered KaTeX markup; local lazy Mermaid assets; images copied; no visible YAML frontmatter; canonical/OG URLs `.html`; 404 `<base href="/hello-world/">`; per-language metadata in `theme/head.hbs`/`scripts/fix_book_urls.py`.
12. **Editorial gates**: SC-014 (standalone paths, values modeled, recall hooks), SC-016 (template coverage), SC-019 (voice/cognitive load), SC-024 (mastery routing), SC-025 (values case/reflection coverage), SC-001/SC-011 reader-evidence protocol notes; Decision 23 editorial gate via G-W2–G-W5/G-W8; Decision 24 minimal-kernel overlay via G-W9.

## Gate Remediation from `/speckit.analyze` (2026-12-20)

| Finding | Resolution in plan/artifacts |
|---|---|
| D1 (CRITICAL): non-math quantitative/logical/formal chapters could bypass reconstruction machine gate | Gate 3 + Decision 17/18a/18b apply reconstruction markers to every chapter in all six paths and both languages; `contracts/authoring-contract.md` §8.2/§8.3 updated; T140/T152–T186/T192 updated. |
| F1 (HIGH): contract §8.2 called non-math self-checks optional | Gate 4 + contract §8.2/§7 updated: every chapter requires a static knowledge check; only the math-specific "自己重新发明" format is conditional on `math`. |
| F2 (HIGH): slice deferral omitted SC-006 | `spec.md` Approved slice now explicitly defers cross-path SC-006; Gate 5 + T190/T192 enforce it in the full book. |
| F3 (MEDIUM): US3 test required three related paths vs SC-006 two chapters | `spec.md` US3 Independent Test aligned to "at least two related chapters in different knowledge paths". |
| F4 (MEDIUM): plan project tree said `tasks.md` Phases 1–12 | Project tree below updated to Phases 1–17 (all complete). |
| F5 (MEDIUM): data-model slice tree listed only 5 SVGs | `data-model.md` updated to all 10 SVG charts and document date 2026-12-20. |
| F6 (MEDIUM): spec Assumptions still said 5–10 paths | `spec.md` assumption updated to the fixed six-path scope with extensibility note. |
| F7 (MEDIUM): legacy `T1`–`T8` collided with `T001`–`T008` | Legacy review tasks renamed `TR-01`–`TR-08` in `tasks.md`; counts/references updated. |
| F8 (LOW): constitution "Speculation" vs spec/contract "hypothesis" | Canonical chapter label remains `hypothesis`/`假说`; "speculation" maps to that broader category; recorded in research Decision 17/20 and contract §3. T147 glossary terms aligned to canonical `已确立的事实`/`科学理论`/`假说`/`被证伪的伪科学`; no constitution amendment required for this plan. |
| B1 (MEDIUM): canonical values list not enumerated in spec | `spec.md` FR-030/SC-025 now enumerate the exact seven slugs: `rationality`, `integrity`, `curiosity`, `empathy`, `critical-thinking`, `long-termism`, `prudence`. |
| E1–E5 (HIGH): zero `data-model.md` + `Entity.field` citations in tasks | Constrained-field citation matrix added to `tasks.md` mapping every constrained field group to canonical data-model locations and implementing task IDs; representative implementing tasks also cite `data-model.md` entity fields. |

### Analyze pass 2 remediation (2026-12-20)

- **Frontier freshness (I1)**: added `reviewed_at` to `frontier-frontmatter.schema.json`/data-model; Gate 9, T154/T158/T162/T166/T170, T192, contract §2.5/§10, and quickstart now require `as_of` within 12 months OR `reviewed_at` ≤12 months OR `historical: true`.
- **Readability (I2)**: Gate 10, contract §10, research Decision 8/17, and T192 now use FR-024 metrics consistently with SC-002 ≥90% chapter threshold + SC-019 path-level aggregate; English forbidden voice terms added.
- **Evidence terminology (I3)**: canonical Chinese/English terms aligned in spec US2/SC-005, contract §3, T147/T148, and research Decision 17/20; F8 recorded.
- **Research cleanup (I4)**: Decision 7 updated to 14-chapter scope; Decision 8/Resolved unknowns use FR-024 metrics and reviewed_at/historical freshness; remediation map includes F8.
- **Supporting pages (U1)**: contract §2.8 defines required `about-hello` H2 sections, FAQ labeled feedback link/placeholder, and glossary canonical term anchors; Gate 8/T147–T150 aligned.
- **Cross-refs metadata (U2)**: body explicit links are mandatory; `cross_refs`/graph `cross_path` metadata optional and must resolve when present (contract §9, data-model, Gate 5, T190/T192).
- **Mermaid match (C1)**: Gate 9 and T192/T193 require rendered Mermaid graph nodes/edges to match `graph.json` (SC-022).
- **Block count (A1)**: 2–3 recommended; at least 2 validator-enforced, consistently stated in spec/contract/plan/tasks/research.
- **Project tree (I5)**: `SUMMARY.md` comment corrected to “7 support pages per language”.

## Full-Book Backlog (complete — Phases 13–17, T140–T196)

Phases 13–17 are complete as of 2026-12-20. The notes below record the delivered scope formerly tracked as backlog:

- **Phase 13 (T140–T146) — English math slice**: 14 English math chapters, `graph.json`, `frontier.md`, four English support pages, bilingual SUMMARY/lang-switch/metadata, zh↔en parity + English Flesch-Kincaid checks and tests, docs sync.
- **Phase 14 (T147–T150) — secondary supporting pages**: `about-hello`, `faq`, `glossary` for zh and en, navigation links, validator/tests.
- **Phase 15 (T151–T171) — five remaining Chinese paths**: Decision 19 outlines locked; `philosophy`, `society`, `life`, `common-sense`, `nature` chapters, graphs, frontiers, and support-page integration.
- **Phase 16 (T172–T186) — five remaining English paths**: English mirror chapters, graphs, frontiers, and English support-page integration with zh↔en parity.
- **Phase 17 (T187–T196) — full-book integration & gates**: full bilingual SUMMARY/README, mental_models/values/learning_path across six paths, cross-path links (SC-006), evidence audit, full-book validator/tests, final build/metrics/smoke, docs sync, editorial gates.

**Slice deferral note (historical)**: the earlier Chinese math slice deferred FR-011/SC-007, FR-005, the cross-path portions of FR-008/FR-025/SC-006, the post-launch FAQ feedback form (SC-005), and `about-hello`/`faq`/`glossary`; all are now implemented and validated in the shipped full book.

**Outlines**: T151 completed Decision 19, now the **local baseline** (8 chapters per non-math path; seven canonical model IDs). The planned post-ship target is **Decision 22** (2026-12-22): 9 chapters per non-math path (8 content + path-end review), order-5 stage review section, and per-module best-fit model evaluation; see the “Non-Math Content Reorganization” section above. The old table below is retained only as the local Decision 19 record and is superseded for future authoring.

### Superseded locked five-path outline summary (Decision 19, local baseline; superseded by Decision 22)

| Path | Order | Slug | Title | Difficulty | Anchor scene | Timeline | Cross-path targets |
|---|---|---|---|---|---|---|---|
| philosophy | 1 | `01-thinking-frameworks.md` | 思维框架：先搭架子再找答案 | foundational | 收拾乱房间 | ch2 | society/01, life/02 |
| philosophy | 2 | `02-seek-truth-from-facts.md` | 实事求是：从事实出发 | foundational | 争论店好不好吃 | ch2 | society/06, nature/05 |
| philosophy | 3 | `03-cognitive-biases.md` | 认知偏见：判断的捷径何时会出错 | intermediate | 标价与折扣 | ch1 | society/06, math/02 |
| philosophy | 4 | `04-mindware.md` | 心件：装在脑子里的工具 | intermediate | 学骑车 | ch1 | life/04, common-sense/02 |
| philosophy | 5 | `05-stoicism-control.md` | 斯多葛：分清可控与不可控 | intermediate | 堵车迟到 | ch5 | life/07, common-sense/01 |
| philosophy | 6 | `06-multi-perspective-thinking.md` | 多面共存思维：同时拿住几种视角 | advanced | 家庭争论 | ch1 | society/07, life/05 |
| philosophy | 7 | `07-scientific-method-evidence.md` | 科学方法、逻辑与证据 | advanced | 读“研究发现”新闻 | ch7 | nature/02, society/06 |
| philosophy | 8 | `08-comprehensive-review.md` | 哲学综合复习：基础、伦理与认识论 | advanced | 八问地图 | ch8 | life/08, society/08 |
| society | 1 | `01-money-from-where.md` | 货币从哪里来：从物物交换到信用 | foundational | 校园小卖部 | ch2 | philosophy/02, nature/04 |
| society | 2 | `02-debt-and-promises.md` | 债务：把未来借到今天 | foundational | 借橡皮与借条 | ch1 | philosophy/05, life/01 |
| society | 3 | `03-financial-cycles.md` | 金融周期：繁荣为什么会转向收缩 | intermediate | 班级积分兑换 | ch3 | nature/06, philosophy/03 |
| society | 4 | `04-double-entry-bookkeeping.md` | 复式记账：账平了，还会漏记吗？ | intermediate | 书摊进货后如何查漏记 | ch1 | life/04, common-sense/04 |
| society | 5 | `05-information-diffusion-history.md` | 信息传播史：从口传到网络 | intermediate | 消息传三遍 | ch5 | philosophy/07, nature/04 |
| society | 6 | `06-information-literacy.md` | 信息素养：在噪声中判断 | advanced | 家族群健康提醒 | ch1 | philosophy/03, nature/07 |
| society | 7 | `07-institutions-and-cooperation.md` | 制度与协作：社会如何解决问题 | advanced | 小组作业搭便车 | ch1 | philosophy/06, common-sense/04 |
| society | 8 | `08-comprehensive-review.md` | 社会综合复习：从交易到制度 | advanced | 因果图重画 | ch8 | philosophy/08, nature/08 |
| life | 1 | `01-abz-planning.md` | ABZ 理论：为不确定准备三种计划 | foundational | 周末出行取消 | ch2 | philosophy/01, common-sense/07 |
| life | 2 | `02-iceberg-model.md` | 冰山模型：看见水面下的部分 | foundational | 同学突然发火 | ch1 | philosophy/04, nature/01 |
| life | 3 | `03-cognitive-breakthrough.md` | 认知突围：拆掉看不见的边界 | intermediate | 学游泳怕水 | ch1 | philosophy/03, common-sense/02 |
| life | 4 | `04-after-action-review.md` | 复盘：从经历中提取知识 | intermediate | 考试失利复盘 | ch1 | society/04, common-sense/03 |
| life | 5 | `05-leadership.md` | 领导力：影响他人与承担责任 | intermediate | 小组项目负责人 | ch5 | philosophy/06, society/07 |
| life | 6 | `06-knowledge-types-and-gaps.md` | 知识类别与知识沟：知道自己知道什么 | advanced | 看菜谱与炒菜 | ch1 | common-sense/02, philosophy/07 |
| life | 7 | `07-happiness-relationships-meaning.md` | 幸福、关系与意义：生活的三个支点 | advanced | 周末时间分配 | ch1 | philosophy/05, common-sense/01 |
| life | 8 | `08-comprehensive-review.md` | 人生综合复习：把选择放回时间里 | advanced | 写给三年后的自己 | ch8 | philosophy/08, common-sense/08 |
| common-sense | 1 | `01-balanced-life.md` | 平衡生活：能量、节奏与取舍 | foundational | 一天时间安排 | ch2 | life/07, philosophy/05 |
| common-sense | 2 | `02-second-brain.md` | 第二大脑：把记忆交给系统 | foundational | 找不到上周资料 | ch1 | life/06, philosophy/04 |
| common-sense | 3 | `03-writing-to-think.md` | 写作：把想法说清楚 | intermediate | 向同学讲概念 | ch1 | life/04, society/05 |
| common-sense | 4 | `04-collaboration.md` | 小组协作：让分工可追踪 | intermediate | 小组海报改版 | ch1 | society/07, life/05 |
| common-sense | 5 | `05-authenticity.md` | 真实性：做自己与值得信赖 | intermediate | 朋友圈里的自己 | ch5 | philosophy/06, life/03 |
| common-sense | 6 | `06-tools-and-attention.md` | 信息与工具：不被工具牵着走 | advanced | 手机通知 | ch1 | society/06, nature/04 |
| common-sense | 7 | `07-life-systems.md` | 生活系统：习惯、环境与选择 | advanced | 桌上的水杯 | ch1 | life/01, nature/01 |
| common-sense | 8 | `08-comprehensive-review.md` | 生活综合复习：把方法放回日常 | advanced | 设计日常流程 | ch8 | life/08, society/08 |
| nature | 1 | `01-systems-beauty.md` | 系统之美：看见反馈回路 | foundational | 空调忽冷忽热 | ch2 | society/03, life/02 |
| nature | 2 | `02-complexity.md` | 复杂性：从局部规则到整体涌现 | foundational | 鸟群转向 | ch1 | philosophy/07, society/05 |
| nature | 3 | `03-ant-mill.md` | 蚂蚁旋涡：群体行为的陷阱 | intermediate | 蚂蚁绕圈 | ch1 | society/06, common-sense/06 |
| nature | 4 | `04-network-science.md` | 网络科学：连接决定传播 | intermediate | 班级流感传播 | ch1 | society/05, common-sense/06 |
| nature | 5 | `05-map-is-not-territory.md` | 地图不是疆域：模型与真实 | intermediate | 地铁图不能走路 | ch5 | philosophy/02, society/04 |
| nature | 6 | `06-domino-effect-physics.md` | 多米诺效应与物理基础：能量、力与临界 | advanced | 骨牌越倒越快 | ch1 | society/03, common-sense/07 |
| nature | 7 | `07-epidemics-evolution-biology.md` | 流行病、演化与生物基础：传播、选择与适应 | advanced | 班级感冒传播 | ch1 | society/06, life/06 |
| nature | 8 | `08-comprehensive-review.md` | 自然综合复习：物理、生物与复杂性 | advanced | 一张图重画 | ch8 | society/08, philosophy/08 |

## Technical Context

**Language/Version**: Python 3.11+ for validation tooling (local: 3.14.5); content in Markdown (CommonMark + mdBook extensions), YAML frontmatter, JSON knowledge graph, TOML config
**Primary Dependencies**: mdBook 0.5.4; `mdbook-katex` 0.10.0, `mdbook-mermaid` 0.17.1, `mdbook-mathpunc` 0.2.0; local `scripts/mdbook_frontmatter.py`, `scripts/mathpunc_compat.py`; PyYAML 6.0.3, jsonschema 4.x
**Storage**. Each book builds from a local `src/`, `assets/`, `theme/` and `book.toml`. The working manuscript is in `src/`. See [Project Structure](#project-structure).
**Testing**. The [verification workflow](../../../review/workflow.md) covers the candidate. Run the root build and tests separately. [Current local results](quickstart.md#edition-decision) distinguish the two editions, the published site, the offline rehearsal and the outstanding reader evidence.
**Target Platform**: Static site via GitHub Pages (`site-url` `/hello-world/`); fully offline-capable (self-hosted KaTeX 0.16.4 + local Mermaid runtime, lazy-loaded on diagram pages)
**Project Type**: Static book (mdBook) with local Python validation tooling
**Performance goals**: Static offline reading with local navigation and diagrams. Retain the existing build and validator budgets.
**Constraints**: No runtime AI service / online dependency / dynamic personalization / interactive quiz UI; all formulas pre-rendered; Chinese in formulas via KaTeX `\text{...}`; reader pages plain knowledge content (no curriculum framing); every chapter uses reconstruction elements and a static knowledge check
**Scale**: Both editions have six paths, nine guides per language, 12 graphs and 12 frontiers. The pilot has 108 chapters and the target has 118.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

Verify the plan aligns with project constitution principles:

- [x] **Cognitive Science Foundation**: All chapters reuse the proven cognitive-science structure — retrieval prompts, progressive disclosure, dual coding, spaced review (order-5 stage review + path-end comprehensive review).
- [x] **Concise First**: Math chapters keep one theme per chapter; non-math paths use 8–10-piece outlines with single-outcome chapters; weave-ins stay as sections, not bolt-on chapters.
- [x] **Plain Language**: Chapters open with everyday scenes before formalism; FR-024 prose rules and English FK ≤ 12 enforced by validator.
- [x] **Factual Integrity**: New historical/scientific material is verified before authoring; the 16c rules (hedge legends, distinguish text tradition from historical record, no unverified attributions) apply to all new paths; evidence labels woven into prose per FR-004.
- [x] **Knowledge Trap Resolution**: Every chapter names and explains ≥1 documented misconception from frontmatter; non-math outlines (T151) list per-chapter misconceptions before authoring.
- [x] **Reader Enjoyment**: Six-path narrative arcs preserve concrete scenes, callbacks, and connected plain-language prose; no textbook stiffness.
- [x] **Values Advocacy**: Reconstruction methodology and values thread model curiosity, honesty, and critical thinking; values modeled through reasoning, not preaching.
- [x] **Reconstruction Pedagogy (VIII)**: **Every chapter in every path and both languages** uses guided reconstruction; machine-enforced via 2–3 recommended (at least 2 enforced) stop-and-think blocks, insight naming, thinking-moves footer, and formula anchor lines when display formulas exist (Gate 3; T140/T192). Non-math chapters embed these within the standard template. This closes the prior math-only enforcement gap.

## Project Structure

Keep the registered inputs under `old/m1/` for reproducibility. The [two recovery copies](../../../old/README.md) have different jobs. Only the reviewed candidate website can become the next delivery.

```text
./
├── src/
│   ├── SUMMARY.md, README.md, 404.md
│   ├── zh/, en/              # 59 chapters, 6 frontiers, 9 guides per language
│   │   └── math/, philosophy/, society/, life/, craft/, nature/
│   └── images/, assets/      # local illustrations and reader dependencies
├── assets/, theme/, book.toml
├── scripts/                  # build checks and tests for this edition
├── review/, REVIEW.md        # local evidence, earlier draft, comparisons, proofs
├── legacy.json               # old pages to chapter or section destinations
├── book/                     # generated site, only after approval for publication
└── build/                    # generated local queues, comparison and exercises
old/
├── published/                # public 14-chapter Chinese math edition
└── m1/                       # registered 108 chapters, separate from the public site
tests/                        # integration checks, pilot fixtures and study arithmetic
docs/specs/001-general-knowledge/
├── spec.md, plan.md, tasks.md, data-model.md, research.md
├── contracts/                # writing, navigation and schemas
├── quickstart.md             # M1 registration, technical results and T258 decision
└── pilot/, t311/             # research material kept outside the websites
```

The 118-chapter book uses the two language trees in one mdBook. Each path has its own graph and frontier. Math has 14 chapters in each language. The others have nine, including Craft in place of Practice. Both bilingual editions have nine guides per language. Preserve older incoming links through the [navigation contract](contracts/navigation-contract.md), including links that still point to a file but now need a different heading.

## Complexity Tracking

> No Constitution Check violations — table not applicable.

## Open Research (Phase 0)

All research is consolidated in `research.md`:

- **Decision 16a** (explore agent, complete): chapter structure template — 14-key frontmatter order (`kind`/`as_of` are frontier-only), 12-heading H2 sequence, discovery-element markup formats, graph node/edge conventions.
- **Decision 16b** (explore agent, complete): validator constraints — order-5 阶段复习 gate moves to 05-similar-triangles; end-of-path gate must move from order 9 to **order 14**; hardcoded EXPECTED_CHAPTERS/EXPECTED_SUMMARY_LINKS; renumber-sensitive prose.
- **Decision 16c** (librarian agent, complete): 初三 geometry curriculum scope + verified historical accounts (Thales hedging, 商高/赵爽, 祖冲之 bounds-only) + ranked scenes + misconceptions.
- **Decision 16d** (new, 2026-12-20 clarifications): 14-chapter expansion decisions — thematic grouping, exact chapter order, placement rationale, reader-facing plain-content constraint, renumber map, research requirements for the two new thematic chapters.
- **Decision 17** (new, 2026-12-20 analyze remediation): full-book validation gates — all-chapter reconstruction gate, knowledge-check gate, cross-path gate, bilingual parity, support pages, path metadata, readability, build invariants.
- **Decision 18a/18b** (new, 2026-12-20): Chinese/English reconstruction markers for all six paths; embedding rules inside the non-math standard template.
- **Decision 20** (new, 2026-12-20 analyze pass 2): frontier `reviewed_at` freshness, readability/terminology/supporting-page/cross-refs/Mermaid-match alignments.
- **Decision 19** (T151 complete; local baseline, superseded for future authoring by Decision 22): locked five-path outlines for `philosophy`, `society`, `life`, `common-sense`, `nature` with per-path 8-chapter tables.
- **Decision 22** (new, 2026-12-22): non-math content reorganization — evaluation rubric and best-fit model rule, ownership matrix, 9-chapter outlines (8 content + review), evidence/limits guardrails, migration map, validator/test/contract impact, and source list.
- **Decision 23** (shared guides implemented): world-logic/history-of-ideas and AI-era independent-capability layer — research synthesis, two support pages, capability outcomes, practice-feedback loop, verification protocol, domain cards, taste rubric, path projects, naming deferral (D-N1), sequencing/validator impact, and sources.
- **Decision 24** (kernel implemented, pairs updated by Decision 34): minimal generative kernel (5 invariants + 1 growth/verification loop) and FR-005 pairs mapping all six edition-specific path IDs; kernel lives as H3s inside `world_logic.md`; no new page/path/rename; coverage gaps logged for future content planning.
- **Decisions 25–32** (new, 2026-12-24/25 review-sync, recorded in `research.md` by T211): the decision-gate ledger — kernel boundary absorption (microkernel framing, lossy projection, canonical vocabulary), six-path projection verification, slop-removal outcomes, devex DX review, writing-style clarify (pyramid×reconstruction, Feynman/初三, FR-037 style canon), persona/VSI five-lens + AI-proofs mechanism, and derivation-chain/zero-skip receipts with the calculus audit. The plan-side summary is the "Review-Sync Decision Gates" section above; the AI-proof/VSI source list lives in `research.md` alongside Decision 32.

Decision 34 resolves the remaining planning choices. Pilot outcomes and individual model scores require observations during implementation.

## Constitution Check — post-design re-evaluation

*Re-checked after Phase 0 research and Phase 1 design updates. All gates pass:*

- [x] **Cognitive Science Foundation**: templates unchanged; non-math standard template + embedded reconstruction elements preserve retrieval/progressive disclosure; misconception lists documented in outlines.
- [x] **Concise First**: five non-math paths use 8–10 pieces (Decision 22 target 8 content + 1 review = 9); each chapter scoped to a single learning outcome.
- [x] **Plain Language**: scenes precede formalism; Chinese FR-024 and English FK ≤ 12 gates enforced.
- [x] **Factual Integrity**: evidence status and limitations are required by FR-031/Decision 22; historical/scientific claims must be verified at authoring; frontier sources required.
- [x] **Knowledge Trap Resolution**: misconceptions documented per chapter in frontmatter and Decision 22 outlines.
- [x] **Reader Enjoyment**: six-path arcs with concrete callbacks and connected prose.
- [x] **Values Advocacy**: reconstruction methodology + values thread; seven canonical values retained.
- [x] **Reconstruction Pedagogy (VIII)**: every chapter in every path/language uses the discovery template/markers; validator-enforced in full-book mode (Gate 3).
- [x] **Audit design** covers all six paths per edition. Acceptance of individual models remains open until the signed-off evidence records exist.
- [x] **Decision 23 world-logic/independent-capability gate**: two planned support pages map the world/operating logic and independent capability; history-of-ideas guardrails, practice-feedback loops, AI-output verification/domain cards, taste rubric, path capstone projects, static-only boundary, bilingual parity, and staged sequencing after Decision 22 structure are specified; no path renames or seventh path.
- [x] **Reading map** uses the FR-005 pairs and preserves the five invariants and verification loop.
- [x] **2026-12-25 clarify round 1 — writing style (FR-021/FR-024/FR-037)**: the pyramid × reconstruction unified chapter structure (SCQA four-beat opening, two sanctioned section shapes, claim headings) preserves Reconstruction Pedagogy (VIII) — the pyramid's vertical Q&A IS 停下来想一想, and 结论先行 becomes 塔尖预告先行 (an operational "you will be able to re-derive X" promise, not a spoiler); Feynman plain-language restatement with the 初三 comprehension bar extends Plain Language (III) without a new mechanism; FR-037 keeps `spec.md` the sole style authority with `docs/style-guide.md` as a strictly derived handbook (`synced-to-spec:` stamps; any conflict = the spec wins and is a bug).
- [x] **2026-12-25 clarify round 2 — persona/VSI + AI-proofs**: the one-time five-lens red-team review (马斯克/芒格/巴菲特/爱因斯坦 + 初三 reader as the primary comprehension lens) and the four-layer acceptance chain (machine checks → editorial voice/slop/pyramid review → 初三 bar → SC-030 numeric sampling) deliver "every content has acceptance" through existing review mechanisms — no new entities; AI-proof material enters only via in-body anchor examples, frontier updates, and research notes (frontmatter `sources` + woven titles), with no per-chapter bibliographies.
- [x] **2026-12-25 clarify round 3 — derivation chain (FR-016 zero-skip)**: the zero-skip trio (fully numeric worked chain before symbolic form, named algebra moves, chain re-walk self-check) is tiered in scope (math: every display formula; non-math: the 1–2 core formulas) with an expertise-reversal relaxation for review chapters — Reconstruction Pedagogy (VIII) strengthened, not bypassed; one-time bilingual retrofit rides the Phase 22 wave as Phase 29 (calculus math/12–13 first; math/03 the in-repo exemplar); pedagogy receipts (worked-example effect, faded completion, self-explanation) recorded in research Decision 31/32.
- [x] **SC-030 protocol design** keeps the four fixed rules, single-path administration and separate transfer diagnostic in quickstart §8. The actual pilot is pending.

**Post-design recheck — PASS for design.** FR-039 requires independent retrieval and correction (I, V). The two worked outcomes share one concrete case and the existing chapter budgets (II, III, VI). SC-032 traces claims to measured outcomes and limitations (IV). Life 8 and Craft 7 expose consequences for others (VII). The authoring contract retains guided discovery and numeric-first reconstruction (VIII). These checks establish design coverage only. Pilot, model and chapter results remain unverified.

### Pre-migration reconstruction review · 2026-12-27

T303–T306 cover the corrected 108-chapter baseline. Review each prediction, evidence and independent application in [the ledger](reconstruction-review.md). T253 and T254 remain prerequisites to migration. The assembly case is an editorial exercise outside M1.

### Phase 45 · Six-domain editorial corrections

[Review and verification boundaries](current-text-review.md) apply to the current 54 bilingual pairs. Compare each chapter’s declared prerequisites with the projection of its path graph. Match each diagram by section, translated label and directed edge with type and multiplicity. Use separate checks for calculus explanation, computation and reconstruction. A solo workflow test leaves external usability open. The registered reader instrument and migration sequence remain unchanged.

## Phase 50 · Candidate teaching audit

FR-040–043 and SC-033–034 apply to the main book. Run `python3 scripts/harness.py` from the repository root. The [workflow](../../../review/workflow.md) separates frozen inputs, source review, changes to editorial records, build checks and independent outcome studies. No deployment or pilot modification.

## Phase 94 · Preserve both drafts and test the learning sequence

1. Keep the registered original, the archived early candidate and the editable candidate distinct. Trace backwards from each proposed revision as well as forwards from each source. Match by premise, argument and purpose before using a phrase match. Resolve a missing or incorrect premise in the teaching passage and its translated example, exercise, key and remediation.
2. Let the learner choose a question before a name, predict before a suggestion, then check a counterexample, make an artifact and try it with another person. Put the sign example in the learning path and the reusable sheet on the independent-capability page. Keep all six full briefs there. Use the introduction and kernel for entry and dispatch.
3. Recheck the original publication, version and contrary evidence when a source is disputed. Record the comparison and both boundaries internally. Generate reader questions and citations from those reviewed records. Use the proof replay for formal implications and counterexamples. It cannot validate a translation, observation or historical inference.
4. Run the offline harness and browser checks in [quickstart §12](quickstart.md). Keep the public baseline, pilot materials and research results unchanged. A separate bilingual audit and observed work by real readers remain necessary for the corresponding claims.

## Phases 191–197 · Reading and edition verification

Trace each path from a first question to a changed condition and a decision or artifact. Keep the domain comparisons and source limitations outside the public site. The [navigation contract](contracts/navigation-contract.md) covers alternate entrances from existing bookmarks, search, a shared link or a missing page. Exercise the built output under the production base, with delayed and interrupted index requests and with scripting disabled. Verify [both older versions](../../../old/README.md) and the candidate in clean macOS and Linux directories before recording the [edition decision](quickstart.md#edition-decision). Retain the checked web identity separately from the manuscript identity. Only the formal decision can allow publication.

Check a saved chapter URL both with and without a section identifier. For a merged chapter, compare the first visible explanation with the subject the reader saved. Where the content has split, preserve the old title and let the reader choose a topic. Check both languages and the offline copy.

## Phase 198 · Promote the approved manuscript once

Prepare the candidate as a complete root mdBook project in a temporary directory. Preserve every source byte, including the chapter metadata and illustrations. Include only the fields that supply public references and bookmarks. Recompute the manuscript identity and compare every website file. The [release procedure](quickstart.md#public-mdbook) keeps the existing build, site path and artifact name. Rehearse the change against the actual public base. Test editorial and public checkouts separately, including a held push and changes after review.

After the approved cutover, each working branch edits the same `src/` layout. Preserve release commits with Git tags. Keep the two special recovery copies local. A later change needs its own reviewed identity. The editing workspace used for migration can then be retained for reproducibility.

## Phase 199 · Main workspace

Edit `src/`, assets and theme directly at the root. Keep `review/`, `scripts/`, `REVIEW.md`, `output/` and the generated comparison material available to local editors. Read historical passages through `old/m1/`. Compare the published recovery copy independently. The [workspace checks](quickstart.md#root-promotion) do not change the formal publication record.
