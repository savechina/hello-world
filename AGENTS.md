# hello-world Development Guidelines

**synced-to-spec: 2026-12-26**

Auto-generated from all feature plans. Last updated: 2026-12-26 (spec/Phase 30 sync Session 2026-12-26; base T217 + Phase 30 T264–T269; per FR-037(d))

## Reading Chain (entry → authority)

Read in this order; later documents never override earlier ones:

1. **`AGENTS.md`** (this file) — repository entry document for contributing agents.
2. **`.specify/memory/constitution.md`** — the eight writing principles (how content must be written).
3. **`docs/specs/001-general-knowledge/spec.md`** — the sole authority for this feature, including FR-037 (style canon) and the canonical vocabulary below.
4. **`docs/style-guide.md`** — the contributor-facing style handbook; strictly DERIVED from the spec (one-way; task T216, created in parallel), carries `synced-to-spec:` stamps, and loses every conflict with the spec (a conflict is a bug).
5. **`docs/specs/001-general-knowledge/contracts/authoring-contract.md`** — operational detail (templates, frontmatter, markers, graph/frontier/supporting-page contracts).

## Constitution Reference (FR-037(d))

All content MUST follow `.specify/memory/constitution.md` (v1.1.1) — its eight principles: I Cognitive Science Foundation, II Concise First, III Plain Language, IV Factual Integrity, V Knowledge Trap Resolution, VI Reader Enjoyment, VII Values Advocacy, VIII Reconstruction Pedagogy. The three that most shape daily authoring:

- **VIII Reconstruction Pedagogy (重建式发现)**: quantitative/logical/formal content is taught by guided reconstruction — the reader discovers the pattern from a concrete scene before any formula or term is named (stop-and-think → insight naming 你刚才发现了什么 → formula as "what you just found" + anchor line → thinking-moves footer).
- **III Plain Language**: write for comprehension, not for impressing — connected explanatory paragraphs (2–5 sentences each), terms defined in-line on first use, concrete examples before abstractions, NO rigid sentence-length cap, and never performative intimacy or empty aphorisms.
- **VI Reader Enjoyment**: reading must be pleasant, not painful — smooth transitions, varied rhythm, breathing room, no walls of text; if the reader quits, nothing was taught.

The remaining principles plus Content Standards, Writing Workflow, and Governance sections live in the constitution itself; it supersedes all other writing practices for this project.

## Canonical Vocabulary (spec Session 2026-12-25)

Use the book's business language for layering; OS words are annotations only (the canonical list — anything else is annotation or colloquial):

- **世界内核 world kernel** — the five cross-cutting invariants plus the verification loop; 微内核/microkernel is only a phrasing annotation, never an architecture claim.
- **求证循环 verification loop** — frame → independent model/prediction → act/test → external feedback → internal reflection/calibration → revise → spaced re-test; executed by the reader (human-in-the-loop), not by software.
- **场景 scenario** — 向内生长 / 向外创造 / 安顿日常 (English: Self-inward / Work-outward / Life-settle), carried as the FR-033 "在哪儿用" verb-gloss field.
- **入口模式 entry modes** — 内核先行 / 地图先行 / 问题先行 / 线性 (kernel-first / map-first / problem-first / linear; FR-034) — available in both introductions and learning paths.
- **路径 path** — one of the six knowledge paths ("user-space services" is only an annotation).
- **透镜 lens** — a cross-path reading lens (e.g., the mental-models dispatch table routes questions to paths/lenses).
- **调度 dispatch** — routing a question to a path/lens; 路由 routing is a synonym annotation.

**"shell" is NOT an architecture term** — it appears in no document and must not be introduced. OS metaphors (world OS, personal OS, life system, …) are annotations only: at most one reader-facing use, with a boundary note (SC-029), and they never create paths, pages, entities, runtime systems, or complete-system claims (FR-035).

## Active Technologies
- Python 3.11+ for validation tooling (local: 3.14.5); content in Markdown (CommonMark + mdBook extensions), YAML frontmatter, JSON knowledge graphs, TOML config + mdBook 0.5.4; `mdbook-katex` 0.10.0, `mdbook-mermaid` 0.17.1, `mdbook-mathpunc` 0.2.0; local `scripts/mdbook_frontmatter.py`, `scripts/mathpunc_compat.py`; PyYAML 6.0.3, jsonschema 4.x (001-general-knowledge)
- Repository files only — bilingual content under `src/zh/` and `src/en/` (six paths × two languages), per-path `graph.json` and `frontier.md`, static SVGs under `src/images/`, built HTML in `book/` (gitignored). No database, no runtime AI service, no online dependency, no interactive quiz UI.
- mdBook 0.5.4; preprocessors `mdbook-katex` v0.10.0, `mdbook-mermaid` v0.17.1, `mdbook-mathpunc` v0.2.0; local `scripts/mdbook_frontmatter.py`, `scripts/mathpunc_compat.py`; validation deps PyYAML 6.x, jsonschema 4.x; `assets/css/reader-theme.css`, `theme/pagetoc.{css,js}`, `theme/head.hbs`, `assets/js/language-nav-core.js`, `assets/js/lang-switch.js`, `assets/js/mermaid-init.js`, `src/assets/js/mermaid.min.js`; self-hosted KaTeX CSS/fonts.

## Project Structure

```text
src/                     # mdBook content: SUMMARY.md (bilingual H1 Part Titles), README.md, zh/ and en/ six paths, support pages, images/, assets/css/fonts/, assets/js/mermaid.min.js
assets/                  # css/reader-theme.css + lang-switch.css + KaTeX CSS; js/language-nav-core.js + lang-switch.js + mermaid-init.js (lazy loader)
theme/                   # head.hbs SEO metadata; pagetoc.css + pagetoc.js (right-side page TOC >=1440px)
scripts/                 # validate_book.py (full-book validator), mdbook_frontmatter.py, mathpunc_compat.py, fix_book_urls.py
tests/                   # Python validation and reading-material tests (91 tests) + language-nav Node tests (tests/test_language_nav.mjs, 12 tests)
docs/style-guide.md      # derived contributor style handbook (T216, created in parallel; per FR-037(b))
docs/specs/001-general-knowledge/   # spec (sole authority), plan, research, data-model, contracts, quickstart, tasks
docs/designs/            # approved design doc
.agents/skills/          # Spec Kit Agent Skills: speckit-{analyze,checklist,clarify,constitution,converge,implement,plan,specify,tasks}/SKILL.md
.specify/                # Spec Kit 1.5.2.dev0 project config: constitution (memory/constitution.md), templates, scripts, feature.json
```

**Shipped state (2026-12-26)**: six knowledge paths (`math`, `philosophy`, `society`, `life`, `common-sense`, `nature`) in both `zh` and `en`; 108 chapters (math 14 per language, non-math 8 per language); 12 `graph.json` files; 12 `frontier.md` pages; nine supporting pages per language (`introduction`, `learning_path`, `world_logic`, `independent_capability`, `mental_models`, `values`, `about-hello`, `faq`, `glossary`); 10 static SVG charts; language menu + dynamic active-language TOC replacement (only the active language's TOC is in the DOM, with equivalent-page switching and nearest-path/home fallback) — multilingual navigation (Phases 18–19, T197–T210) is complete, and the world-logic / independent-capability kernel layer (Phase 25, T241–T248) plus path-end practice project blocks (Phase 30, T265) are shipped. The former Chinese math slice is the first vertical slice and is superseded by the full book.

**Open work**: `tasks.md` Phases 33–34 are complete. Exclude the 19 held pairs in research Decision 34D. T219 is the user-controlled commit, followed by the single-path SC-030 pilot (T252–T254) and, on PASS, migration (T255–T258 and T285–T302). Keep 实践 / Practice and `common-sense` until the pilot passes. The target uses 创造 / Craft and `craft`. Life owns the psychology sequence. Follow FR-038/039, Decision 34 and the active dependencies at the end of tasks.md.

## Commands

```bash
# Canonical pipeline — MANDATORY after any content edit:
#   1. Stop every live `mdbook serve` watcher FIRST. A running watcher rebuilds
#      book/ with a wrong site-url (404 base + canonical .md signature) and
#      corrupts the output (observed twice, 2026-12-25).
#   2. Run python3 scripts/sync_reading_times.py after chapter prose edits.
#   3. Always finish with this sequence:
#        mdbook build → python3 scripts/fix_book_urls.py → python3 scripts/validate_book.py
mdbook build                             # build static HTML into book/
python3 scripts/fix_book_urls.py         # rewrite canonical/OG .md URLs and per-language metadata
python3 scripts/validate_book.py         # full-book content + graph + frontier + frontmatter + parity + readability + built-HTML validation
mdbook serve                             # local preview ONLY (does NOT run fix_book_urls.py; stop it before content edits — see warning above)
mdbook-mermaid install .                 # copy Mermaid JS locally (offline)
python3 -m unittest discover -s tests -v # Python validation and reading-material tests (91 tests)
node --test tests/test_language_nav.mjs  # language detection / route resolution / TOC replacement model (12 tests, no npm deps)
python3 -m pip install --user pyyaml jsonschema   # validation dependencies
```

## Code Style

Markdown (CommonMark + mdBook extensions), YAML frontmatter, JSON knowledge graphs, TOML config, Python 3.11+ validation tooling. The style canon is FR-037: normative source is this repo's spec (FR-016/FR-024/SC-019 + reference models), delivered to contributors through `docs/style-guide.md` (derived handbook; where it and the spec disagree, the spec wins). Operational detail — chapter templates, frontmatter fields, natural plain-language prose/voice rules, reconstruction markers, graph/frontier requirements, supporting-page contract — is in `docs/specs/001-general-knowledge/contracts/authoring-contract.md`. The old Chinese ≤20-character sentence cap is retired; write connected explanatory paragraphs, avoid staccato fragments, performative intimacy, and empty slogans. Reader-facing pages must not include curriculum/textbook/alignment references.

## Recent Changes
- 2026-12-26 review: synchronized the design and six-path contracts, corrected bilingual examples across nine chapter pairs, and separated SC-008 estimates from SC-030 observations. Current suites include 91 Python and 12 Node tests.
- Phase 32 Phase-26 review remediation (2026-12-26): T275 reconciled stale counters/labels (81 Python + 12 Node at Phase 32; historical baselines labeled); T276 added the third required `world_logic.md` H3 to contract v2.10; T277 fixed attribution/off-by-one/source defects (Reynolds/Potts/Bialek, van Leeuwen/Sun scaling, FCIC 2011, math/03 idealization); T278 removed unsupported evidence boilerplate and Taleb-on-Graunt overclaim; T279 fixed model-tag/boundary integrity (life/02, society/03, common-sense/07); T280 added 初三 term glosses and walkthroughs; T281 completed decision/reconstruction loops; T282 cleaned duplicate prompts, units, overloaded paragraphs, and projection wording.
- Phase 31 Hamming methodology intake (2026-12-26): T270 named representation shifts in math/04, math/08, nature/04, nature/05 + one linked kernel-check item (34 total; 7 misjudgments); T271 added prepared-mind/failure narratives in six chapter pairs + world_logic threads; T272 added three retrieval hooks to all six stage self-tests and learning_path checkpoints; T273 extended independent_capability with worth-solving, model/simulation validity + internal redundancy, and measurement caution; T274 reviewed Decision 33 dispositions and added the label rules to contract §8.5/style-guide §7.2.
- Phase 30 Convergence (2026-12-26): T264 recorded the SC-008 one-time tiered reading-time re-baseline (non-math ≤12 min, math ≤20 min; 108 measured-reading-time advisories retired); T265 added compact `路径实践项目` / `Path Practice Project` blocks to all 12 path-end review chapters and project checklists to `learning_path.md`; T266 recorded the canonical Content Ownership Map + SC-029 PASS verdict (research Decision 33); T267 added the gated path-project heading check (+3 tests); T268 extended `about-hello.md` zh/en with the four-level progression and six-path/nine-support-page framing; T269 reconciled stale status labels. Verification: validator `OK — 0 errors, 0 warnings (advisory)`, 81 Python + 12 Node tests green.
- Hamming methodology intake (2026-12-26): spec Session 2026-12-26 absorbs 《The Art of Doing Science and Engineering》 (Richard Hamming) into existing FRs with zero new paths/pages/frontmatter/machine gates — representation-shift as a named thinking move (FR-016), prepared-mind + instructive-failure history narratives (FR-021/FR-032(d)), three retrieval hooks (FR-029), model/simulation validity + internal redundancy checks + worth-solving problem framing (FR-033), fundamentals admission test (durable + derivable; FR-035). Downstream stamps refreshed to 2026-12-26; Phase 31 (T270–T274) queued in tasks.md.
- Phase 21 validator error contract & advisory layer (2026-12-26): file:line + `→ fix:` hints on the hottest checks, single verdict line (`OK — 0 errors, N warnings (advisory)` / `FAIL — N errors, M warnings`), documented exit codes 0/1/2, `--verbose`, crash-safety wrapper, ERROR/WARN prefixes aligned across `validate_book.py` / `fix_book_urls.py` / `mathpunc_compat.py`; six advisory/guard checks landed (T223 measured reading time, T224 unlisted-markdown, T225 Part-label uniqueness/consistency, T226 pyramid advisory subset, T227 model-tag linkage, T228 `synced-to-spec:` freshness guard); break-it-on-purpose worked example in quickstart §4.5; tests grew 65→81 since that Phase 21 baseline (44→65 at Phase 21 itself; 81 now); recorded Phase 21 baseline `OK — 0 errors, 392 warnings (advisory)` (historical — the quantified Phases 22–24/29 editorial backlog before the SC-008 one-time re-baseline; current baseline after Phase 30 is `OK — 0 errors, 0 warnings (advisory)`). T220–T229 complete.
- AI-slop removal round (2026-12-25): bilingual audit of 139 content files; kept the signature voice (reconstruction让我们 guidance, 仁言曰 teacher's voice, plain colloquial prose, self-question/answer); removed journey/puzzle aphorisms, template leakage (math/14 "前八篇", 11 spots), AI-vocabulary tics, and 18 orphan English slug stubs; recorded the canonical-rebuild pipeline discipline (stop serve-watchers, always build → fix_book_urls → validate).
- Three clarify rounds (2026-12-25): **writing style / pyramid** — pyramid × reconstruction unified chapter structure (SCQA opening, two sanctioned section shapes, claim headings, Feynman plain-voice restatement of every taught term); **derivation chain / zero-skip** — FR-016 zero-skipped-step rule (numeric-first worked chains before symbolic form, named algebra moves, chain re-walk self-checks; math chapters every display formula, non-math core formulas only, expertise-reversal relaxation for review chapters); **style canon FR-037** — spec as sole authority plus derived `docs/style-guide.md` handbook with `synced-to-spec:` stamps, and FR-037(d) mandating this document's constitution reference and reading chain.
- tasks.md regenerated (2026-12-25): Phases 20–29 (T211–T263) opened as the consolidated review queue (CEO/Eng/Devex/slop/style/derivation rounds) with the D11 implement order; Phases 1–19 (T001–T210) remain complete.
- Multilingual navigation (2026-12-20): shipped language menu (`assets/js/lang-switch.js` + `assets/js/language-nav-core.js`), dynamic active-language TOC replacement compatible with mdBook 0.5 (`#mdbook-sidebar` / `mdbook-sidebar-scrollbox`), exact → nearest-path → home fallback, root-page language selection, and `tests/test_language_nav.mjs` (12 Node tests); validator now checks language-nav assets and built homes (44 Python tests). Phases 18–19 (T197–T210) complete.
- Full-book completion (2026-12-20): shipped 108 chapters across six paths in Chinese and English, 12 graphs, 12 frontiers, seven support pages per language, bilingual SUMMARY/lang-switch/per-language metadata, full-book validator + 41 tests, clean build/validate (0 warnings), readability metrics (Chinese FR-024: mean 27.8 chars, <=12 16.9%, >60 4.7%; English FK: 54/54 chapters pass <=12, mean 8.5).
- T151 locked five-path outlines in `research.md` Decision 19 and `plan.md`; Phases 13–17 (T140–T196) complete.
- Earlier: Chinese math vertical slice expanded to 14 chapters, 10 SVGs, 41 nodes / 49 edges, 32 tests; spec-kit migrated to `.agents/skills`; `TODOS.md` retired and migrated into `tasks.md` Phases 13–17.

<!-- MANUAL ADDITIONS START -->
<!-- MANUAL ADDITIONS END -->
