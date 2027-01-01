// Exercise the actual built redirect scripts offline, including encoded Chinese IDs.
import assert from 'node:assert/strict';
import {existsSync, readFileSync} from 'node:fs';
import {runInNewContext} from 'node:vm';
import path from 'node:path';

const base = new URL('../', import.meta.url);
const read = path => readFileSync(new URL(path, base), 'utf8');
const inventory = JSON.parse(read('legacy.json'));
// A valid URL can still take a reader to the wrong section after a merger.
// These topics share a chapter, or moved to a different path from the one
// suggested by the old title. Check them independently of the redirect data.
for (const lang of ['zh', 'en']) {
  const topic = (name, file, zh, en) => {
    const row = inventory[lang + '/' + name + '.html'];
    const expected = lang + '/' + file + '.html#' + (lang === 'zh' ? zh : en);
    assert.deepEqual(row.targets, [expected], name);
    assert.equal(row.routes[row.anchors[0]], expected, name);
  };
  const money = 'society/06-money-credit-and-debt';
  topic('society/02-debt-and-promises', money,
    '借的是十枚为什么要还十一枚', 'why-repay-eleven-for-ten');
  topic('society/04-double-entry-bookkeeping', money,
    '借贷记账法让借方等于贷方', 'the-debit-credit-method-makes-both-sides-balance');
  topic('common-sense/05-authenticity', 'life/08-choices-and-responsibility',
    '诚实需要说出多少', 'how-much-does-honesty-require');
  topic('nature/06-domino-effect-physics', 'nature/06-networks-and-contagion',
    '重心越过支点后重力怎样推动骨牌', 'how-gravity-turns-a-tile-once-its-center-of-mass-passes-the-pivot');
}
let count = 0, offline = 0;
for (const [old, row] of Object.entries(inventory)) {
  const html = read('book/' + old);
  const script = html.match(/<script>([\s\S]+?)<\/script>/)[1];
  const url = new URL(old, 'https://example.invalid/hello-world/');
  const links = Array.from(html.matchAll(/<a href="([^"]+)"/g), m => ({href:new URL(m[1],url).href}));
  // Without JavaScript every fallback must also work from a local file.
  const local = new URL('book/' + old, base);
  const fallback = Array.from(html.matchAll(/<a href="([^"]+)"/g), m => new URL(m[1], local));
  assert.ok(fallback.length > 0, old);
  const destinations = row.targets.map(s => s.split('#')[0]);
  const extras = [...new Set(Object.values(row.routes).map(s => s.split('#')[0]))]
    .filter(dest => !destinations.includes(dest)).sort();
  assert.deepEqual(fallback.map(link => link.href),
    [...row.targets, ...extras].map(dest => new URL('book/' + dest, base).href), old);
  for (const link of fallback) {
    const target = readFileSync(link, 'utf8');
    assert.ok(target.length > 0, link.href);
    if (link.hash) assert.ok(target.includes('id="' + decodeURIComponent(link.hash.slice(1)) + '"'), old);
    offline++;
  }
  function redirect(hash) {
    let result;
    const location = {hash, replace: path => { result = new URL(path, url); }};
    runInNewContext(script, {location, document:{querySelectorAll: () => links}});
    return result;
  }
  for (const key of row.anchors) {
    const target = redirect('#' + encodeURIComponent(key));
    assert.equal(decodeURIComponent(target.pathname + target.hash), '/hello-world/' + row.routes[key]);
    count++;
  }
  assert.equal(redirect('#unknown-fragment'), undefined);
  assert.equal(redirect('#%zz'), undefined);
  assert.equal(redirect('')?.href, row.targets.length === 1
    ? new URL('/hello-world/' + row.targets[0], url).href : undefined, old);
}
assert.equal(count, 1380);
console.log(count, 'legacy section redirects passed');
console.log(offline, 'offline links passed');

// Search results must survive custom heading IDs, translation and renaming.
// Read the actual lazy index for this build rather than predicting its slugs.
const home = read('book/index.html');
assert.match(home, /src="assets\/js\/reader-search(?:-[a-f0-9]+)?\.js"/);
const index = home.match(/window\.path_to_searchindex_js = "(searchindex[^"]*\.js)"/);
assert.ok(index, 'missing mdBook search index');
const context = {window:{search:{}}};
runInNewContext(read('book/' + index[1]), context);
const {doc_urls: urls, index: {documentStore: {docs}}} = context.window.search;
assert.equal(Object.keys(docs).length, urls.length);
assert.equal(new Set(urls).size, urls.length);
const ids = new Map();
for (const [ref, url] of urls.entries()) {
  const [file, fragment] = url.split('#');
  if (!ids.has(file)) {
    const html = read('book/' + file);
    ids.set(file, new Set(Array.from(html.matchAll(/\sid="([^"]+)"/g), m => m[1])));
  }
  assert.ok(docs[ref]?.breadcrumbs, url);
  if (file.startsWith('zh/')) {
    for (const text of [docs[ref].title, docs[ref].breadcrumbs, docs[ref].body]) {
      assert.equal(text.split('“').length, text.split('”').length, 'unpaired quotes at ' + url);
    }
  }
  assert.ok(fragment && ids.get(file).has(decodeURIComponent(fragment)), url);
}
for (const lang of ['zh', 'en']) {
  assert.ok(ids.has(lang + '/introduction.html'));
  assert.ok(ids.has(lang + '/learning_path.html'));
}
console.log(urls.length, 'search results checked on', ids.size, 'pages');

// T937: both TOCs, direct entry and previous/next across every path boundary.
const summary = read('src/SUMMARY.md');
const targets = [...summary.matchAll(/\]\(([^)\n]+\.md)\)/g)]
  .map(m => m[1].replace(/^README\.md$/, 'index.html').replace(/\.md$/, '.html'));
for (const target of targets) {
  const file = new URL('book/' + target, base);
  assert.ok(existsSync(file), 'missing direct entry ' + target);
}
const toc = read('book/toc.html');
const tocLinks = [...toc.matchAll(/href="([^"]+\.html)(?:#[^"]*)?"/g)].map(m => m[1])
  .filter(link => !/^https?:/.test(link));
assert.deepEqual(tocLinks, targets, 'built TOC order for both languages');
const boundaries = [
  ['math/frontier', 'philosophy/01-problem-framing'],
  ['philosophy/frontier', 'nature/01-systems-and-feedback'],
  ['nature/frontier', 'society/01-scarcity-and-choice'],
  ['society/frontier', 'life/01-self-knowledge-and-calibration'],
  ['life/frontier', 'craft/01-choosing-problems'],
];
function navTarget(page, html, rel) {
  const match = html.match(new RegExp(`<a[^>]*rel="${rel}[^"]*"[^>]*href="([^"]+)"`));
  assert.ok(match, page + ' missing ' + rel);
  return path.posix.normalize(path.posix.join(path.posix.dirname(page), match[1]));
}
for (const lang of ['zh', 'en']) {
  for (const [before, after] of boundaries) {
    const from = `${lang}/${before}.html`;
    const to = `${lang}/${after}.html`;
    assert.equal(navTarget(from, read('book/' + from), 'next'), to, 'next across ' + from);
    assert.equal(navTarget(to, read('book/' + to), 'prev'), from, 'prev across ' + to);
  }
}
console.log('2 TOCs,', boundaries.length * 2, 'boundary links and direct entries checked');

// A closed disclosure still shows its summary. Keep decisions out of the first view.
for (const lang of ['zh', 'en']) {
  const zh = lang === 'zh';
  const firstView = (page, id) => {
    const html = read(`book/${lang}/${page}.html`);
    const section = html.split(`<h3 id="${id}">`)[1]?.split(/<h[23]\b/)[0];
    assert.ok(section, lang + '/' + id);
    const panels = [...section.matchAll(/<details><summary>(.*?)<\/summary>(.*?)<\/details>/gs)];
    assert.equal(panels.length, 2, lang + '/' + id);
    const visible = section.replace(/<details><summary>(.*?)<\/summary>.*?<\/details>/gs, '$1');
    assert.doesNotMatch(visible, /<details\b/);
    return [visible, panels[0][2], panels[1][2]];
  };
  const [desk, call, key] = firstView('learning_path', 'studio-handoff');
  assert.match(desk, zh ? /署名“周”/ : /signed “Zhou”/);
  assert.doesNotMatch(desk, /已释放|已记下释放|回电确认|after the release|already been released|You call extension/i);
  assert.match(call, zh ? /你按登记本拨打短号 4127/ : /You call extension 4127 from the booking log/);
  assert.match(call, zh ? /保管员还没答复/ : /manager has not replied/);
  assert.match(key, zh ? /已核验，待批准/ : /verified, awaiting approval/);
  assert.match(key, zh ? /B-07 已释放/ : /B-07 released/);
  const [task, example, allocation] = firstView('craft/09-deliver-and-review', 'equipment-service');
  assert.doesNotMatch(task, /三组|按先后|three groups|first two|at least three/i);
  assert.match(task, zh ? /五组争两台/ : /five groups/);
  assert.match(example, zh ? /三组申请/ : /three groups apply/);
  assert.match(task, zh ? /只有 A、B 能改期/ : /Only A and B can reschedule/);
  assert.doesNotMatch(task, /借给 C、D|C and D priority/);
  assert.match(allocation, zh ? /借给 C、D/ : /C and D priority/);
  assert.match(allocation, zh ? /至少三组借不到/ : /at least three without/);
}
