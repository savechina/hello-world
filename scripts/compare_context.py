"""Locate rewritten sections for editorial review. No semantic pass/fail."""
import re
from collections import Counter

from check_evidence import ROOT, inventory

PARTS = [('开篇', 'Opening'), ('历史脉络', 'Historical Context'),
         ('核心概念', 'Core Concepts'), ('实例', 'Examples'), ('实践应用', 'Practical Takeaways')]


def split_sections(text):
    chunks = re.split(r'^## (.+)$', text, flags=re.M)
    return dict(zip(chunks[1::2], chunks[2::2], strict=True))


def label(path):
    if path.endswith('/learning_path.md'):
        return '换题自测'
    _, domain, filename = path.split("/")
    return domain + "/" + filename[:2]


def report():
    yield '# 原稿正文复核入口'
    yield ''
    yield '每行对应一个旧章。按旧章顺序列出在已登记落点中找不到整节相同文字的部分。只去掉空白，改一个字、改链接或拆到两处也会列出。空栏以“同文”标记。这里只指向需要回读的文本，不能用作知识损失率或正确性结论。'
    yield ''
    yield '点旧章回看原段，再到右侧逐项查背景、前提、操作、反例和结果。跨章搬移还要查[小节去向](sections.md)。[创造篇实查](craft-context.md)记录具体差异。'
    rows = [r for r in inventory() if r['kind'] == 'preservation'
            and re.search(r'/[0-9]{2}-', r['page'])]
    for index, lang in enumerate(('zh', 'en')):
        counts = Counter()
        yield ''
        yield '## '+lang
        yield ''
        yield '| 原稿 | 整节有改动，待比读 | 登记落点 |'
        yield '|---|---|---|'
        for row in sorted((r for r in rows if r['lang'] == lang), key=lambda r:r['page']):
            name = row['page']
            sections = split_sections((ROOT/'old/m1/src'/name).read_text())
            texts = [re.sub(r'\s+', '', (ROOT/'src'/path).read_text()) for path in row['targets']]
            changed = []
            for pair in PARTS:
                key, = [k for k in sections if k.casefold().startswith(pair[index].casefold())]
                part = re.sub(r'\s+', '', sections[key])
                if not part:
                    raise ValueError(f'Empty section {name} {key}')
                if not any(part in body for body in texts):
                    changed.append(pair[0])
                    counts[pair[0]] += 1
            practice = next((url.split('#')[1] for url in row['routes'].values()
                             if '/learning_path.html#practice-' in url), None)
            def link(path):
                anchor = '#'+practice if practice and path.endswith('/learning_path.md') else ''
                return f'[{label(path)}](../src/{path}{anchor})'
            links = ' · '.join(map(link, row['targets']))
            yield f'| [{label(name)}](../old/m1/src/{name}) | {"、".join(changed) or "同文"} | {links} |'
        yield ''
        yield '各栏有文字变动的章数为' + '、'.join(f'{k} {counts[k]}' for k, _ in PARTS) + '。'


if __name__ == '__main__':
    print('\n'.join(report()))
