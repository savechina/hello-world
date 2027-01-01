"""Build local practice sheets from the actual cases. Never put a key in a question file."""
from html import escape
from pathlib import Path
import re

from check_reconstruction import ROOT, exercise_order, first_attempt, rendered_retry, require


def application(page, lang, slug):
    """Exclude the earlier review items sharing the same disclosure in mathematics."""
    q, a = first_attempt(page, lang, slug, html=True)
    if slug.startswith('math/12-'):
        # The first two items explicitly show the method. Item 3 must stand on its own.
        def third(block):
            items = re.findall(r'<li>(.*?)</li>', block, re.S)
            require(len(items) == 3, 'expected two warm-ups and one independent case')
            item = items[-1].strip()
            return item if item.startswith('<p>') else '<p>'+item+'</p>'
        return third(q), third(a)
    if slug.startswith('math/'):
        label = '核对与再试' if lang == 'zh' else 'Check and retry'
        marker = '<p><strong>'+label+'</strong>'
        require(a.count(marker) == 1, 'cannot isolate applied solution '+slug)
        a = '<p>'+a.split(marker)[1].lstrip()
    return '<p>'+q, a


def cases(lang):
    rows = []
    for src in sorted((ROOT/'src'/lang).glob('*/[0-9][0-9]-*.md')):
        slug = src.relative_to(ROOT/'src'/lang).as_posix()
        href = f'../book/{lang}/{slug.removesuffix(".md")}.html'
        page = (ROOT/'build'/href).read_text()
        q, a = application(page, lang, slug)
        r, b = rendered_retry(page, lang)
        for prompt in (q, r):
            require(prompt.startswith('<p>') and prompt.endswith('</p>') and not
                    re.search(r'<(?:a|h[1-6]|details|summary|script|img)\b|(?:href|src)=', prompt),
                    'chapter or key in standalone question '+slug)
        require(all(key not in q+r for key in (a, b)), 'exposed solution '+slug)
        # The graph and evidence links now live in a different file.
        def linked(key):
            for fragment in re.findall('href="#([^"]+)"', key):
                require(f'id="{fragment}"' in page, 'broken reference '+fragment)
            return key.replace('href="#', f'href="{href}#')
        rows.append((slug, q, r, linked(a), linked(b), href))
    require(len(rows) == len({r[1] for r in rows}) == len({r[2] for r in rows}) == 59,
            'expected 59 distinct cases and 59 distinct retries')
    return exercise_order(rows)


def sheet(template, rows, lang, kind, css):
    zh = lang == 'zh'
    title, intro = {
        'first': ('先试一题', '选个号码。只用题面和白纸，留下第一步、判断和把握程度。条件不够时，写明还要知道什么。')
        if zh else ('Try one problem', 'Pick a number. Work on paper using only the question. Keep your first step, judgment and confidence. If you need more information, say what is missing.'),
        'retry': ('换个条件再试', '隔几天再选上次的号码。先不看旧稿，独立完成。再对照两次尝试，记下什么变了，原来的办法还能用到哪一步。')
        if zh else ('Try a changed case', 'Return to the same number a few days later. Work without your notes. Then compare attempts. What changed? Which part of your method still works?'),
        'keys': ('核对推理', '只打开已经做过的那一题。找到第一处分歧，检查条件和反例。若要交付作品，另记接手人独自试用的结果。')
        if zh else ('Check your reasoning', 'Open only the part you have tried. Find the first disagreement. Check assumptions and counterexamples. For a design, also record what happened when someone tried it unaided.')
    }[kind]
    number_links, items = [], []
    for i, (_, q, r, a, b, href) in enumerate(rows, 1):
        number_links.append(f'<a href="#q{i}">{i}</a>')
        if kind == 'keys':
            labels = ('第一次', '换条件', '回到本章') if zh else ('First attempt', 'Changed case', 'Read the chapter')
            body = (f'<details><summary>{labels[0]}</summary>{a}</details>'
                    f'<details><summary>{labels[1]}</summary>{b}</details>'
                    f'<a href="{escape(href)}">{labels[2]}</a>')
        else:
            body = q if kind == 'first' else r
        heading = f'第 {i} 题' if zh else f'Problem {i}'
        back = '重新选号' if zh else 'Choose a number'
        items.append(f'<article id="q{i}" tabindex="-1"><h2>{heading}</h2>{body}'
                     f'<a class="back" href="#top">{back} ↑</a></article>')
    return template.format(lang=lang, title=title, intro=intro, css=css,
                           note='本地练习 · 选定一题后可单独打印' if zh else
                                'Local practice · Select one problem to print it on its own',
                           label='题号' if zh else 'Problem numbers',
                           links=''.join(number_links), items='\n'.join(items))


def main():
    out = ROOT/'build'
    out.mkdir(exist_ok=True)
    template = Path(__file__).with_suffix('.html').read_text()
    css, = (ROOT/'book/assets/css').glob('katex-*.min.css')
    order = None
    for lang in ('zh', 'en'):
        rows = cases(lang)
        slugs = [r[0] for r in rows]
        require(order is None or order == slugs, 'languages have different exercises')
        order = slugs
        for kind in ('first', 'retry', 'keys'):
            html = sheet(template, rows, lang, kind, '../book/assets/css/'+css.name)
            (out/f'{kind}-{lang}.html').write_text(html)
    print('Local practice sheets in build/ — 59 paired cases, 59 retries, separate keys')


if __name__ == '__main__':
    main()
