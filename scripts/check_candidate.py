"""Run after the candidate build. Compare the two editions without touching M1."""
import json
from collections import Counter
from html import unescape
from source_notes import (CODES, binding, extra_notes, index, locate_notes, practice_note,
                          reading_item, split_entry)
from pathlib import Path
from posixpath import dirname, join, normpath
import re
import sys
from urllib.parse import unquote

import yaml

from check_reconstruction import check_chapters, check_cases
from check_teaching import GUIDES
from legacy import ROOT, expected_pages
from passage_map import blocks
from study_map import open_bookmarks
from validate_book import LINK_RE, PART_LABELS, frontmatter_parts, strip_code


def chapters(root, lang):
    return {f.relative_to(root/'src'/lang).as_posix(): f for f in
            (root/'src'/lang).glob('*/[0-9][0-9]-*.md')}


def require(test, message):
    if not test:
        raise ValueError(message)


def main_destinations(page, html):
    """Only reading links, including the practice footer. A TOC entry cannot replace one."""
    body = re.findall(r'<main(?: [^>]*)?>(.*?)</main>', html, re.S)
    require(len(body) == 1, 'missing or repeated main element in '+page)
    return {normpath(join(dirname(page), unquote(url))) for url in
            re.findall(r'<a\b[^>]*?\shref="([^"?#:]+\.html)(?:#[^"]*)?"', body[0])}


def check_old_links(originals, rendered, moves):
    """Each former source → destination needs a reading link between successor pages."""
    def successors(path, anchor=''):
        row = moves.get(path, {})
        route = row.get('routes', {}).get(unquote(anchor))
        if route:
            return frozenset([route.split('#', 1)[0]])
        return frozenset(url.split('#')[0] for url in row.get('targets', [path]))

    checked, counts = set(), Counter()
    for path, text in originals.items():
        source = successors(path[:-3]+'.html')
        for line, block in blocks(text):
            for match in LINK_RE.finditer(strip_code(block)):
                dest, _, anchor = match[1].partition('#')
                if not dest.endswith('.md') or ':' in dest:
                    continue
                page = normpath(join(dirname(path), unquote(dest[:-3])+'.html'))
                target = successors(page, anchor)
                # Distinct anchors which route to different pages stay distinct.
                key = (path, page, target)
                if key in checked:
                    continue
                checked.add(key)
                context = f'{path}:{line} {match[1]}'
                require(source and target and (source | target) <= rendered.keys(),
                        context+' missing successor')
                if source == target and len(target) == 1:
                    counts['same page'] += 1
                    continue
                # A split that shares one page still needs an actual crossing.
                require(any(rendered[p] & (target - {p}) for p in source),
                        f'{context} restore reading link {sorted(source)} → {sorted(target)}')
                counts['linked'] += 1
    return counts


def check_labels(summary):
    headings = summary.splitlines()
    for current, prior in [('# 中文 · 创造路径', '# 中文 · 实践路径'),
                           ('# English · Craft Path', '# English · Practice Path')]:
        require(headings.count(current) == 1 and prior not in headings, 'stale label '+prior)


def check_inventory(lang, old, new, aliases):
    require(len(old) == 54 and len(new) == 59, lang+' chapter counts')
    retired = set(old)-set(new) | {'common-sense/frontier.md'}
    inventory = {lang+'/'+f[:-3]+'.html' for f in retired}
    require(inventory == {k for k in aliases if k.startswith(lang+'/')}, lang+' retired routes')
    return inventory


def check_dependencies(graph):
    visited, active = set(), set()

    def visit(page):
        require(page not in active, 'prerequisite cycle at '+page)
        if page in visited:
            return
        active.add(page)
        for link in graph[page]:
            target = normpath(join(dirname(page), link))
            require(target in graph, 'missing prerequisite '+target)
            visit(target)
        active.remove(page)
        visited.add(page)

    for page in graph:
        visit(page)


def check_review_links(book, lang):
    """A chapter title and its exercise section can share a slug before numbering."""
    base = book/lang
    page = (base/'learning_path.html').read_text()
    start = '阶段复习与补救' if lang == 'zh' else 'stage-review-and-remediation'
    sections = re.split(r'<h3 id="'+start+r'(?:-\d+)?">', page)[1:]
    require(len(sections) == 6, lang+' expected six review sections')
    seen = set()
    for section in sections:
        body = re.split(r'<h[23] ', section, maxsplit=1)[0]
        links = re.findall(r'href="([a-z]+)/(0[59]|14)(-[^"#/]+\.html)#([^"]+)"', body)
        require(len(links) >= 2, lang+' missing review links')
        domain = links[0][0]
        require(domain not in seen, lang+' repeated review path '+domain)
        seen.add(domain)
        for order in ('05', '14' if domain == 'math' else '09'):
            dest = [(slug, anchor) for d, n, slug, anchor in links if (d, n) == (domain, order)]
            require(len(dest) == 1, f'{lang}/{domain}/{order} expected one review link')
            slug, anchor = dest[0]
            path = base/domain/(order+slug)
            heading = re.search(r'<h2 id="'+re.escape(unquote(anchor))+r'">(.+?)</h2>', path.read_text())
            pattern = ('阶段复习|Stage Review' if order == '05' else '综合复习|Comprehensive review')
            require(heading and re.search(pattern, re.sub(r'<[^>]*>', '', heading[1]), re.I),
                    f'{path}#{anchor} must target the exercise heading')


def compact(raw):
    """mdBook inserts newlines between HTML blocks and may re-escape entities."""
    return re.sub(r'>\s+<', '><', unescape(raw))


def card_returns(page):
    """Read the links from the rendered answers, independently of the preprocessor."""
    pairs = set()
    cards = re.split(r'<details class="practice" id="([^"]+)">', page)
    names = cards[1::2]
    require(len(names) == len(set(names)) == 40, 'expected 40 distinct practice cards')
    for anchor, body in zip(names, cards[2::2], strict=True):
        card = body.split('</details>', 1)[0]
        before, sep, answer = card.partition('<details class="solution">')
        require(sep and before.startswith('<summary>') and '<ol>' in before, 'check answer in '+anchor)
        back = re.findall(r'<p>(?:回到正文|Read again) · (.*?)</p>', answer)
        require(len(back) == 1, 'missing or duplicated return from '+anchor)
        destinations = re.findall(r'href="([^"#]+\.html)(?:#[^"]+)?"', back[0])
        require(destinations and len(set(destinations)) == len(destinations), 'bad return from '+anchor)
        pairs.update((target, anchor) for target in destinations)
    return pairs


def check_chapter_exits(built, key, path_page):
    domain, name = key.split('/')
    page = key[:-3]+'.html'
    review = name.startswith('14-' if domain == 'math' else '09-')
    nav = re.findall(r'<nav class="chapter-practice"[^>]*>(.*?)</nav>', built, re.S)
    if domain == 'math' and not review:
        return set()
    require(len(nav) == 1, 'missing or duplicate practice links in '+key)
    links = re.findall(r'href="([^"]+)"', nav[0])
    require(len(links) == len(set(links)) and (('frontier.html' in links) == review),
            'check frontier and duplicates in '+key)
    if domain != 'math':
        headings = re.findall(r'href="\.\./learning_path\.html#(?!practice-)([^"]+)"', nav[0])
        require(len(headings) == 1 and f'<h2 id="{unquote(headings[0])}">' in path_page,
                'check path heading in '+key)
    return {(page, anchor) for anchor in re.findall(r'href="\.\./learning_path\.html#(practice-[^"]+)"', nav[0])}


def check_extra_notes(page, built):
    """Require the ordered questions, their exact sources, and closed disclosures."""
    expected = compact(extra_notes(page, '').strip())
    _, opening, rest = built.partition('<main>')
    main, closing, _ = rest.partition('</main>')
    require(opening and closing, page+' missing main content')
    count = expected.count('class="source-check"')
    require(main.count('class="reader-sources"') == bool(expected)
            and main.count('class="source-check"') == count
            and (not expected or expected in compact(main)),
            page+' check the source questions, their order and links')
    return count


def check_published_notes(html, meta, body):
    """Check the *rendered* two-way links, including many-to-one citations."""
    code = CODES[meta['path']] + f"{meta['order']:02}"
    claims = index()[code]
    text, sep, end = html.partition('<section class="chapter-sources">')
    require(sep and claims, code+' missing sources')
    refs = end.split('</section>', 1)[0]
    notes = re.findall(r'<a class="cite" id="([^"]+)" href="#([^"]+)"', text)
    items = re.findall(r'<li id="(source-[^"]+)">(.*?)</li>', refs, re.S)
    entries = {}
    backward = []
    for target, fragment in items:
        urls = {unescape(link) for link in re.findall(r'href="(https://[^"]+)"', fragment)}
        require(urls and target not in entries, code+' empty or duplicate source')
        entries[target] = urls
        backward.extend((anchor, target) for anchor in
                        re.findall(r'class="return-cite" href="#([^"]+)"', fragment))
    require(len({n for n, _ in notes}) == len(notes) and sorted(notes) == sorted(backward)
            and {t for _, t in notes} == set(entries), code+' incorrect return from source')
    # Count one marker per work per paragraph. Two questions about the same
    # study can share a marker, even if one needs a link to a specific page.
    # Compare in reading order so swapping two intact pairs of links fails too.
    _, by_paragraph = locate_notes(body, meta['lang'], claims)
    groups = {}
    expected = []
    visits = Counter()
    numbers = {}
    for _, rows in sorted(by_paragraph.items()):
        here = set()
        for row in rows:
            work = binding(row, meta['sources'])
            groups.setdefault(work, []).append(row)
            here.add(numbers.setdefault(work, len(numbers) + 1))
        # The reader sees citations in numerical order within a paragraph.
        for number in sorted(here):
            ref = f"source-{meta['lang']}-{code}-{number}"
            visits[ref] += 1
            expected.append((f'{ref}-{visits[ref]}', ref))
    require(notes == expected, code+' check paragraph references and their order')
    lang = ('zh', 'en').index(meta['lang'])
    desired = {}
    for number, (work, rows) in enumerate(groups.items(), 1):
        urls = {r['url'] for r in rows}
        primary = split_entry(work)[1]
        if primary:
            urls.add(primary)
        desired[f"source-{meta['lang']}-{code}-{number}"] = (
            urls, [compact(practice_note(r, lang)) for r in rows])
    seen = {}
    for target, fragment in items:
        checks = re.findall(r'<details class="source-check">.*?</details>', fragment, re.S)
        require(fragment.count('<details') == len(checks) == len(set(checks)),
                code+' open or repeated source check')
        seen[target] = (entries[target], list(map(compact, checks)))
    require(desired == seen, code+' check source questions and answers at their own links')
    require(html.count('class="source-check"') == len(claims), code+' source question count')
    require(len(re.findall(r'<li\b', refs)) == len(meta['sources']), code+' incomplete bibliography')
    further = [reading_item(code, meta['lang'], s) for s in meta['sources'] if s not in groups]
    actual = re.findall(r'<li>(.*?)</li>', refs.partition('</ol>')[2], re.S)
    require(list(map(compact, actual)) == list(map(compact, further)),
            code+' check further reading titles, links and questions')
    return len(notes)


def check_formulas(html, slug):
    """Each visual KaTeX formula also needs a non-hidden mathematical expression."""
    formulas = html.count('class="katex"')
    require(formulas == html.count('class="katex-mathml"><math ') ==
            html.count('<annotation encoding="application/x-tex">') ==
            html.count('class="katex-html" aria-hidden="true"'),
            slug + ' missing MathML or duplicate spoken formula')
    return formulas


def check_bookmarks(page, source, rendered):
    """Compare the opt-in list against unique, reachable IDs in each rendered page."""
    allowed = open_bookmarks(source)
    markers = re.findall(r' data-paired-bookmarks="([^"]*)"', rendered)
    require(len(markers) <= 1, page+' duplicate paired lists')
    paired = markers[0].split() if markers else []
    require(paired == sorted(set(paired)), page+' duplicate or unsorted bookmarks')
    if paired:
        hits = Counter(re.findall(r'<[^>]*\sid="([^"]+)"', rendered))
        live = open_bookmarks(rendered)
        for name in paired:
            require(name in allowed and hits[name] == 1 and live.get(name) == allowed[name],
                    page+' missing or hidden bilingual target '+name)
    return allowed, set(paired)


def check_preview(path, html):
    """Check what can be seen by a reader following a link without running scripts."""
    head = html.split('</head>', 1)[0]
    entries = re.findall(r'<script type="application/ld\+json">(.*?)</script>', head, re.S)
    require(head.count('name="viewport"') == 1, path+' duplicate or missing viewport')
    if path in {'404.html', 'toc.html', 'print.html'}:
        require(not entries and 'name="robots" content="noindex"' in head, path+' indexing')
        return
    require(len(entries) == 1, path+' expected a single resource description')
    data = json.loads(entries[0])
    url = 'https://savechina.github.io/hello-world/' + path
    require(data['url'] == url and f'rel="canonical" href="{url}"' in head
            and f'property="og:url" content="{url}"' in head, path+' preview address')
    for field, key in [('title', 'name'), ('description', 'description')]:
        values = re.findall(r'<meta (?:name|property)="(?:og:|twitter:)?'+field+r'" content="([^"]*)">', head)
        if field == 'title':
            values += re.findall(r'<title>([^<]+)</title>', head)
        require(data[key] and [unescape(s) for s in values] == [data[key]]*3, path+' preview '+field)
    if path == 'index.html':
        topics = {x['alternateName'].lower() for x in data['about']}
        require(data['inLanguage'] == ['zh-CN','en'] and topics == set(PART_LABELS['en'])-{'start'},
                'home must describe the whole bilingual book')
        return
    page = Path(path)
    lang = page.parts[0]
    require(data['inLanguage'] == ('en' if lang == 'en' else 'zh-CN'), path+' preview language')
    if len(page.parts) == 3:
        label = PART_LABELS[lang][page.parent.name].split(' · ')[1]
        topic = label.removesuffix('路径').removesuffix(' Path')
        require(data['about']['name'] == topic, path+' preview topic')
    main = html.split('<main>')[1].split('</main>')[0]
    def visible(text, section):
        plain = unescape(re.sub('<[^>]+>', '', section))
        return ''.join(text.split()) in ''.join(plain.split())
    require(visible(data['description'], main.split('<details')[0]), path+' opening preview')
    if page.name[0].isdigit():
        goals = re.split('<h2 id="(?:你会学到什么|what-you-will-learn)">', main)[1]
        require(data['teaches'] and visible(data['teaches'], goals.split('<h2 ')[0].split('<details')[0]),
                path+' preview should state a visible task')
    if lang == 'zh':
        prose = re.sub('<[^>]+>', '', main)
        require(all(line.count('“') == line.count('”') for line in prose.splitlines()),
                path+' check rendered Chinese quotes')
    return data['description']


def check():
    book = ROOT/'book'
    aliases, direct, fallback = expected_pages(book)
    require(direct == 1380 and fallback == 0, 'frozen section coverage')
    saved = json.loads((ROOT/'legacy.json').read_text())
    summary = (ROOT/'src/SUMMARY.md').read_text()
    check_labels(summary)
    search = next(book.glob('searchindex-*.js')).read_text()
    sets = []
    practice = []
    bookmarks = {}
    previews = set()
    for filename in ('index.html', '404.html', 'toc.html', 'print.html'):
        check_preview(filename, (book/filename).read_text())
    for lang in ('zh', 'en'):
        check_review_links(book, lang)
        original = ROOT/'old/m1/src'
        texts = {p.relative_to(original).as_posix(): p.read_text()
                 for p in (original/lang).rglob('*.md')}
        links = {}
        for file in (ROOT/'src'/lang).rglob('*.md'):
            path = file.relative_to(ROOT/'src').with_suffix('.html').as_posix()
            rendered = (book/path).read_text()
            description = check_preview(path, rendered)
            require(description not in previews, path+' duplicate preview')
            previews.add(description)
            links[path] = main_destinations(path, rendered)
            bookmarks[path] = check_bookmarks(path, file.read_text(), rendered)
        print(lang, 'original reading paths', dict(check_old_links(texts, links, saved)))
        path_page = (book / lang / 'learning_path.html').read_text()
        returns, outgoing = card_returns(path_page), set()
        old = chapters(ROOT/'old/m1',lang)
        new = chapters(ROOT,lang)
        sets.append(set(new))
        inventory = check_inventory(lang, old, new, aliases)
        check_dependencies({name: yaml.safe_load(frontmatter_parts(file.read_text())[0]).get('prerequisites', [])
                            for name, file in new.items()})
        for k in inventory:
            require(k not in search and k[:-5]+'.md' not in summary,k+' indexed')
            require((book/k).read_text()==aliases[k],k+' alias changed')
            original_title = re.search(r'^# (.+)$', texts[k[:-5]+'.md'], re.M)[1]
            require(saved[k]['title'] == original_title, k+' previous title changed')
            if lang=='en':
                def destinations(page):
                    return [v.split('#')[0][3:] for v in saved[page]['routes'].values()]
                require(destinations(k)==destinations('zh/'+k[3:]), k+' section ownership')
                def topics(page):
                    for item in saved[page]['targets']:
                        file, _, fragment = item.partition('#')
                        ids = re.findall(r'<h[23] id="([^"]+)">', (book/file).read_text())
                        yield file[3:], ids.index(fragment) if fragment else None
                require(list(topics(k)) == list(topics('zh/'+k[3:])), k+' translated topic choices')
        pointers = 0
        formulas = 0
        for key, file in new.items():
            text=file.read_text()
            require(summary.count('('+lang+'/'+key+')')==1, key+' TOC count')
            header, body = frontmatter_parts(text)
            meta = yaml.safe_load(header)
            built = (book/lang/key).with_suffix('.html').read_text()
            outgoing.update(check_chapter_exits(built, key, path_page))
            formulas += check_formulas(built, key)
            pointers += check_published_notes(built, meta, body)
            if key.startswith('math/'):
                continue
            require(meta['path']!='common-sense',key+' stale path')
            test = '**换个条件**' if lang=='zh' else '**Try a new case**'
            before, after = text.split(test)
            answer=after.split('</summary>')[1].strip().split('\n')[0]
            require(answer not in before,key+' solution appears before attempt')
            require(text.count('> **停下来想一想**' if lang=='zh' else '> **Stop and Think**')>=2,key+' prompts')
        require(returns == outgoing, f'{lang} chapter/practice mismatch {sorted(returns ^ outgoing)}')
        practice.append(outgoing)
        print(lang, len(outgoing), 'two-way practice links')
        extra = 0
        for slug in [*GUIDES, *(domain+'/frontier' for domain in CODES)]:
            built = (book/lang/(slug+'.html')).read_text()
            formulas += check_formulas(built, slug)
            extra += check_extra_notes(f'{lang}/{slug}.md', built)
        require(formulas > 0, lang+' no formulas rendered')
        print(lang, formulas, 'formulas with MathML')
        print(lang, len(new), 'chapters,', pointers, 'source links,', extra,
              'guide/frontier checks and', len(inventory), 'retired URLs')
    require(sets[0]==sets[1], 'bilingual slug mismatch')
    count = 0
    for path, (first, paired) in bookmarks.items():
        if path.startswith('zh/'):
            other, second = bookmarks['en/'+path[3:]]
            common = {key for key in first if first[key] == other.get(key)}
            require(paired == common == second, 'check shared reading bookmarks '+path)
            count += len(common)
    print(count, 'bilingual bookmarks')
    print(len(previews), 'distinct chapter, guide and frontier previews')
    require(practice[0] == practice[1], 'bilingual exercise destinations differ')
    check_chapters()
    check_cases()
    print('Mapped headings',direct,'topic fallbacks',fallback)


if __name__=='__main__':
    try:
        check()
    except (ValueError, OSError, IndexError, KeyError, StopIteration) as error:
        sys.exit(f'Candidate check failed: {error}')
