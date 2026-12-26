#!/usr/bin/env python3
"""mdBook preprocessor that strips leading YAML frontmatter from chapter content.

mdBook renders a chapter's ``content`` verbatim as Markdown, so the YAML
frontmatter delimiters (``---``) become visible horizontal rules and the
fields become visible paragraph text in the built HTML. This preprocessor
removes only the *leading* ``--- ... ---`` frontmatter block at build time
so source files keep their frontmatter untouched. It is idempotent: content
without frontmatter is passed through byte-for-byte.
"""

import html
import json
import re
import sys

import yaml

# Leading YAML frontmatter block: an opening "---" line, the YAML body, and a
# closing "---" line. Anchored at the very start of the content so thematic
# breaks (horizontal rules) later in the body are never touched. CR line
# endings and trailing newlines after the closing delimiter are allowed.
FRONTMATTER_RE = re.compile(
    r"\A---[ \t]*\r?\n.*?\r?\n---[ \t]*(?:\r?\n|\Z)",
    re.DOTALL,
)

# Blank lines immediately after the frontmatter block are insignificant.
LEADING_BLANK_LINES_RE = re.compile(r"\A(?:[ \t]*\r?\n)+")

# First meaningful line inside the block must look like a YAML mapping key so
# that a body which itself starts with a thematic break is never mistaken for
# frontmatter (keeps the preprocessor idempotent).
YAML_KEY_LINE_RE = re.compile(r"[A-Za-z_][A-Za-z0-9_-]*\s*:")
# YAML comment lines only ("# ..." or a lone "#"); markdown "## heading" must
# NOT be treated as a comment or a body starting with a heading would be
# stripped as fake frontmatter.
YAML_COMMENT_LINE_RE = re.compile(r"#[ \t]?$|#[ \t].*")


def block_is_frontmatter(block):
    """Return True when ``block`` looks like a YAML frontmatter block."""
    for line in block.splitlines()[1:]:
        stripped = line.strip()
        if not stripped or stripped == "---" or YAML_COMMENT_LINE_RE.match(stripped):
            continue
        return bool(YAML_KEY_LINE_RE.match(stripped))
    return True


def strip_frontmatter(content):
    """Strip one leading YAML frontmatter block; return content unchanged otherwise."""
    if not isinstance(content, str):
        return content
    match = FRONTMATTER_RE.match(content)
    if not match or not block_is_frontmatter(match.group(0)):
        return content
    rest = content[match.end():]
    return LEADING_BLANK_LINES_RE.sub("", rest)


def render_chapter(content):
    """Expose citations without rendering private metadata or interpreting it as markup."""
    body = strip_frontmatter(content)
    if body == content:
        return body
    meta = yaml.safe_load(FRONTMATTER_RE.match(content).group(0)[4:].rsplit("---", 1)[0])
    if not isinstance(meta, dict) or "order" not in meta or not meta.get("sources"):
        return body
    heading = "参考来源" if meta.get("lang") == "zh" else "Sources"
    items = "".join(f"<li>{html.escape(str(source))}</li>" for source in meta["sources"])
    return body.rstrip() + f'\n\n<section class="chapter-sources"><h2>{heading}</h2><ul>{items}</ul></section>\n'


def strip_item(item):
    """Recursively strip frontmatter from one book item (chapter or container)."""
    if not isinstance(item, dict):
        return
    chapter = item.get("Chapter", item)
    if not isinstance(chapter, dict):
        return
    content = chapter.get("content")
    if isinstance(content, str):
        chapter["content"] = render_chapter(content)
    sub_items = chapter.get("sub_items")
    if isinstance(sub_items, list):
        for child in sub_items:
            strip_item(child)


def strip_book(book):
    """Traverse the book in both mdBook 0.5 (``items``) and legacy (``sections``) shapes."""
    if not isinstance(book, dict):
        return
    for key in ("items", "sections"):
        items = book.get(key)
        if isinstance(items, list):
            for item in items:
                strip_item(item)


def fail(message):
    print(json.dumps({"error": message}, ensure_ascii=False), file=sys.stderr)
    return 1


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "supports":
        return 0

    raw = sys.stdin.read()
    if not raw.strip():
        return fail("empty mdbook preprocessor input")
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        return fail(f"invalid mdbook preprocessor input: {exc}")
    if not isinstance(data, list) or len(data) != 2 or not isinstance(data[1], dict):
        return fail(
            "unexpected mdbook preprocessor input shape: expected [context, book]"
        )

    strip_book(data[1])
    sys.stdout.write(json.dumps(data[1], ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
