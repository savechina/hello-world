"""Connect reviewed passages and their sources without publishing the review ledger."""
from collections import defaultdict
from functools import cache
from html import escape
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

from passages import REFERENCES, cue_positions

CODES = {"math": "M", "philosophy": "P", "society": "S", "life": "L", "craft": "C", "nature": "N"}
# A few of the older bibliographies supply a URL only. Use a useful link name.
LABELS = {
    "C01.diamond": ("英国设计委员会 · 双钻模型的历史", "Design Council · History of the Double Diamond"),
    "C02.beck": ("伦敦博物馆 · 贝克的地铁图", "London Museum · Harry Beck’s Tube map"),
    "C04.rhetoric": ("斯坦福哲学百科 · 亚里士多德的修辞学", "Stanford Encyclopedia of Philosophy · Aristotle’s Rhetoric"),
    "C04.tablet": ("大都会艺术博物馆 · 泥板记录", "The Metropolitan Museum of Art · Tablet record"),
    "C04.inertia": ("OpenStax · 牛顿第一定律和惯性", "OpenStax · Newton’s First Law of Motion and Inertia"),
    "C05.apollo": ("NASA · 阿波罗 13 号登月舱的“邮箱”", "NASA · Apollo 13 Lunar Module Mail Box"),
    "C06.dots": ("英格兰银行 · 20 英镑聚合物钞票", "Bank of England · The polymer £20 note"),
    "N01.sign": ("多内拉·梅多斯项目 · 杠杆点图解", "Donella Meadows Project · A Visual Approach to Leverage Points"),
    "N03.latent": ("OpenStax · 相变与潜热", "OpenStax · Phase Change and Latent Heat"),
    "N05.tree": ("NASA · 碳循环", "NASA · What Is the Carbon Cycle?"),
    "N07.offset": ("美国国家标准与技术研究院 · 测量仪器校准", "NIST · Calibration of measurement instruments"),
    "N08.stable": ("麻省理工学院 · 单摆的稳定性", "MIT · The simple pendulum"),
    "N08.ice": ("NASA · 海冰", "NASA · Sea Ice"),
    "N08.ridge": ("OpenStax · 势能图与稳定性", "OpenStax · Potential Energy Diagrams and Stability"),
    "P02.han": ("《汉书》卷五十三", "Book of Han, volume 53"),
    "P03.absence": ("斯坦福哲学百科 · 弗朗西斯·培根", "Stanford Encyclopedia of Philosophy · Francis Bacon"),
    "P05.clock": ("斯坦福哲学百科 · 知识的分析", "Stanford Encyclopedia of Philosophy · The Analysis of Knowledge"),
    "P07.mean": ("OpenStax · 均值、期望值与标准差", "OpenStax · Mean or Expected Value and Standard Deviation"),
    "P07.utility": ("斯坦福哲学百科 · 圣彼得堡悖论", "Stanford Encyclopedia of Philosophy · The St. Petersburg Paradox"),
    "P08.school": ("斯坦福哲学百科 · 斯多葛主义", "Stanford Encyclopedia of Philosophy · Stoicism"),
}


@cache
def index():
    grouped = defaultdict(list)
    path = REFERENCES / "sources.json"
    for row in json.loads(path.read_text(encoding="utf-8")):
        grouped[row["id"].split(".")[0]].append(row)
    return grouped


def split_entry(entry):
    label, scheme, tail = entry.partition("https://")
    if label.endswith("(") and tail.endswith(")"):
        label, tail = label[:-1], tail[:-1]
    return label.strip(), scheme + tail


def binding(row, bibliography):
    """Do not accept a title elsewhere, a similar URL or an ambiguous match."""
    matches = [s for s in bibliography if row["source"] in s and (
        not row["source"].startswith("https://") or row["source"] == split_entry(s)[1])]
    if len(matches) != 1:
        raise ValueError(f'{row["id"]} needs one entry in its own bibliography')
    return matches[0]


def reading_index(records):
    """Key suggestions by chapter, language and the complete inherited entry."""
    result = {}
    for row in records:
        url = row['url']
        if (not re.fullmatch(r'https://[^\s<>"\x27]+', url) or not urlsplit(url).hostname
                or not row['questions'] or len(row['label']) != 2):
            raise ValueError('check reading link, label and questions for ' + row['work'])
        for code, pair in row['questions'].items():
            for lang, title, label, question, mark in zip(
                ('zh', 'en'), (row['work'], row.get('english', row['work'])),
                row['label'], pair, ('？', '?'), strict=True
            ):
                key = code, lang, title
                previous = split_entry(title)[1]
                if (key in result or (previous and previous != url)
                        or not label.strip() or not question.endswith(mark)):
                    raise ValueError(f'check further reading for {code}/{lang}: {title}')
                result[key] = url, label, question
    return result


@cache
def further_reading():
    path = REFERENCES / "further.json"
    return reading_index(json.loads(path.read_text(encoding='utf-8')))


def reading_item(code, lang, entry):
    """A question to take to another work. Never assign it a claim number."""
    note = further_reading().get((code, lang, entry))
    if not note:
        return reference(entry, ('zh', 'en').index(lang), [])
    url, label, question = note
    title = split_entry(entry)[0]
    return (f'<a class="further-link" href="{escape(url)}">{escape(title)}'
            f' · {escape(label)}</a><br>{escape(question)}')


# Some bibliographies have a second destination. Describe its role instead
# of repeating a fragment of the prose (e.g. "is called a straw man").
SUPPLEMENTS = {
    'C03': ('论文图 1 和图 2', 'Paper · Figures 1 and 2'),
    'C03.resume': ('期刊原文 · 结果', 'Journal article · Results'),
    'C04.purposeful': ('两位作者的访谈', 'Interview with both authors'),
    'L03.stopped': ('同一实验的退出人数 · 第 227 页脚注 4', 'Same experiment · Withdrawals in footnote 4, p. 227'),
    'N02.mill': ('原始观察记录 · 第 12 页', 'Original field report · p. 12'),
    'N04.moth': ('全文 · 方法 (b) 和表 2', 'Full text · Methods (b) and Table 2'),
    'P06.straw': ('第 5.5 节 · 非形式谬误', '§5.5 · Informal fallacies'),
    'S06.equity': ('澳大利亚会计准则委员会公开文本 · 第 4.63 段',
                   'Open text from the Australian Accounting Standards Board · paragraph 4.63'),
    'S08.fragility': ('论文第 9 页', 'Paper · p. 9'),
}


def reference(entry, language, records):
    """Link the bibliography entry plus any additional pinpoint destinations."""
    label, link = split_entry(entry)
    urls = list(dict.fromkeys(([link] if link else []) + [d["url"] for d in records]))
    title = label.strip() or next(LABELS[r["id"]][language] for r in records if r["id"] in LABELS)
    if not urls:
        return escape(title)
    if any(not re.fullmatch(r"https://[^\s]+", url) for url in urls):
        raise ValueError(f"Expected an HTTPS source for {title}")
    if link and any(row['id'] == 'S06.equity' for row in records):
        title += ('（可能需要订阅）', ' (may require a subscription)')[language]
    if not link and any(row['id'] == 'P06.ethics' and row['url'] == urls[0] for row in records):
        title += (' · 第 9 章小结', ' · Chapter 9 summary')[language]
    links = [f'<a href="{escape(urls[0])}">{escape(title)}</a>']
    for url in urls[1:]:
        row = next(r for r in records if url == r["url"])
        cue = SUPPLEMENTS.get(row['id'], row['anchors'])[language]
        links.append(f'<a href="{escape(url)}">{escape(cue)}</a>')
    return " · ".join(links)


KINDS = {
    "fact": ("已确立的事实", "Established fact"),
    "theory": ("科学理论", "Scientific theory"),
    "hypothesis": ("假说", "Hypothesis"),
    "debunked": ("被证伪的伪科学", "Debunked pseudoscience"),
    "derivation": ("由题设推出", "From the stated assumptions"),
    "definition": ("定义或约定", "Definition or convention"),
    "judgment": ("取舍或解释", "Judgment or interpretation"),
}

# A label describes the answer to a particular question, never an entire
# publication or a student. Keep conditional arguments out of empirical bins.
HOW_TO = (
    '先写下你打算核对的那句话，再翻原文。展开问题，看看证据能支持到哪一步。'
    '研究里谁做过什么、记录了什么，可以作为已确立的事实来查。换一群人会怎样，还要另验。',
    'Write down the claim you want to check, then consult the source. Open a question to compare. '
    'An established fact here may be what a study recorded. The result for another group is a separate question.',
)


def practice_note(row, language):
    """Only explicitly authored copy may appear in the book. Never expose audit notes."""
    note = row.get('reader')
    lang = ('zh', 'en')[language]
    if not isinstance(note, dict) or set(note) != {'kind', 'zh', 'en'} or note['kind'] not in KINDS:
        raise ValueError('review evidence type ' + row['id'])
    for key, mark in [('zh', '？'), ('en', '?')]:
        pair = note[key]
        if not (isinstance(pair, list) and len(pair) == 2
                and all(isinstance(t, str) and t.strip() == t and t and '\n' not in t for t in pair)
                and pair[0].endswith(mark) and pair[0] != pair[1]):
            raise ValueError(f"review source question {row['id']} {key}")
    question, answer = map(escape, note[lang])
    label = KINDS[note['kind']][language]
    return (f'<details class="source-check"><summary>{question}</summary>'
            f'<p>{answer} <small>{label}</small></p></details>')


def extra_notes(page, body):
    """Keep existing inline citations on guides and frontiers. Offer a closed
    set of questions at the end, separate from the chapter exercises."""
    if not page or 'class="reader-sources"' in body:
        return body
    path = Path(page)
    if path.suffix != '.md' or path.parts[0] not in ('zh', 'en'):
        return body
    if len(path.parts) == 2:
        code = path.stem
    elif len(path.parts) == 3 and path.stem == 'frontier':
        code = CODES[path.parent.name] + 'fr'
    else:
        return body
    records = index().get(code)
    if not records:
        return body
    language = ('zh', 'en').index(path.parts[0])
    heading = ('选一个问题，自己查证', 'Pick a claim to check')[language]
    link = ('查原文', 'Read the source')[language]
    checks = []
    for row in records:
        url = row['url']
        domain = urlsplit(url).hostname
        if not domain or not re.fullmatch(r'https://[^\s]+', url):
            raise ValueError('check evidence link ' + row['id'])
        question = escape(row['reader'][path.parts[0]][0])
        label = f"{link} · {escape(domain.removeprefix('www.'))}"
        checks.append(f'<li>{practice_note(row, language)}'
                      f'<a href="{escape(url)}" aria-label="{label} · {question}">{label}</a></li>')
    return (body.rstrip() + '\n\n<details class="reader-sources">'
            f'<summary>{heading}</summary><p>{HOW_TO[language]}</p>'
            f'<ol>{"".join(checks)}</ol></details>\n')


def locate_notes(body, lang, claims):
    """Group claims by the paragraph that supplies both evidence and limit."""
    language = ("zh", "en").index(lang)
    paragraphs = re.split(r"(\n[ \t]*\n+)", body.rstrip())
    notes = defaultdict(list)
    for row in claims:
        cue = row["anchors"][language]
        limit = row.get("limits", ("", ""))[language]
        found = [j for j, p in enumerate(paragraphs)
                 if cue_positions(p, cue) and (not limit or cue_positions(p, limit))]
        # A few historical facts occur both in the discussion and in a timeline.
        if len(found) > 1:
            found = [j for j in found if not paragraphs[j].lstrip().startswith("```")]
        if len(found) != 1:
            raise ValueError(f'{row["id"]} needs one matching passage in {lang}')
        notes[found[0]].append(row)
    return paragraphs, notes


def render_notes(body, meta):
    code = CODES[meta["path"]] + f'{meta["order"]:02}'
    language = ("zh", "en").index(meta["lang"])
    bib = meta["sources"]
    paragraphs, notes = locate_notes(body, meta["lang"], index()[code])
    sources = defaultdict(list)
    mentions = defaultdict(list)
    for j, rows in sorted(notes.items()):
        for row in rows:
            entry = binding(row, bib)
            sources[entry].append(row)
            if j not in mentions[entry]:
                mentions[entry].append(j)

    pointers = defaultdict(list)
    items = []
    for num, (entry, rows) in enumerate(sources.items(), 1):
        ref = f"source-{meta['lang']}-{code}-{num}"
        back = []
        for i, j in enumerate(mentions[entry], 1):
            mark = f"{ref}-{i}"
            label = ("查证" if not language else "Check source ") + str(num)
            pointers[j].append(f'<a class="cite" id="{mark}" href="#{ref}" aria-label="{label}">[{num}]</a>')
            word = ("回到正文", "Back to text")[language]
            if len(mentions[entry]) > 1:
                word += f" {i}"
            back.append(f'<a class="return-cite" href="#{mark}">{word}</a>')
        title = reference(entry, language, rows)
        questions = "".join(practice_note(row, language) for row in rows)
        items.append(f'<li id="{ref}">{title} {" ".join(back)}{questions}</li>')

    for j, links in pointers.items():
        # Keep Mermaid fences, tables and quoted prompts intact.
        sep = "\n\n" if paragraphs[j].lstrip().startswith(("```", "|", ">")) else " "
        paragraphs[j] += sep + " ".join(links)
    title = ("查证与来源", "Check the sources")[language]
    out = (f'<section class="chapter-sources"><h2>{title}</h2>'
           f'<p>{HOW_TO[language]}</p><ol>{"".join(items)}</ol>')
    reading = [reading_item(code, meta["lang"], s) for s in bib if s not in sources]
    if reading:
        heading = ("延伸阅读", "Further reading")[language]
        out += f'<h3>{heading}</h3><ul>' + "".join(f"<li>{s}</li>" for s in reading) + "</ul>"
    return "".join(paragraphs) + "\n\n" + out + "</section>\n"
