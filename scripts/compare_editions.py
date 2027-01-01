"""Offline, candidate-first companion to passages.html. No access to the published book."""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
import json
from pathlib import Path
import re

from attributions import attributions
from check_evidence import LANGS, ROOT, pages
from validate_book import frontmatter_parts
import yaml
from check_reading import datasets, page_id, readings, require, select
from check_reconstruction import first_attempt, retry
from early_passages import bind_splits, check_destinations, trace
from check_review import PATHS

SNAPSHOT = 'def298d83e8ee11ef456868adf7af4ccb70954b6d4bd915e48b7f7d90f3eb429'


def samples(ledger, register, links):
    incoming = defaultdict(list)
    for source, targets in links.items():
        for target in targets:
            incoming[target.split('.')[0]].append((source, target))
    expected = {code for code in register if not code.startswith('O')}
    result = {}
    for row in ledger.splitlines():
        if not row.startswith('| ['):
            continue
        label, route, positions, note = (part.strip() for part in row.strip('|').split('|'))
        code = label[1:].split(']')[0]
        folder = PATHS.get(code[:1], 'guides')
        require(code in expected and code not in result and label == f'[{code}](reading/{folder}.md)',
                'unknown or repeated page in continuity '+label)
        old, target = route.split(' → ')
        require((old, target) in incoming[code] or (old == '另设' and not incoming[code]),
                'unexpected origin in continuity '+route)
        indices = positions.split('/')
        require(len(indices) in (1, 2) and note, 'incomplete comparison '+code)
        selected = {}
        for i, lang in enumerate(LANGS):
            require(target.startswith(code+'.') and any(target in entries
                    for entries in register[code][lang].values()), 'missing comparison '+target)
            ids = [int(x) for x in indices[-i].split(',')]
            require(len(ids) == 2 and 0 < ids[0] < ids[1], 'check comparison positions '+code)
            selected[lang] = ids
        result[code] = dict(source=old, target=target, note=note, prior=selected)
    require(expected == result.keys(), 'incomplete continuity table '+str(sorted(expected-result.keys())))
    return result


def archive(base=None):
    if base is None:
        # Paragraphs are stored outside both books. Joining them reproduces the
        # exact source bytes, including the final newline and the frontmatter.
        files = {name:'\n\n'.join(blocks)
                 for name, blocks in json.loads((ROOT/'review/early.json').read_text()).items()}
    else:
        paths = [base/'review/edition.json', base/'review/sources.json']
        for lang in LANGS:
            paths.extend((base/'src'/lang).rglob('*.md'))
        files = {p.relative_to(base).as_posix(): p.read_text() for p in paths}
    digest = sha256()
    for name, text in sorted(files.items()):
        line = name+'\0'+sha256(text.encode()).hexdigest()+'\n'
        digest.update(line.encode())
    require(digest.hexdigest() == SNAPSHOT, 'early candidate has changed, do not reuse old positions')
    old = {r['id'] for r in json.loads(files['review/sources.json'])}
    missing = old - {r['id'] for r in json.loads((ROOT/'review/sources.json').read_text())}
    require(not missing, 'reassess early reference IDs '+str(sorted(missing)))
    return files


def check_sources(files, evidence):
    dispositions = {}
    for line in (ROOT/'review/early-sources.md').read_text().splitlines():
        if not line.startswith('| ') or line.startswith('| 早期位置 '):
            continue
        name, keys, note = (part.strip() for part in line.strip('|').split('|'))
        require(name not in dispositions and keys and note, 'incomplete earlier citation '+name)
        require(set(keys.split()) <= evidence.keys(), 'unknown evidence for earlier citation '+name)
        dispositions[name] = dict(evidence=keys.split(), reason=note)
    for lang in LANGS:
        current = {page: refs for page, refs, _ in pages(ROOT, lang)}
        changes = set()
        for page, now in current.items():
            file = files['src/'+page]
            if not file.startswith('---\n'):
                continue
            meta = yaml.safe_load(frontmatter_parts(file)[0])
            for i, ref in enumerate(meta.get('sources', []), 1):
                if ref not in now:
                    changes.add(page_id(page,False)+'-'+str(i))
        require(changes == dispositions.keys(),
                f'{lang} revisit changes to earlier sources {sorted(changes ^ dispositions.keys())}')
    return dispositions


def previous(files, choices):
    result = {}
    for lang in LANGS:
        for path, text in files.items():
            if not path.startswith('src/'+lang+'/'):
                continue
            page = path[4:]
            body = frontmatter_parts(text)[1] if text.startswith('---\n') else text
            code = page_id(page, False)
            units = {i: p for i, p in enumerate(re.split(r'\n\s*\n', body.strip()), 1)
                     if p.strip() and p.strip() not in ('---', '</details>')}
            positions = choices[code]['prior'][lang]
            require(all(pos in units for pos in positions), 'invalid early positions '+page)
            if code[1:].isdigit():
                first = '1.' if code == 'M12' else ('**换个条件' if lang == 'zh' else '**try a new case')
                again = '**再试一次' if lang == 'zh' else '**try again'
                require(units[positions[0]].lower().startswith(first)
                        and units[positions[1]].lower().startswith(again), 'wrong exercises '+page)
            result[lang+'/'+code] = units
    require(len(result) == 2*len(choices), 'missing languages in early candidate')
    return result


def early_locations(prior, earlier, choices, files):
    """Invert the reviewed ranges. A location is not an equivalence judgment."""
    result = {lang: {} for lang in LANGS}
    covered = defaultdict(set)
    for key, cell in prior.items():
        code = key.split('.')[0]
        require(code in choices and cell, 'missing early reference '+key)
        for i, lang in enumerate(LANGS):
            targets = result[lang][key] = {}
            for spec in ([] if cell == '-' else cell.split()):
                source, sep, pos = spec.partition(':')
                if not sep:
                    source, pos = code, source
                ranges = pos.split('/')
                require(source in choices and source not in targets
                        and len(ranges) in (1, 2), 'ambiguous early reference '+key+' '+spec)
                page = lang+'/'+source
                try:
                    positions = select(ranges[-i], earlier[page])
                except ValueError as exc:
                    raise ValueError(f'{key} in {page} {exc}') from exc
                targets[source] = sorted(positions)
                covered[page].update(positions)
    for page, units in earlier.items():
        lang, code = page.split('/')
        if code[1:].isdigit():
            name, = [path for path in files if path.startswith('src/'+lang+'/')
                     and page_id(path[4:], False) == code]
            prompts = choices[code]['prior'][lang]
            raw = files[name]
            rounds = (first_attempt(raw, lang, name[7:]), retry(raw, lang))
            for n, pair in enumerate(rounds):
                key = code+'.R'+str(n+1)
                picked = result[lang].get(key, {}).get(code, [])
                body = '\n\n'.join(units[i] for i in picked)
                require(prompts[n] in picked and prompts[1-n] not in picked
                        and all(part in body for part in pair),
                        f'check early {lang} {key} question and answer')
        missing = units.keys() - covered[page]
        require(not missing, f'early {page} unlocated {sorted(missing)}')
    return result


def compare_early(register, links, prior, records, folder=None, quiet=False):
    choices = samples((ROOT/'review/continuity.md').read_text(), register, links)
    expected = {k for code in choices for row in register[code]['zh'].values()
                for k in row if k != 'label'}
    require(prior.keys() == expected, 'early mapping ledger differs from current scope inventory')
    files = archive(folder)
    earlier = previous(files, choices)
    locations = early_locations(prior, earlier, choices, files)
    changes = check_sources(files, records)
    if not quiet:
        print(len(earlier), 'early pages,', sum(map(len, earlier.values())), 'blocks located,',
              len(json.loads(files['review/sources.json'])), 'source IDs still present,',
              len(changes), 'earlier bibliography changes per language')
    return choices, earlier, locations


def discovery_pairs(page, blocks):
    markers = (('> **停下来想一想**', '**你刚才发现了什么**') if page.startswith('zh/')
               else ('> **Stop and Think**', '**What did you just discover?**'))
    positions = [i for i, text in sorted(blocks.items()) if text.startswith(markers)]
    require(len(positions) % 2 == 0 and all(blocks[n].startswith(markers[i % 2])
            for i, n in enumerate(positions)), 'check discovery order '+page)
    return list(zip(positions[::2], positions[1::2]))


def trace_discoveries(pages, earlier, locations):
    """Use the reviewed scopes and order inside each. Do not infer a match by topic."""
    result = {}
    for page, old in earlier.items():
        lang, code = page.split('/')
        if not code[1:].isdigit():
            continue
        before = discovery_pairs(page, old)
        # A complete question and discovery can move together, including
        # to a frontier. Look up its actual page before comparing block IDs.
        destinations = {}
        mapped = []
        for role in (0, 1):
            targets = {}
            # A surviving in-chapter pair has priority over a second use
            # elsewhere, e.g. C04's form also reappears in C09.
            local = {n for k, groups in locations[lang].items() if k.startswith(code+'.')
                     for n in groups.get(code, ())}
            for key, origins in locations[lang].items():
                was = origins.get(code, [])
                source = [pair[role] for pair in before if pair[role] in was]
                if not key.startswith(code+'.'):
                    source = [n for n in source if n not in local]
                if not source:
                    continue
                target = lang+'/'+key.split('.')[0]
                current = pages[target]
                positions = current['index'][key]
                if target not in destinations:
                    destinations[target] = discovery_pairs(target, current['blocks'])
                after = destinations[target]
                dest = [pair[role] for pair in after if pair[role] in positions]
                if key == 'N09.edges':
                    # An early answer is also used as background for counting edges.
                    continue
                if key == 'P05.rain':
                    # Single forecast and ten forecasts now share a question.
                    require(len(source) == 2 and len(dest) == 1, 'check combined rain example')
                    dest *= 2
                elif key in ('S09.invoice', 'P09.loans', 'L04.paper', 'L07.weather', 'L08.confidence'):
                    require(len(source) == 1 and len(dest) == 2, 'check added second test '+key)
                    dest = dest[:1]
                require(len(source) == len(dest), 'check discovery links '+page+' '+key)
                for i, n in zip(source, dest):
                    require(i not in targets, f'ambiguous discovery {page} {i}')
                    targets[i] = (key, n)
            mapped.append(targets)
        rows = []
        for q, a in before:
            require(q in mapped[0] and a in mapped[1], f'unlocated discovery {page} {q} {a}')
            question, i = mapped[0][q]
            answer, j = mapped[1][a]
            # The early language-learning prompt wrongly explained parallel
            # scheduling. Its two useful parts now have separate exercises.
            split = (question, answer) == ('P01.speech', 'P01.tasks')
            target = question.split('.')[0]
            require(target == answer.split('.')[0] and
                    (split or (question == answer and (i, j) in destinations[lang+'/'+target])),
                    f'check split discovery {page} {q} {a}')
            rows.append(dict(old=[q, a], now=[i, j], target=target,
                             scopes=list(dict.fromkeys((question, answer)))))
        result[page] = rows
    for lang in LANGS:
        records = [r for k, rows in result.items() if k.startswith(lang+'/') for r in rows]
        require(len(records) == 195 and sum(len(r['scopes']) > 1 for r in records) == 1,
                'check early discovery inventory '+lang)
    for page, rows in result.items():
        if page.startswith('zh/'):
            require([r['scopes'] for r in rows] == [r['scopes'] for r in result['en/'+page[3:]]],
                    'check bilingual discovery links '+page)
    return result


def early_records(data, register, earlier, locations):
    """The HTML and the sentence export use the same reviewed passages."""
    pages_by_id, scopes = {}, {}
    for code, langs in sorted(data.items()):
        for lang, (path, blocks) in langs.items():
            grouped = defaultdict(list)
            for pos, groups in sorted(register[code][lang].items()):
                for key, (argument, boundary) in groups.items():
                    if key != 'label':
                        grouped[key].append(pos)
                        scopes[key] = argument+' '+boundary
            pages_by_id[lang+'/'+code] = dict(path=path, blocks=blocks, index=grouped)
    with (ROOT/'review/early-changes.tsv').open(encoding='utf-8') as ledger:
        passages = trace(earlier, pages_by_id, locations, ledger)
    allowed = defaultdict(set)
    for lang, groups in locations.items():
        for scope, sources in groups.items():
            for source, indices in sources.items():
                for n in indices:
                    allowed[lang+'/'+source, n].add(scope)
    bind_splits(passages, register, data, allowed, original=False)
    return passages, pages_by_id, scopes


def build(data, register, links, prior, folder=None):
    records, history = attributions(data, register, links)
    choices, earlier, locations = compare_early(register, links, prior, records, folder)
    passages, pages_by_id, scopes = early_records(data, register, earlier, locations)
    origins = defaultdict(list)
    for old, targets in links.items():
        for destination in targets:
            origins[destination].append(old)
    print('Early page-to-page reading links', dict(check_destinations(earlier, pages_by_id)))
    exercises = trace_discoveries(pages_by_id, earlier, locations)
    kinds = Counter(row['kind'] for page in passages.values() for row in page.values())
    print('Early candidate comparison', dict(kinds))
    payload = [choices, pages_by_id, scopes, origins, earlier, records, history, locations, exercises, passages]
    encoded = json.dumps(payload, ensure_ascii=False, separators=(',', ':')).replace('<',r'\u003c')
    dest = ROOT/'build/comparison.html'
    dest.parent.mkdir(exist_ok=True)
    dest.write_text((ROOT/'scripts/comparison.html').read_text().replace('/*DATA*/', encoded))
    print(len(choices), 'comparisons,', 'with local snapshot' if earlier else 'no early text', dest)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--prior', type=Path, help='local directory with the pre-revision candidate')
    args = parser.parse_args()
    data, links, prior = datasets(), {}, {}
    build(data, readings(data, links, prior), links, prior, args.prior)

