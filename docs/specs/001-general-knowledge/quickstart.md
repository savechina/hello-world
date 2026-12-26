# Quickstart — Hello World Knowledge Book (Plan Phase 1)

**Feature**: `001-general-knowledge` | **Date**: 2026-12-20 (baseline) / 2026-12-22 (Decision 22 plan) / 2026-12-25 (T215/T218 sync) / 2026-12-26 (Phase 25 run; Session 2026-12-26 sync)

`synced-to-spec: 2026-12-26` — downstream of `docs/specs/001-general-knowledge/spec.md` (sole authority; where this document and the spec disagree, the spec wins and the disagreement is a bug).

The current bilingual book has 108 chapters, 12 graphs, 12 frontiers and nine supporting pages per language. The kernel and path projects ship in this edition. Use §8 before migration. Apply §§10–12 to the proposed 118-chapter edition with 创造 / Craft after the pilot passes.

## 1. Toolchain

Prerequisites: Rust/cargo, Python 3.11+, and Node 20+ (local: mdBook v0.5.4, cargo 1.95, Python 3.14.5, Node 24; Node is dev/test-only for language-navigation unit tests).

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

### Toolchain upgrade runbook (T218)

**Pinned versions** (upgrade only as a deliberate, verified bump — never a silent reinstall):

| Component | Pinned version |
|---|---|
| mdBook | 0.5.4 |
| mdbook-katex | 0.10.0 |
| mdbook-mermaid | 0.17.1 |
| mdbook-mathpunc | 0.2.0 |
| PyYAML | 6.x |
| jsonschema | 4.x |

**Known breakage surfaces**:

- `scripts/mathpunc_compat.py` (the `mdbook-mathpunc` compat shim) is the primary drift point: a bumped `mdbook`/`mdbook-mathpunc` pair changes the preprocessor wire format (mdBook 0.4 sent `sections` + `__non_exhaustive`; mdBook 0.5.4 sends `items` and a nullable `text-direction`) and the failure mode is **silent version-drift breakage** — formulas/punctuation render wrong or the preprocessor errors only at build time, not at install time. After any bump, confirm the shim still translates both directions (see §2).
- `mdbook-katex 0.10.0` and `mdbook-mermaid 0.17.1` are version-locked to mdBook 0.5.x serialization; bumping mdBook alone can break them. `git-repository-icon = "fab-github"` (not `fa-github`) is a related 0.5 requirement.

**Post-bump verify sequence** — run in this exact order and do not report the bump as done until all five pass:

```bash
mdbook build
python3 scripts/fix_book_urls.py
python3 scripts/validate_book.py
python3 -m unittest discover -s tests -v
node --test tests/test_language_nav.mjs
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

The full-book scope is shipped: English math, the other five knowledge paths, and supporting pages `about-hello`, `faq`, and `glossary` are complete in both languages (Phases 13–17, T140–T196). Reader-facing pages present plain knowledge content — no curriculum-mapping table and no 初三 curriculum-alignment claims (clarification Q5).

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

### Break it on purpose (validator error contract in action)

The fastest way to learn the error contract is to break the book on purpose and watch the validator catch every mistake. **Work in a scratch copy, never in your working checkout.** Every run below uses `--skip-html`, so no `book/` build is needed; the full deliverable pipeline is §5's canonical sequence (stop any live `mdbook serve` watcher first, then build → `fix_book_urls.py` → validate). The three rules broken here — discovery blocks, SUMMARY approved order, formula anchor line — are three entries in §5's validation-check list, which is not repeated here.

```bash
mkdir /tmp/book-scratch
cp -R scripts src theme assets docs book.toml AGENTS.md /tmp/book-scratch/
cd /tmp/book-scratch
python3 scripts/validate_book.py --root . --skip-html
```

(`docs/` and `AGENTS.md` ride along so the freshness guard can check its stamp carriers.)

**Historical Phase 21 baseline** (recorded run, 2026-12-26, phase-21 advisory checks live; **superseded** by the Phase 30 SC-008 tiered re-baseline — current baseline is `OK — 0 errors, 0 warnings (advisory)`): `OK — 0 errors, 392 warnings (advisory)`, exit code 0. The 392 warnings were the shipped book's quantified editorial backlog at that date (breakdown in §5's Phase 21 record); **warnings are advisory and never change the exit code** — that is the contract this section demonstrates. The validator prints absolute paths, so the prefixes in the quotes below are that run's scratch location — in your checkout they will be your repo root.

**Mistake 1 — delete a discovery block.** Every chapter needs at least two `停下来想一想` callouts (FR-016). Delete the first one from `src/zh/math/01-probability-intuition.md` (shipped line 48, the `第六次出正面的概率变了吗` callout) and rerun:

```bash
sed -i '' '48d' src/zh/math/01-probability-intuition.md   # macOS/BSD sed; on GNU sed: sed -i '48d'
python3 scripts/validate_book.py --root . --skip-html
```

```text
ERROR: /private/var/folders/qj/mlmywd656ss453fy87yk91180000gn/T/opencode/t229-breakit/src/zh/math/01-probability-intuition.md:26: missing discovery block (停下来想一想): need at least 2, found 1 → fix: add two '停下来想一想' blocks
FAIL — 1 errors, 392 warnings
```

Exit code 1. One mistake, one ERROR line: file, line (26 is the chapter's H1 line), the rule with its count, and a `→ fix:` hint. The fix is exactly what the hint asks for — put the callout back so the count returns to 2. Leave it broken for now and watch findings accumulate.

**Mistake 2 — swap two adjacent SUMMARY lines.** `src/SUMMARY.md` must list every entry in the exact approved order. Exchange shipped lines 19–20 (the `03 指数增长` and `04 对数` chapter links) and rerun:

```text
ERROR: /private/var/folders/qj/mlmywd656ss453fy87yk91180000gn/T/opencode/t229-breakit/src/SUMMARY.md:1: SUMMARY entries must follow the approved order: README.md, zh/introduction.md, zh/learning_path.md, zh/mental_models.md, zh/values.md, zh/about-hello.md, zh/faq.md, zh/glossary.md, zh/math/01-probability-intuition.md, zh/math/02-statistics-judgment.md, zh/math/03-exponential-growth.md, zh/math/04-logarithms.md, zh/math/05-similar-triangles.md, zh/math/06-pythagorean-theorem.md, zh/math/07-circles.md, zh/math/08-rotation-projection.md, zh/math/09-logic-argumentation.md, zh/math/10-quadratic-families.md, zh/math/11-functions-modeling.md, zh/math/12-calculus-rates.md, zh/math/13-calculus-accumulation.md, zh/math/14-comprehensive-self-check.md, zh/math/frontier.md, zh/philosophy/01-thinking-frameworks.md, zh/philosophy/02-seek-truth-from-facts.md, zh/philosophy/03-cognitive-biases.md, zh/philosophy/04-mindware.md, zh/philosophy/05-stoicism-control.md, zh/philosophy/06-multi-perspective-thinking.md, zh/philosophy/07-scientific-method-evidence.md, zh/philosophy/08-comprehensive-review.md, zh/philosophy/frontier.md, zh/society/01-money-from-where.md, zh/society/02-debt-and-promises.md, zh/society/03-financial-cycles.md, zh/society/04-double-entry-bookkeeping.md, zh/society/05-information-diffusion-history.md, zh/society/06-information-literacy.md, zh/society/07-institutions-and-cooperation.md, zh/society/08-comprehensive-review.md, zh/society/frontier.md, zh/life/01-abz-planning.md, zh/life/02-iceberg-model.md, zh/life/03-cognitive-breakthrough.md, zh/life/04-after-action-review.md, zh/life/05-leadership.md, zh/life/06-knowledge-types-and-gaps.md, zh/life/07-happiness-relationships-meaning.md, zh/life/08-comprehensive-review.md, zh/life/frontier.md, zh/common-sense/01-balanced-life.md, zh/common-sense/02-second-brain.md, zh/common-sense/03-writing-to-think.md, zh/common-sense/04-collaboration.md, zh/common-sense/05-authenticity.md, zh/common-sense/06-tools-and-attention.md, zh/common-sense/07-life-systems.md, zh/common-sense/08-comprehensive-review.md, zh/common-sense/frontier.md, zh/nature/01-systems-beauty.md, zh/nature/02-complexity.md, zh/nature/03-ant-mill.md, zh/nature/04-network-science.md, zh/nature/05-map-is-not-territory.md, zh/nature/06-domino-effect-physics.md, zh/nature/07-epidemics-evolution-biology.md, zh/nature/08-comprehensive-review.md, zh/nature/frontier.md, en/introduction.md, en/learning_path.md, en/mental_models.md, en/values.md, en/about-hello.md, en/faq.md, en/glossary.md, en/math/01-probability-intuition.md, en/math/02-statistics-judgment.md, en/math/03-exponential-growth.md, en/math/04-logarithms.md, en/math/05-similar-triangles.md, en/math/06-pythagorean-theorem.md, en/math/07-circles.md, en/math/08-rotation-projection.md, en/math/09-logic-argumentation.md, en/math/10-quadratic-families.md, en/math/11-functions-modeling.md, en/math/12-calculus-rates.md, en/math/13-calculus-accumulation.md, en/math/14-comprehensive-self-check.md, en/math/frontier.md, en/philosophy/01-thinking-frameworks.md, en/philosophy/02-seek-truth-from-facts.md, en/philosophy/03-cognitive-biases.md, en/philosophy/04-mindware.md, en/philosophy/05-stoicism-control.md, en/philosophy/06-multi-perspective-thinking.md, en/philosophy/07-scientific-method-evidence.md, en/philosophy/08-comprehensive-review.md, en/philosophy/frontier.md, en/society/01-money-from-where.md, en/society/02-debt-and-promises.md, en/society/03-financial-cycles.md, en/society/04-double-entry-bookkeeping.md, en/society/05-information-diffusion-history.md, en/society/06-information-literacy.md, en/society/07-institutions-and-cooperation.md, en/society/08-comprehensive-review.md, en/society/frontier.md, en/life/01-abz-planning.md, en/life/02-iceberg-model.md, en/life/03-cognitive-breakthrough.md, en/life/04-after-action-review.md, en/life/05-leadership.md, en/life/06-knowledge-types-and-gaps.md, en/life/07-happiness-relationships-meaning.md, en/life/08-comprehensive-review.md, en/life/frontier.md, en/common-sense/01-balanced-life.md, en/common-sense/02-second-brain.md, en/common-sense/03-writing-to-think.md, en/common-sense/04-collaboration.md, en/common-sense/05-authenticity.md, en/common-sense/06-tools-and-attention.md, en/common-sense/07-life-systems.md, en/common-sense/08-comprehensive-review.md, en/common-sense/frontier.md, en/nature/01-systems-beauty.md, en/nature/02-complexity.md, en/nature/03-ant-mill.md, en/nature/04-network-science.md, en/nature/05-map-is-not-territory.md, en/nature/06-domino-effect-physics.md, en/nature/07-epidemics-evolution-biology.md, en/nature/08-comprehensive-review.md, en/nature/frontier.md → fix: reorder entries to the approved sequence
FAIL — 2 errors, 392 warnings
```

Exit code 1. The mistake-1 ERROR is still reported above the new line — every run lists all unfixed findings, and the verdict counts them (the approved-order list in the message is the validator echoing the full expected sequence, as of this 108-chapter baseline). The fix is to swap the two lines back.

**Mistake 3 — delete the formula anchor line.** A chapter with display formulas (`$$`) must carry an anchor line (`忘了…重新走一遍` / `If you forget this formula … rebuild it`). `src/zh/math/13-calculus-accumulation.md` has exactly one (shipped line 92). Delete it and rerun:

```bash
sed -i '' '92d' src/zh/math/13-calculus-accumulation.md
python3 scripts/validate_book.py --root . --skip-html
```

```text
ERROR: /private/var/folders/qj/mlmywd656ss453fy87yk91180000gn/T/opencode/t229-breakit/src/zh/math/13-calculus-accumulation.md:86: chapter has display formulas but no formula anchor line (忘了…重新走一遍 / If you forget this formula … rebuild it) → fix: add the anchor line after the display formula
FAIL — 3 errors, 392 warnings
```

Exit code 1; line 86 is the chapter's first display formula, and the two earlier findings are still listed above this line. Now apply all three hinted fixes — restore the callout, swap the SUMMARY lines back, put the anchor line back after the `$$` block — and rerun once:

```text
OK — 0 errors, 392 warnings (advisory)
```

Exit code 0. Three mistakes, three runs, one green rerun — comfortably inside the ≤3-retry TTHW target (spec, Competitive bar).

**Exit codes.** `python3 scripts/validate_book.py --help` ends with:

```text
Exit codes: 0 = ok (warnings are advisory); 1 = findings (validation errors);
2 = crash (unexpected exception, missing dependency, or unloadable schema).
```

0 is the green case above — warnings never change the exit code. 1 is any red run. 2 is a crash, not a content finding: point `--root` at a directory without `docs/specs/001-general-knowledge/contracts/` and the validator prints one compact line (verbatim from a recorded run) and exits 2 with no verdict line:

```text
ERROR: cannot load validation schemas: [Errno 2] No such file or directory: '/private/var/folders/qj/mlmywd656ss453fy87yk91180000gn/T/opencode/t229-breakit/empty-root/docs/specs/001-general-knowledge/contracts/chapter-frontmatter.schema.json'
```

An unexpected exception looks like this (also exit 2, compact by default — `--verbose` prints the full traceback, and INFO metrics on any run):

```text
ERROR: validator crashed: UnicodeDecodeError: 'utf-8' codec can't decode byte 0xff in position 0: invalid start byte (at <frozen codecs>:325; rerun with --verbose for full trace)
```

When the scratch copy is green again, delete it and return to §5 — the canonical pipeline and the serve-watcher warning live there.

## 5. Build and validate

> **Canonical pipeline — serve-trap warning (observed live twice, 2026-12-25)**: a live `mdbook serve` watcher rebuilds `book/` with a wrong site-url on every `src/` edit (signature: `404.html` gets `<base href="/">` and canonical/OG URLs regress to source `.md` paths), silently corrupting the deliverable. **Stop every live watcher before editing content**, and always finish with the full pipeline below. `mdbook serve` never runs `fix_book_urls.py`; its output is preview-only.

```bash
mdbook build
python3 scripts/fix_book_urls.py
python3 scripts/validate_book.py
```

Validation checks:
- Run `python3 scripts/sync_reading_times.py` after prose edits, then `python3 scripts/sync_reading_times.py --check` to verify the chapter labels and index.
- chapter frontmatter validates against `contracts/chapter-frontmatter.schema.json` (incl. `sources`, `prerequisites`, `estimated_read_minutes`, `concepts`, `assessment_points`, `models`, `values`); each chapter body starts with an H1 matching `title`;
- path/lang/order match directory & filename; required template sections present (FR-021/SC-016); **every chapter in every path and both languages** contains the reconstruction elements (2–3 recommended, at least 2 enforced stop-and-think blocks, insight naming, thinking-moves footer, formula anchor line when display formulas exist; zh/en markers per `contracts/authoring-contract.md` §8.3 / research Decision 18a) and a static knowledge check (FR-016/FR-020/Constitution VIII);
- every chapter links explicitly to ≥2 chapters in different knowledge paths (FR-008/SC-006) and has zh/en parity in full-book mode;
- built HTML contains no visible YAML frontmatter leakage, no `.md` canonical/OG URLs, no raw `$...$`, no MathJax/external CDN references; custom `reader-theme.css`, `theme/pagetoc.css`, `theme/pagetoc.js`, local Mermaid init/runtime and copied KaTeX fonts are linked/present; generated `404.html` uses `<base href="/hello-world/">`;
- every chapter has ≥1 misconception + evidentiary label + traceable source + natural-prose/cognitive-load/voice compliance checks (SC-019) + recall hook + static knowledge check (FR-020);
- mid-path stage review at order 5 and path-end comprehensive review/self-check (FR-023/SC-018); mastery criteria + remediation routing in reviews + static progress checklist in `learning_path.md` (FR-029/SC-024);
- every path has ≥1 historical timeline (SC-003, Mermaid preferred);
- `graph.json` validates against `contracts/graph.schema.json`; all chapter `concepts`/`assessment_points` resolve; no dangling refs; prerequisite edges acyclic; cross-path edges resolve; the path-level rendered Mermaid graph matches `graph.json` nodes/edges (SC-022);
- supporting pages per language: all seven baseline pages exist; Decision 23 target adds `world_logic.md` and `independent_capability.md` (nine total); `about-hello` required H2 sections; FAQ labeled feedback link/placeholder; glossary canonical evidence-term headings/anchors and links; zh/en parity (contract §2.8; SC-005/FR-025/FR-030/FR-032/FR-033);
- `frontier.md` validates against `contracts/frontier-frontmatter.schema.json`; required sections; `as_of` present; if `as_of` >12 months, `reviewed_at` ≤12 months old or `historical: true` (SC-023);
- every chapter has ≥1 `models`/`values`; all models/values covered by `mental_models.md`/`values.md` (SC-020/SC-025);
- `math` chapters `self_check: true` and closing self-check; balanced `$`/`$$`; pre-rendered KaTeX markup; Mermaid source retained with local assets no CDN; images exist; SUMMARY uses level-1 Part Titles (`##`/`###` rejected), has all expected targets with no duplicates and exact approved order;
- discovery elements (FR-016, Constitution VIII): **every chapter across all six paths and both languages** has 2–3 recommended (at least 2 enforced) `停下来想一想` / `Stop and Think` blocks, insight naming (`你刚才发现了什么` / `What did you just discover?`), and thinking-moves footer (`这一章你练的思考动作` / `Thinking moves you practiced in this chapter`); a chapter with display formulas (`$$`) must carry an anchor line (`忘了…重新走一遍` / `If you forget this formula, walk back through … and rebuild it`); an evidentiary label must appear within 2 sentences of a source citation; voice warnings match 显然/简单/只需 and obviously/simply/just at word boundaries;
- readability assessment: SC-002 ≥90% of chapters pass (English Flesch-Kincaid Grade ≤ 12; Chinese measured by the FR-024 natural-prose metrics — mean sentence length, short/long-sentence ratios); SC-019 path-level FR-024 aggregate also passes; results recorded; SC-014/SC-019/SC-024/SC-025 editorial gates reviewed;
- prose-style metric (FR-024 revised): connected natural paragraphs are expected; the former Chinese ≤20-character sentence cap is retired. Validator warns if average sentence length <20 characters, >30% of sentences are ≤12 characters, or >15% exceed 60 characters. Avoid one-sentence-per-line fragments, performative intimacy, empty slogans, and "显然/简单/只需" / "obviously/simply/just".

**Phase 21 advisory layer (live, 2026-12-26)** — the first six are warning-level (advisory, never changing the exit code) unless noted: measured reading time from the language constants with `estimated_read_minutes` demoted to a hint (T223); unlisted-markdown/orphan guard — **error level** (T224); zh/en Part-label uniqueness + README/introduction/learning_path label consistency (T225 — the known 生活/人生 near-collision warns once until the R1 fix, T237); pyramid advisory subset — apex preview, heading-claim, first-sentence reports (T226); model-tag↔body linkage report (T227); `synced-to-spec:` freshness stamps — **error level** (T228). Recorded Phase 21 baseline (2026-12-26; **historical — current baseline is 0 errors, 0 warnings after T264's tiered re-baseline**): **0 errors, 392 advisory warnings** — apex-preview 108, measured reading time 108 (all chapters exceed the 5.0-minute SC-008 ceiling — the one-time re-baseline decision input before the SC-030 pilot), model-tag 105, heading-claim 47, first-sentence 23, R1 pair 1. These counts are the Phases 22–24/29 editorial backlog, quantified; each warning line carries file:line and a `→ fix:` hint.

**Planned, not yet built** (do not report these as enforced until they land): zero-skip numeric-antecedent heuristic for lim/Σ/derivative/integral display formulas (T262, Phase 29); kernel-page D3 budget gates via the measured constants (T247, Phase 25); 118/9 count + renamed-ID link checks (T257, Phase 28). Semantic quality (grouping, dialogue, jargon density, Feynman restatement, slop red-lines) stays editorial review per SC-019/FR-024.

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

## 8. SC-030 pre-registered reader pilot (numeric gate)

**Spec**: SC-030 as rewritten 2026-12-24 (D2-A). This pre-registered numeric gate supersedes the slice-era 3–5 reader stopgap (SC-001/SC-011, whose editorial-judgment caveat no longer applies once this pilot runs). **Thresholds are fixed BEFORE the pilot and are never re-declared afterward.**

- **Population**: 8–12 初三 readers (finished grade 9 or equivalent), anonymous labels only (`reader-1`, `reader-2`, …; Slice Evidence Protocol anonymity rule).
- **Instrument**: a fixed comprehension item set (pass rule ≥6/8) drawn from the selected path's `graph.json` `assessment_point` criteria (observable criteria); one verification-card task scored **accept / reject / defer** against a written rubric; misconception items measured pre and post.
- **The four numeric rules — all must hold to pass**:
  1. a strict majority of enrolled readers each score ≥6/8 on both the immediate and day-7 sets. Count readers meeting both thresholds, not averages across readers.
  2. a strict majority choose the keyed action and justify it with evidence. Before administration record the claim, evidence, correct action and required reason. Accept supported claims, reject contradicted claims, defer unresolved claims. For example, if the mean rose but one score fell, reject “everyone improved” and cite the falling score. An action without its reason earns no credit.
  3. on identical pre/post misconception probes, sum incorrect responses over paired readers. Post minus pre must be ≤0.
  4. for each chapter, take the median of observed minutes from opening to finishing the reading, excluding separately timed exercises and breaks. Require ≤12 minutes outside math and ≤20 for math. Do not substitute predicted reading time.
- **Timing**: 7-day delayed re-check on the same items, followed by one unseen application in a different setting. Report the transfer result separately from the four rules ([Butler, 2010](https://pubmed.ncbi.nlm.nih.gov/20804289/)). Any missing required observation leaves the verdict pending. Freeze the chapter, item texts, keys, probes and rubric before enrollment. The pilot runs on the shipped 108-chapter book plus the kernel/loop pages (`world_logic.md` / `independent_capability.md`, Phase 25) and **precedes** the 118/9 migration and any path-ID rename (Phase 28).
- **Static boundary**: paper/offline administration; no runtime scoring, no in-book quiz UI — this is a validation gate, not a product feature.
- **Recording**: item sets, rubric, raw scores, and the go/no-go verdict are recorded here (dated) and mirrored in spec.md SC-030; the R1 label fix (实践·Practice) must land before the pilot (Phase 24, T237).
- **SC-008 one-time re-baseline (T264, 2026-12-26)**: measured baseline had all 108 chapters over the original 5.0-minute ceiling (zh median 7.7 / max 14.1 min; en median 9.0 / max 19.7 min; non-math max 11.1 min; math max 19.7 min). Decision — layered tiers: **non-math ≤ 12 min, math ≤ 20 min**; rationale: math chapters carry numeric-first derivations and zero-skipped-step chains, while non-math chapters remain compact; thresholds are now frozen and rule 4 uses the applicable tier cap.

## 9. Multilingual navigation validation

**Spec**: FR-011/SC-007/US6; contract: `contracts/navigation-contract.md`; model: `data-model.md` §7.

### Automated checks

```bash
mdbook build
python3 scripts/fix_book_urls.py
python3 scripts/validate_book.py
python3 -m unittest discover -s tests -v
node --test tests/test_language_nav.mjs
```

Expected:
- `mdbook build` exits 0; `validate_book.py` reports `OK` for 108 chapters, graphs, frontiers, support pages, SUMMARY, and built HTML.
- `tests/test_language_nav.mjs` passes language detection, exact/nearest/home resolution, root-page selection, and TOC replacement/route-index cases (no npm dependencies).
- The current suite has 91 Python tests, including reading-material checks, and 12 Node tests.
- Built HTML links `assets/js/lang-switch*.js` and `assets/css/lang-switch*.css`; every supported language has a built `introduction.html` home.

### Manual/browser smoke

Use `mdbook serve` (or a local HTTP server for `book/`) and verify:

- [ ] Open `zh/introduction.html`: sidebar DOM contains only `总览` + Chinese Part Titles/chapters; no English `.part-title` or English chapter link remains in `#mdbook-sidebar` (check in devtools, not just visually).
- [ ] Open `en/introduction.html`: sidebar DOM contains only `总览` + English Part Titles/chapters; no Chinese entries remain in the DOM.
- [ ] The language menu in the menu bar lists `简体中文` and `English`; the active language is marked; root page has no active marker.
- [ ] From `zh/life/04-after-action-review.html`, choose English → lands on `en/life/04-after-action-review.html` with English TOC and content.
- [ ] From `en/math/01-probability-intuition.html`, choose 简体中文 → lands on `zh/math/01-probability-intuition.html`.
- [ ] Open the bilingual root `/` and choose a language → lands on that language's `introduction.html` home.
- [ ] Simulate a missing target page in a temporary copy of `book/` (or rely on the core fallback unit tests): switching falls back to the nearest translated page in the same path, then the target language home; no dead link.
- [ ] mdBook state after replacement: active link is highlighted, chapter fold toggles still work, sidebar scroll position is preserved, and `on-this-page` header rows still appear under the active chapter.
- [ ] Keyboard: Tab to the language menu, Enter/Space opens, Escape closes and returns focus; focus outline is visible; `aria-current` marks the active language.
- [ ] Mobile/narrow width: sidebar toggle and language menu remain usable; no layout overlap.
- [ ] Browser console has no errors; network panel shows no external CDN/third-party requests; right-side page TOC still renders on wide screens and follows the current page's headings.
- [ ] `mdbook serve` does not run `fix_book_urls.py`; use the clean build → `fix_book_urls.py` → validator flow for final canonical/OG metadata checks.

### Notes

- Search remains mdBook's global search index; filtering search results by language, remembering the last language across visits, and server-side redirects are deferred (out of scope for FR-011/SC-007).
- The bilingual `src/SUMMARY.md` is intentionally retained as the single source of truth; the language menu and dynamic TOC replacement are client-side and work offline.

### Recorded verification run (2026-12-20)

- `mdbook build` exit 0; `python3 scripts/fix_book_urls.py` normalized 137 HTML files; `python3 scripts/validate_book.py` OK for 108 chapters/graphs/frontiers/support pages/SUMMARY/built HTML.
- `python3 -m unittest discover -s tests -v` 44/44 passing (41 existing + 3 language-nav built-HTML fixtures).
- `node --test tests/test_language_nav.mjs` 12/12 passing.
- Browser smoke (Playwright/Chromium, local HTTP server): `zh/introduction.html` TOC Part Titles are Chinese-only and `en/introduction.html` English-only; language menu lists `简体中文` / `English` with correct `aria-current`; Escape closes menu and returns focus; exact switch `zh/life/04-after-action-review.html` → `en/life/04-after-action-review.html`; root `/` menu has no active marker and selects `zh/introduction.html`; active link and `on-this-page` preserved; no page/script errors or external CDN requests.

## 10. Six-path module review (Decisions 22 and 34, target edition)

**Spec**: FR-031, SC-026; **contract**: `contracts/authoring-contract.md` §2.7/§2.9; **decision matrix**: `research.md` Decision 34; **data model**: `data-model.md` `ModuleValueClaim`.

### Commands after implementation

```bash
mdbook build
python3 scripts/fix_book_urls.py
python3 scripts/validate_book.py
python3 -m unittest discover -s tests -v
node --test tests/test_language_nav.mjs
```

Expected after Decision 22 implementation:
- `validate_book.py` reports OK for **118 chapters** (math 14 + 5 non-math paths × 9 per language; 59 per language), 12 graphs/frontiers, **9 support pages per language**, SUMMARY, and built HTML.
- Non-math paths each have order-5 stage review section (`## 阶段复习` / `## Stage review` with `<details>` and remediation routing) and order-9 comprehensive review; validator non-math `final_order` is 9.
- Every content module has a Decision 34 row; every primary model resolves to a same-path graph `mental_model` node and a `mental_models.md` entry; zh/en slugs, order, titles, graph node/edge IDs, and frontier/support structures mirror.
- Baseline parity defects are zero: no English chapter links to a Chinese `mental_models.md` fragment; no CJK leaks in English chapters; SUMMARY link text matches chapter titles; no stale `src/en/natural-world/` or `src/en/self-life/`.

### Editorial review checklist (per module)

- [ ] Matrix row exists with one optimal value claim, primary best-fit model, secondary models, named alternative, evidence status, scope/limits, failure mode, and disposition.
- [ ] Weighted value rubric ≥20/27 with no criterion at zero; module is not retained only for topic popularity.
- [ ] Primary model passes the five-part test (simulation, counterfactual leverage, structural correspondence, scope/falsifiability, generativity).
- [ ] Metaphor is not used as a primary model; if used as an example, its limits are stated.
- [ ] Claims use appropriate evidence caveats (e.g., strong/moderate/contested/normative-practical) and no absolute “best in field” language.
- [ ] Ownership matrix respected: overlaps cross-link rather than re-teach; path charter respected.
- [ ] Retired baseline content has a disposition in Decisions 22e and 34; valuable material is preserved as a section/example or explicitly dropped.
- [ ] All existing gates pass (FR-016 reconstruction markers, FR-020 knowledge check, FR-021 template, FR-027 graph/Mermaid, FR-028 frontier, FR-029 mastery loop, FR-008 cross-path links, SC-002/SC-019 readability, parity/build invariants).

### Baseline note

The 2026-12-20 verification record above remains the **historical baseline** (108 chapters, 44 Python tests, 12 Node tests at that date; current suite is 91 Python + 12 Node tests) until Decision 22 is implemented. Do not report target counts (118 chapters) as achieved before the implementation run passes; record the new run here after rollout.

**Phase 21 update (2026-12-26; historical baseline, superseded by Phase 30)**: the validator error contract landed — file:line locations + `→ fix:` hints on the hottest checks, a single verdict line (`OK — 0 errors, N warnings (advisory)` / `FAIL — N errors, M warnings`), documented exit codes 0/1/2, `--verbose`, crash-safety wrapper, ERROR/WARN prefixes aligned across `validate_book.py` / `fix_book_urls.py` / `mathpunc_compat.py` — plus six advisory/guard checks (T223–T228) and the break-it-on-purpose worked example (§4.5). 65 Python tests were green at that time (81 now); full canonical pipeline then `OK — 0 errors, 392 warnings (advisory)` (now `0 errors, 0 warnings` after T264); the 392 warnings were the quantified Phases 22–24/29 editorial backlog (all 108 chapters exceeded the 5.0-minute measured reading-time ceiling — the SC-008 one-time re-baseline decision input before the SC-030 pilot).

## 11. World-logic, practice-feedback, and AI-era capability review (Decision 23; implemented 2026-12-26)

**Spec**: FR-032/FR-033, SC-027; **contract**: `contracts/authoring-contract.md` §2.8/§2.10/§2.11; **decision/research**: `research.md` Decisions 23/24; **data model**: `WorldLogicLensMap`, `CapabilityFramework`, `PathPracticeProject`, `PracticeFeedbackPrompt`.

### Commands after implementation

```bash
mdbook build
python3 scripts/fix_book_urls.py
python3 scripts/validate_book.py
python3 -m unittest discover -s tests -v
node --test tests/test_language_nav.mjs
```

Expected after Decision 23 implementation (confirmed 2026-12-26 — see the recorded run below):
- Target support pages: **nine per language**, including `world_logic.md` and `independent_capability.md` with required H2 skeletons in both languages; `validate_book.py` reports OK; no orphan/unlisted markdown under `src/<lang>/` (stale `src/en/natural-world/`, `src/en/self-life/` removed).
- Keep 实践 / Practice and `common-sense` through SC-030. At migration verify 创造 / Craft and `craft`. Keep six paths and existing frontmatter fields.
- Every path’s final review chapter has `## 路径实践项目` / `## Path Practice Project` (math `14-comprehensive-self-check.md`; non-math target `09-comprehensive-review.md`) before its closing knowledge check/self-check; full project briefs live in `independent_capability.md` and are linked from `learning_path.md`.
- New/reshaped content modules have a compact practice-feedback prompt inside existing `## 实践应用` / `## Practical Takeaway` (no heading rename; math integrated with `自己重新发明` / `Reinvent It Yourself`); full protocols/templates remain on the capability page.
- All existing gates pass: headings/templates/reviews, evidence labels/misconceptions, cross-path links, graph/Mermaid/frontier, bilingual parity, readability, build invariants, no runtime AI/interactive quiz/external link dependency.

### Editorial review checklist

- [ ] `world_logic.md`: five layers + cross-layer mechanisms; each mechanism has evidence status, scope/limits/failure mode, and rival/contested framing; minimal-kernel H3 (five invariants + growth/verification loop) and derivation H3 present; FR-005 pairs cover all six target paths (incl. `math`); the 3×6 lens labels are deferred overlay names, not path identities; six path lenses link by path/concept, not chapter numbers; explicit “map, not a grand theory / not a summary of the referenced book.”
- [ ] History-of-ideas thread: five beats, disclosed selection criteria, named omissions, ≥1 non-Western/global thread; no canon/whig/presentism/first-discoverer myth; no worldview preaching; path independence preserved.
- [ ] `independent_capability.md`: 8 observable outcomes mapped to self-checks; practice-feedback loop includes independent-first, external feedback with solitary fallbacks, internal-signal caveat, spaced re-test; printable templates are print-friendly.
- [ ] AI verification: provenance/citation checks, independent reproduction, verifiable-vs-unfalsifiable/value distinction, stop/escalation rules, appropriate reliance, never model-as-ground-truth; status/date labels; no instant-expert-verification promise; six domain cards present.
- [ ] Taste rubric: validity gate, diagnostic criteria, exemplar comparison/rationale, no weighted score, domain-specific/not contrarian; examples distinguish craft from mere preference.
- [ ] Six path projects: each compact block has scenario 在哪儿用 verb gloss + goal, deliverable, success criteria, feedback source, and link to full brief (timebox, AI-use rule, safety/privacy stay on the brief); projects fit the SC-008 tier/readability budget (no full worksheets in chapter).
- [ ] Sequencing/cleanup: compact path-project blocks exist on the 12 shipped path-end review chapters (baseline 08 / math 14, T265); the validator heading check is gated to non-math order 9 and math order 14 (T267, never the 8-chapter baseline); Decision 22 new/reshaped practical-takeaway practice-feedback prompts remain forward-bound to the 118/9 migration (baseline backfill tracked separately); stale duplicate dirs removed; baseline parity defects zero; SUMMARY link-text-vs-title check planned/implemented.
- [ ] Static boundaries: no runtime AI/online service/interactive quiz/scoring; no required external link for understanding; readings/further reading optional; all links/images resolve in both languages.
- [ ] Minimal-kernel detail discipline: four supplemental invariants/capabilities annotate existing mechanism/outcome tables (no parallel lists); no new support page/path/frontmatter/rename; coverage gaps logged rather than added as paths; `introduction.md` has kernel-first reading mode.

### Hamming methodology intake (2026-12-26 spec sync)

Session 2026-12-26 absorbs 《The Art of Doing Science and Engineering》 (Richard Hamming) into existing FRs with zero new paths/pages/frontmatter/machine gates. Operational checklist additions (editorial):

- [ ] Where a chapter uses a representation shift (coordinates/metric/space/symbol/scale/domain), it names the shift, what becomes easier, what is lost, and links back to the original scene (FR-016); body stays within budget.
- [ ] Historical-context and history-of-ideas narratives show the preparation that made a turning point recognizable and name instructive failed/superseded attempts where the record supports it; no lone-genius/hero story (FR-021/FR-032(d)).
- [ ] Each core concept carries the three hooks — simplest case, fundamental invariant/model, another context (FR-029(b)).
- [ ] Model/simulation/chart-derived claims check assumptions, input quality, and why the model should track reality, and include at least one internal redundancy check (FR-033(c)); problem framing includes the worth-solving check (FR-033(a)).
- [ ] Admission uses the fundamentals test (durable + derivable) and the Content Ownership Map records it (FR-035/SC-029); "You get what you measure" keeps numeric gates paired with the four-layer acceptance chain.

### Recorded verification run (2026-12-26 — Phase 25 kernel layer)

- **Canonical pipeline (Phase 25 historical run)**: `mdbook build` (exit 0) → `python3 scripts/fix_book_urls.py` (141 HTML files normalized) → `python3 scripts/validate_book.py` → **`OK — 0 errors, 108 warnings (advisory)`** (superseded by the Phase 30 run with 0 warnings). All 108 warnings were the pre-existing measured-reading-time advisories (SC-008 one-time re-baseline decision tracked as T264); 0 errors.
- **Validator tests (Phase 25 historical run)**: `python3 -m unittest discover -s tests` → **77 tests OK** (70 prior + 7 new T247 fixtures: missing kernel page, missing required H2s for world_logic / independent_capability, checklist count, D3 budget, path-brief word budget, support-page parity); current suite is **81 tests** after Phase 30's 4 fixtures. `node --test tests/test_language_nav.mjs` → **12 pass / 0 fail**.
- **Support pages**: **nine per language** shipped — `introduction → learning_path → world_logic → independent_capability → mental_models → values → about-hello → faq → glossary`; new pages build at `book/{zh,en}/world_logic.html` and `book/{zh,en}/independent_capability.html`; SUMMARY/README/introduction/learning_path entries are live.
- **D3 budgets** (measured with the T223 units): `world_logic.md` zh 4,474 / 4,500 chars, en 2,646 / 3,000 words; `independent_capability.md` zh 4,810 / 7,000 chars, en 2,808 / 4,500 words; six English path project briefs 125–192 words each (cap 300).
- **One-Page Kernel Checklist**: 33 checkbox items in both languages (20 invariant prompts + 7 loop steps + 6 linked misjudgments; cap 35), every item linked; 7 required H2s + the 3 H3s under `如何使用这张地图` / `How to Use This Map`; zh/en heading structure, checkbox counts, and six path briefs mirrored.
- **7↔5 ownership map**: added to `mental_models.md` (zh/en, 8 rows incl. the planned `incentives-and-games` ID) before `接下来` / `Next`.
- **Spec at run time**: spec `Updated` 2026-12-25 and freshness stamps dated 2026-12-25; subsequently refreshed by the Session 2026-12-26 spec sync (stamps now 2026-12-26).

**Baseline note (updated 2026-12-26)**: the Decision 23/24 kernel layer is no longer planning-only; the nine-support-page set and its validator checks are implemented and green as recorded above. The 108-chapter baseline (math 14; non-math 8 per path) and path IDs/display labels (incl. `实践 · Practice`) remain unchanged; the 118-chapter/9-chapter migration and the `common-sense` ID rename stay post-pilot (Phase 28); in-chapter path-project blocks (T265), the gated heading check (T267), and the canonical Content Ownership Map (T266) are now shipped (Phase 30 Convergence, 2026-12-26).

### Recorded verification run (2026-12-26 — Phase 30 Convergence)

- **Canonical pipeline**: `mdbook build` (exit 0) → `python3 scripts/fix_book_urls.py` (141 HTML files normalized) → `python3 scripts/validate_book.py` → **`OK — 0 errors, 0 warnings (advisory)`** (the SC-008 tiered re-baseline retired the 108 measured-reading-time advisories); `python3 -m unittest discover -s tests` → **81 tests OK**; `node --test tests/test_language_nav.mjs` → **12 pass / 0 fail**; `git diff --check` clean.
- **T264**: SC-008 one-time re-baseline recorded (non-math ≤12 min, math ≤20 min; measured baseline 108/108 over 5.0 min; thresholds frozen); validator/data-model updated.
- **T265**: compact `## 路径实践项目` / `## Path Practice Project` six-field tables added to all 12 path-end review chapters (math/14 + five non-math/08, zh+en) and one project checkbox per path in both `learning_path.md`; `**实践反馈**` / `**Practice feedback**` prompts remain forward-bound to Decision 22 new/reshaped modules (none exist in the 108-chapter baseline; baseline backfill remains tracked separately).
- **T266**: canonical Content Ownership Map + SC-029 PASS verdict recorded in `research.md` (Decision 33).
- **T267**: path-project heading-presence validator check added (math order 14; non-math gated to Decision 22 order 9, never the 8-chapter baseline) + 3 fixture tests.
- **T268**: `about-hello.md` zh/en extended with the four-level progression and six-path/nine-support-page framing.
- **T269**: stale Phase 13–17 / mapping labels and AGENTS/plan status reconciled.


### Recorded verification run (2026-12-26 — Phases 31–32)

- **Canonical pipeline**: `mdbook build` (exit 0) → `python3 scripts/fix_book_urls.py` (141 HTML files normalized) → `python3 scripts/validate_book.py` → **`OK — 0 errors, 0 warnings (advisory)`**; `python3 -m unittest discover -s tests` → **81 tests OK**; `node --test tests/test_language_nav.mjs` → **12 pass / 0 fail**; `git diff --check` clean.
- **T270–T274 (Phase 31)**: representation-shift naming in math/04, math/08, nature/04, nature/05 + one linked kernel-check item (34 total; 7 misjudgments, ≤8); prepared-mind/failure narratives in six chapter pairs + world_logic threads; three retrieval hooks in six stage self-tests + learning_path; independent_capability worth-solving/model-validity/redundancy/measurement-caution extensions; Decision 33 fundamentals-test labels + contract §8.5/style-guide §7.2 records.
- **T275–T282 (Phase 32)**: stale counters reconciled (81 Python + 12 Node; historical 44/65/392/108 baselines labeled); contract v2.10 third required world_logic H3; attribution/affix/source fixes (nature/02, nature/06, common-sense/07, society/01/03, math/03); evidence-label/overclaim sweep (life/01–08, math/01–02, society/01/04); model-tag and boundary integrity (life/02, society/03, common-sense/07, mental_models); 初三 glosses (math/04, society/02, philosophy/03, nature/03); reconstruction/decision-loop completions (society/04, math/08, math/01–02, life/04); editorial cleanup (en/math/08, en/math/14, math/12, overloaded paragraphs).

## 12. Edition, routing and evidence checks (SC-026, SC-030–032)

Use §1 prerequisites from the repository root. Stop any live mdBook serve watchers before building. Run §10 commands in order. For a source inventory run this check in either edition.

```bash
python3 - <<'PY'
from pathlib import Path
editions = []
for lang in ('zh', 'en'):
    root = Path('src') / lang
    paths = {p.parent.name for p in root.glob('*/graph.json')}
    sixth = 'craft' if 'craft' in paths else 'common-sense'
    assert paths == {'math', 'nature', 'philosophy', 'society', 'life', sixth}
    counts = {p: len(list((root/p).glob('[0-9][0-9]-*.md'))) for p in paths}
    assert all(n == (14 if p == 'math' else 9 if sixth == 'craft' else 8)
               for p, n in counts.items())
    editions.append(sixth)
    print(lang, sixth, sum(counts.values()))
assert editions[0] == editions[1]
PY
```

Expect `common-sense 54` for each pilot language or `craft 59` for each target language. A mixed edition fails.

1. **Before §8.** Reconcile the passage, source, keyed answer and graph criterion in both languages. Check initial value versus accumulated change, distance versus displacement, torque versus propagation, steady incidence versus zero incidence, nominal versus real rates and failure to refute versus positive evidence. Log corrections and exclude unresolved items before freezing the eight questions. Report SC-030 separately for the selected path only.
2. **Review both editions separately.** Use [data-model §8](data-model.md) and [authoring §11](contracts/authoring-contract.md). Expect 48 scored chapters plus six transfer reviews per pilot language and 53 plus six per target language. Seven scores of 2 total 18 and fail. Raising C2 to 3 gives 20, eligible only with five model checks and complete evidence. Reject a zero even if the weighted total exceeds 20.
3. **Test wording outside the pilot.** Give the two US7 deadline prompts without labels. Record first choice and explanation. Expect Life for avoiding help and Craft for making a handoff usable. If one person chooses the same path twice, review the wording with them. Verify a revised personal choice separately from a tested artifact. Repeat the Craft test offline with unseen input and label the result independent.
4. **Trace all nine FR-039 rows in both languages.** Read Life 1–8 without following links. On a new example ask which observation could change the explanation. Reject answer keys that infer personality from one event, causation from correlation or mastery from recognition. Check intended-action accessibility versus backup-plan efficacy and recall versus resumption against Decision 34 sources.
5. **After migration only.** With external networking disabled, open each old and new local HTML page from Decision 34 and the remaining move inventory. Repeat under the hosted base path. Verify [navigation §5](contracts/navigation-contract.md), including fragments, split topics, the frontier, visible fallback links and language switching. Verify contents, introduction, map, model links, glossary and project labels against FR-005. Record failures by URL and language before releasing.

### Review verification record · 2026-12-26

Checked the bilingual passages in Math 13, Philosophy 7, Life 1, Practice 2, Society 2/5 and Nature 6–8. Include the Society and Nature graph criteria in future item selection. The current acceptance examples are 32 + 10 = 42 for total cost, 5 m traveled versus 1 m east, zero real return at equal nominal and inflation rates, and 3, 9, 27 expected new cases by generation with 40 cumulative including the index case. The simple-interest and compounding examples give 1,100 and 1,102.50 respectively.

The source inventory remains 54 chapters per language. These are editorial regression cases. The SC-030 observations, target model comparison and target routing checks are pending.

### Pilot baseline verification · T283–T284

Run `python3 scripts/audit_baseline.py` against the 108-chapter baseline before T252. The default check also verifies both language links, source indices, weighted scores, five checks, verdicts and unscored review coverage. After an intentional inventory refresh, update affected judgments and run the default check again. Match its digest to [Decision 34D](research.md#baseline-judgments--t284). A mismatch requires reviewing affected judgments before refreshing the inventory. Keep the archived baseline when the target edition replaces it.

Each language has 56 assessment criteria, 29 eligible model judgments, 19 held judgments and six unscored transfer cases. These counts give no SC-030 verdict. T219 remains open.

Verified the baseline with reading-time sync and check, mdBook build, URL normalization, full validation (0 errors, 0 advisories), 86 Python tests and 12 Node tests. The Mermaid and KaTeX preprocessors emitted version warnings during build. Separate temporary negative fixtures rejected blank criteria, duplicate assessment IDs and incorrect chapter links.

The five additional audit regression tests cover language totals, revision drift, scoring boundaries, evidence links and omitted project instructions. Run them separately with `python3 -m unittest discover -s tests -p test_baseline_audit.py`.
