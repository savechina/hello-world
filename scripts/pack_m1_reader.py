"""Export only the registered M1 reading pages, without the public site or test forms."""
from html import escape, unescape
import json
from pathlib import Path
import re
from subprocess import run
from tempfile import TemporaryDirectory
from urllib.parse import urlsplit
from zipfile import ZipFile, ZIP_DEFLATED

from audit_baseline import DOCS, M1, ROOT, inventory

REVISION = "5d69619b1782a9e47fae2f01a9f39bffc0c53b1b456b689f8f6e620d886b0bfc"
OUTPUT = ROOT / "dist/M1/M1-reader.zip"


def page(title, body, prefix, styles, diagrams=False):
    css = "".join(f'<link rel="stylesheet" href="{prefix}{path}">' for path in styles)
    js = (f'<script src="{prefix}assets/js/mermaid.min.js"></script>'
          '<script>mermaid.initialize({startOnLoad:true})</script>') if diagrams else ""
    return f"""<!doctype html>
<html lang="zh-CN" class="light"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · 数学试读 M1</title>{css}
<style>
body{{margin:0;background:var(--bg)}}
#mdbook-content{{padding:0 5vw 3em;overflow-wrap:anywhere}}
#mdbook-content nav{{display:flex;justify-content:space-between;gap:1em;
font:16px/1.6 system-ui;padding:1.4em 0;border-bottom:1px solid var(--table-border-color);margin-bottom:2em}}
#mdbook-content .mermaid{{overflow:auto}}
#mdbook-content .mermaid svg{{min-width:560px}}
#mdbook-content summary{{cursor:pointer;color:var(--links)}}
#mdbook-content .header{{color:inherit;text-decoration:none}}
#mdbook-content h1{{font-size:clamp(1.5em,4vw,2em)}}
#mdbook-content h2{{font-size:1.28em;margin-top:1.8em}}
#mdbook-content h3{{font-size:1.12em}}
#mdbook-content h4{{font-size:1em}}
#mdbook-content .katex{{font-size:1.08em}}
@media(max-width:600px){{#mdbook-content{{font-size:16px}}}}
</style>
<body><div id="mdbook-content" class="content"><main>{body}</main></div>{js}</body></html>"""


def pack(book, archive):
    guides = [book / "zh" / f"{slug}.html" for slug in ("world_logic", "independent_capability")]
    chapters = sorted((book / "zh/math").glob("[0-9][0-9]-*.html"))
    if [p.name[:2] for p in chapters] != [f"{i:02}" for i in range(1, 15)]:
        raise ValueError("Expected math 01–14")
    pages = guides + chapters
    styles = []
    for pattern in ("css/variables-*.css", "css/general-*.css",
                    "assets/css/katex-*.css", "assets/css/reader-theme-*.css"):
        sheet, = book.glob(pattern)
        styles.append(sheet.relative_to(book).as_posix())
    assets = set(styles) | {"assets/js/mermaid.min.js"}
    assets.update(p.relative_to(book).as_posix() for p in (book / "assets/css/fonts").glob("KaTeX_*"))
    toc = []
    for i, path in enumerate(pages):
        main, = re.findall(r"<main>(.*?)</main>", path.read_text(), re.S)
        if "katex-error" in main or "<script" in main:
            raise ValueError(f"Unexpected content in {path}")
        heading, = re.findall(r"<h1 .*?</h1>", main)
        title = escape(unescape(re.sub("<[^>]+>", "", heading)))
        name = path.relative_to(book).as_posix()
        prefix = "../" * (len(path.relative_to(book).parts) - 1)
        toc.append(f'<li><a href="{name}">{title}</a></li>')
        for image in re.findall(r'<img [^>]*src="([^"]+)"', main):
            file = (path.parent / image).resolve()
            if file.parent != book / "images" or file.suffix != ".svg":
                raise ValueError(image)
            assets.add(file.relative_to(book).as_posix())

        # Keep the words of out-of-scope references, without outbound navigation.
        def local_link(match):
            url = urlsplit(unescape(match[1]))
            if not url.scheme and not url.netloc and (
                not url.path or (path.parent / url.path).resolve() in pages
            ):
                return match[0]
            return match[2]

        original = main
        main = re.sub(r'<a [^>]*href="([^"]*)"[^>]*>(.*?)</a>', local_link, main, flags=re.S)
        # Only links may change. Preserve examples, formulas, hints and answer folds.
        if re.sub(r"</?a\b[^>]*>", "", original) != re.sub(r"</?a\b[^>]*>", "", main):
            raise ValueError(f"Reader content changed in {name}")
        home = f'<a href="{prefix}index.html">目录</a>'
        prev = f'<a href="{prefix}{pages[i-1].relative_to(book)}">上一篇</a>' if i else ""
        nxt = (f'<a href="{prefix}{pages[i+1].relative_to(book)}">下一篇 →</a>'
               if i+1 < len(pages) else "阅读结束")
        label = f"指南 {i+1} / 2" if i < 2 else f"数学 {i-1:02} / 14"
        body = f"<nav>{home}<span>{label}</span>{nxt}</nav>{main}<nav>{prev}{home}{nxt}</nav>"
        archive.writestr(name, page(title, body, prefix, styles, 'class="mermaid"' in main))

    body = f"""<nav>HELLO WORLD　 /　 M1 <span>中文阅读版</span></nav>
<h1>数学试读</h1>
<p>先读两篇指南，再从第 01 章开始，按顺序读到第 14 章。每次开始、暂停和读完一章时，请告诉主持人。做练习和休息的时间分开记录。</p>
<h2>阅读指南</h2><ul>{''.join(toc[:2])}</ul>
<h2>数学</h2><ol>{''.join(toc[2:])}</ol>
<hr><p>本次只读以上内容。其他篇目的引用保留为文字，无需另行查阅。</p>
<small>书稿版本　{REVISION[:12]}</small>"""
    archive.writestr("index.html", page("目录", body, "", styles))
    for name in sorted(assets):
        archive.write(book / name, name)


if __name__ == "__main__":
    baseline = json.loads((DOCS / "baseline-inventory.json").read_text())
    if baseline["revision"] != REVISION or inventory(M1) != baseline:
        raise SystemExit("Source differs from the registered M1 edition")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=OUTPUT.parent) as temp:
        book = Path(temp).resolve() / "book"
        run(["mdbook", "build", "--dest-dir", str(book)], cwd=M1, check=True)
        package = book.parent / OUTPUT.name
        with ZipFile(package, "w", ZIP_DEFLATED) as archive:
            pack(book, archive)
        package.replace(OUTPUT)
    print(OUTPUT)
