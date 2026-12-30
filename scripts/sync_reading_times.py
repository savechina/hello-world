"""Synchronize chapter and learning-path estimates from SC-008 prose counts."""

import argparse
from pathlib import Path
import re

if __package__:
    from .validate_book import READING_SPEED, frontmatter_parts, measured_reading_units
else:
    from validate_book import READING_SPEED, frontmatter_parts, measured_reading_units

ROOT = Path(__file__).resolve().parents[1]
LABEL = re.compile(r"(预计阅读(?:时间)?[： ]*|estimated reading time[: ]+)(\d+)(?= 分钟| minutes)", re.I)
TABLE = re.compile(r"^(\| \[\d+\]\(([^)]+)\) \| [^|]+ \| [^|]+ \| )\d+(?= (?:min|分钟) \|)", re.M)


def estimate(lang, body):
    speed = READING_SPEED[lang]
    return max(1, (measured_reading_units(lang, body) + speed - 1) // speed)


def updates(root):
    for lang in READING_SPEED:
        base = root / "src" / lang
        times = {}
        for path in sorted(base.glob("*/[0-9][0-9]-*.md")):
            text = path.read_text(encoding="utf-8")
            meta, body = frontmatter_parts(text)
            minutes = str(estimate(lang, body))
            times[path.relative_to(base).as_posix()] = minutes
            meta, fields = re.subn(r"(?m)^estimated_read_minutes: \d+$", "estimated_read_minutes: " + minutes, meta)
            body, labels = LABEL.subn(lambda m: m[1] + minutes, body)
            if fields != 1 or labels != 1:
                raise ValueError(f"{path}: expected one estimate in metadata and one in prose")
            result = "---" + meta + "---" + body
            if result != text:
                yield path, result
        path = base / "learning_path.md"
        text = path.read_text(encoding="utf-8")
        if sorted(m[2] for m in TABLE.finditer(text)) != sorted(times):
            raise ValueError(f"{path}: expected one table row per chapter")
        result = TABLE.sub(lambda m: m[1] + times[m[2]], text)
        if result != text:
            yield path, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Report stale estimates without writing")
    args = parser.parse_args()
    changes = list(updates(ROOT))
    for path, result in changes:
        print(path.relative_to(ROOT))
        if not args.check:
            path.write_text(result, encoding="utf-8")
    raise SystemExit(int(args.check and bool(changes)))
