"""Keep bookmarks from both the public math book and the bilingual pilot."""
import argparse
import json
from pathlib import Path

from legacy import ALIASES, PUBLISHED, ROOT, check_page, restore_published


def audit(book):
    retained = json.loads((ROOT/'review/retained-headings.json').read_text())
    moved = json.loads((ROOT/'legacy.json').read_text())
    originals = {p.relative_to(ROOT/'old/m1/src').with_suffix('.html').as_posix()
                 for lang in ('zh', 'en') for p in (ROOT/'old/m1/src'/lang).rglob('*.md')}
    if set(retained) != originals - set(moved) or set(retained) & set(moved):
        raise ValueError('incomplete original page inventory')
    if sum(map(len, retained.values())) != 844:
        raise ValueError('incomplete retained heading inventory')
    for path, keys in retained.items():
        aliases = {a:b for a, _, b in ALIASES.get(path[:-5]+'.md', [])}
        try:
            check_page((book/path).read_text(), keys, aliases)
        except ValueError as exc:
            raise ValueError(f'{path}: {exc}') from exc
    print(f'{len(retained)} retained pages, 844 original heading IDs checked')
    public = json.loads((ROOT/'old/published/inventory.json').read_text())['headings']
    if set(PUBLISHED) - set(public):
        raise ValueError('unknown page in public bookmark map')
    for path, keys in public.items():
        html = (book/path).read_text()
        aliases = PUBLISHED.get(path, {})
        if set(aliases) - set(keys) or restore_published(html, aliases) != html:
            raise ValueError(f'{path}: check the public bookmark map')
        check_page(html, keys, {})
    print(f'{len(public)} published pages, {sum(map(len, public.values()))} heading IDs checked')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--book-dir', type=Path, default=ROOT/'book')
    audit(parser.parse_args().book_dir)
