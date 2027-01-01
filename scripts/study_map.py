"""Build text alternatives and two-way links between chapters and practice."""
from collections import Counter, defaultdict
from functools import cache
import html
import json
from pathlib import Path
import re

SRC = Path(__file__).resolve().parents[1] / "src"
PATH_LABELS = {"philosophy": "思想", "society": "社会", "life": "人生",
               "craft": "创造", "nature": "自然", "math": "数学"}
PRACTICE = re.compile(r'^<details class="practice" id="(practice-[a-z]\d+)"><summary>([^<]+)</summary>$')
RETURN = re.compile(r'\]\(([a-z-]+/\d{2}-[a-z0-9-]+\.md)(?:#[^)]*)?\)')

# Only deliberate, untranslated bookmarks can follow a language switch.
# Ignore locally generated headings, answer folds and their children.
BOOKMARK = re.compile(r'</?details\b[^>]*>|<(?:a|span|h[1-6]) id="[a-z][a-z0-9-]*"[^>]*>|'
                      r'^#{1,6} .*\{#[a-z][a-z0-9-]*\}[ \t]*$', re.M)


def open_bookmarks(markdown):
    depth = 0
    candidates, seen = {}, Counter()
    for match in BOOKMARK.finditer(re.sub(r'(?ms)^\x60{3}.*?^\x60{3}[ \t]*$', '', markdown)):
        tag = match[0]
        if tag.startswith('</'):
            depth -= 1
            continue
        opening = tag.startswith('<details')
        name = re.search(r'(?: id="|\{#)([a-z][a-z0-9-]*)["}]', tag)
        if name:
            seen[name[1]] += 1
            if depth == 0 and (not opening or 'class="practice"' in tag or
                               'class="extension" data-question' in tag):
                candidates[name[1]] = 'question' if opening else 'bookmark'
        if opening:
            depth += 1
    return {name: kind for name, kind in candidates.items() if seen[name] == 1}


def pair_bookmarks(chapters):
    """Use the two source texts supplied to this build, before adding aliases."""
    for path, (first, zh) in chapters.items():
        if not path.startswith('zh/') or 'en/' + path[3:] not in chapters:
            continue
        second, en = chapters['en/' + path[3:]]
        shared = sorted(key for key in zh if zh[key] == en.get(key))
        if shared:
            marker = '<div hidden data-paired-bookmarks="' + ' '.join(shared) + '"></div>'
            for chapter in (first, second):
                if marker not in chapter['content']:
                    chapter['content'] += '\n\n' + marker + '\n'


@cache
def practice_links(lang):
    """Use each key's explicit return links. Old question numbers do not map to chapter order."""
    links = defaultdict(list)
    pending = None
    for line in (SRC / lang / "learning_path.md").read_text(encoding="utf-8").splitlines():
        match = PRACTICE.fullmatch(line)
        if match:
            if pending:
                raise ValueError(f"Missing return link from {pending[0]}")
            pending = match.groups()
        if pending and line.startswith(("回到正文 · ", "Read again · ")):
            chapters = RETURN.findall(line)
            if not chapters:
                raise ValueError(f"Check the return link from {pending[0]}")
            for chapter in chapters:
                links[chapter].append(pending)
            pending = None
    if pending:
        raise ValueError(f"Missing return link from {pending[0]}")
    return dict(links)


def add_practice_links(page, content):
    """Offer more work just after the chapter and before the optional bibliography."""
    match = re.fullmatch(r'(zh|en)/([a-z-]+)/(\d\d)-[a-z0-9-]+\.md', page or '')
    if not match or 'class="chapter-practice"' in content:
        return content
    lang, path, order = match.groups()
    zh = lang == 'zh'
    before = '<section class="chapter-sources">'
    if path not in PATH_LABELS or before not in content:
        return content
    links = []
    for anchor, label in practice_links(lang).get(page[3:], ()):
        links.append(f'<a href="../learning_path.md#{anchor}">{html.escape(label)}</a>')
    if links:
        links.insert(0, '<strong>' + ('合上书，换题再试' if zh else 'Close the book and try another case') + '</strong>')
    if path != 'math':  # Math has its own checklist link in the manuscript.
        section = PATH_LABELS[path] if zh else path
        label = section + '路径与进度清单' if zh else path.title() + ' path and checklist'
        links.append(f'<a href="../learning_path.md#{section}">{label}</a>')
    if order == ('14' if path == 'math' else '09'):
        label = '前沿问题与证据' if zh else 'Open questions and evidence'
        links.append(f'<a href="frontier.md">{label}</a>')
    if not links:
        return content
    title = '继续练习' if zh else 'Further practice'
    nav = f'<nav class="chapter-practice" aria-label="{title}">' + ''.join(links) + '</nav>'
    return content.replace(before, nav + '\n\n' + before, 1)


MAP = re.compile(r"(?ms)^```mermaid[ \t]*\n(?:graph|flowchart)\b.*?^```[ \t]*$")


def path_shortcuts(lang, content):
    """Give small screens the same direct access to sections as a desktop TOC."""
    if 'id="study-paths"' in content:
        return content
    zh = lang == 'zh'
    title = "六条路径" if zh else "All paths"
    labels = {zh_name if zh else path.title(): path for path, zh_name in PATH_LABELS.items()}
    index = []

    def nav(label, links, ident=''):
        items = ''.join(f'<a href="#{key}">{text}</a>' for key, text in links)
        return f'<nav class="path-shortcuts"{ident} aria-label="{label}">{items}</nav>'

    def section(match):
        label = match[1]
        path = labels.get(label)
        if not path:
            return match[0]
        # mdBook numbers repeated headings from the second occurrence.
        check = "进度清单" if zh else "progress-checklist"
        if index:
            check += f"-{len(index)}"
        index.append((label.lower(), label))
        links = [(check, "进度清单" if zh else "Checklist")]
        if path == 'math':
            links += [('meter-retry', "换里程表" if zh else "Odometer"),
                      ('tank-shift', "水箱值班" if zh else "Tank shift")]
        else:
            quiz = label + "换题自测" if zh else path + "-practice"
            links.append((quiz, "换题自测" if zh else "Practice"))
        if path == 'craft':
            links += [('craft-desk', "做交班卡" if zh else "Handoff card"),
                      ('craft-day', "交一幅插画" if zh else "Illustration")]
        links.append(('study-paths', title))
        return match[0] + '\n\n' + nav(label + ('篇内跳转' if zh else ' links'), links)

    result = re.sub(r'^## (.+)$', section, content, flags=re.M)
    if len(set(index)) != len(labels) or len(index) != len(labels):
        raise ValueError(f'{lang} learning path needs one heading per path')
    return re.sub(r'^# .+$', lambda m: m[0] + '\n\n' + nav(title, index, ' id="study-paths"'),
                  result, count=1, flags=re.M)


def text_map(graph, anchors):
    """List skills, not worked examples. Share the same graph with the diagram."""
    zh = graph["lang"] == "zh"
    label = "逐章看概念、模型和掌握标准" if zh else "Concepts, models and skills by chapter"
    sep = "、" if zh else ", "
    nodes = {n["id"]: n for n in graph["nodes"]}
    neighbors = {n: set() for n in nodes}
    for e in graph["edges"]:
        if e["type"] == "related":
            a, b = e["source"], e["target"]
            neighbors[a].add(b)
            neighbors[b].add(a)

    rows = []
    for file in sorted({n["chapter"] for n in nodes.values() if n["type"] == "concept"}):
        topics = [i for i, n in nodes.items() if n["chapter"] == file and n["type"] == "concept"]
        skills = [n["criteria"] for n in nodes.values()
                  if n["type"] == "assessment_point" and n["chapter"] == file]
        models = []
        for key, n in nodes.items():
            if n["type"] != "mental_model" or not neighbors[key].intersection(topics):
                continue
            anchor, = [a for a in anchors if a == key or a.startswith(key + "-")]
            models.append(f'<a href="mental_models.md#{html.escape(anchor)}">{html.escape(n["label"])}</a>')
        concept = sep.join(html.escape(nodes[t]["label"]) for t in topics)
        ref = html.escape(graph["path"] + "/" + file)
        tasks = "".join(f"<p>{html.escape(task)}</p>" for task in skills)
        rows.append(f'<li><strong><a href="{ref}">{concept}</a></strong>{tasks}'
                    f'<div class="map-models">{"回看模型" if zh else "Revisit"} · {sep.join(models)}</div></li>')
    return (f'<details class="map-reading"><summary>{label}</summary>'
            f'<ol>{"".join(rows)}</ol></details>')


def add_study_maps(page, content):
    if page not in ("zh/learning_path.md", "en/learning_path.md") or 'class="map-reading"' in content:
        return content
    lang = page.split("/")[0]
    directory = SRC / lang
    anchors = re.findall(r"^### .+?\{#([^}]+)\}", (directory / "mental_models.md").read_text(), re.M)

    def insert(match):
        start = content.rfind("\n## ", 0, match.start())
        path, = re.findall(r"^\| \[01\]\(([a-z-]+)/01-", content[start:match.start()], re.M)
        graph = json.loads((directory / path / "graph.json").read_text())
        title = "路径全图" if lang == "zh" else "Path diagram"
        control = "按原尺寸查看全图" if lang == "zh" else "View diagram at full size"
        ident = "map-" + graph["path"]
        return (text_map(graph, anchors) + "\n\n"
                f'<button type="button" class="map-size" aria-controls="{ident}" aria-pressed="false" hidden>'
                f'{control}</button>\n\n<div class="path-map" role="region" id="{ident}" '
                f'aria-label="{title}" tabindex="0">\n\n' + match[0] + "\n\n</div>")

    return path_shortcuts(lang, MAP.sub(insert, content))
