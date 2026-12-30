import unittest
from check_preservation import PATHS, ROOT, check_opening, check_chain, audit, sequences, inventory


class Preservation(unittest.TestCase):
    def test_complete_book(self):
        self.assertEqual(audit(), (108, 118))

    def test_missing_setup(self):
        for heading in ('开篇', 'Opening'):
            with self.assertRaises(ValueError):
                check_opening('story\n## '+heading+'\n\n> ?\n\nsolution', heading)

    def test_heading_and_footer_cannot_rescue_missing_step(self):
        for body in ('### a b c', 'a b\n\n## Summary\nc', 'a c b', 'a b\n\n<!-- c -->',
                     'a b [next](c)', 'a b <span id="c">gone</span>', 'a b <summary>c</summary>'):
            with self.assertRaises(ValueError):
                check_chain(body, ('a', 'b', 'c'))

    def test_both_languages_and_complete_inventory(self):
        lines = (ROOT/'review/reasoning.tsv').read_text().splitlines()
        examples = sequences(lines)
        codes = {p+f'{n:02}' for p in PATHS for n in range(1, 15 if p=='M' else 10)}
        inventory(codes, examples)
        for key in ('C06', 'M12.mark'):
            with self.assertRaisesRegex(ValueError, key):
                inventory(codes, examples.keys()-{key})
        for bad in ([lines[0], 'M01\t甲\t'], lines[:3], lines+[lines[1]], lines+[lines[-1]]):
            with self.assertRaises(ValueError):
                sequences(bad)

    def test_deleting_one_occurrence_must_break_the_sequence(self):
        # A repeated label later in the chapter must not conceal a lost explanation.
        examples = sequences((ROOT/'review/reasoning.tsv').read_text().splitlines())
        for key, chains in examples.items():
            code = key.partition('.')[0]
            for lang, heading, steps in zip(('zh', 'en'), ('开篇', 'Opening'), chains, strict=True):
                path, = (ROOT/'src'/lang/PATHS[code[0]]).glob(code[1:]+'-*.md')
                body = path.read_text().split('## '+heading+'\n', 1)[1]
                cursor = 0
                for step in steps:
                    with self.subTest(sequence=key, lang=lang, step=step):
                        start = body.index(step, cursor)
                        cursor = start + len(step)
                        with self.assertRaisesRegex(ValueError, 'missing or reordered'):
                            check_chain(body[:start]+'…'+body[cursor:], steps)

    def test_order(self):
        check_chain('a first\n\nb then c', ('a', 'b', 'c'))


class MigrationFixtures(unittest.TestCase):
    def test_reject_old_path_labels(self):
        from check_candidate import check_labels
        for old in ('# 中文 · 实践路径', '# English · Practice Path'):
            with self.assertRaises(ValueError):
                check_labels('# 中文 · 创造路径\n# English · Craft Path\n'+old)

    def test_reject_missing_alias_and_count_drift(self):
        from check_candidate import check_inventory
        old = {f'path/{i}.md' for i in range(54)}
        new = old | {f'path/{i}.md' for i in range(54, 59)}
        with self.assertRaisesRegex(ValueError, 'retired routes'):
            check_inventory('zh', old, new, {})
        with self.assertRaisesRegex(ValueError, 'chapter counts'):
            check_inventory('zh', old, old, {})

    def test_prerequisite_cycle(self):
        from check_candidate import check_dependencies
        with self.assertRaisesRegex(ValueError, 'cycle'):
            check_dependencies({'a.md':['b.md'], 'b.md':['a.md']})
