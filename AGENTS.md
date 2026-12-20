# hello-world Development Guidelines

Auto-generated from all feature plans. Last updated: 2026-12-20

## Active Technologies
- Python 3.11+ for validation tooling (local: 3.14.5); content in Markdown (CommonMark + mdBook extensions), YAML frontmatter, JSON knowledge graph, TOML config + mdBook 0.5.4; `mdbook-katex` 0.10.0, `mdbook-mermaid` 0.17.1, `mdbook-mathpunc` 0.2.0; local `scripts/mdbook_frontmatter.py`, `scripts/mathpunc_compat.py`; PyYAML 6.0.3, jsonschema 4.x (001-general-knowledge)
- Repository files only — chapters under `src/zh/math/`, `graph.json`, `frontier.md`, SVGs under `src/images/`, built HTML in `book/` (gitignored). No database. (001-general-knowledge)

- Markdown (CommonMark + mdBook extensions), YAML frontmatter, JSON knowledge graphs, TOML config; Python 3.11+ validation tooling (local: 3.14.5) with PyYAML 6.0.3 and jsonschema 4.x; mdBook installed and validated v0.5.4.
- mdBook 0.5.4; preprocessors `mdbook-katex` v0.10.0, `mdbook-mermaid` v0.17.1, `mdbook-mathpunc` v0.2.0, plus local `scripts/mdbook_frontmatter.py` and `scripts/mathpunc_compat.py`; validation deps PyYAML 6.x, jsonschema 4.x; `assets/css/reader-theme.css`, `theme/pagetoc.{css,js}`, `theme/head.hbs`, `assets/js/lang-switch.js`, `assets/js/mermaid-init.js` (lazy-loads local runtime on diagram pages), `src/assets/js/mermaid.min.js`; static SVG charts; self-hosted KaTeX 0.16.4 CSS in `assets/css/` and fonts in `src/assets/css/fonts/`. No runtime AI service/online dependency.
- Repository files only — Chinese math slice Markdown under `src/zh/math/` and support pages `src/zh/*.md`; `src/zh/math/graph.json` and `frontier.md`; static images under `src/images/`; built HTML in `book/` (gitignored). No database.

## Project Structure

```text
src/                     # mdBook content: SUMMARY.md (H1 Part Titles), README.md, zh/math/NN-slug.md, graph.json, frontier.md, support pages, images/, assets/css/fonts/, assets/js/mermaid.min.js
assets/                  # css/reader-theme.css + lang-switch.css + KaTeX CSS; js/lang-switch.js + mermaid-init.js (lazy loader)
theme/                   # head.hbs SEO metadata; pagetoc.css + pagetoc.js (right-side page TOC >=1440px)
scripts/                 # validate_book.py, mdbook_frontmatter.py, mathpunc_compat.py, fix_book_urls.py
tests/                   # validator fixture tests (32 tests)
docs/specs/001-general-knowledge/   # spec, plan, research, data-model, contracts, quickstart, tasks
docs/designs/            # approved design doc
.agents/skills/          # Spec Kit Agent Skills: speckit-{analyze,checklist,clarify,constitution,converge,implement,plan,specify,tasks}/SKILL.md (shared .agents layout; OpenCode/Codex compatible)
.specify/                # Spec Kit 1.5.2.dev0 project config: constitution, templates (+ overrides for docs/specs & custom Constitution Check), scripts, feature.json (docs/specs/001-general-knowledge)
```

Approved Chinese slice supporting pages: `introduction.md`, `learning_path.md`, `mental_models.md`, `values.md`. `about-hello.md`, `faq.md`, `glossary.md`, English translations, and the other five paths are tracked as open full-book backlog in `docs/specs/001-general-knowledge/tasks.md` Phases 13–17 (T140–T196).

## Commands

```bash
mdbook build                             # build static HTML into book/
python3 scripts/fix_book_urls.py         # rewrite canonical/OG .md URLs to .html
mdbook serve                             # local preview (does NOT run fix_book_urls.py)
mdbook-mermaid install .                 # copy Mermaid JS locally (offline)
python3 scripts/validate_book.py         # content + graph + frontier + frontmatter + built-HTML validation
python3 -m unittest discover -s tests -v # validator fixture tests
python3 -m pip install --user pyyaml jsonschema   # validation dependencies
```

## Code Style

Markdown (CommonMark + mdBook extensions), YAML frontmatter, JSON knowledge graphs, TOML config, Python 3.11+ validation tooling. Follow `docs/specs/001-general-knowledge/contracts/authoring-contract.md` (chapter templates, frontmatter fields, natural plain-language prose/voice rules, graph/frontier requirements). The old Chinese ≤20-character sentence cap is retired; write connected explanatory paragraphs, avoid staccato fragments, performative intimacy and empty slogans.

## Recent Changes
- Backlog migration: retired `TODOS.md` by moving its deferred items into `docs/specs/001-general-knowledge/tasks.md` Phases 13–17 (T140–T196, open — 57 tasks): English math slice, `about-hello`/`faq`/`glossary`, the five remaining knowledge paths (zh + en), and full-book bilingual/cross-path validation gates.
- Spec-kit integration: migrated from `.opencode/commands` to the `.agents/skills/speckit-*` Agent Skills layout (generic skills integration with specify 1.5.2.dev0); `.specify/` refreshed while preserving the custom docs/specs feature paths (`feature.json`, patched `create-new-feature.sh`, `templates/overrides/*`) and custom Constitution Check; `.opencode/` removed.
- 001-general-knowledge: Added Python 3.11+ for validation tooling (local: 3.14.5); content in Markdown (CommonMark + mdBook extensions), YAML frontmatter, JSON knowledge graph, TOML config + mdBook 0.5.4; `mdbook-katex` 0.10.0, `mdbook-mermaid` 0.17.1, `mdbook-mathpunc` 0.2.0; local `scripts/mdbook_frontmatter.py`, `scripts/mathpunc_compat.py`; PyYAML 6.0.3, jsonschema 4.x
- 001-general-knowledge: Added Python 3.11+ for validation tooling (local: 3.14.5); content in Markdown (CommonMark + mdBook extensions), YAML frontmatter, JSON knowledge graph, TOML config + mdBook 0.5.4; `mdbook-katex` 0.10.0, `mdbook-mermaid` 0.17.1, `mdbook-mathpunc` 0.2.0; local `scripts/mdbook_frontmatter.py`, `scripts/mathpunc_compat.py`; PyYAML 6.0.3, jsonschema 4.x

- 001-general-knowledge: Expanded the Chinese math slice to 14 chapters (geometry 05 相似 / 06 勾股 / 07 圆 / 08 旋转与投影; 10 二次; 反比例函数 woven into 11; 锐角三角函数 woven into 06), renumbered old 05–09 to 09/11/12/13/14, added 5 SVG charts (total 10), updated graph.json (41 nodes / 49 edges), introduction/learning_path/mental_models/values/frontier, validator outline + order-14 end gate, discovery-element/evidence-label checks, 28 fixture tests. Phase 12 post-analysis remediation: validator enforces ≥2 停下来想一想 blocks, insight naming (你刚才发现了什么), thinking-moves footer (这一章你练的思考动作), and the reader-page curriculum/textbook-reference constraint; spec/plan/data-model/contracts/quickstart synced (8–14 budget, 14 chapters); 32 fixture tests. Earlier: Implemented the approved Chinese math vertical slice — 9 chapters, `src/zh/math/graph.json`, `frontier.md`, 5 SVG charts, four Chinese support pages, slice-scoped `scripts/validate_book.py` + 26 fixture tests, offline KaTeX/Mermaid assets, custom reader theme, right-side page TOC, H1 SUMMARY Part Titles, `site-url` 404 fix, lazy-loaded Mermaid runtime, `theme/head.hbs` SEO layer, frontmatter preprocessor, URL normalization, and GitHub Pages workflow. Revised FR-024 writing style to natural plain-language paragraphs (no rigid ≤20-character cap; validator reports mean sentence length and short/long ratios) and rewrote all nine math chapters, frontier, and Chinese support pages in that voice. English translations, the other five paths, and `about-hello`/`faq`/`glossary` are tracked as open full-book backlog in `docs/specs/001-general-knowledge/tasks.md` Phases 13–17 (T140–T196).

<!-- MANUAL ADDITIONS START -->
<!-- MANUAL ADDITIONS END -->
