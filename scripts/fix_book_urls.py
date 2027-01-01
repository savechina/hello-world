#!/usr/bin/env python3
import argparse
from html import escape, unescape
import json
import re
import sys
from pathlib import Path
from legacy import PUBLISHED, generate, restore_published

CANONICAL_MD_RE = re.compile(
    r'(https://savechina\.github\.io/hello-world/[^"\']+?)\.md(?=["\'])'
)
HTML_LANG_ZH_RE = re.compile(r'(<html\b[^>]*\blang=["\'])zh-CN(["\'])')
OG_LOCALE_RE = re.compile(r'(<meta\s+property=["\']og:locale["\']\s+content=["\'])zh_CN(["\'])')
OG_LOCALE_ALT_RE = re.compile(
    r'(<meta\s+property=["\']og:locale:alternate["\']\s+content=["\'])en_US(["\'])'
)
TOPICS = {
    'math': '数学', 'philosophy': '思想', 'society': '社会',
    'life': '人生', 'craft': '创造', 'nature': '自然',
}
DESCRIPTIONS = re.compile(r'(<meta (?:name|property)="(?:og:|twitter:)?description" content=")([^"]*)(">)')
DETAILS = re.compile(r'<script type="application/ld\+json">.*?</script>\s*', re.S)


def paragraph(section, page):
    para = re.search(r'<p>(.*?)</p>', section, re.S)
    if not para or 'class="katex' in para[1]:
        raise ValueError(f'{page}: need a plain summary before the first answer')
    text = re.sub(r'<br\s*/?>', ' ', para[1])
    return ' '.join(unescape(re.sub(r'<[^>]+>', '', text)).split())


def excerpt(body, page):
    """Show the opening situation in a preview. Keep the learning task separate."""
    main = body.split('<main>', 1)[1].split('</main>', 1)[0]
    if page.name == 'learning_path.html':
        main = re.split(r'<h2 id="(?:四种入口模式|four-entry-modes)">', main, maxsplit=1)[1]
    task = None
    if page.name[0].isdigit():
        sections = re.split(r'<h2 id="(?:你会学到什么|what-you-will-learn)">', main, maxsplit=1)
        if len(sections) != 2:
            raise ValueError(f'{page}: missing visible learning task')
        main, goals = sections
        goals = goals.split('<h2 ', 1)[0].split('<details', 1)[0]
        # Some math introductions only announce a list. Prefer a plain goal
        # to the heading, and never turn a rendered formula into duplicate text.
        item = re.search(r'<li>([^<]+)</li>', goals)
        task = unescape(item[1]).strip() if item else paragraph(goals, page)
    return paragraph(main.split('<details', 1)[0], page), task


def page_details(html, page):
    """Make each link describe its destination. Skip redirects built separately."""
    head, end, body = html.partition('</head>')
    if 'rel="canonical"' not in head or 'property="og:url"' not in head:
        return html
    if page.name == 'toc.html':
        return html
    if page.name == '404.html':
        if 'name="robots"' not in head:
            head += '<meta name="robots" content="noindex">\n    '
        message = '没找到这一页。可从中英文导言和学习路径重新开始。 Page not found. Try either introduction or learning path.'
        return DESCRIPTIONS.sub(lambda m: m[1] + message + m[3], head) + end + body
    if page.name == 'print.html':
        return html
    english = page.parts[0] == 'en'
    if english:
        head = head.replace('Hello World - 通识知识手册', 'Hello World')
    canonical = re.search(r'<link rel="canonical" href="([^"]+)">', head)[1]
    title = unescape(re.search(r'<title>(.*?)</title>', head)[1])
    home = page.as_posix() == 'index.html'
    if home:
        description, task = unescape(DESCRIPTIONS.search(head)[2]), None
    else:
        description, task = excerpt(body, page)
    head = DESCRIPTIONS.sub(lambda m: m[1] + escape(description) + m[3], head)
    details = {
        '@context': 'https://schema.org',
        '@type': ['Book' if home else 'WebPage', 'LearningResource'],
        'name': title, 'url': canonical, 'description': description,
        'creator': {'@type': 'Person', 'name': 'RenYan Wei'},
        'inLanguage': ['zh-CN', 'en'] if home else ('en' if english else 'zh-CN'),
    }
    if home:
        details['about'] = [{'@type': 'Thing', 'name': name, 'alternateName': key.title()}
                            for key, name in TOPICS.items()]
    elif page.parent.name in TOPICS:
        topic = page.parent.name
        details['about'] = {'@type': 'Thing', 'name': topic.title() if english else TOPICS[topic]}
        if task:
            details['teaches'] = task
    # Treat quotes and angle brackets as data even inside a script element.
    raw = json.dumps(details, ensure_ascii=False).replace('<', r'\u003c')
    head = DETAILS.sub('', head) + '<script type="application/ld+json">' + raw + '</script>\n    '
    return head + end + body


def main():
    parser = argparse.ArgumentParser(
        description="Rewrite mdBook source-path canonical and Open Graph URLs to .html."
    )
    parser.add_argument(
        "--book-dir",
        default=str(Path(__file__).resolve().parents[1] / "book"),
    )
    args = parser.parse_args()

    book_dir = Path(args.book_dir).resolve()
    if not book_dir.exists():
        print(f"ERROR: book directory not found: {book_dir}", file=sys.stderr)
        return 1

    changed = 0
    for html_path in sorted(book_dir.rglob("*.html")):
        text = html_path.read_text(encoding="utf-8")
        updated = CANONICAL_MD_RE.sub(r"\1.html", text)
        rel = html_path.relative_to(book_dir)
        if rel.as_posix() in PUBLISHED:
            updated = restore_published(updated, PUBLISHED[rel.as_posix()])
        if rel.parts and rel.parts[0] == "en":
            updated = HTML_LANG_ZH_RE.sub(r"\1en\2", updated)
            updated = OG_LOCALE_RE.sub(r"\1en_US\2", updated)
            updated = OG_LOCALE_ALT_RE.sub(r"\1zh_CN\2", updated)
        updated = page_details(updated, rel)
        if updated != text:
            html_path.write_text(updated, encoding="utf-8")
            changed += 1

    generate(book_dir)
    print(f"OK — normalized canonical/Open Graph URLs in {changed} HTML files")
    return 0


if __name__ == "__main__":
    try:
        status = main()
    except Exception as exc:
        print(f"ERROR: fix_book_urls crashed: {type(exc).__name__}: {exc}", file=sys.stderr)
        status = 2
    sys.exit(status)
