"""Check the archived pilot records without requiring the live book to stay at 108 chapters."""
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from scripts.audit_baseline import DOCS, verify_judgments


class BaselineAuditTests(unittest.TestCase):
    def setUp(self):
        self.book = json.loads((DOCS / "baseline-inventory.json").read_text())
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name) / "records"
        shutil.copytree(DOCS / "baseline-audit", self.folder)

    def test_language_coverage(self):
        totals = verify_judgments(self.book, self.folder)
        for lang in ("zh", "en"):
            self.assertEqual(48, totals[lang, "PASS"] + totals[lang, "HOLD"])
            self.assertEqual(6, totals[lang, "review"])

    def test_reject_stale_revision(self):
        self.book["revision"] = "obsolete"
        with self.assertRaisesRegex(ValueError, "revision"):
            verify_judgments(self.book, self.folder)

    def test_score_boundaries(self):
        path = self.folder / "math.md"
        original = path.read_text()
        for digits, total, checks, valid in (
            ("2322222", 20, "11111", True),
            ("2222222", 18, "11111", False),
            ("0333333", 24, "11111", False),
            ("3333333", 27, "11101", False),
            ("3333333", 26, "11111", False),
        ):
            with self.subTest(scores=digits, total=total, checks=checks):
                changed = original.replace("3333333 | 27 | 11111", f"{digits} | {total} | {checks}", 1)
                self.assertNotEqual(original, changed)
                path.write_text(changed)
                if valid:
                    verify_judgments(self.book, self.folder)
                else:
                    with self.assertRaisesRegex(ValueError, "verdict"):
                        verify_judgments(self.book, self.folder)

    def test_invalid_evidence_and_language(self):
        path = self.folder / "math.md"
        original = path.read_text()
        for before, after in (("src/zh/", "src/en/"), ("| S1 ", "| S999 ")):
            with self.subTest(before=before):
                changed = original.replace(before, after, 1)
                self.assertNotEqual(original, changed)
                path.write_text(changed)
                with self.assertRaisesRegex(ValueError, "evidence"):
                    verify_judgments(self.book, self.folder)

    def test_wrong_source_inside_valid_range(self):
        path = self.folder / "nature.md"
        text = path.read_text()
        self.assertIn("M3 Reynolds", text)
        path.write_text(text.replace("M3 Reynolds", "M4 Reynolds", 1))
        with self.assertRaisesRegex(ValueError, "evidence"):
            verify_judgments(self.book, self.folder)

    def test_missing_review_project(self):
        path = self.folder / "math.md"
        path.write_text(path.read_text().rstrip().rsplit("\n", 1)[0])
        with self.assertRaisesRegex(ValueError, "transfer review"):
            verify_judgments(self.book, self.folder)
