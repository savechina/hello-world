#!/usr/bin/env python3
import json
import shutil
import subprocess
import sys


def to_legacy_book(book):
    if isinstance(book, dict):
        book = dict(book)
        if "items" in book and "sections" not in book:
            book["sections"] = book.pop("items")
        book.setdefault("__non_exhaustive", None)
    return book


def from_legacy_book(book):
    if not isinstance(book, dict):
        return book
    book = dict(book)
    if "sections" in book and "items" not in book:
        book["items"] = book.pop("sections")
    book.pop("__non_exhaustive", None)
    return book


def main():
    binary = shutil.which("mdbook-mathpunc")
    if not binary:
        print("ERROR: mdbook-mathpunc is not installed or not on PATH", file=sys.stderr)
        return 1
    if len(sys.argv) > 1 and sys.argv[1] == "supports":
        return subprocess.call([binary, *sys.argv[1:]])

    raw = sys.stdin.read()
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        print(f"ERROR: invalid mdbook preprocessor input: {exc}", file=sys.stderr)
        return 1
    if not isinstance(data, list) or len(data) != 2:
        print("ERROR: unexpected mdbook preprocessor input shape", file=sys.stderr)
        return 1
    data[1] = to_legacy_book(data[1])
    proc = subprocess.run(
        [binary],
        input=json.dumps(data, ensure_ascii=False),
        text=True,
        capture_output=True,
        check=False,
    )
    if proc.returncode != 0:
        sys.stderr.write(proc.stderr)
        return proc.returncode
    try:
        output = json.loads(proc.stdout)
    except json.JSONDecodeError as exc:
        print(f"ERROR: invalid mdbook-mathpunc output: {exc}", file=sys.stderr)
        return 1
    sys.stdout.write(json.dumps(from_legacy_book(output), ensure_ascii=False))
    return 0


if __name__ == "__main__":
    try:
        status = main()
    except Exception as exc:
        print(f"ERROR: mathpunc_compat crashed: {type(exc).__name__}: {exc}", file=sys.stderr)
        status = 2
    sys.exit(status)
