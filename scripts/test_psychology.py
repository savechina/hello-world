"""FR-039. Test the locations and the closed comparisons, not learner outcomes."""
import re
import unittest

from check_teaching import ROOT


class PsychologySequence(unittest.TestCase):
    def test_each_row_has_an_attempt_and_a_separate_comparison(self):
        # A link to the next path or a chapter hash cannot substitute for the case.
        cases = {
            'life/02': ('闹钟', '五次', 'alarm', 'five'),
            'life/04': ('录音', '静音', 'recording', 'muted'),
            'life/06': ('陪', '路线', 'company', 'route'),
            'life/07': ('短信', '末班车', 'text', 'last bus'),
            'nature/07': ('灰', '背景', 'grey', 'surround'),
            'philosophy/03': ('笔记', '选择权', 'notes', 'choice'),
            'society/05': ('提问', '轮', 'questions', 'turn'),
            'craft/03': ('理由', '一个', 'reason', 'one of three'),
            'math/02': ('晨读', '8/20', 'read', '8/20'),
        }
        for prefix, phrases in cases.items():
            for i, lang in enumerate(('zh','en')):
                with self.subTest(lang=lang, chapter=prefix):
                    p, = (ROOT/'src'/lang).glob(prefix+'-*.md')
                    t = p.read_text()
                    question, answer = phrases[i*2:i*2+2]
                    blocks = re.finditer(r'<details><summary>[^<>]+</summary>(.*?)</details>', t, re.S)
                    matches = [m[1] for m in blocks
                               if question in t[:m.start()].rstrip().split('\n')[-1].lower()
                               and answer in m[1].lower()]
                    self.assertEqual(len(matches),1)
                    self.assertNotIn('../',matches[0])  # No external dependency in the key.
                    self.assertGreater(len(matches[0].strip()),25)

    def test_changed_denominator_can_reverse_the_comparison(self):
        # Ten outcomes missing among twenty readers. Forty controls all observed.
        outcomes = [(8 + successes)/20 for successes in range(11)]
        self.assertEqual((min(outcomes),max(outcomes)),(.4,.9))
        self.assertIn(20/40,outcomes)
        self.assertLess(min(outcomes),20/40)
        self.assertGreater(max(outcomes),20/40)
