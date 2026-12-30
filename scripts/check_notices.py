"""Check local publication links. Only --watch compares an external CSV snapshot."""
import argparse
import csv
import json
from pathlib import Path
import re
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
REVIEW = ROOT / 'review'
FIELDS = 'doi aliases pmid pmcid claims updated_by errata comments manual'.split()
NCBI = re.compile(r'(?:pubmed|pmc)\.ncbi\.nlm\.nih\.gov/(?:articles/)?((?:PMC)?[0-9]+)', re.I)
DOI = re.compile(r'\b10\.\d{4,9}/[a-z0-9_.():/;\[\]-]+', re.I)


def identifiers(text):
    """Explicit article identifiers in the three drafts. Do not infer DOI from titles."""
    decoded = unquote(text).replace('](', ' ')
    ids = {s.upper() for s in NCBI.findall(decoded)}
    for item in DOI.findall(decoded):
        doi = item.lower().rstrip('.:;')
        for closing, opening in ((']', '['), (')', '(')):
            while doi.endswith(closing) and doi.count(closing) > doi.count(opening):
                doi = doi[:-1]
        ids.add(doi.removesuffix('/full'))
    return ids


def items(value):
    return [] if value == '-' else value.split()


def index(rows):
    ids, claims, linked, papers = {}, {}, set(), set()
    for row in rows:
        if list(row) != FIELDS or not all(row.values()):
            raise ValueError(f'expected nine fields, use - for missing values in {row}')
        doi = row['doi']
        if not DOI.fullmatch(doi) or doi != doi.lower():
            raise ValueError(f'invalid canonical DOI {doi}')
        papers.add(doi)
        for field in ('pmid', 'errata', 'comments', 'pmcid'):
            pattern = r'PMC[1-9]\d*' if field == 'pmcid' else r'[1-9]\d*'
            if any(not re.fullmatch(pattern, v) for v in items(row[field])):
                raise ValueError(f'invalid {field} for {doi}')
        for key in [doi, *items(row['aliases']), *items(row['pmid']), *items(row['pmcid'])]:
            if key in ids or (key.startswith('10.') and key != key.lower()):
                raise ValueError(f'check duplicate or unnormalized identifier {key}')
            ids[key] = doi
        for claim in items(row['claims']):
            if claim in claims:
                raise ValueError(f'duplicate reference {claim}')
            claims[claim] = doi
        # A correction in place can point to the original DOI. Never traverse recursively.
        linked.update(items(row['updated_by']) + items(row['manual']))
    if not papers or linked - papers:
        raise ValueError(f'check missing publications {sorted(linked - papers)}')
    return ids, claims


def check_sources(ids, claims, sources):
    stale = claims.keys() - {r['id'] for r in sources}
    if stale:
        raise ValueError(f'removed source positions {sorted(stale)}')
    for row in sources:
        for key in identifiers(row['url'] + ' ' + row['source']):
            if key not in ids or ids[key] != claims.get(row['id']):
                raise ValueError(f"{row['id']} check publication binding for {key}")


def check_drafts(ids):
    found = set()
    for directory in (ROOT / 'old/m1/src', ROOT / 'src'):
        for path in directory.rglob('*.md'):
            found.update(identifiers(path.read_text(encoding='utf-8')))
    for path, blocks in json.loads((REVIEW / 'early.json').read_text()).items():
        if path.endswith('.md'):
            found.update(identifiers('\n'.join(blocks)))
    for work in json.loads((REVIEW / 'further.json').read_text()):
        found.update(identifiers(work['url']))
    missing = found - ids.keys()
    if missing:
        raise ValueError(f'review unindexed identifiers {sorted(missing)}')
    return len(found)


def scan(stream, ids):
    """Return all flags, including corrections. A flag requests editorial review."""
    reader = csv.DictReader(stream)
    required = {'Record ID', 'OriginalPaperDOI', 'OriginalPaperPubMedID', 'RetractionNature'}
    if not required.issubset(reader.fieldnames or []):
        raise ValueError('missing Retraction Watch columns')
    count, hits = 0, []
    for row in reader:
        count += 1
        if any(row[k] is None for k in required):
            raise ValueError(f'incomplete row {reader.line_num}')
        keys = {row['OriginalPaperDOI'].strip().lower(), row['OriginalPaperPubMedID'].strip()}
        for paper in sorted({ids[k] for k in keys if k in ids}):
            hits.append((paper, row['Record ID'], row['RetractionNature']))
    if not count:
        raise ValueError('empty Retraction Watch export')
    return count, hits


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--watch', type=Path, help='local Retraction Watch CSV from Crossref')
    args = parser.parse_args()
    with (REVIEW / 'notices.tsv').open(newline='', encoding='utf-8') as stream:
        ids, claims = index(csv.DictReader(stream, delimiter='\t'))
    check_sources(ids, claims, json.loads((REVIEW / 'sources.json').read_text()))
    n = check_drafts(ids)
    print(f'{len(set(ids.values()))} publication records, {len(claims)} linked references, '
          f'{n} explicit identifiers in drafts and further reading. Local coverage only.')
    if args.watch:
        with args.watch.open(newline='', encoding='utf-8-sig') as stream:
            count, hits = scan(stream, ids)
        print(f'{count} CSV rows, {len(hits)} matched records by original DOI or PMID.')
        if hits:
            for row in hits:
                print(*row)
            raise SystemExit('Inspect each notice and the affected passages.')


if __name__ == '__main__':
    try:
        main()
    except (ValueError, csv.Error, OSError) as error:
        raise SystemExit(f'notices: {error}') from error
