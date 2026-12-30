"""Recount Bartoš et al.'s published flip records, not how people physically flipped.

Use the OSF files linked in review/notices.md. No downloads or personal rows
are printed. A reset in the exported toss index is a data convention.
"""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from csv import DictReader
from hashlib import file_digest
from pathlib import Path


# data_long.csv and data_agg.csv, not the additional study or time bins.
LONG = '963079d21c8d882d8dbffbf88160309622b2307f6fa2078d46243b4d8fbe4153'
AGG = '725be0201d908421b7b1a5eaa8220b217488b6be42e88e73788afe86cb2ed46e'
BATCH = 'c8cd075354148cd9c05d29804ddacb3cff1d6bbc947a8912d0aaa919f46bb48e'


def checked_rows(path, digest):
    with path.open('rb') as source:
        if file_digest(source, 'sha256').hexdigest() != digest:
            raise ValueError('Check deposit version and line endings for ' + path.name)
    with path.open(encoding='utf-8', newline='') as source:
        yield from DictReader(source)


def group(row):
    return row['person'], row['coin'], row['dataset'], row['sequence_id']


def transitions(rows, aggregates):
    """Compare the four counts separately in each person/coin pair."""
    pairs = defaultdict(Counter)
    starts = Counter()
    first_rows = defaultdict(Counter)
    last, previous, index = None, None, 0
    for row in rows:
        key = group(row)
        a, b, i = row['toss_start'], row['toss_end'], int(row['toss_id'])
        if a not in ('h', 't') or b not in ('h', 't'):
            raise ValueError('Invalid face')
        if i == 1:
            starts[key] += 1
            first_rows[key][a+b] += 1
        elif key != last or i != index + 1 or a != previous:
            raise ValueError('Broken sequence between index resets')
        pairs[key[:2]][a+b] += 1
        last, previous, index = key, b, i
    table = Counter()
    for row in aggregates:
        pair = row['person'], row['coin']
        hh, th, h, t = (int(row[k]) for k in
                         ('heads_heads', 'tails_heads', 'N_start_heads_up', 'N_start_tails_up'))
        counts = Counter(hh=hh, ht=h-hh, th=th, tt=t-th)
        if pairs.pop(pair, None) != counts:
            raise ValueError('Person/coin totals differ')
        table.update(counts)
    if pairs:
        raise ValueError('Missing aggregate rows')
    # Inspect only groups that restart numbering inside the same identifier.
    return table, len(starts), {k: first_rows[k] for k, n in starts.items() if n > 1}


def fixed_starts(rows):
    """Compare repeated single-outcome entries before and after removing misses."""
    kept, missed = defaultdict(Counter), 0
    for row in rows:
        outcome = row['sequence']
        if len(outcome) != 1:
            continue
        if outcome == 'x':
            missed += 1
        elif outcome in ('h', 't') and row['start'] in ('h', 't'):
            kept[group(row)][row['start'] + outcome] += 1
        else:
            raise ValueError('Unknown outcome in single-toss record')
    if any(len({key[0] for key in counts}) != 1 for counts in kept.values()):
        raise ValueError('The recorded starting face changes within a group')
    return dict(kept), missed


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ['data_long', 'data_agg', 'merged_bachelor']:
        parser.add_argument(name, type=Path)
    files = parser.parse_args()
    try:
        table, groups, repeated = transitions(checked_rows(files.data_long, LONG),
                                               checked_rows(files.data_agg, AGG))
        singles, missed = fixed_starts(checked_rows(files.merged_bachelor, BATCH))
        if repeated != singles or table != Counter(hh=88829, ht=86086, th=86592, tt=89250):
            raise ValueError('Recheck four cells and groups with a fixed starting side')
    except (OSError, ValueError, KeyError) as exc:
        parser.error(str(exc))
    print('Rows', table.total(), 'HH HT TH TT', *(table[k] for k in ('hh', 'ht', 'th', 'tt')))
    print('Heads', table['hh'] + table['th'], 'same', table['hh'] + table['tt'])
    print('Excess TH over HT', table['th'] - table['ht'], 'group keys', groups)
    fixed = sum(c.total() for c in singles.values())
    print('Fixed-start groups', len(singles), 'retained', fixed, 'misses', missed)
    print('Index restarts including each first entry', groups - len(singles) + fixed)
    print('This checks the released encoding. It does not verify physical trials.')


if __name__ == '__main__':
    main()
