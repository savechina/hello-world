import tempfile
import unittest
from pathlib import Path

from m1.validate_book import validate_path_mermaid


class PathDiagrams(unittest.TestCase):
    def check_map(self, lang, edge, label="Integral"):
        graph = {
            "nodes": [{"id": "rate", "label": "Rate"}, {"id": "area", "label": "Integral"}],
            "edges": [{"source": "rate", "target": "area", "type": "prerequisite"}],
        }
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            page = root / "src" / lang / "learning_path.md"
            page.parent.mkdir(parents=True)
            page.write_text(
                "## Math\n[01](math/01-start.md)\n```mermaid\nflowchart TD\n"
                f'    n_rate["Rate"]\n    n_area["{label}"]\n    {edge}\n```\n'
            )
            errors = []
            validate_path_mermaid(root, lang, "math", graph, errors)
            return errors

    def test_exact_diagram(self):
        for lang in ("zh", "en"):
            self.assertEqual(self.check_map(lang, "n_rate --> n_area"), [])

    def test_direction_type_and_extra_edges(self):
        for lang in ("zh", "en"):
            for edge in ["n_area --> n_rate", "n_rate -.-> n_area", "%% n_rate --> n_area",
                         "n_rate --> n_area\nn_area --> n_rate", "n_rate --> n_area\nn_rate --> n_area",
                         "n_rate --> n_area_extra"]:
                with self.subTest(lang=lang, edge=edge):
                    self.assertIn("SC-022", self.check_map(lang, edge)[0])

    def test_wrong_label(self):
        self.assertIn("SC-022", self.check_map("en", "n_rate --> n_area", "Rate")[0])


class ChapterRoutes(unittest.TestCase):
    def check_routes(self, prerequisite="01-a.md", owner="02-b.md", targets=("b",)):
        from scripts.validate_book import validate_chapter_routes

        chapters = {"01-a.md": {}, "02-b.md": {"prerequisites": [prerequisite],
                                                "concepts": ["b"], "assessment_points": ["check"]}}
        nodes = {"a": {"chapter": "01-a.md"}, "b": {"chapter": "02-b.md"},
                 "check": {"chapter": owner}}
        errors = []
        validate_chapter_routes("graph.json", chapters, nodes, {"a": targets}, errors)
        return " ".join(errors)

    def test_chapter_projection(self):
        self.assertEqual(self.check_routes(), "")
        self.assertIn("SC-024", self.check_routes(targets=()))
        self.assertIn("earlier chapter", self.check_routes(prerequisite="02-b.md"))

    def test_wrong_assessment_home(self):
        self.assertIn("check must belong", self.check_routes(owner="01-a.md"))
