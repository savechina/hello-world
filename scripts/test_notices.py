import io
import unittest

from check_notices import FIELDS, check_sources, identifiers, index, scan


def sample(**kwargs):
    row = dict.fromkeys(FIELDS, '-')
    row.update(doi='10.1234/x', pmid='25', claims='C01', aliases='10.1234//x')
    return {**row, **kwargs}


class PublicationChecks(unittest.TestCase):
    def test_links(self):
        self.assertEqual(identifiers(
            '[10.1234/A](https://doi.org/10.1234/a) '
            '[a](https://example.org/10.2345%2Fb/full) '
            'https://pmc.ncbi.nlm.nih.gov/articles/PMC23/ '
            'https://pubmed.ncbi.nlm.nih.gov/13/ 10.1642/abc(2002)119[04:ar]2.0.co;2.'
        ), {'10.1234/a', '10.2345/b', 'PMC23', '13', '10.1642/abc(2002)119[04:ar]2.0.co;2'})

    def test_relationships(self):
        ids, claims = index([sample(updated_by='10.1234/x')])
        self.assertEqual(claims['C01'], ids['25'])
        with self.assertRaisesRegex(ValueError, 'missing publications'):
            index([sample(manual='10.1234/unknown')])
        with self.assertRaisesRegex(ValueError, 'duplicate'):
            index([sample(), sample(doi='10.1234/y')])
        with self.assertRaisesRegex(ValueError, 'invalid pmid'):
            index([sample(pmid='0')])

    def test_swapped_sources(self):
        ids, claims = index([sample(), sample(doi='10.1234/y', aliases='-', pmid='28', claims='C02')])
        with self.assertRaisesRegex(ValueError, 'binding'):
            check_sources(ids, claims, [
                dict(id='C01', url='https://pubmed.ncbi.nlm.nih.gov/28/', source='Example'),
                dict(id='C02', url='https://doi.org/10.1234/X', source='Other')])

    def test_watch_is_a_screen(self):
        ids, _ = index([sample()])
        header = 'Record ID,OriginalPaperDOI,OriginalPaperPubMedID,RetractionNature\n'
        n, hits = scan(io.StringIO(header + (
            '1,,0,Retraction\n2, 10.1234//X ,25,Correction\n'
            '3,10.1234/unrelated,25,Expression of concern\n4,,,-\n'
        )), ids)
        self.assertEqual(n, 4)
        self.assertEqual(hits, [('10.1234/x', '2', 'Correction'),
                                ('10.1234/x', '3', 'Expression of concern')])
        for text in ('bad header\n', header, header + '1,10.1234/x\n'):
            with self.assertRaises(ValueError):
                scan(io.StringIO(text), ids)
