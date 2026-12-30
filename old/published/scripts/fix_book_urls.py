#!/usr/bin/env python3
import argparse
import re
import sys
from pathlib import Path

CANONICAL_MD_RE = re.compile(
    r'(https://savechina\.github\.io/hello-world/[^"\']+?)\.md(?=["\'])'
)


def main():
    parser = argparse.ArgumentParser(
        description="Rewrite mdBook source-path canonical and Open Graph URLs to .html."
    )
    parser.add_argument(
        "--book-dir",
        default=str(Path(__file__).resolve().parents[1] / "book"),
    )
    args = parser.parse_args()

    book_dir = Path(args.book_dir).resolve()
    if not book_dir.exists():
        print(f"ERROR: book directory not found: {book_dir}", file=sys.stderr)
        return 1

    changed = 0
    for html_path in sorted(book_dir.rglob("*.html")):
        text = html_path.read_text(encoding="utf-8")
        updated = CANONICAL_MD_RE.sub(r"\1.html", text)
        if updated != text:
            html_path.write_text(updated, encoding="utf-8")
            changed += 1

    print(f"OK: normalized canonical/Open Graph URLs in {changed} HTML files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
