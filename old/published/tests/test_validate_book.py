import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
VALIDATOR = REPO_ROOT / "scripts" / "validate_book.py"


class ValidatorTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)
        shutil.copytree(REPO_ROOT / "src", self.root / "src")
        shutil.copytree(
            REPO_ROOT / "docs" / "specs" / "001-general-knowledge" / "contracts",
            self.root / "docs" / "specs" / "001-general-knowledge" / "contracts",
        )
        shutil.copytree(REPO_ROOT / "assets", self.root / "assets")
        shutil.copytree(REPO_ROOT / "theme", self.root / "theme")
        book_dir = self.root / "book"
        (book_dir / "images").mkdir(parents=True)
        (book_dir / "assets" / "js").mkdir(parents=True)
        shutil.copytree(
            REPO_ROOT / "src" / "assets" / "css" / "fonts",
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
            '<link rel="stylesheet" href="theme/pagetoc-0123456789abcdef.css">'
            "</head><body><span class=\"katex\">x</span>"
            '<script src="assets/js/mermaid-init.js"></script>'
            '<script src="theme/pagetoc-0123456789abcdef.js"></script></body></html>',
            encoding="utf-8",
        )
        (book_dir / "404.html").write_text(
            '<!doctype html><html><head><base href="/hello-world/"></head>'
            "<body>Not found</body></html>",
            encoding="utf-8",
        )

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

    def test_valid_slice_passes(self):
        result = self.run_validator()
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertIn("OK: Chinese math slice validated", result.stdout)
        self.assertNotIn("prose-style warning", result.stderr)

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

    def test_missing_discovery_block_fails(self):
        path = self.chapter_path("04-logarithms.md")
        self.remove_lines_containing(path, "停下来想一想")
        result = self.run_validator("--skip-html")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing discovery block", result.stderr)

    def test_missing_anchor_line_warns(self):
        path = self.chapter_path("04-logarithms.md")
        self.remove_lines_containing(path, "重新走一遍")
        result = self.run_validator("--skip-html")
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertIn("anchor line", result.stderr)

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


if __name__ == "__main__":
    unittest.main()
