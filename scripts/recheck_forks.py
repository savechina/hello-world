"""Recount trip seven in the two open-maze groups from PLOS ONE S1 Table."""
from argparse import ArgumentParser
from collections import Counter
from pathlib import Path

from study_rows import study_rows


SHA256 = '7afa7c1bbbf3dba3106b2ff310536748f10387be6a63cd74b4d6060348dad42f'
PAIRS = [(1, 1), (1, 0), (0, 1), (0, 0), (None, None)]
EXPECTED = {'allowed': [24, 11, 26, 14, 5], 'removed': [23, 12, 28, 6, 6]}


def recount(records):
    counts = {k: Counter() for k in EXPECTED}
    for row in records:
        if row['D'] == 'open' and row['J'] == 7:
            pair = row.get('M'), row.get('N')
            if pair not in PAIRS or row['E'] not in counts:
                raise ValueError('Check missing, partial or unexpected decisions')
            counts[row['E']][pair] += 1
    return {k: [values[pair] for pair in PAIRS] for k, values in counts.items()}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('workbook', type=Path)
    args = parser.parse_args()
    # Sheet 2, "raw data", has one row per trip. Stacked sheets repeat rows.
    try:
        counts = recount(study_rows(args.workbook, SHA256, sheet=2,
                                    rows=range(2, 2467), columns=set('DEJMN')))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    if counts != EXPECTED:
        parser.error('Paired records differ from review/nature-recheck.md')
    for group, values in counts.items():
        both, first, second, neither, missing = values
        n = both + first + second + neither
        print(f'{group}: complete={n}, missing={missing}, first={both+first}, '
              f'second={both+second}, both={both}, neither={neither}, fraction={both/n:.1%}')


if __name__ == '__main__':
    main()
