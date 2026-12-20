# Quickstart — Hello World Knowledge Book (Plan Phase 1)

**Feature**: `001-general-knowledge` | **Date**: 2026-12-20

End-to-end setup to build the book with offline formulas/diagrams, author the first 数学 chapters with graph/frontier metadata, and validate them.

## 1. Toolchain

Prerequisites: Rust/cargo and Python 3.11+ (local: mdBook v0.5.4, cargo 1.95, Python 3.14.5).

```bash
# mdBook (0.5.4 is required by mdbook-katex 0.10.0 / mdbook-mermaid 0.17.1)
cargo install mdbook --version 0.5.4 --locked

# Preprocessors
cargo install mdbook-katex --version 0.10.0 --locked
cargo install mdbook-mermaid --version 0.17.1 --locked
cargo install mdbook-mathpunc --version 0.2.0 --locked

# Validation dependencies
python3 -m pip install --user pyyaml jsonschema
```

Verify:

```bash
mdbook --version
mdbook-katex --version
mdbook-mermaid --version
mdbook-mathpunc --version
python3 -c "import yaml, jsonschema; print('validation deps ok')"
```

## 2. Configure `book.toml`

Formulas must be pre-rendered with **no runtime CDN**:

```toml
[book]
language = "zh-CN"
text-direction = "ltr"

[preprocessor.frontmatter]
before = ["mathpunc", "mermaid"]
command = "python3 scripts/mdbook_frontmatter.py"

[preprocessor.mathpunc]
before = ["katex"]
command = "python3 scripts/mathpunc_compat.py"

[preprocessor.katex]
after = ["links"]
# pre-render at build time; do not inject CDN CSS
no-css = true
throw-on-error = true

[preprocessor.mermaid]
before = ["mathpunc"]
command = "mdbook-mermaid"

[output.html]
default-theme = "light"
site-url = "/hello-world/"
git-repository-url = "https://github.com/savechina/hello-world"
git-repository-icon = "fab-github"
additional-js = ["assets/js/lang-switch.js", "assets/js/mermaid-init.js", "./theme/pagetoc.js"]
additional-css = ["assets/css/lang-switch.css", "assets/css/katex.min.css", "assets/css/reader-theme.css", "./theme/pagetoc.css"]
no-section-label = true
```

`mdbook_frontmatter.py` strips leading YAML frontmatter from chapter content at build time (mdBook 0.5 preprocessor input is `[context, book]`, output is the modified `book` object), so source frontmatter stays intact for validation while readers never see raw YAML. `mdbook-mathpunc` 0.2.0 was built against mdBook 0.4 serialization (`sections` + `__non_exhaustive`), while mdBook 0.5.4 sends `items` and a nullable `text-direction`. `scripts/mathpunc_compat.py` translates both directions around the installed `mdbook-mathpunc` binary; `text-direction = "ltr"` avoids the TOML-null parse error.

Run once to copy Mermaid JS locally (offline):

```bash
mdbook-mermaid install .
```

`mdbook-mermaid` writes `mermaid.min.js` and `mermaid-init.js` at the repository root. This slice keeps `mermaid.min.js` under `src/assets/js/` (mdBook copies it to `book/assets/js/mermaid.min.js`), and keeps `mermaid-init.js` under `assets/js/` in `[output.html] additional-js`. `mermaid-init.js` is small and always loaded; it lazy-loads the 2.5 MB runtime only on pages that contain `pre.mermaid` elements. Keep `[preprocessor.mermaid] command = "mdbook-mermaid"` and do not put `mermaid.min.js` in `additional-js` unless you intentionally want it loaded on every page.

`site-url = "/hello-world/"` is required so mdBook's generated `404.html` uses `<base href="/hello-world/">` on GitHub Pages. `no-section-label = true` removes mdBook's automatic 1..N numbering so the chapter labels `01`–`14` are the only visible numbering. `theme/head.hbs` canonical/OG URLs are source `.md` paths until `scripts/fix_book_urls.py` runs after build; `mdbook serve` does not run that post-build script, so use a clean build + `fix_book_urls.py` + validator before treating `book/` as a deliverable.

Self-host KaTeX CSS + fonts: the slice vendors KaTeX 0.16.4 (`assets/css/katex.min.css` and `src/assets/css/fonts/`, matching `katex` crate 0.4.6 used by `mdbook-katex` 0.10.0) and references the CSS via `[output.html] additional-css` (merged with `assets/css/lang-switch.css`). Fonts live under `src/assets/css/fonts/` because mdBook copies non-Markdown files under `src/` into the same relative `assets/css/fonts/` path in `book/`.

Reader UI (combining the best of the existing `hello-rust/docs` mdBook setup with mdBook 0.5 requirements):
- `assets/css/reader-theme.css`: warm paper/reader typography, chapter H1, opening-story lede, `仁言曰` author-note callout, recall/self-check cards, tables/charts.
- `theme/pagetoc.css` + `theme/pagetoc.js`: local right-side page TOC from page headings (`H1`–`H4`), sticky at `>=1440px`, hidden below that width, active-section highlighting; no `mdbook-pagetoc` runtime dependency or external CDN.
- `theme/head.hbs`: canonical, Open Graph, Twitter and JSON-LD metadata; no analytics/third-party scripts. `scripts/fix_book_urls.py` rewrites source `.md` paths in canonical/OG URLs to `.html` after build.
- `git-repository-icon = "fab-github"` is required for mdBook 0.5's Font Awesome 6 icon parser (`fa-github` works only in older versions).

Verify built pages reference no external formula CDN.

## 3. Create the Chinese 数学 slice (approved first deliverable)

The approved slice (D5/D8/D9/D10) is **Chinese math only**. Create 14 knowledge pieces (13 content chapters + `14-comprehensive-self-check.md`) plus path metadata — 14-chapter scope clarified 2026-12-20 (geometry 相似 05 / 勾股 06 / 圆 07, 旋转与投影 08, 二次 10; 反比例函数 woven into 11, 锐角三角函数 woven into 06):

```text
src/zh/math/
├── graph.json
├── frontier.md
├── 01-probability-intuition.md ... 04-logarithms.md
├── 05-similar-triangles.md, 06-pythagorean-theorem.md, 07-circles.md   # geometry
├── 08-rotation-projection.md                                           # rotation + projection/views
├── 09-logic-argumentation.md                                           # renamed from 05-logic
├── 10-quadratic-families.md                                            # 二次根式/一元二次方程/二次函数
├── 11-functions-modeling.md, 12-calculus-rates.md, 13-calculus-accumulation.md
└── 14-comprehensive-self-check.md
src/zh/
├── introduction.md
├── learning_path.md
├── mental_models.md
└── values.md
src/images/  (10 static SVG charts: 5 existing + 3 geometry + 2 new)
```

English translations and the other five knowledge paths are tracked as open full-book backlog in `tasks.md` Phases 13–17 (T140–T196; D9/D5; migrated from the retired `TODOS.md` on 2026-12-20). Supporting pages `about-hello`, `faq`, and `glossary` are tracked there too (D10); mission content lives in `README.md` and evidence terms are defined inline. Reader-facing pages present plain knowledge content — no curriculum-mapping table and no 初三 curriculum-alignment claims (clarification Q5).

Topic clusters (14-chapter worldview math toolkit; 05–08 geometry: 相似/勾股+锐角三角函数/圆/旋转与投影; 10 二次; 11 函数建模+反比例):
1. 概率与统计 (probability & statistics) — 01–02
2. 指数/对数增长 (exponential/logarithmic growth) — 03–04
3. 几何直觉 (similar triangles, Pythagorean theorem, circles, rotation & projection) — 05–08
4. 论证与建模 (logic & argumentation, quadratic families, functions & modeling) — 09–11
5. 微积分直觉 (calculus intuition) — 12–13
6. 综合自测 (comprehensive self-check) — 14

Update `src/SUMMARY.md` using level-1 Part Titles (`# 中文 · 开始阅读`, `# 中文 · 数学路径`; `##`/`###` headings are ignored by mdBook) with the four supporting pages, ordered chapters, and `zh/math/frontier.md` at path end. Label the README as `总览` (not English `Overview`). Keep the Chinese-only slice free of `/en/` links.

## 4. Authoring example (chapter + graph + frontier)

### Chapter frontmatter/body example

````markdown
---
title: "概率：从'感觉'到'数数'"
path: math
lang: zh
difficulty: foundational
order: 1
misconceptions:
  - "连续出现正面后，下一次更可能出反面"
sources:
  - "Grinstead & Snell, Introduction to Probability (https://math.dartmouth.edu/~prob/prob/prob.pdf)"
prerequisites: []
estimated_read_minutes: 4
concepts: [probability-basics]
assessment_points: [explain-gamblers-fallacy]
models: [probabilistic-thinking]
values: [rationality, integrity]
cross_refs: []
self_check: true
---

# 概率：从"感觉"到"数数"

## 本章适合谁 / 你会学到什么 / 前置要求与预计阅读时间
...

## 开篇故事
...

## 历史脉络
...（含 Mermaid timeline）

## 核心概念：重新发明概率
**已确立的事实**：……
公式示例：$P(A) = \frac{\text{有利结果数}}{\text{所有结果数}}$。

```mermaid
timeline
    title 概率思想简史
    16世纪 : 卡尔达诺 : 赌局中的概率雏形
    17世纪 : 帕斯卡与费马 : 概率论的起点
```

![抛硬币结果的频率随次数变化](../../images/coin-frequency.svg)

## 常见误区 / 实例与图表 / 仁言曰 / 实践应用 / 小结与下一步
...

## 自己重新发明
不看公式，用自己的话解释为什么"连续正面后更可能反面"是错的。
<details><summary>参考要点</summary>...</details>
````

### `src/zh/math/graph.json` example

```json
{
  "path": "math",
  "lang": "zh",
  "updated": "2026-12-19",
  "nodes": [
    {"id": "probability-basics", "type": "concept", "label": "概率基础", "chapter": "01-probability-intuition.md"},
    {"id": "probabilistic-thinking", "type": "mental_model", "label": "概率思维", "chapter": "01-probability-intuition.md"},
    {"id": "explain-gamblers-fallacy", "type": "assessment_point", "label": "解释赌徒谬误", "chapter": "01-probability-intuition.md", "criteria": "用自己的话解释为何独立事件不会补偿"}
  ],
  "edges": [
    {"source": "probability-basics", "target": "statistics-basics", "type": "prerequisite"},
    {"source": "probability-basics", "target": "compound-interest", "type": "cross_path", "target_path": "society"}
  ]
}
```

### `src/zh/math/frontier.md` example

```markdown
---
title: "数学 · 前沿与专家视角"
path: math
lang: zh
kind: frontier
as_of: 2026-12-19
sources:
  - "Example survey (https://example.org/survey)"
---

## 前沿学术问题
...（2–3 个，含共识/争议边界与最强论据）

## 行业与实践最新进展
...（每个问题对应的最新进展）

## 专家如何学习与判断
...（方法/习惯/辨别信号）
```

## 5. Build and validate

```bash
mdbook build
python3 scripts/fix_book_urls.py
python3 scripts/validate_book.py
```

Validation checks:
- chapter frontmatter validates against `contracts/chapter-frontmatter.schema.json` (incl. `sources`, `prerequisites`, `estimated_read_minutes`, `concepts`, `assessment_points`, `models`, `values`); each chapter body starts with an H1 matching `title`;
- path/lang/order match directory & filename; required template sections present (FR-021/SC-016);
- built HTML contains no visible YAML frontmatter leakage, no `.md` canonical/OG URLs, no raw `$...$`, no MathJax/external CDN references; custom `reader-theme.css`, `theme/pagetoc.css`, `theme/pagetoc.js`, local Mermaid init/runtime and copied KaTeX fonts are linked/present; generated `404.html` uses `<base href="/hello-world/">`;
- every chapter has ≥1 misconception + evidentiary label + traceable source + natural-prose/cognitive-load/voice compliance checks (SC-019) + recall hook + static knowledge check (FR-020);
- mid-path stage review at order 5 and path-end comprehensive review/self-check (FR-023/SC-018); mastery criteria + remediation routing in reviews + static progress checklist in `learning_path.md` (FR-029/SC-024);
- every path has ≥1 historical timeline (SC-003, Mermaid preferred);
- `graph.json` validates against `contracts/graph.schema.json`; all chapter `concepts`/`assessment_points` resolve; no dangling refs; prerequisite edges acyclic; cross-path edges resolve (SC-022);
- `frontier.md` validates against `contracts/frontier-frontmatter.schema.json`; required sections; `as_of` present; stale >12 months flagged or `historical: true` (SC-023);
- every chapter has ≥1 `models`/`values`; all models/values covered by `mental_models.md`/`values.md` (SC-020/SC-025);
- `math` chapters `self_check: true` and closing self-check; balanced `$`/`$$`; pre-rendered KaTeX markup; Mermaid source retained with local assets no CDN; images exist; SUMMARY uses level-1 Part Titles (`##`/`###` rejected), has all 20 targets with no duplicates and exact approved order;
- discovery elements (FR-016, Constitution VIII): every chapter has ≥1 `停下来想一想` block (error if missing); a chapter with display formulas (`$$`) must carry an anchor line (`忘了…重新走一遍`, warning if missing); an evidentiary label must appear within 2 sentences of a source citation (error if not); voice warnings match 显然/简单/只需 at word boundaries;
- readability assessment (English Flesch-Kincaid Grade ≤ 12; Chinese measured by the FR-024 natural-prose metrics — mean sentence length, short/long-sentence ratios) and SC-014/SC-019/SC-024/SC-025 editorial gates reviewed;
- prose-style metric (FR-024 revised): connected natural paragraphs are expected; the former Chinese ≤20-character sentence cap is retired. Validator warns if average sentence length <20 characters, >30% of sentences are ≤12 characters, or >15% exceed 60 characters. Avoid one-sentence-per-line fragments, performative intimacy, empty slogans, and "显然/简单/只需".

Recorded slice validation run (2026-12-20, local, 14-chapter slice, post-analysis remediation): `mdbook build` exit 0 with mdBook 0.5.4; `scripts/fix_book_urls.py` normalized canonical/OG URLs in 22 HTML files; `python3 scripts/validate_book.py` OK (14 chapters, graph, frontier, support pages, SUMMARY, built HTML) with 0 warnings; `python3 -m unittest discover -s tests -v` 32/32 passing; Chinese FR-024 natural-prose metrics: 1946 sentences, mean 27.4 chars, 17.4% ≤12 chars, 4.0% >60 chars; validator enforces ≥2 停下来想一想 blocks per chapter, insight naming (你刚才发现了什么), thinking-moves footer (这一章你练的思考动作), formula anchor lines, evidence-label proximity to source citations, and the reader-page plain-knowledge constraint (no curriculum standards/textbook-edition references). Browser smoke (prior 9-chapter run): sidebar shows both Part Titles (`中文 · 开始阅读`, `中文 · 数学路径`) with no mdBook auto-numbers; right-side page TOC renders with active highlight at 1500px, hides at 1200px; Mermaid runtime loads only on diagram pages and renders SVG (introduction loads no Mermaid runtime); generated `404.html` has `<base href="/hello-world/">` and loads custom assets without 404s. Editorial owner sign-off for SC-019 (T069B) was recorded 2026-12-20 by the repository owner, closing the editorial gate.

## 6. Offline sanity check

Open `book/index.html` with network disabled: formulas (pre-rendered HTML/CSS) and static images must render. Mermaid diagrams render with locally copied JS (JavaScript enabled).

## 7. Post-publish smoke checklist and rollback runbook

Run after each deploy to `https://savechina.github.io/hello-world/`:

- [ ] `https://savechina.github.io/hello-world/` returns HTTP 200.
- [ ] `zh/math/01-probability-intuition.html`, `zh/math/05-similar-triangles.html`, `zh/math/07-circles.html`, `zh/math/08-rotation-projection.html`, `zh/math/10-quadratic-families.html`, and `zh/math/14-comprehensive-self-check.html` return HTTP 200.
- [ ] `zh/math/frontier.html`, `zh/learning_path.html`, `zh/mental_models.html`, and `zh/values.html` return HTTP 200.
- [ ] The built page contains pre-rendered KaTeX markup and no raw `$...$` text.
- [ ] At `>=1440px`, the right-side "本页目录" is visible with H2/H3 indentation and active-section highlighting; below `1440px` it is hidden and the left sidebar/search remain usable.
- [ ] The left sidebar shows `中文 · 开始阅读` and `中文 · 数学路径` Part Titles, labels the README `总览`, and has no duplicate mdBook auto-numbers (`01`–`14` are the only chapter numbers).
- [ ] `404.html` contains `<base href="/hello-world/">` so missing URLs load CSS/JS from the `/hello-world/` subpath.
- [ ] Canonical and Open Graph URLs point to `.html`, not source `.md` paths.
- [ ] Browser devtools network panel shows no third-party formula/CDN requests; KaTeX CSS and all 60 fonts load from `assets/css/` with zero 404s.
- [ ] Mermaid timelines and flowcharts render from local `src/assets/js/mermaid.min.js` (copied to `book/assets/js/mermaid.min.js`) and `assets/js/mermaid-init.js`; non-diagram pages do not request `mermaid.min.js`.
- [ ] All ten charts under `images/` load with HTTP 200.
- [ ] With network disabled, formulas and static charts still render.
- [ ] The preview/build artifact downloaded from the workflow contains `index.html`, `zh/`, and `assets/`.

Rollback:

1. Revert the bad commit on `main` (or push a fix commit).
2. Re-run the `Build and Publish Book` workflow on `main`.
3. Confirm the smoke checklist again.
4. If GitHub Pages deployment fails, use the last successful `hello-world-book` workflow artifact as the share channel and record the deployment failure in the issue/PR.

## 8. Reader-evidence protocol (SC-001 / SC-011)

The slice uses a small, reproducible editorial protocol rather than a large user study.

- **Sample**: 3–5 readers who have finished 初三 mathematics (or equivalent), not already deeply familiar with calculus. Record only anonymous labels (`reader-1`, `reader-2`, …).
- **Task**: After reading chapter 01 (or a chapter assigned by the author), ask the reader to (a) explain the core idea in their own words for 60 seconds and (b) complete one “自己重新发明” prompt without looking at the reference points.
- **Pass rule**: At least 3 of 5 readers explain the core idea without formula recall and correctly answer one transfer/self-check prompt; note any recurring confusion.
- **Recording**: Store a short note in `docs/designs/hello-world-ai-era-general-knowledge-book.md` (or the PR description) with date, sample description, task, pass count, and one concrete revision made from the evidence.
- **Status**: Until the 3–5 reader notes exist, SC-001/SC-011 remain **editorial/self-check judgment** and are not claimed as measured gates.
