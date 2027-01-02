"""Candidate-only rendering checks. No generated pages required."""
from html import escape
import json
from pathlib import Path
import re
import unittest

from check_candidate import check_preview
from fix_book_urls import page_details
from mdbook_frontmatter import chinese_quotes


class PreviewTests(unittest.TestCase):
    path = Path('en/craft/08-example.html')

    def render(self, prompt='One projector & two requests.'):
        url = 'https://savechina.github.io/hello-world/' + str(self.path)
        title = 'Who decides? - Hello World - 通识知识手册'
        page = f'''<head><title>{title}</title><meta name="viewport" content="width=device-width">
<link rel="canonical" href="{url}"><meta property="og:url" content="{url}">
<meta property="og:title" content="{title}"><meta name="twitter:title" content="{title}">
<meta property="og:description" content="book"><meta name="description" content="book">
<meta name="twitter:description" content="book"></head>
<body><main><h2>Who this is for</h2><p>{escape(prompt)}</p>
<details><summary>Look later</summary><p>Answer A</p></details>
<h2 id="what-you-will-learn">What you will learn</h2>
<p>Check two slips.</p><details><summary>Try</summary><li>Answer B</li></details>
</main></body>'''
        return page_details(page, self.path)

    def test_visible_scene_and_task_survive_an_earlier_folded_answer(self):
        html = self.render()
        self.assertEqual(html, page_details(html, self.path))
        self.assertEqual(check_preview(str(self.path), html), 'One projector & two requests.')
        head = html.split('</head>')[0]
        self.assertNotIn('Answer', head)
        self.assertNotIn('通识知识手册', head)
        self.assertIn('"teaches": "Check two slips."', head)

    def test_analytics_tag_survives_page_details(self):
        html = self.render().replace(
            '</head>',
            '<script async src="https://www.googletagmanager.com/gtag/js?id=G-JBDQHSMGWL"></script></head>',
        )
        updated = page_details(html, self.path)
        self.assertIn('src="https://www.googletagmanager.com/gtag/js?id=G-JBDQHSMGWL"', updated.split('</head>')[0])

    def test_quotes_and_tags_stay_text_in_both_formats(self):
        prompt = 'Compare "A & B" with </script> and <title>.'
        html = self.render(prompt)
        self.assertEqual(check_preview(str(self.path), html), prompt)
        self.assertEqual(html.count('</script>'), 1)
        data = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', html)[1])
        self.assertEqual(data['description'], prompt)

    def test_preview_rejects_wrong_topic_and_destination(self):
        html = self.render()
        for before, after in [('"Craft"', '"Math"'), ('example.html', 'wrong.html'),
                              ('Check two slips.', 'Answer B'), ('"en"', '"zh-CN"')]:
            with self.subTest(after=after), self.assertRaises(ValueError):
                check_preview(str(self.path), html.replace(before, after, 1))

    def test_chinese_pairs_before_smart_punctuation(self):
        text = '说"今天"和"明天"。问"$x<0$ 是多少"？\n'
        self.assertEqual(chinese_quotes(text), '说“今天”和“明天”。问“$x<0$ 是多少”？\n')
        self.assertEqual(chinese_quotes(chinese_quotes(text)), chinese_quotes(text))

    def test_quotes_never_rewrite_mermaid_code_or_attributes(self):
        text = ('~~~mermaid\nA["开始"]\n~~~\n    "例子"\n\x60"正文"\x60\n'
                '<a title="例子">例</a>\n[见图](figure.svg "例")\n'
                '三"四\n$"符号"$\n"en"\n')
        self.assertEqual(chinese_quotes(text), text)
