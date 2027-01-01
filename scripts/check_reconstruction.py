"""Structural checks and small countermodels for the local candidate only."""
from fractions import Fraction
from itertools import product
from pathlib import Path
import re
import hashlib
import json
import sys
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]


def require(ok, message):
    if not ok:
        raise ValueError(message)


CONFIDENCE_PATTERN = {
    'zh': re.compile(
        r'圈出最拿不准(?:的一步)?|标出(?:最有把握(?:的一步|的判断)?|把握程度)|写下?(?:理由和)?把握程度'
        r'|标[“”"]?有把握[“”"]?或[“”"]?还拿不准'),
    'en': re.compile(
        r'mark (?:the (?:step you feel least sure(?: about)?|least certain step|judgment you (?:are|feel) most confident about)|how sure you are|your confidence)'
        r'|rate your confidence|state your confidence|give a reason and your confidence'
        r'|mark (?:each|every) answer [“”"]?confident[“”"]? or [“”"]?unsure', re.I),
}
FORCED_CONFIDENCE_PATTERN = {
    'zh': re.compile(
        r'(?:逐个|每(?:题|个|道|项)|各|全)都?标[“”"]?有把握[“”"]?(?![^。；;\n]*或[“”"]?还拿不准)'
        r'|标(?:出)?[“”"]?有把握[“”"]?(?![^。；;\n]*或[“”"]?还拿不准)'),
    'en': re.compile(
        r'mark\s+(?:each|every|all)\s+(?:answer|answers|question|questions|judgment|judgments|decision|decisions)[^.!?]*\bconfident\b'
        r'(?![^.!?]*\bor\s+[“”"]?unsure)'
        r'|mark\s+[“”"]?confident[“”"]?(?![^.!?]*\bor\s+[“”"]?unsure)', re.I),
}
ACTION_AFTER_CUE = {
    'zh': re.compile(r'^[，,；;、\s]*(?:并|再|又|然后)?\s*(?:写出|写下|标出|画出|先定下|把|写明|标清|列出|各画|找|比较|说明|改)'),
    'en': re.compile(r'^[\s,;]*(?:and\s+|then\s+)?(?:write|draw|mark|set|list|compare|check|explain)\b', re.I),
}
CLOSING_PUNCTUATION = {'zh': '。！？；', 'en': '.!?;'}
CLAUSE_START = {
    'zh': re.compile(
        r'^(?:先|自己|独自|独立|请|别|不要|核对前|作答前|再|然后|并|又|也|写下?|写出|画|列出|标出|标清|定下|合上|遮住|'
        r'读|想|写|给|拿|把|用|找|比较|说明|改|设计|估算|推测|计算|作答|判断|追查|拟|选|检查|核对|看|听|列|定|举|解释|重述|分|照|查|设|做|让|记)'),
    'en': re.compile(
        r'^(?:Before|After|Close|Cover|Write|Design|Estimate|Calculate|Work|Answer|Judge|Try|Plan|List|Set|State|Draft|Give|'
        r'Decide|Add|Read|Ask|Choose|Pick|Draw|Label|Use|Check|Compare|Explain|Restate|Make|Put|Find|Identify|Name|Record|Review|Test|'
        r'Show|Tell|Say|Outline|Sketch|Leave|Take|Select|Consider|First|Start)\b', re.I),
}
CONNECTOR_ONLY = {
    'zh': re.compile(r'^(?:再|并|又|然后|最后|先)?$'),
    'en': re.compile(r'^(?:and|then|also|finally|first)?$', re.I),
}


def _valid_instruction_prefix(text, lang):
    segments = [re.sub(r'\s+', ' ', s).strip() for s in re.split(r'[，,；;]', text) if s.strip()]
    for segment in segments:
        if CONNECTOR_ONLY[lang].fullmatch(segment):
            continue
        if lang == 'zh':
            core = re.sub(r'^(?:再|并|又|然后|最后|先)\s*', '', segment).strip()
        else:
            core = re.sub(r'^(?:and|then|also|finally|first)\b\s*', '', segment, flags=re.I).strip()
        if not core or CONNECTOR_ONLY[lang].fullmatch(core):
            continue
        # The first clause must begin with an instruction, not a premise or
        # declarative setup. Later comma-separated parts can continue its object.
        return bool(CLAUSE_START[lang].match(core))
    return True


def check_confidence(prompt, lang):
    require(CONFIDENCE_PATTERN[lang].search(prompt), 'request a confidence judgment before the first key')
    require(not FORCED_CONFIDENCE_PATTERN[lang].search(prompt),
            'allow uncertainty instead of requiring confidence on every answer')


def rendered_retry(html, lang):
    """Read a single closed disclosure. Its explanation may need several paragraphs."""
    label, key = (('再试一次', '核对第二次推理') if lang == 'zh' else
                  ('Try again', 'Check the second attempt'))
    start = f'<p><strong>{label}</strong>'
    require(html.count(start) == 1, 'missing or repeated rendered second attempt')
    # A source can pose its own question. Its answer cannot stand in for R2.
    body = html.partition('<section class="chapter-sources">')[0]
    require(start in body, 'second attempt belongs before the bibliography')
    rest = body.split(start)[1].partition('</main>')[0]
    require(rest.count('<details') == rest.count('</details>') == 1,
            'expected one separate second solution')
    prompt, end, rest = rest.partition('</p>')
    require(end and re.sub(r'<[^>]*>', '', prompt).strip(), 'empty second question')
    match = re.match(r'\s*<details><summary>' + key +
                     r'</summary>\s*((?:<p>(?:(?!</?p\b).)+?</p>\s*)+)</details>', rest, re.S)
    if not match:
        raise ValueError('expected one closed second solution')
    for paragraph in re.findall(r'<p>(.*?)</p>', match[1], re.S):
        require(re.sub(r'<[^>]*>', '', paragraph).strip(), 'empty second solution paragraph')
    return '<p>'+prompt.strip()+'</p>', match[1].strip()



def first_attempt(text, lang, slug, html=False):
    """Locate the applied question, excluding earlier stage reviews."""
    zh = lang == 'zh'
    first, second = ('换个条件', '再试一次') if zh else ('Try a new case', 'Try again')
    def marker(label):
        return f'<strong>{label}</strong>' if html else f'**{label}**'
    start = marker(first)
    if slug.startswith('math/12-'):
        heading = '自己重新发明' if zh else 'Reinvent It Yourself'
        start = f'>{heading}</a></h2>' if html else '## '+heading+'\n'
    end = ("<p>" if html else "") + marker(second)
    require(text.count(start) == text.count(end) == 1, 'missing or repeated first attempt')
    section = text.split(start)[1]
    require(end in section, 'wrong attempt order')
    block = section.split(end)[0].strip()
    key = ('参考要点' if zh else 'Reference points') if slug.startswith('math/') else (
        '核对与重试' if zh else 'Check and retry')
    match = re.fullmatch(r'(.+?)<details>\s*<summary>'+key+r'</summary>(.+?)</details>', block, re.S)
    if not match or block.count('<details') != block.count('</details>') or block.count('<details') != 1:
        raise ValueError('expected one folded first solution')
    q,a = (s.strip() for s in match.groups())
    for part in (q,a):
        require(re.sub('<[^>]*>', '', part).strip(), 'empty first prompt or solution')
    require(a not in q, 'exposed first solution')
    return q,a



SENTENCE_END = {'zh': r'[。！？]', 'en': r'[.!?]'}
ADDED_PREMISE = {
    'zh': re.compile(r'(?:^|[，,])\s*(?:假设|假定|假如|如果|要是|其实|已经|原来|明明)'),
    'en': re.compile(
        r'(?:^|,)\s*(?:assuming|assume|suppose|supposing|given that|if|actually|already|in fact)\b',
        re.I),
}


def permitted_instruction(text, lang):
    stripped = text.rstrip()
    match = re.search(r'([^。！？.!?\n]+' + SENTENCE_END[lang] + r')$', stripped)
    if not match:
        if CONFIDENCE_PATTERN[lang].search(stripped):
            raise ValueError('unrecognized trailing instruction after the confidence cue')
        return None
    sentence = match.group(1).strip()
    cue = CONFIDENCE_PATTERN[lang].search(sentence)
    if not cue:
        if CONFIDENCE_PATTERN[lang].search(stripped):
            raise ValueError('unrecognized trailing instruction after the confidence cue')
        return None
    before = sentence[:cue.start()].strip()
    if before and not _valid_instruction_prefix(before, lang):
        raise ValueError('unrecognized premise or clause before the confidence cue')
    after = sentence[cue.end():].strip()
    if after:
        after_body = after.rstrip(CLOSING_PUNCTUATION[lang] + '”"').lstrip('，,；; ').strip()
        if after_body:
            if (not ACTION_AFTER_CUE[lang].search(after) or
                    not _valid_instruction_prefix(after_body, lang)):
                raise ValueError('unrecognized trailing instruction after the confidence cue')
    require(not ADDED_PREMISE[lang].search(sentence),
            'trailing instruction adds a premise or condition')
    return sentence


def application_criterion(text, lang, slug):
    """Non-math assessment nodes mirror the case and its worked answer."""
    question, answer = first_attempt(text, lang, slug)
    instruction = permitted_instruction(question, lang)
    if instruction:
        prompt = question[:-len(instruction)].strip()
    else:
        prompt = question.strip()
    require(prompt, 'missing application case')
    return ' '.join((prompt+' '+answer).split())


def retry(text, lang):
    label, key = (("再试一次", "核对第二次推理") if lang == "zh"
                  else ("Try again", "Check the second attempt"))
    marker = f"**{label}**"
    require(text.count(marker) == 1, "missing or repeated second attempt")
    earlier, rest = text.split(marker)
    require(earlier.rfind("</details>") > earlier.rfind("<details") >= 0,
            "second attempt must follow a closed first solution")
    result = re.match(r"[^\S\n]*(.+?)\n\n<details><summary>" + key +
                      r"</summary>\n\n([^<]+?)\n\n</details>", rest)
    if not result:
        raise ValueError("expected a prompt followed by a separate closed solution")
    question, answer = (s.strip() for s in result.groups())
    require(question and answer and answer not in earlier + question and question not in earlier,
            "empty, repeated or exposed retry")
    return question, answer


def exercise_order(rows):
    """Keep numbers identical in both languages, on paper and in the answer key."""
    return sorted(rows, key=lambda row: hashlib.sha256(row[0].encode()).digest())


def exercise_files(lang, rows):
    """Separate prompts from the key. Use the same stable order in both languages."""
    if lang == "zh":
        prompts = ["# 换个问题再试一次", "先写下判断和依据。信息不足时，写两种都说得通的情况。隔天重做时保留初稿，再注明哪条证据改变了你的判断。"]
        key = ["# 核对第二次推理", "逐题找出第一处推理差异。开放题可以有其他解法。题目来自本地候选稿，不用于未见题研究。"]
    else:
        prompts = ["# A second attempt", "Write your judgment and reasons. If evidence is missing, describe two situations that fit. Keep your first attempt and record which evidence changed your mind when you return another day."]
        key = ["# Check your reasoning", "Find the first point where your reasoning differs. Open questions allow other answers. These exercises appear in the local candidate and cannot serve as unseen research tasks."]
    for number, (slug, q, a) in enumerate(exercise_order(rows), 1):
        prompts.append(f"{number}. {q}")
        key.extend([f"## [{number}](../src/{lang}/{slug})", a])
    return {ROOT/"review"/f"{name}-{lang}.md": "\n\n".join(lines)+"\n"
            for name, lines in (("retry", prompts), ("answers", key))}


def check_chapters(write=False):
    for lang in ("zh", "en"):
        criteria = {}
        for graph in (ROOT/'src'/lang).glob('*/graph.json'):
            if graph.parent.name == 'math':
                continue
            for node in json.loads(graph.read_text())['nodes']:
                if node['type'] == 'assessment_point':
                    name = graph.parent.name+'/'+node['chapter']
                    require(name not in criteria, 'duplicate application criterion '+name)
                    require(node['criteria'].strip() and node['criteria'] != node.get('worked_case'),
                            'write a separate mastery criterion '+name)
                    criteria[name] = node.get('worked_case')
        require(len(criteria) == 45, 'expected 45 non-math criteria')
        questions, answers = set(), set()
        rows = []
        for src in sorted((ROOT/"src"/lang).glob("*/[0-9][0-9]-*.md")):
            try:
                slug = src.relative_to(ROOT/"src"/lang).as_posix()
                if not slug.startswith('math/'):
                    require(criteria.get(slug) == application_criterion(src.read_text(), lang, slug),
                            'reconcile application with worked_case in graph')
                else:
                    first_attempt(src.read_text(), lang, slug)
                q, a = retry(src.read_text(), lang)
                require(q not in questions and a not in answers, "duplicate exercise")
                questions.add(q)
                answers.add(a)
                rows.append((src.relative_to(ROOT/"src"/lang).as_posix(), q, a))
                rendered = (ROOT/"book"/src.relative_to(ROOT/"src").with_suffix(".html")).read_text()
                check_confidence(first_attempt(rendered, lang, slug, html=True)[0], lang)
                rendered_retry(rendered, lang)
            except ValueError as error:
                raise ValueError(f"{src}: {error}") from error
        require(len(questions) == 59, f"{lang}: expected 59 second attempts")


        for dest, contents in exercise_files(lang, rows).items():
            if write:
                dest.write_text(contents)
            else:
                require(dest.read_text() == contents, f"stale exercise file: {dest}")


def check_cases():
    # These are translations of stated premises, not human outcome predictions.
    # P06: the vote has no priority in either published policy.
    for vote, contest_first in product("AB", (False, True)):
        eligible = {"A": {"reserved"}, "B": {"competing"}}
        order = ["reserved", "competing"]
        if contest_first:
            order.reverse()
        order.append("vote")
        eligible[vote].add("vote")
        winner = min(eligible, key=lambda k: min(order.index(x) for x in eligible[k]))
        require(winner == ("B" if contest_first else "A"), "room priority")
    # P08: test capability, not actual receipt.
    plans = {"paper": {"read"}, "screen": {"read", "simultaneous"}}
    available = {"paper"}
    for simultaneous, expected in ((False, {"paper"}), (True, set())):
        needs = {"read", "simultaneous"} if simultaneous else {"read"}
        require({p for p in available if plans[p] >= needs} == expected, "display")
    # L06: enumerate every assignment consistent with the two observations.
    records = [(a, b) for tired, a, b in product((False, True), repeat=3) if tired and b]
    require({a != b for a, b in records} == {True, False}, "preference unidentified")
    # L08: granting access cannot fill the unassigned role.
    tasks = {"open", "count", "collect"}
    accepted = {"open", "count"}
    for permit in (False, True):
        ready = accepted if permit else accepted - {"open"}
        require(tasks-accepted == {"collect"} and ("open" in ready) == permit, "handoff")
    # C06: use inclusive cutoffs before comparing means.
    for times, cases in [({"A":[1,2,2,3,7],"B":[4]*5}, [(6,"B"), (7,"A")]),
                         ({"A":[1,2,9],"B":[5]*3}, [(8,"B"), (9,"A")])]:
        for limit, winner in cases:
            passed = {k:mean(v) for k,v in times.items() if all(t <= limit for t in v)}
            require({k for k in passed if passed[k] == min(passed.values())} == {winner}, "sign")
    # M12: exact rational increments from either side, excluding zero.
    def volume(t):
        return 10 + 3*t*t
    for h in (Fraction(sign, 10**n) for sign in [-1,1] for n in range(1,5)):
        for t in (2, 3):
            require((volume(t+h)-volume(t))/h == 6*t+3*h, f"derivative at {t}")
    require(volume(Fraction(21,10)) == Fraction(2323,100), "volume")
    # M13: two unit-width trapezoids above a constant baseline.
    require((2+6)/2 + (6+2)/2 - 2*2 == 4, "extra volume")
    # A different continuous, piecewise-linear rate at half-minute ticks.
    rates = (2, 6, 6, 6, 2)
    require(rates[::2] == (2, 6, 2) and max(rates) == 6, "valve readings")
    added = sum(Fraction(a + b, 4) for a, b in zip(rates, rates[1:]))
    require(added == 10 and added - 2*2 == 6, "designed flow")
    # S07: enumerate the four tickets, including both copies of A.
    for initial, expected in [("A", Fraction(3,2)), ("B", Fraction(7,4))]:
        require(mean(1 if initial == t else 2 for t in "AABC") == expected, "ticket tree")
    # N06: a bridge between two triangles. Only previous-round recipients send.
    edges = ["AB", "BC", "CA", "DE", "EF", "FD", "AD"]
    for start, expected in (("A", 2), ("B", 3)):
        reached = {start}
        step = 0
        for step in range(1, 7):
            reached |= {node for edge in edges if reached.intersection(edge) for node in edge}
            if len(reached) == 6:
                break
        require(step == expected and len(reached) == 6, "two groups")
    require(120 - 2*15 - 5*15 == 15, "handoff minutes")
    require((80-12-65,80-12) == (3,68), "payment date")


if __name__ == "__main__":
    check_cases()
    check_chapters(write=sys.argv[1:] == ["--write"])
    print("59 bilingual first and second attempts, 45 graph pairs and selected conditional cases checked")
