"""Bind original bibliography positions to editorial decisions and both live passages.

An original reference can be background reading. Its replacement and the evidence for
the current claim can be different works. Keep all three visible in the local review.
"""
import json
import re
from collections import defaultdict

from check_evidence import LANGS, REVIEW, ROOT, ledger_rows, pages
from check_reconstruction import require
from assertions import closest, complete_unit, cue_positions, excerpt, spans

ACTIONS = dict(match='原条目', retain='保留', adapt='修订', restore='补回', replace='另选资料', omit='校正合并')
EVIDENCE = re.compile(r'\[([\w.-]+)\]\(https://')
ROLES = {'reported', 'assumption', 'calculation', 'alternative', 'limit', 'application'}


def trace_context(record, lang, units):
    """Locate each editorial distinction anew. An exercise is not a study finding."""
    key = record['id']
    steps = record.get('trace')
    require(isinstance(steps, list) and steps, 'empty trace '+key)
    result, seen, used_sentences = [], set(), set()
    for step in steps:
        require(isinstance(step, dict) and set(step) - {'unit', 'part'} == {'role', *LANGS}
                and ('unit' not in step or step['unit'] in ('cells', 'event'))
                and ('part' not in step or (step.get('unit') == 'event'
                     and type(step['part']) is int and step['part'] > 0))
                and isinstance(step['role'], str) and step['role'] in ROLES,
                'check reasoning role and both languages for '+key)
        unit = step.get('unit')
        cue = step[lang]
        signature = (cue, step.get('part'))
        require(isinstance(cue, str) and cue.strip() and signature not in seen, 'check cue '+key+' '+lang)
        seen.add(signature)
        matches = []
        for n, text in sorted(units.items()):
            if text.strip() in ('## 来源', '## Sources'):
                break
            if cue not in text or text.lstrip().startswith(('#', '<details')):
                continue
            if text.lstrip().startswith('```') and unit != 'event':
                continue
            matches.extend((n, a, b) for a,b in cue_positions(text, cue)
                           if not unit or complete_unit(text, a, b, unit))
        require(len(matches) == 1, f'{key} {lang} missing or ambiguous reasoning step {cue}')
        n, a, b = matches[0]
        if 'part' in step:
            # Bind the WHOLE original line first. A shared date does not
            # make a reference evidence for its neighbouring event.
            fields = list(re.finditer(r'[^:]+', cue))
            i = step['part']
            require(len(fields) == cue.count(':') + 1 and 0 < i < len(fields)
                    and all(f[0].strip() for f in fields), 'check event part '+key)
            date = fields[0][0].strip()
            body = fields[i][0].strip()
            start = a + fields[i].start() + fields[i][0].index(body)
            result.append(dict(role=step['role'], block=n, unit=unit, date=date,
                               date_start=a, date_end=a+len(date),
                               text=body, start=start, end=start+len(body)))
            continue
        if unit:
            result.append(dict(role=step['role'], block=n, start=a, end=b, unit=unit, text=cue))
            continue
        # A longer quotation can include the entire sentence used by a
        # shorter one. Comparing the strings alone would count it twice.
        sentences = []
        for x, y in spans(units[n]):
            if a < y and b > x:
                require((n, x) not in used_sentences, f'{key} {lang} repeated reasoning step')
                used_sentences.add((n, x))
                sentences.append(units[n][x:y])
        result.append(dict(role=step['role'], block=n, start=a, end=b,
                           text=''.join(sentences).strip()))
    # Two distinct snippets can pick up the very same sentence. Do not
    # count it twice or present it as both the source and a separate test.
    contexts = {(step['block'], step['text']) for step in result}
    require(len(contexts) == len(result), f'{key} {lang} repeated reasoning step')
    # A date and fact in one row must stay paired with that row's qualification.
    # Reject shuffling either column, even if every cue still occurs exactly once.
    pending = None
    for part in result:
        if pending is not None:
            row = units[pending['block']]
            mid = row[pending['end']:part['start']]
            require(part.get('unit') == 'cells' and part['block'] == pending['block']
                    and part['role'] in ('limit', 'application') and mid.strip() == '|'
                    and '\n' not in mid, f'{key} {lang} check same-row qualification')
            pending = None
        elif part.get('unit') == 'cells':
            require(part['role'] == 'reported', f'{key} {lang} check table fact')
            pending = part
    require(pending is None, f'{key} {lang} missing table qualification')
    return result


def bibliography(data):
    names = {path: code for code, both in data.items() if not code.startswith('O')
             for path, _ in both.values()}
    origins = {path: code for code, both in data.items() if code.startswith('O')
               for path, _ in both.values()}
    same = {r['original']: r['destination'] for r in ledger_rows('exact-citations.tsv')}
    changes = ledger_rows('citations.tsv')
    inventory = {}
    for lang in LANGS:
        different = {(r['original'], (r['old_source_en'] if lang == 'en' else '') or r['old_source']): r
                     for r in changes}
        current = {p[3:]: refs for p, refs, _ in pages(ROOT, lang)}
        for path, refs, _ in pages(ROOT/'old/m1', lang):
            for index, ref in enumerate(refs, 1):
                page = path[3:]
                key = origins[path][1:]+'-'+str(index)
                row = different.get((page, ref))
                if row:
                    target, action, work = row['candidate'], row['action'], row['current_source']
                else:
                    target, action, work = same.get(page), 'match', ref
                require(work in current.get(target, ()), 'unresolved bibliography '+lang+' '+key)
                code = names[lang+'/'+target]
                entry = inventory.setdefault(key, dict(action=action, code=code, original={}, work={}))
                require((entry['action'], entry['code']) == (action, code), 'bilingual decision '+key)
                entry['original'][lang] = ref
                entry['work'][lang] = work
    require(len(inventory) == 183 and all(e['original'].keys() == set(LANGS) for e in inventory.values()),
            'check original bibliography positions in both languages')
    return inventory


def heads(data, key, record):
    def link(code, label, root):
        a, b = (root+data[code][l][0] for l in LANGS)
        return f'[{label}]({a}) [EN]({b})'
    old = link('O'+key.split('-')[0], key, '../old/m1/src/')
    title = re.split(r'https?://', record['original']['zh'])[0].rstrip(' (')
    new = link(record['code'], ACTIONS[record['action']]+' · '+record['code'], '../src/')
    return old, title, new


def locate(record, data, found):
    """A name nearby, a heading alone, or a phrase in just one language is insufficient."""
    key = record['id']
    code = key.split('.')[0]
    positions, extracts, trace, cues = {}, {}, {}, {}
    common = None
    for i, lang in enumerate(LANGS):
        phrase = record['anchors'][i]
        limit = record.get('limits', ('', ''))[i]
        path, units = data[code][lang]
        matches, figures = [], []
        for n, text in units.items():
            if code.endswith('fr') and text.strip() in ('## 来源', '## Sources'):
                break
            if (not text.lstrip().startswith('#') and cue_positions(text, phrase)
                    and cue_positions(text, limit)):
                # A dated event can be taught solely in a diagram. Prefer the
                # full explanation when the timeline also repeats it.
                (figures if text.lstrip().startswith('```mermaid') else matches).append(n)
        matches = matches or figures
        require(len(matches) == 1, 'ambiguous or missing evidence '+key+' '+path)
        positions[lang] = n = matches[0]
        extracts[lang] = excerpt(record, units[n], i)
        cues[lang] = dict(short=closest(record, extracts[lang], i), full=closest(record, units[n], i))
        trace[lang] = trace_context(record, lang, units)
        scopes = found[code][lang][n].keys() - {'label'}
        common = scopes if common is None else common & scopes
    require(len(common) == 1, 'unaligned evidence scope '+key)
    # A later application may belong to a different section than its citation.
    # Match each pair by the authored topic, never by absolute block number.
    for i, pair in enumerate(zip(*(trace[lang] for lang in LANGS), strict=True), start=1):
        scopes = [found[code][lang][step['block']].keys() - {'label'}
                  for lang, step in zip(LANGS, pair, strict=True)]
        shared = set.intersection(*scopes)
        require(len(shared) == 1, f'{key} step {i} unaligned topics {scopes}')
        for step in pair:
            step['scope'] = next(iter(shared))
    return dict(id=key, scope=common.pop(), position=positions, url=record['url'], trace=trace,
                excerpt=extracts, cues=cues, anchors=record['anchors'], limits=record['limits'],
                reader=record.get('reader'), inline=record.get('inline', []),
                check=record['check'], boundary=record['boundary'])


def citation(evidence):
    url = evidence['url'].replace('(', '%28').replace(')', '%29')
    return f"[{evidence['id']}]({url}) → {evidence['scope']}"


def inspect(ledger, data, links, expected, records):
    seen, notes = {}, set()
    for line in ledger.splitlines():
        if not line.startswith('| ') or line.startswith('| 原稿位置 '):
            continue
        cells = [part.strip() for part in line.strip('|').split('|')]
        require(len(cells) == 6 and all(cells), 'incomplete attribution '+line)
        origin, title, source, target, citations, reason = cells
        key = origin[1:].split(']')[0]
        require(key in expected and key not in seen, 'unknown or repeated citation '+key)
        entry = expected[key]
        require((origin, title, target) == heads(data, key, entry), 'citation source or decision '+key)
        require(source in links and source.split('.')[0] == 'O'+key.split('-')[0],
                'original scope for '+key)
        keys = EVIDENCE.findall(citations)
        require(keys and len(set(keys)) == len(keys) and set(keys) <= records.keys(),
                'invalid evidence for '+key)
        items = [records[k] for k in keys]
        require(citations == ' · '.join(map(citation, items)), 'evidence moved or changed for '+key)
        require(reason not in notes and reason not in cells[:-1], 'repeated attribution note '+key)
        notes.add(reason)
        seen[key] = dict(entry, source=source, decision=ACTIONS[entry['action']], reason=reason,
                         items=keys)
    require(seen.keys() == expected.keys(), 'missing attributions '+str(sorted(expected.keys()-seen.keys())))
    return seen


def check_timelines(data, records):
    """Check coverage in both directions. Locating every existing reference
    cannot catch a new event which has no reference. Keep classroom clocks
    separate from historical dates. Matching locations do not verify a date.
    """
    cited = defaultdict(list)
    for key, record in records.items():
        for lang, steps in record['trace'].items():
            for i, step in enumerate(steps):
                if step.get('unit') == 'event':
                    require(step['role'] == 'reported', 'timeline attribution '+key)
                    cited[key.partition('.')[0], lang, step['block']].append(
                        (step['start'], step['end'], key, i))

    for code, translations in data.items():
        if code.startswith('O'):
            continue
        aligned = {}
        for lang, (path, blocks) in translations.items():
            shape = []
            for n, text in blocks.items():
                if not re.match(r'\x60{3}mermaid\s+timeline[ \t]*\r?\n', text.lstrip()):
                    continue
                rows = []
                for a, b in spans(text):
                    line = text[a:b].strip()
                    if line in ('\x60\x60\x60mermaid', 'timeline', '\x60\x60\x60', '') or line.startswith('title '):
                        continue
                    label = line.partition(':')[0].strip()
                    if code in ('N01', 'P01') and re.fullmatch(
                            r'开始|Start|第(?:[一二三四]分钟末|\d+分钟)|Minute \d+', label):
                        continue
                    start = a + text[a:b].index(line)
                    message = f'{path} block {n} timeline {line}'
                    require(complete_unit(text, start, start+len(line), 'event'), message)
                    # One work may support the whole line. If the date is
                    # shared by two different accounts, check EACH clause.
                    fields = line.split(':')
                    cursor = start + len(fields[0]) + 1
                    row = []
                    for field in fields[1:]:
                        left = cursor + len(field) - len(field.lstrip())
                        right = cursor + len(field.rstrip())
                        hits = sorted((key, i) for p, q, key, i in cited[code, lang, n]
                                      if p <= left and right <= q)
                        require(left < right and hits, 'missing source for '+message)
                        row.append(hits)
                        cursor += len(field) + 1
                    rows.append(row)
                if rows:
                    shape.append(rows)
            aligned[lang] = shape
        require(aligned['zh'] == aligned['en'], 'unaligned timeline events '+code)


def evidence_index(data, found):
    records = {r['id']: locate(r, data, found) for r in json.loads((REVIEW/'sources.json').read_text())}
    check_timelines(data, records)
    return records


def attributions(data, found, links):
    records = evidence_index(data, found)
    entries = inspect((REVIEW/'attributions.md').read_text(), data, links,
                      bibliography(data), records)
    return records, entries
