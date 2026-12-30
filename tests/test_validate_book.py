import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
M1 = REPO_ROOT / "old/m1"
FIXTURES = REPO_ROOT / "tests/m1"
VALIDATOR = FIXTURES / "validate_book.py"


class ValidatorTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)
        shutil.copytree(M1 / "src", self.root / "src")
        shutil.copytree(
            REPO_ROOT / "docs" / "specs" / "001-general-knowledge" / "contracts",
            self.root / "docs" / "specs" / "001-general-knowledge" / "contracts",
        )
        for file in FIXTURES.glob("*.schema.json"):
            shutil.copy2(file, self.root / "docs/specs/001-general-knowledge/contracts" / file.name)
        for rel in (
            "AGENTS.md",
            "docs/style-guide.md",
            "docs/specs/001-general-knowledge/spec.md",
            "docs/specs/001-general-knowledge/quickstart.md",
            "docs/specs/001-general-knowledge/tasks.md",
        ):
            target = self.root / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(REPO_ROOT / rel, target)
        shutil.copytree(M1 / "assets", self.root / "assets")
        shutil.copytree(M1 / "theme", self.root / "theme")
        book_dir = self.root / "book"
        (book_dir / "images").mkdir(parents=True)
        (book_dir / "assets" / "js").mkdir(parents=True)
        shutil.copytree(
            M1 / "src" / "assets" / "css" / "fonts",
            book_dir / "assets" / "css" / "fonts",
        )
        shutil.copy2(
            self.root / "src" / "assets" / "js" / "mermaid.min.js",
            book_dir / "assets" / "js" / "mermaid.min.js",
        )
        for image in (self.root / "src" / "images").glob("*"):
            shutil.copy2(image, book_dir / "images" / image.name)
        (book_dir / "index.html").write_text(
            '<!doctype html><html><head>'
            '<link rel="stylesheet" href="assets/css/reader-theme-0123456789abcdef.css">'
            '<link rel="stylesheet" href="assets/css/lang-switch-0123456789abcdef.css">'
            '<link rel="stylesheet" href="theme/pagetoc-0123456789abcdef.css">'
            "</head><body><span class=\"katex\">x</span>"
            '<script src="assets/js/language-nav-core-0123456789abcdef.js"></script>'
            '<script src="assets/js/lang-switch-0123456789abcdef.js"></script>'
            '<script src="assets/js/mermaid-init.js"></script>'
            '<script src="theme/pagetoc-0123456789abcdef.js"></script></body></html>',
            encoding="utf-8",
        )
        (book_dir / "404.html").write_text(
            '<!doctype html><html><head><base href="/hello-world/">'
            '<link rel="stylesheet" href="assets/css/lang-switch-0123456789abcdef.css">'
            "</head><body>Not found"
            '<script src="assets/js/language-nav-core-0123456789abcdef.js"></script>'
            '<script src="assets/js/lang-switch-0123456789abcdef.js"></script></body></html>',
            encoding="utf-8",
        )
        for lang, html_lang, og_locale in (
            ("zh", "zh-CN", "zh_CN"),
            ("en", "en", "en_US"),
        ):
            home = book_dir / lang / "introduction.html"
            home.parent.mkdir(parents=True, exist_ok=True)
            home.write_text(
                f'<!doctype html><html lang="{html_lang}"><head>'
                f'<meta property="og:locale" content="{og_locale}">'
                '<link rel="stylesheet" href="../assets/css/lang-switch-0123456789abcdef.css">'
                "</head><body>"
                '<script src="../assets/js/language-nav-core-0123456789abcdef.js"></script>'
                '<script src="../assets/js/lang-switch-0123456789abcdef.js"></script>'
                "</body></html>",
                encoding="utf-8",
            )

        templates = {lang: (book_dir / lang / "introduction.html").read_text() for lang in ("zh", "en")}
        for source in (self.root / "src").glob("*/*/[0-9][0-9]-*.md"):
            rel = source.relative_to(self.root / "src")
            target = book_dir / rel.with_suffix(".html")
            target.parent.mkdir(parents=True, exist_ok=True)
            q, a = (("停下来想一想", "你刚才发现了什么") if rel.parts[0] == "zh"
                    else ("Stop and Think", "What did you just discover?"))
            count = source.read_text().count(f"> **{q}**")
            pair = (f"<blockquote><p><strong>{q}</strong> 1?</p></blockquote>"
                    f"<p><strong>{a}</strong> 1.</p>")
            template = templates[rel.parts[0]]
            target.write_text(template.replace("</body>", f'<main>{pair * count}<div class="chapter-sources">Ref</div></main></body>'))

    def test_missing_rendered_chapter(self):
        chapter = self.root / "book/zh/math/01-probability-intuition.html"
        chapter.unlink(missing_ok=True)
        self.assertIn("missing built chapter", self.run_validator().stderr)

    def tearDown(self):
        self.temp_dir.cleanup()

    def run_validator(self, *extra_args):
        return subprocess.run(
            [
                sys.executable,
                str(VALIDATOR),
                "--root",
                str(self.root),
                "--book-dir",
                str(self.root / "book"),
                *extra_args,
            ],
            text=True,
            capture_output=True,
            check=False,
        )

    def chapter_path(self, name="01-probability-intuition.md"):
        return self.root / "src" / "zh" / "math" / name

    def remove_lines_containing(self, path, marker):
        lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
        kept = [line for line in lines if marker not in line]
        path.write_text("".join(kept), encoding="utf-8")

    def remove_from_all_built_pages(self, pattern):
        for page in (self.root / "book").rglob("*.html"):
            text = page.read_text(encoding="utf-8")
            page.write_text(re.sub(pattern, "", text), encoding="utf-8")

    def test_valid_full_book_passes(self):
        result = self.run_validator()
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertRegex(
            result.stdout.strip().splitlines()[-1],
            r"^OK — 0 errors, \d+ warnings \(advisory\)$",
        )
        self.assertNotIn("prose-style warning", result.stderr)
        self.assertNotIn("near-collision pair", result.stderr)

    def test_fragmented_prose_warns(self):
        path = self.chapter_path()
        fragmented = "\n".join(["这是很短的话。"] * 70)
        path.write_text(
            path.read_text(encoding="utf-8") + "\n" + fragmented + "\n",
            encoding="utf-8",
        )
        result = self.run_validator("--skip-html")
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertIn("prose-style warning", result.stderr)

    def test_malformed_yaml_fails_with_file_specific_error(self):
        path = self.chapter_path()
        text = path.read_text(encoding="utf-8")
        text = text.replace("title:", "title: [bad", 1)
        path.write_text(text, encoding="utf-8")
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("invalid YAML frontmatter", result.stderr)
        self.assertIn(str(path), result.stderr)

    def test_missing_frontmatter_field_fails_schema(self):
        path = self.chapter_path()
        text = path.read_text(encoding="utf-8")
        text = re.sub(r"(?m)^sources:\n(?:  - .*\n)+", "", text, count=1)
        path.write_text(text, encoding="utf-8")
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("schema violation", result.stderr)
        self.assertIn("sources", result.stderr)

    def test_graph_cycle_fails(self):
        graph_path = self.root / "src" / "zh" / "math" / "graph.json"
        graph = json.loads(graph_path.read_text(encoding="utf-8"))
        graph["edges"].append(
            {
                "source": "descriptive-statistics",
                "target": "probability-foundations",
                "type": "prerequisite",
            }
        )
        graph_path.write_text(json.dumps(graph), encoding="utf-8")
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("prerequisite cycle", result.stderr)

    def test_raw_formula_delimiter_in_built_html_fails(self):
        index = self.root / "book" / "index.html"
        index.write_text(
            index.read_text(encoding="utf-8") + "<p>$x + 1$</p>",
            encoding="utf-8",
        )
        result = self.run_validator()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("raw $...$ formula delimiter", result.stderr)

    def chapter_title(self, name="01-probability-intuition.md"):
        match = re.search(r'(?m)^title:\s*"?(.*?)"?\s*$', self.chapter_path(name).read_text(encoding="utf-8"))
        if match is None:
            self.fail("chapter frontmatter must declare a title")
        return match.group(1)

    def test_visible_frontmatter_leak_in_built_html_fails(self):
        index = self.root / "book" / "index.html"
        index.write_text(
            index.read_text(encoding="utf-8").replace(
                "</body>",
                '<hr>\n<p>title: “泄漏标题”\npath: math\nkind: frontier</p>\n</body>',
            ),
            encoding="utf-8",
        )
        result = self.run_validator()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("visible YAML frontmatter leaked into built HTML", result.stderr)

    def test_missing_reader_theme_stylesheet_fails(self):
        (self.root / "assets" / "css" / "reader-theme.css").unlink()
        result = self.run_validator()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing custom reader theme stylesheet", result.stderr)

    def test_reader_theme_not_linked_in_built_html_fails(self):
        index = self.root / "book" / "index.html"
        index.write_text(
            index.read_text(encoding="utf-8").replace(
                '<link rel="stylesheet" href="assets/css/reader-theme-0123456789abcdef.css">',
                "",
            ),
            encoding="utf-8",
        )
        result = self.run_validator()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("reader theme stylesheet is not linked in built HTML", result.stderr)

    def test_missing_page_toc_script_fails(self):
        (self.root / "theme" / "pagetoc.js").unlink()
        result = self.run_validator()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing page TOC script", result.stderr)

    def test_page_toc_script_not_linked_in_built_html_fails(self):
        index = self.root / "book" / "index.html"
        index.write_text(
            index.read_text(encoding="utf-8").replace(
                '<script src="theme/pagetoc-0123456789abcdef.js"></script>',
                "",
            ),
            encoding="utf-8",
        )
        result = self.run_validator()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("page TOC script is not linked in built HTML", result.stderr)

    def test_missing_page_toc_stylesheet_fails(self):
        (self.root / "theme" / "pagetoc.css").unlink()
        result = self.run_validator()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing page TOC stylesheet", result.stderr)

    def test_page_toc_stylesheet_not_linked_in_built_html_fails(self):
        index = self.root / "book" / "index.html"
        index.write_text(
            index.read_text(encoding="utf-8").replace(
                '<link rel="stylesheet" href="theme/pagetoc-0123456789abcdef.css">',
                "",
            ),
            encoding="utf-8",
        )
        result = self.run_validator()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("page TOC stylesheet is not linked in built HTML", result.stderr)

    def test_language_nav_core_script_not_linked_in_built_html_fails(self):
        self.remove_from_all_built_pages(
            r'<script[^>]*language-nav-core[^>]*></script>'
        )
        result = self.run_validator()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(
            "built HTML does not link the language navigation core script",
            result.stderr,
        )

    def test_language_nav_stylesheet_not_linked_in_built_html_fails(self):
        self.remove_from_all_built_pages(
            r'<link[^>]*lang-switch[^>]*>'
        )
        result = self.run_validator()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(
            "built HTML does not link the language navigation stylesheet",
            result.stderr,
        )

    def test_missing_built_language_home_fails(self):
        (self.root / "book" / "zh" / "introduction.html").unlink()
        result = self.run_validator()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing built language home for 'zh'", result.stderr)

    def test_canonical_metadata_link_is_allowed(self):
        index = self.root / "book" / "index.html"
        index.write_text(
            index.read_text(encoding="utf-8").replace(
                "</head>",
                '<link rel="canonical" href="https://savechina.github.io/hello-world/"></head>',
            ),
            encoding="utf-8",
        )
        result = self.run_validator()
        self.assertEqual(result.returncode, 0, msg=result.stderr)

    def test_external_stylesheet_still_fails(self):
        index = self.root / "book" / "index.html"
        index.write_text(
            index.read_text(encoding="utf-8").replace(
                "</head>",
                '<link rel="stylesheet" href="https://cdn.example.com/style.css"></head>',
            ),
            encoding="utf-8",
        )
        result = self.run_validator()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("external script/link/CDN reference found", result.stderr)

    def test_canonical_md_url_fails(self):
        index = self.root / "book" / "index.html"
        index.write_text(
            index.read_text(encoding="utf-8").replace(
                "</head>",
                '<link rel="canonical" href="https://savechina.github.io/hello-world/zh/math/01-probability-intuition.md"></head>',
            ),
            encoding="utf-8",
        )
        result = self.run_validator()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("canonical/Open Graph URL still points to a .md source path", result.stderr)

    def test_missing_katex_font_asset_fails(self):
        (self.root / "book" / "assets" / "css" / "fonts" / "KaTeX_Main-Regular.woff2").unlink()
        result = self.run_validator()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing KaTeX font asset", result.stderr)

    def test_missing_chapter_h1_fails(self):
        path = self.chapter_path()
        title = self.chapter_title()
        text = path.read_text(encoding="utf-8")
        h1_line = f"# {title}\n"
        self.assertIn(h1_line, text, "chapter fixture must start with an H1 matching its title")
        path.write_text(text.replace(h1_line, "", 1), encoding="utf-8")
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing chapter H1 matching frontmatter title", result.stderr)
        self.assertIn(str(path), result.stderr)

    def test_mismatched_chapter_h1_fails(self):
        path = self.chapter_path()
        title = self.chapter_title()
        text = path.read_text(encoding="utf-8")
        h1_line = f"# {title}\n"
        self.assertIn(h1_line, text, "chapter fixture must start with an H1 matching its title")
        path.write_text(text.replace(h1_line, "# 完全不同的标题\n", 1), encoding="utf-8")
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing chapter H1 matching frontmatter title", result.stderr)

    def test_missing_support_page_fails(self):
        (self.root / "src" / "zh" / "values.md").unlink()
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing required support page", result.stderr)
        self.assertIn("values.md", result.stderr)

    def test_missing_chart_fails(self):
        (self.root / "src" / "images" / "log-scale.svg").unlink()
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing image target", result.stderr)
        self.assertIn("log-scale.svg", result.stderr)

    def test_summary_subheading_fails(self):
        summary = self.root / "src" / "SUMMARY.md"
        summary.write_text(
            summary.read_text(encoding="utf-8").replace(
                "# 中文 · 开始阅读", "## 中文 · 开始阅读", 1
            ),
            encoding="utf-8",
        )
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("SUMMARY headings must be level-1 Part Titles", result.stderr)

    def test_summary_duplicate_entry_fails(self):
        summary = self.root / "src" / "SUMMARY.md"
        summary.write_text(
            summary.read_text(encoding="utf-8")
            + "\n- [重复导言](zh/introduction.md)\n",
            encoding="utf-8",
        )
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("duplicate SUMMARY entry 'zh/introduction.md'", result.stderr)

    def test_summary_wrong_order_fails(self):
        summary = self.root / "src" / "SUMMARY.md"
        text = summary.read_text(encoding="utf-8")
        first = "- [导言：如何阅读这本通识书](zh/introduction.md)"
        second = "- [学习路径与进度清单](zh/learning_path.md)"
        self.assertIn(first, text)
        self.assertIn(second, text)
        text = text.replace(first, "__FIRST__", 1).replace(second, first, 1).replace("__FIRST__", second, 1)
        summary.write_text(text, encoding="utf-8")
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("SUMMARY entries must follow the approved order", result.stderr)

    def test_wrong_404_base_fails(self):
        page = self.root / "book" / "404.html"
        page.write_text(
            '<!doctype html><html><head><base href="/"></head><body>404</body></html>',
            encoding="utf-8",
        )
        result = self.run_validator()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("404 base must be '/hello-world/'", result.stderr)

    def test_mermaid_init_not_linked_in_built_html_fails(self):
        index = self.root / "book" / "index.html"
        index.write_text(
            index.read_text(encoding="utf-8").replace(
                '<script src="assets/js/mermaid-init.js"></script>', ""
            ),
            encoding="utf-8",
        )
        result = self.run_validator()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("does not link the local Mermaid init script", result.stderr)

    def test_mentions_and_fenced_examples_do_not_count(self):
        path = self.chapter_path("04-logarithms.md")
        text = path.read_text().replace("> **停下来想一想**", "回看停下来想一想")
        path.write_text(text + "\n```md\n> **停下来想一想**：例子？\n```\n")
        self.assertIn("need at least 2, found 0", self.run_validator("--skip-html").stderr)

    def test_each_prompt_requires_its_own_insight(self):
        path = self.chapter_path("04-logarithms.md")
        path.write_text(path.read_text().replace("**你刚才发现了什么**", "原来", 1))
        self.assertIn("missing insight naming", self.run_validator("--skip-html").stderr)

    def test_formula_before_first_discovery_fails(self):
        path = self.chapter_path("04-logarithms.md")
        path.write_text(path.read_text().replace("> **停下来想一想**", "$$x=1$$\n\n> **停下来想一想**", 1))
        self.assertIn("formula before discovery", self.run_validator("--skip-html").stderr)

    def test_previous_insight_does_not_cover_later_formula(self):
        path = self.chapter_path("04-logarithms.md")
        blocks = path.read_text().split("**你刚才发现了什么**")
        blocks[1] += "$$x=1$$\n\n"
        path.write_text("**你刚才发现了什么**".join(blocks))
        self.assertIn("formula before discovery", self.run_validator("--skip-html").stderr)

    def test_missing_discovery_block_fails(self):
        path = self.chapter_path("04-logarithms.md")
        self.remove_lines_containing(path, "停下来想一想")
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing discovery block", result.stderr)

    def test_missing_anchor_line_fails(self):
        path = self.chapter_path("04-logarithms.md")
        self.remove_lines_containing(path, "重新走一遍")
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("no formula anchor line", result.stderr)

    def test_single_discovery_block_fails(self):
        path = self.chapter_path("04-logarithms.md")
        lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
        kept = []
        seen = 0
        for line in lines:
            if "停下来想一想" in line:
                if seen == 0:
                    kept.append(line)
                seen += 1
            else:
                kept.append(line)
        path.write_text("".join(kept), encoding="utf-8")
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("need at least 2", result.stderr)

    def test_missing_insight_naming_fails(self):
        path = self.chapter_path("04-logarithms.md")
        self.remove_lines_containing(path, "你刚才发现了什么")
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing insight naming", result.stderr)

    def test_missing_thinking_moves_footer_fails(self):
        path = self.chapter_path("04-logarithms.md")
        self.remove_lines_containing(path, "这一章你练的思考动作")
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("thinking-moves footer", result.stderr)

    def test_curriculum_reference_in_reader_page_fails(self):
        path = self.chapter_path("04-logarithms.md")
        path.write_text(
            path.read_text(encoding="utf-8") + "\n人教版教材把这一节放在初三。\n",
            encoding="utf-8",
        )
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("plain knowledge content", result.stderr)

    def test_missing_english_discovery_block_fails(self):
        path = self.root / "src" / "en" / "math" / "01-probability-intuition.md"
        self.remove_lines_containing(path, "Stop and Think")
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing discovery block", result.stderr)

    def test_missing_cross_path_links_fails(self):
        path = self.chapter_path("01-probability-intuition.md")
        lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
        kept = [line for line in lines if "../" not in line]
        path.write_text("".join(kept), encoding="utf-8")
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("at least two chapters in different knowledge paths", result.stderr)

    def test_about_hello_required_heading_fails(self):
        path = self.root / "src" / "zh" / "about-hello.md"
        path.write_text(path.read_text(encoding="utf-8").replace("## 使命", "## 目标", 1), encoding="utf-8")
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing required H2 section '使命'", result.stderr)

    def test_faq_feedback_link_fails(self):
        path = self.root / "src" / "zh" / "faq.md"
        path.write_text(
            path.read_text(encoding="utf-8").replace("#feedback-form-placeholder", "#feedback"),
            encoding="utf-8",
        )
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing labeled feedback link", result.stderr)

    def test_glossary_canonical_heading_fails(self):
        path = self.root / "src" / "zh" / "glossary.md"
        path.write_text(path.read_text(encoding="utf-8").replace("## 假说", "## 猜测", 1), encoding="utf-8")
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing canonical term heading '假说'", result.stderr)

    def test_stale_frontier_without_reviewed_at_fails(self):
        path = self.root / "src" / "zh" / "math" / "frontier.md"
        path.write_text(
            re.sub(
                r'as_of: "\d{4}-\d{2}-\d{2}"',
                'as_of: "2020-01-01"',
                path.read_text(encoding="utf-8"),
                count=1,
            ),
            encoding="utf-8",
        )
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("frontier as_of is older than 12 months", result.stderr)

    def test_bilingual_parity_mismatch_fails(self):
        path = self.root / "src" / "en" / "math" / "01-probability-intuition.md"
        text = path.read_text(encoding="utf-8").replace("difficulty: foundational", "difficulty: advanced", 1)
        path.write_text(text, encoding="utf-8")
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("bilingual parity mismatch for 'difficulty'", result.stderr)

    def test_path_mermaid_graph_mismatch_fails(self):
        graph_path = self.root / "src" / "zh" / "math" / "graph.json"
        graph = json.loads(graph_path.read_text(encoding="utf-8"))
        graph["nodes"].append(
            {
                "id": "unlisted-node",
                "type": "concept",
                "label": "Unlisted Node",
                "chapter": "01-probability-intuition.md",
            }
        )
        graph_path.write_text(json.dumps(graph), encoding="utf-8")
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("no rendered path-level Mermaid graph matches graph.json", result.stderr)

    def test_english_fk_warning(self):
        path = self.root / "src" / "en" / "math" / "01-probability-intuition.md"
        complex_sentence = (
            "\nProbability theory fundamentally necessitates extraordinarily sophisticated epistemological "
            "considerations concerning indeterminate stochastic phenomena and counterintuitive statistical "
            "regularities across exceptionally heterogeneous observational circumstances.\n"
        )
        path.write_text(
            path.read_text(encoding="utf-8") + complex_sentence * 100,
            encoding="utf-8",
        )
        result = self.run_validator("--skip-html")
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertIn("English Flesch-Kincaid grade", result.stderr)

    def test_error_messages_include_file_line_and_fix_hint(self):
        path = self.chapter_path("04-logarithms.md")
        self.remove_lines_containing(path, "停下来想一想")
        result = self.run_validator("--skip-html")
        self.assertEqual(result.returncode, 1, msg=result.stderr)
        self.assertRegex(
            result.stderr,
            rf"{re.escape(str(path))}:\d+: missing discovery block",
        )
        self.assertIn("→ fix:", result.stderr)

    def test_malformed_yaml_reports_file_line(self):
        path = self.chapter_path()
        text = path.read_text(encoding="utf-8").replace("title:", "title: [bad", 1)
        path.write_text(text, encoding="utf-8")
        result = self.run_validator("--skip-html")
        self.assertEqual(result.returncode, 1, msg=result.stderr)
        self.assertRegex(
            result.stderr,
            rf"{re.escape(str(path))}:3: invalid YAML frontmatter",
        )
        self.assertIn("→ fix:", result.stderr)

    def test_success_verdict_reports_advisory_warning_count(self):
        path = self.chapter_path()
        fragmented = "\n".join(["这是很短的话。"] * 70)
        path.write_text(
            path.read_text(encoding="utf-8") + "\n" + fragmented + "\n",
            encoding="utf-8",
        )
        result = self.run_validator("--skip-html")
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertRegex(
            result.stdout.strip().splitlines()[-1],
            r"^OK — 0 errors, [1-9]\d* warnings \(advisory\)$",
        )

    def test_failure_verdict_line(self):
        path = self.chapter_path("04-logarithms.md")
        self.remove_lines_containing(path, "停下来想一想")
        result = self.run_validator("--skip-html")
        self.assertEqual(result.returncode, 1, msg=result.stderr)
        self.assertRegex(
            result.stderr.strip().splitlines()[-1],
            r"^FAIL — \d+ errors, \d+ warnings$",
        )
        self.assertTrue(
            all(
                line.startswith(("ERROR: ", "WARN: ", "FAIL — "))
                for line in result.stderr.splitlines()
            ),
            msg=result.stderr,
        )

    def test_help_documents_flags_and_exit_codes(self):
        result = self.run_validator("--help")
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        help_text = " ".join(result.stdout.split())
        for flag in ("--root", "--book-dir", "--skip-html", "--verbose"):
            self.assertIn(flag, help_text)
        for marker in ("Exit codes:", "0 = ok", "1 = findings", "2 = crash"):
            self.assertIn(marker, help_text)

    def test_fix_book_urls_prefix_and_exit_codes(self):
        script = M1 / "scripts" / "fix_book_urls.py"
        missing = subprocess.run(
            [sys.executable, str(script), "--book-dir", str(self.root / "missing-book")],
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(missing.returncode, 1)
        self.assertTrue(missing.stderr.startswith("ERROR:"), msg=missing.stderr)
        ok = subprocess.run(
            [sys.executable, str(script), "--book-dir", str(self.root / "book")],
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(ok.returncode, 0, msg=ok.stderr)
        self.assertTrue(ok.stdout.startswith("OK — "), msg=ok.stdout)

    def test_mathpunc_compat_error_prefix_and_exit_code(self):
        script = M1 / "scripts" / "mathpunc_compat.py"
        result = subprocess.run(
            [sys.executable, str(script)],
            input="not-json",
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 1, msg=result.stderr)
        self.assertTrue(result.stderr.startswith("ERROR:"), msg=result.stderr)

    def test_verbose_gates_info_metrics(self):
        quiet = self.run_validator("--skip-html")
        self.assertEqual(quiet.returncode, 0, msg=quiet.stderr)
        self.assertNotIn("INFO:", quiet.stdout)
        verbose = self.run_validator("--skip-html", "--verbose")
        self.assertEqual(verbose.returncode, 0, msg=verbose.stderr)
        self.assertIn("INFO: prose zh FR-024 metrics:", verbose.stdout)
        self.assertIn("INFO: prose en FK metrics:", verbose.stdout)

    def test_crash_exits_2_with_compact_trace(self):
        path = self.chapter_path()
        path.unlink()
        path.mkdir()
        result = self.run_validator("--skip-html")
        self.assertEqual(result.returncode, 2, msg=result.stderr)
        self.assertIn("ERROR: validator crashed:", result.stderr)
        self.assertIn("IsADirectoryError", result.stderr)
        self.assertRegex(
            result.stderr,
            r"\(at .+:\d+; rerun with --verbose for full trace\)",
        )
        verbose = self.run_validator("--skip-html", "--verbose")
        self.assertEqual(verbose.returncode, 2, msg=verbose.stderr)
        self.assertIn("Traceback (most recent call last):", verbose.stderr)

    def test_measured_reading_time_over_ceiling_warns(self):
        path = self.chapter_path()
        filler = "这一段补充说明前面的概念在真实问题里的用法。" * 240
        path.write_text(
            path.read_text(encoding="utf-8") + "\n" + filler + "\n",
            encoding="utf-8",
        )
        result = self.run_validator("--skip-html")
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertIn("measured reading time", result.stderr)
        self.assertIn("math SC-008 tier ceiling", result.stderr)
        self.assertIn("chars ÷ 350", result.stderr)
        self.assertIn("SC-008 re-baseline", result.stderr)
        self.assertIn("thresholds are frozen afterward", result.stderr)

    def test_measured_reading_time_non_math_tier_warns(self):
        path = self.root / "src" / "zh" / "philosophy" / "01-thinking-frameworks.md"
        filler = "这一段补充说明前面的概念在真实问题里的用法。" * 150
        path.write_text(
            path.read_text(encoding="utf-8") + "\n" + filler + "\n",
            encoding="utf-8",
        )
        result = self.run_validator("--skip-html")
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertIn("non-math SC-008 tier ceiling", result.stderr)
        self.assertIn("12-minute", result.stderr)

    def test_path_project_heading_missing_in_math_final_review_fails(self):
        path = self.root / "src" / "zh" / "math" / "14-comprehensive-self-check.md"
        self.remove_lines_containing(path, "## 路径实践项目")
        result = self.run_validator("--skip-html")
        self.assertEqual(result.returncode, 1, msg=result.stderr)
        self.assertIn("missing required H2 section '## 路径实践项目'", result.stderr)
        self.assertIn("→ fix:", result.stderr)
        self.assertIn(str(path), result.stderr)

    def test_path_project_heading_not_enforced_on_order8_baseline(self):
        path = self.root / "src" / "zh" / "philosophy" / "08-comprehensive-review.md"
        self.remove_lines_containing(path, "## 路径实践项目")
        result = self.run_validator("--skip-html")
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertNotIn("missing required H2 section '## 路径实践项目'", result.stderr)

    def test_path_project_heading_missing_on_order9_review_fails(self):
        src = self.root / "src" / "zh" / "philosophy" / "08-comprehensive-review.md"
        dst = src.with_name("09-comprehensive-review.md")
        text = src.read_text(encoding="utf-8")
        text = text.replace("order: 8", "order: 9", 1)
        text = "\n".join(
            line for line in text.splitlines() if "## 路径实践项目" not in line
        ) + "\n"
        dst.write_text(text, encoding="utf-8")
        result = self.run_validator("--skip-html")
        self.assertEqual(result.returncode, 1, msg=result.stderr)
        self.assertIn(str(dst), result.stderr)
        self.assertIn("missing required H2 section '## 路径实践项目'", result.stderr)

    def test_unlisted_markdown_fails(self):
        orphan = self.root / "src" / "zh" / "extra-note.md"
        orphan.write_text("# 孤儿笔记\n\n未列入 SUMMARY 的草稿。\n", encoding="utf-8")
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("unlisted markdown file (not in SUMMARY.md)", result.stderr)
        self.assertIn("orphan-recurrence guard", result.stderr)
        self.assertIn(str(orphan), result.stderr)

    def test_duplicate_part_label_fails(self):
        summary = self.root / "src" / "SUMMARY.md"
        summary.write_text(
            summary.read_text(encoding="utf-8") + "\n# 中文 · 数学路径\n",
            encoding="utf-8",
        )
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("duplicate Part label '中文 · 数学路径'", result.stderr)
        self.assertIn("unique display label", result.stderr)

    def test_r1_near_collision_pair_warns(self):
        summary = self.root / "src" / "SUMMARY.md"
        summary.write_text(
            summary.read_text(encoding="utf-8") + "\n# 中文 · 生活路径\n",
            encoding="utf-8",
        )
        result = self.run_validator("--skip-html")
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertIn("near-collision pair", result.stderr)
        self.assertIn("实践·Practice", result.stderr)
        self.assertIn("T237", result.stderr)

    def test_readme_path_label_mismatch_fails(self):
        readme = self.root / "src" / "README.md"
        readme.write_text(
            readme.read_text(encoding="utf-8").replace(
                "[数学路径](zh/math/01-probability-intuition.md)",
                "[常识路径](zh/math/01-probability-intuition.md)",
                1,
            ),
            encoding="utf-8",
        )
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("does not match the canonical label for zh/math", result.stderr)
        self.assertIn("常识路径", result.stderr)

    def test_apex_preview_advisory_warns(self):
        path = self.chapter_path("04-logarithms.md")
        text = path.read_text(encoding="utf-8")
        start = text.index("## 你会学到什么")
        end = text.index("## ", start + 5)
        replacement = "## 你会学到什么\n\n- 了解对数的定义。\n- 会把乘除变成加减。\n\n"
        path.write_text(text[:start] + replacement + text[end:], encoding="utf-8")
        result = self.run_validator("--skip-html")
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertIn("pyramid advisory (apex-preview)", result.stderr)
        self.assertIn("capability promise", result.stderr)
        self.assertIn("FR-021(d)", result.stderr)
        self.assertIn("docs/style-guide.md", result.stderr)

    def test_heading_claim_advisory_warns(self):
        path = self.chapter_path("03-exponential-growth.md")
        path.write_text(
            path.read_text(encoding="utf-8").replace(
                "### 线性增长每次只加同一个数", "### 线性增长", 1
            ),
            encoding="utf-8",
        )
        result = self.run_validator("--skip-html")
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertIn("pyramid advisory (heading-claim)", result.stderr)
        self.assertIn("'线性增长'", result.stderr)
        self.assertIn("bare topic label", result.stderr)

    def test_suspicious_first_sentence_advisory_warns(self):
        path = self.chapter_path("03-exponential-growth.md")
        text = path.read_text(encoding="utf-8")
        marker = "## 历史脉络\n\n"
        self.assertIn(marker, text)
        path.write_text(
            text.replace(marker, marker + "然而，这个故事要从一张棋盘说起。\n", 1),
            encoding="utf-8",
        )
        result = self.run_validator("--skip-html")
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertIn("pyramid advisory (first-sentence)", result.stderr)
        self.assertIn("'历史脉络' opens with a suspicious first sentence", result.stderr)
        self.assertIn("然而，这个故事要从一张棋盘说起。…", result.stderr)

    def test_model_tag_without_anchor_warns(self):
        path = self.chapter_path()
        text = path.read_text(encoding="utf-8")
        anchor = "[概率思维](../mental_models.md#probabilistic-thinking-概率思维)"
        self.assertIn(anchor, text, "fixture must carry the model anchor link")
        path.write_text(text.replace(anchor, "这套思考方式", 1), encoding="utf-8")
        result = self.run_validator("--skip-html")
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertIn(
            "model tag 'probabilistic-thinking' has no anchor in the body", result.stderr
        )
        self.assertIn("editorial pass T239", result.stderr)
        self.assertIn("never auto-edit", result.stderr)

    def test_model_linkage_reports_zh_name_map_and_fallback(self):
        verbose = self.run_validator("--skip-html", "--verbose")
        self.assertEqual(verbose.returncode, 0, msg=verbose.stderr)
        self.assertIn(
            "INFO: model-tag linkage: zh-name map built from src/zh/mental_models.md",
            verbose.stdout,
        )
        (self.root / "src" / "zh" / "mental_models.md").unlink()
        fallback = self.run_validator("--skip-html", "--verbose")
        self.assertIn("falling back to ID-only matching", fallback.stdout)

    def insert_math_section(self, name, block):
        path = self.chapter_path(name)
        text = path.read_text(encoding="utf-8")
        marker = "## 小结与下一步"
        self.assertIn(marker, text, "fixture must carry the summary heading")
        path.write_text(text.replace(marker, block + marker, 1), encoding="utf-8")
        return path

    def zero_skip_warnings_for(self, result, filename):
        return [
            line
            for line in result.stderr.splitlines()
            if "zero-skip advisory" in line and filename in line
        ]

    def test_zero_skip_numeric_first_advisory_warns(self):
        block = (
            "## 临时极限小节\n\n把这个动作直接写成一般式子：\n\n"
            "$$f'(x)=\\lim_{h\\to0}\\frac{f(x+h)-f(x)}{h}$$\n\n"
        )
        self.insert_math_section("03-exponential-growth.md", block)
        result = self.run_validator("--skip-html")
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertEqual(len(self.zero_skip_warnings_for(result, "03-exponential-growth")), 1)
        self.assertIn("zero-skip advisory (numeric-first)", result.stderr)
        self.assertIn("no numeric antecedent", result.stderr)
        self.assertIn("FR-016 numeric-first", result.stderr)

    def test_zero_skip_numeric_first_clean_with_numeric_antecedent(self):
        block = (
            "## 临时极限小节\n\n"
            "先用真实数字走一遍：取 $h=0.1$、$0.01$、$0.001$，把每一步除法写全，"
            "得到平均速度 $6.1$、$6.01$、$6.001$。\n\n"
            "$$f'(x)=\\lim_{h\\to0}\\frac{f(x+h)-f(x)}{h}$$\n\n"
        )
        self.insert_math_section("03-exponential-growth.md", block)
        result = self.run_validator("--skip-html")
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertEqual(self.zero_skip_warnings_for(result, "03-exponential-growth"), [])

    def test_zero_skip_self_check_digit_advisory_warns(self):
        path = self.chapter_path("01-probability-intuition.md")
        text = path.read_text(encoding="utf-8")
        self.assertGreaterEqual(text.count("</details>"), 1, "fixture must carry a details answer")
        injection = (
            "</details>\n\n<details><summary>参考要点（补充）</summary>\n\n"
            "从极限的定义推导频率的稳定值，再按求导的步骤说明瞬时变化，"
            "最后用积分把每一步拼起来即可。\n\n</details>"
        )
        path.write_text(text.replace("</details>", injection, 1), encoding="utf-8")
        result = self.run_validator("--skip-html")
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertEqual(
            len(self.zero_skip_warnings_for(result, "01-probability-intuition")), 1
        )
        self.assertIn("zero-skip advisory (self-check-digit)", result.stderr)
        self.assertIn("contains no digit", result.stderr)
        self.assertIn("FR-016 chain re-walk", result.stderr)

    def test_zero_skip_self_check_digit_clean_with_digits(self):
        path = self.chapter_path("01-probability-intuition.md")
        text = path.read_text(encoding="utf-8")
        self.assertGreaterEqual(text.count("</details>"), 1, "fixture must carry a details answer")
        injection = (
            "</details>\n\n<details><summary>参考要点（补充）</summary>\n\n"
            "从极限的定义推导频率的稳定值：先算 $n=10$、$100$、$1000$ 时的 "
            "$0.7$、$0.52$、$0.503$，再按求导步骤把每一步除法写全。\n\n</details>"
        )
        path.write_text(text.replace("</details>", injection, 1), encoding="utf-8")
        result = self.run_validator("--skip-html")
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertEqual(self.zero_skip_warnings_for(result, "01-probability-intuition"), [])

    def test_zero_skip_counts_reported_in_verbose(self):
        verbose = self.run_validator("--skip-html", "--verbose")
        self.assertEqual(verbose.returncode, 0, msg=verbose.stderr)
        self.assertIn("INFO: zero-skip advisory counts:", verbose.stdout)

    def spec_revision(self):
        spec = self.root / "docs" / "specs" / "001-general-knowledge" / "spec.md"
        dates = re.findall(r"(?m)^\*\*Updated\*\*: (\d{4}-\d{2}-\d{2})", spec.read_text(encoding="utf-8"))
        self.assertEqual(len(dates), 1, "fixture needs one spec revision")
        return dates[0]

    def test_freshness_stamp_missing_fails(self):
        tasks = self.root / "docs" / "specs" / "001-general-knowledge" / "tasks.md"
        revision = self.spec_revision()
        self.remove_lines_containing(tasks, f"synced-to-spec: {revision}")
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing 'synced-to-spec:' stamp", result.stderr)
        self.assertIn(str(tasks), result.stderr)
        self.assertIn(f"(spec Updated: {revision})", result.stderr)

    def test_freshness_stamp_stale_fails(self):
        agents = self.root / "AGENTS.md"
        revision = self.spec_revision()
        text = agents.read_text(encoding="utf-8")
        self.assertIn(f"synced-to-spec: {revision}", text)
        agents.write_text(
            text.replace(f"synced-to-spec: {revision}", "synced-to-spec: 2000-01-01", 1),
            encoding="utf-8",
        )
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("'synced-to-spec: 2000-01-01' does not match the spec", result.stderr)
        self.assertIn(f"(Updated: {revision})", result.stderr)
        self.assertIn("refresh its stamp after a real sync", result.stderr)

    def test_missing_kernel_support_page_fails(self):
        (self.root / "src" / "zh" / "world_logic.md").unlink()
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing required support page", result.stderr)
        self.assertIn("world_logic.md", result.stderr)

    def test_world_logic_required_h2_missing_fails(self):
        path = self.root / "src" / "zh" / "world_logic.md"
        path.write_text(
            path.read_text(encoding="utf-8").replace("## 跨层机制", "## 其它机制", 1),
            encoding="utf-8",
        )
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing required H2 section '## 跨层机制'", result.stderr)

    def test_world_logic_checklist_count_fails(self):
        path = self.root / "src" / "zh" / "world_logic.md"
        lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
        out = []
        removed = False
        in_section = False
        for line in lines:
            if line.startswith("### 一页纸内核检查表"):
                in_section = True
            elif in_section and line.startswith("### "):
                in_section = False
            if in_section and not removed and line.startswith("- [ ]"):
                removed = True
                continue
            out.append(line)
        self.assertTrue(removed, "fixture must contain a checklist checkbox")
        path.write_text("".join(out), encoding="utf-8")
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("checkbox items; expected 4", result.stderr)

    def test_world_logic_budget_exceeded_fails(self):
        path = self.root / "src" / "zh" / "world_logic.md"
        path.write_text(
            path.read_text(encoding="utf-8") + "\n" + "超预算测试文字。" * 700 + "\n",
            encoding="utf-8",
        )
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("D3 budget exceeded", result.stderr)
        self.assertIn("world_logic.md", result.stderr)

    def test_independent_capability_required_h2_missing_fails(self):
        path = self.root / "src" / "zh" / "independent_capability.md"
        path.write_text(
            path.read_text(encoding="utf-8").replace("## 品味与判断", "## 品味", 1),
            encoding="utf-8",
        )
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing required H2 section '## 品味与判断'", result.stderr)

    def test_independent_capability_path_brief_word_budget_fails(self):
        path = self.root / "src" / "en" / "independent_capability.md"
        text = path.read_text(encoding="utf-8")
        marker = "#### Path Practice Project Brief: Math\n"
        self.assertIn(marker, text)
        text = text.replace(marker, marker + "\n" + "word " * 320 + "\n", 1)
        path.write_text(text, encoding="utf-8")
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("path project brief 'Path Practice Project Brief: Math'", result.stderr)
        self.assertIn("max 300", result.stderr)

    def test_kernel_support_page_parity_mismatch_fails(self):
        path = self.root / "src" / "en" / "world_logic.md"
        path.write_text(
            path.read_text(encoding="utf-8") + "\n## Extra Section\n\nText.\n",
            encoding="utf-8",
        )
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("bilingual support-page heading parity mismatch", result.stderr)
        self.assertIn("world_logic.md", result.stderr)


if __name__ == "__main__":
    unittest.main()
