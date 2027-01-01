"""Keep both TOCs and the default linear route aligned with T933."""
import re
import shutil
import tempfile
import unittest
from pathlib import Path

from validate_book import ALL_CHAPTERS, PATHS, SUPPORT_PAGES, validate_summary

ROOT = Path(__file__).resolve().parents[1]
ROUTE = ("math", "philosophy", "nature", "society", "life", "craft")


def summary_links(text):
    return re.findall(r"(?m)^\s*[-*]\s+\[[^\]]+\]\(([^)]+)\)", text)


def summary_sections(text):
    sections = {}
    current = None
    for line in text.splitlines():
        heading = re.match(r"^#\s+(.+?)\s*$", line)
        if heading:
            current = heading.group(1)
            sections[current] = []
            continue
        link = re.match(r"^\s*[-*]\s+\[[^\]]+\]\(([^)]+)\)", line)
        if link and current:
            sections[current].append(link.group(1))
    return sections


class RouteOrder(unittest.TestCase):
    def setUp(self):
        self.text = (ROOT / "src/SUMMARY.md").read_text(encoding="utf-8")

    def test_summary_checks_pass_and_paths_follow_the_route_in_both_languages(self):
        errors = []
        validate_summary(ROOT, errors)
        self.assertEqual(errors, [])
        self.assertEqual(PATHS, ROUTE)
        sections = summary_sections(self.text)
        for prefix, labels in (
            ("中文", {"math": "中文 · 数学路径", "philosophy": "中文 · 思想路径",
                      "nature": "中文 · 自然路径", "society": "中文 · 社会路径",
                      "life": "中文 · 人生路径", "craft": "中文 · 创造路径"}),
            ("English", {"math": "English · Math Path",
                         "philosophy": "English · Philosophy Path",
                         "nature": "English · Nature Path",
                         "society": "English · Society Path",
                         "life": "English · Life Path",
                         "craft": "English · Craft Path"}),
        ):
            ordered = [labels[p] for p in ROUTE]
            positions = [list(sections).index(label) for label in ordered]
            self.assertEqual(positions, sorted(positions), prefix)
            for path in ROUTE:
                links = sections[labels[path]]
                lang = "zh" if prefix == "中文" else "en"
                self.assertEqual(
                    links,
                    [f"{lang}/{path}/{name}" for name in ALL_CHAPTERS[path]]
                    + [f"{lang}/{path}/frontier.md"],
                    (prefix, path),
                )
                self.assertEqual(len(links[:-1]), 14 if path == "math" else 9)

    def test_direct_entry_and_frontiers_exist_for_every_listed_target(self):
        links = summary_links(self.text)
        self.assertEqual(len(links), len(set(links)))
        for target in links:
            self.assertTrue((ROOT / "src" / target).is_file(), target)
        for page in SUPPORT_PAGES:
            self.assertIn(f"zh/{page}", links)
            self.assertIn(f"en/{page}", links)

    def _validate_mutated(self, mutate):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "src").mkdir()
            for target in summary_links(self.text):
                path = root / "src" / target
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("", encoding="utf-8")
            summary = root / "src/SUMMARY.md"
            summary.write_text(mutate(self.text), encoding="utf-8")
            errors = []
            validate_summary(root, errors)
            return " ".join(errors)

    def test_omitted_or_duplicated_chapters_fail_independently(self):
        omitted = self._validate_mutated(
            lambda text: text.replace(
                "- [01 概率：从直觉到数数](zh/math/01-probability-intuition.md)\n", "", 1
            )
        )
        self.assertIn("missing SUMMARY entry zh/math/01-probability-intuition.md", omitted)
        duplicated = self._validate_mutated(
            lambda text: text + "\n- [重复概率](zh/math/01-probability-intuition.md)\n"
        )
        self.assertIn("duplicate SUMMARY entry 'zh/math/01-probability-intuition.md'", duplicated)

    def test_misplaced_chapter_or_old_path_order_fails(self):
        def swap_chapters(text):
            a = "- [01 概率：从直觉到数数](zh/math/01-probability-intuition.md)"
            b = "- [02 统计：从平均数到判断力](zh/math/02-statistics-judgment.md)"
            return text.replace(a, "__A__", 1).replace(b, a, 1).replace("__A__", b)

        misplaced = self._validate_mutated(swap_chapters)
        self.assertIn("SUMMARY entries must follow the approved order", misplaced)

        def old_order(text):
            start = text.index("# 中文 · 自然路径")
            mid = text.index("# 中文 · 社会路径")
            end = text.index("# 中文 · 人生路径")
            return text[:start] + text[mid:end] + text[start:mid] + text[end:]

        stale = self._validate_mutated(old_order)
        self.assertIn("SUMMARY entries must follow the approved order", stale)


if __name__ == "__main__":
    unittest.main()
