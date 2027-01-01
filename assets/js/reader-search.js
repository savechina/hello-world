// mdBook 0.5.4 stores both texts but its English trimmer drops Han queries.
// Use the same lazily loaded sections, keyboard controls and URL history.
(() => {
  'use strict';
  const field = document.getElementById('mdbook-searchbar');
  const header = document.getElementById('mdbook-searchresults-header');
  const list = document.getElementById('mdbook-searchresults');
  const outer = document.getElementById('mdbook-searchresults-outer');
  if (!field || !header || !list || !outer) return;
  const chinese = document.documentElement.lang.startsWith('zh');
  if (chinese) field.placeholder = '在书中搜索';
  field.setAttribute('aria-label', field.placeholder);
  field.setAttribute('aria-describedby', header.id);

  // mdBook skips fetching an index while a script with this ID exists.
  // Retire a failed download so closing and reopening search also works.
  const indexId = 'mdbook-search-index';
  function unavailable(script) {
    if (!script.isConnected || window.search?.index) return;
    script.remove();
    field.form.classList.remove('searching');
    const note = document.createElement('div');
    note.className = 'search-retry';
    note.setAttribute('role', 'alert');
    const retry = document.createElement('button');
    retry.type = 'button';
    retry.textContent = chinese ? '重试' : 'Retry';
    note.append(chinese ? '搜索索引未能加载。' : 'The search index could not load. ', retry);
    field.form.append(note);

    // The normal search toggle and the retry button share mdBook's loader.
    const pending = new MutationObserver(() => {
      if (!document.getElementById(indexId)) return;
      pending.disconnect();
      note.remove();
    });
    pending.observe(document.head, {childList:true});
    retry.onclick = () => {
      field.focus();
      if (document.getElementById(indexId)) return;
      field.form.classList.add('searching');
      const next = document.createElement('script');
      next.id = indexId;
      next.src = script.src;
      next.onload = script.onload;
      document.head.append(next);
    };
  }
  document.addEventListener('error', event => {
    if (event.target.id === indexId) unavailable(event.target);
  }, true);
  // A direct ?search= link starts fetching before this extension executes.
  const initial = document.getElementById(indexId);
  if (initial) window.addEventListener('load', () => unavailable(initial), {once:true});

  function matches(config, query, within) {
    const terms = query.toLowerCase().split(/\s+/u).map(term => {
      if (!/^[a-z]+$/.test(term)) return text => text.includes(term);
      const word = new RegExp('\\b' + term + '\\b');
      return text => word.test(text);
    });
    const pages = new Map();
    const docs = config.index.documentStore.docs;
    config.doc_urls.forEach((url, ref) => {
      if (within && !within.has(url)) return;
      const doc = docs[ref];
      const heading = doc.title.toLowerCase();
      const body = doc.body.toLowerCase();
      const context = doc.breadcrumbs.toLowerCase();
      if (!terms.every(found => found(context) || found(body))) return;
      // A chapter title is repeated in the breadcrumb of every subsection.
      if (!terms.some(found => found(heading) || found(body))) return;
      const path = url.split('#')[0];
      const page = pages.get(path) || {sections: 0, rank: -Infinity};
      page.sections++;
      const titleMatch = terms.every(found => found(heading));
      // Prefer an exact topic heading or the first worked section to a list
      // of prerequisites, objectives or recap questions that mentions it.
      const outline = /^(前置要求|你会学到什么|小结与下一步|自己重新发明|知识检查|掌握标准|prerequisites|what you will learn|summary and next|reinvent it yourself|knowledge check|mastery criteria)/u.test(heading);
      const rank = (heading === query.toLowerCase() ? 8 : titleMatch ? 5 : 0) +
        (terms.every(found => found(body)) ? 1 : 0) - (outline ? 4 : 0);
      if (rank > page.rank) Object.assign(page, {rank, doc, url});
      // Prefer a chapter teaching the term over a passing mention in an index.
      const chapter = /\/\d\d-/.test(path);
      page.score = (chapter ? 5 : 0) + Math.min(8, page.sections) + page.rank;
      pages.set(path, page);
    });
    return [...pages.values()].sort((a, b) => b.score - a.score);
  }

  function showChinese(config, query, base) {
    const results = matches(config, query);
    const visible = results.slice(0, config.results_options.limit_results);
    const items = visible.map(({doc, url}) => {
      const li = document.createElement('li');
      const link = document.createElement('a');
      const target = new URL(url, base);
      // mdBook decodes spaces in highlight with decodeURIComponent.
      target.search = '?highlight=' + encodeURIComponent(query);
      link.href = target.href;
      link.className = 'section-match';
      link.textContent = doc.breadcrumbs;
      li.append(link);
      return li;
    });
    list.replaceChildren(...items);
    header.textContent = results.length ? '找到 ' + results.length + ' 篇相关内容' +
      (visible.length < results.length ? '，显示前 ' + visible.length + ' 篇' : '') :
      '没有找到“' + query + '”，试试更短的词。';
  }

  // The English stemmer can match "integral" to "integrity". Promote one
  // literal match per page, retaining all native teasers and stems.
  function promoteExact(config, query, base) {
    const items = new Map();
    const prefix = new URL('.', base).pathname;
    for (const item of list.children) {
      const link = item.querySelector('a');
      const path = link.pathname.slice(prefix.length);
      if (path.startsWith('en/') || path.startsWith('zh/')) {
        items.set(path + decodeURIComponent(link.hash), item);
      }
    }
    const hits = matches(config, query, items);
    // A term such as AI appears in both languages.
    const local = hit => hit.url.startsWith(chinese ? 'zh/' : 'en/') && hit.rank >= 0;
    hits.sort((a, b) => Number(local(b)) - Number(local(a)));
    list.prepend(...hits.map(hit => items.get(hit.url)));
  }

  // The index may finish loading after the reader has already typed a query.
  let last;
  function rendered() {
    const query = field.value.trim();
    if (!query || !window.search?.index?.documentStore?.docs) return;
    const base = new URL(window.path_to_searchindex_js, document.baseURI);
    if (/\p{Script=Han}/u.test(query)) {
      showChinese(window.search, query, base);
      observer.takeRecords();
    } else if (/^[a-z]{2,}$/i.test(query)) {
      promoteExact(window.search, query, base);
    }
    last = {query, items: [...list.children]};
  }
  const observer = new MutationObserver(rendered);
  observer.observe(header, {childList: true});
  rendered();

  // Paste, the clear button and input-method commits need not produce keyup.
  function refresh() {
    field.dispatchEvent(new KeyboardEvent('keyup'));
    // mdBook clears the list but remembers its last query. Pasting that
    // exact query again skips its renderer for both languages.
    if (last?.query === field.value.trim() && outer.classList.contains('hidden')) {
      list.replaceChildren(...last.items);
      outer.classList.remove('hidden');
    }
  }
  field.addEventListener('keydown', event => {
    if (event.isComposing) event.stopPropagation();
  });
  field.addEventListener('compositionend', refresh);
  field.addEventListener('input', event => {
    if (!event.isComposing) refresh();
  });
})();
