"""Offline candidate checks. Passing does not certify truth or learner outcomes."""
from datetime import date
from fractions import Fraction
from pathlib import Path
import argparse
import hashlib
import json
import re

import yaml

from assertions import cue_positions
from validate_book import frontmatter_parts

ROOT = Path(__file__).resolve().parents[1]
GUIDES = ('about-hello', 'faq', 'glossary', 'independent_capability', 'introduction',
          'learning_path', 'mental_models', 'values', 'world_logic')
FIELDS = {
    'zh': ('你会学到什么', '开篇', '这一章你练的思考动作', '停下来想一想', '你刚才发现了什么'),
    'en': ('What You Will Learn', 'Opening', 'Thinking moves you practiced in this chapter',
           'Stop and Think', 'What did you just discover?'),
}
CARD = {'zh': ['核对书号', '写入日期', '把登记表夹回桌面'],
        'en': ['Check the book code', 'enter the date', 'clip the sheet back to the desk']}


def section(text, heading):
    return text.partition('## '+heading+'\n')[2].split('\n## ')[0].strip()


def misconception_issues(lang, text):
    """Front matter can survive a merge even when its question has disappeared."""
    meta, body = frontmatter_parts(text)
    expected = yaml.safe_load(meta).get('misconceptions', [])
    heading = '常见误区' if lang == 'zh' else 'Common Misconceptions'
    parts = re.split(r'(?mi)^## ' + heading + r'[ \t]*$', body)
    if len(parts) != 2 or not expected:
        return ['expected the misconception section and its entries']
    paragraphs = re.split(r'\n\s*\n', parts[1].split('\n## ')[0].strip())

    def phrase(s):
        if lang == 'en':
            s = s.replace(r'\pi', 'pi').replace('^2', ' squared')
        return re.sub(r'[^\w]', '', s.casefold())

    # A separate reply may use a counterexample, a calculation or a test.
    # Locating that block cannot tell which reasoning succeeds.
    words = [phrase(p) for p in paragraphs]
    positions = []
    for belief in expected:
        key = phrase(belief)
        matches = [i for i, paragraph in enumerate(words) if key and key in paragraph]
        if len(matches) != 1:
            return ['locate the misconception once in its section: ' + belief]
        positions.append(matches[0])
    errors = []
    for i in positions:
        if (i+1 == len(words) or i+1 in positions or not words[i+1]
                or paragraphs[i+1].startswith(('#', '<details', '</details'))):
            errors.append('missing reply to misconception: ' + paragraphs[i])
    return errors


def inspect_chapter(lang, slug, text, seen):
    goal, opening, footer, stop, discovery = FIELDS[lang]
    errors = misconception_issues(lang, text)
    start = section(text, opening)
    before, question, after = start.partition('> **'+stop+'**')
    if not question or '**'+discovery+'**' not in after:
        errors.append('opening needs an attempt followed by an insight')
    if slug.startswith('craft/03-'):
        positions = [before.find(step) for step in CARD[lang]]
        if min(positions) < 0 or positions != sorted(positions):
            errors.append('show the ordered return card before recall')
    if '**'+discovery+'**' in before:
        errors.append('insight before attempt')
    recall = '**回忆**' if lang == 'zh' else '**Recall**'
    summary = section(text, '小结与下一步' if lang == 'zh' else 'Summary & Next Steps')
    fields = {'recall': summary.partition(recall)[2].strip(),
              'goal': section(text, goal),
              'move': text.partition('**'+footer+'**')[2].split('\n')[0].strip(' ：:')}
    for name, value in fields.items():
        key = (lang, name, re.sub(r'[^\w]', '', value.casefold()))
        if not key[-1]:
            errors.append('empty '+name)
        elif key in seen:
            errors.append('same '+name+' as '+seen[key])
        seen[key] = slug
    if any(s in text for s in ('读完你能用具体情形检验', '回忆开篇最初的猜测',
                                'You will be able to test the following claim',
                                'Recall your opening prediction.')):
        errors.append('generic learning or recall template')
    return errors


def frontier_issues(text, record, today):
    data = yaml.safe_load(frontmatter_parts(text)[0])
    errors = []
    stamp = date.fromisoformat(str(data['as_of']))
    if stamp > today or (today-stamp).days > record['days']:
        errors.append('review source date '+str(stamp))
    if not data.get('sources') or not all(str(s).strip() for s in data['sources']):
        errors.append('missing evidence')
    if re.search(r'八章|eight chapters', text):
        errors.append('check path count')
    if hashlib.sha256(text.encode()).hexdigest() != record['sha256']:
        errors.append('reassess frontier claims and sources')
    return errors


def claim_issues(records, required=frozenset({'M13','P02','N06','S08','L05','C03'})):
    domains = dict(M='math', N='nature', P='philosophy', C='craft', L='life', S='society')
    ids = [row['id'] for row in records]
    errors = []
    if len(ids) != len(set(ids)) or not required <= set(ids):
        errors.append('missing or duplicate sentinel claim')
    for row in records:
        key = row['id'].split('.')[0]
        if not all(row.get(k, '').strip() for k in ('check', 'boundary', 'source')):
            errors.append(key+' incomplete evidence record')
        limits = row.get('limits')
        if 'limits' in row and (not isinstance(limits, list) or len(limits) != len(FIELDS)
                                or not all(isinstance(x, str) and x.strip() for x in limits)):
            errors.append(row['id']+' invalid inference limits')
            continue
        if key not in GUIDES and not re.fullmatch(r'[MNPCSL](?:fr|[0-9]{2})', key):
            errors.append(row['id']+' unknown evidence page')
            continue
        anchors = row.get('anchors')
        if (not isinstance(anchors, list) or len(anchors) != len(FIELDS)
                or not all(isinstance(x, str) and x.strip() for x in anchors)):
            errors.append(row['id']+' invalid bilingual anchors')
            continue
        for i, (lang, phrase) in enumerate(zip(FIELDS, anchors, strict=True)):
            if key in GUIDES:
                path = ROOT/'src'/lang/(key+'.md')
                body = path.read_text()
                url = row.get('url', '')
                link = ']('+url+')'
                # A list is one Markdown block. Another numbered answer is a
                # different claim and cannot supply this one's citation or limit.
                passages = body.splitlines()
                if not url or row['source'] != url or not any(
                        link in line and cue_positions(line, phrase)
                        and (not limits or cue_positions(line, limits[i]))
                        for line in passages):
                    errors.append(row['id']+' detached guide source '+lang)
            else:
                base = ROOT/'src'/lang/domains[key[0]]
                if key[1:] == 'fr':
                    path = base/'frontier.md'
                else:
                    files = list(base.glob(key[1:]+'-*.md'))
                    if len(files) != 1:
                        errors.append(row['id']+' unknown chapter '+lang)
                        continue
                    path, = files
                meta, body = frontmatter_parts(path.read_text())
                if row['source'] not in str(yaml.safe_load(meta)['sources']):
                    errors.append(f"{path} reassess {row['id']} source in frontmatter")
                passages = re.split(r'\n\s*\n', body)
            if limits and not any(cue_positions(para, phrase) and cue_positions(para, limits[i])
                                  and limits[i] != phrase
                                  for para in passages):
                errors.append(row['id']+' detached inference limit '+lang)
            if not phrase.strip() or phrase not in body:
                errors.append(f"{path} reassess {row['id']} claim wording")
    return errors


def project_briefs(text):
    """End the final H4 at its parent boundary, before limits and other exercises."""
    return [re.split(r'\n#{1,3} ', section, maxsplit=1)[0]
            for section in text.split('\n#### ')[1:]]


def project_issues(lang, domain, text, brief):
    """The five fields belong to the chapter. The scenario also links to the full brief."""
    zh = lang == 'zh'
    summary = r'小结与下一步' if zh else r'Summary (?:&|and) next steps'
    review = '综合复习' if zh else 'Comprehensive review'
    project = '路径实践项目' if zh else 'Path Practice Project'
    headings = list(re.finditer(r'^## (.+)$', text, re.M))
    names = [h[1] for h in headings]
    def where(pattern):
        matches = [i for i, name in enumerate(names) if re.match(pattern, name, re.I)]
        return matches[0] if len(matches) == 1 else -1
    i, j, k = map(where, (summary, project+'$', review))
    if not 0 <= i < j < k:
        return ['put the path project after the summary and before comprehensive review']
    body = text[headings[j].end():headings[j+1].start()].strip()
    # A project may add a cross-path option below its five-field table.
    body = re.split(r'\n### ', body, maxsplit=1)[0].strip()
    rows = body.splitlines()
    labels = (['在哪儿用','项目目标','交付物','成功标准','反馈来源'] if zh else
              ['Where it fits','Goal','Deliverable','Success criteria','Feedback source'])
    if (len(rows) != 7 or not re.fullmatch(r'\| *-{3,} *\| *-{3,} *\|', rows[1])
            or any(not re.fullmatch(r'\| *'+label+r' *\| *[^|\s][^|]*\|', row)
                   for label, row in zip(labels, rows[2:]))):
        return ['provide the five named project fields with nonempty values']
    heading = brief.splitlines()[0]
    anchor = heading.lower().replace('：','').replace(':','').replace(' ','-')
    link = '../independent_capability.md#'+anchor
    scenario = re.search('向内生长|向外创造|安顿日常' if zh else 'Self-inward|Work-outward|Life-settle', rows[2])
    if (not scenario or ']('+link+')' not in rows[2] or ']('+domain+'/' not in brief
            or not re.search(r'(?m)^\*\*'+labels[0]+r'\*\*\s+'+scenario[0], brief)):
        return ['align the scenario and full brief with the same path']
    return []


def check_calculations():
    # Independent calculations on the stated inputs, not a proof of the prose.
    for n, expected in [(4,'38'), (10,'34.4'), (100,'32.24'), (1000,'32.024')]:
        width = Fraction(4, n)
        if sum((2+3*i*width)*width for i in range(1,n+1)) != Fraction(expected):
            raise ValueError('M13 right endpoint estimate')
    for debt, loss in [(0, Fraction(1,10)), (80, Fraction(1,2))]:
        if 1-Fraction(90-debt, 100-debt) != loss:
            raise ValueError('S08 change in equity')


def audit(today):
    check_calculations()
    seen = {}
    errors = claim_issues(json.loads((ROOT/"review/claims.json").read_text()))
    records = json.loads((ROOT/'review/frontiers.json').read_text())
    paths = set()
    for lang in FIELDS:
        base = ROOT/'src'/lang
        briefs = project_briefs((base/'independent_capability.md').read_text())
        domains = ('math','philosophy','nature','society','life','craft')
        if len(briefs) != len(domains):
            errors.append(lang+' needs six project briefs')
        for domain, brief in zip(domains, briefs):
            finals = list((base/domain).glob('14-*.md' if domain == 'math' else '09-*.md'))
            if len(finals) != 1:
                errors.append(f'{lang}/{domain} missing or repeated final review')
                continue
            errors.extend(f'{lang}/{domain} {e}' for e in project_issues(
                lang, domain, finals[0].read_text(), brief))
        for p in sorted((ROOT/'src'/lang).glob('*/0[1-9]-*.md')):
            if p.parent.name == 'math':
                continue
            slug = str(p.relative_to(ROOT/'src'/lang))
            errors.extend(f'{lang}/{slug} {e}' for e in inspect_chapter(lang, slug, p.read_text(), seen))
        for p in (ROOT/'src'/lang).glob('*/frontier.md'):
            key = str(p.relative_to(ROOT/'src'))
            paths.add(key)
            record = records.get(key, {})
            if record.get('days') != (90 if p.parent.name == 'craft' else 180):
                errors.append(key+' invalid review interval')
                continue
            errors.extend(key+' '+e for e in frontier_issues(p.read_text(), record, today))
    if len(paths) != 12 or paths != set(records):
        errors.append('frontier inventory')
    if len(seen) != 270:
        errors.append('expected distinct goals, recall tasks and moves for 45 pairs')
    return errors


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--as-of', type=date.fromisoformat, default=date.today())
    args = parser.parse_args()
    issues = audit(args.as_of)
    if issues:
        raise SystemExit('\n'.join(issues))
    print('6 sentinel claims, 45 bilingual non-math goals, recall tasks and moves, 12 dated frontiers checked', args.as_of)
