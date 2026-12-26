# Multilingual Navigation Contract

**Feature**: `001-general-knowledge` | **Version**: 1.1 | **Date**: 2026-12-26
**Spec**: FR-011, FR-038, SC-007, SC-031, User Stories 6 and 7
**Related**: `contracts/authoring-contract.md` §10, `data-model.md` §7, `research.md` Decision 21

Reader-facing interface contract for language switching, active-language sidebar TOC, and missing-translation fallback. Normative keywords: MUST, SHOULD, MAY.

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
- Dynamic TOC replacement: on language pages, replace the `<mdbook-sidebar-scrollbox>` content with a new `<ol class="chapter">` built from the neutral root overview + active-language rows (deep-cloned from the rendered TOC so processed `path_to_root` hrefs and `.active` are retained). Replacement MUST preserve/reinitialize mdBook state: `scrollTop`, `.chapter-fold-toggle` click handlers, active link, and `.on-this-page` header rows (move existing rows after the new active link; if not yet inserted, leave them for mdBook's `DOMContentLoaded` handler). On the root page keep the full bilingual TOC.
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
4. Reinitialize mdBook state: preserve `scrollTop`; reattach `.chapter-fold-toggle` click handlers; ensure the active link remains marked; move existing `.on-this-page`/`.header-item` rows after the new active link if they already exist, otherwise let mdBook's `DOMContentLoaded` handler insert them.
5. Do NOT remove active-language page entries, mdBook's dynamic `.header-item` page-heading rows, or the root overview.
6. Replacement MUST run after mdBook inserts the TOC and MUST avoid a persistent bilingual flash (short pre-replacement visibility guard with timeout/reveal fallback).
7. On the root page, keep all language sections as the bilingual landing TOC; no language is marked active.

### 3.3 Language menu

- The menu lists every registry language in display order with native labels.
- The active language is marked `aria-current="true"`; root has none.
- Selecting a language resolves a target URL per §3.4 and navigates there.
- Menu labels and accessible names MUST be plain and understandable without jargon.

### 3.4 Switch and fallback algorithm

Given current URL and target language, compute `targetPath` using the captured full-language route index (all available links from the original TOC):

1. **Exact**: if the same relative path exists under the target language (e.g., `zh/life/04-after-action-review.html` → `en/life/04-after-action-review.html`), navigate there.
2. **Nearest in path**: if exact is absent and the current page is inside a knowledge path (`<lang>/<path>/...`), choose the available target-language page in the same `<path>` with the smallest absolute difference in numeric chapter order; tie → lower order; if the current page has no numeric order (e.g., `frontier.html`), choose the first available page in that path.
3. **Home**: if no target-language page exists in that path, navigate to the target language home (`/<target>/introduction.html`, or the first available target-language TOC entry).
4. **Root**: on the bilingual root page, selecting a language navigates to that language's home (`/<target>/introduction.html` or first target-language TOC entry).
5. Drop localized heading hashes (`#...`) when switching; preserve query strings when present. Never produce a dead link.

### 3.5 Scope boundaries

- In scope: language menu, active-language sidebar TOC, exact/nearest/home switching, root-page language selection, keyboard/accessibility behavior.
- Out of scope: mdBook global search-index filtering by language, persisting the last chosen language across visits, server-side redirects, separate per-language builds, and authoring new language content.

## 4. Verification contract

- **Core logic tests**: `tests/test_language_nav.mjs` (Node built-in `node:test`, no npm dependencies) covers language detection, exact/nearest/home resolution, root behavior, and TOC replacement/route-index rules.
- **Built-HTML validator**: `scripts/validate_book.py` checks that built HTML links the language-navigation script/CSS and that every supported language has a built home; `tests/test_validate_book.py` covers the new checks.
- **Build gates**: `mdbook build` exits 0; `python3 scripts/fix_book_urls.py`; `python3 scripts/validate_book.py`; `python3 -m unittest discover -s tests`.
- **Manual/browser smoke** (quickstart §9): active-language-only TOC (no other-language nodes in DOM), menu labels/current marker, exact switch, root selection, keyboard Escape/focus, mobile sidebar, no console errors, no external CDN, active link/fold/scroll/on-this-page behavior preserved.

## 5. Saved links at migration (SC-031)

Keep the pilot routes unchanged through SC-030. Before replacing the tree, inventory the published HTML paths and linked fragments in each language. Decision 34 lists the 18 minimum common-sense URLs. Include every other renamed page as well.

- Generate a static compatibility page per retired URL during postprocessing. Use a relative destination with a visible localized link and target canonical metadata. Preserve the hosting prefix and offline use. Keep aliases outside SUMMARY, chapter totals, graphs and search.
- Map old fragments to equivalent sections. Preserve matching anchors or provide explicit fragment mappings with visible fallback links. For split topics expose all successors from the primary destination. Never guess a chapter by order.
- Example from the old English collaboration page: `../craft/07-collaboration-and-coordination.html`. The authenticity page instead links to `../life/01-self-knowledge-and-calibration.html`. Verify the same relative routes under zh.
- Verify one hop to a real same-language page, existing fragments and equivalent-page switching from the destination. Reject cycles, dead targets and silent home fallback. Ordinary missing translations retain §3 behavior.
