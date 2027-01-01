"""Guard selected reasoning steps independently of the edition fingerprints."""
import csv
import re

from check_review import PATHS, ROOT, require
from compare_context import report, split_sections

# One worked sequence per chapter plus distinct examples kept from the earlier review.
EXTRA = {'C04.bus', 'L09.letter', 'M12.mark', 'M13.time'}


def sequences(lines):
    reader = csv.DictReader(lines, delimiter='\t')
    require(reader.fieldnames == ['sequence', 'zh', 'en'], 'check reasoning.tsv header')
    result = {}
    previous = None
    for row in reader:
        at = f'reasoning.tsv:{reader.line_num} '
        require(None not in row and all(v and v.strip() == v for v in row.values()), at+'missing step')
        key = row['sequence']
        require(key == previous or key not in result, at+'interrupted sequence '+key)
        previous = key
        pair = result.setdefault(key, ([], []))
        for language, steps in zip(('zh', 'en'), pair):
            step = row[language]
            require(step not in steps, at+'repeated '+language+' step in '+key)
            steps.append(step)
    for key, (zh, en) in result.items():
        require(len(zh) == len(en) >= 3, key+' needs at least three paired steps')
    return result


def inventory(codes, examples):
    expected = set(codes) | EXTRA
    require(expected == set(examples), 'check reasoning sequences '+str(sorted(expected ^ set(examples))))


def prose(text):
    text = re.sub(r'<!--.*?-->', '', text, flags=re.S)
    text = re.sub(r'<summary\b[^>]*>.*?</summary>', '', text, flags=re.S | re.I)
    text = re.sub(r'</?[a-zA-Z][\w-]*(?:\s+[^<>]*)?\s*/?>', '', text)
    text = re.sub(r'\]\([^)\n]*\)', ']', text)
    return re.sub(r'(?m)^#{1,6} .*$', '', text)


def check_opening(text, heading):
    opening = prose(split_sections(text).get(heading, ''))
    before, marker, _ = opening.partition('>')
    require(marker and re.search(r'\w', before), 'missing setup before first question')


def check_chain(text, steps):
    body = re.split(r'(?im)^## (?:小结|Summary|知识检查|Knowledge check)', text)[0]
    remaining = prose(body)
    for step in steps:
        _, found, remaining = remaining.partition(step)
        require(found, 'missing or reordered reasoning step '+step)


def audit():
    expected = '\n'.join(report())+'\n'
    require(expected == (ROOT/'review/context-diff.md').read_text(),
            'review the section changes reported by compare_context.py')
    counts = [expected.count('(../old/m1/src/'+lang+'/') for lang in ('zh', 'en')]
    require(counts == [54, 54], 'incomplete original chapter inventory')
    examples = sequences((ROOT/'review/reasoning.tsv').read_text().splitlines())
    codes = {path: k for k, path in PATHS.items()}
    total = 0
    for i, (lang, heading) in enumerate((('zh','开篇'), ('en','Opening'))):
        files = sorted((ROOT/'src'/lang).glob('*/[0-9][0-9]-*.md'))
        require(len(files) == 59, 'incomplete candidate '+lang)
        chapters = {codes[p.parent.name]+p.name[:2]: p for p in files}
        require(len(chapters) == len(files), 'duplicate chapter in '+lang)
        inventory(chapters, examples)
        for path in files:
            try:
                check_opening(path.read_text(), heading)
            except ValueError as exc:
                raise ValueError(f'{path}: {exc}') from exc
        total += len(files)
        for key, chains in examples.items():
            path = chapters[key.partition('.')[0]]
            try:
                check_chain(path.read_text().split('## '+heading+'\n', 1)[1], chains[i])
            except ValueError as exc:
                raise ValueError(f'{path} {key}: {exc}') from exc
    return sum(counts), total


if __name__ == '__main__':
    old, new = audit()
    print(f'{old} original chapter comparisons, {new} opening setups, '
          f'{new//2 + len(EXTRA)} bilingual reasoning samples. Semantic audit OPEN.')
