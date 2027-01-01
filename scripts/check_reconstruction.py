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


def check_confidence(prompt, lang):
    pattern = (r'圈出最拿不准|标出(?:最有把握|把握程度)|标[“"]有把握'
               if lang == 'zh' else
               r'mark (?:the (?:step you feel least sure|least certain step)|how sure you are|each answer .confident)|rate your confidence')
    require(re.search(pattern, prompt, re.I), 'request a confidence judgment before the first key')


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
    require(match, 'expected one closed second solution')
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
    require(match and block.count('<details') == block.count('</details>') == 1,
            'expected one folded first solution')
    q,a = (s.strip() for s in match.groups())
    for part in (q,a):
        require(re.sub('<[^>]*>', '', part).strip(), 'empty first prompt or solution')
    require(a not in q, 'exposed first solution')
    return q,a



FINAL_INSTRUCTION = {
    'zh': re.compile(r'\s*先独立作答，圈出最拿不准的一步'
                     r'(?:，并?(?:写出|写下|标出|画出|先定下|把)[^。！？\n]*)?。$'),
    'en': re.compile(r'\s*Answer unaided, mark the least certain step'
                     r'(?:, and (?:write|draw|mark|set) [^.!?\n]*)?\.$'),
}
CONFIDENCE_CUE = {'zh': '先独立作答', 'en': 'Answer unaided'}


def application_criterion(text, lang, slug):
    """Non-math assessment nodes mirror the case and its worked answer."""
    question, answer = first_attempt(text, lang, slug)
    # Only a recognized single closing instruction sentence is removed. A
    # premise or question added after the cue stays visible (and fails the
    # graph comparison) instead of disappearing silently.
    hint = FINAL_INSTRUCTION[lang].search(question)
    if hint:
        prompt = question[:hint.start()].strip()
    elif CONFIDENCE_CUE[lang] in question:
        raise ValueError('unrecognized trailing instruction after the confidence cue')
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
    require(result, "expected a prompt followed by a separate closed solution")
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
