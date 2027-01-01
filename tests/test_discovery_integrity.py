import json
import unittest

from jsonschema import Draft202012Validator
from scripts import audit_baseline, validate_book


class DiscoveryIntegrity(unittest.TestCase):
    def test_comments_and_fences_preserve_locations(self):
        prompt = "> **Stop and Think** What changes?"
        for start, end in [("<!--", "-->"), ("~~~md", "~~~"), ("````", "````")]:
            with self.subTest(start=start):
                text = f"{start}\n{prompt}\n{end}\n{prompt}"
                masked = validate_book._blank_fences(text)
                self.assertEqual(masked.count(prompt), 1)
                self.assertEqual(masked.index(prompt), text.rindex(prompt))

    def test_rendered_pairs(self):
        q = "<blockquote><p><strong>Stop and Think</strong> Why?</p></blockquote>"
        a = "<p><strong>What did you just discover?</strong> Check.</p>"
        for extra in [q+a, a+q, q+a+a, "<!--"+q+a+"-->", "<pre>"+q+a+"</pre>",
                      "<div hidden>"+q+a+"</div>", '<div style="display:none">'+q+a+"</div>"]:
            with self.subTest(extra=extra):
                parser = validate_book.DiscoveryMarkup("en")
                parser.feed("<main>"+q+a+extra+"</main>")
                parser.close()
                self.assertEqual(parser.valid(), extra == q+a)

    def test_rendered_payload_and_count(self):
        q = "<blockquote><p><strong>停下来想一想</strong>：怎么算？</p></blockquote>"
        a = "<p><strong>你刚才发现了什么</strong>：先比较。</p>"
        for extra in (q + a, q.replace("怎么算？", "") + a,
                      q + a.replace("先比较。", "<span hidden>答案</span>"),
                      "<div hidden>" + q + a + "</div>"):
            with self.subTest(extra=extra):
                parser = validate_book.DiscoveryMarkup("zh")
                parser.feed("<main>" + (q + a) * 2 + extra + "<p>无关内容</p></main>")
                parser.close()
                self.assertEqual(parser.valid(expected=3), extra == q + a)

    def test_fence_cannot_close_with_mixed_delimiters(self):
        for fence, other in (("~~~", "`"), ("```", "~")):
            text = f"{fence}md\n{fence}{other}\nexample\n{fence}\nreal"
            self.assertEqual(validate_book._blank_fences(text).strip(), "real")

    def test_assessments_require_a_criterion(self):
        schema = json.loads((audit_baseline.DOCS / "contracts/graph.schema.json").read_text())
        validator = Draft202012Validator(schema["properties"]["nodes"]["items"])
        node = dict(id="point", type="concept", label="test", chapter="01-test.md")
        self.assertTrue(validator.is_valid(node))
        node["type"] = "assessment_point"
        self.assertFalse(validator.is_valid(node))
        self.assertFalse(validator.is_valid(dict(node, criteria=" \t")))
        self.assertTrue(validator.is_valid(dict(node, criteria="Explain the sign.")))

    def test_target_audit_rejects_baseline(self):
        self.check_edition_fixture(target=False)

    def test_target_inventory_has_59_pairs_without_changing_baseline(self):
        self.check_edition_fixture(target=True)

    def check_edition_fixture(self, *, target):
        import tempfile
        from pathlib import Path

        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for lang in ("zh", "en"):
                for domain in ("math", "philosophy", "nature", "society", "life",
                               "craft" if target else "common-sense"):
                    folder = root / "src" / lang / domain
                    folder.mkdir(parents=True)
                    nodes = []
                    count = 14 if domain == "math" else (9 if target else 8)
                    for number in range(1, count + 1):
                        name = f"{number:02}-case.md"
                        ref = f"skill-{number}"
                        nodes.append(dict(id=ref, chapter=name, type="assessment_point", criteria="Explain."))
                        meta = dict(title=name, lang=lang, path=domain, order=number,
                                    assessment_points=[ref], sources=["source"], models=["model"])
                        (folder / name).write_text(f"---\n{json.dumps(meta)}\n---\nExample.")
                    (folder / "graph.json").write_text(json.dumps(dict(lang=lang, path=domain, nodes=nodes)))
            result = audit_baseline.inventory(root, target=target)
            self.assertEqual(result["stage"], "target" if target else "pilot-baseline")
            self.assertEqual(len(result["chapters"]), 59 if target else 54)
            with self.assertRaisesRegex(ValueError, "expected paths"):
                audit_baseline.inventory(root, target=not target)
            # A single foreign graph makes a mixed edition invalid in either language.
            other = root / "src/en" / ("common-sense" if target else "craft")
            other.mkdir()
            (other / "graph.json").write_text("{}")
            with self.assertRaisesRegex(ValueError, "expected paths"):
                audit_baseline.inventory(root, target=target)
