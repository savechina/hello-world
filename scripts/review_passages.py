"""Build a private, offline original-first reading desk outside the book output."""
import csv
import json
import re
from bisect import bisect_right
from collections import Counter, defaultdict
from pathlib import Path

from passage_map import HEAD, ROOT, inventory
from check_reading import datasets, readings, page_id, select, is_label
from compare_editions import build as build_comparison
from early_passages import bind_splits

STRUCTURE = re.compile(r'---|</details>|<details>\s*<summary>[^<]+</summary>')


def sections(page):
    path = Path(page).with_suffix('.md')
    source = (ROOT/'src'/path).read_text()
    heads = list(HEAD.finditer(source))
    ids = re.findall(r'<h[1-6] id="([^"]+)"', (ROOT/'book'/page).read_text())
    result = {}
    for i,(key,head) in enumerate(zip(ids, heads, strict=True)):
        end = heads[i+1].start() if i+1 < len(heads) else len(source)
        body = source[head.start():end].strip()
        if page.endswith('/learning_path.html'):
            # A saved knowledge check should show only its own practice set.
            parts = re.split(r'(?m)^(?=<details class="practice" id=")', body)
            body = parts[0].strip()
            for card in parts[1:]:
                name = card.split('id="', 1)[1].split('"', 1)[0]
                result[name] = card.strip()
        result[key] = body
    return result


def locate(rows, texts):
    """Find wording in other sections without changing routes or judging equivalence."""
    for lang in ('zh/', 'en/'):
        refs, offsets, parts = [], [], []
        size = 0
        for page, headings in texts.items():
            if not page.startswith(lang):
                continue
            for key, section in headings.items():
                body = section.partition('\n')[2]
                if not body:
                    continue
                refs.append(page+'#'+key)
                offsets.append(size)
                # Keep word boundaries, signs, numbers, case and punctuation.
                parts.append(' '.join(body.split()))
                size += len(parts[-1])+1
        corpus = '\0'.join(parts)

        def find(phrase):
            if not phrase:
                return []
            at = corpus.find(phrase)
            hits = []
            while at >= 0:
                hits.append(refs[bisect_right(offsets, at)-1])
                at = corpus.find(phrase, at+len(phrase))
            return list(dict.fromkeys(hits))

        repeated = Counter(r['original'] for r in rows if r['page'].startswith(lang))
        for row in rows:
            if not row['page'].startswith(lang):
                continue
            original = row['original']
            page, key = row['target'].split('#')
            if STRUCTURE.fullmatch(original):
                row.update(match='markup', alternatives=[])
                continue
            if repeated[original] >= 3:
                row.update(match='repeated', alternatives=[])
                continue
            if original in texts[page][key].partition('\n')[2]:
                row.update(match='section', alternatives=[])
                continue
            phrase = ' '.join(original.split())
            hits = find(phrase)
            kind = 'whole'
            if not hits:
                kind = 'fragment'
                for sentence in re.split(r'(?<=[。！？])|(?<=[.!?])\s+', phrase):
                    if len(sentence) >= (18 if lang == 'zh/' else 50):
                        places = find(sentence)
                        if len(places) <= 3:
                            hits.extend(places)
            row.update(match=kind if hits else 'unresolved',
                       alternatives=list(dict.fromkeys(x for x in hits if x != row['target'])))


def retained_location(row, destinations, following=None):
    """Locate the words in a linked group on the routed page, using context for repeated leads."""
    lang = row['page'][:2]
    target = row['target'].split('#', 1)[0].removesuffix('.html') + '.md'
    candidates = {}
    for key in row['links']:
        entry = destinations.get(lang+'/'+key)
        if not entry or entry['page'] != target:
            continue
        blocks = dict(entry['blocks'])
        for pos, block in blocks.items():
            if block not in (row['original'], '> '+row['original']):
                continue
            if following is not None and blocks.get(pos+1) != following:
                continue
            # Two overlapping editorial groups can point to the same physical paragraph.
            candidates.setdefault(pos, key)
    if len(candidates) != 1:
        raise ValueError('expected one linked scope position for '+row['id']+
                         ' (check the following formula or record a revision)')
    pos, key = candidates.popitem()
    return key, pos


def bind_passages(rows, destinations):
    """Account for each source paragraph exactly once, without judging equivalence."""
    uses = {}
    folds = {}
    occurrences = Counter((r['page'], r['original']) for r in rows)
    totals = Counter()
    for index, row in enumerate(rows):
        page, text, sid = row['page'], row['original'], row['id']
        if row.get('match') == 'markup' or STRUCTURE.fullmatch(text):
            if row.get('revision') or row.get('note'):
                raise ValueError('formatting counted as prose '+sid)
            if text == '---':
                row['structure'] = 'divider'
            elif text == '</details>':
                opening = folds.pop(page, None)
                if not opening or not opening['contents']:
                    raise ValueError('empty or unmatched original disclosure '+sid)
                opening['partner'] = sid
                row.update(structure='close', partner=opening['id'], contents=opening['contents'])
            elif re.fullmatch(r'<details>\s*<summary>[^<]+</summary>', text):
                if page in folds:
                    raise ValueError('check nested original disclosure '+sid)
                row.update(structure='open', contents=[])
                folds[page] = row
            else:
                raise ValueError('unrecognized original markup '+sid)
            totals['structure'] += 1
            continue

        if page in folds:
            folds[page]['contents'].append(sid)
        if row.get('revision'):
            totals['revised'] += 1
            continue

        following = None
        if (occurrences[page, text] > 1 and index+1 < len(rows)
                and rows[index+1]['page'] == page and rows[index+1]['original'].startswith('$')):
            following = rows[index+1]['original']
        key, pos = retained_location(row, destinations, following)
        entry = destinations[page[:2]+'/'+key]
        location = entry['page'], pos
        if location in uses:
            raise ValueError(f'same retained paragraph for {uses[location]} and {sid}')
        uses[location] = sid
        row['retained'] = (key, pos)
        totals['retained'] += 1
    if folds:
        raise ValueError('unclosed original disclosure '+next(iter(folds.values()))['id'])
    return totals


def bind_rewrites(rows, destinations, changes):
    """Keep a specific rationale and a same-language excerpt after a literal match is edited."""
    by_id = {row['id']: row for row in rows}
    for change in changes:
        sid = change['original']
        row = by_id.get(sid)
        if not row or row.get('note') or row.get('revision'):
            raise ValueError('unknown, verbatim or duplicate revision '+sid)
        code = change['scope']
        dest = destinations.get(row['page'][:2]+'/'+code)
        if code not in row['links'] or not dest:
            raise ValueError('revision outside mapped scope '+sid)
        if (change['round'] not in ('discovery', 'previous', 'fusion', 'practice', 'examples', 'review')
                or not (change['reason'] or '').strip()):
            raise ValueError('explain revision '+sid)
        paragraphs = dict(dest['blocks'])
        nums = sorted(select(change['blocks'], paragraphs))
        if all(is_label(paragraphs[i]) for i in nums):
            raise ValueError('revision needs prose, not just a heading or control '+sid)
        row['revision'] = dict(scope=code, page=dest['page'], reason=change['reason'],
                               blocks=[(i, paragraphs[i]) for i in nums])


def bind_discoveries(rows, destinations):
    """Pair actual prompts with the next insight on the same original page.

    Locate the two independently. A rewritten exercise may now span pages, or
    use a prose example instead of a marked stop. This checks traceability only.
    """
    prompts = {'zh': '> **停下来想一想**', 'en': '> **Stop and Think**'}
    insights = {'zh': '**你刚才发现了什么**', 'en': '**What did you just discover?**'}
    pending = None
    counts = Counter()
    for row in rows:
        lang, original = row['page'][:2], row['original']
        question = original.startswith(prompts[lang])
        if not question and not original.startswith(insights[lang]):
            continue
        if question:
            if pending:
                raise ValueError('missing original insight after '+pending['id'])
            pending = row
        elif pending is None or pending['page'] != row['page']:
            raise ValueError('orphan original insight '+row['id'])
        if 'revision' not in row:
            exact = [(key, pos) for key in row['links']
                     for pos, block in destinations[lang+'/'+key]['blocks'] if block == original]
            if len(exact) != 1:
                raise ValueError('locate original discovery or record a revision '+row['id'])
            row['exact'] = exact[0]
        if not question:
            pending['insight'] = row['id']
            counts[pending['page']] += 1
            pending = None
    if pending:
        raise ValueError('missing original insight after '+pending['id'])
    return counts


def original_records(units, register, links):
    """Read both sides of a rewrite without requiring generated HTML."""
    rows = []
    ledger_notes = {}
    destinations = {}
    for code, langs in register.items():
        for lang, locations in langs.items():
            page, paragraphs = units[code][lang]
            for pos, entries in sorted(locations.items()):
                for key, pair in entries.items():
                    if key == 'label':
                        continue
                    ledger_notes[key] = ' '.join(pair)
                    if not code.startswith('O'):
                        # A source and an editorial scope can have the same name but different text.
                        entry = destinations.setdefault(lang+'/'+key, dict(page=page, blocks=[]))
                        entry['blocks'].append((pos, paragraphs[pos]))
    ledger = json.loads((ROOT/'review/reused.json').read_text())
    reused = {k:e['impact'] for e in ledger for lang in ('zh','en') for k in e[lang]['blocks']}
    for row in inventory():
        row['note'] = reused.get(row['id'], '')
        lang = row['page'][:2]
        line = int(row['id'].rsplit(':L', 1)[1])
        coverage = register.get(page_id(row['page'], True), {}).get(lang, {})
        row['reviews'] = list(coverage.get(line, {}))
        row['links'] = list(dict.fromkeys(k for review in row['reviews'] for k in links[review]))
        if not row['links']:
            raise ValueError('no editorial destinations for '+row['id'])
        rows.append(row)
    if sum(bool(r['note']) for r in rows) != len(reused):
        raise ValueError('unmapped reviewed passage')
    with (ROOT/'review/rewritten.tsv').open(encoding='utf-8', newline='') as stream:
        bind_rewrites(rows, destinations, csv.DictReader(stream, delimiter='\t'))
    counts = bind_discoveries(rows, destinations)
    pairs = {lang: {p[3:]: n for p, n in counts.items() if p.startswith(lang+'/')}
             for lang in ('zh', 'en')}
    if pairs['zh'] != pairs['en'] or len(pairs['zh']) != 54 or sum(pairs['zh'].values()) != 116:
        raise ValueError('check original discovery pairs in both languages')
    coverage = bind_passages(rows, destinations)
    routes, allowed = defaultdict(dict), {}
    for row in rows:
        page = row['page'][:3] + page_id(row['page'], True)
        line = int(row['id'].rsplit(':L', 1)[1])
        if 'retained' in row:
            key, n = row['retained']
            hit = dict(kind='retained', scope=key, now=[n])
        elif 'revision' in row:
            edit = row['revision']
            hit = dict(kind='revised', scope=edit['scope'], now=[n for n, _ in edit['blocks']],
                       why=edit['reason'])
        else:
            hit = dict(kind=row['structure'])
        routes[page][line] = hit
        allowed[page, line] = row['links']
        row['also'] = hit.setdefault('also', [])
    bind_splits(routes, register, units, allowed, original=True)
    return routes, rows, destinations, ledger_notes, coverage


def build():
    units, links, prior = datasets(), {}, {}
    register = readings(units, links, prior)
    _, rows, destinations, ledger_notes, coverage = original_records(units, register, links)
    print(sum('insight' in row for row in rows), 'original prompt/insight pairs located,',
          sum('exact' in row for row in rows), 'unchanged parts. No semantic verdict.')
    print(sum('revision' in row for row in rows), 'registered revisions with reasons')
    texts = {}
    for path in sorted((ROOT/'src').glob('*/**/*.md')):
        page = path.relative_to(ROOT/'src').with_suffix('.html').as_posix()
        if page.startswith(('zh/', 'en/')) and page not in texts:
            texts[page] = sections(page)
    for row in rows:
        page, key = row['target'].split('#')
        if key not in texts[page]:
            raise ValueError(row['target'])
        if row['note'] and row['original'] not in texts[page][key]:
            raise ValueError('source block missing from specific section '+row['id'])
    locate(rows, texts)
    print(f"Original blocks, {coverage['retained']} matched in context, "
          f"{coverage['revised']} revisions, {coverage['structure']} structural blocks. "
          "Checks destinations, not meaning.")
    print('Text search only:', Counter(r['match'] for r in rows))
    print('Without same block on routed page:', Counter(
        r['match'] for r in rows if not r['identical_lines_on_page']))
    dest = ROOT/'build'/'passages.html'
    dest.parent.mkdir(exist_ok=True)
    data = json.dumps([rows,texts,ledger_notes,destinations], ensure_ascii=False).replace('<',r'\u003c')
    dest.write_text((ROOT/'scripts/passages.html').read_text().replace('/*DATA*/', data))
    print(len(rows),'original blocks,',sum(bool(r['note']) for r in rows),
          'explicitly protected in reviewed sections', dest)
    build_comparison(units, register, links, prior)


if __name__ == '__main__':
    build()
