# Multilingual Navigation Contract

**Feature**: `001-general-knowledge` | **Version**: 1.3 | **Date**: 2026-12-30
**Spec**: FR-011, FR-038, SC-007, SC-031, User Stories 6 and 7
**Related**: `contracts/authoring-contract.md` §10, `data-model.md` §7, `research.md` Decision 21

Reader-facing interface contract for language switching, active-language sidebar TOC, and missing-translation fallback. Normative keywords: MUST, SHOULD, MAY.


## Main workspace · 2026-12-30

The 59-pair edition has moved to the main `src/` tree. Use `old/m1/` for the registered 54 pairs and `old/published/` for the earlier public site. Preserve the M1 instruments and scores. The workspace move changes no learner outcome or release decision. Earlier references to a separate candidate describe the migration workspace before 2026-12-30.


## 1. Supported languages

The language registry is local/static and lists every supported language in display order. Initial entries:

| Code | Native label | Short label | `htmlLang` | Home path | TOC prefix |
|---|---|---|---|---|---|
| `zh` | 简体中文 | 中文 | `zh-CN` | `zh/introduction.html` | `zh/` |
| `en` | English | EN | `en` | `en/introduction.html` | `en/` |

- Adding a language MUST require only content files + one registry entry; no build redesign.
- Every language MUST have a source `introduction.md`, a built `introduction.html` home, and a language section in `src/SUMMARY.md`.
- The registry MUST be local; no runtime fetch, CDN, or third-party library is required.

## 2. DOM contract (mdBook 0.5.4)

- The sidebar is `#mdbook-sidebar`; mdBook populates `<mdbook-sidebar-scrollbox>` from its generated `toc-*.js` custom element. The language script MUST NOT depend on the legacy `#sidebar` selector.
- The language script MUST run/observe after the sidebar custom element inserts its `<ol class="chapter">`; it MAY use `customElements.whenDefined`, `MutationObserver`, and/or `DOMContentLoaded`/`load` fallbacks. It MUST capture the full rendered TOC snapshot and full-language route index before replacing the rendered TOC.
- On a language page clone the neutral overview and active-language rows from the rendered contents. Preserve the resolved links, current chapter, fold controls and page-heading rows. Keep the chapter in view when rows above it disappear. On the bilingual root keep the full contents.
- Language menu:
  - Trigger: a button in the mdBook menu bar (`.right-buttons` or equivalent) with `aria-haspopup="menu"` and `aria-expanded`.
  - Items: links with `data-lang-code="<code>"` and the native label; the active language link carries `aria-current="true"`; root/bilingual page has no active marker.
  - Keyboard/pointer: Tab/Shift+Tab, Enter/Space, Escape closes and returns focus to the trigger; visible focus indicator.
- Sidebar TOC entries are mdBook `li.chapter-item` rows, with language section titles in `.part-title` and page links in `<a href="...">`. The neutral root overview is `index.html` (`总览`).
- Right-side page TOC (`theme/pagetoc.js`) is generated from the active page's headings; it MUST remain unchanged and is inherently active-language.

## 3. Behavior contract

### 3.1 Active language detection

- Active language = the first path segment under the site base matching a registry `code` (e.g., `/hello-world/zh/...` → `zh`, `/hello-world/en/...` → `en`).
- The bilingual root page (`/hello-world/`) has `activeCode = null`.
- The script MUST work under GitHub Pages `site-url` (`/hello-world/`) and local `mdbook serve`/`file://` paths.

### 3.2 Dynamic TOC replacement

On a language page:

1. Capture the full rendered `<ol class="chapter">` snapshot and full-language route index before changing the DOM. Keep the route index in memory for language switching/fallback.
2. Build a new `<ol class="chapter">` containing the neutral root overview (`index.html`) and the active language's Part Titles and links; clone from the rendered DOM so processed `path_to_root` hrefs and `.active` are retained.
3. Replace the scrollbox content with the new `<ol>` (remove other-language nodes from the DOM, not merely hide them).
4. Measure the current chapter relative to the top of the scrollbox before removal. Restore its visible offset within the new scroll range. Center a newly marked or previously hidden link where space allows. A saved absolute `scrollTop` can hide the English chapter after the Chinese rows disappear. Restore `.chapter-fold-toggle` handlers and any existing `.on-this-page` or `.header-item` rows after the active link. Otherwise let mdBook insert those rows on `DOMContentLoaded`.
5. Do NOT remove active-language page entries, mdBook's dynamic `.header-item` page-heading rows, or the root overview.
6. Replacement MUST run after mdBook inserts the TOC and MUST avoid a persistent bilingual flash (short pre-replacement visibility guard with timeout/reveal fallback).
7. On the root page, keep all language sections as the bilingual landing TOC; no language is marked active.

### 3.3 Language menu

- The menu lists every registry language in display order with native labels.
- The active language is marked `aria-current="true"`; root has none.
- Selecting a language resolves a target URL per §3.4 and navigates there.
- Menu labels and accessible names MUST be plain and understandable without jargon. Check computed sizes with the mdBook theme. At browser defaults the current label is at least 14 CSS pixels and menu items at least 16. Keep the trigger and item targets at least 44 by 44 CSS pixels.

### 3.4 Switch and fallback algorithm

Use the full route index captured before filtering the sidebar. Compare extensionless chapter paths with their `.html` equivalents for both highlighting and switching. When a missing URL has a document base, resolve destinations from that book base. At `/hello-world/missing.html`, choosing English leads to `/hello-world/en/introduction.html`. A language segment buried inside an unrelated missing path has no effect.

1. **Exact**: if the same relative path exists under the target language (e.g., `zh/learning_path` → `en/learning_path.html`), navigate there.
2. **Nearest in path**: if exact is absent and the current page is inside a knowledge path (`<lang>/<path>/...`), choose the available target-language page in the same `<path>` with the smallest absolute difference in numeric chapter order; tie → lower order; if the current page has no numeric order (e.g., `frontier.html`), choose the first available page in that path.
3. **Home**: if no target-language page exists in that path, navigate to the target language home (`/<target>/introduction.html`, or the first available target-language TOC entry).
4. **Root**: on the bilingual root page, selecting a language navigates to that language's home (`/<target>/introduction.html` or first target-language TOC entry).
5. Drop localized heading hashes (`#...`) when switching; preserve query strings when present. Never produce a dead link.
6. In the candidate only, an exact bilingual page pair may keep a deliberate shared bookmark (T867). Match the explicit identifier on both source pages and verify a single reachable destination in each build. A folded question may open on arrival. Its solution, a nested hint, a generated heading, an unmatched alias and nearest-page or home fallback receive no forwarded fragment. Verify this with the four examples on the shared entry page. Keep the two 15-link directories and the original entry headings available without JavaScript.

### 3.5 Scope boundaries

- In scope: language menu, active-language sidebar TOC, exact/nearest/home switching, root-page language selection, keyboard/accessibility behavior.
- Out of scope: mdBook global search-index filtering by language, persisting the last chosen language across visits, server-side redirects, separate per-language builds, and authoring new language content.

### 3.6 Reaching a section by search in the candidate

The local index contains both languages. Open it on demand. Preserve mdBook keyboard navigation, English stemming and source heading identifiers. When a query contains Han characters, test the section text, title and surrounding chapter, then prefer one useful landing per page. Clearing and repeating a query MUST work. Accepting text during input composition MUST leave the reader in the search field. Check §4 against the actual index and HTML. Test an interrupted first request, query changes while loading, keyboard retry and a fresh search after reopening. Do not download anything on behalf of a reader who has not requested search.

### 3.7 Describing the destination

The candidate's canonical URL, social metadata and structured data identify the current reading page. Use its language, title and visible learning task. The six paths include Craft. Keep metadata for the book as a whole separate from a single chapter. Check both languages, the shared home, supporting and frontier pages, and the special handling of error, print and legacy pages.

## 4. Verification contract

- **Core logic tests**: `tests/test_language_nav.mjs` (Node built-in `node:test`, no npm dependencies) covers language detection, exact/nearest/home resolution, root behavior, and TOC replacement/route-index rules.
- **Built-HTML validator**: `scripts/validate_book.py` checks that built HTML links the language-navigation script/CSS and that every supported language has a built home; `tests/test_validate_book.py` covers the new checks.
- **Build gates**: `mdbook build` exits 0; `python3 scripts/fix_book_urls.py`; `python3 scripts/validate_book.py`; `python3 -m unittest discover -s tests`.
- **Manual/browser smoke** (quickstart §9): active-language-only TOC (no other-language nodes in DOM), menu labels/current marker, exact switch, root selection, keyboard Escape/focus, mobile sidebar, no console errors, no external CDN, active link/fold/scroll/on-this-page behavior preserved.

## 5. Saved links at migration (SC-031)

Keep the pilot routes unchanged through SC-030. Before replacing the tree, inventory the published HTML paths and linked fragments in each language. Decision 34 lists the 18 minimum common-sense URLs. Include every other renamed page as well.

- Generate a static compatibility page per retired URL during postprocessing. Use a relative destination with a visible localized link and target canonical metadata. Preserve the hosting prefix and offline use. Keep aliases outside SUMMARY, chapter totals, graphs and search.
- Map old fragments to equivalent sections. Preserve matching anchors or provide explicit fragment mappings with visible fallback links. For split topics expose all successors from the primary destination. Never guess a chapter by order.
- A bare URL to a single topic may need a chapter **and a section**. Preserve the option to start at a whole chapter when the old and new subjects still agree. The old collaboration chapter starts at Craft 07. Authenticity now opens at the honesty section of Life 08. For a split, show the old title and distinct choices. The former balanced-life chapter offers Life 07 on the reader's energy and Craft 03 on proofreading within a fixed hour. Keep its two section links distinct. Use the reviewed equivalents for both languages.
- The primary chapter supplies the canonical URL. Each additional topic link must point to a real heading if one is specified. Landing links must be visible with scripting off. Verify the section identity, not just the filename, for a direct link.
- Verify one hop to a real same-language page, existing fragments and equivalent-page switching from the destination. Reject cycles, dead targets and silent home fallback. Ordinary missing translations retain §3 behavior.

### 5.1 Previously hosted pages and pilot pages

The [public snapshot](../../../../old/published/inventory.json) identifies a 14-chapter Chinese book. It predates [the M1 inventory](../../../../old/m1/inventory.json). Check both. For the 20 published reading pages, each of the 294 old headings must land once. Use the [published heading map](../../../../review/published-headings.json) when a title changed. Bind an alias to its reviewed final heading ID after generation, keeping single-page fragments out of the combined print page. The two arithmetic questions in chapter 13 have distinct targets. Two older learning-map headings share one table.

The candidate harness checks these IDs, the pilot headings, changed filenames and every search-index address. [The separate browser check](../../../../scripts/test_reader.cjs) tests visible landing positions, input, fallback and keyboard behavior. A correct address does not establish that the text at the destination is equivalent. Check [the public opening cases](../../../../review/math-context.md#核对公开稿) and the original-to-candidate reading records separately.

Use `node scripts/test_reader.cjs --offline-only` to exercise the downloaded form of the book. Read the table of contents from disk. At 320 pixels, visit the home and every linked reading page with networking off. Check the active chapter, image decoding, formula errors, Mermaid rendering and page width. Visit every moved filename with and without scripts. A direct section must appear in view. The other choices must show readable links to their corresponding topics.
