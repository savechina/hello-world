// This Source Code Form is subject to the terms of the Mozilla Public
// License, v. 2.0. If a copy of the MPL was not distributed with this
// file, You can obtain one at https://mozilla.org/MPL/2.0/.

(() => {
    // Most pages (introduction, support pages, 404) contain no diagrams.
    // Keep the 2.5 MB Mermaid runtime off those pages and load it on demand.
    if (!document.querySelector('pre.mermaid, .mermaid')) {
        return;
    }

    const darkThemes = ['ayu', 'navy', 'coal'];
    const lightThemes = ['light', 'rust'];

    const classList = document.documentElement.classList;
    let lastThemeWasLight = true;
    for (const cssClass of classList) {
        if (darkThemes.includes(cssClass)) {
            lastThemeWasLight = false;
            break;
        }
    }

    const theme = lastThemeWasLight ? 'default' : 'dark';

    // mermaid-init.js is served from the same assets/js directory as the
    // locally vendored mermaid.min.js (the latter is copied from src/).
    const scriptEl = document.currentScript;
    const scriptUrl = scriptEl && scriptEl.src
        ? new URL('.', scriptEl.src).href
        : new URL('assets/js/', window.location.href).href;
    const mermaidUrl = new URL('mermaid.min.js', scriptUrl).href;

    const initialize = () => {
        window.mermaid.initialize({ startOnLoad: true, theme });

        // Large path graphs lose most of their type size when fitted to a phone.
        // The static text view and its links also work with JavaScript disabled.
        for (const toggle of document.querySelectorAll('.map-size[aria-controls]')) {
            const box = document.getElementById(toggle.getAttribute('aria-controls'));
            if (!box) continue;
            const ready = () => {
                const svg = box.querySelector('svg');
                if (!svg || !svg.viewBox.baseVal.width || !svg.querySelector('g.node')) return;
                observer.disconnect();
                toggle.hidden = false;
                toggle.addEventListener('click', () => {
                    // Mermaid replaces its measuring SVG with the final one.
                    const svg = box.querySelector('svg');
                    if (!svg) return;
                    const full = box.classList.toggle('full-scale');
                    toggle.setAttribute('aria-pressed', String(full));
                    svg.style.width = full ? svg.viewBox.baseVal.width + 'px' : '';
                    box.scrollTop = 0;
                    box.scrollLeft = 0;
                    if (full) {
                        const first = svg.querySelector('g.node').getBoundingClientRect();
                        box.scrollLeft = first.x - box.getBoundingClientRect().x + (first.width - box.clientWidth) / 2;
                    }
                });
            };
            const observer = new MutationObserver(ready);
            observer.observe(box, { childList: true, subtree: true, attributes: true, attributeFilter: ['viewBox'] });
            ready();
        }

        // Simplest way to make mermaid re-render in a changed theme is a reload.
        const bindReload = (id, shouldReload) => {
            const button = document.getElementById(id);
            if (button) {
                button.addEventListener('click', () => {
                    if (shouldReload()) {
                        window.location.reload();
                    }
                });
            }
        };
        for (const darkTheme of darkThemes) {
            bindReload('mdbook-theme-' + darkTheme, () => lastThemeWasLight);
        }
        for (const lightTheme of lightThemes) {
            bindReload('mdbook-theme-' + lightTheme, () => !lastThemeWasLight);
        }
    };

    const script = document.createElement('script');
    script.src = mermaidUrl;
    script.async = true;
    script.dataset.mermaidRuntime = 'true';
    script.addEventListener('load', initialize, { once: true });
    script.addEventListener('error', () => {
        console.error('Failed to load local Mermaid runtime:', mermaidUrl);
    }, { once: true });
    document.body.appendChild(script);
})();
