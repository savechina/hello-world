"""Join each original body block to a registered destination, without scoring meaning."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re

from retained import ROOT, ALIASES

HEAD = re.compile(r'^(#{1,6}) (.+)$', re.M)


def blocks(body):
    """Keep lists and tables as units, with original line numbers."""
    start = 0
    lines = body.splitlines()
    if lines and lines[0] == '---':
        start = lines.index('---', 1)+1
    while start < len(lines):
        line = lines[start]
        if not line.strip() or HEAD.fullmatch(line):
            start += 1
            continue
        stop = start+1
        if line.startswith('```'):
            while stop < len(lines) and not lines[stop].startswith('```'):
                stop += 1
            stop += 1
        else:
            while stop < len(lines) and lines[stop].strip() and not HEAD.fullmatch(lines[stop]):
                stop += 1
        yield start+1, '\n'.join(lines[start:stop])
        start = stop


def inventory():
    old = json.loads((ROOT/'review/retained-headings.json').read_text())
    retired = json.loads((ROOT/'legacy.json').read_text())
    old.update({k:v['anchors'] for k,v in retired.items()})
    # A single original section can now span several chapters.
    ledger = json.loads((ROOT/'review/reused.json').read_text())
    split = {block: entry[lang]['target'] for entry in ledger for lang in ('zh', 'en')
             if 'target' in entry[lang] for block in entry[lang]['blocks']}
    current = {}
    for path, anchors in sorted(old.items()):
        page = path[:-5]+'.md'
        body = (ROOT/'old/m1/src'/page).read_text()
        heads = [(n,m[2]) for n,s in enumerate(body.splitlines(),1) if (m:=HEAD.fullmatch(s))]
        if not heads or len(heads)!=len(anchors):
            raise ValueError('original heading inventory '+page)
        names = {key:dest for key,_,dest in ALIASES.get(page,[])}
        index = 0
        for line, text in blocks(body):
            while index+1 < len(heads) and line > heads[index+1][0]:
                index += 1
            key = anchors[index]
            target = (retired[path]['routes'][key] if path in retired else
                      path+'#'+names.get(key,key))
            target = split.get(f'{page}:L{line}', target)
            dest = target.partition('#')[0][:-5]+'.md'
            if dest not in current:
                current[dest] = {}
                for n,s in blocks((ROOT/'src'/dest).read_text()):
                    current[dest].setdefault(s, []).append(n)
            hits = current[dest].get(text, [])
            yield dict(id=f'{page}:L{line}', page=page, section=heads[index][1],
                       original=text, target=target, identical_lines_on_page=hits,
                       semantic_review='OPEN')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--queue',action='store_true')
    args = parser.parse_args()
    counts = Counter()
    for row in inventory():
        if args.queue:
            print(json.dumps(row,ensure_ascii=False))
        counts[row['page'][:2],bool(row['identical_lines_on_page'])] += 1
    if not args.queue:
        for lang in ('zh','en'):
            print(lang, counts[lang,True], 'verbatim blocks on routed page,',
                  counts[lang,False], 'without exact match. No semantic verdict.')


if __name__ == '__main__':
    main()
