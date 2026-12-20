# Data Model — Hello World General Knowledge Book

**Feature**: `001-general-knowledge` | **Date**: 2026-12-19 | **Spec**: [spec.md](./spec.md)

This is a content/static-site project (no database). The data model covers the file layout, YAML frontmatter, per-path knowledge graphs, frontier metadata, and supporting pages that must stay machine-readable (FR-014, FR-027, SC-010, SC-022).

**Approved slice scope (2026-12-20, D5/D8/D9/D10)**: the first implementation is Chinese `math` only. Its target tree is:

```text
src/
├── SUMMARY.md
├── README.md
├── zh/
│   ├── introduction.md
│   ├── learning_path.md
│   ├── mental_models.md
│   ├── values.md
│   └── math/
│       ├── graph.json
│       ├── frontier.md
│       └── 01-probability-intuition.md ... 14-comprehensive-self-check.md
└── images/  (probability-frequency, exponential-growth, log-scale, derivative-slope, area-under-curve SVG)
```

English (`en/`), the other five paths, and the `about-hello`/`faq`/`glossary` pages are not part of the Chinese math slice; they are tracked as open full-book backlog in `tasks.md` Phases 13–17 (T140–T196, migrated from the retired `TODOS.md` on 2026-12-20); the full-book model below remains the eventual target.

## 1. File and Directory Model

### Paths, Languages, and Artifact Types

| Concept | Values / Path | Notes |
|---|---|---|
| Language (`lang`) | `zh`, `en` (extensible) | First two; add without redesign (FR-011) |
| Knowledge path (`path`) | `philosophy`, `society`, `self-life`, `common-sense`, `natural-world`, `math` | Maps to FR-005; display names 思想/社会/人生/生活/自然·科学/数学 |
| Chapter file | `src/<lang>/<path>/<NN>-<slug>.md` | `NN` two-digit order; `slug` kebab-case ASCII |
| Path knowledge graph | `src/<lang>/<path>/graph.json` | FR-027; canonical JSON (spec allows `.yml`) |
| Frontier page | `src/<lang>/<path>/frontier.md` | FR-028; path companion (not counted in the 8–14-piece budget) |
| Supporting pages | `src/<lang>/{about-hello,introduction,learning_path,faq,glossary,mental_models,values}.md` | Per-language; `mental_models`/`values` for FR-025/FR-030 |
| Images | `src/images/<slug>.svg` / `.png` | Referenced relatively from chapters |
| TOC | `src/SUMMARY.md` | Per-language sections; ordered links |
| Self-hosted runtime assets | `assets/css/...`, `assets/js/...`, `src/assets/js/mermaid.min.js`, `theme/pagetoc.*`, `theme/head.hbs` | reader theme, page TOC, SEO head, lazy Mermaid init/runtime, lang-switch; KaTeX CSS in `assets/css/`, KaTeX fonts in `src/assets/css/fonts/`; Mermaid runtime copied from `src/assets/js/` |

### Directory tree (target)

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
│   ├── math/
│   │   ├── graph.json
│   │   ├── frontier.md
│   │   └── 01-<slug>.md ... 14-<slug>.md      # 13 content + 1 comprehensive self-check (14-chapter scope clarified 2026-12-20: 相似 05, 勾股 06, 圆 07, 旋转与投影 08, 二次 10; 反比例织入 11; 锐角三角函数织入 06)
│   ├── philosophy/{graph.json, frontier.md, 01-<slug>.md ...}
│   ├── society/{graph.json, frontier.md, 01-<slug>.md ...}
│   ├── self-life/{graph.json, frontier.md, 01-<slug>.md ...}
│   ├── common-sense/{graph.json, frontier.md, 01-<slug>.md ...}
│   └── natural-world/{graph.json, frontier.md, 01-<slug>.md ...}
├── zh/                                            # mirror of en layout
└── images/
```

## 2. Entities

### KnowledgePath

| Field | Type | Required | Rules |
|---|---|---|---|
| `id` | string | yes | One of `philosophy`, `society`, `self-life`, `common-sense`, `natural-world`, `math` |
| `title` | string | yes | Display name (e.g., 数学 / Mathematics) |
| `chapters` | ordered list | yes | 8–14 knowledge pieces (FR-005; math path 14 per FR-015); includes path-end comprehensive review if separate chapter |
| `difficulty_range` | enum set | derived | Min/max difficulty of chapters |
| `has_timeline` | boolean | derived | ≥1 historical timeline per path (SC-003) |
| `has_mid_review` | boolean | derived | Mid-path stage review at end of `order: 5` chapter (FR-023) |
| `has_path_end_review` | boolean | derived | Comprehensive review/self-check at path end (FR-023) |
| `graph_file` | path | yes | `src/<lang>/<path>/graph.json` (FR-027) |
| `frontier_page` | path | yes | `src/<lang>/<path>/frontier.md` (FR-028) |
| `mastery_loop` | structure | yes | Assessment points + criteria + remediation routing + progress checklist (FR-029) |

**Identity**: `(lang, path_id)` unique. **Relationships**: 1 path → 8–14 chapters + 1 graph + 1 frontier page; chapters may cross-reference chapters in other paths (FR-008).

### Chapter (KnowledgePiece)

| Field | Type | Required | Rules |
|---|---|---|---|
| `title` | string | yes | Frontmatter `title` |
| `path` | enum | yes | Matches directory |
| `lang` | enum | yes | Matches directory |
| `difficulty` | enum | yes | `foundational` / `intermediate` / `advanced` (FR-013) |
| `order` | integer 1–99 | yes | Matches `NN` filename prefix; unique within `(lang, path)` |
| `misconceptions` | string[] | yes | At least 1 (FR-007) |
| `sources` | string[] | yes | At least 1 credible source; every substantive claim traceable (FR-004) |
| `prerequisites` | string[] | yes | Relative links to prior chapters; empty `[]` for a path's first chapter (FR-022) |
| `estimated_read_minutes` | integer 1–5 | yes | Consistent with SC-008/SC-017 |
| `concepts` | string[] | yes | ≥1 IDs resolving to `concept` nodes in the path graph (FR-027) |
| `assessment_points` | string[] | yes | ≥1 IDs resolving to `assessment_point` nodes in the path graph (FR-027/FR-029) |
| `models` | string[] | yes | ≥1 mental-model IDs/names; listed in `mental_models.md` (FR-025) |
| `values` | string[] | yes | ≥1 canonical values slug (FR-030): `rationality`, `integrity`, `curiosity`, `empathy`, `critical-thinking`, `long-termism`, `prudence` |
| `cross_refs` | string[] | optional | Relative links to related chapters, ideally other paths (FR-008) |
| `self_check` | boolean | required true for `math` | Math chapter ends with "自己重新发明" self-check (FR-017); other paths end with static knowledge check (FR-020) |
| `evidentiary_labels` | in body | yes | Claims labeled as fact / theory / hypothesis / debunked pseudoscience (FR-004) |
| `recall_hook` | in body | yes | Short recall/review prompt referencing an earlier chapter (SC-014) |
| `template_sections` | in body | yes | Sections required by FR-021 (standard or math-specific template) |
| `knowledge_check` | in body | yes | Static non-graded retrieval prompt with optional `<details>` reference (FR-020) |

**Identity**: `(lang, path, order)` unique. **Ordering**: ascending `order` within a path. **Size**: readable in under 5 minutes (SC-008).
**Review rule**: the chapter with `order: 5` (closest midpoint) includes a `## 阶段复习` section with collapsible core points and comprehensive self-check (FR-023). The final chapter is a path-end comprehensive review/self-check (math path: `order: 14`; counts within the 8–14-piece budget).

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
| `criteria` | string | optional | For `assessment_point`: mastery criterion (explain/re-derive/example) |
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
| `as_of` | ISO date | yes | Information date; >12 months old flagged for review or marked historical |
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

- **Fields**: `id`/name, `short_definition`, optional `examples`, `chapter_refs`, optional `inversion/checklist` note.
- **Rules**: All chapter `models` values appear in `mental_models.md` (FR-025/SC-020); page covers cross-path latticework (path-derived + classic Poor Charlie's Almanack models).

### ValuesTheme

- **Fields**: canonical slug (`rationality`, `integrity`, `curiosity`, `empathy`, `critical-thinking`, `long-termism`, `prudence`), display name, description, cases/reflection prompts.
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

- **Enum**: `foundational` | `intermediate` | `advanced`.
- **Mapping**: supports future 小学 → 大学 tiers (FR-013); `math` path anchors at 初三 baseline (content starts at Grade 9 and builds upward).

### Formula

- **Fields**: `delimiter` (`$...$` inline / `$$...$$` display), `latex_source`, optional `caption`.
- **Rules**: rendered at build time by `mdbook-katex`; no raw delimiters in built HTML (SC-012); Chinese text uses `\text{...}`; `mdbook-mathpunc` guards punctuation.
- **Relationship**: embedded in chapter body.

### ChartDiagram

- **Fields**: `kind` (`static-image` | `mermaid`), `source_path` (for images) or `mermaid_source` (code block), `alt_text` (accessibility), optional `data_source` (for data charts).
- **Rules**: non-interactive (FR-019); static images in `src/images/`; Mermaid source stays in Markdown (SC-013).

### KnowledgeCheck / SelfCheck

- **Fields**: `kind` (`chapter` | `review` | `path-end`), `prompt`, `reference_points`/`answer_guidance` (intuition-based, no formula recall for math).
- **Rules**: required at end of every chapter (FR-020; math uses FR-017 "自己重新发明"); mid-path and path-end reviews include comprehensive self-checks (FR-023).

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
6. `estimated_read_minutes` is integer 1–5 (SC-008/SC-017).
7. `math` chapters have `self_check: true`; every chapter ends with a knowledge-check section (FR-017/020/SC-015); `math` path has a path-end comprehensive self-check (FR-017/SC-011).
8. Every chapter has ≥1 evidentiary label and one misconception explanation (FR-004/SC-004).
9. Required chapter-template sections per path type (FR-021/SC-016); cognitive-load/voice checks (FR-024/SC-019).
10. Every chapter includes a recall/review hook; every path has mid-path (order 5) and path-end comprehensive reviews (FR-023/SC-014/SC-018).
11. Formula delimiters `$...$` / `$$...$$` balanced; `math` chapters use ≥1 formula/chart; other paths optional (FR-018/019); images resolve; local links resolve.
12. `graph.json` validates against `contracts/graph.schema.json`; node IDs unique; every chapter's `concepts`/`assessment_points` resolve to nodes in the same path graph; every node's `chapter` exists; prerequisite edges acyclic; `cross_path` edges point to existing nodes in target path graph (FR-027/SC-022).
13. `frontier.md` validates against `contracts/frontier-frontmatter.schema.json`; required sections present (2–3 frontier questions + industry progress + expert learning); `sources` ≥1; `as_of` present; if `as_of` older than 12 months it MUST be reviewed or marked `historical: true` (FR-028/SC-023).
14. Mastery loop artifacts exist per path: assessment points, mastery criteria, remediation routing to valid prerequisites, static progress checklist in `learning_path.md` (FR-029/SC-024).
15. `mental_models.md` maps all distinct `models` values used in chapters across six paths; `values.md` summarizes canonical values themes; every chapter has ≥1 `values` entry (FR-025/FR-030/SC-020/SC-025).
16. `mental_models.md`/`values.md` include cross-path connections/inversion checklists and reflection prompts respectively; `values` modeled through reasoning, not preaching (FR-009/SC-025).
17. `SUMMARY.md` lists all chapters, review pages, frontier pages, and supporting pages per language in order.
18. Editorial review confirms SC-014 (standalone paths, values, recall), SC-019 (voice), SC-024 (mastery routing), SC-025 (values modeling).

## 6. Content Lifecycle

```text
Outline → Draft → Review (factual + readability + cognitive template) → Revise → Validate (mdbook build + script) → Frontier freshness review
```

A piece is "done" only after validation passes (constitution Writing Workflow step 5) and the editorial gates (sources traceable, recall hook present, values modeled, path independently readable). No draft markers or placeholders may ship. Frontier pages are re-reviewed when `as_of` exceeds 12 months; stale pages must be updated or explicitly marked historical.
