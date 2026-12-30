"""Reproduce the two aggregates in life/frontier from the cited OSF file.

Usage: python3 scripts/recheck_table_tennis.py 'Open Access Data File.xlsx'
Read the pinned public workbook locally. No download, row dump or cached copy.
"""
from argparse import ArgumentParser
from pathlib import Path

from study_rows import study_rows


SHA256 = '0c68f5489606d860bbb704342bfb971f386c4771556f54943840b1568d935785'
# D = group. P/AA/AB are published totals to check, not inputs to the scores.
GROUPS = {1: 'VR', 2: 'No training'}
TABLE = {1: (2, 0, 1, 26, 2826.5), 2: (4, 1, 5, 18, 854.5)}


def rows(path):
    """Read only the needed fields of the fixed Data sheet, rows 5–61."""
    return study_rows(path, SHA256, sheet=1, rows=range(5, 62),
                      columns={*'DFGHIJKLMNOPQRSTUVWXYZ', 'AA', 'AB'})


def score(row, triples, serve):
    # Per VariableDictionary, "-" is a missing attempt. Two attempts suffice.
    total = 5 * row[serve]
    for cols in triples:
        attempts = sorted(row[c] for c in cols if row[c] != '-')
        if len(attempts) < 2:
            raise ValueError('Cannot average the best two attempts')
        total += sum(attempts[-2:]) / 2
    return total


def change(row):
    pre = score(row, ('FGH', 'IJK', 'LMN'), 'O')
    post = score(row, ('QRS', 'TUV', 'WXY'), 'Z')
    if (pre, post, post - pre) != (row['P'], row['AA'], row['AB']):
        raise ValueError('Component scores and published totals disagree')
    return post - pre


def summarize(gains):
    return (sum(x < 0 for x in gains), sum(x == 0 for x in gains),
            sum(0 < x <= 20 for x in gains), sum(x > 20 for x in gains), sum(gains))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('workbook', type=Path)
    groups = {k: [] for k in GROUPS}
    try:
        for row in rows(parser.parse_args().workbook):
            groups[row['D']].append(change(row))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    for key, gains in groups.items():
        values = summarize(gains)
        if values != TABLE[key]:
            parser.error(f'{GROUPS[key]} does not reproduce the book table')
        down, same, small, large, total = values
        print(f'{GROUPS[key]}: n={len(gains)}, down={down}, tied={same}, '
              f'up_by_at_most_20={small}, up_by_over_20={large}, '
              f'sum={total}, mean={total / len(gains):.2f}, '
              f'improved={small + large}, no_worse={same + small + large}')


if __name__ == '__main__':
    main()
