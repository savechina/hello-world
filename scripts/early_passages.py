"""Trace early candidate passages to the current text. Locating text is not a finding of equivalence."""
from collections import Counter, defaultdict
from csv import DictReader
import posixpath

from check_reading import READINGS, is_label, require, select
from validate_book import LINK_RE, strip_code


def chapter_destinations(blocks):
    """Record the first occurrence of each Markdown destination on this page."""
    links = {}
    for i, text in blocks.items():
        for match in LINK_RE.finditer(strip_code(text)):
            path = match[1].partition('#')[0]
            if path.endswith('.md') and ':' not in path and not path.startswith('/'):
                links.setdefault(posixpath.normpath(path), i)
    return links


def check_destinations(earlier, pages):
    """Compare the same page in each language. Section IDs and URLs are checked separately."""
    count = Counter()
    for page, blocks in earlier.items():
        old = chapter_destinations(blocks)
        current = chapter_destinations(pages[page]['blocks'])
        lost = [f'#{index} → {path}' for path, index in old.items() if path not in current]
        require(not lost, f'{page}: review missing earlier reading links {lost}')
        count[page.split('/')[0]] += len(old)
    return count


def positions(ranges, language, available):
    spans = ranges.split('/')
    require(len(spans) in (1, 2), 'use one range or zh/en ranges')
    span = spans[-language]
    return [] if span == '-' else sorted(select(span, available))


def bind_splits(rows, register, data, allowed, *, original, ledger=None):
    """Add a second reading position without counting a second source block.

    'rows' holds the primary record for each (language/code, line or block).
    Restrict each additional excerpt to its previously reviewed scope.
    """
    if ledger is None:
        ledger = (READINGS/'splits.tsv').read_text(encoding='utf-8').splitlines()
    reader = DictReader(ledger, delimiter='\t')
    require(reader.fieldnames == ['source', 'before', 'scope', 'now', 'reason'], 'check splits.tsv columns')
    for line, item in enumerate(reader, 2):
        at = f'splits.tsv:{line} '
        require(None not in item and all(v and v.strip() == v for v in item.values()), at+'missing cell')
        code, scope = item['source'], item['scope']
        if code.startswith('O') != original:
            continue
        dest = scope.split('.')[0]
        require(dest in data and not dest.startswith('O'), at+'unknown destination '+scope)
        require(len(item['reason']) >= 8, at+'explain the split')
        used = False
        for j, lang in enumerate(('zh', 'en')):
            page = lang+'/'+code
            require(page in rows, at+'unknown source '+page)
            old = positions(item['before'], j, rows[page])
            blocks = data[dest][lang][1]
            new = positions(item['now'], j, blocks)
            require(bool(old) == bool(new), at+'pair both positions in '+lang)
            if not old:
                continue
            used = True
            require(all(scope in register[dest][lang][n] for n in new), at+'outside scope '+scope)
            require(any(not is_label(blocks[n]) for n in new), at+'only a heading')
            for n in old:
                row = rows[page][n]
                require(row.get('scope') and scope in allowed[page, n], at+'check source '+str(n))
                also = row.setdefault('also', [])
                require(scope != row['scope'] and all(r['scope'] != scope for r in also),
                        at+'duplicate destination '+scope)
                also.append(dict(scope=scope, now=new, why=item['reason']))
        require(used, at+'no language selected')
    if not original:
        for page, entries in rows.items():
            for n, row in entries.items():
                if row['kind'] != 'label':
                    actual = {row['scope'], *(r['scope'] for r in row.get('also', []))}
                    require(actual == set(allowed[page, n]), f'check early split {page} {n}')


def verbatim(earlier, pages, locations):
    """Give a physical position at most one use, even for repeated sentences."""
    scopes = defaultdict(list)
    for lang, table in locations.items():
        for scope, sources in table.items():
            for code, indices in sources.items():
                for i in indices:
                    scopes[lang+'/'+code, i].append(scope)
    used = set()
    result = defaultdict(dict)
    for page, texts in sorted(earlier.items()):
        lang = page.split('/')[0]
        counts = Counter(texts.values())
        for i, text in sorted(texts.items()):
            require(scopes[page, i], f'unlocated early passage {page} {i}')
            if is_label(text):
                result[page][i] = dict(kind='label')
                continue
            following = texts.get(i+1, '')
            pair = counts[text] > 1 and following.startswith('$')
            matches = {}
            for scope in scopes[page, i]:
                dest = lang+'/'+scope.split('.')[0]
                blocks = pages[dest]['blocks']
                allowed = pages[dest]['index'][scope]
                for n in allowed:
                    if blocks[n] != text or (dest, n) in used:
                        continue
                    if pair and (n+1 not in allowed or blocks[n+1] != following):
                        continue
                    matches.setdefault((dest, n), scope)
            if len(matches) == 1:
                (dest, n), scope = matches.popitem()
                used.add((dest, n))
                result[page][i] = dict(kind='exact', scope=scope, now=[n])
            else:
                result[page][i] = dict(kind='changed')
    return dict(result)


def trace(earlier, pages, locations, ledger):
    """Account for every non-label block, even if a whole page is absent from the ledger."""
    result = verbatim(earlier, pages, locations)
    reader = DictReader(ledger, delimiter='\t')
    require(reader.fieldnames == ['page', 'early', 'scope', 'current', 'reason'], 'check early ledger columns')
    for line, row in enumerate(reader, 2):
        tag = f'early-changes.tsv:{line} '
        require(None not in row and all(v and v.strip() == v for v in row.values()), tag+'missing cell')
        code, scope = row['page'], row['scope']
        require(len(row['reason']) >= 8 and any(c.isalpha() for c in row['reason']), tag+'explain the change')
        any_source = False
        for j, lang in enumerate(('zh', 'en')):
            page = lang+'/'+code
            dest = lang+'/'+scope.split('.')[0]
            allowed = locations[lang].get(scope, {}).get(code)
            require(page in earlier and allowed and dest in pages, tag+'unknown source or scope '+scope)
            try:
                old = positions(row['early'], j, earlier[page])
                new = positions(row['current'], j, pages[dest]['blocks'])
            except ValueError as exc:
                raise ValueError(tag+lang+' '+str(exc)) from exc
            require(bool(old) == bool(new), tag+'pair both positions in '+lang)
            if not old:
                continue
            any_source = True
            require(set(old).issubset(allowed), tag+'outside early scope '+scope)
            group = pages[dest]['index'][scope]
            require(set(new).issubset(group), tag+'outside current scope '+scope)
            require(any(not is_label(pages[dest]['blocks'][n]) for n in new), tag+'only a heading')
            for i in old:
                hit = result[page][i]
                require(hit['kind'] == 'changed', tag+f'duplicate or unchanged {page} {i}')
                hit.update(kind='edited', scope=scope, now=new, why=row['reason'])
        require(any_source, tag+'no language selected')
    for page, entries in result.items():
        missing = [i for i, v in entries.items() if v['kind'] == 'changed']
        require(not missing, f'read changed early blocks {page} {missing}')
    return result
