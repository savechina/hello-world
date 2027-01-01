from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts.study_preflight import DOMAIN, ROOT, WORLD, snapshot


class StudyPreflight(unittest.TestCase):
    def test_materials_and_changed_sections(self):
        current = snapshot('T311')
        self.assertNotIn(WORLD, snapshot('T314')['files'])
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name in current['files']:
                (root / name).parent.mkdir(parents=True, exist_ok=True)
                (root / name).write_bytes((ROOT / name).read_bytes())
            self.assertEqual(snapshot('T311', root), current)
            with (root / DOMAIN).open('a', encoding='utf-8') as chapter:
                chapter.write('revision')
            self.assertNotEqual(snapshot('T311', root), current)
            (root / WORLD).write_text('### 一页纸内核检查表\n', encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'section'):
                snapshot('T311', root)

    def test_reject_swapped_or_changed_manifest(self):
        cmd = [sys.executable, '-B', str(ROOT / 'scripts/study_preflight.py')]
        saved = subprocess.check_output([*cmd, 'T314'])
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'snapshot.json'
            for study, data, expected in [('T314', saved, 0), ('T311', saved, 2),
                                          ('T314', saved.replace(b'X.md', b'Z.md'), 2)]:
                path.write_bytes(data)
                result = subprocess.run([*cmd, study, '--check', path], capture_output=True)
                self.assertEqual(result.returncode, expected, result.stderr)
