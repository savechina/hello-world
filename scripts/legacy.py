"""Build offline, one-hop links from the frozen edition's heading inventory."""
from collections import Counter
from html import escape, unescape
import json
import posixpath
import re

from passages import REFERENCES, ROOT

PUBLISHED = json.loads((REFERENCES / 'published-headings.json').read_text())
ALIASES = json.loads((REFERENCES / 'renamed-headings.json').read_text())


def insert_aliases(path, body):
    for old, heading, _ in ALIASES.get(path, []):
        pattern = '^' + re.escape(heading) + '$'
        anchor = '<a id="' + escape(old) + '"></a>'
        if anchor in body:
            continue
        body, count = re.subn(pattern, lambda m: anchor+'\n\n'+m[0], body, flags=re.M)
        if count != 1:
            raise ValueError(f'{path}: expected one heading for {old}')
    return body


def check_page(html, expected, aliases):
    ids = Counter(re.findall(r'<[^>]+\sid="([^"]+)"', html))
    for key in expected:
        if ids[key] != 1:
            raise ValueError(f'{key}: expected one id, found {ids[key]}')
    for old, new in aliases.items():
        pair = r'<a id="'+re.escape(old)+r'"></a>(?:</p>)?\s*<h[1-6] id="'+re.escape(new)+'"'
        if old not in expected or not re.search(pair, html) or ids[new] != 1:
            raise ValueError(f'{old}: expected adjacent heading {new}')


def restore_published(html, aliases):
    """Use final IDs, including mdBook's numbering for repeated headings.

    Attach each bookmark to the heading itself. Empty paragraphs can move
    the reader away from the text, particularly after a table or diagram.
    """
    for old, new in aliases.items():
        anchor = '<span class="published-heading" id="' + escape(old) + '"></span>'
        heading = r'<h[1-6] id="' + re.escape(new) + r'">'
        if html.count(anchor) == 0:
            html, count = re.subn(heading, lambda m: m[0] + anchor, html)
            if count != 1:
                raise ValueError(f'{old}: expected one heading {new}')
        adjacent = heading + r'(?:<span class="published-heading" id="[^"]+"></span>)*'
        if not re.search(adjacent + re.escape(anchor), html):
            raise ValueError(f'{old}: expected bookmark inside {new}')
    check_page(html, aliases, {})
    return html


def section_routes(old, row, pages, headings):
    """Fail closed when a reviewed fragment or its destination disappears."""
    if set(row['routes']) != set(row['anchors']) or len(row['routes']) != len(row['anchors']):
        raise ValueError(f"Incomplete heading inventory: {old}")
    anchors = {}
    for key, route in row['routes'].items():
        dest, _, fragment = route.partition('#')
        if (dest not in pages or dest.split('/')[0] != old.split('/')[0]
                or not fragment or fragment not in headings(dest)):
            raise ValueError(f"Invalid section: {old}#{key} -> {route}")
        anchors[key] = [posixpath.relpath(dest, posixpath.dirname(old)), fragment]
    return anchors


def expected_pages(book):
    data = json.loads((ROOT / 'legacy.json').read_text(encoding='utf-8'))
    expected = set(re.findall(r'\]\(((?:en|zh)/[^)]+)\.md\)', (ROOT/'src/SUMMARY.md').read_text()))
    pages = {p+'.html' for p in expected}
    if set(data) & pages:
        raise ValueError("Alias would replace a current page")
    direct = fallback = 0
    outputs = {}
    index = {}

    def headings(dest):
        if dest not in index:
            text = (book/dest).read_text(encoding='utf-8')
            index[dest] = set(re.findall(r'<h[1-6] id="([^"]+)"', text))
            if dest.endswith('/learning_path.html'):
                index[dest].update(re.findall(
                    r'<details class="practice" id="(practice-[clnps][1-8])">', text))
        return index[dest]

    for old, row in data.items():
        lang = old.split('/')[0]
        if lang not in ('zh','en') or not re.fullmatch(r'(zh|en)/[a-z-]+/[a-z0-9-]+\.html',old):
            raise ValueError(old)
        targets = row['targets']
        destinations = [item.split('#')[0] for item in targets]
        if not destinations or len(destinations) != len(set(destinations)):
            raise ValueError(f'Invalid chapter choices for {old}')
        first = row['routes'][row['anchors'][0]]
        if '#' in targets[0] and first != targets[0]:
            raise ValueError(f'Former title and primary topic disagree: {old}')
        links = []
        # A merged chapter can now be only one section in a different subject.
        extra = sorted({r.split('#')[0] for r in row['routes'].values()} - set(destinations))
        for address in targets + extra:
            dest, _, fragment = address.partition('#')
            if dest not in pages or not dest.startswith(lang+'/'):
                raise ValueError(f'Invalid target {old} -> {dest}')
            text = (book/dest).read_text(encoding='utf-8')
            if dest == destinations[0]:
                canonical = re.search(r'<link rel="canonical" href="([^"]+)"',text)[1]
            title = re.search(r'<title>(.*?)</title>',text)[1].split(' - Hello World')[0]
            url = posixpath.relpath(dest,posixpath.dirname(old))
            if fragment:
                match = re.search(r'<h[23] id="' + re.escape(fragment) + r'">(.*?)</h[23]>', text)
                if not match:
                    raise ValueError(f'Missing topic for {old}: {address}')
                topic = escape(unescape(re.sub(r'<[^>]+>', '', match[1])))
                url += '#' + fragment
                title = f'{topic}<small>{title}</small>'
            links.append(f'<li><a href="{escape(url)}">{title}</a></li>')
        anchors = section_routes(old, row, pages, headings)
        direct += len(anchors)
        message = '原来的内容移到了这里。你想接着读哪一段？' if lang == 'zh' else 'Where would you like to continue?'
        heading = escape(row['title'])
        more = ('相关章节' if lang == 'zh' else 'Related chapters')
        choices = '<ul>' + ''.join(links[:len(targets)]) + '</ul>'
        if extra:
            choices += f'<h2>{more}</h2><ul>' + ''.join(links[len(targets):]) + '</ul>'
        js = json.dumps(anchors,ensure_ascii=False).replace('<',r'\u003c')
        outputs[old] = f"""<!doctype html>
<html lang="{lang}"><meta charset="utf-8"><meta name="robots" content="noindex">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="canonical" href="{canonical}"><title>{heading}</title>
<style>
body{{font:1.1rem/1.6 system-ui,sans-serif;color:#2c2823;background:#fffdf8}}
main{{margin:7vh auto;padding:0 1rem;max-width:38rem}}
h1{{font:600 1.7rem/1.4 Georgia,serif}} h2{{font-size:1.05rem;margin-top:2rem}}
ul{{list-style:none;padding:0}} li{{border-top:1px solid #d8cbb7}}
a{{display:block;padding:.65rem 0;color:#943a1b;overflow-wrap:anywhere;text-underline-offset:.17em}}
small{{display:block;color:#655b51;margin-top:.3rem}}
</style>
<main><h1>{heading}</h1><p>{message}</p>{choices}</main>
<script>
const links = document.querySelectorAll('a');
const ids = {js};
let id;
try {{ id = decodeURIComponent(location.hash.slice(1)); }} catch {{ id = null; }}
if (id !== null && Object.prototype.hasOwnProperty.call(ids,id)) {{
  const [page, fragment] = ids[id];
  location.replace(page + '#' + encodeURIComponent(fragment));
}} else if (id === "" && {len(targets)} === 1) {{
  location.replace(links[0].href);
}}
</script></html>
"""
    return outputs, direct, fallback


def generate(book):
    outputs, direct, fallback = expected_pages(book)
    for old, text in outputs.items():
        path = book/old
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_text(text,encoding='utf-8')
    print(f'{len(outputs)} legacy pages, {direct} mapped headings, {fallback} visible topic fallbacks')
