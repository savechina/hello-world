"""Reversible sentence-level excerpts. A sentence can still contain several claims.

Never infer truth, applicability, or even the absence of claims from punctuation.
A mark locates words, it does not endorse the surrounding passage.
"""
from collections import Counter, defaultdict
from hashlib import sha256
import re

from check_reconstruction import require
from passages import DESTINATION, cue_positions

# Replace literals with same-length masks. Keep offsets into the original text.
INLINE = re.compile(r'\[(?P<label>[^\[\]\n]+)(?P<link>' + DESTINATION + ')')
LITERAL = re.compile(
    r'《[^《》\n]+》|!\[[^\]\n]*(?=\]\()|'
    r'\[(?P<label>[^\[\]\n]+)' + DESTINATION + r'|' + DESTINATION +
    r'|https?://[^\s<>）\]。，]+(?<![.!?;])|<[/a-zA-Z][^>\n]*>|'
    r'\$\$.*?\$\$|(?<!\\)\$(?:\\.|[^$\n])+\$|\x60[^\x60\n]+\x60', re.S)
BREAK = re.compile(r'[。！？；!?;]+[。”’"）】」!?]*|[.]+[)”’"]*(?=(?:\*\*)?(?:\s|$))|\n+')
PREFIX = re.compile(r'(?:>\s*)?(?:[0-9]+|.*\b(?:Mr|Mrs|Prof|Dr|St|Ms|vs|Fig|e\.g|i\.e))$')
CLOCK = re.compile(r'\b[ap]\.m$', re.I)
# A standalone A, B, O or L in a diagram, unit or exercise often ends a
# sentence. Protect names with a title, citation, or sequence of initials.
INITIAL = re.compile(
    r'(?:(?:\b[A-Z]\.\s*)+|(?:^[-*]?\s*|\b(?:Dr|Mr|Ms|Mrs|Prof)\.\s+|'
    r'\b(?:[cC]onsult|[sS]ee|[bB]y)\s+|[A-Z][a-z]+,\s+))[A-Z]$')


def mask_literal(match):
    """Keep a link intact, even with a question or an initial in its title."""
    literal = match[0]
    if literal == '</span>':
        return ' ' * len(literal)
    label = match['label']
    if label and label[-1] in '.?!。？！':
        # At a linked sentence ending, put the possible break *after* the URL.
        return 'x' * (len(literal) - 1) + label[-1]
    return 'x' * len(literal)


def spans(text):
    """Keep displays, diagrams, timeline events and table rows intact."""
    stripped = text.lstrip()
    if re.match(r'\x60{3}mermaid\s+timeline[ \t]*\r?\n', stripped):
        # Separate each dated event from both adjacent events and the fence.
        # Dates with two clauses under one label remain on the same line.
        lo = 0
        for line in text.splitlines(keepends=True):
            yield lo, lo + len(line)
            lo += len(line)
        return
    if stripped.startswith(('\x60\x60\x60', '$$', r'\[', '<details', '#')):
        yield 0, len(text)
        return
    table = stripped.startswith('|')
    # A closing inline tag can follow the last full stop with no space.
    # Let BREAK see that boundary, while keeping all original offsets.
    hidden = LITERAL.sub(mask_literal, text)
    lo = 0
    for match in BREAK.finditer(hidden):
        sep = match[0]
        if table and not sep.startswith('\n'):
            continue
        head = hidden[lo:match.start()].strip()
        following = hidden[match.end():].lstrip(' \t')[:1]
        initial = following.isupper() and INITIAL.search(head)
        if sep == '.' and (PREFIX.fullmatch(head) or initial
                           or (CLOCK.search(head) and following.islower())):
            continue
        # A quoted question may be the subject or object of the enclosing
        # sentence. Keep its continuation and any trailing comma together.
        if (not table and not sep.startswith('\n')
                and (following in {',', '，', ')', '）'}
                     or (sep.endswith(('"', '”', '’')) and 'a' <= following <= 'z'))):
            continue
        hi = match.end()
        # Keep closing emphasis with its sentence. Leave the opener of
        # the next bold sentence untouched, including in unspaced Chinese.
        if hidden.startswith('**', hi) and hidden.count('**', 0, hi) % 2:
            hi += 2
        elif (hidden.startswith('*', hi) and not hidden.startswith('**', hi)
              and hidden.count('*', 0, hi) % 2):
            hi += 1
        if text.startswith('</span>', hi):
            hi += len('</span>')
        while hi < len(text) and text[hi].isspace():
            hi += 1
        if hi > lo and text[lo:hi].strip():
            yield lo, hi
            lo = hi
    if lo < len(text):
        yield lo, len(text)


TIMELINE_DATE = re.compile(
    r'(?:古代|Ancient|战国时期|Warring States|文艺复兴|Renaissance|现代|Modern|'
    r'[0-9]{3,4}(?:(?:至| to |-)[0-9]{3,4})?(?: ?年)?|'
    r'(?:约?公元前? ?)[0-9]{3,4} ?年|c\. [0-9]{3,4} (?:BCE|CE)|'
    r'(?:约?公元前? ?)?[1-9][0-9]? ?世纪(?:后期)?|'
    r'(?:Late |c\. )?[1-9][0-9]?(?:st|nd|rd|th) century(?: BCE| CE)?)')


def complete_unit(text, start, end, unit):
    """Require an exact dated event or whole adjacent cells in a pipe table.

    Keep the row intact for comparison. The evidence and the question beside
    it may have separate roles, each with its own offsets inside that row.
    Only the book's explicit table and timeline formats are accepted here.
    """
    first = text.rfind('\n', 0, start) + 1
    stop = text.find('\n', start)
    line = text[first:stop if stop >= 0 else None]
    cue = text[start:end]
    if not cue or '\n' in cue or cue.strip() != cue:
        return False
    if unit == 'event':
        date, _, event = cue.partition(':')
        return bool(re.match(r'\x60{3}mermaid\s+timeline[ \t]*\r?\n', text.lstrip())
                    and text.rstrip().endswith('\x60\x60\x60') and line.strip() == cue
                    and TIMELINE_DATE.fullmatch(date.rstrip()) and event.strip())
    if unit != 'cells' or not text.lstrip().startswith('|'):
        return False
    rows = text.splitlines()
    if (len(rows) < 3 or text[:first].count('\n') < 2 or
            not re.fullmatch(r'\s*\|(?:\s*:?-+:?\s*\|)+\s*', rows[1])):
        return False
    # A pipe inside a link, formula or code span is not a cell separator.
    marked = LITERAL.sub(mask_literal, line)
    pipes = [m.start() for m in re.finditer(r'(?<!\\)\|', marked)]
    if (len(pipes) != rows[1].count('|') or not marked.strip().startswith('|')
            or not marked.strip().endswith('|')):
        return False
    left = len(line[:start-first].rstrip()) - 1
    right = len(line) - len(line[end-first:].lstrip())
    return left in pipes and right in pipes and left < right and bool(cue.strip('| '))


def closest(row, text, i):
    """Pair local occurrences. A repeated word elsewhere is not another citation."""
    positions = []
    for field in ('anchors', 'limits'):
        cue = row[field][i]
        matches = cue_positions(text, cue)
        require(matches, row['id']+' cannot locate '+field)
        positions.append(matches)
    pairs = ((p, q) for p in positions[0] for q in positions[1])
    return min(pairs, key=lambda pq: max(pq[0][1], pq[1][1])-min(pq[0][0], pq[1][0]))


def excerpt(row, text, i):
    """Quote the cue-bearing sentences, flagging any intervening omission."""
    pair = closest(row, text, i)
    runs = []
    for a, b in spans(text):
        if not any(a < hi and b > lo for lo, hi in pair):
            continue
        if runs and runs[-1][1] == a:
            runs[-1] = (runs[-1][0], b)
        else:
            runs.append((a, b))
    return '\n[…]\n'.join(text[a:b].strip() for a, b in runs)


def fragments(text, references, lang):
    """Mark anchors and limits separately. They can occur in different sentences."""
    pieces = list(spans(text))
    require(''.join(text[a:b] for a, b in pieces) == text, 'loss during claim segmentation')
    marks = defaultdict(lambda: defaultdict(list))
    for row in references:
        pair = closest(row, text, int(lang == 'en'))
        for field, (lo, hi) in zip(('anchors', 'limits'), pair):
            for i, (a, b) in enumerate(pieces):
                if a < hi and b > lo:
                    marks[i][field].append(row['id'])
    for i, (a, b) in enumerate(pieces):
        record = {k: sorted(set(v)) for k, v in marks[i].items()}
        yield a, b, text[a:b], record


def route_index(routes):
    """Index physical blocks, not contextual groups, in both directions."""
    result = defaultdict(list)
    for edition, pages in routes.items():
        for page, units in pages.items():
            lang, code = page.split('/')
            for pos, hit in units.items():
                if 'scope' not in hit:
                    continue
                for entry in [hit, *hit.get('also', [])]:
                    dest = entry['scope'].split('.')[0]
                    for n in entry['now']:
                        result[lang, dest, n].append(dict(edition=edition, code=code, block=pos,
                            scope=entry['scope'], kind=entry.get('kind', 'additional')))
    return result


def review_units(data, reading, links, prior, evidence, earlier, locations, routes=None):
    """Language-specific open queue. No source is transferred across versions."""
    index = defaultdict(list)
    related = defaultdict(list)
    for record in evidence.values():
        code = record['id'].split('.')[0]
        for lang, pos in record['position'].items():
            index[code, lang, pos].append(record)
            for number, step in enumerate(record.get('trace', {}).get(lang, []), 1):
                related[code, lang, step['block']].append((record['id'], number, step))
    before, parents = defaultdict(list), defaultdict(list)
    incoming = route_index(routes) if routes else {}
    for src, destinations in links.items():
        for dest in destinations:
            parents[dest].append(src)
    for lang, moves in locations.items():
        for dest, pages in moves.items():
            for src, positions in pages.items():
                for pos in positions:
                    before[src, lang, pos].append(dest)

    def emit(edition, code, lang, units):
        seen = Counter()
        reading_list = False
        for n, block in sorted(units.items()):
            if block.startswith('## '):
                reading_list = ((code.endswith('fr') and block.strip() in ('## 来源', '## Sources'))
                                or (code == 'world_logic' and block.strip() in
                                    ('## 阅读路径与延伸阅读', '## Reading Pathways and Further Reading')))
            scopes = sorted(reading[code][lang][n]) if edition != 'early' else []
            if edition == 'original':
                targets = [dest for k in scopes for dest in links[k]]
            elif edition == 'early':
                targets = before[code, lang, n]
            else:
                targets = [k for k in scopes if k != 'label']
            refs = index[code, lang, n] if edition == 'merged' else ()
            context = {}
            if edition == 'merged' and reading_list and block.startswith('- '):
                context['reading_list'] = True
            if routes:
                if edition == 'merged':
                    context['from_blocks'] = incoming.get((lang, code, n), [])
                else:
                    context['to_blocks'] = routes[edition][lang+'/'+code][n]
            for a, b, sentence, cues in fragments(block, refs, lang):
                # A neighboring calculation can be the author's own. Keep it
                # separate from the two cues that locate the cited passage.
                steps = []
                for key, number, step in related.get((code, lang, n), ()):
                    if edition != 'merged' or a >= step['end'] or b <= step['start']:
                        continue
                    # Use the same number for all sentences in one step and
                    # its translation, even when sentence counts differ.
                    ref = dict(id=key, step=number, role=step['role'])
                    if 'unit' in step:
                        # Use block-relative offsets just like start/end on the parent row.
                        require(a <= step['start'] < step['end'] <= b, 'split source unit '+key)
                        ref.update(unit=step['unit'], start=step['start'], end=step['end'])
                        if 'date' in step:
                            require(a <= step['date_start'] < step['date_end'] <= step['start'],
                                    'split timeline date '+key)
                            ref.update(date_start=step['date_start'], date_end=step['date_end'])
                    steps.append(ref)
                # Unrelated paragraph insertions leave the ID intact.
                fingerprint = sha256(sentence.strip().encode()).hexdigest()[:20]
                seen[fingerprint] += 1
                identifier = f'{edition}.{code}.{lang}.{fingerprint}.{seen[fingerprint]}'
                yield dict(id=identifier, edition=edition, code=code, lang=lang,
                           page=data[code][lang][0], block=n, start=a, end=b, text=sentence,
                           original=scopes if edition == 'original' else
                           sorted({k for target in targets for k in parents[target]}),
                           early={k: prior[k] for k in targets},
                           merged=sorted(set(targets)), cues=cues, related=steps,
                           assertion_review='OPEN', independent='OPEN', **context)

    for code, versions in sorted(data.items()):
        for lang, (_, units) in versions.items():
            if code.startswith('O'):
                yield from emit('original', code, lang, units)
            else:
                yield from emit('early', code, lang, earlier[lang+'/'+code])
                yield from emit('merged', code, lang, units)


def index_retained(index, row):
    """Keep only unique, same-language prose. A shared label is not a passage."""
    text = row['text'].strip()
    lang = row['lang']
    if (len(text) < (12 if lang == 'zh' else 32) or not row['merged']
            or text.startswith(('#', '|', '<', '$$', r'\[', '\x60\x60\x60'))
            or re.match(r'^(?:- )?(?:预计阅读|Estimated reading)', text, re.I)
            or not re.search(r'[\u4e00-\u9fff]' if lang == 'zh' else '[a-zA-Z]', text)):
        return
    entries = index[lang, text]
    edition = row['edition']
    entries[edition] = None if edition in entries else (
        row['code'], row['block'], row['merged'], row.get('to_blocks'))


def check_retained(index):
    """A preserved sentence can be in the book but unreachable in the comparison."""
    missed = set()
    for (lang, text), entries in index.items():
        target = entries.get('merged')
        if not target:
            continue
        for edition in ('original', 'early'):
            source = entries.get(edition)
            if not source:
                continue
            route = source[3]
            if route is not None:
                linked = any(r.get('scope') in target[2] and target[1] in r.get('now', [])
                             for r in (route, *route.get('also', [])))
            else:
                linked = not set(source[2]).isdisjoint(target[2])
            if not linked:
                missed.add(f'{edition} {lang}/{source[0]}:{source[1]} → '
                           f'{target[0]}:{target[1]} ({", ".join(target[2])})')
    require(not missed, 'retained prose outside comparison links, check review/reading:\n'
            + '\n'.join(sorted(missed)))


def inline_index(expected):
    """Bind exact labels and destinations to a cue or a numbered reasoning step.

    A record can point to an abstract while a sentence links to a specific figure,
    full text or correction. Such exceptions carry their own URL and editorial note.
    """
    require(isinstance(expected, dict), 'incomplete evidence index, expected records keyed by id')
    slots = {}
    for key, record in expected.items():
        for item in record.get('inline', []):
            at = item.get('at')
            require(at in ('anchors', 'limits') or
                    (type(at) is int and 0 < at <= len(record['trace']['zh'])),
                    'invalid inline source position '+key)
            url = item.get('url', record['url'])
            require('url' not in item or (url.startswith('https://') and item.get('why', '').strip()),
                    'explain alternate destination '+key)
            for lang in ('zh', 'en'):
                label = item.get(lang)
                require(isinstance(label, str) and label.strip(), 'missing inline label '+key)
                slot = (key, at, lang, label, url)
                require(slot not in slots, 'duplicate inline source '+key)
                slots[slot] = False
    return slots


def bind_inline(row, slots, lists):
    """Resolve on this sentence only. Neither the next sentence nor a footer counts."""
    text, lang = row['text'], row['lang']
    if row['edition'] != 'merged' or '](' not in text:
        return
    positions = [(key, field) for field, keys in row['cues'].items() for key in keys]
    positions.extend((step['id'], step['step']) for step in row.get('related', ()))
    for match in INLINE.finditer(text):
        label, url = match['label'], match['link'][2:-1]
        if not url.startswith(('https://', 'http://')):
            continue
        if row.get('reading_list'):
            lists[lang][row['code'], url] += 1
            continue
        hits = [(key, at, lang, label, url) for key, at in positions
                if (key, at, lang, label, url) in slots]
        require(len(hits) == 1 and not slots[hits[0]],
                f"unbound or repeated inline source {lang} {row['code']}:{row['block']} {label} {url}")
        slots[hits[0]] = True


def inspect_units(rows, expected, write=None):
    counts, positions, hits = Counter(), set(), set()
    slots = inline_index(expected)
    lists = {'zh': Counter(), 'en': Counter()}
    located = set()
    retained = defaultdict(dict)
    for row in rows:
        index_retained(retained, row)
        bind_inline(row, slots, lists)
        k = (row['edition'], row['lang'])
        counts[k] += 1
        positions.add((k, row['code'], row['block']))
        for field, ids in row['cues'].items():
            hits.update((key, row['lang'], field) for key in ids)
        for step in row.get('related', ()):
            require(row['edition'] == 'merged', 'reasoning step outside the current text')
            located.add((step['id'], row['lang'], step['step'], step['role'],
                         row['code'], row['block']))
        if write:
            write(row)
    require(hits == {(key, lang, field) for key in expected for lang in ('zh', 'en')
                     for field in ('anchors', 'limits')}, 'incomplete evidence cue coverage')
    required = {(key, lang, i, part['role'], key.split('.')[0], part['block'])
                for key, record in expected.items()
                for lang, steps in record['trace'].items()
                for i, part in enumerate(steps, 1)}
    require(located == required, 'check exported reasoning steps '+str(sorted(located ^ required)[:3]))
    missing = [slot for slot, seen in slots.items() if not seen]
    require(not missing, 'missing inline source '+str(missing[:3]))
    require(lists['zh'] == lists['en'], 'unpaired further reading links '+str(
        list((lists['zh'] - lists['en']) or (lists['en'] - lists['zh']))[:3]))
    check_retained(retained)
    return counts, len(positions)
