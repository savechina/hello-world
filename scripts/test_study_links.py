"""Break the reader-facing routes even when the two copies of a graph agree."""
from pathlib import Path
import json
import unittest

import yaml

from validate_book import (cross_path_labels, frontmatter_parts, validate_graph_coverage,
                           validate_path_mermaid, validate_study_links)

ROOT = Path(__file__).resolve().parents[1]


class StudyLinks(unittest.TestCase):
    def setUp(self):
        self.base = ROOT / 'src/zh/math'
        self.file = self.base / 'graph.json'
        self.graph = json.loads(self.file.read_text())
        self.by_id = {n['id']: n for n in self.graph['nodes']}
        self.chapters = {}
        self.bodies = {}
        for path in self.base.glob('[01]*.md'):
            meta, body = frontmatter_parts(path.read_text())
            self.chapters[path.name] = yaml.safe_load(meta)
            self.bodies[path.name] = body
        self.page = self.base.parent / 'learning_path.md'
        self.text = self.page.read_text()
        self.graphs = {('zh', p.parent.name): json.loads(p.read_text())
                       for p in self.base.parent.glob('*/graph.json')}

    def check_coverage(self, edges):
        errors = []
        validate_graph_coverage(self.file, self.chapters, self.by_id, edges, errors)
        return ' '.join(errors)

    def test_coverage(self):
        edges = self.graph['edges']
        self.assertEqual(self.check_coverage(edges), '')
        self.assertIn('duplicate edge', self.check_coverage(edges + [edges[0]]))
        for target in ['marginal-thinking', 'connect-rate-and-area']:
            broken = [e for e in edges if (e['source'], e['target']) != ('integral-accumulation', target)]
            with self.subTest(target=target):
                self.assertIn('lacks a local related edge for ' + target, self.check_coverage(broken))
        self.chapters['06-pythagorean-theorem.md']['concepts'].remove('acute-angle-ratios')
        self.assertIn('unclaimed or isolated node acute-angle-ratios', self.check_coverage(edges))

    def test_prerequisites_are_visible_in_both_places(self):
        name = '08-rotation-projection.md'
        link = '05-similar-triangles.md'
        for part in ['chapter', 'table', 'level', 'time', 'title', 'intact']:
            body, table = self.bodies[name], self.text
            if part == 'chapter':
                body = body.replace(link, '01-probability-intuition.md')
            if part == 'table':
                table = table.replace(link, '07-circles.md')
            if part in ['level', 'time', 'title']:
                line = next(s for s in table.splitlines() if '](' + 'math/' + name + ')' in s and s.startswith('|'))
                fields = line.split('|')
                fields[{'level': 3, 'time': 4, 'title': 2}[part]] = 'wrong'
                table = table.replace(line, '|'.join(fields))
            errors = []
            validate_study_links(self.page, self.base/name, body, table, self.chapters[name], errors)
            with self.subTest(part=part):
                self.assertEqual(bool(errors), part != 'intact', errors)

    def test_crossing_needs_both_links_and_the_correct_target_label(self):
        errors = []
        validate_path_mermaid(ROOT, 'zh', 'math', self.graph, errors, self.graphs, self.chapters, self.bodies)
        self.assertEqual(errors, [])
        target = next(n for n in self.graphs['zh', 'nature']['nodes'] if n['id'] == 'nature-case-1')
        target['label'] += 'x'
        validate_path_mermaid(ROOT, 'zh', 'math', self.graph, errors, self.graphs, self.chapters, self.bodies)
        self.assertIn('SC-022', ' '.join(errors))
        errors.clear()
        cross_path_labels(self.file, self.graph, self.graphs, '', errors)
        self.assertIn('missing linked question', ' '.join(errors))
        errors.clear()
        cross = next(e for e in self.graph['edges'] if e['type'] == 'cross_path')
        cross['source'] = 'pythagorean-distance'
        cross_path_labels(self.file, self.graph, self.graphs, '', errors)
        self.assertIn('does not link', ' '.join(errors))
