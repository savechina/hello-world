"""Validate editorial links and export unresolved material without inferring truth."""
import argparse
import csv
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

import yaml

from check_reconstruction import ROOT, require, retry
from check_review import PATHS
from check_teaching import claim_issues
from source_notes import practice_note
from validate_book import frontmatter_parts

REVIEW = ROOT / 'review'
LANGS = ('zh', 'en')
PREFIX = {v: k for k, v in PATHS.items()}



def check_applications(table, slugs):
    expected = {PREFIX[Path(s).parent.name]+Path(s).name[:2]+'.R1':s for s in slugs}
    require(len(expected) == len(slugs) == 59, 'application inventory')
    for row in table.splitlines():
        if not row.startswith('| [') or '.R1]' not in row:
            continue
        links, warrant, boundary = [s.strip() for s in row.strip('|').split('|')]
        key = links.split(']')[0][1:]
        require(key in expected, 'duplicate or unknown application '+key)
        slug = expected.pop(key)
        require(links == f'[{key}](../src/zh/{slug}) [EN](../src/en/{slug})',
                'incorrect application pair '+key)
        require(warrant and boundary and warrant != boundary, 'missing application boundary '+key)
    require(not expected, 'missing applications '+str(sorted(expected)))


def check_keys(table, slugs, sheets):
    rows = [line for line in table.splitlines() if line.startswith('| ')][1:]
    require(len(rows) == len(slugs) == 59, 'expected 59 retry records')
    order = sorted(slugs, key=lambda x: hashlib.sha256(x.encode()).digest())
    expected = {PREFIX[Path(s).parent.name]+Path(s).name[:2]+'.R2': (i, s)
                for i, s in enumerate(order, 1)}
    for line in rows:
        key, links, kind, check, boundary = [f.strip() for f in line.strip('|').split('|')]
        require(key in expected, 'unknown or repeated claim '+key)
        i, slug = expected.pop(key)
        require(kind in {'算','推','值','试'} and check and boundary and check != boundary,
                'missing warrant or rival '+key)
        targets = []
        for lang in LANGS:
            targets.append(f'[{lang}](../src/{lang}/{slug}) [{i}](answers-{lang}.md#{i})')
            q, a = retry((ROOT/'src'/lang/slug).read_text(), lang)
            require(f'{i}. {q}' in sheets['retry',lang].splitlines(), 'prompt '+lang+key)
            block = f'## [{i}](../src/{lang}/{slug})\n\n{a}\n'
            require(block in sheets['answers',lang], 'key '+lang+key)
        require(links == ' '.join(targets), 'wrong evidence links '+key)


# Both papers appear in the same bibliography but estimate different effects.
REVIEW_PMIDS = {'L03.ask': '29620401', 'C09.plan': '21688924',
                'L07.sleep': '26612392', 'L02.duration': '39685110', 'C08.alert': '26121498',
                'C03.quality': '36326645', 'C03.target': '36227318'}


def source_digests(rows):
    """Each digest binds a page's IDs to a source, its limits and BOTH reader checks.
    Local edit detection only. A hash cannot certify the evidence."""
    pages = defaultdict(list)
    for row in rows:
        pages[row['id'].split('.')[0]].append(row)
    return {code: hashlib.sha256(json.dumps(items, ensure_ascii=False, sort_keys=True,
                                             separators=(',', ':')).encode()).hexdigest()
            for code, items in sorted(pages.items())}


def sources(rows, *, compare=True):
    questions = {lang: set() for lang in LANGS}
    for row in rows:
        require('limits' in row, 'missing inference limits '+row['id'])
        # Validate both authored versions even when inspecting only one HTML tree.
        practice_note(row, 0)
        for lang in LANGS:
            question = row['reader'][lang][0].casefold()
            require(question not in questions[lang], f"duplicate {lang} question at {row['id']}")
            questions[lang].add(question)
        pmid = REVIEW_PMIDS.get(row['id'])
        if pmid:
            require(row.get('url') == f'https://pubmed.ncbi.nlm.nih.gov/{pmid}/',
                    'wrong review for '+row['id'])
        if row['source'].startswith('https://'):
            require(row['source'] == row.get('url'), 'source mismatch '+row['id'])
        require(re.fullmatch(r'https://[^\s]+',row.get('url','')), 'source URL '+row['id'])
    issues = claim_issues(rows, required=set())
    require(not issues, str(issues))
    if compare:
        expected = json.loads((REVIEW/'source-digests.json').read_text())
        actual = source_digests(rows)
        changed = sorted(p for p in expected.keys() | actual.keys() if expected.get(p) != actual.get(p))
        require(not changed, 'recheck source, contrary evidence and both reader questions for ' +
                ', '.join(changed))


def pages(base, lang):
    for p in sorted((base/'src'/lang).rglob('*.md')):
        text = p.read_text()
        meta = {}
        if text.startswith('---\n'):
            front, text = frontmatter_parts(text)
            meta = yaml.safe_load(front)
        yield p.relative_to(base/'src').as_posix(), meta.get('sources', []), text


def identifiers(source):
    # A title match alone cannot establish edition or work identity.
    return {v.rstrip('.,)').lower() for v in re.findall(
        r'10\.\d{4,9}/[^\s]+|https?://(?!doi\.org/)[^\s]+', str(source), re.I)}


def inventory():
    """Emit review units, never equate a retained string or route with a retained idea."""
    legacy = json.loads((ROOT/'legacy.json').read_text())
    for lang in LANGS:
        current = list(pages(ROOT, lang))
        files = {name for name, _, _ in current}
        refs = {str(s) for _, refs, _ in current for s in refs}
        by_id = {}
        for name, bib, _ in current:
            for source in bib:
                for tag in identifiers(source):
                    by_id.setdefault(tag, set()).add(name)
        for name, bib, body in current:
            for citation in bib:
                yield dict(lang=lang, kind='citation', page=name, source=citation)
            section = ''
            for index, para in enumerate(re.split(r'\n\s*\n', body.strip()), 1):
                if para.startswith('#'):
                    section = para.splitlines()[0]
                if para.strip() and para.strip() not in ('---','</details>'):
                    yield dict(lang=lang, kind='passage', page=name, section=section,
                               block=index, text=para)
        for name, bib, body in pages(ROOT/'old/m1', lang):
            routes = legacy.get(name[:-3]+'.html', {})
            targets = {url.split('#')[0][:-5]+'.md' for url in
                       [*routes.get('targets', []), *routes.get('routes', {}).values()]}
            if name in files:
                targets.add(name)
            require(targets and targets <= files, 'missing successor '+name)
            yield dict(lang=lang, kind='preservation', page=name, targets=sorted(targets),
                       routes=routes.get('routes', {}))
            for citation in bib:
                if str(citation) not in refs:
                    matches = sorted({p for tag in identifiers(citation) for p in by_id.get(tag, ())})
                    yield dict(lang=lang, kind='citation_diff', page=name, source=citation,
                               possible_matches=matches,
                               targets=sorted(targets))


def check_differences(rows, units, records):
    """Bind both languages independently, even for identical bibliographies."""
    old = Counter((u['page'], u['source']) for u in units if u['kind'] == 'citation_diff')
    current = {(u['page'], u['source']) for u in units if u['kind'] == 'citation'}
    evidence = {r['id']: r for r in records}
    headings = {(u['page'], u['section'].lstrip('# ')) for u in units
                if u['kind'] == 'passage' and u['text'].startswith(('## ', '### '))}
    seen = Counter()
    for row in rows:
        group = row['group']
        require(group in ('work', 'related', 'restored', 'open') and row['note'].strip(),
                'invalid citation decision '+row['original'])
        for lang in LANGS:
            original = row['old_source']
            if lang == 'en' and row.get('old_source_en'):
                original = row['old_source_en']
            key = (lang+'/'+row['original'], original)
            seen[key] += 1
            require((lang+'/'+row['topic'], row[lang]) in headings, 'missing topic '+str(key))
            require(row['action'] in ('adapt', 'omit', 'replace', 'restore', 'retain')
                    and row['reason'].strip(), 'missing disposition '+str(key))
            target = (lang+'/'+row['candidate'], row['current_source'])
            if group == 'open':
                require(not row['candidate'] and not row['current_source'], 'ambiguous open citation')
            else:
                require(target in current, 'missing citation '+str(target))
            if group == 'restored':
                require(identifiers(key[1]) & identifiers(target[1]), 'restored identifier '+str(key))
                code = PREFIX[Path(row['candidate']).parent.name]+Path(row['candidate']).name[:2]
                require(any(k.startswith(code+'.') and k in row['note'] and
                            r['url'] in target[1] and r['source'] in target[1]
                            for k, r in evidence.items()), 'missing restoration record '+str(key))
        require((group == 'restored') == (row['action'] == 'restore') and
                (group != 'restored' or row['candidate'] == row['topic']) and
                (row['action'] != 'retain' or group == 'work'), 'inconsistent disposition '+row['original'])
    require(seen == old, f'citation inventory drift: missing {old-seen}, extra {seen-old}')
    return Counter(r['group'] for r in rows)


def check_exact(rows, units):
    """An exact string elsewhere in the book must not mask a broken attribution."""
    current = {(u['page'], u['source']) for u in units if u['kind'] == 'citation'}
    totals = Counter()
    for lang in LANGS:
        refs = {s for page, s in current if page.startswith(lang+'/')}
        exact = {name: [s for s in bib if s in refs]
                 for name, bib, _ in pages(ROOT/'old/m1', lang)}
        for row in rows:
            page = lang+'/'+row['original']
            target = lang+'/'+row['destination']
            items = exact.pop(page, [])
            require(items and str(len(items)) == row['count'] and row['scope'].strip(),
                    'exact citation inventory '+page)
            require(all((target, s) in current for s in items), 'exact citation destination '+target)
            totals[lang] += len(items)
        require(not any(exact.values()), 'missing exact citation page '+lang)
    return totals


def ledger_rows(name):
    with (REVIEW/name).open(newline='') as ledger:
        return list(csv.DictReader(ledger, delimiter='\t'))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--queue', action='store_true', help='emit open review units as JSONL')
    parser.add_argument('--diff', action='store_true',
                        help='show changed source-page digests for editorial review, without writing')
    args = parser.parse_args()
    if args.diff and args.queue:
        parser.error('choose --queue or --diff')
    sheets = {(kind,l):(REVIEW/f'{kind}-{l}.md').read_text()
              for l in LANGS for kind in ('answers','retry')}
    slugs = json.loads((REVIEW/'edition.json').read_text())
    check_applications((REVIEW/'math-evidence.md').read_text()+'\n'+
                       (REVIEW/'applications.md').read_text(), slugs)
    check_keys((REVIEW/'checks.md').read_text(), slugs, sheets)
    records = json.loads((REVIEW/'sources.json').read_text())
    sources(records, compare=not args.diff)
    if args.diff:
        expected = json.loads((REVIEW/'source-digests.json').read_text())
        actual = source_digests(records)
        for code in sorted(expected.keys() | actual.keys()):
            if expected.get(code) != actual.get(code):
                print(code, expected.get(code), '→', actual.get(code))
        return
    counts = Counter()
    units = list(inventory())
    for item in units:
        counts[item['lang'],item['kind']] += 1
        if args.queue:
            print(json.dumps(dict(item, status='OPEN'), ensure_ascii=False))
    if not args.queue:
        rows = ledger_rows('citations.tsv')
        print('Exact matches', dict(check_exact(ledger_rows('exact-citations.tsv'), units)))
        print('Editorial dispositions per language', dict(Counter(r['action'] for r in rows)))
        print('Citation differences per language', dict(check_differences(rows, units, records)))
        print(f'59 application pairs, 59 linked retry pairs and {len(records)} external reference records. Independent audit OPEN.')
        for lang in LANGS:
            print(lang, {k:n for (l,k),n in counts.items() if l == lang})


if __name__ == '__main__':
    main()
