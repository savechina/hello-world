# Quickstart — Hello World Knowledge Book (Plan Phase 1)

**Feature**: `001-general-knowledge` | **Date**: 2026-12-20 (baseline) / 2026-12-22 (Decision 22 plan) / 2026-12-25 (T215/T218 sync) / 2026-12-26 (Phase 25 run; Session 2026-12-26 sync)

`synced-to-spec: 2027-01-01` — downstream of `docs/specs/001-general-knowledge/spec.md` (sole authority; where this document and the spec disagree, the spec wins and the disagreement is a bug).

The [last verified public edition](../../../old/README.md) has 14 Chinese math chapters. Section 8 covers the registered 108-chapter bilingual pilot. Sections 10–12 cover the [118-chapter candidate](../../../REVIEW.md) with 创造 / Craft. Both bilingual books have six graphs, six frontiers and nine supporting pages per language. See the [edition decision](#edition-decision) before considering a switch. In earlier implementation notes, “shipped” refers to completion of a local development phase and provides no evidence of public deployment.

**Route check (T938, 2027-01-01).** Walked Math → Philosophy → Nature → Society → Life → Craft in both languages against the pre-change inventory. Direct entry, switching, hidden solutions and both Craft project options were checked; the final record is below under Phase 203.

## Main workspace · 2026-12-30

The 59-pair edition has moved to the main `src/` tree. Use `old/m1/` for the registered 54 pairs and `old/published/` for the earlier public site. Preserve the M1 instruments and scores. The workspace move changes no learner outcome or release decision. Earlier references to a separate candidate describe the migration workspace before 2026-12-30.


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
- `theme/head.hbs`: canonical, Open Graph, Twitter and JSON-LD metadata, plus the Google Analytics tag (`G-JBDQHSMGWL`) matching `boltdb-rs/docs`. `scripts/fix_book_urls.py` rewrites source `.md` paths in canonical/OG URLs to `.html` after build. `scripts/validate_book.py` allows that configured tag as the only external script.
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

On the local 108-chapter baseline, English math, the other five knowledge paths, and supporting pages `about-hello`, `faq`, and `glossary` are complete in both languages (Phases 13–17, T140–T196). Reader-facing pages present plain knowledge content — no curriculum-mapping table and no 初三 curriculum-alignment claims (clarification Q5).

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

Run the three commands below in the repository root for the 118-chapter book. After editing chapter prose, run `python3 scripts/sync_reading_times.py` first. For the complete review, run `python3 scripts/harness.py`. The registered edition builds separately under `old/m1/`.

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
- built HTML contains no visible YAML frontmatter leakage, no `.md` canonical/OG URLs, no raw `$...$`, no MathJax/external CDN references (the configured Google Analytics tag is the only permitted external script); custom `reader-theme.css`, `theme/pagetoc.css`, `theme/pagetoc.js`, local Mermaid init/runtime and copied KaTeX fonts are linked/present; generated `404.html` uses `<base href="/hello-world/">`;
- every chapter has ≥1 misconception + evidentiary label + traceable source + natural-prose/cognitive-load/voice compliance checks (SC-019) + recall hook + static knowledge check (FR-020);
- mid-path stage review at order 5 and path-end comprehensive review/self-check (FR-023/SC-018); mastery criteria + remediation routing in reviews + static progress checklist in `learning_path.md` (FR-029/SC-024);
- every path has ≥1 historical timeline (SC-003, Mermaid preferred);
- `graph.json` validates against `contracts/graph.schema.json`; all chapter `concepts`/`assessment_points` resolve; no dangling refs; prerequisite edges acyclic; cross-path edges resolve; the path-level rendered Mermaid graph matches `graph.json` nodes/edges (SC-022);
- both bilingual books have nine supporting pages per language including `world_logic.md` and `independent_capability.md`. Check `about-hello` required H2 sections; FAQ labeled feedback link/placeholder; glossary canonical evidence-term headings/anchors and links; zh/en parity (contract §2.8; SC-005/FR-025/FR-030/FR-032/FR-033);
- `frontier.md` validates against `contracts/frontier-frontmatter.schema.json`; required sections; `as_of` present; if `as_of` >12 months, `reviewed_at` ≤12 months old or `historical: true` (SC-023);
- every chapter has ≥1 `models`/`values`; all models/values covered by `mental_models.md`/`values.md` (SC-020/SC-025);
- `math` chapters `self_check: true` and closing self-check; balanced `$`/`$$`; pre-rendered KaTeX markup; Mermaid source retained with local assets no CDN; images exist; SUMMARY uses level-1 Part Titles (`##`/`###` rejected), has all expected targets with no duplicates and exact approved order;
- discovery elements (FR-016, Constitution VIII): **every chapter across all six paths and both languages** has 2–3 recommended (at least 2 enforced) `停下来想一想` / `Stop and Think` blocks, insight naming (`你刚才发现了什么` / `What did you just discover?`), and thinking-moves footer (`这一章你练的思考动作` / `Thinking moves you practiced in this chapter`); a chapter with display formulas (`$$`) must carry an anchor line (`忘了…重新走一遍` / `If you forget this formula, walk back through … and rebuild it`); an evidentiary label must appear within 2 sentences of a source citation; voice warnings match 显然/简单/只需 and obviously/simply/just at word boundaries;
- readability assessment: SC-002 ≥90% of chapters pass (English Flesch-Kincaid Grade ≤ 12; Chinese measured by the FR-024 natural-prose metrics — mean sentence length, short/long-sentence ratios); SC-019 path-level FR-024 aggregate also passes; results recorded; SC-014/SC-019/SC-024/SC-025 editorial gates reviewed;
- prose-style metric (FR-024 revised): connected natural paragraphs are expected; the former Chinese ≤20-character sentence cap is retired. Validator warns if average sentence length <20 characters, >30% of sentences are ≤12 characters, or >15% exceed 60 characters. Avoid one-sentence-per-line fragments, performative intimacy, empty slogans, and "显然/简单/只需" / "obviously/simply/just".

**Phase 21 advisory layer (live, 2026-12-26)** — the first six are warning-level (advisory, never changing the exit code) unless noted: measured reading time from the language constants with `estimated_read_minutes` demoted to a hint (T223); unlisted-markdown/orphan guard — **error level** (T224); zh/en Part-label uniqueness + README/introduction/learning_path label consistency (T225 — the known 生活/人生 near-collision warns once until the R1 fix, T237); pyramid advisory subset — apex preview, heading-claim, first-sentence reports (T226); model-tag↔body linkage report (T227); `synced-to-spec:` freshness stamps — **error level** (T228). Recorded Phase 21 baseline (2026-12-26; **historical — current baseline is 0 errors, 0 warnings after T264's tiered re-baseline**): **0 errors, 392 advisory warnings** — apex-preview 108, measured reading time 108 (all chapters exceed the 5.0-minute SC-008 ceiling — the one-time re-baseline decision input before the SC-030 pilot), model-tag 105, heading-claim 47, first-sentence 23, R1 pair 1. These counts are the Phases 22–24/29 editorial backlog, quantified; each warning line carries file:line and a `→ fix:` hint.

**Checks in the bilingual editions.** T262 flags possible missing numerical steps before calculus formulas. T247 measures the length of the two shared guides. T257 checks the candidate's 59 pairs and transferred links. A reviewer still has to judge whether a reader can supply each step and apply the explanation to a changed case under SC-019 and FR-024.

Recorded slice validation run (2026-12-20, local, 14-chapter slice, post-analysis remediation): `mdbook build` exit 0 with mdBook 0.5.4; `scripts/fix_book_urls.py` normalized canonical/OG URLs in 22 HTML files; `python3 scripts/validate_book.py` OK (14 chapters, graph, frontier, support pages, SUMMARY, built HTML) with 0 warnings; `python3 -m unittest discover -s tests -v` 32/32 passing; Chinese FR-024 natural-prose metrics: 1946 sentences, mean 27.4 chars, 17.4% ≤12 chars, 4.0% >60 chars; validator enforces ≥2 停下来想一想 blocks per chapter, insight naming (你刚才发现了什么), thinking-moves footer (这一章你练的思考动作), formula anchor lines, evidence-label proximity to source citations, and the reader-page plain-knowledge constraint (no curriculum standards/textbook-edition references). Browser smoke (prior 9-chapter run): sidebar shows both Part Titles (`中文 · 开始阅读`, `中文 · 数学路径`) with no mdBook auto-numbers; right-side page TOC renders with active highlight at 1500px, hides at 1200px; Mermaid runtime loads only on diagram pages and renders SVG (introduction loads no Mermaid runtime); generated `404.html` has `<base href="/hello-world/">` and loads custom assets without 404s. Editorial owner sign-off for SC-019 (T069B) was recorded 2026-12-20 by the repository owner, closing the editorial gate.

## 6. Offline sanity check

Open `book/index.html` with the network disabled. Check the pre-rendered formulas, local pictures, search and language controls. With JavaScript enabled, open a diagram to check the local Mermaid runtime. Repeat a moved link with scripts disabled. The two choices for `zh/common-sense/01-balanced-life.html` must still lead to the energy and proofreading examples.

## 7. Post-publish smoke checklist and rollback runbook

Use this section only after the [recorded decision](#edition-decision) permits publication. The active HOLD blocks Pages, the downloadable book and deployment. Do not distribute a preview or an earlier workflow artifact in place of an approved release.

Before an authorized switch, compare a fresh readback of the current public site against the [recovery archive](../../../old/README.md). Preserve the current public copy if it has changed. Follow §12 for the clean builds, rehearsal and decision checks. Record the actual site identifier used for rollback.

After an authorized deployment to [the book site](https://savechina.github.io/hello-world/), check the following.

- [ ] The site root and the expected reading pages, styles, scripts, local fonts, pictures and graphs are retrievable under `/hello-world/`. Compare returned files to the approved candidate. Exclude the non-served build marker. Check the downloadable book against the entire approved tree, including `.nojekyll`. Keep review and trial materials out of both outputs.
- [ ] Open a Chinese and an English introduction, all six paths and a review. Search for 导数, open the result and switch languages. Confirm the current chapter is visible in the sidebar. Try the recovery links on a missing nested URL from a narrow screen.
- [ ] Check the public math bookmarks and the two M1 lists separately. Test one renamed chapter, one moved section and a split topic with both choices. Verify the meaning of each destination.
- [ ] Check the chapter numbers and the right-side contents at widths above and below 1,440 pixels. On a shared page verify the language, title, description, canonical and Open Graph addresses. Test a formula, a diagram and a local photo, then repeat the offline checks in §6 using the download.

**If a delivery fails**, check what readers can actually reach. If the original site is still intact, retain it. If the replacement is faulty, restore the entire last verified public output, following [the recovery procedure](../../../old/README.md). Replace the whole tree to remove candidate-only files. Compare the restored bytes and old bookmarks with the pre-switch capture. Record the failed check, affected URLs and restored identity. Keep the failed candidate and its download out of circulation pending a corrected build and a new decision. The frozen M1 build is for pilot reproduction only.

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


### 入组前校正 · 2026-12-27

本轮使用 **M1 原题纸和判分规则**，配套书稿为 `5d69619b1782a9e47fae2f01a9f39bffc0c53b1b456b689f8f6e620d886b0bfc`，取代下方登记时的原书稿。以 `python3 scripts/audit_baseline.py` 输出为准。原始提交保留供复核。入组前已复核[六条路径的发现与推导](reconstruction-review.md)，包括圆周角、导数、积分和信贷条件的校正。另见[六条路径的独立应用题复核](independent-review.md)。初评暂缓的 19 对章节中，15 对在复评时通过，另 4 对改写后按限定的教学目标通过编辑复核。所有读者统一使用校正版。仅主持人可查看[七种模拟视角](pilot/simulation.md)。模拟不计入 SC-030。

**发放前复核**　当前暂停发放，既有离线包未经本轮复核。只用目录页和主持人核对单均标有 `5d69619b1782` 的版本。旧解压目录可能留有旧核对单，请把新压缩包解压到空目录。书稿、题纸和匿名观察记录分开管理。[终审记录](pre-migration-review.md)仅供编辑。编辑复核本版时可运行 `python3 scripts/verify_claims.py`，需本地 Z3 命令行。它只核对指定的形式命题，不能替主持人判卷。

**读者离线包**　在仓库根目录运行 `python3 scripts/pack_m1_reader.py`。脚本核对登记书稿后在临时目录构建，输出 `dist/M1/M1-reader.zip`。收回前测后，给读者这一份压缩包。完整解压后用浏览器打开 `index.html`，保留同目录的字体、图表和脚本。按目录顺序阅读两页指南和数学 01–14 章。包外引用保留文字，章内自测照常折叠。主持人打印包另存，不能一起发放。

**主持人打印辅助材料**　[两页核对单](pilot/host.html)按 A4 原尺寸打印，每组一份，关闭页眉页脚。第 1 页按匿名编号配对，第 2 页按章排序。它只辅助人工汇总，原始记录、题纸与判分以 M1 为准。每位读者另备观察记录一份、判断题两份、理解题两套、求证卡与迁移题各一份。请分场次保管，切勿整包交给读者。

**T253–T254 离线复核**　[复核说明](pilot/checks.md)列出匿名输入、逐人配对、按章中位数和缺测处理。在仓库根目录运行 `python3 scripts/check_m1.py` 可只查源材料，无观测时保持 PENDING。数值结果供对账，正式结论由主持人核对原件后登记。

**附加描述统计**　另建仓库外 CSV，表头为 `id,q7_now,q7_later,q8_now,q8_later`。核对固定名单，每人一行，按原判分填 1、0，缺测填 NA。运行 `python3 scripts/calculus_study.py --m1 /path/to/items.csv`，逐题报告两场正确数、缺测数、有效配对数与两场都正确数。脚本无法检查名单是否漏人。判定仍用下方登记规则。[换题推导诊断](pilot/reconstruction/README.md)另行实施。

### M1 · 2026-12-26 数学试读登记

**状态为 PENDING，尚未招募或测量。** T219 本地提交 `45b7f1704f80a41dbf3e8ba6867f21fa65137ab1`，书稿指纹 `50c9b1a77edcc1afc9420441aa43ec5aa7da0a0ebf3ea261bea8f6e8faa68454`。本次选中文数学路径，13 个教学章均通过 [T284](baseline-audit/math.md) 的编辑评审。另读第 14 章复习及中文世界内核、独立能力两页。适用范围仅限这条路径和这个版本。

#### 主持顺序

1. 在阅读前登记 8–12 名完成初三或同等水平的读者。只分配 reader-1 至 reader-N，不记录姓名、学校或联系方式。固定分母，不以完成人数替代。主持人逐份打印，题纸和答案分开保管。每人一份[观察记录](pilot/observer.html)。本节和答案仅供主持人查看。
2. 阅读前发[判断题](pilot/probes.html)，收回后再读两页指南及数学 01–14，可分次完成。逐章记录从打开到读完的时间，扣掉练习、休息和跨次间隔。两页指南不计入章节时间。保留未取整的净分钟数。
3. 读完第 14 章当天立即再发相同判断题，收回后发[理解题](pilot/questions.html)和[求证卡](pilot/card.html)。独立闭卷纸笔作答，主持人不提示，不公布答案。
4. 即时测验后第 7 天，发全新的同版理解题纸。收卷后才发[迁移题](pilot/transfer.html)。不提前展示题目、答案或评审材料。任一场次缺失或偏离规定时点，记录偏差，保留待定状态。

#### 八道理解题与答案

按 [双语清单](baseline-inventory.json) 中的章节和考核点追溯正文、来源及答案。两种语言均已核对相关概念、例题与自测，以下新题仅施测中文。每题 1 分，所列要点全部满足才得分。接受等价推理，答错或明确回答不知道计 0 分，未观察到的回答记 NA。

1. **第 01 章** `explain-gamblers-fallacy`。一个公平转盘一半红、一半蓝，每次独立。连续四次红，下次蓝的概率是多少？解释原因，再举一个前次结果会改变下次概率的例子。
   - 评分依据为1/2，独立使历史结果不改变下一次概率。举出有依赖的例子，如从红蓝各一球中抽球不放回。
2. **第 02 章** `interpret-spread`。两条路线各走四次。甲用时 8、8、8、8 分钟，乙用时 4、6、10、12 分钟。比较平均用时和超过 9 分钟的次数。若怕迟到，这四次记录更支持选哪条？
   - 评分依据为均为 8 分钟，甲 0 次，乙 2 次。选甲，指出同均值下乙用时更分散或超时更多。
3. **第 03 章** `compare-linear-exponential`。第 0 轮甲有 3 张卡，此后每轮加 3 张。乙从 1 张开始，每轮翻倍。乙第一次比甲多是第几轮？写出比较过程。
   - 评分依据为第 4 轮。甲依次为 3、6、9、12、15，乙为 1、2、4、8、16。须能排除更早轮次。
4. **第 05 章** `measure-with-similar-triangles`。同一时刻在水平地面上，竖直的 2 米标杆投影长 3 米，竖直旗杆投影长 12 米。写出比例，求旗杆高度并解释为什么能这样对应。
   - 评分依据为2/3 = 高/12，得 8 米。同一时刻阳光近似平行，两直角三角形相似，高对应高，影长对应影长。
5. **第 09 章** `build-counterexample`。有人说，两个正整数的和是偶数，它们就一定都是偶数。请举一例检验并解释它怎样推翻这句话。
   - 评分依据为如 3 + 5 = 8。和是偶数但两数都是奇数。任一满足前提却推翻结论的例子均可。
6. **第 11 章** `state-domain-assumptions`。一卷丝带长 24 米，做一枚徽章用 3 米。用 24 − 3n 表示做完 n 枚后的余量。n 能取哪些值？写出使模型成立的一项条件。
   - 评分依据为0 到 8 的整数，且说明一项条件，如每枚恰用 3 米、无额外损耗或不补货。
7. **第 12 章** `explain-derivative`。一张路程随时间变化的图，横轴为秒，纵轴为米。第 3 秒末的切线经过 (2, 5) 和 (4, 13)。求此刻速度大小，并解释为什么用这条线。
   - 评分依据为(13 − 5)/(4 − 2) = 4 米/秒。切线斜率给出该点的瞬时变化率，两点在切线上。
8. **第 13 章** `connect-rate-and-area`。容器起初有 7 升水，随后 4 分钟净流入速率恒为每分钟 3 升。速率图下的矩形面积表示什么？最后有多少水？水量曲线在第 2 分钟的斜率是多少？
   - 评分依据为面积是净增加量 3 × 4 = 12 升，末量 19 升，斜率为净流入速率 3 升/分钟。

#### 求证、误区和迁移

**求证卡**　同一组四位同学，两次测验满分均为 10 分。按同一顺序，第一次得分为 5、6、7、8，第二次为 7、7、8、7。有人说“全组平均分上升，每个人都进步了”。请选择接受、拒绝或暂缓判断，写出支持你选择的具体记录。

正确行动为拒绝。第 4 人从 8 分降到 7 分，足以推翻全称结论。必须同时给出行动及该反例才得 1 分。只算出均值从 6.5 升至 7.25 不得分。

**前后测**　两次题序和措辞一致。逐项判断，答错或明确表示不确定记 1 个错误，答对记 0 个错误。

1. 每次独立抛一枚公平硬币，连续三次正面后，下一次更容易出反面。（错）
2. 两组数的平均数相等，最大值和最小值之差仍可能不同。（对）
3. 只要找到一个满足前提却不满足结论的例子，就能推翻一个全称判断。（对）
4. 给定一段时间的净变化量，即使不知道起点也一定能算出终点。（错）

**第七天独立迁移**　一台旧相机显示剩余可拍 90 张照片。主人只拍了 6 张，屏幕却改为剩余可拍 72 张。相机根据剩余空间和预计每张照片的大小估算张数。有人说“一定有 12 张照片被偷偷拍走了”。现有记录能确定吗？提出另一种解释，再说说检查什么记录可以区分两种解释。

暂缓断言。预计单张占用空间变大也会减少显示余量。可核对文件清单与大小、拍摄记录和设置变更，说明两种解释下预期差异。须说明证据不足、提出可行替代解释和可区分的检查才记 1，否则记 0。单列结果，不参与四项门槛。

#### 材料核对

在仓库根目录执行 `shasum -a 256 -c docs/specs/001-general-knowledge/pilot/M1.sha256`，五份 HTML 都应显示 OK。打印选 A4 并关闭浏览器页眉页脚。理解题共两页，每次发一套，其余四份各一页。试印时核对第 5 题在第二页。归档的判分规则从本节 M1 标题起到本小节为止，原始观测单独追加。

#### 匿名汇总表

每位读者保留一张观察记录。下表按实际入组人数增行，每组数字按题序或章序填入。空白表示尚未采集，不代表零。原始分数和判定在本节登记后同步到 spec.md 的 SC-030。

| 编号 | 即时 8 项 | 第七天 8 项 | 求证选择、依据与分数 | 前测错 4 项 | 后测错 4 项 | 01–14 章净分钟 | 迁移与理由 |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

汇总时逐人判断两次是否均至少 6 分，再数人数。此项和求证卡各自需严格过半，8、9、10、11、12 人分别至少要 5、5、6、6、7 人。前后错误总数相减用后减前。按章排序求中位数，偶数人数取中间两数的平均值，14 章都须不超过 20 分钟。缺测先判 PENDING，数据完整才判 PASS 或 FAIL。

| 两次达标人数 / N | 求证达标人数 / N | 后减前 | 各章中位数 | 迁移通过人数 / N | SC-030 |
|---|---|---|---|---|---|
| 待测 | 待测 | 待测 | 待测 | 待测 | PENDING |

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
- The root suite has 157 Python tests, including reading-material checks, and 16 Node tests. The root harness runs 511 additional Python tests and the same 16 language tests against its own assets. The separate router and browser checks exercise the built site.
- Built HTML links `assets/js/lang-switch*.js` and `assets/css/lang-switch*.css`; every supported language has a built `introduction.html` home.

### Manual/browser smoke

Use a static local server on the validated output, `old/m1/book/` for the pilot or `book/` for the main book. The browser check serves the candidate under `/hello-world/`, handles extensionless URLs and uses the generated error page. A plain local file server may lack those last two behaviors.

- [ ] Open `zh/introduction.html`: sidebar DOM contains only `总览` + Chinese Part Titles/chapters; no English `.part-title` or English chapter link remains in `#mdbook-sidebar` (check in devtools, not just visually).
- [ ] Open `en/introduction.html`: sidebar DOM contains only `总览` + English Part Titles/chapters; no Chinese entries remain in the DOM.
- [ ] The language menu in the menu bar lists `简体中文` and `English`; the active language is marked; root page has no active marker.
- [ ] From `zh/learning_path`, choose English. Expect `en/learning_path.html` with the matching sidebar entry. Try the reverse direction.
- [ ] Open a missing address under `/hello-world/`. Choose a language from a neutral missing page. The destination must start at the book base.
- [ ] From `en/math/01-probability-intuition.html`, choose 简体中文 → lands on `zh/math/01-probability-intuition.html`.
- [ ] Open the bilingual root `/` and choose a language → lands on that language's `introduction.html` home.
- [ ] Simulate a missing target page in a temporary copy of `book/` (or rely on the core fallback unit tests): switching falls back to the nearest translated page in the same path, then the target language home; no dead link.
- [ ] mdBook state after replacement: active link is highlighted, chapter fold toggles still work, the active chapter stays in view at its previous offset where possible, and `on-this-page` header rows still appear under the active chapter.
- [ ] Keyboard: Tab to the language menu, Enter/Space opens, Escape closes and returns focus; focus outline is visible; `aria-current` marks the active language.
- [ ] On a narrow screen check the sidebar and language menu for overlap. At browser defaults check the 14 px label, 16 px items and 44 px minimum hit areas.
- [ ] Browser console has no errors; network panel shows no external CDN/third-party requests other than the configured Google Analytics tag; right-side page TOC still renders on wide screens and follows the current page's headings.
- [ ] `mdbook serve` does not run `fix_book_urls.py`; use the clean build → `fix_book_urls.py` → validator flow for final canonical/OG metadata checks.

### Notes

- Search remains mdBook's global search index; filtering search results by language, remembering the last language across visits, and server-side redirects are deferred (out of scope for FR-011/SC-007).
- Each edition uses its own bilingual `src/SUMMARY.md`. The language menu and dynamic replacement work offline.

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

The 2026-12-20 verification record above remains the **historical baseline** (108 chapters, 44 Python tests and 12 Node tests at that date). The candidate has 118 chapters in a separate build. Record any future replacement of the root edition separately, with its own verification results.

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

Run `python3 -m unittest discover -s scripts -p 'test_sources.py'`. In each language compare the suggestions in M12 and M13, then follow one question on the society frontier. Distinguish a catalogue or abstract from a full argument. See [reading coverage](../../../review/workflow.md#从一条阅读建议查到原书) for links to other editions. Check the paired prompts without counting a second link to one study as new evidence.

For the candidate, use the [OpenStax comparison](../../../review/openstax.md) with the [evidence records](../../../review/sources.json). Select a row, look up each identifier and read the two passages. Check the definition and its assumptions in the linked section, then work the example independently. Run `python3 -m unittest discover -s scripts -p 'test_open_texts.py'` for the local computations and index checks. The test reads no external source.

Use `python3 scripts/check_notices.py` for the offline [publication index](../../../review/notices.md). With a local Retraction Watch export, pass `--watch /path/to/retraction_watch.csv` and record its date and coverage. An identifier without a match still needs a check for corrections and substantive counterevidence.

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

### Local candidate review · 2026-12-27

Run `python3 scripts/harness.py` from the root. The isolated build contains 59 chapters per language. In the 2026-12-27 run the content validator gave zero errors and zero advisories. The candidate suite passed 117 Python tests and 16 Node tests. The root suite passed 137 Python tests separately. The build can still print the upstream mdbook-katex compatibility notice.

- T285–T289 and T292–T294. Follow [the edition map](../../../REVIEW.md), [section decisions](../../../review/sections.md) and [six transfer reviews](../../../review/transfer.md). Craft 03 takes the prior knowledge and skill examples. Nature 02 retains the ant case. The bilingual introductions lead to entry modes and world logic. About leads to learning paths. The kernel links to independent capability, with six project briefs and offline alternatives. The book desk project now includes negotiating deadlines as well as handoff and retest. This establishes editorial coverage only.
- T257, T290–T291 and T302. The generated pages cover 82 old URLs, 1,380 mapped fragments and 92 local links without JavaScript. Fixtures check missing aliases, path labels, prerequisite cycles, chapter counts and wrong-language destinations. Run `node scripts/test_reader.cjs` with local Playwright and Chromium for keyboard, language-menu and layout checks. Both 390 and 1536 px passed.
- T297–T298 and T301. Check the three isolated schemas and both graph path fields against Craft. The model index links incentives to Society 05. Estimated maxima in zh/en are 15/20 minutes in math and 12/12 minutes elsewhere, within the frozen 20 and 12 minute tiers. No observed reading times collected.
- At that checkpoint T337, independent review, unverified claims and reader outcomes were open. See the subsequent local review below.

### Review verification record · 2026-12-26

Checked the bilingual passages in Math 13, Philosophy 7, Life 1, Practice 2, Society 2/5 and Nature 6–8. Include the Society and Nature graph criteria in future item selection. The current acceptance examples are 32 + 10 = 42 for total cost, 5 m traveled versus 1 m east, zero real return at equal nominal and inflation rates, and 3, 9, 27 expected new cases by generation with 40 cumulative including the index case. The simple-interest and compounding examples give 1,100 and 1,102.50 respectively.

The source inventory remains 54 chapters per language. These are editorial regression cases. The SC-030 observations, target model comparison and target routing checks are pending.

### Pilot baseline verification · T283–T284

Run `python3 scripts/audit_baseline.py` against the 108-chapter baseline before T252. The default check also verifies both language links, source indices, weighted scores, five checks, verdicts and unscored review coverage. After an intentional inventory refresh, update affected judgments and run the default check again. Match its digest to [Decision 34D](research.md#baseline-judgments--t284). A mismatch requires reviewing affected judgments before refreshing the inventory. Keep the archived baseline when the target edition replaces it.

Each language has 56 assessment criteria, 48 eligible model judgments, 0 held judgments and six unscored transfer cases. These counts give no SC-030 verdict. T219 is recorded in §8.

Verified the baseline with reading-time sync and check, mdBook build, URL normalization, full validation (0 errors, 0 advisories), 86 Python tests and 12 Node tests. The Mermaid and KaTeX preprocessors emitted version warnings during build. Separate temporary negative fixtures rejected blank criteria, duplicate assessment IDs and incorrect chapter links.

The five additional audit regression tests cover language totals, revision drift, scoring boundaries, evidence links and omitted project instructions. Run them separately with `python3 -m unittest discover -s tests -p test_baseline_audit.py`.

### Independent reconstruction review · FR-016(d) and SC-019

Work through one bilingual pair at a time. Hide the worked example and key, solve from the prompt and prerequisites, then verify the key and retry. Record HOLD when a required step is missing. Recheck after repair. Keep unreviewed chapters pending. These are editorial results, separate from model selection in T284 and real reader data in SC-030.

| Chapter and language | Independent prompt | Required reasoning and check | Likely error and recovery | Retry | Editorial status |
|---|---|---|---|---|---|
| [Math 12 zh](../../../old/m1/src/zh/math/12-calculus-rates.md) | 自己重新发明 3 | Starting volume cancels. Instantaneous rate is 12 L/s. Over the next second 54 − 41 = 13 L. | If 13 is used as the instant, revisit the tangent and curve readings. Change the start from 5 to 8 to check cancellation. | At 8 s the rate is 16 L/s. | PASS |
| [Math 12 en](../../../old/m1/src/en/math/12-calculus-rates.md) | Reinvent It Yourself 3 | The same derivative gives 12 L/s. The one-second average is 13 L/s. | Revisit the graph for the wrong interval or change the initial amount to test the constant. | At 8 s the rate is 16 L/s. | PASS |

Both versions use the worked bicycle calculation, the partial 4-second example and a guided replay in item 2 before the independent case. Confidence comes before the key. No pilot item or scoring threshold changed. The [paired editorial ledger](independent-review.md) records the other 53 pairs and Math 12 in the pre-enrollment edition. For the assembled candidate, see the [118 language-specific attempts](../../../review/attempts.md) under T299–T300.

#### Verification · 2026-12-26

For the registered 54 pairs, run `python3 scripts/check_independent.py` after building. It checks both editorial ledgers and the prompt, confidence cue and closed answer on each rendered page. Use `python3 scripts/verify_claims.py` with Z3 for the separately translated models. See [limits and sources](evidence-review.md).

At T306, for each rendered chapter, find the changed case outside the disclosure and the corresponding answer inside the next closed disclosure. Check that a confidence cue precedes the answer. Math 12 uses its third prompt. Verify reasoning, units, plausible error and retry against the ledger in both languages. All 108 pages passed the placement check. The build and URL pass finished with zero book validation errors or advisories, 95 Python tests and 12 Node tests passing. The build reported the existing KaTeX and Mermaid version warnings. All five M1 form hashes and the registered scoring text remained unchanged.

### Capability corrections · T307–T310

From the repository root, run `python3 scripts/audit_baseline.py` for the registered 54 pairs in `old/m1/src/`. Run `python3 scripts/audit_baseline.py --target` for the 59 pairs in `src/`. The second command checks identities and assessment references and prints the candidate revision. It leaves M1 records untouched and cannot be combined with `--write`. Model judgments remain a separate review.

Check 404 language links under the deployment base, an extensionless guide and the current chapter after sidebar filtering. For the candidate, disable JavaScript at 320 px, open a missing nested URL and use both direct paths to the learning map. The closed contents frame must stay outside the text even after being opened once. At 375 px with the sidebar closed, check both menu rows and the trigger are at least 44 px high. Review the [independent comparison](reconstruction-review.md) separately from §8. The current source supersedes 61f2e68d9497 before enrollment. Do not use earlier reader bundles with this revision.

### Local review of the merged draft · 2026-12-28

**T256, T299–300 and T337.** Check the [59 assembled pairs](../../../REVIEW.md) in `src`. After building, open `build/first-zh.html` or `first-en.html` in a browser. Select one number. Record the first line you can produce, your confidence and the first place you need help. Check only the first answer in `keys-zh.html` or `keys-en.html`. Later try the same number in `retry-zh.html` or `retry-en.html` on a new sheet before checking its answer. The numbering matches the 59 changed cases in `review/retry-*.md`. The [Chinese](../../../review/questions.md) and [English](../../../review/questions-en.md) shorthand sets have their own 53-item order for [model comparisons](../../../review/models.md). Keep those numbers separate. Inspect the [two attempts](../../../review/attempts.md) and [worked comparisons](../../../review/reading/README.md). The 118 rows record an editorial replay, with previous exposure possible. The 53 model comparisons and six transfer reviews remain subject to independent audit.

**Reader path.** Serve the built `book` on localhost. Choose a language and try these in order, saving work outside the book. Embedded prompts and hints count as help. The examples listed here are already exposed.

1. Open `zh/introduction.html#one-card`. Before opening the discussion, write a question, predict what the last test card will show, and name an outcome that would leave the matter open.
2. Try the optional reading pauses in [M12](../../../src/zh/math/12-calculus-rates.md) and [M13](../../../src/zh/math/13-calculus-accumulation.md). Recompute a left step, then explain why shrinking the gap between two sums matters. Repeat in English. Check signs, units and endpoints.
3. At `zh/independent_capability.html#paper-trial` give two rules consistent with the observations. Identify a measurement that could distinguish them before accepting any proposed answer. Follow one source to the actual population, comparison and measurement.
4. Choose `zh/learning_path.html#craft-desk` or a problem of your own. Use the project sheet in [独立能力](../../../src/zh/independent_capability.md#项目表) or [Independent Capability](../../../src/en/independent_capability.md#project-sheet). Give the next person only the artifact. Record the first unassisted result, change one detail and arrange a second attempt. Leave unobserved outcomes blank.
5. Later, use a fresh problem on a blank sheet. The [photography case](../../../src/zh/faq.md#photo-shift) illustrates a change of conditions and a test of an apparently correct recommendation. A second pass through it tests familiarity.

Try the handoff without a chapter title. At `zh/world_logic.html` leave the five worked readings closed and write two ways the queue could change. Follow `zh/learning_path.html#lunch-shift`. Sketch a row for the next shift before taking the four records at `zh/math/02-statistics-judgment.html#lunch-log`. Try a different cutoff. Repeat with `en/` when checking language parity. The [editorial example](../../../review/proofs/README.md) changes the strictness of one assumption. Record an untested form as pending.

After T540–542 and T555 the bibliography check covers 657 positions in each language. Of these, 586 bind to at least one evidence record and 71 carry reading prompts. The 680 evidence records include guide pages and separate uses of a work. These counts measure navigation and coverage. Independent judgments remain open.

For T543–551, try the first tenth of a second and the tenth starting at second 3 in M12. Ask why 0.01 m and 0.61 m are both correct. Change the starting reading. In M13 use the actual maximum flow of 14 L/min to bound the volume during the first or last 0.01 min. In S05 combine the three submissions on a report before changing the scoring rule. In N02 compare pages 8 and 12 of the 1944 paper with the abstract. In N04 look at the observed columns of Table 2 before opening the answer. Repeat the comparisons in English. Run `python3 scripts/harness.py` and the browser checks below. The [editorial notes](../../../REVIEW.md) include the limits of these checks.

For T552–555, write the two completion texts in C07 and test a single card against the box. In N09 obtain the same three sightings totals from different visitor counts. For the split case, start at [the knot](../../../src/zh/philosophy/05-knowledge-and-expertise.md#换一只手还能打好这个结吗) or [the English version](../../../src/en/philosophy/05-knowledge-and-expertise.md#can-you-tie-the-knot-with-the-other-hand). Follow the notice link, open the answer about a new trial, then follow the question about action without prompting. Compare a reminder with an independent decision. A choice of a rubber band gives no verdict on its own.

For T556–560 try [the changed meter](../../../src/zh/learning_path.md#meter-retry) or [the English page](../../../src/en/learning_path.md#meter-retry). In a local build use `zh/learning_path.html#meter-retry` or `en/learning_path.html#meter-retry`. Choose a fresh interval and design a log before expanding the calculations. Check whether replacing the meter changes the distance. Follow the return link to M12 and justify the speed from both sides. For the exact scope of the eight additional formal checks see [the proof index](../../../review/proofs/README.md). A person who has seen this case cannot supply an unseen observation on it.

For T561–567 build locally and open `build/passages.html`. Choose “原稿问题与发现成对查”. Search for `OC02.clue` or `OP07.deduce`. In `build/comparison.html` select P01 and its third early question, then P05 and its two early forecast questions. Confirm both highlighted locations before and after switching language. For the reader route start at `zh/craft/01-choosing-problems.html#own-problem` or its English counterpart. Write the prediction before comparing the two proposals. Follow Chapter 9 to the personal trial and back to the original prediction. Repeat the trial with one change. No trial by another person means that part of the record remains blank.

For T568–570 open [the booking records](../../../src/zh/society/09-comprehensive-review.md#押金让人更守约了吗) or [the English exercise](../../../src/en/society/09-comprehensive-review.md#did-a-deposit-change-behavior). Close the answers. Write the names of the two absentees each week, then try to change one person’s history while keeping both totals. Check the remaining bookings. For the waiting list, predict what happens to the count and percentage separately. Check which observations are still missing. In the local comparison, the second early question in S09 must lead to these records.

For T571–573 follow the speed card link in M12 or open `zh/learning_path.html#speed-card` or `en/learning_path.html#speed-card`. Circle a pair of times and write the rule before collecting one pair of photos. Open the hint only if needed. Try to break the guarantee before checking it. Pick one more observation before opening the comparison. Give a volunteer just the rule and fresh readings, then correct the timestamp. When reviewing locally without a volunteer, keep that outcome blank. The [seven additional theorems](../../../review/proofs/claims.md) check the calculations under explicit assumptions. These practice examples are excluded from all unseen assessments.

For T574–576 use the [math table](../../../review/math-context.md#核对数学章末的问题和答案) alongside [the other five paths](../../../review/practice-transfer.md). Open the original and the merged pages for one language. Try M01 question 2, M05 question 5 and M14 question 3 before opening the keys. In `build/passages.html` select “核对改写缘由” and search for `zh/math/01-probability-intuition.md:L192` or `en/math/14-comprehensive-self-check.md:L224`. Repeat in the other language. Across six paths each language has 184 inherited questions now numbered, including one originally unnumbered Society item, and 53 inherited changes of conditions. Do not add the same task under another heading to infer independent evidence.

For T577–579 open the [non-math comparison](../../../review/practice-transfer.md). In the private comparison search for `en/society/02-debt-and-promises.md:L124`. Compare question 5 in both languages. Is the calculation determined by the original English wording alone? Then compare the original missing-brush advice under Society 5 and the revised advice for `learning_path.html#practice-s7`. Decide which comparison still works if the number of loans changes. Check the [local preview instructions](../../../REVIEW.md#打开候选书) in both languages. The review script checks explicit entry headings before a build, without requiring a server.

For T580–583 try the retrieval tables from both introductions and the path reviews before opening any of the keys. In M12, try two shorter nonzero intervals before you reveal the table. In S06, enter another transaction on the same day before deciding what a debt record shows. Compare the [reasons for revisions](../../../review/rewritten.tsv) with the original questions.

For T584–587 follow the [checks by path](../../../review/workflow.md#查证题能否自己复算). Find the sample size in the prose and sum the two margins of Galton’s table independently. Draw one chain and count the number of handoffs. In N06 mark the final possible position of each top corner before using the diagonal. Use the [named proof map](../../../review/proofs/claims.md) to find which assumptions are checked. The 680 entries cover selected sources and reader questions, not all claims.

For T588–591 follow [the related source pairs](../../../review/related-editions.md). Start at S03-1, line 96 of each original page. Check the last sentence before deciding which edition distinguished the explanatory framework from the investigation. In C03 separate recall, detail and resumption. In M03 try for a counterexample after removing one word from an assumption. In the Nature frontier tally both ends of each line before checking the total. Compare the learner's reasoning with the scope of the [named results](../../../review/proofs/claims.md).

For T592–595 try both predictions in P03 and the grid of degrees in N06. Read [the ledger example](../../../review/reading/README.md#一句话明明在书里为什么找不到). The car experiment from the same original section as the starlings must still be reachable. Run `python3 scripts/check_reading.py --complete`. It also checks surviving long sentences from the earlier candidate. A missing comparison link can be a documentation error while the book already contains the passage.

For T596–599 try [a photo assignment](../../../src/zh/faq.md#photo-shift) without opening any answers. Try keeping two marks fixed, then moving one. Compare the instructions with what a new reader actually does. See also [the two death estimates](../../../review/math-evidence.md#格朗特用地图复核户数是否另有一套独立证据). In the local editing desk the filter “未找到同文且缺逐段说明” is a work queue. Clearing that queue never certifies correctness.

For T600–603 start with [the two heights at half a second](../../../src/zh/math/10-quadratic-families.md). Compare the two predictions with the full measurement interval. In the [triangle problem](../../../src/zh/math/frontier.md) give the other person the choice of piece. Check both cases in [the proof index](../../../review/proofs/claims.md).

For T604–607 write the caption from the five walks in [the handoff problem](../../../src/zh/life/08-choices-and-responsibility.md). Ask which facts are safe to publish. In [the separate brush problem](../../../src/zh/craft/frontier.md) prepare a procedure for two objects marked 7 before reading the loan slip. Test the harder case, then try the eight questions under [craft-day](../../../src/zh/learning_path.md#craft-day). Only record an observed trial as such.

For T608–611 open [the traffic problem](../../../src/zh/learning_path.md#car-photo). Draw two histories ending at 1, 3, 5 and 7. Find the shortest check that distinguishes them. Decide whether waiting one more round helps. Design another pair with a common ending. In [Nature 8](../../../src/zh/nature/08-tipping-points-and-stability.md) write two decreasing sequences with the same three initial terms and different limiting behaviour. State what their existence says about a moving ball.

For T612–615 try [the four-page magazine](../../../src/zh/learning_path.md#fold-a-book) and reverse the binding tomorrow. On the [Philosophy frontier](../../../src/zh/philosophy/frontier.md) write a reply before looking at the two club members’ versions. Check the [EEF report](https://educationendowmentfoundation.org.uk/Projects-and-Evaluation/Projects/Philosophy-for-Children-Effectiveness-Trial) for pupil self-ratings as well as the teacher reports and reading outcomes.

For T616–619 try [Friday's payment](../../../src/zh/learning_path.md#friday-payment) and the [inspection draw](../../../src/zh/learning_path.md#proofreading-draw). Cover both keys, draw the timeline and try both slips. In the [Society frontier](../../../src/zh/society/frontier.md), invent three equal cash receipts and construct two different sales records explaining the same change in income. Check both the possible explanations and the assumptions they require.

For T620–623 open the [magazine cover handoff](../../../src/zh/learning_path.md#late-cover) and write the message before judging the artist. Follow [purchasing authority](../../../src/zh/learning_path.md#practice-l5) into a display trial. Then use the [Life frontier](../../../src/zh/life/frontier.md) to test the AI’s claim about the seven replies. Change the score floor in both surveys.

For T624–627 try the [growth rule](../../../src/zh/introduction.md) without opening the worked steps. Build two tables for [newcomers](../../../src/zh/about-hello.md). Then try [three readings](../../../src/zh/faq.md#same-three-readings). Report what is known about the whole interval, what fails at a corner and how to get two different speeds even after requiring smooth motion. Check the apparatus against the proposed difference. Keep the first solution, a counterexample and a revised explanation.

For T628–631 try [four flips](../../../src/zh/glossary.md#four-flips), then a [map for two entrances](../../../src/zh/mental_models.md#map-handoff). Try the other entrance and check an actual turn separately from choosing a route on paper. Hand over [two readings of 99 grams](../../../src/zh/values.md#weigh-again) without saying when each was taken. Inspect the instructions for a question that would separate the two decisions.

For T632–635 draw [the twenty boxes](../../../src/zh/learning_path.md#beginner-table) before and after the additional information. Play [the two lines](../../../src/zh/learning_path.md#queue-board) with twelve counters and again with eleven. Write one question and make something usable at the [woodland station](../../../src/zh/learning_path.md#field-desk) before opening the other crew’s record. Check the three loan intervals with both return rules and with different magnifying powers. All are exposed exercises.

For T636–639 write [a headline](../../../src/zh/independent_capability.md) before reading either draft. Compare two ways to extend the same pair of strips to four. Open the first slope check and confirm that the second day’s calculation remains hidden. Test where a new helper leaves the log. Use a different input when trying the same procedure alone. Record untried steps as pending.

For T640–643 open [the passage comparison](../../../build/passages.html), find `OM06.proof` and compare the numerical conjecture with the general area proof. Search separately for unaccounted prose and repeated language. At that checkpoint 1,571 direct uses included the protected 759. The remaining 4,279 explanations and 479 structural markers brought the total to 6,329. The [current counts](../../../review/workflow.md#从问题到改稿) change as passages are edited. Confirm both directions of a disclosure and try removing its answer.

For T644–647 open [the three-way comparison](../../../build/comparison.html). Under the early candidate, try C04 `#16` in English and follow C02.purpose. Compare the observed action at a new entrance. For the receipt test use C04 `#19` in English or `#18` in Chinese. In C08 check the three clauses of the caption before opening the explanation. Compare what was contradicted with what remains unknown.

For T648–651 write the two sentences in [the school paper exercise](../../../src/zh/craft/frontier.md#edit-desk). Open the draft first and the editor’s notes second. Check the 0.59 contrast, reproduce the 0.21 difference from the reported numbers and check why neither settles work seven days later. In C08, project both order histories onto the four payment times and try an output of Monday or no date at all.

For T652–655 cover the coin description in [Probability](../../../src/zh/math/01-probability-intuition.md) and try a different mechanism. In chapter 13 keep the first two minutes whole and count what two legal sample choices do to the sum. See [the two ledgers](../../../review/workflow.md) for the context of the changed passages.

For T656–659 start with the two records at the [end of statistics](../../../src/zh/math/02-statistics-judgment.md), extend the plot in [growth](../../../src/zh/math/03-exponential-growth.md) and check when 100 passes 200 using [logarithms](../../../src/zh/math/04-logarithms.md). Try a zero in the data before dividing.

For T660–663 start with the two distances someone measured to the mirror. In [Pythagoras](../../../src/zh/math/06-pythagorean-theorem.md) compare a scaled copy with a changed aspect ratio. For [ink on a stamp](../../../src/zh/math/07-circles.md#ink-ring) put a tolerance on the estimate before reading the calculation.

For T664–667 hold the same tracing against the light in [Rotation](../../../src/zh/math/08-rotation-projection.md). In chapter 9 cross out rows before opening the key. In [Quadratics](../../../src/zh/math/10-quadratic-families.md) try to find a single reading allowed by both arches. In [Functions](../../../src/zh/math/11-functions-modeling.md) compare a five-minute reading with two forecasts.

For T668–671 try [the three displays](../../../src/zh/math/14-comprehensive-self-check.md) and the [printing order](../../../src/zh/math/frontier.md#print-order). Keep both disclosures closed. Write the limiting step and a condition for accepting an order that takes 740 seconds of press time. Test the last whole second and the next one, then shorten the booking. For a different check, draw both bus logs before looking at either worked case.

For T672–675 try [two arguments](../../../src/zh/philosophy/02-arguments-and-reasoning.md). Find a possible story for each direction. In the rehearsal case in C05, follow the links on fatigue and collaboration and decide what to check first.

For T676–679 follow N08 to [the sixth nature question](../../../src/zh/learning_path.md#practice-n6) and back to both relevant chapters. Check the same route in English and after switching languages. On the morning reading problem, work out a second explanation for the two extra points.

For T680–683 try [the ten slips](../../../src/zh/philosophy/07-decisions-under-uncertainty.md#first-draw) before opening the comparison. Account for turns that end at zero. Recalculate with five as the minimum. The comparison concerns mean receipts, not guaranteed admission.

For T684–687 try [the racing report](../../../src/zh/philosophy/frontier.md#race-report). Compare the [original result, printed p. 1374](https://marketing.wharton.upenn.edu/wp-content/uploads/2019/12/01.06.2020-Morewedge-Carey-PAPER-DebiasingTransferstotheField.pdf#page=4) against the [journal correction](https://doi.org/10.1177/0956797620930211). Separate 290 participants from the imagined groups of 200 and the scale of 1,000. Then check whether the claim about shopping was measured.

For T688–691 start with [the second draw](../../../src/zh/mental_models.md#probabilistic-thinking-概率思维). Change the chance of a real schedule change while holding the false-alarm rate fixed. Check the two groups in Society and explain why the two fractions answer different questions.

For T692–695 run [the trade exercise](../../../src/zh/society/04-trade-and-growth.md). Use zero, four, six and twelve cards. Draw both production limits, place the handover in the schedule and check the units in [the formal cases](../../../review/proofs/claims.md).

For T696–699 try [the sharing records](../../../src/zh/society/frontier.md). Change one wait without changing its final audience, then check the two means. For [the court project](../../../src/zh/society/09-comprehensive-review.md), distinguish unavailable time, delays and withdrawals before changing the rule.

For T700–703 try [the music example](../../../src/zh/life/02-motivation-goals-and-habits.md). Check the 1% claim on a single performance and on a mean. At [the handoff](../../../src/zh/life/05-relationships-and-communication.md), change authority while holding the leader's presence fixed. Ask the next person to try the first step.

For T704–707 try [the attendance records](../../../src/zh/life/09-comprehensive-review.md). Hold four appearances and forty minutes fixed. Change which day had the longest wait. At [the club survey](../../../src/zh/life/frontier.md), find the smallest sufficient response count under both floors and look for a failed guarantee with one fewer.

For T708–711 contrast [clock control and level control](../../../src/zh/nature/01-systems-and-feedback.md). Reset to four litres before comparing. At [the woodland](../../../src/zh/nature/05-ecology-and-earth-systems.md), compute both budgets, export the leaves and check that the starting stock can supply the outflows.

For T712–715 start with [two reference panels](../../../src/zh/nature/07-models-and-uncertainty.md) and predict before reading the second. In [the nature frontier](../../../src/zh/nature/frontier.md), try the feedback rules for three rounds, then two more. Can you reverse the order without changing the rule?

For T716–719 review [the paired examples and counts](../../../review/cross-references.md). Follow the two uses of the lunch records through the glossary. Ask a reader which time interval is missing before deciding whether to join the line. Test a split and a same-page case with `test_migration.py`.

For T720–723 compare [the class message](../../../src/zh/introduction.md) and [the yearly reading lists](../../../src/zh/about-hello.md). Ask which record could settle each question. In [the riding example](../../../src/zh/faq.md#same-three-readings), cover the choice of a fourth time, predict what a whole-centimeter display will show, then introduce a small bias. Give the same scale reading to a second editor [before and after packing](../../../src/zh/values.md#weigh-again).

For T724–727 check [the six cards](../../../src/zh/independent_capability.md) against the [model exercises](../../../src/zh/mental_models.md). Try to change the decision by changing only who was exposed, the denominator, the light, the time interval or the free surface under a ball.

For T728–731 vary the [proofreading draw](../../../src/zh/learning_path.md#proofreading-draw) and solve the [last scheduled loan](../../../src/zh/learning_path.md#field-desk) first. Check the trial when returning and reusing happen one minute apart. Search the prior reading path for `#33` in the local three-edition comparison.

For T732–735 give a reader the [forest schedule](../../../src/zh/learning_path.md#field-desk) with no assignment filled in. Ask for two notes, one safe inspection length and the first missed handoff a minute later. Compare the [finite and arbitrary-size checks](../../../review/proofs/README.md). At [S06](../../../src/zh/society/06-money-credit-and-debt.md) check the open paragraph 4.63 and distinguish a reproduced definition from an independent observation.

For T736–739 read the [English transmission counterexample](../../../src/en/nature/06-networks-and-contagion.md#common-misconceptions) against the [Chinese example](../../../src/zh/nature/06-networks-and-contagion.md#常见误区). In N07 compare 12, 12 with 8, 12 on the same reference panel. Test the sign against [VIM 2.16](https://jcgm.bipm.org/vim/en/2.16.html).

For T740–743 look up [the two portions of the integral argument](../../../review/reading/README.md#一段原文里有两步推理), then try N03 block 34 in both languages. Compare the melting calculation and the calculation after the last gram of ice melts. Check the same positions in the sentence export.

For T744–747 rebuild [two ratios](../../../src/zh/society/03-market-failures.md#two-ratios) before looking up Table 2. Now make the two calculations agree without changing the totals. In L03 compare all 127 viewers with the final 120 using the paragraph and footnote. Pick a [gap](../../../src/en/nature/frontier.md#choose-gap) for an unseen trial or change one [submission date](../../../src/zh/philosophy/frontier.md#first-news). Separate predictions from measurements. Redo C05–C06 allowing a replay but recording anyone who stopped.

For T748–751 begin at [four first attempts](../../../src/zh/learning_path.md#try-it). Draw a case where two identical free magnifiers cannot meet two requests. Compare six cards with four or six boxes while holding both workers’ time constant. Ask a partner for two different sets of pledges with the same outputs in [S03](../../../src/zh/society/03-market-failures.md#two-ratios). [The proof notes](../../../review/proofs/README.md) explain how to construct a new instance. Use the arithmetic to check the invented records. Consult the paper for its observed averages. These are examples for practice.

For T752–755 read [the photo](../../../src/zh/math/10-quadratic-families.md#开篇) with exact timing, then allow 0.04 seconds and 0.02 seconds. For [trade](../../../src/en/society/04-trade-and-growth.md) try both a whole-year and a half-year roster. Use the [reference notes](../../../review/workflow.md#同一本书能回答哪些问题) to distinguish the table, the field case and an application. The calculation cannot by itself show that a clock or a proposed crew schedule is reliable.

For T756–759 start with the visible task in [Circles](../../../src/zh/math/07-circles.md), [Projection](../../../src/zh/math/08-rotation-projection.md), [Rates](../../../src/zh/math/12-calculus-rates.md) and [Accumulation](../../../src/zh/math/13-calculus-accumulation.md). Check the folded list only after choosing a method. Compare M11.cooling at two error bounds and M14.match with its original denominator. In the [local review](../../../review/workflow.md#先分开文献计算和另设的例子) look up L02.median and Nfr.tiles from both languages. A related sentence may be an invented alternative to test, not a reported finding.

For T760–763 start at [the desk](../../../src/zh/learning_path.md#craft-desk). Keep the stack and opening words fixed, exchange the intended return, then design printed questions. See [the bilingual audit](../../../review/craft-context.md) and [the named proofs](../../../review/proofs/claims.md). Read the cited experiment and distinguish scale points, probes and behavioral counts. No observed handoff, independent audit or pilot is claimed.

For T764–767 read [the observation](../../../src/zh/philosophy/02-arguments-and-reasoning.md#常见误区) then [rebuild the table](../../../src/zh/philosophy/frontier.md#count-again). Inspect [the open discrepancy](../../../review/notices.md) and [the conditional calculations](../../../review/proofs/claims.md). Use the same group sizes in English. These public exercises stay outside unseen testing.

For T768–771 try [rebuilding the table-tennis figures](../../../review/table-tennis.md) before opening the model correction. The optional audit of individual scores uses the public workbook outside the repository. Test a tie, a missing attempt and the boundary of a score range with invented examples locally. In the activity about couples, change waking hours while keeping time in company fixed.

For T772–775 try the two turns in [the ant maze](../../../src/zh/nature/frontier.md#both-forks). Cover the joint column and reconstruct its bounds from the two totals, then recheck the [public rows](../../../review/nature-recheck.md). Change ants to work shifts. In [the ice calculation](../../../src/zh/nature/03-energy-matter-and-transformation.md), compare the heat per gram to the melting value before reporting precision. Use the uncertainty as a scale, never as a maximum error. Run the optional public workbook checks only with a local copy. Keep the offline build independent.

For T776–779 start with [the three years at FH](../../../src/zh/nature/frontier.md#stripe-check). Draw before seeing the submission. Recompute the 2018 denominator and try including the dark insects. The [offline comparison](../../../review/nature-recheck.md#哪一个数能画进图里) uses a locally saved public table. Check that a blank share stays distinct from zero. Then let a second reader specify which entries the graph cannot recover. Keep the exercise outside reader trials.

For T780–783 open [the cut](../../../src/zh/math/frontier.md#one-cut) in both languages. Keep both pieces on the desk. Try the 90° target at the new vertex before designing two new 35° puzzles. At [the two score sheets](../../../src/zh/math/frontier.md#two-sheets), choose the reference score before checking [the comparison with Table 1](../../../review/frontier-questions.md#两张成绩单和三种分母). The book changes the game and the study does not test these learners.

For T784–787 draw [a proof sheet](../../../src/zh/craft/frontier.md#proof-calendar). Test a repeated date, a longer window and a missing slip. Check the two uses of 290 against [the six cell counts](../../../review/philosophy-context.md#重算一张交叉表). Try to find one row that one editor keeps and the other drops. Keep this deliberate second filter separate from the paper’s analysis.

For T788–791 try the [opening problem](../../../src/zh/introduction.md) without opening its solution. At [the cutoff](../../../src/zh/introduction.md#mean-line), draw a score sheet on either side before writing a new question. Pick one report for [the school paper](../../../src/zh/learning_path.md#fact-desk). Start the next editor with the source, not a worked solution.

For T792–795 enter each [school paper assignment](../../../src/zh/learning_path.md#fact-desk) directly in both languages. Read the instructions problem in [world logic](../../../src/zh/world_logic.md), then make [a deck](../../../src/zh/learning_path.md#small-deck) before reading the [two-column task](../../../src/zh/mental_models.md#one-try). Keep ink for observations and pencil for possibilities. Ask what a new rule excludes. Check the proof, study assumptions and [sources](../../../review/kernel-paths.md) separately.

For T796–799 try [the four counts and the calendars](../../../src/zh/glossary.md#coin-table), [the geometry score sheets](../../../src/zh/math/frontier.md#geometry-sheet) and [the delivery table](../../../src/zh/learning_path.md#chain-table) on paper. Compare the two languages, test whether a new input defeats a passing program and add a sixth person to the card game. Check the [data procedure](../../../review/notices.md#把抛掷逐行重算), [figure reading](../../../review/frontier-questions.md#一道原题占几个格子) and [recount](../../../review/nature-recheck.md#一条记录换三个问题). In the comparison file open M01.huygens. Verify 1657, expand to the full timeline and switch languages. Run the candidate harness and browser checks. Keep independent judgments separate.

For T800–803 check the [dominoes](../../../src/zh/learning_path.md#practice-n6) and [paper birds](../../../src/zh/learning_path.md#flock-gap) in both languages. Invent a midpoint record before comparing stages. Draw the two tracks with both keys closed. Check the first key, change the start and derive all integer gaps for the same round of first disagreement before opening the second. Both activities are local exercises. No study has run.

For T804–807 try the [two-sided sign](../../../src/zh/learning_path.md#table-sign) from both seats. Check the direction after turning the sign. Keep each answer closed until its trial. Follow the file handoff comparison in C07 to [the four conditions](../../../src/zh/craft/03-learning-and-mastery.md#four-groups), then check [the two possible denominators](../../../review/craft-review.md#为什么算出-66-却读到-68). The public author manuscript and the published record have distinct scopes.

For T808–811 try [a change of equipment](../../../src/zh/society/04-trade-and-growth.md#box-frontier) with the figure closed. Place the two curves at zero, four, six and twelve cards. At five, distinguish the maximum box work from delivery. In [the two ledgers](../../../src/zh/society/03-market-failures.md#two-ratios) compare averages, then distinguish pledges from amounts retained. In S07 draw both directions of the 1844 telegram. Inspect its two roles in the local comparison and its offsets in the exported row. Neither traces nor formal deductions change the independent review gates.

For T812–815 try [four paper cards](../../../src/zh/math/01-probability-intuition.md#score-cards) with the worked steps closed. Reconstruct the ceiling at 100 and 400 flips, including the case of 101, then compare the two error rules on odd counts. In [two towns](../../../src/zh/math/02-statistics-judgment.md#two-towns) keep both death counts fixed and propose one question to the registrar. Compare [two snapshots](../../../src/zh/math/03-exponential-growth.md#pond-clock) to the paper’s elapsed fractions. In S08 report the fraction that can be borrowed and distinguish it from the amount due.

For T816–819 try [the strip workshop](../../../src/zh/math/04-logarithms.md#slide-workshop) on the [local sheets](../../../review/math-paper.html) and [two possible triangles](../../../src/zh/math/05-similar-triangles.md#two-triangles) before opening either solution. Check the source table and both endpoint constructions in [the math notes](../../../review/math-evidence.md).

For T820–823 use [two proofs](../../../src/zh/math/06-pythagorean-theorem.md#two-proofs), the [circle chapter](../../../src/zh/math/07-circles.md), [two zero coordinates](../../../src/zh/math/08-rotation-projection.md#which-zero) and [a box of lights](../../../src/zh/math/09-logic-argumentation.md#two-certificates). Match each claim to its assumptions in [the proof index](../../../review/proofs/claims.md).

For T824–827 try [programming a stop](../../../src/zh/math/10-quadratic-families.md#cart-stop), [selecting one receipt](../../../src/zh/math/11-functions-modeling.md#choose-receipt), [cutting a square](../../../src/zh/math/12-calculus-rates.md#square-step), [leaving a wide strip](../../../src/zh/math/13-calculus-accumulation.md) and [checking the last minute](../../../src/zh/math/14-comprehensive-self-check.md#last-minute). Check the hypotheses beside the [equations](../../../review/proofs/claims.md). Two trips can have different finish speeds even when the new distance readings agree.

For T828–831 use [the review workflow](../../../review/workflow.md) to compare the simple-interest check before switching to annual compounding. Try [the tank shift](../../../src/zh/learning_path.md#tank-shift) on [single-sided sheets](../../../review/tank-shift.html) before opening any hints. Test the checklist with another flow curve and verify two schedules against the [assumptions](../../../review/math-evidence.md#给水箱值一班).

For T832–835 try the eight [illustration decisions](../../../src/zh/learning_path.md#craft-day). Pick a doubtful line of the handoff, try the linked task and return. Check the English route and try the same trip with JavaScript off.

For T836–839 start with [Friday](../../../src/en/learning_path.md#friday-payment). Check that each party can pay at the required time. Delay one unit without changing the total. Compare the two dated records before reading the verdict.

For T840–843 try the [cart at the mark](../../../src/zh/math/12-calculus-rates.md#two-ends). Calculate three changes before reading the check, then repeat with signed position. Compare [ordered excerpts](../../../review/reasoning.tsv) and run `python3 scripts/check_preservation.py`.

For T844–847 use the [artist’s brief](../../../src/zh/learning_path.md#picture-desk) before opening the [folder](../../../src/zh/learning_path.md#picture-files). Try a single-sided print of [the four sheets](../../../review/magazine.html) in one language. Reserve the editor’s question for after the first choice.

For T848–851 try [ten cards](../../../src/zh/mental_models.md#shuffle-ten). Predict the smallest gap, check both signs of the largest gap over every possible hand, then try changing individual outcomes while keeping overall means equal. Cross-check the conditional counts in [the proof index](../../../review/proofs/claims.md). Do not treat this as a result from a reader study.

For T852–855 start with [Liu Hui’s two ratios](../../../src/zh/math/07-circles.md#liu-ratios). Restore the two denominators, trace the second estimate back to the first and compare the two predictions against a noisy reading. Inspect the polygon limit hypotheses in [Mathematics](../../../review/proofs/real/Mathematics.lean). Try removing the attribution of only the second claim on a shared timeline date.

For T856–859 work through [the journal shelf](../../../src/zh/glossary.md#journal-shelf). Keep the three published counts and total fixed. Find two distributions of the remainder with opposite comparisons. Then compare the actual table in [both versions](../../../review/notices.md#同一排杂志能支持两个相反的判断吗) and recalibrate the headline.

For T860–863 compare the two averages in [the rates chapter](../../../src/zh/math/12-calculus-rates.md) and try two paper widths in [About](../../../src/zh/about-hello.md). In the local comparison view, select Mfr, all sections, Mfr.second. Compare the figure, section and table destinations. Check both notices in Sfr.notices. Moving a link to a neighbouring sentence, changing a page number, and leaving one language unlinked must each fail the check. Location and a clean test run do not establish correctness or a reader outcome.

For T864–867 open the [bilingual start](../../../src/README.md), choose an activity and switch languages at the question. Check that the task is in view and the answer is still closed. After M10, try [one frame](../../../src/zh/learning_path.md#one-frame). Compare a reading compatible with neither rule with one compatible with both. The argument depends on exact timing, a bounded reading and the two stipulated paths. The [proof notes](../../../review/proofs/claims.md) and sampled calculations do not certify instruments, understanding or transfer.

For T868–871 cover the two programs at [the returns desk](../../../src/zh/craft/06-quality-and-taste.md#repeat-rows). Try the shortest sheet that gives three different sets of flags. Use only the report of [one alert](../../../src/zh/faq.md#talk-log) to get two possible headlines, then give a colleague a question that settles the matter. Try a fourth talk and change the code policy. In the [local comparison](../../../build/passages.html), look for `C03.code` in each language and follow both destinations. See [the source and test limits](../../../review/craft-review.md) before interpreting the exercises or the 420 named formal claims.

For T872–875 compare [the submitted headline](../../../src/zh/philosophy/frontier.md#whose-scores) with the two linked tables. Add the two group counts before opening the explanation. Who took the earlier test, and in what year were the reading outcomes measured? Try the [online course comparison](../../../src/zh/craft/03-learning-and-mastery.md) next. Check the within-school rule in [the study notes](../../../review/motivation-evidence.md) and explain what the 0.10 measures. Keep both examples out of unfamiliar transfer tests.

For T876–879 start at [the editor’s desk](../../../src/zh/faq.md#rounded-mean). Leave the teacher’s reply closed. State the question you would ask before signing. After the reply, choose an input and write two predictions. Work back from the two displays to the missing count. Try to reconstruct a second set of scores. Check [the formal assumptions](../../../review/proofs/README.md) only after trying. From [the comparison page](../../../build/comparison.html), open an item under M01, compare its two languages and expand one paragraph at a time. Search for the preceding work in the original and early candidate. Jump back from the last exercise to the talks and check that neither the heading nor the menu is lost.

### Six-path check · T880–891 · 2026-12-30

1. From [the learning map](../../../src/zh/learning_path.md) or [its English counterpart](../../../src/en/learning_path.md), choose a problem, write a first answer and try a changed condition. Check [the return routes](../../../review/domains.md) for all six paths. In C08 also check [who can send a correction](../../../review/domains.md#function-allocation-trial). The first comparison still covers the earlier automation question.
2. From the root run `python3 scripts/audit_baseline.py`, `python3 scripts/audit_baseline.py --target` and `python3 scripts/editions.py verify`. Check the 54 and 59 pair counts separately. The candidate identity covers its figures, including photographs. The two manifests cover their own build inputs. Verify the 111 files of the published snapshot. Compare all 237 M1 inputs with their pinned inventory and reject shared files, including linked asset or theme directories. The local harness performs this before it builds. Preserve old inputs, observations and the frozen key.
3. Stop live preview watchers. Run the root build, URL repair, validator, Python and Node tests in [the build instructions](../../../AGENTS.md#commands). Run `python3 scripts/harness.py`. The harness refreshes the derived local review queues and produces the practice sheets before checking links to them. Run `node scripts/test_reader.cjs` separately with Playwright. For a fresh proof check use [the Lean instructions](../../../review/proofs/README.md#本地复算). The normal harness checks proof fingerprints only.
4. Compare the outputs with clean builds and test rollback using the rehearsal below. The revision of a manuscript identifies what the reader was shown. A separate digest identifies all files served. Recheck the affected judgments when either changes.

<a id="study-editions"></a>

### Which text was read and what can the result show?

Use [the local comparison](../../../review/domains.md) for editorial work only. A case shown with a solution, a practice card, a printed key, a previously seen variant or a close reproduction of the same calculation cannot establish unaided transfer. Record protocol, source revision, language, exact material shown, exposure, time and assistance with the result. Keep participant files outside the book and the repository. These precautions do not change an instrument or any scoring rule.

| Protocol | Edition and exposure | Separate outcome |
|---|---|---|
| [M1, T253–254](#8-sc-030-pre-registered-reader-pilot-numeric-gate) | Frozen, corrected M1 Chinese math with the registered support material. The [M1 archive](../../../old/m1/inventory.json) must reproduce that revision. The candidate cannot supply a missing sitting. Do not release forms or contact readers. | Apply all four unchanged rules in §8 to the enrolled cohort. Report the separate transfer diagnostic and the two calculus items without changing the verdict. No paired observations are on file. |
| [T311](t311/README.md) | The draft protocol refers to the original Philosophy 07 and the specified original kernel sections. The closest candidate text is [Philosophy 03](../../../src/zh/philosophy/03-evidence-and-science.md#核心概念) and [the two kernel sections](../../../src/zh/world_logic.md). Their length and examples differ. Identify the edition before any authorized study. Never pool groups who read different editions. | Compare unaided, domain-only and domain-plus-kernel groups as designed. Separate the first independent response, revision after new evidence and day-seven unfamiliar task. No authorization or observations. No M1 credit. |
| [T314](pilot/reconstruction/README.md) | Math 11–13 of one locked edition. Check [functions](../../../src/zh/math/11-functions-modeling.md), [rates](../../../src/zh/math/12-calculus-rates.md) and [accumulation](../../../src/zh/math/13-calculus-accumulation.md) against exposure before locking a candidate study. Keep X/Y and their criteria untouched. | After separate authorization and pretesting, report explanation, computation and reconstruction separately by concept, order and sitting. No data. No M1 credit. |

**Specific exposure check, 2026-12-30.** The candidate already gives a paper-bridge comparison in Craft 05 and worked examples involving changed denominators and incentives. These can rehearse steps from T311. The new speed case was revised because its first calculation matched a held-out operation despite a different story. The revised [three readings](../../../src/zh/learning_path.md#math-trial), the two-photo example and all disclosed solutions remain practice. Before testing, check both the surface story and the operation, data, intervention and decision. For any overlap, record the affected result separately under the protocol. Reading a variant can measure use of a learned method without establishing discovery on a genuinely unfamiliar task.

**Tracked study files and exposure handling · T928 (2027-01-01).** Review of the tracked repository found 13 pilot files under [pilot](pilot/) (`M1.sha256`, `card.html`, `checks.md`, `host.html`, `observer.html`, `probes.html`, `questions.html`, `reconstruction/README.md`, `reconstruction/X.md`, `reconstruction/Y.md`, `rehearsal.md`, `simulation.md`, `transfer.html`), 8 T311 files under [t311](t311/) (`A.md`, `A2.md`, `B.md`, `B2.md`, `C.md`, `C2.md`, `README.md`, `review.md`), and the tracked scoring/answer files [`review/answers-zh.md`](../../../review/answers-zh.md), [`review/answers-en.md`](../../../review/answers-en.md), [`review/retry-zh.md`](../../../review/retry-zh.md), [`review/retry-en.md`](../../../review/retry-en.md), [`review/checks.md`](../../../review/checks.md) and [`review/sources.json`](../../../review/sources.json). No PDF is tracked (`git ls-files '*.pdf'` is empty). Local generated PDFs under `dist/` and `output/` are ignored by Git and remain separate local files; they must not be distributed with the site. The built browser output contains no pilot, T311, review, docs, archive or PDF path (the current `book/` has 375 files), and `scripts/pages.py public_files` rejects hidden or unexpected material. `scripts/editions.py prepare_sources` copies only reader `src/`, assets/theme and selected reader reference files; `references/sources.json` contains only `id`, `source`, `anchors`, `limits`, `url` and `reader`, not scoring notes or review ledgers. Treat every tracked study or scoring file as already exposed to anyone with repository access: do not claim those files, items, sections or PDFs are unseen. Do not recruit, distribute, change instruments or rewrite Git history.

Eligibility checks before any authorized T253, T311 or T314 work must ask and record whether the person has previously seen the relevant edition, website, chapters, exercises, answer keys, pilot forms, T311/T314 protocols, tracked files, generated PDFs, prior feedback or earlier participation, with date, version, language and material. Exposed participants are excluded from primary unseen analyses or reported separately under the protocol; they cannot be reassigned to another study as unseen. For T253 use the frozen M1 Chinese mathematics materials and obtain paired immediate/day-seven observations only under authorization; for T311 check prior exposure to the candidate Philosophy 03/kernel text and its worked examples; for T314 check prior exposure to candidate Math 11–13 and its exercises, then report by concept, order and sitting. What can still count as unseen is a genuinely new task, operation, data set, intervention or decision absent from every tracked or previously exposed file and prior edition, confirmed by independent review; changing only surface story or wording does not make a task unseen. All public exercises and disclosed examples remain practice and cannot establish unaided transfer. No recruitment, distribution, instrument change or release approval results from this review; T258 remains HOLD and SC-030 PENDING.

<a id="edition-decision"></a>

### Edition decision

| Publication record | Reviewed value |
|---|---|
| T258 | HOLD |
| SC-030 | PENDING |
| M1 manuscript | `5d69619b1782a9e47fae2f01a9f39bffc0c53b1b456b689f8f6e620d886b0bfc` |
| Candidate manuscript | `57a58fb1f642cc8c0bb75f2628f14e584e68fcd75d40988992945ea6c40e5b14` |
| Candidate site | `d9baac242ccb2a1fcbf307fb7b77c1a59c555efac531b0ccb097cf05bc0d59bb` |

SC-030 has no paired observations. Preserve the frozen M1 source, instruments and scoring. No recruitment, distribution, candidate substitution or publication. T311 and T314 require separate authorized designs and observations. T346/T350 require independent judgments by language. T354, T358 and T371 still require independent checks of individual assertions, sources, lost qualifications and contrary evidence. The [correction record](research.md#decision-34d--three-versions-and-five-observations--2026-12-28) describes the limits of local evidence.

The author moved all 59 pairs and their tools to the main workspace. [Both snapshots](../../../old/README.md) remain independent. Build the live manuscript from the root `src/`. Keep local review files and the M1 instruments out of the public project. The workflow publishes only the checked root `book/` from a clean public checkout.

For the switch rehearsal, stop live watchers and validate the root book. Run `python3 scripts/editions.py rehearse`. It independently rebuilds both archives, the root book and a clean public project. It matches the root manuscript and output, verifies both sets of prior URLs, then exercises the old site, replacement and full rollback locally under `/hello-world/`.

Before any switch, compare a fresh local copy of the hosted site with `python3 scripts/editions.py verify --readback DIRECTORY`. If the site changed, preserve the actual currently served version and recheck the affected incoming links. Before a decision, bind the candidate revision printed by `python3 scripts/editions.py verify` to the independent results, recheck changed claims, and record T253–254 on the **M1** revision. Arithmetic alone cannot approve either edition. Record T258 here with the actual revision and decision. Run `python3 scripts/editions.py publication` after both validations and the switch rehearsal. The output `publish=false` is a deliberate hold, including for a successful check. On approval the result must agree with the approved edition identifiers. Keep the production URL, archived source, incoming M1 URLs and reviewed legacy routes. Verify the deployed edition and old URLs. To roll back, serve the entire previously verified public output again. Use `old/published/book/` for the public version recorded below. Keep `old/m1/` for trial reproducibility. Never overlay the trees or publish the comparison material. Keep this procedure separate from T311 and T314.

### Recorded decision and reproducibility

The table above is the manual release record. Only record `APPROVED` in T258 after the formal decision. For SC-030, use the host's observed verdict in both the table and the M1 registration status in the specification. Close T253, T254, T346, T350, T354, T358, T371 and T258 with their actual supporting evidence. T311 and T314 remain separate. The publication check reads the decisions and compares the M1, manuscript and site identities. It cannot authenticate a human review, collect records or infer any result. A change to the approved bytes requires renewed review.

<a id="public-mdbook"></a>

### Release through the existing mdBook workflow · T906–T909

1. **Rehearse locally.** Build and check the main edition. `python3 scripts/editions.py rehearse` rebuilds it as a standalone root mdBook project. It checks the manuscript, compares every output file and tests delivery and rollback. The copy is temporary. `python3 scripts/editions.py publication` reads the formal decision. HOLD blocks export, uploads and deployment.
2. **Prepare after approval.** Preserve the pre-switch public commit. Run `python3 scripts/editions.py prepare --readback DIRECTORY` with a fresh copy of the served files under `/hello-world/`, rooted at `index.html`. Pages may hide `.nojekyll`. A local rebuild cannot establish what is live. The command checks the public snapshot, M1 and candidate, repeats validation and rehearsal, then writes a new ignored directory under `dist/pages/` named for the website digest. It makes no Git or network changes.
3. **Promote once.** Use a new clean branch from public `main`. Replace the former book’s `src/`, `assets/`, `theme/`, `scripts/` and `tests/` as units. Apply the rest of the prepared files at the same relative paths, including the workflow under `.github/`, the three validation schemas, `book.toml`, `references/`, `legacy.json` and `release.json`. The new root includes every candidate source file and only the citation fields needed by readers. Keep the migration branch, `candidate/`, `old/`, reviewer notes, instruments, keys and built sites out of the PR.
4. **Check and merge.** The [workflow](../../../.github/workflows/book.yml) builds from `src/` with `mdbook build`, fixes URLs, runs the public validator and tests, checks bookmarks and compares the approved inputs, manuscript and site. Compare both identifiers in the Actions summary with the independent record. Review the workflow and `release.json` changes. A digest cannot authenticate the reviewer. A PR and [Run workflow](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow) on the updated workflow only validate.
5. **Deploy.** A push to `main` repeats validation. Only a matching approval selects the same root `book/` for [Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages) and `hello-world-book`. Follow §7. Record the verified commit with a release tag. If needed restore the [whole previous site](../../../old/README.md#需要回退时).
6. **Later editions.** Work on a branch from public `main` in `src/`. Keep the migration checkout as a reference. After building, URL correction and validation, `python3 scripts/pages.py --inspect` reports the new manuscript and site identities without granting approval. Record a fresh decision against these values. Once the two values match the record, inspection also prints the input digest for `release.json`. Review that change with the book. No repeated migration or permanent candidate directory is needed.

<a id="root-promotion"></a>

### 2026-12-30 · Main workspace verification · T910–T913

The working directory now contains a single editable book. Run all commands from the repository root. `old/m1/` preserves the registered manuscript, assets and renderers. The M1-specific validator fixtures live in `tests/m1/`. Use the [editorial workflow](../../../review/workflow.md) for chapter changes.

| Area | Observed result |
|---|---|
| Promotion | All 249 source files, nine assets, three theme files, four print files, the bookmark map and book configuration matched the original candidate byte for byte. All 99 review files and 76 candidate scripts have root counterparts. Relative references to the earlier manuscript now resolve to M1. The 235-file local pre-revision snapshot is preserved. |
| Validation | The 118-chapter validator reported zero errors and zero advisories. The root harness passed 511 Python tests and 16 Node tests. The project and archive suite passed 157 Python tests. The 108 original exercises still match the original records. |
| Browser | Offline checks covered 149 pages, 52 diagrams, 86 pictures and 82 moved addresses. Each of the 320, 390 and 1536 pixel runs verified 294 public bookmarks. The latter two widths checked 222 pauses in each language. |
| Delivery | The promoted website, the clean public rebuild and the local ZIP each matched all 375 candidate files. The 133 hosted files matched the prior public archive. The machine replay switched 134 → 375 → 134 files on loopback, including the build marker. The Linux check used the public main revision in a disposable local checkout. No release vote or hosted job was produced. |

### 2026-12-30 local results · T906–T909

| Check | Result |
|---|---|
| Public project | Used a clean copy of public commit `20daef9` and replaced the book inputs in a temporary directory. All 249 files from `src/` matched the promoted `src/` byte for byte. This includes 151 Markdown files, 12 graphs, 25 illustrations, 60 font files and one script. All 375 generated site files matched the reviewed candidate. |
| Public build checks | The temporary root passed the public validator, 54 Python tests and 16 Node tests. Checked 1,380 section redirects, 256 offline links and 2,844 search results. Adding one newline to a temporary Markdown file invalidated the release record even with an unchanged built site. Read-only inspection left the record unchanged. |
| Editorial checks | Root and candidate validators reported zero errors and zero advisories. The root ran 157 Python tests and the candidate ran 511. Each ran 16 Node tests. The two original archives and the 133 served files in the saved public capture were checked separately. The temporary switch and rollback reproduced the original 134 files including the build marker. |
| Release boundary | Linted the workflow and replayed its build and check commands in local offline Linux environments with preinstalled tools. The prepared layout was temporary. A held push yielded no release, and the export command refused to write a project. An approved test used artificial files only. No GitHub job, tag, PR, upload or live switch was made. The mdBook preprocessor version and search index notices below still apply. |

### 2026-12-30 local results · T880–T905

The [six domain comparisons](../../../review/domains.md) cover 53 teaching choices, six reviews, six frontiers and nine supporting pages in each language. The learning maps and graphs have 80 prerequisite links per language. The [three manuscript inventories](../../../review/reading/README.md) locate 6,329 root blocks, 10,906 earlier candidate blocks and 16,015 merged blocks. A location can still lack a premise or a counterexample. Check each language against the passage and the contrary evidence. The local Lean 4.24.0 run checked 440 named theorems and their axiom reports. This result is limited to the formal statements and their assumptions. It says nothing about readers, translations or the empirical validity of a model.

| Local check | Result and scope |
|---|---|
| [Original public edition](../../../review/math-context.md#核对公开稿) | The 14 Chinese chapters belong to revision `20daef9228efaf013813a8ef0f061a35c565580f`. The home and 133 known retrievable files matched the rebuilt bytes. The [inventory](../../../old/published/inventory.json) also includes the local `.nojekyll` marker. The check covers only known paths at the time of capture. |
| Incoming links | All 294 published section IDs on 20 pages resolve. The separate M1 check covers 1,380 headings on 82 changed pages and 844 IDs on 56 retained pages. Some IDs occur in both editions. Browser checks covered the public bookmarks at 320, 390 and 1,536 pixels, including a script-free reading at 320 pixels. |
| Candidate navigation | A static scan of 234 HTML files found no missing internal destinations, unresolved fragments or duplicate IDs. Search checked 2,844 section destinations. Narrow and wide browser runs checked input and keyboard navigation, language switching and 222 reading pauses per language. The frozen M1 error page has a title link whose fragment is absent on its home page. The candidate supplies four usable destinations even with scripts disabled. |
| [Saved chapter links](../../../review/sections.md) | Opened all 82 renamed URLs without a fragment in offline Chromium at 390 pixels. 38 went to a whole chapter, 26 to a specific visible section and 18 showed multiple destinations. With scripts disabled all 102 main choices remained available. Also exercised both languages from a local path containing Chinese characters and spaces at 320 and 1,536 pixels. |
| Search and shared pages | The home and 148 reading pages have distinct descriptions. The Chinese and English searches recovered from a deliberately interrupted request and used the updated query after a retry. The 11,410,187-byte local search index loads on demand. Test on a slow connection before deployment. |
| Offline reading | At 320 pixels, Chromium visited all 149 entries with networking disabled, indicated the current page on all 148 language-specific entries and displayed 52 diagrams. All 86 image references decoded. No formula errors, horizontal page overflow or web requests were observed. Reproduce with `node scripts/test_reader.cjs --offline-only` after building. |
| Local builds | Both current validators reported zero errors and zero advisories. The root ran 153 Python tests, the candidate ran 511, and each ran the same 16 Node tests against its own assets. The archived public edition ran 32 Python tests. The KaTeX and Mermaid preprocessors warn about mdBook patch versions. |
| Reproducibility | Clean builds on macOS with Python 3.12.8 and Linux ARM64 with Python 3.12.16 used Node 20.20.2. The Linux build ran locally without networking. Compared both outputs to the macOS files and the public rebuild to its pinned inventory. A Linux tar archive and a local ZIP round trip each preserved 375 candidate paths and byte contents, including the build marker. These were local packaging checks. |
| Switch and recovery | Served and checked 134 public files, then 375 candidate files, then the same 134 public files under `/hello-world/` on loopback. The separately validated M1 output has 265 files. The publication command returned `publish=false`. The workflow was linted and exercised locally. No hosted job ran, no upload occurred and the pilot remained untouched. |

## Phase 50 · Local candidate verification

Run `python3 scripts/harness.py` from the repository root after stopping this repository's preview watchers. For a separate browser pass with local Playwright and Chromium, run `node scripts/test_reader.cjs`. See [the review workflow](../../../review/workflow.md) for corrections, deliberate re-baselining and pending evidence. These commands operate on the main book. The original reader instruments stay frozen.


## Phase 203 · Route and review verification (2027-01-01)

This record covers T921, T927, T928, T938 and the T922 local checks on the root `src/` tree. It does not close T253, T254, T258, T311, T314, T346, T350, T354, T358 or T371.

### T921 · Verification record

- `python3 scripts/check_reading.py --complete --refresh-queues`: **33,320 blocks segmented**; 183 original bibliography pairs and 726 bilingual evidence positions; 118 language-specific editorial exercise reviews; Original **69/69 pairs, 6,329/6,329 blocks**; Candidate **74/74 pairs, 16,085/16,085 blocks**; 688 original scopes and 1,583 links to bilingual candidate scopes. Early comparison: **exact 3,281 / edited 4,468 / labels 3,157** (zh 1,674/2,197/1,588; en 1,607/2,271/1,569). Review snapshot `review/edition.json` refreshed for the 102 changed chapter-file hashes; `review/reading/README.md` totals match the recount.
- `python3 scripts/check_evidence.py`: 70 exact matches per language; 726 external reference records; 59 application pairs and 59 linked retry pairs; 183 original bibliography pairs; independent audit remains OPEN.
- `mdbook build` exit 0; `python3 scripts/fix_book_urls.py` normalized canonical/Open Graph URLs in **151 HTML files** (82 legacy pages, 1,380 mapped headings, 0 visible topic fallbacks); `python3 scripts/validate_book.py --verbose` → **`OK — 0 errors, 0 warnings (advisory)`** for 118 chapters, 12 graphs, 12 frontiers, nine support pages per language, SUMMARY and built HTML. Prose metrics: zh 14,218 sentences, mean 21.1 chars, ≤12 20.5%, >60 0.3%; en FK 59/59 pass (mean 5.1). Build notices were the upstream mdBook preprocessor version warnings and the large-search-index notice only.
- `python3 scripts/harness.py`: all steps passed, including check_teaching, check_evidence, check_notices, check_reading refresh-queues, check_proofs (440 named theorems, no Lean invocation), check_preservation (108 original comparisons, 118 opening setups, 63 bilingual reasoning samples; semantic audit OPEN), scripts Python suite **516 tests OK**, build → URL fix → validator, check_candidate (527 source links per language), retained (56 retained pages/844 heading IDs; 20 published pages/294 IDs), review_passages (232 original prompt/insight pairs, 259 unchanged parts, 4,330 registered revisions, 479 structural blocks, 752 protected blocks), check_reconstruction (59 bilingual first/second attempts, 45 graph pairs), practice (59 paired cases/retries), check_review (59 pairs, 53 editorial comparisons, 6 transfer reviews), node route check, and Node language-navigation tests.
- Node checks: `node scripts/test_routes.mjs` → **1,380 legacy section redirects, 256 offline links, 2,850 search results on 149 pages, 2 TOCs, 10 boundary links/direct entries passed**; `node --test tests/test_language_nav.mjs` → **17 pass / 0 fail**. `python3 -m unittest discover -s tests` → **157 tests OK**. `git diff --check` clean.
- Earlier verification records remain historical. The mermaid/KaTeX version notices and search-index size notice are upstream/local environment notices, not validator errors. The site digest for the verified 375-file build is `1daf2347a0c7819625611c8ea7d7e54cdf9d6fe498d500fa30f289736547cb78`; manuscript revision is `c70edad81527c31d9599c129d143db15799069c757ef04a90d9a1983ea78a238`.

### T927 · Rendered reading with answers closed

Read the built zh/en HTML pages with all folds closed and verified the following:

- **T914 Society 1:** both languages name the cloth/wine reversal: Portuguese cloth workers switching to wine give up the cloth they could weave, and keeping them weaving gives up the wine. No open fold; no discrepancy.
- **T915 Craft 8:** both checkpoint links (`learning_path.html#studio-handoff` and `learning_path.html#second-site`) resolve from the rendered Craft 8 page to existing anchors in both languages; the studio handoff has four messages and its verdict fold is closed; no discrepancy.
- **T916 Math 13:** the 12-liter check fold (`核对前两分钟` / `Check the first two minutes`) is closed and appears **before** the theorem paragraph in both languages; no discrepancy.
- **T917 Math 12 / Society 8:** M12 asks for the billed hours at 59→60 and 60→61 minutes in both languages; billing each hour started adds **0** extra hour at 59→60 and **1** extra hour at 60→61, with the hourly rate needed for money and the smooth-curve method not applying at the hour mark. S08 now distinguishes a second 2-point receipt from merely moving the date in both languages ("B needs another 2; a later date leaves B 2 short"); no remaining discrepancy in these rendered checks.
- Remaining discrepancies for T921: none in T914–T917 rendered checks. Constructing an unseen reader study remains outside this check (T253/T254/T258/T311/T314 and independent reviews remain pending).

### T928 · Visibility and exposure handling

The tracked-file review and eligibility handling are recorded above in **Tracked study files and exposure handling · T928**. Tracked pilot/T311/scoring files are treated as already exposed; ignored PDFs are separate local artifacts; no pilot, review, protocol or scoring material is copied into the public site inputs; T253/T311/T314 eligibility checks require prior-access screening and separate reporting. No recruitment, distribution, instrument change, history rewrite or release approval was performed.

### T938 · Route inventory and final project walk

- Compared the working tree with the pre-change inventory (HEAD): **0 source files added or removed** under `src/`; **59 chapter pairs per language** (14 math + 9 each other path), **12 graphs** (6 per language), **12 frontiers** (6 per language) and **nine support pages per language** remain. No explicit anchor from HEAD was removed; 4 new explicit anchors are expected (`path-transitions`, `studio-handoff`, `equipment-service` in the relevant languages). Graph node/edge ID sets are unchanged for all 12 graphs (9 graph files differ only in reviewed data fields such as `worked_case`).
- Both render TOCs preserve **Math → Philosophy → Nature → Society → Life → Craft**; direct entry, all five path boundaries' previous/next links, language switching, and legacy routes passed the node and validator checks above.
- Walked the final Craft project in rendered zh/en with hints closed: the return-desk project is retained and the cross-path **shared equipment service** option asks for capacity/demand testing against original records, feedback/allocation rules, responsibility and prototype handoff, prediction before AI advice, a failure condition, revision and a later retry, and separates paper rehearsal from observed use; all folds remain closed on first view.
- Unresolved reader evidence remains separate: SC-030 has no paired observations; T311 and T314 have no authorized data; T258 stays HOLD; T253/T254, T346/T350/T354/T358 and T371 remain open.

### T922 · Local edition checks and stale identifiers

`python3 scripts/editions.py verify` passed the published snapshot, pilot archive and main tree (59 pairs); `rehearse` independently rebuilt the published (111 inputs/14 chapters), pilot (237 inputs/54 pairs) and main books, matched the current 375-file site (`1daf2347a0c7819625611c8ea7d7e54cdf9d6fe498d500fa30f289736547cb78`) byte for byte, verified retained headings and off-line public inputs, and exercised delivery/rollback on loopback (134 → 375 → 134 files). `editions.py publication` returned **`publish=false`** because the recorded decision remains T258 HOLD / SC-030 PENDING. Current identifiers compared with the release record:

- M1 manuscript `5d69619b1782a9e47fae2f01a9f39bffc0c53b1b456b689f8f6e620d886b0bfc` matches the record.
- Candidate manuscript `c70edad81527c31d9599c129d143db15799069c757ef04a90d9a1983ea78a238` differs from the recorded stale value `57a58fb1f642cc8c0bb75f2628f14e584e68fcd75d40988992945ea6c40e5b14`.
- Candidate site `1daf2347a0c7819625611c8ea7d7e54cdf9d6fe498d500fa30f289736547cb78` differs from the recorded stale value `d9baac242ccb2a1fcbf307fb7b77c1a59c555efac531b0ccb097cf05bc0d59bb`.

These stale candidate identifiers are separate from missing evidence: no approval or publication follows from a successful local build. T253/T254, T311/T314, T346/T350/T354/T358 and T371 remain unresolved, and T258 stays HOLD.

## Phase 204 · Implementation audit and verification (2027-01-01)

[Phase 206](tasks.md#phase-206) reopened 13 tasks. The following historical results cover the local Phase 204/205 repairs T918, T924–T926, T936, T938–T947. The historical T922 record above is unchanged. It does not close T253, T254, T258, T311, T314, T346, T350, T354, T358 or T371.

### T921 · Clean verification record

- `python3 scripts/sync_reading_times.py --check` passed; no chapter exceeded the SC-008 ceiling. Clean `mdbook build` → `python3 scripts/fix_book_urls.py` (151 HTML files normalized; 82 legacy pages/1,380 mapped headings/0 visible topic fallbacks) → `python3 scripts/validate_book.py --verbose` returned **`OK — 0 errors, 0 warnings (advisory)`** for 118 chapters, 12 graphs, 12 frontiers, nine support pages per language, SUMMARY and built HTML. Prose metrics: zh 14,214 sentences, mean 21.1 chars, ≤12 20.4%, >60 0.3%; en FK 59/59 pass (mean 5.1).
- `python3 scripts/check_reading.py --complete --refresh-queues`: **33,314 blocks segmented**; 183 original bibliography pairs and 726 bilingual evidence positions; 118 language-specific editorial exercise reviews; Original **69/69 pairs, 6,329 blocks**; Candidate **74/74 pairs, 16,079 blocks**; 688 original scopes and 1,583 links to bilingual candidate scopes; early comparison **exact 3,279 / edited 4,470 / labels 3,157 / total 10,906** (zh 1,674/2,197/1,588/5,459; en 1,605/2,273/1,569/5,447). `review/edition.json` and `review/reading/guides.json` were refreshed after the reviewed edits.
- `python3 scripts/check_evidence.py`: 70 exact matches per language; 59 application pairs and 59 linked retry pairs; 726 external reference records; 183 original bibliography pairs; independent audit remains OPEN.
- Evidence ledgers were adjusted only for the reviewed paragraph shifts in `learning_path.md` (one paragraph removed) and `craft/09-deliver-and-review.md` (equipment option compressed): `review/reading/craft.md` C09 ranges, `review/reading/guides.md` learning-path ranges, `review/rewritten.tsv`, `review/early-changes.tsv`, `review/reading/splits.tsv`, `review/reading/README.md` counts, `review/frontiers.json` society hash, and `review/reading/guides.json` hashes. `review/edition.json` refreshed 100 changed chapter hashes.
- `python3 scripts/harness.py`: all steps passed, including check_teaching (6 sentinel claims, 45 bilingual non-math goals/recall/moves, 12 dated frontiers), check_evidence, check_notices (143 records/163 linked references/132 identifiers), check_reading refresh-queues, check_proofs (440 named theorems, no Lean invocation), check_preservation (108 comparisons, 118 openings, 63 reasoning samples; semantic audit OPEN), scripts Python suite **518 tests OK**, build → URL fix → validator, check_candidate (527 source links per language; 150 bilingual bookmarks; 148 previews), retained (56 retained pages/844 heading IDs; 20 published pages/294 IDs), review_passages (232 prompt/insight pairs, 259 unchanged parts, 4,330 revisions, 479 structural blocks, 752 protected blocks), check_reconstruction (59 bilingual first/second attempts, 45 graph pairs), practice, and check_review (59 pairs, 53 editorial comparisons, 6 transfer reviews).
- `python3 -m unittest discover -s tests` → **157 tests OK**. `node scripts/test_routes.mjs` → **1,380 legacy redirects, 256 offline links, 2,850 search results on 149 pages, 2 TOCs, 10 boundary links/direct entries passed**. `node --test tests/test_language_nav.mjs` → **17 pass / 0 fail**. `git diff --check` clean.
- `python3 scripts/editions.py verify` passed; main manuscript **975bbcbad307f5bf9ea8f4f221ad0649a0f57f0a9531b8dd23af1ed8eb4f609e**; M1 manuscript remains `5d69619b1782a9e47fae2f01a9f39bffc0c53b1b456b689f8f6e620d886b0bfc`. `python3 scripts/editions.py rehearse` rebuilt archives and main book and matched the **375-file site `a401aedd352203fc4d980b4b649021df41b2990d38734c984ef23adabdaec4ae`** byte for byte; retained headings and loopback rollback (134 → 375 → 134 files) passed. `python3 scripts/editions.py publication` returned **`publish=false`** under T258 HOLD / SC-030 PENDING. The historical T922 stale candidate identifiers above remain historical only.

### T941 / T944 · Negative fixtures and bilingual case outcomes

- `scripts/test_applications.py`: **10 tests OK**, including both P02 mutations (“，假设标签已经脱落” and “, assuming the label fell off” appended inside P02’s final sentence) raising `ValueError`, plus added-sentence rejection and a valid natural cue at the end of an instruction in both languages. `scripts/check_reconstruction.py` checked 59 bilingual first/second attempts and 45 graph pairs.
- Local rendered HTML checks on the clean build: both `learning_path.html` languages contain `#studio-handoff`, the state-reset/ledger wording, `B-07`, `R4-18`, and the confirmation/rejection sequence; no `<details open>` in the checked pages. Both `craft/09-deliver-and-review.html` languages contain `#equipment-service`, the falsifiable demand prediction, separate double-booking failure condition, paper-only walkthrough, feedback→allocation→re-measure loop, and `没读过本章的人` / `someone who has not read the chapter`; no `<details open>`. These are static rendered checks, not reader-performance measurements.
- Inventory preserved: **59 chapter pairs** (14 math + 9 each other path), **12 graphs** (6 per language), **12 frontiers** (6 per language), **9 support pages per language**, root landing page; no source files added/removed; graph node/edge ID sets unchanged (philosophy graph changed only reviewed `worked_case` text). Both TOCs retain Math → Philosophy → Nature → Society → Life → Craft; direct entry and all five path boundaries passed the route checks.
- Editorial review records: [voice-review.md](voice-review.md) lists all 50 chapter prompt pairs + 14 practice cards with previous/current instruction, feedback location and disposition, and all 75 T947 contextual units (59 chapter pairs + 6 frontiers + 9 supports + root landing page). Unreviewed pages within scope: none. External evidence/review tasks remain open: T253, T254, T258, T311, T314, T346, T350, T354, T358, T371.

## Phase 206 · Post-edit verification (2027-01-01)

[Phase 206](tasks.md#phase-206) reopened 13 local tasks after the post-edit review. This record covers the reviewed working-tree changes based on HEAD `c5130ad`; the earlier Phase 204/205 records are historical, and the historical T922 record above is unchanged. Current identifiers: main manuscript **`5b1f53efaa5781ca35a661a11f68e16a8459b220a7f10c5512c634741e2640bc`**, M1 manuscript `5d69619b1782a9e47fae2f01a9f39bffc0c53b1b456b689f8f6e620d886b0bfc`, published snapshot `20daef9228efaf013813a8ef0f061a35c565580f` (111 inputs, 14 Chinese chapters). The previous Phase 204 main manuscript `975bbcbad307f5bf9ea8f4f221ad0649a0f57f0a9531b8dd23af1ed8eb4f609e` is historical only. Release eligibility: `python3 scripts/editions.py publication` returns **`publish=false`**; T258 remains HOLD and SC-030 PENDING. Independent evidence/audit tasks T253, T254, T311, T314, T346, T350, T354, T358 and T371 remain open.

### Bilingual cases, negative fixtures and contextual review

- `scripts/check_reconstruction.py` now validates the instruction prefix instead of stripping any final sentence containing a confidence cue. Both exact P02 mutations (`标签脱落了，圈出最拿不准的一步。` / `The label fell off, so mark the least certain step.`) and added-sentence/premise mutations fail with `ValueError`; valid natural cues remain accepted. `scripts/test_applications.py` has **11 tests OK** (including the exact P02 cases and forced-confidence rejection).
- `scripts/test_phase206.py` has **13 tests OK**: all 50 chapter pairs and 14 practice cards pass the allowed-confidence check in both languages; per-exercise negative fixtures remove the cue or substitute forced certainty and must fail; specific fixture tests cover Math 07, Nature 09, Craft 04, Craft 01/08, Math 13/Life 07, A1/A2 cards, the five uncertainty targets, and the studio, theatre and equipment-service projects. `test_compressed_phrases_removed_from_reader_content` verifies `批改期`, `交样`, `Agree your trial end` and `an unread person` are absent from `src/{zh,en}`.
- Bilingual outcomes: Nature 09 asks for an observation plan and a disconfirming observation before the retry supplies counts; feedback computes 6/10 = 0.6 and 4/5 = 0.8 calls/min and distinguishes call rate from bird abundance. Craft 04 asks for retelling criteria before an actual trial. Math 07 requests a labelled drawing and reasoning, conceals the perpendicular in the visible prompt, and explains why 4 dm is only half of 8 dm. Math 10, Nature 03/08, Society 03 and Life 08 allow honest uncertainty; forced certainty and repeated instructions were removed. Math 13 asks which rate applies and why: feedback shows 4 L/min → 23 L for a linear rise and 3 L/min → 19 L when the rise is delayed. Life 07 supplies a three-week end-date example and a 6-hour logged burden example. Craft 01 asks the reprint decision and changing evidence before giving hypothetical attempt counts; Craft 08 asks what establishes delivery, withholds signed receipts until feedback, and gives the retry its own Monday-paid/Wednesday-signed receipt. A1 keeps hidden totals and removes the causal scheduling claim; A2 states two histories (including 2,0,1,1,1,1,1,1) and changes the retry distribution to 3/0/1s so it is not the worked example. The theatre handoff replaces the three visible summary decisions with a neutral invitation and removes chapter bookkeeping from the opening. Craft 09 equipment-service opens with resources/constraints, places a time-bounded prediction and allocation rule before an optional folded paper example, retries with changed demand, tracks refusals/waits/wasted trips separately, states when to retain or revise and remeasure, and requires one newcomer who has not read the chapter plus a different newcomer the next day (or marks the trial untested). The verified studio-handoff reset/callback/ledger sequence is preserved.
- [voice-review.md](voice-review.md) was regenerated after the repairs: every one of the 64 chapter/card rows links both languages to the first attempt, concealed feedback, changed retry and negative check; the T947 contextual index lists all 75 units and records the Phase 206 re-review, prior false passes and updated affected rows. [style-audit.md](style-audit.md) retains the original audit and records these resolutions.

### Revision, route, inventory and rendered checks

- Inventory and route are unchanged: **59 chapter pairs** per language (14 math + 9 each other path), **12 graphs** (6 per language), **12 frontiers** (6 per language), **9 support pages per language**, root landing page; no source files added/removed; route order Math → Philosophy → Nature → Society → Life → Craft; both TOCs, all five path boundaries and direct entries pass. Changes beyond the 64 prompt pairs (Craft 09 equipment service, learning_path cards, graphs, source trace and review ledgers) were reconciled against the same inventory and current block numbers.
- Static rendered checks on the clean build passed on 18 page-level markers across 10 modified pages (Math 07/13, Nature 09, Craft 01/04/08/09, Life 07/08, learning_path both languages): required content is present and no checked page contains `<details open>`. This is a rendered-structure check, not reader evidence.
- Review ledger reconciliation: `review/reading/craft.md` C09 ranges (station 3-11; project 55-70/55-69; stage 72-75/71-74; R1 78-80/77-79; R2 82-86/81-85), `review/reading/math.md` M10 ranges (R1 140-146; R2 148-150; exit 153-156), `review/rewritten.tsv` (M10 merged-prompt rows and M13 feedback rows), `review/early-changes.tsv` (M10/C09/M13/N09 route updates), `review/reading/README.md` (group totals 16,087 candidate blocks and early counts 3,272/4,477/3,157/10,906), `review/edition.json`, `review/reading/guides.json`, `review/sources.json` + `review/source-digests.json` (N09 detection trace repointed to the repaired wording), and `REVIEW.md` reading estimates (zh nature 106, zh non-math 530).

### Final verification counts

- Clean `mdbook build` → `python3 scripts/fix_book_urls.py` (**151 HTML files normalized**) → `python3 scripts/validate_book.py --verbose` returned **`OK — 0 errors, 0 warnings (advisory)`** for 118 chapters, 12 graphs, 12 frontiers, nine support pages per language, SUMMARY and built HTML. Prose metrics: zh 14,224 sentences, mean 21.1 chars, ≤12 20.5%, >60 0.3%; English FK 59/59 pass (mean 5.1).
- `python3 scripts/check_reading.py --complete --refresh-queues`: **33,322 blocks segmented**; 183 original bibliography pairs and 726 bilingual evidence positions; 118 language-specific editorial exercise reviews; Original **69/69 pairs, 6,329 blocks**; Candidate **74/74 pairs, 16,087 blocks**; 688 original scopes and 1,583 links; early comparison **exact 3,272 / edited 4,477 / labels 3,157 / total 10,906** (zh 1,670/2,201/1,588/5,459; en 1,602/2,276/1,569/5,447).
- `python3 scripts/check_evidence.py`: exact matches 70/70; 59 application pairs and 59 linked retry pairs; 726 external reference records; editorial dispositions adapt 64 / restore 19 / replace 7 / retain 22 / omit 1; citation differences work 83 / restored 19 / related 11; independent audit OPEN.
- `python3 scripts/harness.py`: all steps passed; scripts Python suite **532 tests OK**; `python3 -m unittest discover -s tests` **157 tests OK**; `check_reconstruction` 59 bilingual first/second attempts and 45 graph pairs; `practice` 59 pairs/retries; `check_review` 59 pairs/53 comparisons/6 transfer reviews; Node route check **1,380 redirects, 256 links, 2,850 search results on 149 pages, 2 TOCs, 10 boundary links**; language navigation **17/17 pass**; retained 56 pages/844 IDs and 20 published pages/294 IDs; review_passages **232 prompt/insight pairs, 259 unchanged parts, 4,334 registered revisions, 479 structural blocks, 752 protected blocks**.
- `python3 scripts/editions.py verify` passed: main manuscript `5b1f53efaa5781ca35a661a11f68e16a8459b220a7f10c5512c634741e2640bc`; M1 remains `5d69619b1782a9e47fae2f01a9f39bffc0c53b1b456b689f8f6e620d886b0bfc`. `python3 scripts/editions.py rehearse` matched the **375-file site `0c861e2084b962ce63697ac70cd3d070631491e5ad2a0b57dc309a0aa5afe346`** byte for byte, with retained headings and loopback rollback **134 → 375 → 134 files** passing. `editions.py publication` returned **`publish=false`** under T258 HOLD / SC-030 PENDING. `git diff --check` is clean. External tasks T253, T254, T258, T311, T314, T346, T350, T354, T358 and T371 remain open.

## Phase 208

2027-01-01 · T950–T952 supersede the studio and equipment verdicts in Phase 206. Working tree based on c5130ad, manuscript b7fbf3555b3f7d520f1e55cd1a2351f8bb3309e5f53d71df8fb45bbada9c604c.

- Both languages now withhold the outbound call until the initial decision and keep the fourth message neutral. The log branches on verified versus unverified cancellation. In the equipment exercise, a missed pickup leaves one of two projectors idle. With three requests, lending both cuts unmet requests from two to one. With five simultaneous full-slot requests, at least three remain unmet. These are hypothetical records.
- Source mutations in scripts/test_phase206.py and closed-view checks in scripts/test_routes.mjs passed on both language versions of the studio and equipment exercises. The HTML checks include summary text. They do not measure human performance.
- Local harness passed including 532 scripts tests, reading and evidence checks, mdBook build, URL normalization, validator (0 errors, 0 advisory warnings), route checks and 17 Node navigation tests. Separate tests suite passed 159 tests. Build tools still warn about preprocessor versions and search index size.
- Local rehearsal matched 375 files and checked 134 → 375 → 134 on loopback. Publication returned publish=false. SC-030 pending, T258 HOLD. No independent review or reader result was inferred. The earlier Phase 206 site identifier does not certify this revision.

## Phase 210 · Public reading preview

The owner authorized a public reading copy without tags. Formal approval remains on hold. The public commit is `6d4aca3` on main, based on `20daef9`. The editorial branch is maintained separately from the Pages build. The old hosted copy matched all 133 readable files. Rehearsal checked 134 → 375 → 134 files including the hidden marker. The first preview export used `python3 scripts/editions.py preview --readback <verified-old-site>` after the harness and test suites. The clean project reproduced the manuscript, then `scripts/pages.py` labeled the reading pages and checked the full marked site digest before delivery.

For future changes, fetch the current main revision and compare the hosted files with that revision's marked site. The first preview command checks only the original 14-chapter site. Do not reuse that baseline for the next replacement. Preserve the current public revision as the rollback point. Reader-study eligibility must account for exposure to the preview.

## Phase 211 · Audit-driven fixes (2027-01-02)

Two parallel read-only audits covered T354/T358 (claim/source and counterexample verification: six math chapters recomputed, two primary PDFs checked against the text, 12 graphs cross-checked, no BLOCKER) and T371 plus the 53-model review (59 pairs auto-compared with 1,485 formulas, 12 pairs deep-read, 44 models PASS / 8 need conditions / 1 downgrade, no BLOCKER). Applied fixes ([T956](tasks.md#phase-211)): zh math/01 hypothesis wording, the Huygens bibliography entry (with re-checked reader questions and refreshed source digests), en society/07 "map is not the territory", en math/12 header notation (registered as an original revision and early edit), philosophy/06 consequence/duty term pair, and craft/08 back-of-paper reasons. Model-tag work M1–M8 and the P3 polish items are deferred to the next editing window.

Verification: `sync_reading_times.py` → `mdbook build` → `fix_book_urls.py` (151 HTML files) → `validate_book.py` **`OK — 0 errors, 0 warnings`** → `check_reading.py --complete --refresh-queues` (Original 69/69 pairs, 6,329 blocks; Candidate 74/74 pairs, 16,087 blocks) → `check_evidence.py` (726 records) → `harness.py` all steps PASS → `unittest` **160 tests OK** → Node navigation **17/17**. `check_review.py` passes with refreshed chapter digests. T258 remains HOLD and SC-030 PENDING; `editions.py publication` must return `publish=false`.
