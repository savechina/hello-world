import json
import unittest
from legacy import section_routes
from check_reconstruction import retry, check_cases
from check_review import ROOT, check_times, check_rows, check_examples, check_comparisons, check_review_links
from validate_book import validate_reader_links


class ReviewTests(unittest.TestCase):
    def test_missing_bookmark_offers_both_books_without_scripts(self):
        site = ROOT / 'book'
        links = [f'{lang}/{page}.html' for lang in ('zh', 'en')
                 for page in ('introduction', 'learning_path')]
        destinations = {site/link: '<main></main>' for link in links}
        destinations[site/'index.html'] = '<main></main>'
        def errors_for(urls):
            body = ''.join(f'<a href="{url}">Read</a>' for url in urls)
            pages = {**destinations, site/'404.html': (
                '<base href="/hello-world/"><main><h1 id="error">404</h1>'+body+'</main>')}
            errors = []
            validate_reader_links(site, pages, errors)
            return ' '.join(errors)
        self.assertEqual(errors_for(links), '')
        self.assertIn('missing recovery link', errors_for(links[:-1]))
        self.assertIn('missing reader page', errors_for(links+['en/missing.html']))
        self.assertIn('broken section link', errors_for(links+['#error']))

    def test_home_page_chapter_links_are_checked(self):
        site = ROOT / 'book'
        text = '<main><a href="zh/learning_path.html#retired">Map</a></main>'
        errors = []
        validate_reader_links(site, {site/'index.html':text, site/'zh/learning_path.html':''}, errors)
        self.assertIn('broken section link', ' '.join(errors))

    def test_review_links_are_checked_after_worklists_and_question_sheets(self):
        from harness import STEPS
        steps = [step[1] for step in STEPS]
        check = steps.index('scripts/check_review.py')
        for dependency in ('scripts/check_reading.py', 'scripts/review_passages.py',
                           'scripts/practice.py'):
            self.assertLess(steps.index(dependency), check)
        self.assertIn('--refresh-queues', STEPS[steps.index('scripts/check_reading.py')])

    def setUp(self):
        folder = ROOT / "review"
        self.ledger = (folder / "models.md").read_text()
        self.prompts = (folder / "questions.md").read_text()
        self.slugs = {slug for slug in json.loads((folder/"edition.json").read_text())
                      if not slug.split("/")[1].startswith(
                          "14-" if slug.startswith("math/") else "09-")}

    def test_local_preview_uses_source_and_explicit_heading_before_build(self):
        page = ROOT/"REVIEW.md"
        base = "http://127.0.0.1:3000/"
        check_review_links(page, f"[start]({base})")
        for lang in ("zh", "en"):
            check_review_links(page, f"[start]({base}{lang}/introduction.html#one-card)")
        for bad in (base+"#missing", base+"zh/missing.html", base+"en/introduction.html#wrong",
                    "review/missing.md", base+"zh/../REVIEW.html"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                check_review_links(page, f"[start]({bad})")

    def test_only_current_reading_times_are_recomputed(self):
        pages = json.loads((ROOT/'review/edition.json').read_text())
        overview = (ROOT/'REVIEW.md').read_text()
        check_times(overview.replace('154 → 154', '154 → 153', 1), pages)
        for name in ('math', '非数学合计'):
            line = next(s for s in overview.splitlines() if s.startswith('| '+name+' | '))
            with self.subTest(name=name), self.assertRaisesRegex(ValueError, 'en '+name):
                stale = line.rsplit(' → ', 1)[0]+' → 0 |'
                check_times(overview.replace(line, stale), pages)

    def test_incomplete_routes(self):
        with self.assertRaises(ValueError):
            section_routes("zh/old.html", {"anchors":["a"],"routes":{}}, set(), set)

    def test_alternative_tracks_each_model_question(self):
        replies = (ROOT/'review/model-trials.md').read_text()
        row = next(line for line in replies.splitlines() if line.startswith('| L06 |'))
        for wrong in ['', row+'\n'+row, row.replace('30 |', '31 |'),
                      row.replace('L06', 'L07'), row.rsplit(' | ', 1)[0]+' |  |']:
            with self.subTest(wrong=wrong), self.assertRaises(ValueError):
                check_comparisons(self.ledger, replies.replace(row, wrong))

    def test_wrong_language_or_missing_fragment(self):
        pages = {"zh/new.html","en/new.html"}
        for target in ("en/new.html#b","zh/new.html#bad","zh/unknown.html#b"):
            with self.assertRaises(ValueError):
                section_routes("zh/old.html", {"anchors":["a"],"routes":{"a":target}},
                               pages, lambda _: {"b"})

    def test_split_topics(self):
        saved = json.loads((ROOT/"legacy.json").read_text())
        for lang in ("zh","en"):
            for old, index, target in [("nature/06-",7,"nature/06-"),
                                       ("nature/07-",7,"nature/06-"),
                                       ("nature/07-",8,"nature/04-"),
                                       ("nature/04-",8,"society/07-"),
                                       ("philosophy/07-",8,"philosophy/02-")]:
                row = next(v for k,v in saved.items() if k.startswith(lang+"/"+old))
                self.assertTrue(row["routes"][row["anchors"][index]].startswith(lang+"/"+target))

    def test_second_attempt(self):
        for lang in ("zh", "en"):
            chapter = next((ROOT/"src"/lang/"math").glob("12-*.md")).read_text()
            question, answer = retry(chapter, lang)
            for changed in (chapter.replace(question, ""), answer + chapter,
                            chapter.replace("<details>", "<details open>"),
                            chapter.replace("</details>", "", 1).replace("</details>", "")):
                with self.assertRaises(ValueError):
                    retry(changed, lang)

    def test_conditional_cases(self):
        check_cases()

    def test_examples(self):
        check_examples()

    def test_missing_comparison(self):
        with self.assertRaises(ValueError):
            check_rows(self.ledger.replace("| [M01]", "deleted"), self.prompts, self.slugs)

    def test_wrong_translation(self):
        with self.assertRaises(ValueError):
            check_rows(self.ledger.replace("../src/en/math/", "../src/en/life/", 1),
                       self.prompts, self.slugs)

    def test_false_promotion(self):
        with self.assertRaises(ValueError):
            check_rows(self.ledger.replace("条件推演", "保留"), self.prompts, self.slugs)

    def test_weight_error(self):
        with self.assertRaises(ValueError):
            check_rows(self.ledger.replace(" / 27 / ", " / 26 / ", 1), self.prompts, self.slugs)

    def test_missing_question(self):
        with self.assertRaises(ValueError):
            check_rows(self.ledger, self.prompts.replace("53. ", "52. "), self.slugs)


if __name__ == "__main__":
    unittest.main()
