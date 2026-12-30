/* Optional reading and printing controls. All exercises and the project
 * sheet remain in the book without JavaScript. */
(() => {
    'use strict';

    // Narrow screens have room for the book name and language. Keep the
    // subtitle in the original heading for wider screens and printing.
    const title = document.querySelector('#mdbook-menu-bar .menu-title');
    if (title?.childNodes.length === 1 && title.firstChild.nodeType === Node.TEXT_NODE) {
        const split = title.textContent.indexOf(' - ');
        if (split > 0) {
            const subtitle = document.createElement('span');
            subtitle.className = 'menu-subtitle';
            subtitle.append(title.firstChild.splitText(split));
            title.append(subtitle);
        }
    }

    const main = document.querySelector('main');
    if (!main || main.querySelectorAll('h1').length !== 1) return;
    const paired = main.querySelector('[data-paired-bookmarks]');
    if (paired) {
        const shared = new Set(paired.dataset.pairedBookmarks.split(' '));
        const alongWithPage = () => {
            const nav = window.HelloLanguageNav;
            const button = document.getElementById('language-menu-button');
            if (!nav || !button) return;
            const current = nav.normalizePage(nav.getRelativePath(location.pathname));
            // The menu resolves the page and query first. Carry only a known,
            // shared exercise on the exact page. Never open a solution.
            const sync = () => {
                const target = main.querySelector(':target');
                const fragment = shared.has(target?.id) ? '#' + target.id : '';
                for (const link of document.querySelectorAll('#language-menu a[data-lang-code]')) {
                    if (!['zh', 'en'].includes(link.dataset.langCode) || !link.hasAttribute('href')) continue;
                    const page = nav.getRelativePath(link.pathname, link.dataset.langCode);
                    if (current && nav.normalizePage(page) === current) {
                        link.setAttribute('href', link.getAttribute('href').split('#')[0] + fragment);
                    }
                }
            };
            button.addEventListener('click', sync);
            window.addEventListener('hashchange', sync);
            sync();
        };
        if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', alongWithPage);
        else alongWithPage();
    }
    // Only the author marks a folded question. Other extensions can be hints or keys.
    const promptSelector = 'details.practice, details.extension[data-question]';
    if (main.querySelector(promptSelector)) {
        const openQuestion = () => {
            // The browser may assign :target only after scripts have run.
            let id;
            try { id = decodeURIComponent(window.location.hash.slice(1)); }
            catch { return; }
            const question = document.getElementById(id);
            if (question?.matches(promptSelector) && main.contains(question)) {
                question.open = true;
            }
        };
        window.addEventListener('hashchange', openQuestion);
        // An in-page link can be used again after the reader closes the question.
        main.addEventListener('click', event => {
            const link = event.target.closest('a[href^="#"]');
            if (link && !event.defaultPrevented && !event.ctrlKey && !event.metaKey &&
                !event.shiftKey && !event.altKey && link.hash === window.location.hash) openQuestion();
        });
        openQuestion();
    }
    const button = (text, action) => {
        const node = document.createElement('button');
        node.type = 'button';
        node.textContent = text;
        node.addEventListener('click', action);
        return node;
    };

    const sheet = main.querySelector(':scope > .project-paper');
    if (sheet && typeof window.print === 'function') {
        const controls = document.createElement('div');
        controls.className = 'project-print';
        const label = sheet.lang === 'zh' ? '只打印这张项目表' : 'Print just this sheet';
        const restore = () => document.body.classList.remove('print-project');
        window.addEventListener('afterprint', restore);
        controls.append(button(label, () => {
            document.body.classList.add('print-project');
            try { window.print(); }
            finally { restore(); }
        }));
        sheet.before(controls);
    }

    const marker = block => block.querySelector('p > strong:first-child')?.textContent.trim();
    const stops = Array.from(main.querySelectorAll(':scope > blockquote'))
        .filter(b => ['停下来想一想', 'Stop and Think'].includes(marker(b)));
    if (!stops.length) return;
    const zh = marker(stops[0]) === '停下来想一想';

    let position = -1;
    const top = document.createElement('div');
    top.className = 'reading-pause';
    const start = zh ? '读到思考题时遮住下文' : 'Pause at each Stop and Think';
    const finish = zh ? '显示全文' : 'Show full chapter';
    const toggle = button(start, () => position < 0 ? pauseAt(0) : clear());
    top.append(toggle);
    main.querySelector('h1').after(top);

    const edge = document.createElement('div');
    edge.className = 'reading-pause reading-edge';
    const progress = document.createElement('span');
    const next = button('', () => advance(false));
    edge.append(progress, next, button(finish, () => advance(true)));

    function pauseAt(n) {
        position = n;
        toggle.textContent = finish;
        progress.textContent = zh ? '思考题　' : 'Pause ';
        progress.textContent += (n + 1) + ' / ' + stops.length;
        next.textContent = n + 1 < stops.length
            ? (zh ? '看解释，读到下一题' : 'Read on to the next pause')
            : (zh ? '看解释，读完本章' : 'Read the rest');
        edge.lastChild.hidden = n + 1 === stops.length;
        stops[n].after(edge);
        document.body.classList.add('reading-paused');
    }

    function clear() {
        position = -1;
        edge.remove();
        main.classList.remove('checking-source');
        toggle.textContent = start;
        document.body.classList.remove('reading-paused');
        // The page index measures headings while the chapter is being read.
        window.dispatchEvent(new Event('scroll'));
    }

    function advance(all) {
        // Focus the first newly revealed line, not the next question.
        let first = edge.nextElementSibling;
        if (all || position + 1 === stops.length) clear();
        else pauseAt(position + 1);
        if (!first) return;
        if (!all && first.matches('details')) {
            first.open = true;
            first = first.querySelector('summary') || first;
        }
        if (!first.matches('summary, a[href], button, [tabindex]')) {
            first.tabIndex = -1;
            first.addEventListener('blur', () => first.removeAttribute('tabindex'), {once:true});
        }
        first.focus({preventScroll:true});
        const bounds = first.getBoundingClientRect();
        if (bounds.top > window.innerHeight - 90 || bounds.top < 60) {
            first.scrollIntoView({block:'start', behavior:'instant'});
        }
    }

    // Same-page bookmarks and footnotes must remain reachable even below the pause.
    function reveal(target) {
        if (position < 0) return;
        const checking = !!target?.closest('.chapter-sources');
        main.classList.toggle('checking-source', checking);
        if (checking || !target || !main.contains(target)) return;
        if (edge.compareDocumentPosition(target) & Node.DOCUMENT_POSITION_FOLLOWING) {
            clear();
            target.scrollIntoView({block:'start'});
        }
    }
    window.addEventListener('hashchange', () => reveal(document.querySelector(':target')));
    main.addEventListener('click', event => {
        const link = event.target.closest('a[href^="#"]');
        if (position < 0 || !link || event.defaultPrevented || event.ctrlKey || event.metaKey) return;
        try { reveal(document.getElementById(decodeURIComponent(link.hash.slice(1)))); }
        catch { /* Leave malformed fragments to the browser. */ }
    });
})();
