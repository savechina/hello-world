#!/usr/bin/env python3
"""mdBook preprocessor that strips leading YAML frontmatter from chapter content.

mdBook renders a chapter's ``content`` verbatim as Markdown, so the YAML
frontmatter delimiters (``---``) become visible horizontal rules and the
fields become visible paragraph text in the built HTML. This preprocessor
removes only the *leading* ``--- ... ---`` frontmatter block at build time
so source files keep their frontmatter untouched. Candidate presentation also
adds bookmarks, study routes and sources, and pairs Chinese quotation marks.
"""

from legacy import insert_aliases
from study_map import add_practice_links, add_study_maps, open_bookmarks, pair_bookmarks
from source_notes import extra_notes, render_notes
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
    return render_notes(body, meta)


def chinese_quotes(content):
    """Disambiguate paired prose quotes before mdBook sees the next Han character.

    Smart punctuation can turn both marks in 用"倍数"推算 into opening marks.
    Leave code, attributes, link titles and unmatched delimiters alone.
    """
    lines = content.splitlines(keepends=True)
    fence = None
    for i, line in enumerate(lines):
        start = line.lstrip()
        if fence:
            if start.startswith(fence) and not start.strip().strip(fence[0]):
                fence = None
            continue
        block = re.match(r"\x60{3,}|~{3,}", start)
        if block:
            fence = block[0]
            continue
        if ('"' not in line or line.count('"') % 2 or line.startswith(('    ', '\t'))
                or re.search(r'<[a-zA-Z/!]|\x60|\\\"|="|\]\([^)]*"', line)
                or any('"' in expr for expr in line.split('$')[1::2])):
            continue
        lines[i] = re.sub(r'"([^"\n]*)"', lambda m: '“' + m[1] + '”'
                          if re.search(r'[\u3400-\u9fff]', m[1]) else m[0], line)
    return ''.join(lines)


def strip_item(item, chapters):
    """Recursively strip frontmatter from one book item (chapter or container)."""
    if not isinstance(item, dict):
        return
    chapter = item.get("Chapter", item)
    if not isinstance(chapter, dict):
        return
    content = chapter.get("content")
    if isinstance(content, str):
        page = chapter.get("path")
        if page:
            chapters[page] = chapter, open_bookmarks(content)
        main = add_study_maps(page, insert_aliases(page, render_chapter(content)))
        chapter["content"] = extra_notes(page, add_practice_links(page, main))
    sub_items = chapter.get("sub_items")
    if isinstance(sub_items, list):
        for child in sub_items:
            strip_item(child, chapters)


def strip_book(book):
    """Traverse the book in both mdBook 0.5 (``items``) and legacy (``sections``) shapes."""
    if not isinstance(book, dict):
        return
    chapters = {}
    for key in ("items", "sections"):
        items = book.get(key)
        if isinstance(items, list):
            for item in items:
                strip_item(item, chapters)
    pair_bookmarks(chapters)
    for page, (chapter, _) in chapters.items():
        if page.startswith('zh/'):
            chapter['content'] = chinese_quotes(chapter['content'])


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
