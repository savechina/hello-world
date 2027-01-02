# hello-world Development Guidelines

**synced-to-spec: 2027-01-01**

Last synchronized with the feature specification on 2026-12-30, Phases 191–199, FR-037(d).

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

For every teaching chapter, separate the guided replay from a changed case readers can solve without seeing the method. Check the key, a likely error and a retry in both languages (FR-016(d), SC-019).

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
src/                     # One editable book, 59 chapter pairs, 12 graphs and 12 frontiers
book.toml, assets/, theme/  # Active mdBook configuration, language menu, search and reading tools
scripts/                 # Book checks, migration comparisons, local harness and release tools
tests/                   # Integration tests and M1 validator fixtures
review/, REVIEW.md       # Editorial evidence and practice materials, local only
legacy.json              # Bookmarks for moved or renamed pages
old/published/           # Recovery copy of the previous 14-chapter Chinese mathematics site
old/m1/                  # Frozen registered 108 chapters, independent of src/
book/                    # Generated reader website
build/, output/          # Local review pages, worklists and print material
docs/specs/001-general-knowledge/   # Feature authority, contracts, evidence and release decision
.github/workflows/book.yml  # Single mdBook build and GitHub Pages workflow
```

Edit the 118-chapter bilingual Craft edition in [src/](src/). Work on a branch in this layout. The former candidate directory was retired. Use [the archives](old/README.md) for comparisons and recovery. Neither M1 nor the previously hosted book may be revised to match current output.

Use the [three manuscript comparison](review/reading/README.md), [six domain comparisons](review/domains.md) and [review workflow](review/workflow.md) under FR-041–043. T253–254 need paired M1 observations. T346, T350, T354, T358 and T371 require independent review. Keep study instruments, scoring and records local. Follow [the publication record](docs/specs/001-general-knowledge/quickstart.md#edition-decision) and [public handoff](docs/specs/001-general-knowledge/quickstart.md#public-mdbook). Public sources contain only reader reference fields. PRs and manual actions only verify.

## Commands

Stop live `mdbook serve` watchers before rebuilding. They can overwrite the production base and URL corrections. Use the root working directory.

```bash
python3 scripts/sync_reading_times.py  # after chapter edits
mdbook build
python3 scripts/fix_book_urls.py
python3 scripts/validate_book.py
python3 scripts/harness.py             # local evidence checks, 516 tests, build and routes
python3 -m unittest discover -s tests  # archive, pilot and project tests
node --test tests/test_language_nav.mjs
node scripts/test_reader.cjs           # browser checks with Playwright and Chromium
python3 scripts/audit_baseline.py      # archived M1, 54 pairs
python3 scripts/audit_baseline.py --target  # root edition, 59 pairs
python3 scripts/editions.py verify
python3 scripts/editions.py rehearse
python3 scripts/editions.py publication
python3 -m http.server 3000 --bind 127.0.0.1 --directory book
```

## Code Style

Markdown (CommonMark + mdBook extensions), YAML frontmatter, JSON knowledge graphs, TOML config, Python 3.11+ validation tooling. The style canon is FR-037: normative source is this repo's spec (FR-016/FR-024/SC-019 + reference models), delivered to contributors through `docs/style-guide.md` (derived handbook; where it and the spec disagree, the spec wins). Operational detail — chapter templates, frontmatter fields, natural plain-language prose/voice rules, reconstruction markers, graph/frontier requirements, supporting-page contract — is in `docs/specs/001-general-knowledge/contracts/authoring-contract.md`. The old Chinese ≤20-character sentence cap is retired; write connected explanatory paragraphs, avoid staccato fragments, performative intimacy, and empty slogans. Reader-facing pages must not include curriculum/textbook/alignment references.

## Recent Changes
- 2027-01-02 review remediation (Phase 211): applied the P2 fixes from the parallel T354/T358/T371 audits (zh math/01 hypothesis wording, Huygens source page, en society/07 mental-model name, en math/12 header notation, philosophy/06 term pair, craft/08 reason recording); registered the original-revision and early-change ledger rows; model-tag fixes M1–M8 deferred. Verification: validator 0/0, harness green, 160 Python + 17 Node tests.
- [Phase 208](docs/specs/001-general-knowledge/quickstart.md#phase-208) supersedes Phase 206 studio and equipment findings. Four rendered first views checked, 532 scripts tests, 159 tests and 17 Node navigation tests passed. Local rehearsal only. T258 HOLD.
- Phase 206 local audit remediation and verification (2027-01-01): T918, T925, T926, T932, T936, T938, T940–T942 and T944–T947 completed the parser-fixture, optional-retry cards, theatre/equipment projects, uncertainty cues, contextual re-review and verification-record repairs. `scripts/test_applications.py` 11 tests OK; `scripts/test_phase206.py` 13 tests OK (64 exercise negative fixtures plus studio/theatre/equipment projects); [voice-review.md](docs/specs/001-general-knowledge/voice-review.md) links first attempts, hidden feedback, retries and negative checks for all 50 chapter pairs + 14 cards and re-reviews all 75 contextual units. Final checks: clean `mdbook build` → URL fix (151 files) → validator `OK — 0 errors, 0 warnings (advisory)`; `check_reading --complete --refresh-queues` 33,322 blocks / 69 original pairs / 74 candidate pairs / 16,087 candidate blocks / 6,329 original blocks; `check_evidence` 726 external records; `harness.py` 532 script tests; `tests` suite 157 tests; Node 17 language-nav tests and route check (1,380 redirects, 256 links, 2,850 search results, 2 TOCs, 10 boundary links); `editions.py verify` manuscript `5b1f53efaa5781ca35a661a11f68e16a8459b220a7f10c5512c634741e2640bc`; `editions.py rehearse` matched 375-file site `0c861e2084b962ce63697ac70cd3d070631491e5ad2a0b57dc309a0aa5afe346`; `editions.py publication` returned `publish=false` under T258 HOLD / SC-030 PENDING; 59 pair/12 graph/12 frontier/9 support inventory preserved. External tasks T253/T254/T258/T311/T314/T346/T350/T354/T358/T371 remain open.
- [Phase 206](docs/specs/001-general-knowledge/tasks.md#phase-206) reopened 13 local tasks after the bilingual content review; all 13 are now complete and recorded in [Phase 206 verification](docs/specs/001-general-knowledge/quickstart.md#phase-206--post-edit-verification-2027-01-01). The following Phase 204/205 results are historical.
- Phase 204/205 local audit remediation and verification (2027-01-01): T918, T924–T926, T936, T938–T947 completed the studio-handoff, shared-equipment, prompt/voice, parser-fixture, data-model and review-record repairs; [voice-review.md](docs/specs/001-general-knowledge/voice-review.md) indexes all 50 chapter prompt pairs, 14 practice cards and 75 T947 contextual units. Final checks: clean `mdbook build` → URL fix (151 files) → validator `OK — 0 errors, 0 warnings (advisory)`; `check_reading --complete --refresh-queues` 33,314 blocks / 69 original pairs / 74 candidate pairs / 16,079 candidate blocks / 6,329 original blocks; `check_evidence` 726 external records; `harness.py` 518 Python tests; `tests` suite 157 tests; Node 17 language-nav tests and route check (1,380 redirects, 256 links, 2,850 search results, 2 TOCs, 10 boundary links); `editions.py verify` manuscript `975bbcbad307f5bf9ea8f4f221ad0649a0f57f0a9531b8dd23af1ed8eb4f609e`; `editions.py rehearse` matched 375-file site `a401aedd352203fc4d980b4b649021df41b2990d38734c984ef23adabdaec4ae`; `editions.py publication` returned `publish=false` under T258 HOLD / SC-030 PENDING; 59 pair/12 graph/12 frontier/9 support inventory preserved. External tasks T253/T254/T258/T311/T314/T346/T350/T354/T358/T371 remain open.
- Phase 203 route/review verification (2027-01-01): T923–T938 completed the spec's Math → Philosophy → Nature → Society → Life → Craft route, bilingual transitions and shared-equipment Craft option, route/navigation tests, rendered T914–T917 checks, tracked-file exposure handling, refreshed editorial ledgers and verification records. Final checks: `check_reading --complete --refresh-queues` 33,320 blocks segmented / 69 original + 74 candidate pairs / 16,085 candidate blocks / 6,329 original blocks; `check_evidence` 726 records; validator `OK — 0 errors, 0 warnings (advisory)` after URL normalization of 151 HTML files; `harness.py` 516 Python tests passed; `tests` suite 157 Python tests passed; Node 17 language-nav tests and route check (1,380 redirects, 256 links, 2,850 search results, 2 TOCs, 10 boundary links) passed; 59 pair/12 graph/12 frontier/9 support-page inventory preserved with no graph IDs or anchors lost. `editions.py rehearse` matched the 375-file site; `editions.py publication` returned `publish=false` under T258 HOLD / SC-030 PENDING; recorded candidate manuscript/site identifiers are stale and must not be treated as approval. T253/T254/T258/T311/T314/T346/T350/T354/T358/T371 remain open.
- 2026-12-26 review: synchronized the design and six-path contracts, corrected bilingual examples across nine chapter pairs, and separated SC-008 estimates from SC-030 observations. At that revision the suites included 91 Python and 12 Node tests.
- Phase 32 Phase-26 review remediation (2026-12-26): T275 reconciled stale counters/labels (81 Python + 12 Node at Phase 32; historical baselines labeled); T276 added the third required `world_logic.md` H3 to contract v2.10; T277 fixed attribution/off-by-one/source defects (Reynolds/Potts/Bialek, van Leeuwen/Sun scaling, FCIC 2011, math/03 idealization); T278 removed unsupported evidence boilerplate and Taleb-on-Graunt overclaim; T279 fixed model-tag/boundary integrity (life/02, society/03, common-sense/07); T280 added 初三 term glosses and walkthroughs; T281 completed decision/reconstruction loops; T282 cleaned duplicate prompts, units, overloaded paragraphs, and projection wording.
- Phase 31 Hamming methodology intake (2026-12-26): T270 named representation shifts in math/04, math/08, nature/04, nature/05 + one linked kernel-check item (34 total; 7 misjudgments); T271 added prepared-mind/failure narratives in six chapter pairs + world_logic threads; T272 added three retrieval hooks to all six stage self-tests and learning_path checkpoints; T273 extended independent_capability with worth-solving, model/simulation validity + internal redundancy, and measurement caution; T274 reviewed Decision 33 dispositions and added the label rules to contract §8.5/style-guide §7.2.
- Phase 30 Convergence (2026-12-26): T264 recorded the SC-008 one-time tiered reading-time re-baseline (non-math ≤12 min, math ≤20 min; 108 measured-reading-time advisories retired); T265 added compact `路径实践项目` / `Path Practice Project` blocks to all 12 path-end review chapters and project checklists to `learning_path.md`; T266 recorded the canonical Content Ownership Map + SC-029 PASS verdict (research Decision 33); T267 added the gated path-project heading check (+3 tests); T268 extended `about-hello.md` zh/en with the four-level progression and six-path/nine-support-page framing; T269 reconciled stale status labels. Verification: validator `OK — 0 errors, 0 warnings (advisory)`, 81 Python + 12 Node tests green.
- Hamming methodology intake (2026-12-26): spec Session 2026-12-26 absorbs 《The Art of Doing Science and Engineering》 (Richard Hamming) into existing FRs with zero new paths/pages/frontmatter/machine gates — representation-shift as a named thinking move (FR-016), prepared-mind + instructive-failure history narratives (FR-021/FR-032(d)), three retrieval hooks (FR-029), model/simulation validity + internal redundancy checks + worth-solving problem framing (FR-033), fundamentals admission test (durable + derivable; FR-035). Downstream stamps refreshed to 2026-12-26; Phase 31 (T270–T274) queued in tasks.md.
- Phase 21 validator error contract & advisory layer (2026-12-26): file:line + `→ fix:` hints on the hottest checks, single verdict line (`OK — 0 errors, N warnings (advisory)` / `FAIL — N errors, M warnings`), documented exit codes 0/1/2, `--verbose`, crash-safety wrapper, ERROR/WARN prefixes aligned across `validate_book.py` / `fix_book_urls.py` / `mathpunc_compat.py`; six advisory/guard checks landed (T223 measured reading time, T224 unlisted-markdown, T225 Part-label uniqueness/consistency, T226 pyramid advisory subset, T227 model-tag linkage, T228 `synced-to-spec:` freshness guard); break-it-on-purpose worked example in quickstart §4.5; tests grew 65→81 since that Phase 21 baseline (44→65 at Phase 21 itself; 81 now); recorded Phase 21 baseline `OK — 0 errors, 392 warnings (advisory)` (historical — the quantified Phases 22–24/29 editorial backlog before the SC-008 one-time re-baseline; current baseline after Phase 30 is `OK — 0 errors, 0 warnings (advisory)`). T220–T229 complete.
- AI-slop removal round (2026-12-25): bilingual audit of 139 content files; kept the signature voice (reconstruction让我们 guidance, 仁言曰 teacher's voice, plain colloquial prose, self-question/answer); removed journey/puzzle aphorisms, template leakage (math/14 "前八篇", 11 spots), AI-vocabulary tics, and 18 orphan English slug stubs; recorded the canonical-rebuild pipeline discipline (stop serve-watchers, always build → fix_book_urls → validate).
- Three clarify rounds (2026-12-25): **writing style / pyramid** — pyramid × reconstruction unified chapter structure (SCQA opening, two sanctioned section shapes, claim headings, Feynman plain-voice restatement of every taught term); **derivation chain / zero-skip** — FR-016 zero-skipped-step rule (numeric-first worked chains before symbolic form, named algebra moves, chain re-walk self-checks; math chapters every display formula, non-math core formulas only, expertise-reversal relaxation for review chapters); **style canon FR-037** — spec as sole authority plus derived `docs/style-guide.md` handbook with `synced-to-spec:` stamps, and FR-037(d) mandating this document's constitution reference and reading chain.
- tasks.md regenerated (2026-12-25): Phases 20–29 (T211–T263) opened as the consolidated review queue (CEO/Eng/Devex/slop/style/derivation rounds) with the D11 implement order; Phases 1–19 (T001–T210) remain complete.
- Multilingual navigation (2026-12-20): shipped language menu (`assets/js/lang-switch.js` + `assets/js/language-nav-core.js`), dynamic active-language TOC replacement compatible with mdBook 0.5 (`#mdbook-sidebar` / `mdbook-sidebar-scrollbox`), exact → nearest-path → home fallback, root-page language selection, and `tests/test_language_nav.mjs` (12 Node tests); validator now checks language-nav assets and built homes (44 Python tests). Phases 18–19 (T197–T210) complete.
- Full-book completion (2026-12-20): prepared 108 chapters locally across six paths in Chinese and English, 12 graphs, 12 frontiers, seven support pages per language, bilingual SUMMARY/lang-switch/per-language metadata, full-book validator + 41 tests, clean build/validate (0 warnings), readability metrics (Chinese FR-024: mean 27.8 chars, <=12 16.9%, >60 4.7%; English FK: 54/54 chapters pass <=12, mean 8.5).
- T151 locked five-path outlines in `research.md` Decision 19 and `plan.md`; Phases 13–17 (T140–T196) complete.
- Earlier: Chinese math vertical slice expanded to 14 chapters, 10 SVGs, 41 nodes / 49 edges, 32 tests; spec-kit migrated to `.agents/skills`; `TODOS.md` retired and migrated into `tasks.md` Phases 13–17.

<!-- MANUAL ADDITIONS START -->
The 2027-01-01 spec sets the target linear route to Math → Philosophy → Nature → Society → Life → Craft. T934–T938 cover implementation and verification. Keep every path independently accessible.

**Edition scope (T490, Phase 199).** Use the root `src/` for all book edits. The registered edition is frozen under `old/m1/`. Use the pinned inventory for [comparisons](review/math-context.md). No trial instruments or private reviewer judgments may enter the website or public Git history.
During every prose review follow [SC-019 bilingual voice review](docs/specs/001-general-knowledge/spec.md#recurring-bilingual-voice-review) and style-guide §4. Check for filler, literal translations and leaked answers before closing editorial tasks.
<!-- MANUAL ADDITIONS END -->
