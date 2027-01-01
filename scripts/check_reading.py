"""Locate editorial arguments in both manuscripts. Scope is not an external verdict."""
from collections import Counter, defaultdict
import argparse
import csv
import hashlib
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory

from attributions import attributions
from check_evidence import LANGS, ROOT, inventory
from check_reconstruction import first_attempt, require, retry
from check_review import PATHS
from check_teaching import GUIDES
from passage_map import blocks

READINGS = ROOT/'review/reading'


def page_id(page, old):
    parts = page.split('/')[1:]
    if len(parts) == 1:
        code = parts[0][:-3]
        require(code in GUIDES, 'unregistered guide '+page)
    else:
        folder, file = parts
        if old and folder == 'common-sense':
            folder = 'craft'
        prefix, = [p for p, name in PATHS.items() if name == folder]
        code = prefix+file[:2]
    return ('O' if old else '')+code


def datasets():
    data = defaultdict(dict)
    for row in inventory():
        if row['kind'] != 'passage':
            continue
        page = row['page']
        unit = data[page_id(page, False)].setdefault(row['lang'], (page, {}))
        require(unit[0] == page, 'ambiguous page '+page)
        unit[1][row['block']] = row['text']
    for lang in LANGS:
        base = ROOT/'old/m1/src'
        for path in (base/lang).rglob('*.md'):
            page = path.relative_to(base).as_posix()
            code = page_id(page, True)
            require(lang not in data[code], 'duplicate page '+page)
            data[code][lang] = (page, dict(blocks(path.read_text())))
    require(len(data) == 74+69, 'expected 74 candidate pairs and 69 original pairs')
    return data


def select(ranges, positions):
    selected = set()
    for part in ranges.split(','):
        require(re.fullmatch(r'[0-9]+(?:-[0-9]+)?', part), 'invalid scope '+part)
        ends = list(map(int, part.split('-')))
        lo, hi = ends[0], ends[-1]
        require(lo <= hi and lo in positions and hi in positions, 'check endpoints '+part)
        scope = {i for i in positions if lo <= i <= hi}
        require(not selected.intersection(scope), 'overlapping range '+part)
        selected.update(scope)
    return selected


def is_label(text):
    return bool(re.fullmatch(r'#{1,6} [^\n]+|<details[^>]*>\s*<summary>[^<]+</summary>|---', text))


def check_repeated_prose(page, units):
    """Catch paragraphs pasted twice during a merge, ignoring line wrapping."""
    previous = None
    for pos, text in sorted(units.items()):
        normalized = ' '.join(text.split())
        if previous and not is_label(text) and normalized == previous[1]:
            raise ValueError(f'{page} blocks {previous[0]} and {pos}: consecutive duplicate paragraph')
        previous = (pos, normalized)


def check_exercises(code, lang, page, units, coverage, ledger):
    slug = page[3:]
    link = f'| [{code}](../../src/zh/{slug}) [EN](../../src/en/{slug}) | '
    first = [s for s in ledger.splitlines() if s.startswith(link)]
    require(len(first) == 1 and all(s.strip() for s in first[0].removeprefix(link).rstrip('|').split('|'))
            and first[0].count('|') == 4, 'missing first work '+code)
    raw = (ROOT/'src'/page).read_text()
    for key, pair in (('R1', first_attempt(raw, lang, slug)), ('R2', retry(raw, lang))):
        entry = code+'.'+key
        body = '\n\n'.join(t for i, t in units.items() if entry in coverage.get(i, {}))
        for part in pair:
            require(part in body, f'{page} {entry} needs the current question and solution')


def inspect(ledger, data, links=None, prior=None):
    result = {}
    ids = set()
    for part in ledger.split('\n## ')[1:]:
        header, _, body = part.partition('\n')
        if header.startswith('先做题'):
            continue
        code = header.split()[0]
        require(code in data and code not in result, 'unknown or repeated page '+code)
        original = code.startswith('O')
        prefix = '../../old/m1/src/' if original else '../../src/'
        result[code] = {}
        rows = []
        for line in body.splitlines():
            if not line.startswith('| ') or line.startswith('| 编号 '):
                continue
            cells = [s.strip() for s in line.strip('|').split('|')]
            require(len(cells) == 5 and all(cells), 'incomplete reading row '+line)
            key, positions, argument, limit = cells[:4]
            require(key not in ids and re.fullmatch(re.escape(code)+r'\.[\w-]+', key)
                    and argument != limit, 'review reading ID or reasoning '+key)
            ids.add(key)
            if original:
                targets = cells[4].split()
                require(len(set(targets)) == len(targets) and all(
                    re.fullmatch(r'[a-zMCPSLN][\w-]*\.[\w-]+', t) for t in targets
                ), 'invalid or repeated destination '+key)
                if links is not None:
                    links[key] = targets
            elif prior is not None:
                require(key not in prior, 'duplicate early mapping '+key)
                prior[key] = cells[4]
            bounds = positions.split('/')
            require(len(bounds) in (1, 2), 'bilingual scope '+key)
            rows.append((key, bounds, argument, limit))
        for index, lang in enumerate(LANGS):
            page, units = data[code][lang]
            require('('+prefix+page+')' in header, 'missing page link '+page)
            coverage = defaultdict(dict)
            for key, bounds, argument, limit in rows:
                try:
                    chosen = select(bounds[-index], units)
                except ValueError as error:
                    raise ValueError(f'{page} {key} {error}') from error
                for i in chosen:
                    coverage[i][key] = (argument, limit)
            for i, t in units.items():
                if i not in coverage:
                    require(not original and is_label(t), f'{page} uncovered {i} {t[:50]}')
                    coverage[i]['label'] = ('标题或折叠入口', '内容随所在小节核对')
            if re.fullmatch(r'[MCPSLN]\d\d', code):
                check_exercises(code, lang, page, units, coverage, ledger)
            result[code][lang] = coverage
    return result


def check_destinations(found, links):
    """An old unit may be split across paths. Each named new scope must exist in both languages."""
    for lang in LANGS:
        names = {key for code, rows in found.items() if not code.startswith('O')
                 for entries in rows[lang].values() for key in entries if key != 'label'}
        for source, targets in links.items():
            for target in targets:
                require(target in names, f'{lang} {source} missing destination {target}')


def check_guides(manifest, root):
    expected = {f'{lang}/{guide}.md' for lang in LANGS for guide in GUIDES}
    require(set(manifest) == expected, 'expected a reading snapshot for every guide')
    for page in sorted(expected):
        actual = hashlib.sha256((root/page).read_bytes()).hexdigest()
        require(manifest[page] == actual, 'reassess edited guide and its reading references: '+page)


ATTEMPT_LEVELS = {'重建': 'reconstruction', '解释': 'explanation', '近用': 'near application',
                  '纠错': 'error detection', '条件迁移': 'transfer design', '创作方案': 'creation plan'}


def check_attempts(ledger, data, found):
    """Require two worked editorial notes per pair. Real reader outcomes are separate."""
    expected = {(code, lang) for code in data if re.fullmatch(r'[MCPSLN]\d\d', code)
                for lang in LANGS}
    levels = {}
    for line in ledger.splitlines():
        if not line.startswith('| ') or line.startswith('| 章节和语言 '):
            continue
        cells = [part.strip() for part in line.strip('|').split('|')]
        require(len(cells) == 7 and all(cells), 'unfinished exercise review '+line)
        link, question, work, risk, transfer, source, status = cells
        key = re.match(r'\[([MCPSLN]\d\d) (zh|en)\]', link)
        require(key and key.groups() in expected and key.groups() not in levels,
                'invalid or repeated exercise review '+link)
        code, lang = pair = key.groups()
        path, units = data[code][lang]
        headings = ('自己重新发明', 'Reinvent It Yourself') if code.startswith('M') else ('知识检查', 'Knowledge check')
        heading = headings[LANGS.index(lang)]
        anchor = heading.lower().replace(' ', '-')
        require(link == f'[{code} {lang}](../src/{path}#{anchor})' and '## '+heading in units.values(),
                'incorrect exercise link '+link)
        names = {k for loc in found[code][lang].values() for k in loc}
        subject = re.fullmatch(r'\[([\w.-]+)\]\(reading/'+PATHS[code[0]]+r'\.md\)', source)
        require(subject and subject[1] in names - {'label', code+'.R1', code+'.R2'}
                and {code+'.R1', code+'.R2'} <= names, 'missing lesson or exercises for '+link)
        require(len({question, work, risk, transfer}) == 4, 'repeated exercise explanation '+link)
        allowed = {f'PASS · {zh if lang == "zh" else en}': zh for zh, en in ATTEMPT_LEVELS.items()}
        require(status in allowed, 'unresolved exercise review '+link)
        levels[pair] = allowed[status]
    require(levels.keys() == expected, 'missing exercise reviews '+str(sorted(expected-levels.keys())))
    for code, lang in expected:
        require(levels[code, lang] == levels[code, 'zh'], 'different exercise levels '+code)
    return len(levels)


def readings(data, links=None, prior=None):
    if links is None:
        links = {}
    result = {}
    for code, languages in data.items():
        if not code.startswith('O'):
            for page, units in languages.values():
                check_repeated_prose(page, units)
    for path in sorted(READINGS.glob('*.md')):
        if path.stem == 'README':
            continue
        part = inspect(path.read_text(), data, links, prior)
        require(not result.keys() & part.keys(), 'repeated argument inventory '+str(path))
        result.update(part)
    check_destinations(result, links)
    return result


TOPIC = re.compile(r'(?<![a-zA-Z0-9_])(?:[MNPSLC](?:\d{2}|fr)|'
                   + '|'.join(map(re.escape, GUIDES)) + r')\.[a-zA-Z][a-zA-Z0-9_-]*')


def check_note(reason, topics, at):
    """Numbers in columns are checked against the text. Freehand pointers drift on insertion."""
    require(not re.search(r'第\s*\d+\s*块(?=[\s，。；、]|另|留|补|$)', reason),
            at+'move block numbers to the range columns and cite a stable topic')
    for key in TOPIC.findall(reason):
        require(key in topics, at+'unknown reading topic '+key)


def check_notes(topics):
    for path in (READINGS/'splits.tsv', READINGS.parent/'rewritten.tsv',
                 READINGS.parent/'early-changes.tsv'):
        with path.open(encoding='utf-8', newline='') as file:
            reader = csv.DictReader(file, delimiter='\t')
            for row in reader:
                check_note(row.get('reason') or '', topics, f'{path.name}:{reader.line_num} ')


def check_coverage(text, data, links, prior, earlier):
    """Recount the eight columns from the three editions, independent of page redirects."""
    totals = [0]*8
    for prefix, name in [*PATHS.items(), ('', 'guides')]:
        def belongs(code):
            key = code.removeprefix('O')
            return key in GUIDES if not prefix else key.startswith(prefix)

        def blocks_in(keys):
            return sum(len(rows) for code in keys for _, rows in data[code].values())

        old = [c for c in data if c.startswith('O') and belongs(c)]
        now = [c for c in data if not c.startswith('O') and belongs(c)]
        origins = [key for key in links if belongs(key.split('.')[0])]
        counts = [len(old), blocks_in(old), len(origins), sum(len(links[k]) for k in origins),
                  sum(len(earlier[l+'/'+c]) for c in now for l in LANGS), len(now), blocks_in(now),
                  sum(belongs(k.split('.')[0]) for k in prior)]
        totals = [a+b for a, b in zip(totals, counts)]
        suffix = f']({name}.md) | ' + ' | '.join(f'{n:,}' for n in counts) + ' |'
        require(text.count(suffix) == 1, 'update review/reading/README.md '+suffix)
    row = '| 合计 | ' + ' | '.join(f'{n:,}' for n in totals) + ' |'
    require(text.count(row) == 1, 'update review/reading/README.md '+row)
    # A routed heading does not establish that its reasoning survived. State
    # only which editions have locations, including moves between pages.
    old_targets = {dest for paths in links.values() for dest in paths}
    coverage = Counter((key in old_targets, locations != '-') for key, locations in prior.items())
    counts = (
        (sum(len(paths) > 1 for paths in links.values()), '个原稿组有多处落点'),
        (coverage[True, True], '组能直接查到两稿'),
        (coverage[False, True], '组只登记了早期候选稿'),
        (coverage[True, False], '组只登记了原稿'),
        (coverage[False, False], '组是另作补充'),
        (sum(':' in value for value in prior.values()), '组还要跨页找早期材料'),
    )
    for n, label in counts:
        require(len(re.findall(r'(?<![0-9])' + str(n) + ' ' + label, text)) == 1,
                f'update review/reading/README.md {n} {label}')


def check_early_counts(text, passages):
    grand = Counter()
    for lang, label in [('zh', '中文'), ('en', '英文'), (None, '合计')]:
        counts = grand
        if lang:
            counts = Counter(row['kind'] for page, entries in passages.items()
                             if page.startswith(lang+'/') for row in entries.values())
            grand.update(counts)
        parts = [counts[k] for k in ('exact', 'edited', 'label')]
        require(sum(parts) == counts.total(), 'unclassified earlier passages')
        row = f'| {label} | ' + ' | '.join(f'{n:,}' for n in [*parts, sum(parts)]) + ' |'
        require(text.count(row) == 1, 'update review/reading/README.md '+row)


def reading_queue(data, found, links, prior):
    for code in sorted(data):
        for lang in LANGS:
            page, units = data[code][lang]
            for pos, text in units.items():
                notes = found.get(code, {}).get(lang, {}).get(pos, {})
                yield dict(edition='original' if code.startswith('O') else 'candidate',
                           page=page, position=pos, text=text, notes=notes,
                           destinations={k: links[k] for k in notes if k in links},
                           early={k: prior[k] for k in notes if k in prior},
                           independent='OPEN')


def refresh_queues(folder, inspect, readings):
    """Stream derived OPEN worklists. Do not touch any review decisions."""
    folder.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=folder) as work:
        claims = Path(work) / 'assertions.jsonl'
        blocks = Path(work) / 'reading.jsonl'
        with claims.open('w', encoding='utf-8') as out:
            result = inspect(lambda row: print(json.dumps(row, ensure_ascii=False), file=out))
        with blocks.open('w', encoding='utf-8') as out:
            for row in readings:
                print(json.dumps(row, ensure_ascii=False), file=out)
        for file in (claims, blocks):
            file.replace(folder / file.name)
        return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--queue', action='store_true')
    mode.add_argument('--assertions', action='store_true',
                      help='emit open claim excerpts from all editions as JSONL, with links and offsets')
    mode.add_argument('--refresh-queues', action='store_true',
                      help='run complete checks and regenerate both local worklists under build/')
    parser.add_argument('--complete', action='store_true')
    args = parser.parse_args()
    if args.refresh_queues:
        args.complete = True
    data = datasets()
    links = {}
    prior = {}
    found = readings(data, links, prior)
    if args.complete or args.assertions:
        require(found.keys() == data.keys(), 'editorial scope missing '+str(sorted(data.keys()-found.keys())))
        check_notes(prior)
        check_guides(json.loads((READINGS/'guides.json').read_text()), ROOT/'src')
        count_attempts = check_attempts((ROOT/'review/attempts.md').read_text(), data, found)
        records, entries = attributions(data, found, links)
        from compare_editions import compare_early, early_records
        from review_passages import original_records
        from assertions import inspect_units, review_units
        _, earlier, mapping = compare_early(found, links, prior, records,
                                           quiet=args.queue or args.assertions)
        if args.complete:
            check_coverage((READINGS/'README.md').read_text(), data, links, prior, earlier)
        routes = {'original': original_records(data, found, links)[0],
                  'early': early_records(data, found, earlier, mapping)[0]}
        if args.complete:
            check_early_counts((READINGS/'README.md').read_text(), routes['early'])
        units = review_units(data, found, links, prior, records, earlier, mapping, routes)
        total = sum(len(t) for pair in data.values() for _, t in pair.values()) + sum(map(len, earlier.values()))

        def inspect_all(write):
            counts, located = inspect_units(units, records, write)
            require(located == total, 'missing review excerpts')
            return counts, located

        if args.refresh_queues:
            counts, located = refresh_queues(ROOT/'build', inspect_all, reading_queue(data, found, links, prior))
        else:
            counts, located = inspect_all((lambda r: print(json.dumps(r, ensure_ascii=False)))
                                          if args.assertions else None)
        if args.assertions:
            return
        if not args.queue:
            print(located, 'blocks segmented for review. Excerpts, not verdicts:', dict(counts))
            print(len(entries), 'original bibliography pairs,', len(records), 'bilingual evidence positions')
            print(count_attempts, 'language-specific editorial exercise reviews')
    if args.queue:
        for row in reading_queue(data, found, links, prior):
            print(json.dumps(row, ensure_ascii=False))
        return
    for old in [True, False]:
        pages = {k for k in data if k.startswith('O') == old}
        count = lambda keys: sum(len(data[k][l][1]) for k in keys for l in LANGS)
        print('Original' if old else 'Candidate', len(pages & found.keys()), 'of', len(pages),
              'pairs indexed,', count(pages & found.keys()), 'of', count(pages), 'blocks located')
    print(len(links), 'original scopes,', sum(map(len, links.values())), 'links to bilingual candidate scopes')
    print('Editorial locations only. Wording, evidence, equivalence and learning require separate judgments.')


if __name__ == '__main__':
    main()
