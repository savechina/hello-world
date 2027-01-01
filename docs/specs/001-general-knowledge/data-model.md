# Data Model — Hello World General Knowledge Book

**Feature**: `001-general-knowledge` | **Date**: 2026-12-20 (baseline) / 2026-12-22 (Decision 22 plan) / 2026-12-25 (T213 sync) / 2027-01-01 (T943 sync) | **Spec**: [spec.md](./spec.md)

**Freshness**: `synced-to-spec: 2027-01-01` (matches spec.md `Updated` date; stamp format codified in §5)

This is a content/static-site project (no database). The data model covers the file layout, YAML frontmatter, per-path knowledge graphs, frontier metadata, supporting pages, and editorial module evaluation that must stay machine-readable (FR-014, FR-027, SC-010, SC-022).

**Frozen M1 pilot baseline (108-chapter edition)**: `old/m1/` preserves the registered 54 pairs (108 chapters: math 14 per language; philosophy, society, life, common-sense and nature 8 per language), 12 `graph.json` files, 12 `frontier.md` pages, nine supporting pages per language and 10 static SVG charts. The pilot keeps the `common-sense` path ID in place of `craft`, along with its historical file order, instruments and scores. It is the SC-030 baseline and is not edited with the active manuscript.

**Active 118-chapter manuscript (59 pairs per language)**: the root `src/` tree implements math 14 per language and nine chapters in each of the five other paths (eight content modules plus one order-9 comprehensive review), for 118 chapters across both languages (59 pairs). The active path ID is `craft`; `common-sense` remains only in the frozen M1 pilot. The active reading order is Math → Philosophy → Nature → Society → Life → Craft, with direct entry to every path. Nine supporting pages exist per language, including `world_logic.md` and `independent_capability.md`. The 2026-12-22 non-math reorganization described as planned in earlier revisions is implemented here; no new chapter frontmatter fields are added, and model vocabulary expands through per-path `graph.json` `mental_model` nodes and `mental_models.md`.

**Edition identity (2026-12-30).** The public archive records a Git revision, a map of source inputs, a map of site files and the published heading IDs. The M1 archive records its registered manuscript revision and build inputs. The [publication record](quickstart.md#edition-decision) distinguishes the M1 manuscript, candidate manuscript and complete candidate site. A theme change may affect only the last of these. A matching identity says nothing about independent evidence.

**Current shared guides**: Both editions include nine supporting pages per language, including `world_logic.md` and `independent_capability.md`.

**Reading map**: FR-005 pairs Math/Philosophy, Nature/Society and Life/Craft. A pair is a navigation aid with no prerequisite edge; the active linear route is Math → Philosophy → Nature → Society → Life → Craft.


## Main workspace · 2026-12-30

The 59-pair edition has moved to the main `src/` tree. Use `old/m1/` for the frozen registered 54-pair pilot and `old/published/` for the earlier public site. Preserve the M1 instruments and scores. The workspace move and active six-path route change no learner outcome or release decision. Earlier references to a separate candidate describe the migration workspace before 2026-12-30.


## 1. File and Directory Model

### Paths, Languages, and Artifact Types

| Concept | Values / Path | Notes |
|---|---|---|
| Language (`lang`) | `zh`, `en` (extensible) | First two; add without redesign (FR-011) |
| Knowledge path (`path`) | `math`, `philosophy`, `nature`, `society`, `life`, `craft` in the active 118-chapter manuscript; the frozen M1 pilot uses `common-sense` in place of `craft` | Never mix pilot and active IDs within one edition (FR-005/FR-038) |
| Chapter file | `src/<lang>/<path>/<NN>-<slug>.md` | `NN` two-digit order; `slug` kebab-case ASCII |
| Path knowledge graph | `src/<lang>/<path>/graph.json` | FR-027; canonical JSON (spec allows `.yml`) |
| Frontier page | `src/<lang>/<path>/frontier.md` | FR-028; path companion (not counted in the chapter budget) |
| Supporting pages | `src/<lang>/{about-hello,introduction,learning_path,faq,glossary,mental_models,values,world_logic,independent_capability}.md` (9 per language in both the active manuscript and frozen M1) | Per-language; `mental_models`/`values` for FR-025/FR-030; `world_logic`/`independent_capability` for FR-032/FR-033 |
| Images | `src/images/<slug>.svg` / `.png` | Referenced relatively from chapters |
| TOC | `src/SUMMARY.md` | Per-language sections; ordered links |
| Self-hosted runtime assets | `assets/css/...`, `assets/js/...`, `src/assets/js/mermaid.min.js`, `theme/pagetoc.*`, `theme/head.hbs` | reader theme, page TOC, SEO head, lazy Mermaid init/runtime, lang-switch; KaTeX CSS in `assets/css/`, KaTeX fonts in `src/assets/css/fonts/`; Mermaid runtime copied from `src/assets/js/` |

### Directory tree (active manuscript)

```text
src/
├── SUMMARY.md
├── README.md
├── en/
│   ├── about-hello.md
│   ├── introduction.md
│   ├── learning_path.md
│   ├── faq.md
│   ├── glossary.md
│   ├── mental_models.md
│   ├── values.md
│   ├── world_logic.md
│   ├── independent_capability.md
│   ├── math/
│   │   ├── graph.json
│   │   ├── frontier.md
│   │   └── 01-<slug>.md ... 14-<slug>.md      # 13 content + 1 comprehensive self-check (14-chapter scope clarified 2026-12-20: 相似 05, 勾股 06, 圆 07, 旋转与投影 08, 二次 10; 反比例织入 11; 锐角三角函数织入 06)
│   ├── philosophy/{graph.json, frontier.md, 01-<slug>.md ... 09-<slug>.md}   # 8 content + order-9 review
│   ├── society/{graph.json, frontier.md, 01-<slug>.md ... 09-<slug>.md}
│   ├── life/{graph.json, frontier.md, 01-<slug>.md ... 09-<slug>.md}
│   ├── craft/{graph.json, frontier.md, 01-<slug>.md ... 09-<slug>.md}  # active path; frozen M1 uses common-sense/
│   └── nature/{graph.json, frontier.md, 01-<slug>.md ... 09-<slug>.md}
├── zh/                                            # mirror of en layout
└── images/
```

The frozen M1 archive mirrors this layout under `old/m1/src/{zh,en}/` with eight chapters in each non-math path (`common-sense` replaces `craft`) and the historical instruments; its directory tree is not a template for active edits.

## 2. Entities

### KnowledgePath

| Field | Type | Required | Rules |
|---|---|---|---|
| `id` | string | yes | One of the six active IDs in §1. Active manuscript uses `craft`; frozen M1 pilot uses `common-sense`. Never mix pilot and active IDs. |
| `title` | string | yes | Display name (e.g., 数学 / Mathematics) |
| `chapters` | ordered list | yes | Active manuscript: math 14, each other path 9 (8 content + order-9 review), 59 per language; frozen M1 exception: math 14, each other path 8, 54 per language / 108 total. Includes the path-end comprehensive review where separate (FR-005, FR-015, FR-031). |
| `difficulty_range` | enum set | derived | Min/max difficulty of chapters |
| `has_timeline` | boolean | derived | ≥1 historical timeline per path (SC-003) |
| `has_mid_review` | boolean | derived | Mid-path stage review at end of `order: 5` chapter (FR-023) |
| `has_path_end_review` | boolean | derived | Comprehensive review/self-check at path end (FR-023): active non-math order 9, math order 14; frozen M1 non-math exception order 8 |
| `graph_file` | path | yes | `src/<lang>/<path>/graph.json` (FR-027) |
| `frontier_page` | path | yes | `src/<lang>/<path>/frontier.md` (FR-028) |
| `mastery_loop` | structure | yes | Assessment points + criteria + remediation routing + progress checklist (FR-029) |

**Identity**: `(lang, path_id)` unique within an edition. **Relationships**: 1 path → active 14 math or 9 non-math chapters (frozen M1 exception: 8 non-math) + 1 graph + 1 frontier page; chapters may cross-reference chapters in other paths (FR-008).

### Chapter (KnowledgePiece)

| Field | Type | Required | Rules |
|---|---|---|---|
| `title` | string | yes | Frontmatter `title` |
| `path` | enum | yes | Matches directory |
| `lang` | enum | yes | Matches directory |
| `difficulty` | enum | yes | `foundational` / `intermediate` / `advanced` (FR-013) |
| `order` | integer 1–99 | yes | Matches `NN` filename prefix; unique within `(lang, path)`. Active manuscript: math 1–14, non-math 1–9 (order 9 = comprehensive review); frozen M1 pilot exception: non-math 1–8. |
| `misconceptions` | string[] | yes | At least 1 (FR-007) |
| `sources` | string[] | yes | At least 1 credible source; every substantive claim traceable (FR-004) |
| `prerequisites` | string[] | yes | Relative links to prior chapters; empty `[]` for a path's first chapter (FR-022) |
| `estimated_read_minutes` | positive integer, rounded up per language | yes | Consistent with SC-008/SC-017; demoted to a display hint only (T213) — SC-008 compliance is measured from actual body length at the `ReadingTimeConstants` below, never from this value |
| `concepts` | string[] | yes | ≥1 IDs resolving to `concept` nodes in the path graph (FR-027) |
| `assessment_points` | string[] | yes | ≥1 IDs resolving to `assessment_point` nodes in the path graph (FR-027/FR-029) |
| `models` | string[] | yes | ≥1 mental-model IDs/names; listed in `mental_models.md` (FR-025) |
| `values` | string[] | yes | ≥1 canonical values slug (FR-030): `rationality`, `integrity`, `curiosity`, `empathy`, `critical-thinking`, `long-termism`, `prudence` |
| `cross_refs` | string[] | optional | Optional metadata for related chapter links; every chapter MUST still include explicit body links to ≥2 chapters in different paths (FR-008/SC-006); when present, entries MUST resolve |
| `self_check` | boolean | required true for `math` | Math chapter ends with "自己重新发明" self-check (FR-017); other paths end with static knowledge check (FR-020) |
| `evidentiary_labels` | in body | yes | Claims labeled as established fact / scientific theory / hypothesis / debunked pseudoscience (FR-004); Chinese canonical terms `已确立的事实` / `科学理论` / `假说` / `被证伪的伪科学` |
| `recall_hook` | in body | yes | Short recall/review prompt referencing an earlier chapter (SC-014) |
| `template_sections` | in body | yes | Sections required by FR-021 (standard or math-specific template) |
| `knowledge_check` | in body | yes | Static non-graded retrieval prompt with optional `<details>` reference (FR-020) |

**Identity**: `(lang, path, order)` unique. **Ordering**: ascending `order` within a path. **Size**: readable within its SC-008 reading-time tier (non-math ≤ 12 minutes; math ≤ 20 minutes after the 2026-12-26 one-time re-baseline), validated from actual body length at the language reading-speed constants (`ReadingTimeConstants` below); `estimated_read_minutes` must match the text and index and is not sufficient evidence for the SC-008 tier promise.
**Review rule**: the chapter with `order: 5` (closest midpoint) includes a `## 阶段复习` section with collapsible core points and comprehensive self-check (FR-023). In the active manuscript the final chapter is a path-end comprehensive review/self-check (math `order: 14`; every non-math path `order: 9`, covering chapters 1–8), matching `validate_book.py` (`final_order = 14 if math else 9`) and covering 59 chapters per language. The frozen M1 pilot exception keeps non-math final reviews at `order: 8` (54 per language) and must not be mixed with the active order. The order-5 chapter may be a content chapter carrying the stage-review section; it is the last content module of the first half, covering chapters 1–5 in the stage review.

### ReadingTimeConstants (SC-008; measured reading time)

- **Fields**: `zh_chars_per_minute` ≈ **350** zh characters per minute; `en_words_per_minute` ≈ **200** English words per minute — both provisional values [estimated: 成人默读常规值] written into `scripts/validate_book.py` per the Session 2026-12-24 reading-speed Q&A; layered SC-008 ceilings after the 2026-12-26 re-baseline: `non_math_ceiling_min` = **12** and `math_ceiling_min` = **20** (T264).
- **Rules**: Divide the measured body length by the language speed, round up to at least one minute and synchronize metadata, chapter and index. Check the prose budget separately from observed reading time. For SC-030 use actual elapsed minutes per reader per chapter and the applicable tier cap.
- **Re-baseline clause (SC-008)**: if applying the constants shows the shipped baseline widely exceeds 5 minutes per chapter, the threshold is formally re-baselined ONCE (layered durations or a new threshold) with the rationale recorded — a one-time calibration required before the SC-030 pilot; thresholds are fixed afterward and not re-declarable. **Exercised 2026-12-26 (T264)**: measured baseline all 108 chapters exceeded 5.0 min (zh median 7.7 / max 14.1, en median 9.0 / max 19.7); re-baselined to non-math ≤ 12 min and math ≤ 20 min; thresholds now frozen.
- **Relationship**: consumed by the measured-reading-time validator check (T223, live 2026-12-26) and the kernel-page D3 budget gate (§5 rule 29); not a frontmatter field.

### KnowledgeGraph (`graph.json`)

| Field | Type | Required | Rules |
|---|---|---|---|
| `path` | enum | yes | Matches directory path |
| `lang` | enum | yes | Matches language directory |
| `nodes` | GraphNode[] | yes | ≥1; IDs unique; every node's `chapter` file exists |
| `edges` | GraphEdge[] | yes | Endpoints must exist; `prerequisite` edges acyclic; `cross_path` targets another path graph |
| `updated` | date string | optional | ISO date of last graph revision |

### GraphNode

| Field | Type | Required | Rules |
|---|---|---|---|
| `id` | string | yes | Unique within graph; referenced by chapter `concepts`/`assessment_points` |
| `type` | enum | yes | `concept` \| `mental_model` \| `assessment_point` |
| `label` | string | yes | Human-readable name |
| `chapter` | string | yes | File name (e.g., `01-probability-intuition.md`) |
| `criteria` | string | required and nonblank for `assessment_point` | For `assessment_point`: mastery criterion (explain/re-derive/example), distinct from the worked comparison; `scripts/check_reconstruction.py` requires nonblank `criteria` and `criteria != worked_case`, and `scripts/test_discovery_integrity.py` rejects blank criteria. |
| `worked_case` | string | optional | Application case plus worked answer for non-math `assessment_point` nodes. `scripts/check_reconstruction.py` compares it to the first-attempt case and hidden key after stripping one permitted closing instruction; `scripts/test_reader.cjs` excludes it from the printed map. Keep `criteria` as the separate mastery criterion. |
| `description` | string | optional | Plain-language note |

### GraphEdge

| Field | Type | Required | Rules |
|---|---|---|---|
| `source` | string | yes | Node ID |
| `target` | string | yes | Node ID (same graph) or cross-path node reference |
| `type` | enum | yes | `prerequisite` \| `related` \| `cross_path` |
| `target_path` | enum | required for `cross_path` | Target path id (e.g., `society`) |

### FrontierPerspective (`frontier.md`)

| Field | Type | Required | Rules |
|---|---|---|---|
| `title` | string | yes | Page title |
| `path` | enum | yes | Matches directory |
| `lang` | enum | yes | Matches language |
| `kind` | const | yes | `"frontier"` |
| `as_of` | ISO date | yes | Information date; >12 months old requires `reviewed_at` (≤12 months old) or `historical: true` |
| `reviewed_at` | ISO date | conditional | Date of the most recent freshness review; required when `as_of` is >12 months old and `historical` is not true |
| `sources` | string[] | yes | ≥1 source |
| `historical` | boolean | optional | Set `true` when explicitly labeled historical |
| `frontier_questions` | in body | yes | 2–3 questions, each with consensus/dispute boundary + strongest arguments (FR-028) |
| `industry_progress` | in body | yes | Latest industry/practice progress per question |
| `expert_learning` | in body | yes | How experts learn/judge (methods/habits/signals) |

### AssessmentPoint

- **Fields**: `id`, `label`, `chapter`, `criteria` (explain in own words / re-derive / example), optional `prerequisite_ids`.
- **Rules**: ≥1 per chapter; listed in frontmatter `assessment_points` and graph node `type: assessment_point`; used in stage self-test and remediation (FR-029).

### MasteryLoop

- **Fields**: `assessment_points` (from chapters/graph), `mastery_criteria` (stage and path-end reviews), `remediation_routing` (mapping unmet criteria → prerequisite chapters via `prerequisite` edges), `progress_checklist` (static Markdown checkboxes in `learning_path.md` per path).
- **Rules**: Static only; no runtime/AI tracking (FR-029, SC-021/SC-024).

### MentalModel

- **Fields**: `id`, `name`, `short_definition`, optional `examples`, `chapter_refs`, optional `inversion` and `checklist` notes; Decision 22 documentation also records **value claim / best-fit scope**, **evidence status** (strong/moderate/contested/normative-practical), **limitations/failure modes**, and **named alternative** in `mental_models.md` (editorial; not a new frontmatter field).
- **Rules**: All chapter `models` values appear in `mental_models.md` (FR-025/SC-020); page covers cross-path latticework (path-derived + classic Poor Charlie's Almanack models). Each model ID used in a chapter must resolve to a `type: "mental_model"` node in that path's graph; if a model is reused across paths, each path graph that annotates it must contain the node and graphs must keep zh/en ID parity. Primary models must pass the five-part model test and be a model, not a metaphor; see `research.md` Decision 22.

### ModuleValueClaim (editorial, Decisions 22 and 34)

- **Fields**: `path`, `order`, `slug`, `value_claim`, `primary_model_id`, `secondary_model_ids`, `named_alternative`, `evidence_status` (`strong`/`moderate`/`contested`/`normative-practical`), `scope_limits`, `failure_mode`, `disposition` (`keep`/`reshape`/`merge`/`move`/`retire`/`new`), optional `notes`.
- **Rules**: One row per content chapter in each language and edition. Apply §8 to all six paths. Require a named rival, weighted score ≥20/27 with no zero and all five model tests. Keep records outside chapter metadata.
- **Relationship**: Resolves to a `Chapter` by `(path, order, slug)` and to a `MentalModel` by `primary_model_id`/`secondary_model_ids`; migration dispositions in Decisions 22e and 34.

### WorldLogicLensMap (editorial; Decision 23)

- **Fields**: `layers` (physical/energy, living/ecological, mind/behavior, social/institutional, formal/modeled), `mechanisms` (feedback/systems, energy/constraints, evolution/selection, incentives/trade-offs, information/uncertainty, networks/scale, emergence/complexity, learning/verification), `kernel` (five invariants: constraints/flows; causality/feedback; variation/selection; agency/strategic interaction; information/models/meaning; plus one growth/verification loop; FR-005 pairs for the active edition), `path_lenses` (path id, central question, what it explains, evidence style, blind spots, path/concept links), `history_of_ideas_threads` (problem, prior answer, turning point, rival, present consensus/debate, selection criteria, omissions, non-Western/global thread), `reading_paths`, `further_reading`, `limits_and_position`.
- **Rules**: lives at `src/<lang>/world_logic.md`; multi-lens reading map, not a grand unified theory or seventh path; no graph/frontier/sequence; path links by path/concept/anchors, never fragile chapter numbers; each mechanism has evidence status, scope/limits/failure mode, rival/contested framing; no fixed canon, whig/presentism/first-discoverer myth, or worldview preaching; path independence preserved; zh/en required H2 skeleton mirrors contract §2.8.

### CapabilityFramework (editorial; Decision 23)

- **Fields**: `outcomes` (8 observable outcomes mapped to sections/self-checks), `practice_feedback_loop` (question/prediction → action → external feedback with solitary fallbacks → internal reflection → revised model → spaced re-test), `verification_protocol`, `domain_cards` (math proof, science experiment, social/causal + historical/factual claims, philosophy argument, life/common-sense decision, engineering/CPU design), `taste_rubric` (validity gate + depth/simplicity/robustness/evidence/fit/framing/originality; exemplar comparison; no weighted score), `templates` (predictions/confidence, error log, verification checklist, project sheet), `limits_safety`.
- **Rules**: lives at `src/<lang>/independent_capability.md`; static Markdown/printable checklists only; no runtime AI/interactive quiz/scoring; AI cases carry status/date labels and never promise instant expert verification; protocol includes provenance/citation checks, independent reproduction, verifiable-vs-unfalsifiable/value distinction, stop/escalation rules, appropriate reliance, never model-as-ground-truth; taste is diagnostic/domain-specific, not contrarian preference; zh/en H2 skeleton mirrors contract §2.8.

### PathPracticeProject (editorial; Decision 23)

- **Fields**: `path`, `project_title`, `goal`, `deliverable`, `constraints`, `success_criteria`, `external_feedback_sources`, `internal_reflection`, `timebox`, `ai_use_rule`, `safety_privacy`, `anchor` to full brief in `independent_capability.md`.
- **Rules**: one project per path per language; full brief/template lives on `independent_capability.md` (six-path H3 section); final review chapter contains only a compact `## 路径实践项目` / `## Path Practice Project` block before closing check; `learning_path.md` lists project/checkpoint links; projects are offline-doable with solitary fallbacks; must not push chapters over their SC-008 tier/readability budgets; added after Decision 22’s 9-chapter/final-order-9 structure (or same wave), never authored against the 8-chapter baseline.

### PracticeFeedbackPrompt (editorial; Decision 23)

- **Fields**: `prediction_or_action` (independent-first), `external_feedback_signal` (person/data/test/benchmark/primary source; fallback), `internal_feedback_signal` (confusion/confidence/emotion/effort; signal not truth), `revise_and_retest`.
- **Rules**: embedded inside existing `## 实践应用` / `## Practical Takeaway` (do not rename heading or add a competing math practice block); compact, connected prose; new/reshaped content modules required first; baseline backlog tracked; no new frontmatter fields or interactive scoring; never substitute for existing reconstruction markers (`停下来想一想`, insight naming, thinking-moves footer) or knowledge check.

### ValuesTheme

- **Fields**: `slug` (`rationality`, `integrity`, `curiosity`, `empathy`, `critical-thinking`, `long-termism`, `prudence`), `display_name`, `description`, `cases`, `reflection_prompts`.
- **Rules**: Every chapter has ≥1 `values` entry from the canonical list; `values.md` summarizes themes with cases and prompts; values modeled not preached (FR-030/SC-025, FR-009).

### Concept

- **Fields**: `name`, `explanation` (plain language), `evidentiary_status` (enum: established fact / scientific theory / hypothesis / debunked pseudoscience), optional `related_concepts`, graph `id`.
- **Rules**: explain before abstract definitions; define technical terms inline on first use.
- **Relationship**: belongs to a chapter; may link to concepts in other chapters/paths (graph `related`/`cross_path` edges).

### Misconception

- **Fields**: `statement` (common wrong belief), `why_it_feels_right`, `correct_model`, `why_wrong`.
- **Rules**: ≥1 per chapter; matches frontmatter `misconceptions`.
- **Relationship**: attached to chapter.

### Source

- **Fields**: `citation` (title/author + URL/DOI or bibliographic reference), optional `supports` (claim/concept reference).
- **Rules**: ≥1 per chapter in frontmatter `sources`; data charts cite their data source in the caption; no unsourced substantive claims (FR-004, Constitution IV).
- **Relationship**: belongs to a chapter or frontier page.

### LearningLevel

- **Enum**: `level` takes `foundational` | `intermediate` | `advanced`.
- **Mapping**: supports future 小学 → 大学 tiers (FR-013); `math` path anchors at 初三 baseline (content starts at Grade 9 and builds upward).

### Formula

- **Fields**: `delimiter` (`$...$` inline / `$$...$$` display), `latex_source`, optional `caption`.
- **Rules**: rendered at build time by `mdbook-katex`; no raw delimiters in built HTML (SC-012); Chinese text uses `\text{...}`; `mdbook-mathpunc` guards punctuation.
- **Relationship**: embedded in chapter body.

### ChartDiagram

- **Fields**: `kind` (`static-image` | `mermaid`), `source_path` (for images) or `mermaid_source` (code block), `alt_text` (accessibility), optional `data_source` (for data charts).
- **Rules**: non-interactive (FR-019); static images in `src/images/`; Mermaid source stays in Markdown (SC-013).

### KnowledgeCheck / SelfCheck

- **Fields**: `kind` (`chapter` | `review` | `path-end`), `prompt`, `reference_points` or `answer_guidance` (intuition-based, no formula recall for math).
- **Rules**: required at end of every chapter (FR-020; math uses FR-017 "自己重新发明"); mid-path and path-end reviews include comprehensive self-checks (FR-023).

### StyleGuide (`docs/style-guide.md`; FR-037)

- **Fields**: `content` — the six style sources consolidated in one readable handbook, no assembly required: the 《烧掉数学书》 reconstruction kernel (FR-016), the 《穷查理宝典》 dialogue-friendly tone, the blog's 仁言曰 teacher's voice and five-part pattern, the Feynman plain-language restatement rule (FR-024), the slop red-lines / signature-voice boundary (SC-019), and the plain-voice jargon budget (FR-024); `structure_rules` — the pyramid × reconstruction unified chapter structure in contributor terms (SCQA opening, the two sanctioned section shapes, claim headings; FR-021); `examples` — do/don't examples drawn directly from the 2026-12-25 slop-removal receipts; `worked_examples` — Feynman restatement worked examples with the 初三 comprehension bar (FR-024); `stamp` — a `synced-to-spec: YYYY-MM-DD` line per the §5 freshness stamp format.
- **Rules**: strictly DERIVED from `spec.md`, never the reverse — the normative source is the union of FR-016, FR-024, SC-019, the three reference models (《穷查理宝典》, 《烧掉数学书》, the blog), and the Session 2026-12-25 clarify records (FR-037(a)); written for the primary contributor persona, an AI agent author under human supervision (FR-037(c)); where the handbook and the spec disagree, the spec wins and the disagreement is treated as a bug (FR-037(b)); regenerates with each downstream sync; not a reader-facing page and not a chapter frontmatter field.
- **Relationship**: sits in the entry-document reading chain `AGENTS.md` → constitution (`.specify/memory/constitution.md`) → `spec.md` (incl. FR-037) → `docs/style-guide.md` → `contracts/authoring-contract.md` (FR-037(d)).

## 3. Frontmatter Example (YAML)

```yaml
---
title: "概率：从'感觉'到'数数'"
path: math
lang: zh
difficulty: foundational
order: 1
misconceptions:
  - "连续五次开奖出现正面，下一次更可能出反面"
sources:
  - "Grinstead & Snell, Introduction to Probability (https://math.dartmouth.edu/~prob/prob/prob.pdf)"
prerequisites: []
estimated_read_minutes: 4
concepts: [probability-basics]
assessment_points: [explain-gamblers-fallacy]
models: [probabilistic-thinking]
values: [rationality, integrity]
cross_refs:
  - ../../society/01-money-from-where.md
self_check: true
---
```

Validation is defined by `contracts/chapter-frontmatter.schema.json`.

## 4. Graph Example (`src/zh/math/graph.json`)

```json
{
  "path": "math",
  "lang": "zh",
  "updated": "2026-12-19",
  "nodes": [
    {"id": "probability-basics", "type": "concept", "label": "概率基础", "chapter": "01-probability-intuition.md"},
    {"id": "probabilistic-thinking", "type": "mental_model", "label": "概率思维", "chapter": "01-probability-intuition.md"},
    {"id": "explain-gamblers-fallacy", "type": "assessment_point", "label": "解释赌徒谬误", "chapter": "01-probability-intuition.md", "criteria": "用自己的话解释为何独立事件不会'补偿'"}
  ],
  "edges": [
    {"source": "probability-basics", "target": "exponential-growth", "type": "prerequisite"},
    {"source": "probabilistic-thinking", "target": "expected-value", "type": "related"}
  ]
}
```

Validation is defined by `contracts/graph.schema.json`; frontier metadata by `contracts/frontier-frontmatter.schema.json`.

## 5. Validation Rules (from requirements)

1. Chapter frontmatter validates against `contracts/chapter-frontmatter.schema.json`.
2. `path` and `lang` match directory placement.
3. `order` matches the `NN` filename prefix and is unique within `(lang, path)`.
4. `misconceptions`, `sources`, `concepts`, `assessment_points`, `models`, `values` each have ≥1 entry (FR-004/007/025/027/030).
5. `prerequisites` entries resolve to existing chapters; first chapter may be empty (FR-022).
6. Validate the positive whole-minute estimate in all three locations under FR-022 and SC-017. The SC-008 prose budget uses unrounded counts. A successful estimate check cannot establish SC-030.
7. `math` chapters have `self_check: true`; every chapter ends with a knowledge-check section (FR-017/020/SC-015); `math` path has a path-end comprehensive self-check (FR-017/SC-011).
8. Every chapter has ≥1 evidentiary label and one misconception explanation (FR-004/SC-004).
9. Required chapter-template sections per path type (FR-021/SC-016); every chapter (all paths, both languages) contains the reconstruction discovery elements (2–3 recommended, at least 2 enforced stop-and-think blocks, insight naming, thinking-moves footer, formula anchor line when display formulas exist) and cognitive-load/voice checks (FR-016/FR-024/SC-019).
10. Every chapter includes a recall/review hook; every path has mid-path (order 5) and path-end comprehensive reviews (FR-023/SC-014/SC-018).
11. Formula delimiters `$...$` / `$$...$$` balanced; `math` chapters use ≥1 formula/chart; other paths optional (FR-018/019); images resolve; local links resolve.
12. `graph.json` validates against `contracts/graph.schema.json`; node IDs unique; every chapter's `concepts`/`assessment_points` resolve to nodes in the same path graph; every node's `chapter` exists; prerequisite edges acyclic; `cross_path` edges point to existing nodes in target path graph; the path-level rendered Mermaid graph matches `graph.json` nodes/edges (FR-027/SC-022).
13. `frontier.md` validates against `contracts/frontier-frontmatter.schema.json`; required sections present (2–3 frontier questions + industry progress + expert learning); `sources` ≥1; `as_of` present; if `as_of` older than 12 months, `reviewed_at` (≤12 months old) or `historical: true` MUST be present (FR-028/SC-023).
14. Mastery loop artifacts exist per path: assessment points, mastery criteria, remediation routing to valid prerequisites, static progress checklist in `learning_path.md` (FR-029/SC-024).
15. `mental_models.md` maps all distinct `models` values used in chapters across six paths; `values.md` summarizes canonical values themes; every chapter has ≥1 `values` entry (FR-025/FR-030/SC-020/SC-025).
16. `mental_models.md`/`values.md` include cross-path connections/inversion checklists and reflection prompts respectively; `values` modeled through reasoning, not preaching (FR-009/SC-025).
17. `SUMMARY.md` lists all chapters, review pages, frontier pages, and supporting pages per language in order.
18. Editorial review confirms SC-014 (standalone paths, values, recall), SC-019 (voice), SC-024 (mastery routing), SC-025 (values modeling).
19. Every chapter includes explicit body links to ≥2 chapters in different knowledge paths (FR-008/SC-006); `cross_refs` frontmatter is optional metadata and, when present, MUST resolve; graph `cross_path` edges are optional metadata and MUST resolve when present. `zh`/`en` mirror slugs, order, difficulty, prerequisites, graph node/edge IDs, frontier structure, and support-page sets (FR-011/SC-007).
20. Supporting pages per language: baseline seven pages exist; `about-hello` has required H2 sections; FAQ has labeled feedback link/placeholder; glossary has canonical evidence-term headings/anchors and links; zh/en support-page parity (contract §2.8; T150).
21. **Decision 22 (planned)**: each non-math path has 9 chapters (8 content + order-9 comprehensive review), with the order-5 content chapter carrying the stage-review section; every content module has a Decision 34 `ModuleValueClaim` row; primary model resolves to a same-path `mental_model` graph node and `mental_models.md` entry; no new frontmatter fields; zh/en slugs/order/titles/graph IDs/frontier structure/support pages mirror. Validator structural constants must be updated (`NON_MATH_CHAPTERS`, non-math `final_order = 9`); existing baseline parity defects (English Chinese anchors, CJK leaks, SUMMARY title drift, nature frontier `historical` consistency) must be zero before handoff.
22. **Decision 23 (shipped)**: nine supporting pages per language (adds `world_logic.md`, `independent_capability.md`); required H2 skeletons, links, and printable checklist markers exist in both languages; no seventh path, no path rename (D-N1), no new chapter files/frontmatter fields; every path-end review contains the compact project block before closing check; new/reshaped practical-takeaway sections contain the practice-feedback prompt; full protocols/briefs/templates live on `independent_capability.md`; static/printable only; no orphan/unlisted markdown under `src/<lang>/` (stale `src/en/natural-world/`, `src/en/self-life/` removed); validator support-page set/SUMMARY exact order/tests/route tests updated together; Decision 22 structural update precedes or co-ships with path-end project authoring. Editorial gates confirm no worldview preaching, history-of-ideas/no-canon guardrails, evidence/status labels, appropriate reliance, no overclaims, and path independence.
23. **Reading map**: Keep the kernel and derivation sections. Map each path exactly once in the FR-005 pairs at migration. Alternative lens names stay in research.
24. **Unlisted markdown (T224, live 2026-12-26)**: no `.md` file under `src/` exists that is neither listed in `SUMMARY.md` nor a canonical page/directory artifact — an orphan-recurrence guard (the 18 title-only English slug stubs were deleted 2026-12-25; fixtures in `tests/test_validate_book.py`).
25. **Label uniqueness and consistency (T225, live 2026-12-26)**: zh/en Part display labels are pairwise distinct within each language (R1 collision 生活 vs 人生), and the labels used in `src/README.md`, `src/<lang>/introduction.md`, and `src/<lang>/learning_path.md` match the validator's `PART_LABELS` / `SUMMARY.md` Part titles (R1 pre-pilot fix touches ~10 label surfaces).
26. **Pyramid advisory subset (T226, live 2026-12-26)**: warning-level, advisory machine-check subset of FR-021(d) — chapter-opening operational apex preview present (你会学到什么 capability-promise pattern, "读完你能自己重新推导出 X"), a heading-claim pattern report (headings state claims, never bare category words), and a suspicious-first-sentence report (question/transition/scene-clause openers in argument sections); section grouping and dialogue quality remain editorial semantic review.
27. **Model-tag↔body linkage report (T227, live 2026-12-26)**: heuristic warning when a frontmatter `models` tag has no anchor (English model ID or zh model name) anywhere in the chapter body (receipt: 40 chapters / 58 tags unanchored, 2026-12-25 six-path verification; 42 strong / 16 weak heuristic hits); resolved by the teach-or-untag editorial pass (T239), not by auto-editing.
28. **Zero-skip heuristic (planned, T262)**: in `math` chapters, display formulas containing lim/Σ/derivative/integral notation must have a numeric antecedent earlier in the same section — a 3+ element sequence with 10× spacing (e.g., Δx = 0.1/0.01/0.001) or a digit-bearing arithmetic chain; derivation-verb self-check answers must contain ≥1 digit — advisory warnings per the FR-016 verification split (machine heuristic + editorial semantic review).
29. **Kernel-page D3 budgets (planned)**: `world_logic.md` ≤4,500 zh chars / ≤3,000 en words; `independent_capability.md` ≤7,000 zh chars / ≤4,500 en words; each path project brief ≤300 en words (2026-12-24 D3 re-derivation from the mandated-content inventory; the old 3,000/2,000 and 4,000/2,600 caps are void) — checked by the validator from actual body length at the `ReadingTimeConstants` (SC-029/FR-035).
30. **Freshness stamps (T228, live 2026-12-26)**: every carrier document listed in the freshness stamp format below carries a `synced-to-spec: YYYY-MM-DD` line whose date matches spec.md's `Updated` date; missing or stale stamps fail with a fix hint.

31. **Hamming methodology editorial rules (Session 2026-12-26)**: representation-shift naming (FR-016), prepared-mind/failure history narratives (FR-021/FR-032(d)), three retrieval hooks (FR-029(b)), model/simulation validity + internal redundancy checks and worth-solving problem framing (FR-033), and the fundamentals admission test recorded in the Content Ownership Map (FR-035) are editorial rules — no new frontmatter field, entity, schema, or validator gate.

### Freshness stamp format (T228, live 2026-12-26)

Every downstream document derived from `spec.md` carries a single stamp line of the form:

```text
synced-to-spec: YYYY-MM-DD
```

- **Date value**: equals the `Updated` date on spec.md's header (currently `2026-12-26`).
- **Carriers (T228)**: `AGENTS.md`, `contracts/authoring-contract.md`, `quickstart.md`, `tasks.md`, and `docs/style-guide.md`. This document (`data-model.md`) also carries the stamp as a downstream artifact (T213), though it is not a T228 carrier.
- **Validator check (T228, live 2026-12-26)**: verifies stamp presence and date match with spec.md's `Updated` date on each carrier, emitting a fix hint when the stamp is missing or stale; stamps are refreshed with each downstream sync (the T216 style-guide and T217 AGENTS.md artifacts feed the first run).
- **Derivation direction**: downstream docs derive from spec.md; the stamp records which spec revision they reflect, so a stale stamp means the document has not been re-synced (FR-037(b)).

## 6. Content Lifecycle

```text
Outline → Draft → Review (factual + readability + cognitive template) → Revise → Validate (mdbook build + script) → Frontier freshness review
```

A piece is "done" only after validation passes (constitution Writing Workflow step 5) and the editorial gates (sources traceable, recall hook present, values modeled, path independently readable). No draft markers or placeholders may ship. Frontier pages are re-reviewed when `as_of` exceeds 12 months; stale pages must be refreshed, carry `reviewed_at` ≤12 months old, or be marked `historical: true`.

## 7. Language Navigation Model (2026-12-20)

This model covers the reader-facing multilingual navigation clarified in FR-011/SC-007/US6. It is static/client-side: no database, no server route table, no online service.

### Language

- **Fields**: `code` (`zh`, `en`; extensible), `label` (native name, e.g., `简体中文`, `English`), `shortLabel` (`中文`, `EN`), `htmlLang` (`zh-CN`, `en`), `homePath` (`zh/introduction.html`, `en/introduction.html`), `tocPrefix` (`zh/`, `en/`).
- **Rules**: Every supported language MUST have one `introduction.md`/built `introduction.html` home and a language section in `SUMMARY.md`; adding a language MUST only require adding content + a registry entry, without redesigning the build.
- **Relationship**: A `Language` owns its `SUMMARY.md` sections, pages, graph/frontier files, and language home.

### LanguageRoute

- **Fields**: `currentLang` (`zh` | `en` | `root`), `targetLang` (`zh` | `en`), `currentRelativePath` (path below the language prefix), `targetPath`, `resolution` (`exact` | `nearest-in-path` | `home`), optional `query`.
- **Rules**: `exact` when the equivalent target path exists in the target language TOC; otherwise `nearest-in-path` chooses the target-language page in the same knowledge path with the smallest absolute difference in numeric chapter order (tie → lower order; non-numbered path page → first available page in that path); otherwise `home` is the target language's `introduction.html` (or first target-language TOC entry). Root/bilingual page → target `home`. Localized heading hashes are dropped on switch; query strings are preserved when present.
- **Relationship**: Computed at click time from the current URL and the full route index captured before TOC replacement.

### LanguageMenuState

- **Fields**: `languages` (ordered list of `Language`), `activeCode` (`zh` | `en` | `null` for root), `open` (boolean), `items` (menu links with `aria-current` on active).
- **Rules**: Menu lists every supported language with native labels; active language marked with `aria-current`; root has no active marker; keyboard/pointer accessible; Escape closes and returns focus to the trigger; no third-party library or online dependency.

### TocReplacementRule

- **Fields**: `activeLang`, `neutralEntries` (root overview `index.html`), `fullTocSnapshot` (original rendered `<ol class="chapter">`), `routeIndex` (all language routes captured before replacement), `removedLanguages` (all supported languages except `activeLang`), `preservedState` (active link, `path_to_root` hrefs, `scrollTop`, `.on-this-page` rows, fold handlers).
- **Rules**: On a language page, the sidebar DOM MUST be replaced with a new `<ol class="chapter">` containing only the neutral root overview and the active language's Part Titles and chapter/supporting-page links. Other-language nodes MUST be removed from the DOM, not merely hidden. Active-language page entries and mdBook's dynamic `.header-item` page-heading entries MUST remain/be restored. Replacement MUST run after mdBook 0.5's `mdbook-sidebar-scrollbox` inserts the TOC and MUST NOT depend on legacy `#sidebar`; it MUST reinitialize `.active`, `.chapter-fold-toggle` handlers, scroll position, and existing `.on-this-page` rows (or leave them for mdBook's `DOMContentLoaded` handler when not yet inserted). On the root page, keep the full bilingual TOC.
- **Relationship**: Consumes `SUMMARY.md`/built `toc-*.js` output; captures `routeIndex` for `LanguageRoute`; independent of `theme/pagetoc.js` (right-side page TOC, which follows the active page's headings).

### Validation rules

1. Every supported language has a source `introduction.md` and built `introduction.html` home, and a language section in `SUMMARY.md`.
2. Built HTML links the language-navigation script/CSS; the script integrates with mdBook 0.5 `#mdbook-sidebar` / `mdbook-sidebar-scrollbox` (no legacy `#sidebar` dependency).
3. TOC replacement removes every other-language `.part-title` and chapter/supporting-page node from the DOM on language pages while keeping the root overview and active-language entries; root page keeps both languages.
4. Language menu includes all registry languages with native labels; active language is marked; root has no active marker; keyboard/focus contract holds.
5. Route resolution follows exact → nearest-in-path → home using the full route index; root → target home; missing target pages never produce a dead link.
6. Replacement preserves/reinitializes mdBook active link, fold toggles, scroll position, and on-this-page headers; no duplicate handlers on repeated runs.
7. No runtime dependency/CDN is added; search-index language filtering, preference persistence, and server redirects remain out of scope.

### Out of scope (deferred)

- Filtering mdBook's global search index by language.
- Remembering the last chosen language across visits (`localStorage`/cookie).
- Server-side redirects or separate per-language builds.
- Authoring additional language content beyond `zh`/`en`.

## 8. Edition and evidence records (editorial, FR-031/038/039)

These are review records in research.md and quickstart.md. No new frontmatter, graph fields or persistent reader data are required.

| Record | Key and relationships | Required evidence and constraints |
|---|---|---|
| Edition | `revision`, `language`, `stage` (pilot or target), `chapters` | Frozen pilot (`old/m1/`): 54 per language = 48 content + 6 reviews, non-math order 8, `common-sense`. Active target manuscript (`src/`): 59 per language = 53 content + 6 reviews, non-math order 9, `craft`. Each chapter has exactly one counterpart by edition, path and order; never mix editions. |
| ModuleValueClaim extension | edition, chapter, model, primary teaching location | Seven integers 0–3 in Decision 22a order. Sum plus C2 and C3. Include distinguishing case, rival prediction, source, failure condition and five test results. One owner per mechanism per language. |
| Review | edition, path, final chapter | Referenced models, unfamiliar task, expected reasoning, remediation and project. No new primary model or value score. |
| Evidence check | FR-039 row, language, passage, claim | Source, population, design, measured outcome, competing interpretation, limits, contrary findings, new question, answer and graph criterion. Link the paired record across languages. |
| Project trial | `path`, `question`, `output`, `observation`, `revision`, `criterion`, `trial_type`, `retest` | Life records a prediction, observation and changed choice. Craft records v1, criterion, `trial_type` (`user` or `independent`), observation, justified v2 and retest. A paper-only rehearsal stays labelled paper rehearsal and is not counted as an observed user or independent trial; keep personal notes with the reader. |
| Legacy route | language, old URL, optional fragment | One primary current destination and zero or more secondary links. No loops, chains, cross-language jumps or duplicate owners. |

### Editorial field names

Use these names to refer to the records above. They describe editorial observations and do not change published schemas.

- Edition — `revision`, `language`, `stage` (pilot or target), `chapters`. Pilot is the frozen M1 108-chapter archive (54 chapters/language); target is the active 118-chapter manuscript (59 chapters/language).
- ModuleValueClaim — `edition`, `owner`, `scores`, `rival_case`, `source`, `checks`, `verdict`, in addition to §2.
- Review — `edition`, `path`, `chapter`, `models`, `transfer_task`, `reasoning`, `remediation`, `project`.
- EvidenceCheck — `row`, `language`, `passage`, `claim`, `source`, `population`, `design`, `outcome`, `alternative`, `limits`, `contrary_findings`, `question`, `answer`, `criterion`, `counterpart`.
- ProjectTrial — `path`, `question`, `output`, `observation`, `revision`, `criterion`, `trial_type`, `retest`. `trial_type` is `user` or `independent`; a paper rehearsal remains a separate labelled rehearsal rather than an observed trial. Apply the path-specific requirements above.
- LegacyRoute — `language`, `old_url`, optional `fragment`, `destination`, `secondary_links`.

**Transitions.** A model candidate moves from proposed to compared to accepted only after evidence and tests pass. A failure returns it to revision or records retirement and a successor. A frozen pilot remains pending with incomplete observations. Failure returns to remediation. Only a recorded SC-030 pass permits replacing the baseline. A target candidate reaches release after bilingual audit, route checks and validation. Preserve the previous edition for rollback.

## 9. Candidate traceability · FR-041–043

These records live in [review](../../../review/). No reader profile or new chapter metadata is required.

| Record | Identity and meaning | Check |
|---|---|---|
| Source edition | Frozen registered `old/m1/` 108-chapter/54-pair tree, `early.json` snapshot, or active root `src/` 118-chapter/59-pair manuscript, page, language | Reject a missing page, changed archive or single-language omission. Keep the frozen M1 pilot distinct from the active manuscript and from the earlier migration estimate; never treat a pilot gap (non-math order 8) as an active-manuscript gap (non-math order 9). |
| Argument | Bilingual group ID, original start lines or edition-specific block ranges, conditions, decision, boundary, successors or earlier locations | Check the ranges against each language. Many-to-many links permit moves, splits and merges. Absence of a source is explicit. |
| Wording search | An original block, literal match on the routed page, search class and optional alternatives | Recompute with each comparison. Keep the editorial destination, reason and extra locations available even when a sentence search returns no hit. The counts overlap with the editorial classifications. |
| Excerpt | Edition, language, page, block, character span, text and links to groups and evidence | Reassemble exactly, preserving diagrams, calculations and table rows. Independent judgment stays open. A single span may contain several propositions. |
| Citation | Original bibliography position, work, scope, disposition, destination, evidence IDs, reason | Reused wording and a reused citation do not establish that the claim follows. Preserve changed-edition notes. |
| Evidence | Stable ID, source, URL, Chinese and English anchors and limits, check, boundary, `reader.kind` and two question/answer pairs | Bind each anchor and its limit to the same passage. Compare the per-page digests after reviewing source and contrary findings. |
| Practice | Language, chapter, initial attempt, changed problem, separate keys and editorial attempt | Check the problem and answer together, preserve the visible inputs and withhold the solution until requested. Editorial attempts are exposed. |
| Project sheet | One static sheet per language, eight prompts and two blank dates | Use paper for the learner's own record. Hand over only the work. The application stores no entries or observations. |
