import unittest

from old.m1.scripts.mdbook_frontmatter import render_chapter
from scripts.sync_reading_times import ROOT, estimate, updates


class ReadingMaterialsTests(unittest.TestCase):
    def test_estimates_round_up_in_each_language(self):
        self.assertEqual(estimate("en", "word " * 200), 1)
        self.assertEqual(estimate("en", "word " * 201), 2)
        self.assertEqual(estimate("zh", "字" * 701), 3)

    def test_chapter_and_index_estimates_match_prose(self):
        self.assertEqual([str(path) for path, _ in updates(ROOT)], [])

    def test_sources_are_localized_escaped_and_rendered_once(self):
        for lang, title in (("zh", "参考来源"), ("en", "Sources")):
            content = f"---\nlang: {lang}\norder: 1\nsources:\n  - 'A & B <script>'\n---\n# Example\n"
            result = render_chapter(content)
            self.assertIn(f"<h2>{title}</h2>", result)
            self.assertIn("A &amp; B &lt;script&gt;", result)
            self.assertNotIn("order:", result)
            self.assertEqual(render_chapter(result), result)

    def test_frontier_keeps_its_own_bibliography(self):
        content = "---\nkind: frontier\nsources: [book]\n---\n# Frontier\n"
        self.assertEqual(render_chapter(content), "# Frontier\n")

    def test_published_chapter_links_and_sources(self):
        from scripts.validate_book import validate_reader_links
        base = ROOT / "book"
        chapter = base / "zh/math/01-example.html"
        models = base / "zh/mental_models.html"
        pages = {
            chapter: '<main><a href="../mental_models.html#%E5%A4%8D%E5%88%A9">link</a></main>',
            models: '<main><h3 id="复利与累积">复利</h3></main>',
        }
        errors = []
        validate_reader_links(base, pages, errors)
        self.assertEqual(len(errors), 2)
        self.assertIn("missing published sources", errors[0])
        self.assertIn("broken section link", errors[1])
        pages[chapter] = '<main><section class="chapter-sources"></section><a href="../mental_models.html#复利与累积">link</a></main>'
        errors = []
        validate_reader_links(base, pages, errors)
        self.assertEqual(errors, [])
