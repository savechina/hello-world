import unittest
from scripts.check_independent import Exercise


class IndependentExercise(unittest.TestCase):
    def test_case_text_is_separate_from_confidence_and_summary(self):
        for lang, label, task, cue, answer, tank in [
            ("zh", "换个条件", "求速度。", "有把握吗？", "核对与再试", False),
            ("en", "Try a new case", "Find the rate.", "How sure are you?", "Check and retry", False),
            ("zh", "小林说", "速度是 13，你同意吗？", "写下把握程度。", "12 升/秒", True),
            ("en", "A friend says", "13. Do you agree?", "Mark your confidence.", "12 liters per second", True),
        ]:
            for body in (task, "", f"<span hidden>{task}</span>"):
                with self.subTest(lang=lang, tank=tank, body=body):
                    prompt = f"<strong>{label}</strong> {body}"
                    prompt = cue + prompt if tank else prompt + " " + cue
                    parser = Exercise()
                    parser.feed(f"<main><p>{prompt}</p><details><summary>{task}</summary>"
                                f"<p><strong>{answer}</strong> 12</p></details></main>")
                    parser.close()
                    self.assertEqual(parser.valid(lang, tank), body == task)

    def test_key_and_cue(self):
        prompt = "<p><strong>换个条件</strong>求速度。写把握程度。</p>"
        key = "<details><summary>参考</summary><p><strong>核对与再试</strong>算法</p></details>"
        for content in (prompt + key, prompt.replace("把握", "") + key,
                        prompt + key.replace("算法", ""), prompt + key.replace("<details>", "<details open>"),
                        prompt + "<details></details>" + key, prompt * 2 + key,
                        prompt + key.replace("算法", "<span hidden>算法</span>"),
                        "<div hidden>" + prompt + "</div>" + key,
                        prompt + key.replace("算法", "").replace("参考", "算法")):
            with self.subTest(content=content):
                parser = Exercise()
                parser.feed("<main>" + content + "<p>换个条件再做</p></main>")
                parser.close()
                self.assertEqual(parser.valid("zh"), content == prompt + key)
