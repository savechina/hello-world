"""Recount the descriptive columns of Nosil et al. (2024), Data S1, offline.

The input can be the journal ZIP or the identical table as a CSV or TXT file.
This checks arithmetic in the deposited table, not field accuracy or a model fit.
"""
from argparse import ArgumentParser
from collections import Counter
from csv import DictReader
from fractions import Fraction
from hashlib import sha256
from io import StringIO
from pathlib import Path
from zipfile import ZipFile, BadZipFile


# Dryad file Tcris_master_32.txt, version 290123. The journal CSV has the
# same length and digest. Check the payload rather than the ZIP wrapper.
DIGEST = '8736641d003a06fc56235185628f9e7870ec45cfec60bbdb8c860348d83786a0'
MEMBER = 'adl3149_data_s1.csv'
TOLERANCE = Fraction(1, 10**9)


def load_table(path):
    if path.suffix.lower() == '.zip':
        with ZipFile(path) as archive:
            if archive.getinfo(MEMBER).file_size != 72652:
                raise ValueError('Check the edition of Data S1')
            raw = archive.read(MEMBER)
    else:
        raw = path.read_bytes()
    if sha256(raw).hexdigest() != DIGEST:
        raise ValueError('Check the table version and line endings against the original deposit')
    return DictReader(StringIO(raw.decode('utf-8')))


def audit(rows):
    """Use spreadsheet row numbers. Keep a missing fraction distinct from a zero."""
    summary = Counter()
    exceptions = []
    fh = {}
    for line, row in enumerate(rows, 2):
        site, year = row['location'], int(row['year'])
        s, u, m, i = (int(row[key]) for key in ('striped', 'unstriped', 'melanistic', 'intermediate'))
        total, share = int(row['total']), row['proportion_striped_no_mel']
        summary['rows'] += 1
        summary['listed'] += total
        summary['summed'] += s + u + m + i
        if site == 'FH' and 2017 <= year <= 2019:
            if year in fh or not s + u:
                raise ValueError(f'Expected one FH row with a defined proportion in {year}')
            fh[year] = (s, u, m)
        if not s + u and not share:
            summary['undefined'] += 1
            different = False
        else:
            different = (not s + u or not share
                         or abs(Fraction(share) - Fraction(s, s + u)) > TOLERANCE)
            summary['share differences' if different else 'match'] += 1
        summary['total differences'] += total != s + u + m + i
        if different or total != s + u + m + i:
            exceptions.append((line, site, year, row['host'], s, s + u, share, s + u + m + i, total))
    return summary, exceptions, fh


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('table', type=Path)
    try:
        summary, differences, fh = audit(load_table(parser.parse_args().table))
    except (OSError, BadZipFile, KeyError, ValueError) as error:
        parser.error(str(error))
    print(dict(summary))
    for line, site, year, host, s, n, share, counted, total in differences:
        print(f'Row {line} {site}/{host} {year}: stripes {s}/{n}, column {share}, '
              f'all categories {counted}, total {total}')
    for year, (s, u, m) in sorted(fh.items()):
        print(f'FH {year}: {s}/{s+u} = {s/(s+u):.2%} (excluded {m} dark)')
    if (summary != Counter(rows=692, listed=48349, summed=48353, match=681, undefined=5,
                           **{'share differences': 6, 'total differences': 3})
            or [r[0] for r in differences] != [94, 178, 297, 298, 622, 628]
            or fh != {2017: (758, 48, 98), 2018: (144, 9, 3), 2019: (450, 42, 47)}):
        parser.error('Check the exceptions and the three years in review/nature-recheck.md')


if __name__ == '__main__':
    main()
