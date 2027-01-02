// Optional local browser check. Requires Playwright and an installed Chromium.
const {chromium} = require('playwright');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const http = require('node:http');
const path = require('node:path');
const {pathToFileURL} = require('node:url');
const base = path.resolve(__dirname, '../book');
const evidence = require('../review/sources.json');
const readings = require('../review/further.json');
const publicHeadings = require('../old/published/inventory.json').headings;
const prefixes = {math:'M', philosophy:'P', society:'S', life:'L', craft:'C', nature:'N'};
const types = {
  '.html': 'text/html; charset=utf-8', '.js': 'text/javascript',
  '.css': 'text/css', '.svg': 'image/svg+xml', '.png': 'image/png', '.woff2': 'font/woff2'
};

const server = http.createServer((request, response) => {
  const pathname = new URL(request.url, 'http://localhost').pathname;
  let file = path.resolve(base, pathname.replace(/^\/hello-world\//, '') || 'index.html');
  const exists = p => p.startsWith(base + path.sep) && fs.statSync(p, {throwIfNoEntry:false})?.isFile();
  if (!exists(file)) {
    if (!path.extname(file) && exists(file + '.html')) {
      file += '.html';
    } else {
      response.statusCode = 404;
      file = path.join(base, '404.html');
    }
  }
  response.setHeader('Content-Type', types[path.extname(file)] || 'application/octet-stream');
  fs.createReadStream(file).pipe(response);
});

// Query the actual landing position without clicking or scrolling first.
// A target in the DOM can still be thousands of pixels below the viewport.
async function checkLanding(page) {
  const position = await page.evaluate(async () => {
    await document.fonts.ready;
    await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)));
    const target = document.querySelector('main :target');
    const top = target?.getBoundingClientRect().top;
    const menu = document.getElementById('mdbook-menu-bar');
    return {top, menuBottom: menu?.getBoundingClientRect().bottom || 0, height: innerHeight};
  });
  const {top, menuBottom, height} = position;
  assert.ok(top >= Math.max(0, menuBottom) - 2 && top < height / 2,
    page.url() + ' landed at ' + JSON.stringify(position));
}

// Check the actual files. Equal head counts and equal dimensions imply different pairs.
async function checkPlayground(figures) {
  assert.equal(await figures.count(), 3);
  const widths = [];
  for (const [i, label] of ['A','B','C'].entries()) {
    const figure = figures.nth(i);
    const picture = figure.locator('img').first();
    await picture.scrollIntoViewIfNeeded();
    const data = await picture.evaluate(async node => {
      await node.decode();
      const {naturalWidth:w, naturalHeight:h} = node;
      const canvas = document.createElement('canvas');
      canvas.width = w;
      canvas.height = h;
      const ctx = canvas.getContext('2d');
      ctx.drawImage(node,0,0);
      const color = (x,y) => [...ctx.getImageData(x*w/600,y*h/400,1,1).data].slice(0,3);
      return {w, h, href:node.closest('a').href, src:node.src, alt:node.alt,
        width:node.getBoundingClientRect().width, shirt:color(385,272), teammate:color(525,285)};
    });
    const size = i===0 ? [240,160] : [1200,800];
    assert.deepEqual([data.w,data.h], size);
    assert.equal(data.href, data.src);
    assert.ok(data.src.endsWith('images/field-'+label.toLowerCase()+'.png'));
    assert.match(data.alt, i===2 ? /只有一人|nobody else/ : /另一人|another/);
    assert.deepEqual(data.shirt, [255,223,105]);
    assert.deepEqual(data.teammate, i===2 ? [202,96,69] : [20,79,103]);
    const caption = await figure.locator('figcaption').innerText();
    assert.ok(caption.includes(size.join(' × ')) && caption.includes(['10:24','10:22','10:27'][i]));
    assert.ok(data.width > 140);
    widths.push(data.width);
  }
  assert.ok(Math.max(...widths)-Math.min(...widths) < 1);
}

async function checkMagazine(browser) {
  const page = await browser.newPage();
  try {
    await page.emulateMedia({media:'print'});
    await page.goto(pathToFileURL(path.resolve(__dirname, '../review/magazine.html')).href);
    await page.evaluate(async () => {
      await document.fonts.ready;
      await Promise.all([...document.images].map(image => image.decode()));
    });
    const pages = page.locator('article.sheet');
    assert.equal(await pages.count(), 8);
    for (let i=0; i<8; i++) {
      const sheet = pages.nth(i);
      const type = ['author','reader','evidence','make'][i%4];
      assert.equal(await sheet.getAttribute('lang'), i<4 ? 'zh' : 'en');
      assert.equal(await sheet.getAttribute('class'), 'sheet '+type);
      const {columns, space, lines, images, blanks, panels} = await sheet.evaluate(el => ({
        columns:el.scrollWidth-el.clientWidth,
        space:el.getBoundingClientRect().bottom-el.querySelector('footer').getBoundingClientRect().bottom,
        lines:el.querySelectorAll('.lines i').length,
        images:[...el.querySelectorAll('img')].map(img =>
          [img.src.split('/').pop(),img.naturalWidth,img.naturalHeight,Math.round(img.width)]),
        blanks:el.querySelectorAll('td:empty').length,
        panels:el.querySelectorAll('.panel').length
      }));
      assert.ok(columns <= 1 && space >= 36, 'print margins on '+type+' '+i);
      assert.equal(lines,[8,3,7,6][i%4]);
      assert.equal(blanks, type==='evidence' ? 4 : 0);
      assert.equal(panels, type==='make' ? 2 : 0);
      const text = await sheet.innerText();
      if (type==='reader') {
        assert.deepEqual(images, [['field-a.png',240,160,272],['field-b.png',1200,800,272],
                                  ['field-c.png',1200,800,272]]);
        assert.match(text,/10:24.*240 × 160.*10:22.*1200 × 800.*10:27.*1200 × 800/s);
        assert.doesNotMatch(text,/第二稿|接棒|draft two|baton/i);
      } else {
        assert.deepEqual(images,[]);
      }
      if (type==='author') {
        assert.equal(await sheet.locator('.slip i').count(),5);
        assert.doesNotMatch(text, /10:2[247]/);
      }
      assert.doesNotMatch(text, /C 最晚|C arrived last|E 是放大版|D could be/);
    }
    if (process.argv.includes('--write-magazine-paper')) {
      const out = path.resolve(__dirname,'../output/pdf/magazine-zh-en.pdf');
      fs.mkdirSync(path.dirname(out), {recursive:true});
      await page.pdf({path:out, printBackground:true, preferCSSPageSize:true,
                      tagged:true, outline:true});
    }
    await page.emulateMedia({media:'screen'});
    await page.setViewportSize({width:320,height:780});
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth),320);
  } finally {
    await page.close();
  }
}

// These are open exercises for the local review, separate from the pilot.
async function checkTankPaper(browser) {
  const page = await browser.newPage();
  try {
    await page.emulateMedia({media:'print'});
    await page.goto(pathToFileURL(path.resolve(__dirname,'../review/tank-shift.html')).href);
    await page.evaluate(() => document.fonts.ready);
    const cards = await page.locator('article.sheet').evaluateAll(items => items.map(s => ({
      lang:s.lang, text:s.querySelector('main').innerText,
      extra:s.scrollWidth - s.clientWidth,
      bottom:s.getBoundingClientRect().bottom - s.querySelector('footer').getBoundingClientRect().bottom,
      blanks:s.querySelectorAll('td:empty').length,
      points:Array.from(s.querySelectorAll('svg'), grid =>
        Array.from(grid.querySelectorAll('circle'), dot => [dot.cx.baseVal.value, dot.cy.baseVal.value])),
      rows:Array.from(s.querySelectorAll('.schedule tbody tr'),
        tr => Array.from(tr.querySelectorAll('td'), td => td.textContent))
    })));
    assert.equal(cards.length, 10);
    for (const [i, card] of cards.entries()) {
      assert.equal(card.lang, i < 5 ? 'zh-CN' : 'en');
      assert.equal(card.extra, 0);
      assert.ok(card.bottom >= 36, 'tank page ' + (i+1) + ' footer');
      assert.doesNotMatch(card.text, [/14\.61|6h|0\.61|5\.9/, /h²|0\.61|6\.1/,
        /\b(?:12|16|20|21)\b/, /\b(?:21|21\.5|22\.5|23)\b/, /5\.5|7\.5|b\s*\+\s*c/][i%5]);
      assert.equal(card.blanks, [12,0,0,0,4][i%5]);
    }
    for (const offset of [0,5]) {
      assert.deepEqual(cards[offset+2].points, [[]]);
      const dots = [[28,134],[100,74],[172,14]];
      assert.deepEqual(cards[offset+3].points,[dots,dots,dots]);
      const settings = ['0','','4','','8'];
      assert.deepEqual(cards[offset+4].rows,[settings,settings]);
    }
    if (process.argv.includes('--write-tank-paper')) {
      const target = path.resolve(__dirname, '../output/pdf/tank-shift-zh-en.pdf');
      fs.mkdirSync(path.dirname(target), {recursive:true});
      await page.pdf({path:target, printBackground:true, preferCSSPageSize:true,
                      tagged:true, outline:true});
    }
  } finally {
    await page.close();
  }
}

async function checkPaper(browser) {
  const page = await browser.newPage();
  try {
    await page.emulateMedia({media: 'print'});
    await page.goto(pathToFileURL(path.resolve(__dirname, '../review/math-paper.html')).href);
    const sheets = await page.locator('article.sheet').evaluateAll(async pages => {
      await document.fonts.ready;
      await Promise.all([...document.images].map(image => image.decode()));
      return pages.map(sheet => {
        const footer = sheet.querySelector('footer');
        const img = sheet.querySelector('img');
        return {
          lang: sheet.lang, text: sheet.innerText, width: sheet.scrollWidth - sheet.clientWidth,
          margin: sheet.getBoundingClientRect().bottom - footer.getBoundingClientRect().bottom,
          cards: sheet.querySelectorAll('.card-row div').length,
          maps: [...sheet.querySelectorAll('figure svg')].map(v => v.querySelectorAll('rect').length),
          paths: [...sheet.querySelectorAll('figure path')].map(p => p.getAttribute('d').split('M').length - 1),
          strip: img && img.getBoundingClientRect().width * 25.4 / 96
        };
      });
    });
    assert.equal(sheets.length, 8);
    for (const [i, sheet] of sheets.entries()) {
      assert.equal(sheet.lang, i < 4 ? 'zh-CN' : 'en');
      assert.equal(sheet.width, 0);
      assert.ok(sheet.margin >= 36, 'insufficient page margin on sheet ' + (i + 1));
      assert.doesNotMatch(sheet.text, [/平方|squar/i, /22|33|44|twelfth|十二/, /41%|50%|67%|18\.4%/,
                                         /2\s*×\s*5|\b30\b/][i%4]);
    }
    for (const i of [0, 4]) {
      assert.equal(sheets[i].cards, 8);
      // An outline, a wall and eleven family symbols in each town.
      assert.deepEqual(sheets[i+1].maps, [13,13]);
      // Two sets of 17 grid lines per pond.
      assert.deepEqual(sheets[i+2].paths, [34,34]);
      assert.ok(Math.abs(sheets[i+3].strip - 170) < .1);
    }
    if (process.argv.includes('--write-math-paper')) {
      const target = path.resolve(__dirname, '../output/pdf/math-paper-zh-en.pdf');
      fs.mkdirSync(path.dirname(target), {recursive:true});
      await page.pdf({path:target, printBackground:true, preferCSSPageSize:true,
                      tagged:true, outline:true});
    }
  } finally {
    await page.close();
  }
}

async function checkPractice(browser, width) {
  const page = await browser.newPage({viewport: {width, height: 880}, javaScriptEnabled: false});
  const local = name => pathToFileURL(path.resolve(__dirname, '../build', name)).href;
  for (const lang of ['zh', 'en']) {
    await page.goto(local('keys-' + lang + '.html'));
    assert.equal(await page.locator('article').count(), 59);
    assert.equal(await page.locator('details[open]').count(), 0);
    const rate = page.locator('article').filter({has: page.locator('a[href*="math/12-"]')});
    const id = await rate.getAttribute('id');
    await page.locator('nav a[href="#' + id + '"]').click();
    await rate.locator('summary').first().click();
    assert.equal(await page.locator('details[open]').count(), 1);
    const graphLink = rate.locator('details a[href*="math/12-"]');
    assert.ok(await graphLink.isVisible());
    await graphLink.click();
    assert.ok(await page.locator('main h3:target').isVisible());
    for (const kind of ['first', 'retry']) {
      await page.goto(local(kind + '-' + lang + '.html'));
      assert.equal(await page.locator('nav a').count(), 59);
      assert.equal(await page.locator('article:visible').count(), 0);
      assert.equal(await page.locator('details,script,article a:not(.back)').count(), 0);
      await page.locator('nav a[href="#' + id + '"]').press('Enter');
      const selected = page.locator('article:visible');
      assert.equal(await selected.count(), 1);
      assert.equal(await selected.getAttribute('id'), id);
      const math = await selected.locator('math annotation').allTextContents();
      assert.ok(math.includes(kind === 'first' ? 'V(t)=5+t^2' : 'V(t)=10+3t^2'));
      assert.ok(!math.includes('s(t)=t^2'));
      assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));
      await page.emulateMedia({media: 'print'});
      assert.equal(await selected.count(), 1);
      assert.equal(await page.locator('.back:visible').count(), 0);
      await page.emulateMedia({media: 'screen'});
      await selected.locator('.back').click();
      assert.equal(await page.locator('nav a:visible').count(), 59);
    }
  }
  await page.close();
  console.log(width, 'local question sheets PASS');
}

async function checkSourceQuestions(page, lang, name) {
  const [domain, type] = name.split('/');
  const code = type === 'frontier' ? prefixes[domain] + 'fr' : name;
  const rows = evidence.filter(r => r.id.split('.')[0] === code);
  const group = page.locator('main details.reader-sources');
  const checks = page.locator('main details.source-check');
  assert.equal(await checks.count(), rows.length, name);
  assert.equal(await group.count(), Number(rows.length > 0), name);
  if (!rows.length) return 0;
  const toggle = group.locator(':scope > summary');
  assert.equal(await checks.first().isVisible(), false);
  await toggle.press('Enter');
  assert.deepEqual(await group.locator('ol > li').evaluateAll(items => items.map(li => {
    const child = li.querySelector('details');
    const link = li.querySelector('a');
    return [child.open, child.querySelector('summary').textContent,
      child.querySelector('p').firstChild.textContent.trim(), link.getAttribute('href'),
      link.getBoundingClientRect().height >= 44];
  })), rows.map(r => [false, ...r.reader[lang], r.url, true]), name);
  const first = checks.first();
  const question = first.locator('summary');
  const answer = first.locator('p');
  assert.equal(await answer.isVisible(), false, name);
  await question.press('Space');
  assert.equal(await answer.isVisible(), true, name);
  assert.ok(await group.evaluate(el => el.scrollWidth <= el.clientWidth + 1), name);
  await question.press('Enter');
  await toggle.press('Space');
  assert.equal(await first.isVisible(), false, name);
  return rows.length + 1;
}

async function checkPauses(page, lang, slug) {
  if (/^math\/(07|08|12|13)-/.test(slug)) {
    const objectives = page.locator('main > details').first();
    const list = objectives.locator(':scope > ul');
    assert.equal(await list.count(), 1, slug);
    assert.ok(!await list.isVisible(), slug);
    const heading = objectives.locator('summary');
    await heading.press('Enter');
    assert.ok(await list.isVisible(), slug);
    await heading.press('Enter');
    assert.ok(!await list.isVisible(), slug);
  }
  const reached = await page.evaluate(() => {
    const main = document.querySelector('main');
    const cues = [...main.querySelectorAll('blockquote')].filter(
      q => /^(停下来想一想|Stop and Think)/.test(q.textContent.trim()));
    const start = main.querySelector('.reading-pause button');
    if (!start || !cues.length || start.offsetHeight < 44) return 0;
    start.click();
    for (const [i, prompt] of cues.entries()) {
      const edge = main.querySelector('.reading-edge');
      if (!edge || prompt.nextElementSibling !== edge || !prompt.offsetHeight ||
          !edge.textContent.includes((i + 1)+' / '+cues.length) ||
          edge.querySelector('button').offsetHeight < 44 ||
          !main.querySelector('h1').offsetHeight ||
          document.documentElement.scrollWidth > innerWidth + 1) return 0;
      for (let line = edge.nextElementSibling; line; line = line.nextElementSibling) {
        if (line.getClientRects().length) return 0;
      }
      const following = edge.nextElementSibling;
      edge.querySelector('button').click();
      if (following.matches('details')) {
        if (!following.open || document.activeElement !== following.querySelector('summary')) return 0;
        following.open = false;
      }
    }
    window.scrollTo({top:0,behavior:'instant'});
    return !main.querySelector('.reading-edge') && main.querySelector('.chapter-sources').offsetHeight
      ? cues.length : 0;
  });
  assert.ok(reached, lang+' pause '+slug);
  if (slug.startsWith('math/06-')) {
    const third = page.locator('main details').filter({has:page.locator('summary',
      {hasText:/第三块场地|third field/})});
    assert.equal(await third.evaluate(el => el.open), false);
    assert.doesNotMatch(await page.locator('main').innerText(), /155 除以 7|155 divided by 7/);
    await third.locator('summary').click();
    assert.match(await third.innerText(), /155 除以 7|155 divided by 7/);
    await third.locator('summary').click();
  }
  if (slug.startsWith('math/12-')) {
    const start = page.locator('main > .reading-pause:not(.reading-edge) button');
    const edge = page.locator('.reading-edge');
    assert.equal(await start.innerText(),lang==='zh' ? '读到思考题时遮住下文':'Pause at each Stop and Think');
    await start.press('Enter');
    assert.equal(await page.locator('.sidetoc').isVisible(),false);
    assert.equal(await page.locator('.chapter-sources').isVisible(),false);
    await edge.locator('button').first().press('Space');
    assert.match(await edge.innerText(), /2 . 4/);
    assert.ok(await page.evaluate(() => document.activeElement.matches('main > [tabindex="-1"]')));
    await page.emulateMedia({media:'print'});
    assert.equal(await start.isVisible(),false);
    assert.ok(await page.locator('.chapter-sources').isVisible());
    await page.emulateMedia({media:'screen'});
    const cite = page.locator('main .cite:visible').first();
    const returning = await cite.getAttribute('id');
    await cite.click();
    await page.locator('.chapter-sources li:target').waitFor({state:'visible'});
    assert.ok(await edge.isVisible(), 'checking evidence must keep the current pause');
    assert.equal(await page.locator('.chapter-sources li:visible').count(),1);
    const check = page.locator('.chapter-sources li:target details.source-check').first();
    assert.equal(await check.locator('p').isVisible(),false);
    await check.locator('summary').press('Enter');
    assert.ok(await check.locator('p').isVisible());
    await check.locator('summary').press('Space');
    assert.equal(await check.locator('p').isVisible(),false);
    await page.locator('.chapter-sources a[href="#'+returning+'"]').click();
    await page.locator('main .cite:target').waitFor({state:'visible'});
    assert.equal(await page.locator('.chapter-sources').isVisible(),false);
    assert.match(await edge.innerText(), /2 . 4/);
    await edge.locator('button').last().click();
    assert.equal(await edge.count(),0);
    await start.click();
    await page.evaluate(() => {
      location.hash = Array.from(document.querySelectorAll('main h2[id]')).at(-1).id;
    });
    await page.locator('main h2:target').waitFor({state:'visible'});
    assert.equal(await edge.count(),0);
    await page.evaluate(() => {
      history.replaceState(null, '', location.pathname);
      window.scrollTo({top:0,behavior:'instant'});
    });
  }
  return reached;
}

async function checkPathShortcuts(page, url) {
  await page.goto(url);
  const directory = page.locator('#study-paths a');
  assert.equal(await directory.count(), 6);
  const failures = await page.locator('main .path-shortcuts a').evaluateAll(links =>
    links.flatMap(link => {
      const target = document.getElementById(decodeURIComponent(link.hash.slice(1)));
      const box = link.getBoundingClientRect();
      return target && !target.closest('details.solution') && !target.parentElement.closest('details') &&
        box.height >= 44 && box.width >= 44 && box.right <= innerWidth + 1 ? [] : [link.outerHTML];
    }));
  assert.deepEqual(failures, []);
  for (let i = 0; i < 6; ++i) {
    await directory.nth(i).click();
    const links = page.locator('main h2:target + nav.path-shortcuts');
    assert.equal(await links.count(), 1);
    await checkLanding(page);
    const checklist = await links.locator('a').first().getAttribute('href');
    const offset = await links.evaluate((el, id) => {
      for (let s = el.nextElementSibling; s && s.tagName !== 'H2'; s = s.nextElementSibling) {
        if (s.tagName === 'H3' && '#' + s.id === id) return true;
      }
      return false;
    }, checklist);
    assert.ok(offset, checklist);
    await links.locator('a[href="#study-paths"]').click();
    await checkLanding(page);
  }
  await directory.nth(4).click();
  await page.locator('main h2:target + nav a[href="#craft-day"]').click();
  await checkLanding(page);
  const questions = page.locator('#craft-day > ul > li > a');
  assert.equal(await questions.count(), 8);
  for (let i = 0; i < 8; ++i) {
    const id = '#practice-c' + (i + 1);
    await questions.nth(i).click();
    await page.waitForURL(url + id);
    const task = page.locator(id);
    await task.locator(':scope > ol').first().waitFor({state:'visible'});
    await checkLanding(page);
    assert.equal(await task.locator('details[open]').count(), 0);
    await page.goBack();
    await page.waitForURL(url + '#craft-day');
    assert.equal(await page.locator('#craft-day details[open]').count(), 0);
  }
}

async function checkStudyMaps(page, lang) {
  const maps = page.locator('main details.map-reading');
  assert.equal(await maps.count(), 6);
  const routeNames = ['math', 'philosophy', 'nature', 'society', 'life', 'craft'];
  for (const [index, route] of routeNames.entries()) {
    const map = maps.nth(index);
    assert.equal(await map.evaluate(e => e.open), false, route);
    const summary = map.locator('summary');
    await summary.click();
    const chapters = map.locator('li');
    assert.equal(await chapters.count(), route === 'math' ? 14 : 9);
    const data = require('../src/' + lang + '/' + route + '/graph.json');
    const printed = await map.innerText();
    for (const item of data.nodes.filter(n => n.type === 'assessment_point')) {
      assert.ok(printed.includes(item.criteria), item.id);
      if (item.worked_case) assert.ok(!printed.includes(item.worked_case), 'solution in map ' + item.id);
    }
    assert.equal(await chapters.locator('strong a[href^="' + route + '/"]').count(),
      route === 'math' ? 14 : 9, route);
    assert.equal(await chapters.locator('.map-models').count(), await chapters.count());
    await summary.click();
    const viewport = page.locator('#map-' + route);
    const button = page.locator('button.map-size[aria-controls="map-' + route + '"]');
    const svg = viewport.locator('svg');
    await button.click();
    assert.equal(await button.getAttribute('aria-pressed'), 'true');
    assert.equal(await svg.locator('g.node').count(), data.nodes.length +
      new Set(data.edges.filter(e => e.type === 'cross_path').map(e => e.target_path + '/' + e.target)).size);
    assert.equal(await svg.locator('g.edgePaths path').count(), data.edges.length);
    const legible = await viewport.evaluate(box => {
      const diagram = box.querySelector('svg');
      const font = getComputedStyle(diagram.querySelector('g.node .nodeLabel')).fontSize;
      const effective = parseFloat(font) * diagram.getBoundingClientRect().width / diagram.viewBox.baseVal.width;
      const node = diagram.querySelector('g.node').getBoundingClientRect();
      const rect = box.getBoundingClientRect();
      return effective >= 14 && box.clientWidth < box.scrollWidth &&
        node.right > rect.left && node.left < rect.right && document.body.scrollWidth <= innerWidth;
    });
    assert.ok(legible, lang + ' ' + route + ' at full scale');
    await button.click();
    assert.equal(await button.getAttribute('aria-pressed'), 'false');
    assert.ok(await viewport.evaluate(box => box.scrollWidth <= box.clientWidth + 1), route);
  }
}

// A downloaded copy has no web server to resolve root-relative paths.
// Check the actual library files before exercising the hosted base below.
async function checkOfflineBook(browser) {
  const root = pathToFileURL(base + path.sep).href;
  const summary = fs.readFileSync(path.resolve(__dirname, '../src/SUMMARY.md'), 'utf8');
  const pages = Array.from(summary.matchAll(/\]\(([^)]+)\.md\)/g),
    m => (m[1] === 'README' ? 'index' : m[1]) + '.html');
  assert.equal(new Set(pages).size, 149);
  const moves = Object.entries(require('../legacy.json'));
  const unexpected = [];
  let pictures = 0, diagrams = 0;
  for (const javaScriptEnabled of [true, false]) {
    const page = await browser.newPage({offline:true, javaScriptEnabled, viewport:{width:320, height:750}});
    page.setDefaultTimeout(6000);
    page.on('pageerror', error => unexpected.push([page.url(), error.message]));
    page.on('request', request => {
      const url = request.url();
      if (/^https?:/.test(url) && url !== 'https://www.googletagmanager.com/gtag/js?id=G-JBDQHSMGWL') {
        unexpected.push([page.url(), url]);
      }
    });
    try {
      if (javaScriptEnabled) for (const file of pages) {
        await page.goto(root + file);
        if (file !== 'index.html') {
          const active = page.locator('ol.chapter a[aria-current=page]');
          assert.equal(await active.evaluate(link => link.href), page.url(), file);
        }
        const count = await page.locator('main .mermaid').count();
        if (count) await page.waitForFunction(n => document.querySelectorAll('main .mermaid svg').length === n, count);
        diagrams += count;
        pictures += await page.evaluate(async () => {
          const images = Array.from(document.querySelectorAll('main img'));
          for (const image of images) {
            image.loading = 'eager';
            await image.decode();
          }
          await document.fonts.ready;
          return images.length;
        });
        assert.equal(await page.locator('main .katex-error, main .mermaid svg[aria-roledescription=error]').count(), 0, file);
        assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), file);
      }
      for (const [old, row] of moves) {
        const targets = row.targets.map(t => new URL(t, root).href);
        const direct = javaScriptEnabled && targets.length === 1;
        await page.goto(root + old, {waitUntil:'domcontentloaded'}).catch(error => {
          if (!direct || !error.message.includes('ERR_ABORTED')) throw error;
        });
        if (direct) {
          await page.waitForURL(targets[0]);
          if (targets[0].includes('#')) await checkLanding(page);
        } else {
          assert.equal(page.url(), root + old);
          assert.equal(await page.locator('main h1').textContent(), row.title);
          const options = page.locator('main ul:first-of-type a');
          assert.deepEqual(await options.evaluateAll(list => list.map(a => a.href)), targets, old);
          assert.ok(await options.evaluateAll(list => list.every(a =>
            a.offsetHeight >= 44 && a.getBoundingClientRect().right <= innerWidth)), old);
        }
      }
    } finally {
      await page.close();
    }
  }
  assert.deepEqual(unexpected, []);
  console.log('Offline PASS', pages.length, 'pages,', diagrams, 'diagrams,', pictures, 'images,', moves.length, 'old URLs');
}

async function checkMovedTopics(browser, root, width) {
  const page = await browser.newPage({javaScriptEnabled:false, viewport:{width, height:750}});
  try {
    for (const lang of ['zh', 'en']) {
      const old = root + lang + '/common-sense/01-balanced-life.html';
      const choices = page.locator('main ul:first-of-type a');
      for (const [i, topic] of [
        /精力管理从一次试排开始|Energy management after rehearsal/,
        /一小时为什么换不来同样的进展|Why can an hour yield different/,
      ].entries()) {
        await page.goto(old);
        assert.equal(await choices.count(), 2);
        assert.match(await choices.nth(i).innerText(), topic);
        assert.ok(await choices.nth(i).evaluate(a => a.offsetHeight >= 44 && a.getBoundingClientRect().right <= innerWidth));
        await choices.nth(i).click();
        assert.match(await page.locator('main h3:target').innerText(), topic);
      }
    }
  } finally {
    await page.close();
  }
}

async function checkInterruptedSearch(page, root) {
  const field = page.locator('#mdbook-searchbar');
  const toggle = page.locator('#mdbook-search-toggle');
  const first = page.locator('#mdbook-searchresults a').first();
  const pattern = '**/searchindex-*.js';
  for (const [lang, term, next, label] of [
    ['zh', '导数', '积分', '重试'],
    ['en', 'derivative', 'integral', 'Retry'],
  ]) {
    let requests = 0;
    let resume;
    const hold = new Promise(resolve => { resume = resolve; });
    const interrupt = async route => {
      if (++requests === 1) return route.abort();
      await hold;
      return route.continue();
    };
    await page.route(pattern, interrupt);
    try {
      const url = root + lang + '/introduction.html';
      await page.goto(lang === 'zh' ? url + '?search=' + encodeURIComponent(term) : url);
      if (lang === 'en') {
        assert.equal(requests, 0);
        await toggle.click();
        await field.fill(term);
      }
      const retry = page.getByRole('button', {name:label, exact:true});
      await retry.waitFor();
      assert.equal(await field.inputValue(), term);
      assert.ok(await retry.evaluate(el => el.offsetHeight >= 44 && el.getBoundingClientRect().right <= innerWidth));
      if (lang === 'zh') await retry.press('Enter');
      else {
        await toggle.click();
        await toggle.click();
      }
      await retry.waitFor({state:'detached'});
      await field.fill(next);
      resume();
      await first.waitFor();
      assert.ok((await first.getAttribute('href')).includes(lang + '/math/13-calculus-accumulation.html'));
      assert.equal(requests, 2);
    } finally {
      resume();
      await page.unroute(pattern, interrupt);
    }
  }
}

async function checkReaderSearch(page, root) {
  await checkInterruptedSearch(page, root);
  await page.goto(root + 'zh/introduction.html');
  assert.equal(await page.locator('#mdbook-search-index').count(), 0);
  const field = page.locator('#mdbook-searchbar');
  const links = page.locator('#mdbook-searchresults a');
  await page.locator('#mdbook-search-toggle').click();
  await field.fill('导数');
  await links.first().waitFor();
  const first = await links.first().textContent();
  assert.match(first, /怎样从几次试算推到任意小的间隔/);
  await field.fill('');
  assert.equal(await links.count(), 0);
  await field.fill('导数');
  await links.first().waitFor();
  assert.equal(await links.first().textContent(), first);
  // Accepting an IME candidate must not also follow the first result.
  await field.dispatchEvent('keydown', {key:'Enter', isComposing:true});
  assert.ok(await field.isVisible());
  await field.press('Enter');
  await page.waitForURL(/zh\/math\/12-calculus-rates\.html\?highlight=/);
  await checkLanding(page);
  assert.ok(first.endsWith(await page.locator('main :target').innerText()));
  assert.ok(await page.locator('main mark').count() > 0);

  await page.goto(root + 'zh/learning_path.html?search=' + encodeURIComponent('人机分工'));
  await links.first().waitFor();
  for (const [query, dest] of [
    ['人机分工', 'zh/craft/08-tools-and-ai.html#service-team'],
    ['AI 分工', 'zh/craft/08-tools-and-ai.html#service-team'],
    ['积分', 'zh/math/13-calculus-accumulation.html#'],
    ['概率', 'zh/math/01-probability-intuition.html#'],
    ['领导力', 'zh/life/05-relationships-and-communication.html#'],
    ['牛顿', 'zh/math/13-calculus-accumulation.html#历史脉络'],
    ['创造', 'zh/learning_path.html#创造'],
  ]) {
    if (query !== '人机分工') await field.fill(query);
    const hits = await links.evaluateAll(as => as.map(a => ({
      url:a.href, height:a.getBoundingClientRect().height,
    })));
    assert.ok(hits.length && hits.every(h => h.height >= 44), query);
    const paths = hits.map(h => {
      const u = new URL(h.url);
      assert.ok(u.href.startsWith(root), u.href);
      assert.equal(u.searchParams.get('highlight'), query);
      return decodeURIComponent(u.pathname + u.hash);
    });
    assert.equal(new Set(paths.map(p => p.split('#')[0])).size, paths.length);
    assert.ok(paths.some(p => p.includes(dest)), query);
  }
  await field.fill('查不到的词<em>书</em>');
  assert.equal(await links.count(), 0);
  assert.match(await page.locator('#mdbook-searchresults-header').innerText(), /查不到的词<em>书<\/em>/);
  await field.fill('AI');
  assert.ok((await links.first().getAttribute('href')).includes('zh/craft/08-tools-and-ai'));
  await page.goto(root + 'en/introduction.html');
  await page.locator('#mdbook-search-toggle').click();
  for (const [term, dest] of [
    ['derivative', 'en/math/12-calculus-rates'],
    ['derivative', 'en/math/12-calculus-rates'],
    ['integral', 'en/math/13-calculus-accumulation'],
    ['leadership', 'en/life/05-relationships-and-communication'],
    ['AI', 'en/craft/08-tools-and-ai'],
  ]) {
    await field.fill(term);
    await links.first().waitFor();
    assert.ok((await links.first().getAttribute('href')).includes(dest), term);
    assert.ok(await page.locator('#mdbook-searchresults .teaser').count());
    await field.fill('');
  }
}

async function checkEntry(page, root) {
  const menu = page.locator('#language-menu-button');
  const next = lang => page.locator('#language-menu a[data-lang-code="' + lang + '"]');
  await page.goto(root);
  const start = page.locator('main .book-start a');
  assert.deepEqual(await start.evaluateAll(rows => rows.map(a=>a.getAttribute('href'))),
    ['zh/introduction.html', 'en/introduction.html']);
  assert.ok(await start.evaluateAll(rows => rows.every(el => {
    const b = el.getBoundingClientRect();
    return b.height >= 44 && b.top > 0 && b.bottom < 560 && b.right < innerWidth;
  })));
  const dir = page.locator('main .book-directory');
  assert.equal(await dir.locator('li').count(),30);
  assert.ok(await dir.evaluate(nav => {
    const [zh, en] = [...nav.children].map(d => [...d.querySelectorAll('li')]);
    return zh.every((li,i) => Math.abs(li.getBoundingClientRect().top - en[i].getBoundingClientRect().top)<1);
  }));
  for (const id of ['从这里开始', '中文', 'english', '关于-hello', '阅读方式']) {
    assert.equal(await page.locator('main [id="'+id+'"]').count(),1);
  }
  const work = page.locator('main .book-tasks a');
  const targets = ['introduction.html#one-card', 'learning_path.html#tank-shift',
    'nature/frontier.html#choose-gap', 'learning_path.html#picture-desk'];
  assert.deepEqual(await work.evaluateAll(nodes => nodes.map(a=>a.getAttribute('href'))),
    targets.flatMap(dest => ['zh/'+dest,'en/'+dest]));
  await menu.click();
  assert.equal(await next('en').evaluate(a=>a.href),root+'en/introduction.html');
  await menu.press('Escape');
  for (const [i, short] of targets.entries()) {
    await page.goto(root);
    await work.nth(2*i).click();
    await page.waitForURL(root+'zh/'+short);
    await checkLanding(page);
    if ((await menu.boundingBox()).y < 0) await page.evaluate(() => window.scrollBy(0, -100));
    await menu.click();
    assert.equal(await next('en').evaluate(a=>a.href), root+'en/'+short);
    await next('en').click();
    await page.waitForURL(root+'en/'+short);
    await checkLanding(page);
    assert.equal(await page.locator('main :target details[open]').count(), 0);
    if (short.includes('learning_path')) assert.ok(await page.locator('main :target > p').first().isVisible());
  }
  // A pretty URL, a query, and another hash on the same page.
  const baseURL = root + 'en/learning_path?from=notes';
  for (const [id, kept] of [['one-frame',true], ['practice-p1',true], ['meter-check',false],
                            ['math',false], ['no-such-question',false]]) {
    await page.goto(baseURL+'#'+id);
    await menu.press('Enter');
    assert.equal(await next('zh').getAttribute('href'),
      '/hello-world/zh/learning_path.html?from=notes'+(kept ? '#'+id : ''));
    await menu.press('Escape');
  }
}

async function checkPublicBookmarks(browser, root, width) {
  const height = 780;
  const page = await browser.newPage({viewport:{width, height}, javaScriptEnabled:width !== 320});
  try {
    let count = 0;
    for (const [file, ids] of Object.entries(publicHeadings)) {
      await page.goto(root + file);
      for (const id of ids) {
        const url = root + file + '#' + encodeURIComponent(id);
        await page.goto(url);
        // Use the visible title, including aliases within or before it.
        // Reading the coordinates must not cause Playwright to scroll it into view.
        const position = await page.evaluate(() => {
          const target = document.querySelector('main :target');
          const title = target?.closest('h1,h2,h3,h4,h5,h6') || target?.closest('p')?.nextElementSibling;
          if (!title || !/^H[1-6]$/.test(title.tagName) || !title.getClientRects().length) return null;
          const {top, bottom} = title.getBoundingClientRect();
          const menu = document.getElementById('mdbook-menu-bar');
          return {top, bottom, menu:Math.max(0, menu?.getBoundingClientRect().bottom || 0)};
        });
        assert.ok(position && position.top >= position.menu - 2 && position.bottom < height,
          url + ' landed at ' + JSON.stringify(position));
        count++;
      }
    }
    console.log(width, count, 'published bookmarks PASS');
  } finally {
    await page.close();
  }
}

async function checkRecovery(browser, root, width) {
  await checkPublicBookmarks(browser, root, width);
  const page = await browser.newPage({viewport:{width, height:880}, javaScriptEnabled:false});
  try {
    const target = root + 'zh/missing/old-bookmark.html';
    for (const lang of ['zh', 'en']) {
      const response = await page.goto(target);
      assert.equal(response.status(), 404);
      const toc = page.locator('#mdbook-sidebar .sidebar-iframe-outer');
      const closed = await toc.boundingBox();
      assert.ok(closed.x + closed.width <= 0, 'closed TOC covers the text');
      const toggle = page.locator('label[for="mdbook-sidebar-toggle-anchor"]');
      const toggleAndSettle = async () => {
        await toggle.click();
        await toc.evaluate(async frame => {
          const transitions = frame.closest('#mdbook-sidebar').getAnimations();
          await Promise.all(transitions.map(animation => animation.finished));
        });
      };
      await toggleAndSettle();
      const open = await toc.boundingBox();
      assert.ok(open.x >= 0 && open.x + open.width <= width);
      await toggleAndSettle();
      const closedAgain = await toc.boundingBox();
      assert.ok(closedAgain.x + closedAgain.width <= 0);
      const links = page.locator('main .book-start a');
      assert.deepEqual(await links.evaluateAll(list => list.map(a => a.href)), [
        'zh/learning_path.html', 'en/learning_path.html', 'zh/introduction.html', 'en/introduction.html',
      ].map(url => root + url));
      assert.ok(await links.evaluateAll(list => list.every(a => {
        const b = a.getBoundingClientRect();
        return b.height >= 44 && b.left >= 0 && b.right <= innerWidth;
      })));
      await page.locator('main a[href="' + lang + '/learning_path.html"]').press('Enter');
      await page.waitForURL(root + lang + '/learning_path.html', {timeout:5000});
      assert.equal(await page.locator('main #craft-route').count(), 1);
    }
  } finally {
    await page.close();
  }
}

async function checkLanguageNavigation(page, root) {
  const menu = page.locator('#language-menu-button');
  const english = page.locator('#language-menu a[data-lang-code="en"]');
  const active = page.locator('mdbook-sidebar-scrollbox a.active[aria-current="page"]');
  const missing = await page.goto(root + 'no/such/page.html');
  assert.equal(missing.status(), 404);
  await menu.click();
  assert.equal(await english.getAttribute('href'), '/hello-world/en/introduction.html');
  const current = menu.locator('.language-menu-current');
  assert.ok(await current.evaluate(el => parseFloat(getComputedStyle(el).fontSize) >= 14));
  for (const element of [menu, english, page.locator('#language-menu a[data-lang-code="zh"]')]) {
    const rect = await element.boundingBox();
    assert.ok(rect.height >= 44 && rect.width >= 44 && rect.x >= 0 &&
      rect.x + rect.width <= page.viewportSize().width, JSON.stringify(rect));
    if (element !== menu) {
      assert.ok(await element.evaluate(el => parseFloat(getComputedStyle(el).fontSize) >= 16));
    }
  }
  await english.click();
  await page.waitForURL(root + 'en/introduction.html');
  const originalSize = page.viewportSize();
  for (const width of [320, 390]) {
    await page.setViewportSize({width, height: originalSize.height});
    for (const lang of ['zh','en']) {
      await page.goto(root + lang + '/faq.html#rounded-mean');
      await checkLanding(page);
      assert.equal(await current.innerText(), lang === 'zh' ? '简体中文' : 'English');
      assert.ok(await current.evaluate(el => el.scrollWidth <= el.clientWidth));
      const title = page.locator('#mdbook-menu-bar .menu-title');
      assert.equal((await title.innerText()).replace(/\s+/g, ' ').trim(), 'Hello World');
      assert.ok(await title.evaluate(el => el.scrollWidth <= el.clientWidth &&
        el.getBoundingClientRect().bottom <= 51));
      await menu.click();
      assert.ok(await english.evaluate(a => a.getBoundingClientRect().right <= innerWidth));
      const other = lang === 'zh' ? 'en' : 'zh';
      const partner = page.locator('#language-menu a[data-lang-code="' + other + '"]');
      const target = root + other + '/faq.html#rounded-mean';
      assert.equal(await partner.evaluate(a => a.href), target);
      await partner.click();
      await page.waitForURL(target);
      await checkLanding(page);
      assert.doesNotMatch(await page.locator('main').innerText(), /59[.][46]/);
    }
  }
  await page.setViewportSize(originalSize);
  await page.goto(root + 'zh/learning_path');
  const [h1, h2, h3, body] = await page.evaluate(() =>
    ['h1', 'h2', 'h3', 'p'].map(tag => parseFloat(getComputedStyle(
      document.querySelector('main ' + tag)).fontSize)));
  assert.ok(h1 > h2 && h2 > h3 && h3 >= body && body >= 16, [h1,h2,h3,body].join(' '));
  assert.equal(await active.evaluate(el => el.href), root + 'zh/learning_path.html');
  await menu.click();
  await english.click();
  await page.waitForURL(root + 'en/learning_path.html');
  assert.equal(await active.evaluate(el => el.href), page.url());
  // Supply the offset saved by mdBook after a sidebar click. A middle chapter
  // has space both above and below it once the other language is removed.
  await page.evaluate(() => sessionStorage.setItem('sidebar-scroll-offset', '198'));
  const section = 'en/society/06-money-credit-and-debt';
  await page.goto(root + section);
  assert.equal(await active.evaluate(el => el.href), root + section + '.html');
  const toggle = page.locator('#mdbook-sidebar-toggle');
  const collapsed = !(await active.isVisible());
  if (collapsed) await toggle.click();
  await active.waitFor({state:'visible'});
  assert.equal(await active.evaluate(el => el.tabIndex), 0);
  const offset = await active.evaluate(el => el.getBoundingClientRect().top -
    el.closest('mdbook-sidebar-scrollbox').getBoundingClientRect().top);
  assert.ok(Math.abs(offset - 198) <= 2, 'sidebar offset after filtering '+offset);
  if (collapsed) await toggle.click();
}

async function checkMindwareRoute(page, baseURL) {
  // One former chapter now spans two paths. Follow the actual links, including
  // those offered only after an attempt, without visiting external sources.
  const knot = 'philosophy/05-knowledge-and-expertise.html';
  const notice = 'craft/04-writing-and-communication.html';
  const review = 'philosophy/09-comprehensive-review.html';
  await page.goto(baseURL + knot);
  for (const slug of [notice, review, knot]) {
    const selector = 'p a[href*="' + path.basename(slug) + '#"]';
    const link = page.locator('main ' + selector);
    assert.equal(await link.count(), 1, slug);
    if (slug !== notice) {
      const answer = page.locator('main details').filter({has: page.locator(selector)});
      assert.equal(await link.isVisible(), false, slug);
      await answer.locator(':scope > summary').click();
    }
    const target = await link.evaluate(node => node.href);
    assert.equal(target.split('#')[0], baseURL + slug);
    await link.click();
    await page.waitForURL(target);
    assert.equal(await page.locator('main h3:target').count(), 1, target);
    if (slug === notice) {
      const item = page.locator('main .chapter-sources li').filter({
        has: page.locator('a[href*="GmcpCgAAQBAJ"]')
      });
      assert.equal(await item.locator('a[href*="an-interview-with-anders-ericsson-robert-pool"]').count(), 1);
      assert.equal(await item.locator('details.source-check:not([open])').count(), 1);
    }
  }
}

async function checkOwnWork(page, baseURL) {
  const first = 'craft/01-choosing-problems.html';
  await page.goto(baseURL + first);
  for (const [file, id] of [['craft/09-deliver-and-review.html', 'own-test'],
    ['learning_path.html', 'your-craft'], [first, 'own-problem']]) {
    const link = page.locator('main p a[href$="#' + id + '"]');
    assert.equal(await link.count(), 1, id);
    await link.click();
    await page.waitForURL(baseURL + file + '#' + id);
    assert.equal(await page.locator('main span:target').isVisible(), true, id);
  }
  const guide = baseURL + 'learning_path.html#';
  await page.goto(guide + 'flock-gap');
  const prompts = 'one-frame tank-shift fold-a-book friday-payment proofreading-draw life-letter late-cover table-sign craft-day picture-desk picture-files car-photo flock-gap nature-five chain-table nature-combine'.split(' ');
  assert.deepEqual(await page.locator('main details.extension[data-question]')
    .evaluateAll(nodes => nodes.map(n => n.id)), prompts);
  for (const id of ['one-frame', 'tank-shift', 'flock-gap', 'chain-table', 'practice-n6', 'picture-files', 'picture-desk']) {
    if (id === 'picture-files') await page.goto(baseURL + first);
    await page.goto(guide + id);
    const task = page.locator('main #' + id);
    await task.locator(':scope > :is(p, ol)').first().waitFor({state:'visible'});
    assert.equal(await task.locator('details.solution[open]').count(), 0);
    if (id === 'picture-files') {
      await checkLanding(page);
      assert.ok(await page.locator('#picture-desk > p').first().isHidden());
      assert.ok(await page.locator('#craft-day > p').first().isHidden());
      assert.equal(await task.locator('figure').count(), 3);
    }
  }
  const signLink = page.locator('main a[href="#table-sign"]');
  for (let attempt = 0; attempt < 2; attempt++) {
    await signLink.click();
    const sign = page.locator('#table-sign');
    await sign.locator(':scope > p').first().waitFor({state:'visible'});
    assert.equal(await sign.locator('details.solution[open]').count(), 0);
    await sign.locator(':scope > summary').click();
  }
  for (const id of ['desk-fifth-check', 'meter-check', 'speed-check', 'field-record']) {
    await page.goto(guide + id);
    const key = page.locator('main #' + id);
    assert.ok(await key.locator(':scope > p').first().isHidden(), id);
    assert.equal(await key.evaluate(e => e.open), false, id);
  }
}

async function checkSpeedCard(page) {
  const photos = page.locator('main details[id^="speed-"]');
  const stages = ['wide', 'near', 'hint', 'check', 'falsify', 'handoff'];
  assert.deepEqual(await photos.evaluateAll(nodes => nodes.map(el => el.id)),
    stages.map(id => 'speed-' + id));
  assert.ok(await page.locator('main #speed-card').isVisible());
  for (const stage of stages) {
    const current = page.locator('main #speed-' + stage);
    const body = current.locator('p').first();
    const toggle = current.locator('summary');
    assert.ok(await body.isHidden(), stage);
    await toggle.press('Enter');
    assert.ok(await body.isVisible(), stage);
    assert.equal(await page.locator('main details[id^="speed-"][open]').count(), 1);
    if (stage === 'check') assert.equal(await current.locator('tbody tr').count(), 2);
    if (stage === 'falsify') assert.match(await current.innerText(), /6[.]625.*11[.]875/s);
    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));
    await toggle.press('Space');
    assert.ok(await body.isHidden(), stage);
  }
}

async function checkProjectSheet(page, lang) {
  const sheet = page.locator('main > .project-paper');
  assert.equal(await page.locator('main a[href="learning_path.html#speed-card"]').count(), 1);
  const print = page.locator('main > .project-print button');
  assert.equal(await sheet.getAttribute('lang'), lang);
  assert.equal(await sheet.locator('li input[type="checkbox"]:disabled').count(), 8);
  assert.equal(await sheet.locator('details, script, a, form').count(), 0);
  assert.equal(await print.innerText(), lang === 'zh' ? '只打印这张项目表' : 'Print just this sheet');
  assert.ok((await print.boundingBox()).height >= 44);
  assert.ok(await sheet.evaluate(el => el.scrollWidth <= el.clientWidth + 1));

  // Avoid the native dialog. Check the elements that would be printed with and
  // without an afterprint event, then make sure ordinary print is still whole.
  await page.emulateMedia({media: 'print'});
  try {
    assert.ok(await print.isHidden());
    const states = await print.evaluate(button => {
      const output = () => Array.from(document.querySelectorAll('main > *'))
        .filter(el => el.getClientRects().length).map(el => el.className);
      const before = output();
      const original = window.print;
      const calls = [];
      try {
        for (const completed of [true, false]) {
          window.print = () => {
            calls.push(output());
            if (completed) window.dispatchEvent(new Event('afterprint'));
          };
          button.click();
          calls.push(output());
        }
      } finally {
        window.print = original;
      }
      return {before, calls};
    });
    assert.ok(states.before.length > 8 && states.before.includes('project-paper'));
    assert.deepEqual(states.calls, [['project-paper'], states.before, ['project-paper'], states.before]);
  } finally {
    await page.emulateMedia({media: 'screen'});
  }
  assert.ok(await print.isVisible());
}

// A sentence can be cited without being a separate step in the exercise.
// Check each language against its own page and block, including skipped text.
async function checkParallelPassages(desk) {
  const ids = await desk.evaluate(() => {
    const [, pages, , , , facts] = JSON.parse(document.querySelector('#data').textContent);
    const seen = [];
    function select(id, value) {
      const selector = document.getElementById(id);
      selector.value = value;
      selector.dispatchEvent(new Event('change'));
    }
    for (const primary of ['zh', 'en']) {
      select('lang', primary);
      for (const option of document.getElementById('book').options) {
        const code = option.value;
        select('book', code);
        select('focus', 'all');
        for (const note of document.querySelectorAll('#records details')) {
          const id = note.previousElementSibling.querySelector('a').id.slice(4);
          const fact = facts[id];
          const toggle = note.querySelector('input[type=checkbox]');
          toggle.click();
          for (const side of ['zh', 'en']) {
            const pre = note.querySelector('pre[lang=' + side + ']');
            if (pre.textContent !== fact.excerpt[side] ||
                note.querySelector('p[lang=' + side + ']').textContent !== fact.reader[side][1]) {
              throw Error(id + ' excerpt or answer ' + side);
            }
            note.querySelector('button[aria-controls="' + pre.id + '"]')?.click();
            const full = pages[side + '/' + code].blocks[fact.position[side]];
            if (pre.textContent.trim() !== full.trim()) throw Error(id + ' wrong paragraph ' + side);
          }
          toggle.click();
          const remaining = note.querySelectorAll('pre');
          if (remaining.length !== 1 || remaining[0].lang !== primary) throw Error(id + ' language reset');
          seen.push(primary + '/' + id);
        }
      }
    }
    return seen.sort();
  });
  assert.deepEqual(ids, evidence.flatMap(row => ['zh/' + row.id, 'en/' + row.id]).sort());
}

async function check(browser, origin, width) {
  const page = await browser.newPage({viewport:{width, height:880}, locale:'zh-CN'});
  const errors = [];
  page.on('pageerror', error => errors.push(error.message));
  page.setDefaultTimeout(5000);
  await page.route('**/*', route => route.request().url().startsWith(origin)
    ? route.continue() : route.abort());
  const root = origin + 'hello-world/';
  await checkMovedTopics(browser, root, width === 390 ? 320 : width);
  if (width === 390) await checkRecovery(browser, root, 320);
  await checkRecovery(browser, root, width);
  await checkLanguageNavigation(page, root);
  await checkReaderSearch(page, root);
  await checkEntry(page, root);
  const desk = await browser.newPage({viewport:{width, height:880}});
  const {pathToFileURL} = require('node:url');
  const protectedBlocks = require('../review/reused.json').reduce((n, r) =>
    n + r.zh.blocks.length + r.en.blocks.length, 0);
  assert.ok(protectedBlocks >= 500);
  await desk.goto(pathToFileURL(path.resolve(base, '../build/passages.html')).href);
  const coverage = await desk.locator('#coverage').textContent();
  assert.match(coverage, /6,329.*原样保留的正文.*有改写说明.*排版标记/);
  await desk.locator('#counts summary').press('Enter');
  const wording = await desk.locator('#wording').innerText();
  const tally = line => line.match(/[\d,]+/g).map(x => Number(x.replaceAll(',', '')));
  const [sameBlock, different, ...groups] = tally(wording);
  assert.equal(sameBlock + different, 6329);
  assert.equal(groups.reduce((a,b) => a+b), different);
  const [zhMissing, enMissing, mapped] = tally(await desk.locator('#unmatched').innerText());
  assert.equal(zhMissing + enMissing, mapped);
  const [linked, copied, revised, noLongMatch, part] = tally(await desk.locator('#prompt-counts').innerText());
  assert.equal(linked, 232);
  assert.equal(2 * linked, copied + revised);
  assert.ok(noLongMatch + part <= revised);
  await desk.locator('#mode').selectOption('unresolved');
  assert.ok((await desk.locator('#status').innerText()).startsWith('1 / '+mapped+'　'));
  await desk.locator('#query').fill('C03.code');
  for (const [lang, line] of [['zh',93],['en',91]]) {
    await desk.locator('#page').selectOption(lang + '/philosophy/04-mindware.md');
    assert.match(await desk.locator('#from').textContent(), new RegExp(':L'+line+' '));
    assert.match(await desk.locator('#to').textContent(), /改写后.*C03\.code/);
    assert.match(await desk.locator('#current').textContent(), /repeat-rows.*另读 C06\.repeat.*def repeat_rows.*def first_alerts/s);
    assert.ok(await desk.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
  }
  await desk.locator('#counts summary').click();
  await desk.locator('#page').selectOption('');
  await desk.locator('#query').fill('');
  await desk.locator('#mode').selectOption('direct');
  await desk.locator('#query').fill('zh/math/10-quadratic-families.md:L121');
  assert.match(await desk.locator('#current').textContent(), /对应原段 .*\\Delta=b\^2-4ac/s);
  await desk.locator('#mode').selectOption('rewritten');
  await desk.locator('#query').fill('zh/math/06-pythagorean-theorem.md:L97');
  assert.match(await desk.locator('#current').textContent(), /猜想.*a\^2\+b\^2=c\^2/s);
  await desk.locator('#mode').selectOption('markup');
  await desk.locator('#query').fill('zh/common-sense/05-authenticity.md:L165');
  assert.match(await desk.locator('#current').textContent(), /L168 → /);
  await desk.locator('#query').fill('');
  await desk.locator('#mode').selectOption('without');
  assert.ok(await desk.locator('#next').isDisabled());
  assert.match(await desk.locator('#status').textContent(), /没有符合/);
  await desk.locator('#mode').selectOption('kept');
  assert.ok((await desk.locator('#status').textContent()).startsWith('1 / '+protectedBlocks+'　'));
  await desk.locator('#query').fill('小宁八点整到');
  assert.match(await desk.locator('#current').textContent(), /八点整算不算迟到/);
  await desk.locator('#query').fill('no-match-123456');
  assert.equal(await desk.locator('#next').isDisabled(),true);
  await desk.locator('#query').fill('');
  await desk.locator('#next').click();
  assert.ok((await desk.locator('#status').textContent()).startsWith('2 / '+protectedBlocks+'　'));
  assert.ok(await desk.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
  await desk.locator('#mode').selectOption('rewritten');
  const changes = fs.readFileSync(path.resolve(__dirname, '../review/rewritten.tsv'), 'utf8').trim().split('\n').slice(1);
  const revisionRounds = changes.map(r => r.split('\t')[3]);
  for (const [round, size] of Object.entries({
    previous: 10, discovery: 47, fusion: 173, practice: 258, examples: 138
  })) {
    assert.equal(revisionRounds.filter(r => r === round).length, size, round);
  }
  assert.equal(revisionRounds.filter(r => r !== 'review').length, 626);
  assert.ok((await desk.locator('#status').textContent()).startsWith('1 / '+changes.length+'　'));
  await desk.locator('#query').fill('zh/nature/06-domino-effect-physics.md:L116');
  assert.match(await desk.locator('#current').textContent(), /平均传播速度.*记录表/s);
  await desk.locator('#query').fill('zh/math/02-statistics-judgment.md:L67');
  assert.match(await desk.locator('#current').textContent(), /47,667.*47,520.*44/s);
  await desk.locator('#query').fill('zh/math/07-circles.md:L258');
  assert.match(await desk.locator('#current').textContent(), /半弦的平方是 5²−4²＝9.*半弦长 3.*6 分米/s);
  await desk.locator('#query').fill('zh/math/04-logarithms.md:L110');
  assert.match(await desk.locator('#old').textContent(), /会不会碰巧相等/);
  assert.match(await desk.locator('#decision').textContent(), /改写缘由.*4×4/);
  assert.match(await desk.locator('#to').textContent(), /改写后 · M04.rules/);
  assert.match(await desk.locator('#current').textContent(), /4 相乘得到 16.*3 × 2 得 6/s);
  await desk.locator('#query').fill('en/math/11-functions-modeling.md:L127');
  assert.match(await desk.locator('#current').textContent(), /half a meter/);
  assert.ok(await desk.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
  await desk.locator('#query').fill('');
  await desk.locator('#mode').selectOption('pairs');
  assert.match(await desk.locator('#status').textContent(), /^1 \/ 232　/);
  await desk.locator('#query').fill('zh/common-sense/02-second-brain.md:L51');
  assert.match(await desk.locator('#old').textContent(), /停下来想一想.*上周.*你刚才发现了什么/s);
  assert.match(await desk.locator('#current').textContent(), /原问题 → learning_path.c2.*先别翻笔记.*原发现 → C04.archive.*周三读书会/s);
  await desk.locator('#query').fill('en/philosophy/07-scientific-method-evidence.md:L81');
  assert.match(await desk.locator('#current').textContent(), /P02.lamp.*flashlight.*P02.lamp.*predictions/s);
  assert.doesNotMatch(await desk.locator('#current').textContent(), /原问题 → P02.print/);
  assert.ok(await desk.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
  await desk.locator('#query').fill('');
  await desk.locator('#mode').selectOption('located');
  for (const lang of ['zh', 'en']) {
    await desk.locator('#query').fill(lang + '/math/13-calculus-accumulation.md:L94');
    assert.match(await desk.locator('#to').textContent(), /M13\.squeeze/);
    assert.match(await desk.locator('#current').textContent(), /48.*另读 M13\.tagged.*〔45〕.*〔46〕.*\\sum/s);
  }
  await desk.locator('#query').fill('');
  await desk.locator('#page').selectOption('zh/common-sense/02-second-brain.md');
  await desk.locator('#query').fill('OC02.history');
  assert.match(await desk.locator('#decision').textContent(), /卢曼|C04.cards/);
  const card = desk.locator('#references details').filter({hasText:'C04.archive'});
  await card.locator('summary').click();
  assert.match(await card.innerText(), /卢曼给笔记卡编号/);
  assert.ok(await desk.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
  await desk.locator('#page').selectOption('zh/common-sense/01-balanced-life.md');
  await desk.locator('#query').fill('OC01.frame');
  const refs = desk.locator('#references');
  assert.deepEqual(await refs.locator('summary').allTextContents(),
    ['候选稿 · L07.score', '候选稿 · C03.draft', '候选稿 · L07.proof', '候选稿 · L07.start']);
  assert.match(await refs.locator('pre').first().textContent(), /25 − 2 = 23/);
  assert.match(await refs.locator('pre').nth(1).textContent(), /20 − 11 = 9/);
  assert.match(await refs.locator('pre').nth(2).textContent(), /10 − 6 = 4.*4 − 1 = 3/s);
  assert.match(await refs.locator('pre').nth(3).textContent(), /加入乐队.*会让你放弃/s);
  await desk.locator('#page').selectOption('en/mental_models.md');
  await desk.locator('#query').fill('mental_models.box');
  assert.match(await desk.locator('#decision').textContent(), /Omental_models\.reverse/);
  assert.match(await refs.locator('pre').first().textContent(), /〔\d+〕 .*front projection drops depth/);
  await desk.locator('#page').selectOption('');
  await desk.locator('#query').fill('');
  await desk.locator('#mode').selectOption('pending');
  assert.equal(await desk.locator('#notes').isVisible(), false);
  await desk.locator('#mode').selectOption('all');
  await desk.locator('#query').fill('no-match-123456');
  assert.equal(await desk.locator('#notes').isVisible(), false);
  await desk.locator('a[href="comparison.html"]').click();
  await desk.waitForURL('**/comparison.html');
  assert.equal(await desk.locator('#book option').count(), 74);
  await desk.locator('#book').selectOption('P01');
  await desk.locator('#focus').selectOption('question-2');
  assert.match(await desk.locator('#reason').innerText(), /怎样学英语.*能否并行/);
  assert.equal(await desk.locator('#current .inspected').count(), 2);
  assert.match(await desk.locator('#earlier .inspected').first().innerText(), /怎么学好英语/);
  await desk.locator('#book').selectOption('L07');
  await desk.locator('#focus').selectOption('question-1');
  assert.match(await desk.locator('#earlier .inspected').first().innerText(), /借用费/);
  assert.match(await desk.locator('#current .inspected').last().innerText(), /80 − 70 = 10/);
  await desk.locator('#lang').selectOption('en');
  assert.equal(await desk.locator('#focus').inputValue(), 'question-1');
  assert.match(await desk.locator('#current .inspected').first().innerText(), /30.*80/);
  assert.equal(await desk.locator('#earlier .inspected').count(), 2);
  await desk.locator('#lang').selectOption('zh');
  await desk.locator('#book').selectOption('M12');
  assert.match(await desk.locator('#original').innerText(), /OM12\.expand.*3h/s);
  assert.match(await desk.locator('#current').innerText(), /3h.*54.*41/s);
  assert.match(await desk.locator('#earlier').innerText(), /〔85〕.*〔92〕/s);
  await desk.locator('#focus').selectOption('practice');
  await desk.locator('#lang').selectOption('en');
  assert.equal(await desk.locator('#book').inputValue(), 'M12');
  assert.equal(await desk.locator('#focus').inputValue(), 'practice');
  assert.match(await desk.locator('#earlier').innerText(), /〔91〕.*〔98〕/s);
  assert.match(await desk.locator('#earlier').innerText(), /23[.]23/);
  await desk.locator('#focus').selectOption('M12.bound');
  assert.match(await desk.locator('#earlier').innerText(), /〔28〕/);
  assert.doesNotMatch(await desk.locator('#earlier').innerText(), /〔98〕/);
  await desk.locator('#finder>summary').click();
  await desk.locator('#prior-book').selectOption('C04');
  await desk.locator('#prior-filter').selectOption('edited');
  await desk.locator('#prior-term').fill('#16');
  assert.match(await desk.locator('#matches small').first().innerText(), /C02\.purpose.*侧门/);
  assert.match(await desk.locator('#matches small').last().innerText(), /另读 C04\.desk.*现场/);
  await desk.locator('#matches button').filter({hasText:'C04.desk'}).click();
  assert.equal(await desk.locator('#current .inspected').count(), 6);
  assert.match(await desk.locator('#current .inspected').first().innerText(), /〔9〕/);
  await desk.locator('#matches button').filter({hasText:'C02.purpose'}).click();
  assert.equal(await desk.locator('#book').inputValue(), 'C02');
  assert.match(await desk.locator('#earlier .inspected').innerText(), /C04〔16〕.*Human-centred design/);
  assert.equal(await desk.locator('#current .inspected').count(), 2);
  assert.match(await desk.locator('#current .inspected').last().innerText(), /Human.centred design/i);
  await desk.locator('#prior-filter').selectOption('exact');
  assert.equal(await desk.locator('#matches button').count(), 0);
  await desk.locator('#prior-book').selectOption('learning_path');
  await desk.locator('#prior-filter').selectOption('edited');
  await desk.locator('#prior-term').fill('#33');
  assert.match(await desk.locator('#prior-count').innerText(), /可查改动.*找到 1 块/);
  assert.match(await desk.locator('#matches small').first().innerText(), /learning_path\.calculus.*反例/);
  await desk.locator('#prior-book').selectOption('C04');
  await desk.locator('#prior-filter').selectOption('');
  await desk.locator('#lang').selectOption('zh');
  assert.match(await desk.locator('#earlier').innerText(), /C04〔15〕.*使用者为中心/);
  await desk.locator('#finder>summary').click();
  await desk.locator('#book').selectOption('independent_capability');
  await desk.locator('#focus').selectOption('independent_capability.paper');
  assert.match(await desk.locator('#prev-label').innerText(), /未登记/);
  assert.equal(await desk.locator('#earlier pre').count(),0);
  await desk.locator('#lang').selectOption('en');
  await desk.locator('#book').selectOption('C01');
  assert.match(await desk.locator('#original').innerText(), /未登记/);
  await desk.locator('#term').fill('71');
  assert.ok(await desk.locator('#current mark').count());
  await desk.locator('#term').fill('no-match-123456');
  assert.equal(await desk.locator('article pre').count(), 0);
  await desk.locator('#book').selectOption('world_logic');
  await desk.locator('#focus').selectOption('world_logic.make');
  assert.match(await desk.locator('#original').innerText(), /Oworld_logic\.test/);
  assert.ok(await desk.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
  await desk.locator('#library>summary').click();
  assert.equal(await desk.locator('#citation option').count(),184);
  await desk.locator('#citation').selectOption('N06-2');
  const trial = desk.locator('#source-detail button').filter({hasText:'Nfr.tiles'});
  await trial.click();
  assert.equal(await desk.locator('#book').inputValue(), 'Nfr');
  assert.equal(await desk.locator('#focus').inputValue(), 'Nfr.tiles');
  assert.match(await desk.locator('#current').innerText(), /66.4.*93 cm\/s/s);
  assert.equal(await desk.locator('#records a:focus').getAttribute('href'), 'https://doi.org/10.1063/5.0017928');
  const detail = desk.locator('#records #ref-Nfr\\.tiles').locator('xpath=../following-sibling::details[1]');
  const checked = evidence.find(row => row.id === 'Nfr.tiles');
  await detail.locator('summary').press('Enter');
  assert.equal(await detail.locator('summary').textContent(), checked.reader.en[0]);
  for (const s of [checked.anchors[1], checked.limits[1]]) {
    assert.ok((await detail.locator('pre').textContent()).includes(s));
  }
  assert.equal(await detail.locator('p').textContent(), checked.reader.en[1]);
  const steps = detail.locator('ol li');
  assert.equal(await steps.count(), checked.trace.length);
  assert.match(await steps.first().textContent(), /文献记录.*5\.58.*0\.85/s);
  assert.match(await steps.nth(1).textContent(), /文献记录.*66\.4.*77/s);
  assert.match(await steps.filter({hasText:'适用范围'}).textContent(), /published fit/);
  const parallel = detail.getByRole('checkbox', {name:'逐步对照中文'});
  await parallel.check();
  const paired = detail.locator('pre[lang=zh]');
  for (const cue of [checked.anchors[0], checked.limits[0]]) {
    assert.ok((await paired.textContent()).includes(cue));
  }
  assert.equal(await detail.locator('p[lang=zh]').textContent(), checked.reader.zh[1]);
  assert.equal(await detail.locator('b > span[lang=zh]').textContent(), checked.reader.zh[0]);
  const prediction = steps.nth(2);
  assert.match(await prediction.locator('small').textContent(), /书中另设/);
  assert.match(await prediction.locator('[lang="zh"]').textContent(), /3 厘米/);
  assert.match(await prediction.locator('[lang="en"]').textContent(), /3 cm/);
  await parallel.uncheck();
  assert.equal(await paired.count(), 0);
  assert.equal(await detail.locator('p').textContent(), checked.reader.en[1]);
  assert.equal(await prediction.locator('[lang="zh"]').count(), 0);
  assert.match(await desk.locator('#original').innerText(), /ON06.history.*书目背景/s);
  await desk.locator('#lang').selectOption('zh');
  assert.equal(await desk.locator('#citation').inputValue(), 'N06-2');
  assert.equal(await detail.locator('summary').textContent(), checked.reader.zh[0]);
  assert.match(await steps.first().textContent(), /文献记录.*5\.58.*0\.85/s);
  assert.match(await steps.nth(1).textContent(), /文献记录.*66\.4.*77/s);
  assert.match(await steps.filter({hasText:'适用范围'}).textContent(), /已经看过第三行/);
  assert.match(await desk.locator('#current').innerText(), /66.4.*少了 5.4/s);
  await desk.locator('#citation').selectOption('P07-4');
  await desk.locator('#source-detail button').first().click();
  assert.equal(await desk.locator('#book').inputValue(), 'P02');
  assert.match(await desk.locator('#original').innerText(), /OP07.deduce/);
  await desk.setViewportSize({width:390,height:844});
  await desk.locator('#book').selectOption('S08');
  await desk.locator('#focus').selectOption('all');
  const loan = desk.locator('[id="ref-S08.compound"]').locator('xpath=../following-sibling::details[1]');
  if (!(await desk.locator('#references').evaluate(el => el.open))) {
    await desk.locator('#references > summary').click();
  }
  await loan.locator('summary').click();
  await loan.getByRole('checkbox', {name:'逐步对照英文'}).check();
  const lines = loan.locator('ol li');
  assert.match(await lines.nth(2).innerText(), /S08\.formula.*仍按单利.*Recheck simple interest/s);
  assert.match(await lines.nth(3).innerText(), /S08\.compound.*52\.50.*52\.50/s);
  assert.ok(await lines.nth(2).evaluate(el => el.scrollWidth <= el.clientWidth));
  await desk.locator('#book').selectOption('Mfr');
  await desk.locator('#focus').selectOption('all');
  const geometry = desk.locator('[id="excerpt-Mfr.second"]').locator('xpath=ancestor::details[1]');
  await geometry.locator('summary').click();
  const figures = geometry.locator('.pinpoint a');
  assert.deepEqual(await figures.allTextContents(), ['表 4','第 7 节','第 14 页图 8']);
  await geometry.getByRole('checkbox', {name:'逐步对照英文'}).check();
  assert.deepEqual(await figures.allTextContents(),
    ['表 4','Table 4','第 7 节','Section 7','第 14 页图 8','Figure 8 on page 14']);
  assert.equal(await figures.last().getAttribute('href'), 'https://arxiv.org/pdf/2502.03544v3#page=14');
  assert.ok(await geometry.evaluate(el => el.scrollWidth <= el.clientWidth));
  await desk.locator('#book').selectOption('Sfr');
  await desk.locator('#focus').selectOption('all');
  const corrections = desk.locator('[id="excerpt-Sfr.notices"]').locator('xpath=ancestor::details[1]');
  await corrections.locator('summary').click();
  assert.deepEqual(await corrections.locator('.pinpoint a').evaluateAll(nodes => nodes.map(a => a.href)),
    ['https://doi.org/10.1126/science.adu8261', 'https://doi.org/10.1126/science.aeh2575']);
  await desk.locator('#book').selectOption('M01');
  await desk.locator('#focus').selectOption('all');
  for (const [lang,person,other] of [['zh','惠更斯','贝叶斯'],['en','Huygens','Bayes']]) {
    await desk.locator('#lang').selectOption(lang);
    const line = desk.locator('#excerpt-M01\\.huygens');
    const question = line.locator('xpath=ancestor::details[1]');
    await question.locator('summary').click();
    assert.equal(await line.locator('mark.anchor').textContent(),person);
    assert.equal(await line.locator('mark.limit').textContent(),'1657');
    const before = await line.textContent();
    assert.ok(!before.includes(other));
    const toggle = question.locator('button[aria-controls="excerpt-M01.huygens"]');
    await toggle.click();
    assert.equal(await toggle.getAttribute('aria-expanded'),'true');
    assert.ok((await line.textContent()).includes(other));
    const pair = question.getByRole('checkbox');
    await pair.check();
    const counterpart = question.locator('[id="paired-excerpt-M01.huygens"]');
    assert.equal(await counterpart.locator('mark.anchor').textContent(), lang === 'zh' ? 'Huygens' : '惠更斯');
    assert.equal(await counterpart.locator('mark.limit').textContent(), '1657');
    const opposite = lang === 'zh' ? 'Bayes' : '贝叶斯';
    assert.ok(!(await counterpart.textContent()).includes(opposite));
    await question.locator('button[aria-controls="paired-excerpt-M01.huygens"]').click();
    assert.ok((await counterpart.textContent()).includes(opposite));
    await pair.uncheck();
    assert.equal(await counterpart.count(), 0);
    assert.ok((await line.textContent()).includes(other));
    assert.equal(await line.locator('mark.anchor').textContent(),person);
    assert.equal(await line.locator('mark.limit').textContent(),'1657');
    await toggle.click();
    assert.equal(await toggle.getAttribute('aria-expanded'),'false');
    assert.equal(await line.textContent(),before);
  }
  assert.ok(await desk.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
  if (width === 1536) await checkParallelPassages(desk);
  await desk.close();
  await page.goto(root + 'en/math/13-calculus-accumulation.html#a-curved-shapes-area-must-be-approached-with-narrow-strips');
  assert.equal(await page.locator('main a:target').count(), 1);
  await page.goto(root + 'zh/common-sense/01-balanced-life.html#'+encodeURIComponent('开篇'));
  await page.waitForURL('**/zh/life/07-life-strategy-under-uncertainty.html#*');
  assert.match(await page.locator('h3:target').textContent(), /把休息也算进同一段时间/);
  for (const [lang, fragment] of [['zh','有权拍板和能说服人有什么区别'],
                                  ['en','delegation-letting-others-do-things']]) {
    const ledger = root + lang + '/society/04-double-entry-bookkeeping.html#';
    await page.goto(ledger + encodeURIComponent(lang === 'zh' ? '常见误区' : 'common-misconceptions'));
    await page.waitForURL('**/society/06-money-credit-and-debt.html#*');
    const entry = page.locator('main h3:target');
    assert.match(await entry.innerText(), /借贷两边相等|Can a balanced entry be wrong/);
    assert.match(await entry.locator('xpath=following-sibling::p[2]').innerText(),
      /假如整笔进货都没记|Suppose the entire purchase went unrecorded/);
    const dates = page.locator('main table').filter({hasText: '3100'});
    assert.equal(await dates.locator('tbody tr').count(), 5);
    assert.equal(await dates.isVisible(), false);
    await page.locator('main details > summary').filter({
      hasText: /把两种经过和实物记录对照|Check the two stories against the records/
    }).click();
    assert.ok(await dates.isVisible());
    assert.match(await dates.innerText(), /缺少动词|Without verbs/);
    const old = root + lang + '/life/05-leadership.html';
    const current = root + lang + '/life/05-relationships-and-communication.html';
    await page.goto(old);
    await page.waitForURL(current + '#*');
    assert.match(await page.locator('h3:target').textContent(), /领导力如何让同伴独立开工|Can the team act without the leader/);
    await page.goto(old + '#' + encodeURIComponent(fragment));
    await page.waitForURL(current + '#*');
    assert.match(await page.locator('h3:target').textContent(), /领导力如何让同伴独立开工|Can the team act without the leader/);
  }
  await page.goto(root + 'zh/common-sense/04-collaboration.html');
  await page.waitForURL('**/zh/craft/07-collaboration-and-coordination.html');
  const languageButton = page.locator('#language-menu-button');
  await languageButton.press('Enter');
  await page.keyboard.press('Tab');
  assert.equal(await page.locator('#language-menu a:focus').count(), 1);
  await page.keyboard.press('Escape');
  assert.equal(await languageButton.getAttribute('aria-expanded'), 'false');
  assert.equal(await page.locator('#language-menu-button:focus').count(), 1);
  await page.keyboard.press('Enter');
  await page.locator('#language-menu a[data-lang-code="en"]').press('Enter');
  await page.waitForURL('**/en/craft/07-collaboration-and-coordination.html');
  await page.goto(root + 'zh/nature/06-domino-effect-physics.html#' +
    encodeURIComponent('重心越过支点后重力怎样推动骨牌'));
  await page.waitForURL('**/zh/nature/06-networks-and-contagion.html#*');
  assert.equal(await page.locator('h3:target').count(), 1);
  for (const lang of ['zh', 'en']) {
    await checkMindwareRoute(page, root + lang + '/');
    await checkPathShortcuts(page, root + lang + '/learning_path.html');
    await checkOwnWork(page, root + lang + '/');
    for (const [name, counts] of [['nature/frontier', Array(12).fill(0)], ['philosophy/frontier', Array(10).fill(0)],
                                 ['math/frontier', Array(14).fill(0)], ['society/frontier', Array(9).fill(0)],
                                 ['life/frontier', Array(6).fill(0)], ['craft/frontier', Array(9).fill(0)],
                                 ['introduction', Array(13).fill(0)], ['learning_path', [14, 0, 9, 0, 9, 0, 9, 0, 9, 0, 0, 0, 9, 0, ...Array(7).fill(0)]], ['world_logic', [5, 0, 0, 0]],
                                 ['mental_models', Array(59).fill(0)], ['values', Array(8).fill(0)], ['about-hello', [4, 0, 0, 0]], ['faq',Array(21).fill(0)], ['glossary', Array(12).fill(0)],
                                 ['independent_capability', [0, 7, ...Array(14).fill(0)]]]) {
      const response = await page.goto(root + lang + '/' + name + '.html');
      assert.ok(response.ok(), response.url());
      const broken = await page.locator('main a[href^="#"]:not(.header)').evaluateAll(nodes =>
        nodes.filter(a => !document.getElementById(decodeURIComponent(a.hash.slice(1)))).map(a => a.hash));
      assert.deepEqual(broken, [], name);
      if (name === 'mental_models') {
        const ids = await page.locator('main h3').evaluateAll(nodes => nodes.map(el => el.id));
        assert.equal(new Set(ids).size, 49);
        assert.equal(await page.locator('main h3 code').count(), 0);
        for (const id of ids) {
          assert.ok(await page.locator('main a:not(.header)').evaluateAll(
            (nodes, id) => nodes.some(a => decodeURIComponent(a.hash) === '#' + id), id), id);
        }
        if (width >= 1440) {
          assert.equal(await page.locator('.pagetoc-title').innerText(), lang === 'zh' ? '本页目录' : 'On this page');
          const end = ids.at(-5);
          await page.locator('main a[href="#' + end + '"]:not(.header)').first().click();
          await page.waitForFunction(id => {
            const index = document.querySelector('.sidetoc');
            const link = index.querySelector('[aria-current="location"]');
            if (!link || link.getAttribute('href') !== '#' + id) return false;
            const offset = link.offsetTop - index.scrollTop;
            return offset >= -1 && offset + link.offsetHeight <= index.clientHeight + 1;
          }, end, {timeout: 5000});
        }
      }
      const sets = page.locator('main details.practice');
      const mapCount = name === 'learning_path' ? 6 : 0;
      if (mapCount) {
        await checkStudyMaps(page, lang);
        for (const path of ['math', 'philosophy', 'society', 'life', 'craft', 'nature']) {
          for (const end of ['route', 'trial']) {
            const id = path + '-' + end;
            await page.locator('main a[href="#' + id + '"]:not(.header)').click();
            await page.locator('main h3:target#' + id).waitFor();
            await checkLanding(page);
          }
          const trial = page.locator('main h3:target + p');
          assert.ok(await trial.isVisible());
          const solution = page.locator('main h3:target + p + details');
          assert.equal(await solution.evaluate(d => d.open), false, path);
          assert.equal(await solution.locator('p').first().isVisible(), false, path);
        }
      }
      if (name === 'learning_path') {
        const curves = page.locator('#curve-check');
        assert.equal(await curves.evaluate(d => d.open), false);
        assert.match(await page.locator('p:has(> #three-curves)').innerText(), /16.*24/);
        assert.ok(await curves.locator('p').first().isHidden());
        await curves.locator('summary').press('Enter');
        assert.match(await curves.innerText(), /34[.]5.*37[.]5.*20 − 4 = 16.*20 [+] 4 = 24/s);
        await curves.locator('summary').press('Enter');
      }
      const practiceCount = name === 'learning_path' ? 40 : 0;
      assert.equal(await sets.count(), practiceCount, name);
      const extra = page.locator('main details.extension');
      const extensions = ['one-frame', 'tank-shift', 'meter-check', 'photo-model', 'fold-a-book', 'friday-payment', 'proofreading-draw', 'late-cover', 'life-letter', 'craft-day', 'craft-retry', 'picture-desk', 'picture-files', 'craft-desk-plan', 'desk-swap-check', 'desk-questions-check', 'desk-fifth-check', 'table-sign', 'car-photo', 'flock-gap', 'nature-five', 'chain-table', 'nature-combine', 'field-record'];
      const extensionCount = name === 'learning_path' ? extensions.length + 6 : name === 'faq' ? 3 : 0;
      if (['introduction', 'learning_path'].includes(name)) {
        assert.ok(await page.locator('main a[href="faq.html#photo-shift"]').isVisible(), name);
      }
      const otherSolutions = name === 'learning_path' ? 46 : name === 'faq' ? 3 : 0;
      assert.equal(await extra.count(), extensionCount, name);
      const sources = await checkSourceQuestions(page, lang, name);
      assert.equal(await page.locator('main details').count(),
        counts.length + 2 * practiceCount + extensionCount + otherSolutions + mapCount + sources, name);
      const keys = page.locator('main details:not(.practice,.solution,.extension,.map-reading,.source-check,.reader-sources)');
      assert.equal(await keys.count(), counts.length, name);
      for (const [i, count] of counts.entries()) {
        const key = keys.nth(i);
        assert.equal(await key.evaluate(el => el.open), false, name);
        if (name === 'independent_capability' && i === 0) {
          assert.doesNotMatch(await page.locator('main').innerText(), /\b350\b|\b131\b|8h/);
          assert.ok(await page.locator('main a[href="faq.html#rounded-mean"]').isVisible());
        }
        if (name === 'faq' && i === 0) {
          const visible = await page.locator('main #rounded-mean').evaluate(heading => {
            const lines = [];
            for (let p = heading.nextElementSibling; p && !p.matches('h2'); p = p.nextElementSibling) {
              lines.push(p.innerText);
            }
            return lines.join('\n');
          });
          assert.match(visible, /至少有一人及格|At least one student passed/);
          assert.doesNotMatch(visible, /59[.][456]|四舍五入|rounds the mean/);
        }
        if (name === 'world_logic' && i === 0) {
          assert.doesNotMatch(await page.locator('main').innerText(), /12 \+ 6 − 10/);
          assert.equal(await page.locator('a[href="learning_path.html#lunch-shift"]').isVisible(), true);
        }
        if (name === 'faq') {
          const round = {8:'direct', 9:'layout', 12:'remake'}[i];
          if (i === 2) {
            assert.ok(await page.locator('main #same-three-readings').count() === 1);
            assert.doesNotMatch(await page.locator('main').innerText(), /0[.]099 ÷ 0[.]01/);
          }
          if (i === 3) assert.doesNotMatch(await page.locator('main').innerText(), /0[.]000375/);
          if (i === 4) assert.doesNotMatch(await page.locator('main').innerText(), /5[.]071|25[.]72/);
          if (round) {
            const task = page.locator('#photo-' + round);
            const question = task.locator(':scope > p').first();
            assert.equal(await question.isVisible(), false);
            await task.locator(':scope > summary').click();
            assert.ok(await question.isVisible());
            assert.equal(await key.locator('p').first().isVisible(), false);
          }
        }
        if (name === 'math/frontier' && i === 3) {
          const art = page.locator('main .checkbox-label > img[src$="/triangle-cut.svg"]');
          await art.scrollIntoViewIfNeeded();
          assert.ok(await art.isVisible());
          assert.equal(await art.evaluate(el => el.naturalWidth), 554);
          assert.ok(await page.locator('#one-cut').isVisible());
          assert.doesNotMatch(await page.locator('main').innerText(), /180° − 40° = 140°|40° \+ 40° = 80°/);
        }
        if (name === 'math/frontier' && i === 4) {
          assert.doesNotMatch(await page.locator('main').innerText(), /180° − 60° − 30° = 90°/);
        }
        if (name === 'math/frontier' && i === 5) {
          assert.doesNotMatch(await page.locator('main').innerText(), /60° − 35° = 25°/);
        }
        if (name === 'math/frontier' && i === 6) {
          const before = await page.locator('main').innerText();
          assert.match(before, /0[.]054.*0[.]284.*0[.]321/s);
          assert.doesNotMatch(before, /0[.]054 ÷ 0[.]321|0[.]054 × 100|17%|49[.]8/);
        }
        if (name === 'math/frontier' && i === 8) {
          const prior = await page.locator('main').innerText();
          assert.match(prior, /240.*185/s);
          assert.doesNotMatch(prior, /192|220/);
        }
        if (name === 'math/frontier' && i === 9) {
          assert.doesNotMatch(await page.locator('main').innerText(), /220/);
        }
        if (name === 'nature/frontier' && i === 0) {
          const prompt = await page.locator('main').innerText();
          assert.match(prompt, /三轮后，哪一堆最大|Which pile is largest after three rounds/);
          assert.doesNotMatch(prompt, /3[.]375|3 × 2 − 2 = 4/);
        }
        if (name === 'nature/frontier' && i === 4) {
          const before = await page.locator('main').innerText();
          assert.ok(await page.locator('#stripe-check').isVisible());
          assert.match(before, /2017\s+758\s+48\s+98\s+2018\s+144\s+9\s+3\s+2019\s+450\s+42\s+47/);
          assert.doesNotMatch(before, /6[.]54%|94[.]12%|0[.]06535947712/);
        }
        if (name === 'nature/frontier' && i === 5) {
          assert.doesNotMatch(await page.locator('main').innerText(), /94[.]12%|144 ÷ 153/);
        }
        if (name === 'nature/frontier' && i === 8) {
          const before = await page.locator('main').innerText();
          assert.equal(await page.locator('#choose-gap').count(), 1);
          assert.match(before, /1[.]5.*2[.]5/s);
          assert.doesNotMatch(before, /13[.]2 (厘米|cm)/);
        }
        if (name === 'philosophy/frontier' && i === 9) {
          const before = await page.locator('main').innerText();
          assert.equal(await page.locator('#first-news').count(), 1);
          assert.match(before, /8( 日|th).*10( 日|th).*12( 日|th)/s);
          assert.doesNotMatch(before, /本来就准备投稿|already have planned/);
        }
        if (name === 'nature/frontier' && i === 3) {
          assert.doesNotMatch(await page.locator('main').innerText(), /3[、, ]+2[、, ]+2[、, ]+1/);
        }
        if (name === 'nature/frontier' && i === 9) {
          const before = await page.locator('main').innerText();
          assert.ok(await page.locator('#both-forks').isVisible());
          assert.match(before, /75.*35.*50/s);
          assert.doesNotMatch(before, /35 − 25 = 10|35 − 24 = 11|24 ÷ 75/);
        }
        if (name === 'nature/frontier' && i === 10) {
          assert.doesNotMatch(await page.locator('main').innerText(), /24 ÷ 75|23 ÷ 69/);
        }
        if (name === 'nature/frontier' && i === 11) {
          assert.doesNotMatch(await page.locator('main').innerText(), /8 − \(10 − 7\) = 5/);
        }
        if (name === 'philosophy/frontier' && i === 5) {
          const initial = await page.locator('main').innerText();
          assert.match(initial, /3,159.*772.*757.*0[.]02.*−0[.]09.*0[.]13/s);
          assert.doesNotMatch(initial, /1,529/);
          assert.equal(await page.locator('#whose-scores').count(), 1);
        }
        if (name === 'philosophy/frontier' && i === 2) {
          const before = await page.locator('main').innerText();
          const listTask = page.locator('main p:has(> #same-290)');
          assert.ok(await listTask.isVisible());
          assert.match(await listTask.innerText(), /316.*290/s);
          assert.doesNotMatch(before, /290 − 22 = 268|78 ÷ 108|107 ÷ 182/);
        }
        if (name === 'philosophy/frontier' && i === 1) {
          const initial = await page.locator('main').innerText();
          assert.match(initial, /72[.]2%.*58[.]8%/s);
          assert.doesNotMatch(initial, /722 − 588 = 134|18[.]6%/);
        }
        if (name === 'philosophy/frontier' && i === 8) {
          const firstTry = await page.locator('main').innerText();
          assert.match(firstTry, /上月校刊收到五篇|received five manuscripts/);
          assert.doesNotMatch(firstTry, /两个人各写四篇|two people sent four each/);
        }
        if (name === 'craft/frontier' && i === 0) {
          const prompt = await page.locator('main').innerText();
          assert.match(prompt, /先自己写|Write your copy now/);
          assert.doesNotMatch(prompt, /写作时间缩短了四成|cut writing time by 40%/);
        }
        if (name === 'craft/frontier' && i === 1) {
          assert.doesNotMatch(await page.locator('main').innerText(), /换错了时间|gets the time wrong/);
        }
        if (name === 'craft/frontier' && i === 2) {
          const item = page.locator('main #product-study');
          assert.ok(await item.isVisible());
          assert.doesNotMatch(await page.locator('main').innerText(), /0[.]147|0[.]242/);
        }
        if (name === 'craft/frontier' && i === 4) {
          const blank = await page.locator('main').innerText();
          const calendarTask = page.locator('main p:has(> #proof-calendar)');
          assert.ok(await calendarTask.isVisible());
          assert.match(await calendarTask.innerText(), /6 月 24 日|June 24/);
          assert.doesNotMatch(blank, /7 月 8 日|July 8|30 − 24|119/);
        }
        if (name === 'craft/frontier' && i === 5) {
          assert.doesNotMatch(await page.locator('main').innerText(), /30 − 24|7 [+] 2 = 9/);
        }
        if (name === 'craft/frontier' && i === 6) {
          assert.doesNotMatch(await page.locator('main').innerText(), /467|119/);
        }
        if (name === 'craft/frontier' && i === 8) {
          const prompt = await page.locator('main').innerText();
          assert.match(prompt, /两支笔都标着 7 号|two brushes marked 7/);
          assert.doesNotMatch(prompt, /蓝柄|blue-handled/);
        }
        if (name === 'life/frontier' && i === 1) {
          const before = await page.locator('main').innerText();
          assert.equal(await page.locator('#score-sheet').count(), 1);
          assert.match(before, /2826[.]5.*854[.]5/s);
          assert.doesNotMatch(before, /5 [+] 18 = 23|30[.]52|97[.]47/);
        }
        if (name === 'life/frontier' && i === 2) {
          const before = await page.locator('main').innerText();
          assert.match(before, /7[.]6.*14.*16/s);
          assert.doesNotMatch(before, /7 ÷ 14 = 50%/);
        }
        if (name === 'life/frontier' && i === 4) {
          const prompt = await page.locator('main').innerText();
          assert.match(prompt, /回了七份|seven replies/);
          assert.doesNotMatch(prompt, /56 ÷ 10 = 5[.]6|56 [+] 6 = 62/);
        }
        if (name === 'life/frontier' && i === 5) {
          assert.doesNotMatch(await page.locator('main').innerText(), /56 [+] 6 = 62/);
        }
        if (name === 'society/frontier' && i === 0) {
          const prompt = await page.locator('main').innerText();
          assert.match(prompt, /三笔现金付款|three cash payments/);
          assert.doesNotMatch(prompt, /甲、乙、甲|A, B, A/);
        }
        if (name === 'society/frontier' && i === 7) {
          const prompt = await page.locator('main').innerText();
          assert.match(prompt, /国外买家|overseas buyer/);
          assert.doesNotMatch(prompt, /100 × 120|9,200/);
        }
        if (name === 'society/frontier' && i === 1) {
          assert.doesNotMatch(await page.locator('main').innerText(), /平均 3 分钟|average of 3\b|4\.75/);
        }
        if (name === 'society/frontier' && i === 3) {
          const rule = page.locator('main p:has(> #four-views)');
          assert.ok(await rule.isVisible());
          assert.match(await rule.innerText(), /Instagram.*(整条帖先记一次|once for the post as a whole)/s);
          assert.doesNotMatch(await page.locator('main').innerText(), /1 \+ 2 = 3|四条单图帖|Four separate single-photo posts/);
        }
        if (name === 'society/frontier' && i === 4) {
          assert.doesNotMatch(await page.locator('main').innerText(), /四条单图帖|Four separate single-photo posts/);
        }
        if (name === 'society/frontier' && i === 5) {
          assert.doesNotMatch(await page.locator('main').innerText(), /2 \+ 2 = 4/);
        }
        if (name === 'about-hello' && i === 0) {
          const prompt = await page.locator('main').innerText();
          assert.doesNotMatch(prompt, /2 ÷ 10|4 ÷ 40|2 ÷ 8|4 ÷ 8/);
        }
        if (name === 'about-hello' && i === 3) {
          const text = await page.locator('main').innerText();
          assert.match(text, /四百多本不同的书|over four hundred different books/);
          assert.doesNotMatch(text, /六条记录只涉及五种书|Six entries cover five titles/);
        }
        if (name === 'introduction' && i === 0) {
          const before = await page.locator('main').innerText();
          assert.doesNotMatch(before, /90 和 50|90 and 50|50 减 60|60 from 50|80[.]5|261 ÷ 3/);
        }
        if (name === 'introduction' && i === 4) {
          assert.ok(await page.locator('main p:has(> #mean-line)').isVisible());
          assert.doesNotMatch(await page.locator('main').innerText(), /161 ÷ 2|80[.]5/);
        }
        if (name === 'introduction' && i === 5) {
          assert.doesNotMatch(await page.locator('main').innerText(), /261 ÷ 3/);
        }
        if (name === 'introduction' && i === 1) {
          const prompt = await page.locator('main').innerText();
          assert.match(prompt, /押反面|You bet on tails/);
          assert.doesNotMatch(prompt, /第六次出反面的机会仍是一半|the chance of tails on the next toss at one half/);
          assert.match(prompt, /0[.]1.*8,?848[.]86/s);
        }
        if (name === 'introduction' && i === 8) {
          assert.doesNotMatch(await page.locator('main').innerText(), /27 ÷ 2 = 13[.]5/);
        }
        if (name === 'introduction' && i === 9) {
          const starts = page.locator('main ol').filter({has: page.locator('a[href*="math/12-"]')});
          const questions = starts.locator('li > a');
          const hints = key.locator('table a');
          assert.equal(await questions.count(), 14);
          assert.ok(await questions.last().isVisible());
          assert.equal(await hints.count(), 14);
          assert.equal(await hints.first().isVisible(), false);
          const paths = nodes => nodes.map(a => a.getAttribute('href'));
          assert.deepEqual(await questions.evaluateAll(paths), await hints.evaluateAll(paths));
        }
        await key.locator(':scope > summary').click();
        if (name === 'philosophy/frontier' && i === 8) {
          assert.match(await key.innerText(), /两个人各写四篇|two people sent four each/);
        }
        if (name === 'craft/frontier' && i === 0) {
          assert.match(await key.innerText(), /900.*(四成|40%).*0[.]59/s);
        }
        if (name === 'craft/frontier' && i === 1) {
          assert.match(await key.innerText(), /换错了时间|gets the time wrong/);
          assert.equal(await key.locator('a[href="#brush-shift"]').count(), 1);
        }
        if (name === 'craft/frontier' && i === 2) {
          assert.match(await key.innerText(), /0[.]392 − 0[.]245 = 0[.]147.*0[.]242.*791.*776.*550/s);
        }
        if (name === 'craft/frontier' && i === 7) {
          assert.match(await key.innerText(), /4 × 5 = 20/);
        }
        if (name === 'craft/frontier' && i === 4) {
          assert.match(await key.innerText(), /7 月 8 日|July 8/);
        }
        if (name === 'craft/frontier' && i === 5) {
          assert.match(await key.innerText(), /30 − 24 [+] 1 = 7.*7 [+] 2 = 9/s);
        }
        if (name === 'craft/frontier' && i === 6) {
          assert.match(await key.innerText(), /实际运行的版本|version actually run/);
          assert.equal(await key.locator('a[href^="https://osf.io/"]').count(), 2);
        }
        if (name === 'craft/frontier' && i === 8) {
          assert.match(await key.innerText(), /两支都是蓝柄|both handles were blue/);
          assert.ok(await key.locator('a[href$="learning_path.html#craft-day"]').isVisible());
        }
        if (name === 'life/frontier' && i === 1) {
          assert.match(await key.innerText(), /5 [+] 18 = 23.*23 [+] 1 = 24.*97[.]47.*30[.]52/s);
        }
        if (name === 'life/frontier' && i === 2) {
          assert.match(await key.innerText(), /7 ÷ 14 = 50%.*7[.]5/s);
        }
        if (name === 'life/frontier' && i === 4) {
          assert.match(await key.innerText(), /7 × 8 = 56.*56 ÷ 10 = 5[.]6.*6[.]2.*8 × 8 = 64/s);
          assert.match(await key.innerText(), /两分到十分|from two to ten/);
          assert.doesNotMatch(await page.locator('main').innerText(), /56 [+] 6 = 62/);
        }
        if (name === 'life/frontier' && i === 5) {
          assert.match(await key.innerText(), /7 × 8 [+] 3 × 2 = 56 [+] 6 = 62.*6 × 8 [+] 4 × 2 = 48 [+] 8 = 56/s);
        }
        if (name === 'society/frontier' && i === 2) {
          assert.match(await key.innerText(), /1 [+] 6 [+] 6 [+] 6.*4[.]75.*3 /s);
        }
        if (name === 'society/frontier' && i === 0) {
          assert.match(await key.innerText(), /甲、乙、甲.*两|A, B, A.*two labels/s);
        }
        if (name === 'society/frontier' && i === 7) {
          assert.match(await key.innerText(), /100 × 120 = 12,000.*120 × 100 = 12,000.*10,000 − 800 = 9,200/s);
        }
        if (name === 'society/frontier' && i === 3) {
          assert.match(await key.innerText(), /1 \+ 2 = 3.*4\b.*?(?:一共看了三张图|saw three photos)/s);
        }
        if (name === 'society/frontier' && i === 4) {
          assert.match(await key.innerText(), /四条单图帖|Four separate single-photo posts/);
        }
        if (name === 'society/frontier' && i === 5) {
          assert.match(await key.innerText(), /2 \+ 2 = 4/);
        }
        if (name === 'society/frontier' && i === 1) {
          assert.match(await key.innerText(), /12.*3.*20.*5.*20.*2.*(?:4|four).*6/s);
          assert.doesNotMatch(await page.locator('main').innerText(), /4\.75/);
          for (const notice of ['adu8261', 'aeh2575']) {
            const address = 'a[href="https://doi.org/10.1126/science.' + notice + '"]';
            const note = page.locator('main p:has(a[href*="37498999"])');
            assert.equal(await note.locator(address + ':visible').count(), 1);
            const rule = page.locator('main p:has(> #four-views)');
            assert.equal(await rule.locator(address + ':visible').count(), notice === 'aeh2575' ? 1 : 0);
            assert.equal(await page.locator('main .reader-sources ' + address).count(), 1);
          }
        }
        if (name === 'learning_path') {
          const answers = {
            1: /27[.]04.*20[.]4.*20 [+] 4h/s,
            3: /抽签|draw lots/,
            5: /8\/10.*6\/6/s,
            7: /时段和练法|hour and the method/,
            9: /两台|both machines/,
            10: /P7.*(电话|phone)/s,
            11: /60 ÷ 6 = 10.*60 ÷ 4 = 15.*5 × 6 = 30.*38/s,
            13: /空格不能填零|A blank is not a zero/,
          };
          if (answers[i]) assert.match(await key.innerText(), answers[i]);
          if (i === 14) assert.match(await key.innerText(), /三份名单|three rosters/);
          if (i === 15) assert.match(await key.innerText(), /旧版领先的情形被排除了|old version cannot lead/);
          if (i === 16) {
            assert.equal(await page.locator('main #small-deck').count(), 1);
            assert.doesNotMatch(await page.locator('main').innerText(), /十张够吗|Will ten suffice/);
          }
          if (i === 17) {
            const rows = await key.locator('table tbody tr').evaluateAll(rows =>
              rows.map(row => [...row.cells].slice(1).map(cell => cell.innerText)));
            assert.deepEqual(rows, [['3/4', '0/1', '3/5'], ['1/1', '1/4', '2/5']]);
            assert.doesNotMatch(await page.locator('main').innerText(), /合起来至少十四张|fourteen in all/);
          }
          if (i === 18) {
            assert.match(await key.innerText(), /4\/7.*3\/7/s);
            assert.equal(await page.locator('main #queue-board').count(), 1);
            assert.doesNotMatch(await page.locator('main').innerText(), /第九声前|Before bell nine/);
          }
          if (i === 19) {
            const rows = await key.locator('table tbody tr').evaluateAll(rows =>
              rows.map(row => [...row.cells].slice(1).map(cell => Number(cell.innerText))));
            assert.deepEqual(rows, [[8,7,6,5,5,6,7,7,6], [8,8,7,6,5,5,6,7,7]]);
            assert.doesNotMatch(await page.locator('main').innerText(), /下一声先不挪|skip the next bell/);
          }
          if (i === 20) assert.match(await key.innerText(), /下一声先不挪|skip the next bell/);
        }
        if (name === 'glossary') {
          const content = await key.innerText();
          if (i === 0) {
            assert.match(content, /350,757.*175,421.*178,079.*50[.]0%.*50[.]8%/s);
            for (const url of ['https://doi.org/10.1080/01621459.2025.2516210', 'https://arxiv.org/abs/2310.04153']) {
              assert.equal(await key.locator('a[href="' + url + '"]').count(), 1);
            }
          }
          if (i === 1) assert.match(content, /正、正、反、反|heads, heads, tails, tails/);
          if (i === 2) {
            assert.match(content, /8 ÷ 10 = 80%.*6 ÷ 8 = 75%.*87[.]5%/s);
            assert.doesNotMatch(await page.locator('main').innerText(), /88[.]9%/);
          }
          if (i === 3) assert.match(content, /8 ÷ 9.*88[.]9%/s);
          if (i === 4) assert.match(content, /60.*50.*80.*65/s);
          if (i === 5) {
            assert.match(content, /86,592 − 86,086 = 506/);
            assert.doesNotMatch(await page.locator('main').innerText(), /1 \+ 505 = 506|1,525/);
          }
          if (i === 6) {
            assert.match(content, /1 \+ 505 = 506/);
            assert.doesNotMatch(await page.locator('main').innerText(), /1,525/);
          }
          if (i === 7) {
            assert.match(content, /1,525/);
            assert.equal(await key.locator('a[href^="https://osf.io/"]').count(), 5);
          }
          if (i === 8) {
            assert.match(content, /0\.2422 × 400 = 96\.88/);
            assert.doesNotMatch(await page.locator('main').innerText(), /365\.2425/);
          }
          if (i === 9) assert.match(content, /2300.*2400.*365\.2425.*2300/s);
          if (i === 10) {
            assert.match(content, /40.*40.*35.*10.*50.*56.*91.*5.*20.*90.*10\/15.*56\/146/s);
            assert.doesNotMatch(await page.locator('main').innerText(), /10\/48|56\/91/);
          }
          if (i === 11) {
            assert.match(content, /249.*21.*31.*10\/48.*56\/91/s);
            assert.equal(await key.locator('table tbody tr').count(), 3);
          }
        }
        if (name === 'faq') {
          const checks = [/5 ÷ 5 = 100%.*4 ÷ 5 = 80%.*(?:取舍或解释|Judgment or interpretation).*?(?:菜单|menu)/s,
            /25.*10[.]1.*9[.]9.*5h.*5h.*10h.*0[.]001.*10/s,
            /0[.]099 ÷ 0[.]01.*9[.]9.*0[.]101 ÷ 0[.]01.*10[.]1.*2 ÷ 0[.]2 = 10/s,
            /0[.]000375.*9[.]99.*0[.]375/s, /5[.]071.*25[.]72.*25[.]71.*25[.]714941/s, /四格|four boxes/,
            /4 × 3 = 12.*6 × 2 = 12/s, /13.*单数|13.*odd/s,
            /1.*7.*3.*9/s, /2.*3.*3.*8/s, /2.*8/s, /2.*3.*7/s, /1.*7.*5.*2.*3.*7/s,
            /120.*59[.]6.*60/s, /整数分|whole points/, /59.*60.*59[.]5.*60/s,
            /两种算法|two rules/, /59[.]4.*118[.]9.*59[.]45.*59[.]5.*60.*0[.]1/s,
            /60.*59.*(?:两张或三张|two or three)/s, /119.*118[.]8.*178[.]5/s, /178[.]8.*59[.]6.*178[.]5/s];
          assert.match(await key.innerText(), checks[i]);
          if (i === 16) assert.doesNotMatch(await page.locator('main').innerText(), /59[.]4/);
          if (i === 18) assert.doesNotMatch(await key.innerText(), /118[.]8|178[.]5/);
          if (i === 19) assert.doesNotMatch(await keys.nth(18).innerText(), /178[.]8/);
          if (i === 0) {
            assert.equal(await page.locator('main #photo-shift').count(), 1);
            assert.ok(await page.locator('main a[href="craft/01-choosing-problems.html#own-problem"]').isVisible());
            assert.doesNotMatch(await page.locator('main').innerText(), /4 × 3 = 12|左板第 1、5|Keep its pictures|两张已经贴|Two are already on/);
          }
          assert.equal(await page.locator('main a[href="#feedback-form-placeholder"]').count(), 1);
        }
        if (name === 'values') {
          if (i === 0) assert.match(await key.innerText(), /999.*1,098.*9[.]0%/s);
          if (i === 5) assert.equal(await key.locator('.katex').count(), 1);
          if (i === 6) {
            assert.match(await key.innerText(), /99.*101.*5 − 2 = 3/s);
            assert.doesNotMatch(await page.locator('main').innerText(), /100\s*−\s*1\s*−\s*1/);
          }
          if (i === 7) assert.match(await key.innerText(), /100\s*−\s*1\s*−\s*1 = 98.*99/s);
        }
        if (name === 'mental_models') {
          if (i === 42) {
            assert.ok(await key.locator('a[href="craft/08-tools-and-ai.html"]').isVisible());
            assert.match(await key.innerText(), /下单|orders/);
          }
          if (i === 0) assert.match(await key.innerText(), /周日一口气|fifty on Sunday/);
          if (i === 52) {
            const first = page.locator('#one-try + p');
            assert.match(await first.innerText(), /十个人|Ten people/);
            assert.doesNotMatch(await page.locator('main').innerText(), /7 − 3 = 4|8 − 2 = 6/);
          }
          if (i === 53) assert.match(await key.innerText(), /7 − 3 = 4.*8 − 2 = 6/s);
          if (i === 54) assert.match(await key.innerText(), /额外假定|extra assumption/);
          if (i === 55) {
            assert.ok(await key.locator('a[href="learning_path.html#small-deck"]').isVisible());
            assert.match(await key.innerText(), /没拼完的也算|Count unfinished attempts/);
          }
          if (i === 56) {
            assert.match(await key.innerText(), /一半|one-in-two/);
            assert.doesNotMatch(await page.locator('main').innerText(), /2 ÷ 252/);
          }
          if (i === 57) assert.match(await key.innerText(), /30,240 ÷ 120 = 252.*2 ÷ 252 = 1\/126/s);
          if (i === 58) assert.match(await key.innerText(), /六个圈.*四个|makes six.*four finish/s);
          if (i === 8) {
            assert.equal(await key.locator('ul li').count(), 6);
            assert.doesNotMatch(await page.locator('main').innerText(), /4 × 10 = 40/);
          }
          if (i === 9) assert.match(await key.innerText(), /5 × 10 = 50.*4 × 10 = 40/s);
        }
        if (name === 'about-hello' && i === 0) {
          assert.match(await key.innerText(), /2 ÷ 10 = 20%.*4 ÷ 40 = 10%/s);
          assert.doesNotMatch(await page.locator('main').innerText(), /4 ÷ 8 = 50%/);
        }
        if (name === 'about-hello' && i === 3) {
          assert.match(await key.innerText(), /读完的只有四种|four titles were completed/);
        }
        if (name === 'about-hello' && i === 1) {
          assert.match(await key.innerText(), /2 ÷ 8 = 25%.*4 ÷ 8 = 50%/s);
        }
        if (name === 'introduction') {
          if (i === 0) {
            assert.match(await key.innerText(), /90.*50.*40.*65/s);
            const links = page.locator('main table').nth(1).locator('a[href*="math/"]');
            assert.equal(await links.count(), 14);
            assert.match(await links.nth(11).getAttribute('href'), /12-calculus-rates[.]html$/);
          } else if (i === 1) {
            assert.match(await key.innerText(), /第六次出反面的机会仍是一半|the chance of tails on the next toss at one half/);
          } else if (i === 2) {
            assert.match(await key.innerText(), /90 和 50|90 and 50/);
          } else if (i === 3) {
            assert.match(await key.innerText(), /最多能拿多少分|how high could the total be/);
          } else if (i === 4) {
            assert.match(await key.innerText(), /160 ÷ 2 = 80.*161 ÷ 2 = 80[.]5.*161 − 100 = 61/s);
          } else if (i === 5) {
            assert.match(await key.innerText(), /260.*261 ÷ 3 = 87.*60.*100.*100/s);
          } else if (i === 6) {
            assert.match(await key.innerText(), /65.*75.*−10/s);
          } else if (i === 7) {
            assert.ok(await key.locator('.katex').count() >= 5, name);
          } else if (i === 8) {
            assert.match(await key.innerText(), /12 \+ 4 = 16.*27 ÷ 2 = 13[.]5.*40[.]5/s);
          } else if (i === 9) {
            assert.ok(await key.locator('table').isVisible());
          } else if (i === 10) {
            assert.match(await key.innerText(), /“收”|“Keep,”/);
            assert.equal(await keys.nth(11).locator('p').isVisible(),false);
            assert.equal(await keys.nth(12).locator('p').first().isVisible(),false);
          } else if (i === 11) {
            assert.match(await key.innerText(), /“退”|“Return,”/);
          } else {
            assert.match(await key.innerText(), /缺口看不清|Can’t see the notch/);
          }
        }
        if (name === 'nature/frontier' && i === 0) {
          assert.match(await key.innerText(), /1 × 2 − 1 = 1.*3[.]375.*3 × 2 − 2 = 4/s);
        }
        if (name === 'nature/frontier' && i === 3) {
          assert.match(await key.innerText(), /2[、, ]+3[、, ]+2[、, ]+1.*3[、, ]+2[、, ]+2[、, ]+1/s);
        }
        if (name === 'nature/frontier' && i === 4) {
          assert.match(await key.innerText(), /6[.]54%.*0[.]06535947712/s);
          assert.doesNotMatch(await key.innerText(), /94[.]12%/);
        }
        if (name === 'nature/frontier' && i === 5) {
          assert.match(await key.innerText(), /144 ÷ 153 ≈ 94[.]12%.*92[.]31%.*94[.]04%.*91[.]46%/s);
          assert.ok(await key.locator('a[href$="EstD.R#L53-L59"]').isVisible());
        }
        if (name === 'nature/frontier' && i === 6) {
          assert.match(await key.innerText(), /÷ 2 = 0[.]04.*÷ 2 = 0[.]64.*0[.]5 × 0[.]5 = 0[.]25/s);
        }
        if (name === 'nature/frontier' && i === 7) {
          assert.match(await key.innerText(), /93.*87[.]6.*5[.]4.*115.*22/s);
        }
        if (name === 'nature/frontier' && i === 8) {
          assert.match(await key.innerText(), /2[.]3.*13[.]2/s);
          assert.ok(await key.locator('.katex').count() >= 4);
        }
        if (name === 'nature/frontier' && i === 9) {
          assert.match(await key.innerText(), /35 − 25 = 10.*35 − 24 = 11/s);
        }
        if (name === 'nature/frontier' && i === 10) {
          assert.match(await key.innerText(), /24 ÷ 75 = 32%.*23 ÷ 69 = 1\/3/s);
          assert.ok(await key.locator('a[href$="learning_path.html#desk-swap"]').isVisible());
        }
        if (name === 'nature/frontier' && i === 11) {
          assert.match(await key.innerText(), /8 − \(10 − 7\) = 5/);
        }
        if (name === 'philosophy/frontier' && i === 9) {
          assert.match(await key.innerText(), /本来就准备投稿|already have planned/);
        }
        if (name === 'math/frontier' && i === 3) {
          assert.match(await key.innerText(), /180° − 40° = 140°.*180° − 140° = 40°.*40° \+ 40° = 80°/s);
        }
        if (name === 'math/frontier' && i === 4) {
          assert.match(await key.innerText(), /180° − 90° = 90°.*180° − 60° − 30° = 90°/s);
        }
        if (name === 'math/frontier' && i === 5) {
          assert.match(await key.innerText(), /70°.*60° − 35° = 25°.*145°/s);
        }
        if (name === 'math/frontier' && i === 6) {
          assert.match(await key.innerText(), /0[.]054 ÷ 0[.]321 ≈ 0[.]168.*0[.]190.*5[.]4/s);
        }
        if (name === 'math/frontier' && i === 8) {
          assert.match(await key.innerText(), /12.*16.*192/s);
        }
        if (name === 'math/frontier' && i === 9) {
          assert.match(await key.innerText(), /195.*180.*740.*960.*220/s);
        }
        if (name === 'math/frontier' && i === 10) {
          assert.ok(await page.locator('#geometry-sheet').isVisible());
          assert.ok(await key.locator('a[href$="03544v3#page=15"]').isVisible());
          assert.doesNotMatch(await page.locator('main').innerText(), /45 − 8 = 37/);
        }
        if (name === 'math/frontier' && i === 11) {
          assert.match(await key.innerText(), /45 − 8 = 37.*45 − 4 = 41/s);
          assert.doesNotMatch(await page.locator('main').innerText(), /39 个勾|39 ticks/);
        }
        if (name === 'math/frontier' && i === 12) {
          assert.match(await key.innerText(), /37.*39/s);
          assert.doesNotMatch(await page.locator('main').innerText(), /3 × 3 × 2 = 18/);
        }
        if (name === 'math/frontier' && i === 13) {
          assert.match(await key.innerText(), /3 × 2 = 6.*3 × 3 × 2 = 18/s);
        }
        if (name === 'math/frontier' && i === 2) {
          assert.match(await key.innerText(), /80°.*55°.*45°.*85.*95/s);
        }
        if (name === 'philosophy/frontier' && i === 5) {
          assert.match(await key.innerText(), /772\s*[+＋]\s*757\s*[=＝]\s*1,529/);
          assert.match(await key.innerText(), /五年级.*六年级|Year 5.*Year 6/s);
        }
        if (name === 'philosophy/frontier' && i === 0) {
          assert.match(await key.innerText(), /81.*40[.]5%.*9[.]5.*19.*31%.*62/s);
        }
        if (name === 'philosophy/frontier' && i === 6) {
          assert.ok(await page.locator('#count-again').isVisible());
          assert.match(await key.innerText(), /63 ÷ 96.*41 ÷ 96.*66%.*43%.*54[.]2%/s);
          assert.doesNotMatch(await page.locator('main').innerText(), /104 − 62/);
        }
        if (name === 'philosophy/frontier' && i === 7) {
          assert.match(await key.innerText(), /62 ÷ 96.*104 − 62.*42 ÷ 96/s);
        }
        if (name === 'philosophy/frontier' && i === 1) {
          assert.match(await key.innerText(), /722 − 588 = 134.*13[.]4.*134 ÷ 722.*18[.]6%.*19%.*290/s);
        }
        if (name === 'philosophy/frontier' && i === 2) {
          assert.match(await key.innerText(), /290 − 26 = 264.*290 − 22 = 268.*78 ÷ 108.*107 ÷ 182/s);
          assert.equal(await key.locator('a[href^="https://osf.io/"]').count(), 2);
        }
        if (name === 'philosophy/frontier' && i === 3) {
          assert.match(await key.innerText(), /35 ÷ 97.*36[.]1%.*39 ÷ 100 = 39%/s);
        }
        if (name === 'independent_capability') {
          const text = await key.innerText();
          if (i === 0) {
            assert.match(text, /350.*\b35\b/s);
            assert.doesNotMatch(await page.locator('main').innerText(), /\b131\b/);
          }
          if (i === 1) assert.match(text, /180.*170.*131.*300.*50/s);
          if (i === 3) assert.match(text, /50.*70.*120.*60/s);
          if (i === 4) {
            assert.match(text, /38.*37.*29.*28/s);
            assert.equal(await keys.nth(5).locator('p').first().isVisible(), false);
          }
          if (i === 5) {
            assert.match(text, /28/);
            assert.equal(await keys.nth(6).locator('p').first().isVisible(), false);
          }
          if (i === 6) {
            assert.match(text, /42/);
            assert.equal(await keys.nth(7).locator('p').first().isVisible(), false);
          }
          if (i === 7) assert.match(text, /40 − 3 = 37.*36 − 1 = 35.*42 ÷ 7 = 6/s);
          if (i === 9) {
            assert.match(text, /9[.]61.*6[.]1.*5[.]9.*6h/s);
            assert.doesNotMatch(await page.locator('main').innerText(), /8h|8 ?[＋+] ?h/);
          }
          if (i === 10) assert.match(text, /4h.*8h.*8 ?[＋+] ?h/s);
          if (i === 15) assert.match(text, /0[.]6.*0[.]3.*0[.]6/s);
        }
        if (count) assert.equal(await key.locator('ol > li').count(), count, name);
        const content = name === 'introduction' && i === 9 ? 'table tbody tr' :
          name === 'faq' && i === 18 ? ':scope > p' : 'li, p';
        assert.ok(await key.locator(content).last().isVisible(), name);
      }
      if (name === 'faq') {
        // Make the upwards jump larger than one screen before returning
        // to the earlier exercise. The toolbar must not cover either one.
        await page.goto(response.url() + '#rounded-mean');
        await checkLanding(page);
        await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
        await page.evaluate(() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))));
        await page.goto(response.url() + '#talk-log');
        await checkLanding(page);
        assert.ok(await page.locator('#mdbook-menu-bar').evaluate(el =>
          Math.abs(el.getBoundingClientRect().top) < 2));
        const solutions = page.locator('main #talk-log ~ details.solution');
        assert.equal(await solutions.count(), 3);
        for (const [index, check] of [
          /甲乙、乙丙、乙.*甲乙、丙丁、乙|AB, BC, B.*AB, CD, B/s,
          /5\s*−\s*2\s*[=＝]\s*3.*5\s*−\s*1\s*[=＝]\s*4/s,
          /3、4、5|3, 4 or 5/
        ].entries()) {
          const solution = solutions.nth(index);
          assert.equal(await solution.locator('p').first().isVisible(), false);
          await solution.locator('summary').press('Enter');
          assert.match(await solution.innerText(), check);
        }
        assert.ok(await page.locator('main a[href="craft/06-quality-and-taste.html#repeat-rows"]').isVisible());
      }
      if (practiceCount) {
        const lunch = page.locator('li:has(> #lunch-shift) a');
        assert.equal(await lunch.first().getAttribute('href'), 'math/02-statistics-judgment.html#lunch-log');
        const notes = page.locator('#craft-desk + p + .table-wrapper tbody td:last-child');
        assert.deepEqual(await notes.allTextContents(), Array(6).fill('______'));
        assert.ok(await notes.first().isVisible());
        for (const id of extensions) {
          const fold = page.locator('main details.extension#' + id);
          const first = fold.locator(':scope > p').first();
          assert.equal(await fold.evaluate(el => el.open), false, id);
          assert.equal(await first.isVisible(), false, id);
          if (id === 'field-record') {
            assert.equal(await page.locator('#field-desk').count(), 1);
            assert.equal(await fold.locator('table').isVisible(), false);
          }
          if (id === 'meter-check') {
            assert.equal(await page.locator('main #meter-retry').isVisible(), true);
            assert.doesNotMatch(await fold.locator('xpath=preceding-sibling::p[1]').innerText(), /0\.61|0\.2/);
          }
          await fold.locator(':scope > summary').click();
          assert.ok(await first.isVisible(), id);
          if (id === 'photo-model') await checkSpeedCard(page);
          if (id === 'one-frame') {
            const parts = fold.locator('details.solution');
            assert.equal(await parts.count(), 4);
            assert.doesNotMatch(await fold.innerText(), /0\.6|9\.3|10\.2|1\.6/);
            for (const [j, checks] of [/5\.6.*7\.2.*6\.4/s, /7\.6.*9\.2.*9\.4/s,
                                      /1\.8.*0\.9/s, /19\.2.*8\.7/s].entries()) {
              const part = parts.nth(j);
              assert.equal(await part.evaluate(el => el.open), false);
              await part.locator(':scope > summary').click();
              assert.match(await part.innerText(), checks);
            }
          }
          if (id === 'tank-shift') {
            const sections = fold.locator(':scope > details');
            assert.equal(await sections.count(), 6);
            assert.doesNotMatch(await fold.innerText(), /14[.]61|0[.]59|6[.]1|21[.]5/);
            const open = async (item, check) => {
              await item.locator(':scope > summary').click();
              assert.match(await item.innerText(), check);
            };
            await open(sections.nth(0), /14/);
            assert.doesNotMatch(await fold.innerText(), /14[.]61/);
            await open(sections.nth(1), /14[.]61.*6[.]1.*13[.]41.*5[.]9/s);
            const second = sections.nth(2);
            await open(second, /6.*h/s);
            assert.doesNotMatch(await second.innerText(), /0[.]01/);
            await open(second.locator('details'), /0[.]61.*0[.]01.*5[.]9/s);
            assert.equal(await second.locator('a[href$="#square-step"]').count(), 1);
            const third = sections.nth(3);
            await open(third, /8/);
            assert.doesNotMatch(await third.innerText(), /16|21/);
            await open(third.locator(':scope > details'), /12.*20.*32.*16.*21/s);
            await open(third.locator('details details'), /4.*2.*t/s);
            const last = sections.nth(4);
            await open(last, /22/);
            const picture = last.locator('.checkbox-label > img[src$="tank-readings.svg"]');
            assert.equal(await picture.count(), 1);
            assert.equal(await picture.isVisible(), false);
            assert.doesNotMatch(await last.innerText(), /23|21[.]5/);
            await open(last.locator(':scope > details'), /21.*23.*21/s);
            await picture.evaluate(el => el.decode());
            assert.ok(await picture.isVisible());
            await open(last.locator('details details'), /22[.]5.*21[.]5/s);
            const design = sections.nth(5);
            await open(design, /22/);
            assert.doesNotMatch(await design.innerText(), /5[.]5|6[.]5/);
            await open(design.locator('details'), /5[.]5.*7[.]5.*4[.]5.*6[.]5/s);
          }
          if (id === 'meter-check') {
            assert.match(await fold.innerText(), /0\.61.*0\.64.*1\.24/s);
            assert.equal(await fold.locator('a[href^="math/12-calculus-rates.html#"]').count(), 1);
          }
          if (id === 'craft-day') assert.equal(await fold.locator('ul > li').count(), 8);
          if (id === 'picture-desk') {
            assert.equal(await fold.locator('a[href="#picture-files"]').count(), 1);
            assert.doesNotMatch(await fold.innerText(), /C 最晚|C arrived last|E 是放大版|D could be/);
            const stages = fold.locator(':scope > details.solution');
            assert.equal(await stages.count(), 2);
            for (const [i, expected] of [/C 最晚.*B 和 C|C arrived last.*B and C/s,
                                         /D 是原图.*E 是放大版|D could be.*E the enlargement/s].entries()) {
              const stage = stages.nth(i);
              await stage.locator(':scope > summary').click();
              assert.doesNotMatch(await stage.innerText(), expected);
              await stage.locator('details > summary').last().click();
              assert.match(await stage.innerText(), expected);
            }
          }
          if (id === 'picture-files') {
            await checkPlayground(fold.locator('figure'));
          }
          if (id === 'late-cover') {
            const answer = fold.locator('details.solution');
            assert.match(await fold.innerText(), /四十分钟|forty minutes/i);
            assert.doesNotMatch(await fold.innerText(), /五点二十|5:20/);
            await answer.locator('summary').click();
            assert.match(await answer.innerText(), /五点二十|5:20/);
            for (const chapter of ['03', '07']) {
              assert.ok(await answer.locator('a[href^="life/' + chapter + '-"]').isVisible());
            }
          }
          if (id === 'proofreading-draw') {
            const pair = fold.locator('details.solution');
            assert.equal(await pair.count(), 2);
            const key = pair.first();
            assert.equal(await first.locator('a[href*="society/05-"]').count(), 1);
            assert.doesNotMatch(await fold.innerText(), /−1[.]5|−4\/3/);
            await key.locator('summary').click();
            assert.match(await key.innerText(), /2 − 3 = −1.*−2.*÷ 2 = −1.*−3.*÷ 2 = −1[.]5/s);
            assert.doesNotMatch(await fold.innerText(), /−4\/3/);
            await pair.last().locator('summary').click();
            assert.match(await pair.last().innerText(), /−4\/3.*−2\/3/s);
          }
          if (id === 'field-record') {
            const answers = fold.locator('details.solution');
            assert.equal(await answers.count(), 7);
            assert.equal(await fold.locator('table tbody tr').count(), 3);
            assert.doesNotMatch(await fold.innerText(), /两把就够|Two suffice|一把十倍镜|one 10×|第四十一分钟|minute 41|第二十一分钟|minute 21|互利|mutual benefit/);
            for (const [n, match] of [/空盒|empty box/, /两把就够|Two suffice/, /反证法|contradiction/, /第三十五分钟|returns it at 35/, /第四十一分钟|minute 41/, /第二十一分钟|minute 21/, /互利|mutual benefit/].entries()) {
              const answer = answers.nth(n);
              assert.equal(await answer.evaluate(el => el.open), false);
              await answer.locator('summary').click();
              assert.match(await answer.innerText(), match);
            }
          }
          if (id === 'friday-payment') {
            const key = fold.locator(':scope > details.solution');
            assert.match(await first.innerText(), /110.*100.*20/s);
            assert.doesNotMatch(await fold.innerText(), /100 − 20 = 80/);
            await key.locator(':scope > summary').click();
            assert.match(await key.innerText(), /100 − 20 = 80/);
            assert.equal(await key.locator('a[href*="philosophy/"], a[href*="life/"]').count(), 3);
            const split = key.locator(':scope > details.solution');
            const shift = split.locator(':scope > details.solution');
            assert.match(await key.innerText(), /85.*5.*30.*20.*100/s);
            assert.doesNotMatch(await key.innerText(), /85 − 5 = 80/);
            await split.locator(':scope > summary').click();
            const grid = split.locator('table tbody tr');
            assert.deepEqual(await grid.evaluateAll(rows => rows.map(tr =>
              [...tr.cells].slice(1).map(td => Number(td.innerText.split('=').pop())))),
              [[80,0,0,30,0],[20,100,0,0,30]]);
            assert.doesNotMatch(await split.innerText(), /84 − 5/);
            await shift.locator(':scope > summary').click();
            assert.match(await shift.innerText(), /84 − 5 \+ 31 = 110.*79.*20.*99/s);
          }
          if (id === 'fold-a-book') {
            const answer = fold.locator('details.solution');
            const table = answer.locator('table');
            assert.equal(await table.isVisible(), false);
            const defect = await fold.locator(':scope > p').last().innerText();
            assert.match(defect, /1、3、2、4|1, 3, 2, 4/);
            await answer.locator('summary').click();
            assert.ok(await table.isVisible());
            const [outside, inside] = await table.locator('tbody tr').evaluateAll(rows =>
              rows.map(row => [...row.cells].slice(1).map(cell => Number(cell.innerText))));
            const read = spread => [outside[1], ...spread, outside[0]];
            assert.deepEqual(read(inside), [1, 2, 3, 4]);
            assert.deepEqual(read([...inside].reverse()), [1, 3, 2, 4]);
          }
          if (id === 'car-photo') {
            const key = fold.locator('details.solution');
            assert.equal(await key.locator('table').isVisible(), false);
            assert.deepEqual((await first.innerText()).match(/\d+/g).slice(-4), ['1','3','5','7']);
            await key.locator('summary').click();
            const table = key.locator('table');
            assert.ok(await table.isVisible());
            const cells = await table.locator('tbody tr').evaluateAll(rows => rows.map(r =>
              [...r.cells].slice(1).map(c => c.innerText.match(/\d+/g).map(Number))));
            const advance = xs => xs.map(x => xs.includes(x+1) ? x : x+1);
            let early = [0, 1, 2, 3], late = [1, 2, 3];
            const expected = [[early, late]];
            for (let round=1; round<=4; round++) {
              early = advance(early);
              late = advance(late);
              if (round === 3) late.unshift(late[0]-1);
              expected.push([early, late]);
            }
            assert.deepEqual(cells, expected);
          }
          if (id === 'craft-desk-plan') {
            const steps = await fold.locator('a').evaluateAll(nodes => nodes.map(a =>
              new URL(a.href).pathname.match(/\/(\w+)\/craft\/(\d+)-/)?.slice(1)));
            assert.deepEqual(steps, Array.from({length:9}, (_, i) => [lang, '0'+(i+1)]));
            assert.ok(await fold.locator('a').last().isVisible());
          }
          if (id === 'desk-swap-check') {
            assert.ok(await page.locator('#desk-swap').isVisible());
            const rows = fold.locator('tbody tr');
            assert.deepEqual(await rows.evaluateAll(trs => trs.map(tr =>
              Array.from(tr.cells, c => Number(c.textContent)))), [[17,17,17,71],[71,17,71,17]]);
          }
          if (id === 'desk-questions-check') {
            assert.ok(await page.locator('#desk-questions').isVisible());
            const answers = await fold.locator('tbody tr').evaluateAll(trs => trs.map(tr =>
              Array.from(tr.cells, c => c.textContent.trim())));
            const [yes, no] = lang === 'zh' ? ['是', '否'] : ['Yes', 'No'];
            assert.deepEqual(answers, [['17',yes,yes], ['71',yes,no], ['23',no,yes], ['32',no,no]]);
          }
          if (id === 'desk-fifth-check') {
            assert.ok(await page.locator('#desk-fifth').isVisible());
            const retry = fold.locator('details.solution');
            assert.equal(await retry.locator('p').first().isVisible(), false);
            await retry.locator(':scope > summary').click();
            assert.ok(await retry.locator('p').first().isVisible());
          }
          if (id === 'table-sign') {
            const answers = fold.locator(':scope > details.solution');
            const image = answers.nth(1).locator('img[src$="table-sign-' + lang + '.svg"]:not(.img-wrapper img)');
            assert.equal(await answers.count(), 3);
            assert.equal(await image.count(), 1);
            assert.ok(await image.isHidden());
            for (let index = 0; index < 3; index++) {
              const answer = answers.nth(index);
              assert.ok(await answer.locator('p').first().isHidden());
              await answer.locator(':scope > summary').press('Enter');
              assert.ok(await answer.locator('p').first().isVisible());
              assert.equal(await image.isVisible(), index > 0);
            }
            await image.evaluate(el => el.decode());
            assert.match(await answers.nth(2).innerText(), /桌子要是也转|turns the table/);
          }
          if (id === 'flock-gap') {
            const answers = fold.locator(':scope > details.solution');
            assert.equal(await answers.count(), 2);
            const firstAnswer = answers.first().locator('p').first();
            const reverse = answers.last().locator('p').first();
            assert.equal(await firstAnswer.isVisible(), false);
            assert.equal(await reverse.isVisible(), false);
            await answers.first().locator('summary').click();
            assert.match(await firstAnswer.innerText(), /6 − 2 [＝=] 4/);
            assert.equal(await reverse.isVisible(), false);
            await answers.last().locator('summary').click();
            assert.match(await reverse.innerText(), /只剩 7|only 7 works/);
          }
          if (id === 'chain-table') {
            const counts = await fold.locator('tbody tr').evaluateAll(rows =>
              rows.map(row => Number(row.cells[1].innerText)));
            assert.deepEqual(counts, [2,3,8,14,8,16,6,2,2,3]);
            const answers = fold.locator('details.solution');
            assert.equal(await answers.count(), 2);
            assert.doesNotMatch(await fold.innerText(), /394|5\.15625|A → D → E/);
            await answers.first().locator('summary').click();
            assert.match(await fold.innerText(), /394 − 64 = 330.*5\.15625.*6\.15625/s);
            assert.doesNotMatch(await fold.innerText(), /A → D → E/);
            await answers.last().locator('summary').click();
            assert.match(await answers.last().innerText(), /A → D → E/);
          }
          if (id.startsWith('nature-')) {
            assert.equal(await fold.locator(':scope > ol > li').count(), 5, id);
            const answers = fold.locator('details.solution');
            assert.equal(await answers.locator('ol').isVisible(), false, id);
            await answers.locator(':scope > summary').click();
            assert.equal(await answers.locator('ol > li').count(), 5, id);
            assert.ok(await answers.locator('ol').isVisible(), id);
            const text = await answers.innerText();
            assert.match(text, id === 'nature-five' ? /8.*6.*7/s : /2\/3.*1\/6.*0[.]8/s, id);
          }
        }
        const ids = await sets.evaluateAll(nodes => nodes.map(el => el.id));
        assert.equal(new Set(ids).size, 40);
        for (const id of ['practice-l4', 'practice-s3', 'practice-n2']) {
          const card = page.locator('#' + id);
          const solution = card.locator('details.solution');
          assert.equal(await card.evaluate(el => el.open), false);
          await card.locator(':scope > summary').click();
          assert.ok(await card.locator(':scope > ol').isVisible());
          assert.equal(await solution.locator('ol').isVisible(), false);
          await solution.locator('summary').click();
          assert.ok(await solution.locator('ol').isVisible());
        }
      }
      assert.equal(await page.locator('.katex-error').count(), 0, name);
      assert.equal(await page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 1),
        false, name + ' overflows at ' + width);
    }
    for (const domain of ['math', 'society', 'life', 'craft', 'philosophy', 'nature']) {
      await page.goto(root + lang + '/' + domain + '/frontier.html');
      const links = await page.locator('main a[href*=".html#"]:not(.header)').evaluateAll(
        nodes => nodes.map(node => node.href));
      assert.equal(links.length, {math:3, society:3, life:1, craft:9, philosophy:3, nature:4}[domain], lang + '/' + domain);
      for (const url of links) {
        await page.goto(url);
        assert.equal(await page.locator('main :target').count(), 1, url);
        if (url.endsWith('#desk-swap')) assert.ok(await page.locator('#desk-swap').isVisible(), url);
      }
    }
    for (const name of ['world_logic', 'independent_capability', 'about-hello', 'mental_models', 'faq']) {
      await page.goto(root + lang + '/' + name + '.html');
      if (name === 'independent_capability') await checkProjectSheet(page, lang);
      const urls = await page.locator('main a[href*=".html#"]:not(.header)').evaluateAll(
        nodes => [...new Set(nodes.map(node => node.href))]);
      const minimum = {world_logic:34, independent_capability:8, 'about-hello':7, mental_models:3, faq:7};
      if (name === 'about-hello') {
        const laterIssue = 'a[href$="/2026/07/26/weekly-notes-35.html"]';
        assert.equal(await page.locator('main > p '+laterIssue).count(), 1);
        assert.equal(await page.locator('main li '+laterIssue).count(), 1);
        assert.match(await page.locator('main').textContent(), /一宽一窄|two strips/);
      }
      assert.ok(urls.length >= minimum[name], name);
      for (const url of urls.sort()) {
        await page.goto(url);
        assert.equal(await page.locator('main :target').count(), 1, url);
      }
    }
    await page.goto(root + lang + '/learning_path.html');
    const assignments = await page.locator('#fact-desk ~ *').evaluateAll(siblings => {
      const links = [];
      for (const node of siblings) {
        if (node.matches('h2, h3')) break;
        for (const a of node.querySelectorAll('a[href*="/frontier.html#"]')) links.push(a.href);
      }
      return links;
    });
    const desks = {
      '#two-sheets': /独自考试|fared on their own/,
      '#stripe-check': /竹节虫|stick insects/,
      '#same-290': /316.*290/,
      '#four-views': /Instagram.*(每张看过的图片|each photo seen)/,
      '#score-sheet': /24.*28|28.*24/,
      '#proof-calendar': /6 月 24 日|June 24/,
    };
    assert.deepEqual(assignments.map(u => new URL(u).hash).sort(), Object.keys(desks).sort());
    for (const url of assignments) {
      const res = await page.goto(url);
      assert.ok(res.ok(), url);
      await checkLanding(page);
      const para = page.locator('main p:has(> :target)');
      assert.ok(await para.isVisible(), url);
      assert.match(await para.innerText(), desks[new URL(url).hash], url);
      assert.equal(await page.locator('main details[open]').count(), 0, url);
    }
    for (const path of ['learning_path.html#small-deck', 'mental_models.html#one-try',
                        'glossary.html#coin-table', 'glossary.html#leap-day',
                        'math/frontier.html#geometry-sheet']) {
      await page.goto(root + lang + '/' + path);
      await checkLanding(page);
      assert.equal(await page.locator('main details[open]').count(), 0, path);
    }
    await page.goto(root + lang + '/learning_path.html');
    const choices = page.locator('main #try-it + ul');
    assert.equal(await choices.locator(':scope > li').count(), 4);
    const actions = await choices.locator('a').evaluateAll(items => items.map(a => a.href));
    assert.deepEqual(actions.map(url => new URL(url).hash),
        ['#one-card', '#meter-retry', '', '#tank-shift', '#choose-gap', '#craft-desk']);
    for (const url of actions) {
      const res = await page.goto(url);
      assert.ok(res.ok(), url);
      if (!new URL(url).hash) {
        assert.ok(url.endsWith('/math/12-calculus-rates.html'), url);
        continue;
      }
      const task = page.locator('main :target');
      assert.equal(await task.count(), 1, url);
      assert.ok(await task.evaluate(node => !node.closest('details:not([open])')), url);
    }
    await page.goto(root + lang + '/learning_path.html');
    const topics = await page.locator('main a[href*=".html#"]').evaluateAll(links =>
      links.map(link => link.href).filter(url => /\/(life|craft)\//.test(url)));
    assert.ok(new Set(topics).size >= 8, lang + ' learning path topic links');
    for (const target of topics) {
      await page.goto(target);
      assert.equal(await page.locator('main :target').count(), 1, target);
    }
    const chapters = Object.keys(require('../review/edition.json')).map(file => file.slice(0,-3));
    assert.equal(new Set(chapters).size, 59);
    let pauses = 0;
    for (const slug of chapters) {
      const response = await page.goto(root + lang + '/' + slug + '.html');
      assert.ok(response.ok(), response.url());
      pauses += await checkPauses(page, lang, slug);
      const notes = await page.locator('main a.cite').evaluateAll(links => links.map(a => {
        const li = document.getElementById(a.hash.slice(1));
        const toText = li && [...li.querySelectorAll('a.return-cite')].filter(b => b.hash.slice(1) === a.id);
        return !!li && li.matches('.chapter-sources li') && toText.length === 1 &&
          li.querySelectorAll('a[href^="https://"]').length > 0;
      }));
      assert.ok(notes.length && notes.every(Boolean), 'reference links ' + slug);
      const code = prefixes[slug.split('/')[0]] + slug.split('/')[1].slice(0, 2);
      const locale = lang === 'zh' ? 0 : 1;
      const expectedReadings = readings.filter(r => r.questions[code]).map(r => [
        r.url, r.label[locale], r.questions[code][locale], true
      ]);
      const readingLinks = await page.locator('main .chapter-sources ul a.further-link')
        .evaluateAll(items => items.map(a => {
          const br = a.nextElementSibling;
          return [a.getAttribute('href'), a.textContent.split(' · ').pop(),
            br?.tagName === 'BR' && br.nextSibling?.textContent, a.getBoundingClientRect().height >= 44];
        }));
      assert.deepEqual(readingLinks.sort(), expectedReadings.sort(), lang + '/' + slug + ' reading list');
      const checks = page.locator('main .chapter-sources details.source-check');
      // A single paragraph can ask two questions about one study. Another
      // paragraph can cite it again. Match questions to works and links to visits.
      const questions = evidence.filter(r => r.id.split('.')[0] === code);
      const actual = await checks.evaluateAll(items => items.map(item => ({
        pair: [item.querySelector('summary').textContent, item.querySelector('p').firstChild.textContent.trim()],
        urls: [...item.closest('li').querySelectorAll('a[href^="https://"]')].map(a => a.getAttribute('href'))
      })));
      assert.deepEqual(actual.map(a => a.pair).sort(), questions.map(q => q.reader[lang]).sort(), slug);
      for (const row of questions) {
        assert.ok(actual.some(a => a.urls.includes(row.url) &&
          a.pair.every((text, i) => text === row.reader[lang][i])), lang + ' ' + row.id);
      }
      assert.equal(await page.locator('main .chapter-sources a.return-cite').count(), notes.length, slug);
      if (code === 'L03') {
        const study = page.locator('.chapter-sources li').filter({has: page.locator('a[href*="Gross_JPSP_1998"]')});
        assert.equal(await study.locator('.return-cite').count(), 1);
        assert.equal(await study.locator('.source-check').count(), 2);
      }
      if (code === 'N03') {
        const study = page.locator('.chapter-sources li').filter({has: page.locator('a[href*="Feistel_and_Wagner"]')});
        assert.equal(await study.locator('.return-cite').count(), 1);
        const note = study.locator('.source-check');
        assert.equal(await note.evaluate(el => el.open), false);
        assert.match(await note.innerText(), /16,675/);
        assert.doesNotMatch(await note.innerText(), /3[.]65|200 × 0[.]05/);
        await note.locator('summary').click();
        assert.match(await note.innerText(), /16,671[.]35.*3[.]65.*200 × 0[.]05 = 10/s);
        await note.locator('summary').click();
      }
      assert.equal(await checks.locator('p:visible').count(), 0, slug);
      if (slug.startsWith('society/01-')) {
        const sample = page.locator('main details').filter({
          has: page.locator('summary').filter({hasText:/翻到研究样本一节|Check the sample description/})
        });
        assert.match(await sample.textContent(), /12,093/);
        assert.equal(await sample.locator('a.cite').count(),2);
        assert.equal(await sample.locator('a.cite').first().isVisible(),false);
        await sample.locator('summary').click();
        const citation = sample.locator('a.cite').nth(1);
        const returning = await citation.getAttribute('id');
        await citation.click();
        await page.locator('.chapter-sources li:target a[href="#'+returning+'"]').click();
        assert.ok(await page.locator('main details[open] a.cite:target').isVisible());
        await sample.locator('summary').click();
      }
      if (slug.startsWith('math/13-')) {
        // The same history source appears beside two different paragraphs.
        const source = page.locator('.chapter-sources li').filter({has: page.locator('a.return-cite:nth-of-type(3)')}).first();
        const backs = source.locator('a.return-cite');
        assert.equal(await backs.count(), 2);
        for (const back of await backs.all()) {
          const id = (await back.getAttribute('href')).slice(1);
          const cite = page.locator('main a.cite#' + id);
          await cite.click();
          assert.equal(await page.locator('main li:target').getAttribute('id'), await source.getAttribute('id'));
          await back.click();
          assert.equal(await page.locator('main a.cite:target').getAttribute('id'), id);
          await page.waitForFunction(id => {
            const r = document.getElementById(id).getBoundingClientRect();
            return r.y > 40 && r.bottom < window.innerHeight;
          }, id);
        }
      }
      const bySummary = pattern => page.locator('main details').filter({
        has: page.locator('summary').filter({hasText: pattern})
      });
      if (slug.includes('/05-')) {
        const math = slug.startsWith('math/');
        const key = bySummary(math ? /用三种办法回想|Compare the three ways/ :
                                    /按题号核对，找回缺的条件|^Check by number$/);
        const answers = key.locator(math ? 'tbody tr' : 'ol > li > a');
        assert.equal(await answers.count(), 5, slug);
        assert.equal(await answers.first().isVisible(), false, slug);
        if (!math) {
          const criteria = page.locator('main h3').filter({hasText: /掌握标准|Mastery criteria/});
          const standard = criteria.locator('xpath=following-sibling::*[1]');
          assert.equal(await standard.evaluate(el => el.tagName), 'P', slug);
          assert.ok(await standard.isVisible(), slug);
        }
        await key.locator('summary').click();
        assert.ok(await answers.last().isVisible(), slug);
        await key.locator('summary').click();
      }
      if (slug.startsWith('math/05-') || slug.startsWith('math/14-')) {
        const short = slug.startsWith('math/05-');
        const id = lang === 'en' ? 'comprehensive-self-check' :
          (short ? '综合自查' : '七个问题测完整条路径');
        const stage = page.locator(`main h3[id="${id}"] ~ details`).first();
        assert.equal(await stage.count(), 1, slug);
        assert.equal(await stage.evaluate(el => el.open), false, slug);
        const answers = stage.locator('ol > li');
        const count = short ? 5 : 7;
        assert.equal(await answers.count(), count, slug);
        for (let i = 0; i < count; i++) {
          assert.equal(await answers.nth(i).isVisible(), false, slug);
        }
        await stage.locator('summary').click();
        for (let i = 0; i < count; i++) {
          assert.ok(await answers.nth(i).isVisible(), slug);
        }
      }
      if (!slug.startsWith('math/') && /\/0[59]-/.test(slug)) {
        const stage = bySummary(/^(核对与补救|Check and return)$/);
        assert.equal(await stage.count(), 1, slug);
        assert.equal(await stage.evaluate(el => el.open), false, slug);
        await stage.locator('summary').click();
        const entries = stage.locator('ul > li');
        const n = slug.includes('/05-') ? 4 : 8;
        assert.equal(await entries.count(), n, slug);
        const chapters = await entries.evaluateAll(rows =>
          rows.map(row => row.querySelector('a').getAttribute('href').slice(0, 2)));
        assert.deepEqual(chapters, Array.from({length:n}, (_, i) => '0' + (i + 1)), slug);
        assert.ok(await entries.last().isVisible(), slug);
        if (slug.startsWith('craft/09-')) {
          const detail = entries.last();
          assert.ok(await detail.locator('a[href="08-tools-and-ai.html#chart-check"]').isVisible());
          assert.ok(await detail.locator('a[href="../learning_path.html#second-site"]').isVisible());
        }
      }
      const cases = {
        'society/01': [[/核对四种安排|Check all four plans/, /10 . 3 = 13/],
                       [/第二种工具|The second tool/, /6 . 6 = 12/],
                       [/查两行里能同时做的事|Check which jobs can overlap/, /6 [+] 11 = 17/],
                       [/分别从上周和今天|Count from last week/, /58 − 52 = 6.*18 − 8 = 10/s]],
        'society/02': [[/核对三个标价|Check the three prices/, /9 − 4 = 5/],
                       [/查两条改价记录|Check the price records/, /跳过它|skipping it/],
                       [/分开报价、成交与再花出去|Separate an offer, a trade/, /以物换物|Direct barter/]],
        'society/03': [[/比较三份时间表|Compare the three schedules/, /12 . 20 = 32/],
                       [/查最后十元的用处|Check the last ten yuan/, /100 − 90 = 10/],
                       [/拿两份算法|Check both calculations against the paper/, /150%.*60%.*105%.*96[.]3%.*110[.]5%/s],
                       [/核对两人账|Check two people/, /92[.]5%.*12 ÷ 18 = 2\/3.*÷ 3 = 2\/3/s]],
        'society/04': [[/对照两对时间线|Compare both pairs of timelines/, /1 − 0.5 = 0.5/],
                       [/核对甲乙各自留下的东西|Check what each person keeps/, /12 − 3 = 9/],
                       [/找出原来工具能做到的上限|Find the limit with the old tools/, /10 − 2 − 2 = 6/],
                       [/核对换工具前后的四个点|Check the four points before and after/, /8 [+] 2 = 10.*15 ÷ 10 = 1[.]5.*12 [+] 2 = 14.*12.*9/s]],
        'society/05': [[/核对两份扣分记录|Check the deductions/, /1 分和 3 分|1 and 3 points/],
                       [/算自己这一边的得分|Check your side of the scores/, /2 − 3 = −1/],
                       [/查借还和寻找的次数|Check loans and missing brushes/, /漏登|entries are skipped/],
                       [/读完再回来核对|Check after reading/, /入库单|delivery slip/]],
        'society/06': [[/另一笔交易能同时发生吗|Could both trades take place/, /铸币.*1646|coins.*1646/s],
                       [/把两种经过和实物记录对照|Check the two stories against the records/, /3100.*1646.*1971/s]],
        'society/07': [[/核对播音稿的时间|Check the script’s timestamp/, /七点半|7:30/],
                       [/核对两组改期记录|Check the two league records/, /10\/19.*50\/55/s]],
        'society/08': [[/核对两组申请|Check the two groups of applications/, /4 [+] 6 = 10/],
                       [/核对三家店的缺口|Check the three shortfalls/, /9[.]5 − 7 = 2[.]5/],
                       [/核对三张还款日历|Check three calendars/, /有两人赶不上|Two miss payment/]],
        'society/09': [[/核对两周的预约表|Check two weeks of bookings/, /6 ÷ 20 = 30%.*2 ÷ 20 = 10%/s],
                       [/两个数各回答了什么|What does each number tell you/, /6 ÷ 8 = 75%.*2 ÷ 2 = 100%/s],
                       [/核对是谁改变了下一轮规则|Check who changes the next rule/, /考试周|exam week/],
                       [/用同一份借还记录试两次|Try two histories against the same records/, /8 − 6 = 2.*8 − 6 = 2/s]],
        'nature/01': [[/核对第四分钟的两种可能|Check two possible fourth minutes/, /八加一减零|eight plus one minus zero/],
                      [/展开计算，找出你的初始水量|Check your starting volume/, /10 [+] 5 = 15.*10 [+] 10 = 20/s],
                      [/核对两次的差额|Check the differences/, /22.5 − 15 = 7.5.*35 − 20 = 15/s]],
        'nature/02': [[/只拆墙够吗|Is removing the wall enough/, /一半.*六次|half chance.*Six tails/s],
                      [/核对撤掉气味后的选择|Check choices after scent removal/, /第七次|seventh visit/]],
        'nature/03': [[/核对最后升温的是多少水|Check how much water warms up/, /50 [+] 50 = 100.*3,340 ÷ 420 ≈ 8/s],
                      [/查一查结论会不会跟着近似值变|Check whether the estimate matters/, /16,700.*25.*16,650.*25.*(?:误差范围|error bounds)/s],
                      [/核对底座在哪一边|Check which side the base is on/, /60 − 15 = 45.*45 [+] 15 = 60/s]],
        'nature/05': [[/核对两种林地算法|Check both woodland calculations/, /12 − 4 − 6 − 1 = 1.*1 − 5 = −4.*3 − 7 = −4/s],
                      [/核对两项改变合在一起的结果|Check the two changes together/, /1 [+] 1 [+] 2 = 4.*2 × 3 = 6.*(?:十一倍|eleven times)/s]],
        'nature/06': [[/核对尺子的两个端点|Check the ruler endpoints/, /11 − 2 = 9/]],
        'nature/07': [[/核对图中的两块灰色|Check the two grey squares/, /128/],
                      [/核对接下来三次行程|Check the next three trips/, /2 [+] 0 [+] 2 = 4/],
                      [/用新记录复查改过的预测|Check the revised forecast on fresh trips/, /3 × 1 = 3.*3 × 2 = 6.*3 × 3 = 9/]],
        'nature/09': [[/核对座位和连线|Check seats and edges/, /98 ÷ 2 = 49.*5 × 5 [+] 6 × 4 = 49/s]],
        'nature/08': [[/核对来回两趟|Check both trips/, /7 − 2 = 5.*5 − 2 = 3/s],
                      [/核对只减一的规则|Check the one-point rule/, /5 − 1 = 4.*6 − 1 = 5/s]],
        'math/01': [[/用四张卡试|Try one scoring rule/, /正正|HH/],
                    [/哪一步能管住|Which step covers/, /绝对值|Absolute values/],
                    [/换条路，用三次|Cross-check by expanding/, /交叉项|cross term/],
                    [/从平均数找|Find a ceiling from/, /5[.]69%/],
                    [/核对四百次|Check four hundred/, /6,400.*250,000/s],
                    [/不用恰好碰线|Find a bound even when/, /101.*19.*21/s],
                    [/核对新规则，找出|Test the rule and find/, /奇数次|odd number/],
                    [/核对开头的 5[.]69|Check the earlier 5[.]69/, /0[.]003925%/]],
        'math/14': [[/核对第一次超过的轮次|Check the first round in the lead/, /16[、, ]+32[、, ]+64/],
                    [/核对第 6 秒末的两个判断|Check both comparisons at six/, /36.*43.*36.*12[.]1.*13[.]1/s],
                    [/核对一份按两段|Check one log with two/, /200.*400/s],
                    [/核对一份连续加速的行程|Check a trip with steady acceleration/, /400/],
                    [/用最后一分钟检查模拟回答|Check the reply against the last minute/, /380.*300/s],
                    [/试着增加一次读数|Try one more reading/, /75.*25/s],
                    [/换一种末速|Can the finish speed change again/, /125.*300.*200.*125/s],
                    [/你定过线的速率|Choose a finish speed/, /68[.]75.*56[.]25.*900/s],
                    [/把分段点挪到|Move the join/, /27[.]5.*90.*117[.]5.*125/s]],
        'math/13': [[/核对一分钟和半分钟|Check the one-minute and half-minute/, /26.*38.*58.*29.*70.*35.*1\.2/s],
                    [/核对最少要分几段|Check the minimum count/, /240.*241/s],
                    [/追问一步，为什么换一个原函数|Why does any antiderivative/, /表一直指零.*终点不连续|before the endpoint.*reads zero.*Jumping to 5 there breaks continuity/s],
                    [/卡住时想起哪一章|A hint from the last chapter/, /平方|quadratic/],
                    [/从流速倒推|Work back from the rate/, /14.*15.*13[.]5/s]],
        'math/12': [[/核对四个间隔|Check the calculations and units/, /6[.]001.*5[.]9/s],
                    [/看看纸带怎样拼|Join the pieces/, /0[.]61/],
                    [/从 4 秒的两次读数|Check the two readings at 4 seconds/, /16.*8.*10/s],
                    [/核对误差|Check the error and tighten/, /6[.]005.*5[.]995/],
                    [/三次都用距离|Compare three rates/, /0 ÷ 0[.]2 = 0.*0[.]1 = −1.*0[.]1 = 1/s]],
        'math/02': [[/用死亡记录算完|Try the death records/, /47,667.*48,000.*384,000.*11,880.*47,520/s],
                    [/把两张地图放在一起|Compare the two maps/, /22.*22.*44.*(?:第十二户|twelfth family)/s],
                    [/在数轴上量两段距离|Measure the gaps/, /70[.]5 − 65[.]5 = 5.*69[.]5 − 66[.]7 = 2[.]8/s],
                    [/核对图注|Check the caption/, /317 [+] 611 = 928.*205/s],
                    [/只凭平均分和最高分|How many books can you order from the mean/, /350.*72.*62.*80.*40.*60/s],
                    [/核对人数，再看每个分数|Check the counts and distances/, /2,?100.*350/s],
                    [/怎样想出这样巧的|How could you invent two sets/, /225.*75/s],
                    [/把三个数翻过去|Check the reflection/, /675/],
                    [/用两个端点检查|Test both endpoints/, /70.*65.*85/s],
                    [/把两份新名单的账|Check the two new lists/, /725.*2,?150/s],
                    [/核对两种人群|Compare the two populations/, /98,010/],
                    [/补齐两种可能的记录|Complete two possible records/, /90%/],
                    [/把已经等过的时间|Add up the time already/, /92.*84.*108.*132/s],
                    [/拿一份新记录|Test your earlier judgment/, /12 \+ 8 × 9 = 84/]],
        'math/11': [[/试一张差得挺远|Try a fairly wide/, /39[.]5.*35[.]5.*37[.]5/s],
                    [/把两段能接受|Draw both acceptable/, /31[.]5.*39[.]5.*19.*20.*33[.]2.*2[.]2.*2[.]3/s],
                    [/比较两次降温预报|Compare two cooling/, /20.*25/s],
                    [/核对中间那次读数|Check what the middle reading/, /34[.]14.*34[.]6.*35[.]1/s],
                    [/核对新票|Check a new receipt/, /21.*23/s]],
        'math/10': [[/先试两种减速时机|Try braking early and late/, /12[.]5.*17[.]5/s],
                    [/从要走的距离倒推|Work back from the distance/, /9[.]25.*6[.]75.*21/s],
                    [/翻看半秒|Turn over the half-second/, /8[.]75.*7[.]5.*8[.]1.*8[.]2/s],
                    [/核对精确根|Check the exact roots/, /1[.]205.*0[.]0232/s],
                    [/检查两份读数范围|Compare possible readings/, /0[.]935.*0[.]94.*0[.]065/s],
                    [/核对两种桥拱|Check the two arch/, /0[.]875.*0[.]93/s]],
        'math/09': [[/两个“并非”|what each “not” covers/, /四盏都亮.*四盏都没亮|all four on.*all four dark/is],
                    [/提示$|different approach/, /因数|divisor/],
                    [/核对一种找数的办法|Check one way to choose a number/, /1681.*41/s],
                    [/对照三次划掉的行|Compare the rows you crossed out/, /第三行|Row three/],
                    [/把记录、前提|Line up the records/, /前提.*D 待查|premises.*D still to check/s],
                    [/核对反例，再证明|Check the counterexamples/, /12.*7.*5/s]],
        'math/08': [[/接上第六章|sine and cosine past/, /150/],
                    [/把商乘回去|Multiply back/, /0 ÷ 1.*1 ÷ 0.*180°.*270°.*90°/s],
                    [/取走一块|missing cube/, /最高处|height/],
                    [/换一个缺口|gap somewhere else/, /2.*(?:四格图|four cells)/s]],
        'math/07': [[/正方形的四个角|Look at the corners/, /314.*157.200.*628.*157.50.*3[.]14/s],
                    [/数轴上量两段|Compare distances/, /0[.]0000001.*0[.]0000002.*354[.]9999977/s],
                    [/面积差能任意小|Why does the gap shrink/, /(?:四个直径|four diameters).*(?:半边|half a side)/s],
                    [/追查 62[.]8|Trace the calculation/, /314.*31[.]4.*62[.]8.*3,141[.]6/s],
                    [/核对墨迹|Check the inked area/, /3[.]5.*n/s],
                    [/用哪一点检验|Which point can test/, /OA.*OB.*OC.*D.*OD.*OA/s]],
        'math/06': [[/只想到把长和宽|What if all I can think of is adding/, /三个面积|three areas/],
                    [/用上一章的相似|Can similarity give/, /3.*5/s],
                    [/拿两张记录单|Test two measurement slips/, /49[.]6.*50[.]1.*49[.]95.*50[.]05.*50[.]01/s],
                    [/追查两个 10|Trace the two tens/, /锐角.*直角.*划掉|acute.*right angle.*cross it out/s]],
        'math/05': [[/检查有没有漏掉一个顶点|Check for a missing vertex/, /OP.*PX.*PY.*SSA/s],
                    [/先看一次答题|Count responses and check/, /165.*151.*88.*38[.]2/s],
                    [/把没做对的题|Mark the misses/, /46.*41/s],
                    [/每次只挪一个记号|Move one mark/, /10.*12.*13.*14.*1.*5/s],
                    [/核对两次退距|Check the two setbacks/, /22/]],
        'math/04': [[/看看怎样把一段距离|Move a length along/, /4.*8.*9.*10/s],
                    [/哪一次核对能查出|Which check catches/, /2 × 3.*3 × 2.*2 × 5.*10/s],
                    [/两张短尺|two short scales/, /4 × 5 ÷ 10.*2 × 10.*20.*6 × 5.*30/s],
                    [/用相邻两期的余额检查|Check two consecutive balances/, /194[.]87.*214[.]36/s]],
        'math/03': [[/把每百人的速度|Go from the rate per hundred/, /2 × 8.*16.*600/s],
                    [/看两段浮萍|Compare two ponds/, /47 ÷ 256.*18[.]4%.*50%.*67%.*41%.*50%/s],
                    [/核对每天新增的量|Check the daily gains/, /133[.]1.*136.*2[.]9/],
                    [/拿自己的规则来比|Compare your rule with this one/, /1[.]5.*50%.*1\/3/s],
                    [/核对第二种走法|Check a second rule/, /1[.]875.*1\/6/s],
                    [/逐天比较|Compare the scores day by day/, /10%/]],
        'philosophy/06': [[/核对两份记录和一个取舍|Check two records and a tradeoff/, /工资|wages/]],
        'philosophy/04': [[/核对这次抽谁更容易|Check who is likelier now/, /8\/11/]],
        'philosophy/02': [[/拿两张名单试一遍|Try two pairs of lists/, /两张名单上的人就完全相同|lists have precisely the same people/],
                          [/看一份出版日程|Check one schedule/, /(?:八点.*九点.*结论却错|eight.*nine.*conclusion is false)/s],
                          [/查一查漏掉的名字|Check the missing name/, /名单印好后入队|day after printing/]],
        'philosophy/01': [[/核对两种承诺|Check both promises/, /12 ÷ 3 = 4.*9 ÷ 3 = 3/s]],
        'philosophy/05': [[/核对两份预报各能帮你做什么|Check what each forecast can tell you/, /4\/5 = 80%.*1\/5 = 20%/s],
                          [/核对他记住了什么|Check recall against performance/, /软件|software/]],
        'philosophy/07': [[/核对每条路上的人数和币数|Check the players and totals on each path/, /÷ 4 = 7[.]5.*÷ 2 = 15/s],
                          [/把八张卡按第一次出现正面分堆|Sort eight cards by the first head/, /12 ÷ 8 = 1[.]5.*8 ÷ 16 = 0[.]5/s],
                          [/对照两张相邻的账|Compare two neighboring cases/, /9[.]6.*11[.]9/s],
                          [/只剩八张签时|Check four plans with eight/, /7[.]75.*5[.]25.*330 ÷ 64.*5[.]16/s]],
        'philosophy/08': [[/对照两次推迟通知|Compare two delayed notices/, /8:55.*8:56/s],
                          [/试着推翻两个猜测|Try to overturn two guesses/, /缺页|missing page/]],
        'philosophy/09': [[/核对一次没有提醒的判断|Check a judgment without hints/, /珀金斯|Perkins/],
                          [/看看哪条消息真的改变了决定|Which answer changes the decision/, /周三下午|Wednesday afternoons/]],
        'life/01': [[/核对三排点|Check the three rows/, /30 [+] 12 = 42/],
                    [/核对提问总数|Check the total and the two errors/, /1 [+] 5 = 6/]],
        'life/04': [[/把长传和短传拆开核对|Check long and short passes/, /3 ÷ 25 = 12%.*3 ÷ 5 = 60%/s],
                    [/核对第三张图的时间线|Check the third drawing/, /周六|Saturday/]],
        'craft/01': [[/把两轮记录摆在一起|Compare the two rounds/, /十人中的四人|four of ten/],
                     [/把书和那两行字|Match each book to a line/, /17.*71.*17.*71.*17/s],
                     [/到柜台的队伍|Who came to the desk/, /6\/6.*7\/10.*6\/10/s]],
        'craft/02': [[/试试能不能删掉一个词|Can you remove a word/, /蓝色.*捐书.*还书|blue donations.*Returns/s],
                     [/只改一件事|Change one thing and count again/, /分别计时|time them/],
                     [/换成第一次走侧门|Try it with a newcomer/, /只收赠书|Donations only/],
                     [/把两双手|Put both sets of hands/, /查空.*查空.*P7|reads free.*reads free.*P7/s]],
        'craft/07': [[/从交稿时刻倒推|Check the handoffs/, /周二晚.*周一晚.*周一放学|Tuesday evening.*Monday evening.*Monday dismissal/s]],
        'craft/03': [[/核对接班人能做什么|Check what the next cook/, /真锅|real pan/]],
        'life/08': [[/看一张交稿条|Check one handoff as the editor/, /五分钟.*五点五十.*三人.*两人|five minutes.*5:50.*three.*Both/s]],
        'life/03': [[/核对十次会议|Check the ten meetings/, /3 ÷ 3 = 100%.*3 ÷ 4 = 75%/],
                    [/核对报告的署名和提交记录|Check authorship and submission/, /修改记录|edit history/]],
        'life/05': [[/核对两次排练|Check the two rehearsals/, /调座权|Authority stayed/],
                    [/核对两组的进步|Check the gains/, /7 − 4 = 3.*(7 分升到 10 分|7 to 10)/s]],
        'life/07': [[/核对时间和受影响的人|Check the time and the people involved/, /九点十二分|9:12/],
                    [/核对两个早晨的记录|Check the two mornings/, /4 − 1 = 3/]],
        'craft/09': [[/核对广播站的交接卡|Check the radio handoff card/, /15 − 12 = 3/]],
        'craft/05': [[/拿一张交班条来比|Compare a handoff note/, /一分钟.*两分钟|one minute.*two-minute/is]],
        'craft/08': [[/拿两个方案来试|Try two proposals/, /已为你留好|Reserved for you/],
                     [/走一遍周六的交接|Walk through Saturday/, /P7.*R17/s],
                     [/试着只添一个核对动作|Add one check/, /R18/],
                     [/核对两种署名下的记录|Check the two labels/, /4 ÷ 8.*2 ÷ 4/]]
      };
      if (slug.startsWith('math/04-')) {
        // mdBook emits an additional image inside .img-wrapper for zoom.
        const paper = page.locator('main .checkbox-label > img[src$="/slide-strips.svg"]');
        const worked = page.locator('main .checkbox-label > img[src$="/log-scale.svg"]');
        assert.equal(await worked.count(), 1);
        assert.ok(await paper.isVisible());
        assert.equal(await worked.isVisible(), false);
        await paper.evaluate(el => el.decode());
        assert.ok((await paper.boundingBox()).width <= page.viewportSize().width);
      }
      if (slug.startsWith('math/12-')) {
        const pieces = page.locator('main .checkbox-label > img[src$="/square-step.svg"]');
        assert.equal(await pieces.count(), 1);
        assert.equal(await pieces.isVisible(), false);
        const graph = page.locator('main h3').filter({hasText: /路程图上|on the distance graph/});
        assert.equal(await graph.count(), 1);
        for (const title of await page.locator('main h3').allTextContents()) {
          assert.doesNotMatch(title, /\b6\b/);
        }
        const practiceTable = page.locator('main table').filter({hasText: '9.006001'});
        assert.equal(await practiceTable.count(), 1);
        assert.equal(await practiceTable.isVisible(), false);
        const worked = bySummary(/核对两行读数|Check both rows/);
        const numbers = worked.locator('tbody');
        const derivation = bySummary(/核对推导和条件|Derivation and assumptions/);
        const assumption = derivation.locator('p').last();
        assert.equal(await numbers.isVisible(), false);
        assert.equal(await assumption.isVisible(), false);
        await worked.locator('summary').click();
        assert.ok(await numbers.isVisible());
        assert.match(await numbers.innerText(), /20[.]2005.*20[.]020005/s);
        assert.equal(await assumption.isVisible(), false);
        await derivation.locator('summary').click();
        assert.ok(await assumption.isVisible());
        assert.match(await assumption.innerText(), /9[.]8/);
        const cancel = bySummary(/检查约分那一步|Check the cancellation/);
        assert.equal(await cancel.locator('p').isVisible(), false);
        await cancel.locator('summary').click();
        assert.ok(await cancel.locator('p').isVisible());
      }
      for (const [label, check] of cases[slug.split('-')[0]] || []) {
        const button = page.locator('main details > summary').filter({hasText: label});
        const block = button.locator('..');
        assert.equal(await block.evaluate(el => el.open), false, slug);
        assert.equal(await block.locator('p').first().isVisible(), false, slug);
        await button.click();
        assert.ok(await block.locator('p').first().isVisible(), slug);
        assert.match(await block.innerText(), check);
      }
      if (slug.startsWith('craft/09-')) {
        const trials = page.locator('main table').filter({hasText: /事先预计的难点|Predicted difficulty/});
        assert.equal(await trials.locator('thead th').count(), 6);
        assert.equal(await trials.locator('tbody tr').count(), 2);
        assert.ok(await trials.isVisible());
      }
      if (slug.startsWith('craft/07-') || slug.startsWith('life/08-')) {
        const timing = slug.startsWith('craft/');
        const example = page.locator('main details').filter({
          hasText: timing ? /核对交稿时间|Check the finish time/ : /核对值班群里的答复|Check the shift chat reply/
        });
        assert.equal(await example.count(), 1, slug);
        assert.equal(await example.evaluate(el => el.open), false, slug);
        await example.locator('summary').click();
        assert.ok(await example.locator('p').first().isVisible(), slug);
        assert.match(await example.innerText(), timing ? /8 \+ 4 = 12.*8 \+ 7 = 15/ : /收钱还缺人|still need someone to collect fees/);
      }
      if (slug.startsWith('craft/07-')) {
        const relay = page.locator('main details').filter({hasText: /核对排练时间|Check the rehearsal time/});
        assert.equal(await relay.evaluate(el => el.open), false);
        await relay.locator('summary').click();
        assert.match(await relay.innerText(), /12 [+] 1 − 10 = 3/);
      }
      if (slug.startsWith('philosophy/09-')) {
        const reply = page.locator('main details').filter({hasText: /核对给馆长的回信|Check the reply to the librarian/});
        assert.equal(await reply.count(), 1, slug);
        const answer = reply.locator('p').first();
        assert.equal(await answer.isVisible(), false, slug);
        await reply.locator('summary').click();
        assert.ok(await answer.isVisible(), slug);
        assert.match(await reply.innerText(), /18 ÷ 20 = 90%.*24 ÷ 30 = 80%.*10 ÷ 4 = 2[.]5.*25/s);
      }
      if (/^nature\/0[49]-/.test(slug)) {
        const photo = slug.startsWith('nature/04-');
        const example = page.locator('main details').filter({
          hasText: photo ? /核对照片背后的拷贝数|Check the copies behind the photo/
                         : /核对花园记录|Check the garden records/
        });
        assert.equal(await example.count(), 1, slug);
        const answer = example.locator('p').first();
        assert.equal(await answer.isVisible(), false, slug);
        await example.locator('summary').click();
        assert.ok(await answer.isVisible(), slug);
        assert.match(await example.innerText(), photo ? /3\/8.*6\/8/ : /8 ÷ 20 = 40%/);
        if (!photo) assert.match(await example.innerText(), /2 × 6 \+ 2 × 2 = 16/);
      }
      if (/^philosophy\/0[36]-/.test(slug)) {
        const trials = slug.startsWith('philosophy/03-') ? [
          [/核对两种预期和实际结果|Check both expectations against the result/, /38[.]67.*116 ÷ 2 = 58.*38[.]5.*58[.]5.*40/s],
          [/核对两份全校名单|Check two school lists/, /400 − 80 = 320.*80 ÷ 500 = 16%/s],
          [/核对两只钟|Check the two clocks/, /平均等待时间|average wait/],
          [/核对两叠报告|Check the two sets of reports/, /160 ÷ 200 = 80%/]
        ] : [[/核对谁有机会先预约|Check who can book first/, /抽签|drawing lots/]];
        for (const [label, result] of trials) {
          const block = page.locator('main details').filter({hasText: label});
          assert.equal(await block.evaluate(el => el.open), false);
          await block.locator('summary').click();
          assert.match(await block.innerText(), result);
        }
      }
      if (slug.startsWith('philosophy/04-')) {
        const sale = page.locator('main details').filter({hasText: /核对估价和成交价|Check estimates against the sale/});
        const answer = sale.locator('p').first();
        assert.equal(await answer.isVisible(), false, slug);
        await sale.locator('summary').click();
        assert.ok(await answer.isVisible(), slug);
        assert.match(await answer.innerText(), /750 − 680 = 70/);
      }
      if (slug.startsWith('nature/07-')) {
        // Check the encoded drawing. This does not measure the display or the viewer.
        for (const [name, expected] of [['surround', [37,128,128,238]], ['common', [174,128,128,174]]]) {
          const diagram = page.locator('main .checkbox-label > img[src$="grey-' + name + '.svg"]');
          await diagram.waitFor({state: 'visible'});
          const pixels = await diagram.evaluate(async image => {
            await image.decode();
            const canvas = document.createElement('canvas');
            canvas.width = image.naturalWidth;
            canvas.height = image.naturalHeight;
            const context = canvas.getContext('2d');
            context.drawImage(image,0,0);
            return [32,160,480,608].map(x => Array.from(context.getImageData(x,128,1,1).data));
          });
          assert.deepEqual(pixels, expected.map(v => [v,v,v,255]), slug + ' ' + name);
          assert.ok(await diagram.evaluate(i => i.alt && i.getBoundingClientRect().width <= innerWidth), slug);
        }
      }
      if (slug.startsWith('nature/05-')) {
        const graph = page.locator('main .mermaid svg');
        await graph.waitFor({state: 'visible'});
        assert.equal(await graph.locator('g.node').count(), 4, slug);
        assert.equal(await graph.locator('g.edgeLabel').count(), 5, slug);
        assert.ok(await graph.evaluate(el => el.getBoundingClientRect().width <= window.innerWidth), slug);
      }
      if (slug.startsWith('nature/06-')) {
        const gap = page.locator('main details').filter({hasText: /核对顶面的两个角|Check both corners/});
        // mdBook places the zoom copy inside .img-wrapper.
        const tile = gap.locator('img[src$="domino-gap.svg"]:not(.img-wrapper img)');
        assert.equal(await tile.count(), 1, slug);
        assert.equal(await tile.isVisible(), false);
        await gap.locator('summary').click();
        await tile.evaluate(img => img.decode());
        assert.ok(await tile.isVisible());
        assert.ok(await tile.evaluate(img => img.naturalWidth && img.alt &&
          img.getBoundingClientRect().right <= window.innerWidth), slug);
        assert.match(await gap.innerText(), /B 点却有 2 厘米|2 cm at B/);
        const speed = page.locator('main details').filter({hasText: /核对放大后的速度|Check the scaled speed/});
        assert.equal(await speed.count(), 1);
        assert.equal(await speed.evaluate(el => el.open), false);
        await speed.locator('summary').click();
        assert.ok(await speed.locator('.katex').last().isVisible());
        assert.match(await speed.innerText(), /每秒 1 米|1 metre per second/);
      }
      if (slug.startsWith('nature/02-')) {
        const loop = page.locator('main details').filter({hasText: /核对环路的位置|Check the position of the loop/});
        assert.equal(await loop.count(), 1);
        const answer = loop.locator('p').first();
        assert.equal(await answer.isVisible(), false);
        await loop.locator('summary').click();
        assert.ok(await answer.isVisible());
        assert.match(await answer.innerText(), /不到 12 小时.*约 30 厘米|about 30 cm in under 12 hours/);
        assert.doesNotMatch(await answer.innerText(), /超过 30 厘米|more than 30 cm|全部死亡|all died/);
        const original = page.locator('main .chapter-sources a[href$="uniquecasecircuno12schn.pdf#page=12"]');
        assert.equal(await original.count(), 1);
        const citation = original.locator('..');
        assert.equal(await citation.locator('a[href*="eurekamag.com"]').count(), 1);
        assert.match(await citation.textContent(), /大于号|greater-than sign/);
        assert.match(await answer.innerText(), /不能排除循迹|cannot rule out trail following/);
      }
      if (slug.startsWith('society/07-')) {
        const library = page.locator('main details').filter({hasText: /核对图书馆的三条消息|Check the three library reports/});
        assert.equal(await library.count(), 1);
        const answer = library.locator('p').first();
        assert.equal(await answer.isVisible(), false);
        await library.locator('summary').click();
        assert.ok(await answer.isVisible());
        assert.match(await answer.innerText(), /共用一份记录|share one record/);
        assert.match(await answer.innerText(), /从入口刷卡进馆|entrance log/);
      }
      if (slug.startsWith('craft/08-')) {
        const caption = bySummary(/^(逐句核对|Check each sentence)$/);
        assert.equal(await caption.count(), 1);
        assert.equal(await caption.locator('p').first().isVisible(), false);
        await caption.locator('summary').click();
        assert.match(await caption.innerText(), /两个甲.*还不知道|Two As.*unresolved/s);
      }
      if (slug.startsWith('craft/04-')) {
        const trial = page.locator('main details').filter({hasText: /核对哪次算迁移|Check which trial tests transfer/});
        assert.equal(await trial.evaluate(el => el.open), false);
        await trial.locator('summary').click();
        assert.match(await trial.innerText(), /40%.*30%.*10 (个百分点|percentage points)/);
      }
      if (slug.startsWith('craft/06-')) {
        assert.ok(await page.locator('main a[href="../faq.html#talk-log"]').isVisible());
        const task = page.locator('main #repeat-rows');
        assert.equal(await task.count(), 1);
        const checks = [
          [bySummary(/核对两栏记录|Check the two columns/), 'repeat_rows', '[3, 4]'],
          [bySummary(/核对三种结果|Compare three results/), 'first_alerts', '[3, 5]']
        ];
        for (const [answer, name, result] of checks) {
          const sample = answer.locator('pre code.language-python');
          assert.equal(await sample.isVisible(), false);
          await answer.locator('summary').press('Enter');
          assert.ok(await sample.isVisible());
          assert.ok(await sample.evaluate(el => el.scrollWidth <= el.clientWidth + 1),
            'read both programs without horizontal scrolling');
          assert.ok((await sample.innerText()).includes('def ' + name + '(codes):'));
          assert.ok((await answer.innerText()).includes(result));
        }
      }
      if (slug.startsWith('craft/03-')) {
        assert.ok(await page.locator('main a[href="06-quality-and-taste.html#repeat-rows"]').isVisible());
        const draft = page.locator('main details').filter({hasText: /核对交稿时还剩多少错字|Check the errors left at handoff/});
        assert.equal(await draft.evaluate(el => el.open), false);
        await draft.locator('summary').click();
        assert.ok(await draft.locator('p').first().isVisible(), slug);
        assert.match(await draft.innerText(), /20 − 11 = 9/);
        const racket = page.locator('main details').filter({hasText: /核对球拍归还记录|Check the racket return/});
        assert.equal(await racket.count(), 1);
        assert.equal(await racket.evaluate(el => el.open), false);
        await racket.locator('summary').click();
        assert.match(await racket.innerText(), /A71.*A17/);
        assert.match(await racket.innerText(), /模拟表|mock register/);
        assert.match(await racket.innerText(), /不改任何一条记录|Leave both records unchanged/);
      }
      const first = bySummary(/^(参考要点|Reference points|核对与重试|Check and retry)$/).last();
      assert.equal(await first.evaluate(el => el.open), false, slug);
      await first.locator('summary').click();
      assert.ok(await first.locator('p, li').first().isVisible(), slug);
      if (slug.startsWith('math/12-')) {
        const back = first.locator('a').filter({hasText:/路程图|distance graph/});
        await back.click();
        assert.match(await page.locator('main h3:target').innerText(), /路程图上|on the distance graph/);
      }
      const last = bySummary(/^(核对第二次推理|Check the second attempt)$/);
      assert.equal(await last.count(), 1, slug);
      assert.equal(await last.evaluate(el => el.open), false);
      await last.locator('summary').click();
      assert.ok(await last.locator('p').first().isVisible(), slug);
      if (slug.startsWith('craft/08-')) {
        assert.match(await last.innerText(), /原来的四行|four original rows/);
        assert.doesNotMatch(await last.innerText(), /原来的四笔|original four orders/);
      }
      assert.equal(await page.locator('.katex-error').count(), 0, slug);
      assert.equal(await page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 1),
        false, slug + ' overflows at ' + width);
      if (slug.startsWith('philosophy/02-') || slug.startsWith('nature/08-')) {
        const id = slug.startsWith('nature/') ? 'practice-n6' : 'practice-p2';
        const jump = page.locator('main .chapter-practice a[href$="#' + id + '"]');
        assert.ok(await jump.evaluate(a => a.getBoundingClientRect().height >= 44));
        await jump.click();
        await page.waitForURL(root + lang + '/learning_path.html#' + id);
        const task = page.locator('main details.practice:target');
        await task.locator(':scope > ol').waitFor({state: 'visible'});
        await page.waitForFunction(() => document.querySelectorAll('.map-size:not([hidden])').length === 6);
        const visible = await task.locator(':scope > summary').evaluate(s => {
          const r = s.getBoundingClientRect();
          return r.top >= 50 && r.bottom < innerHeight;
        });
        assert.ok(visible, id + ' outside the viewport after graph layout');
        assert.equal(await task.locator('details.solution ol').isVisible(), false);
        await task.locator('details.solution summary').click();
        const back = task.locator('a[href^="' + slug + '.html"]');
        await back.click();
        await page.waitForURL(root + lang + '/' + slug + '.html*');
      }
    }
    assert.equal(pauses, 222, lang+' reading pauses');
    console.log(width, lang, pauses, 'reading pauses');
  }
  assert.deepEqual(errors, []);
  await page.close();
  console.log(width, 'PASS');
}

server.listen(0, '127.0.0.1', async () => {
  let browser;
  try {
    browser = await chromium.launch({executablePath:process.env.CHROMIUM_EXECUTABLE_PATH});
    if (process.argv.includes('--offline-only')) return await checkOfflineBook(browser);
    await checkPaper(browser);
    await checkTankPaper(browser);
    await checkMagazine(browser);
    if (process.argv.includes('--paper-only')) return;
    await checkOfflineBook(browser);
    for (const width of [390, 1536]) {
      await checkPractice(browser, width);
      await check(browser, 'http://127.0.0.1:' + server.address().port + '/', width);
    }
  } finally {
    await browser?.close();
    server.close();
  }
});
