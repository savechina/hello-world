"""Check the candidate editorial record. Never infer learning from these checks."""
from collections import Counter
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import re
import sys
import yaml

from validate_book import frontmatter_parts

ROOT = Path(__file__).resolve().parents[1]
PATHS = dict(M="math", P="philosophy", S="society", L="life", C="craft", N="nature")


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def check_review_links(page, text):
    # Preview links resolve against the source. Worklist links must resolve to
    # actual files produced earlier in this run (no preview server required).
    for url in re.findall(r"\]\(([^)#]+(?:#[^)]*)?)\)", text):
        target, _, anchor = url.partition("#")
        if target.startswith("https://"):
            continue
        preview = re.fullmatch(r"http://127\.0\.0\.1:3000/((?:zh|en)/[\w/-]+)\.html", target)
        if preview or target == "http://127.0.0.1:3000/":
            src = ROOT/"src"/(preview[1]+".md" if preview else "README.md")
            require(src.is_file(), "missing preview page: "+url)
            if anchor:
                ids = re.findall(r"^#{1,6} .* \{#([^\s}]+)\}\s*$", src.read_text(), re.M)
                require(ids.count(anchor) == 1, "missing or ambiguous preview heading: "+url)
        else:
            require((page.parent/target).is_file(), "broken review link: "+url)


def check_score(record, subject):
    match = re.fullmatch(r"([0-3]{7}) / (\d+) / ([01]{5})", record)
    require(match, "score format: "+subject)
    digits, score, tests = match.groups()
    weighted = sum(int(v)*w for v, w in zip(digits, (1,2,2,1,1,1,1)))
    require(weighted == int(score), "score arithmetic: "+subject)
    require(weighted >= 20 and "0" not in digits+tests, "unsupported acceptance: "+subject)


def check_rows(ledger, prompts, slugs):
    questions = re.findall(r"(?m)^(\d+)\. (.+)$", prompts)
    expected = set(range(1, 54))
    require(len(questions) == len(set(q for _, q in questions)) == 53 and
            {int(i) for i, _ in questions} == expected, "missing or repeated question")
    require("](" not in prompts and "<details" not in prompts, "answer access in question sheet")
    used = set()
    owners = set()
    decisions = Counter()
    for row in ledger.splitlines():
        if not row.startswith("| ["):
            continue
        fields = [s.strip() for s in row.strip("|").split("|")]
        require(len(fields) == 7 and all(fields), "incomplete review row")
        link = re.fullmatch(r"\[([MPSLCN])(\d\d)\]\(\.\./src/zh/([^)]+)\) "
                            r"\[EN\]\(\.\./src/en/\3\) · (\d+)", fields[0])
        require(link, "bilingual pair mismatch: " + fields[0])
        group, number, slug, index = link.groups()
        require(slug in slugs and slug.startswith(PATHS[group]+"/"+number+"-") and
                slug not in owners and int(index) not in used, "bad ownership: "+slug)
        owners.add(slug)
        used.add(int(index))
        limited = group+number in {"P06", "P08", "L06", "L08", "C06"}
        require(fields[6] == ("条件推演" if limited else "保留"), "incorrect scope: "+slug)
        check_score(fields[5], slug)
        decisions[fields[6]] += 1
    require(owners == slugs and used == expected, "coverage mismatch")
    return decisions


def check_examples():
    # Exact arithmetic for selected worked cases. This does not prove the prose.
    require(Fraction(103,103)==1 and Fraction(103,101)-1 == Fraction(2,101), "basket")
    require(Fraction(90-80-20,20)==Fraction(-1,2) and Fraction(110-80-20,20)==Fraction(1,2), "stake")
    require(37.75 < 1.01**365 < 37.85, "compounding")
    require(3*Fraction(1,3)==1 and 3*Fraction(1,4)<1, "threshold")
    for limit, expected in [(6,"B"),(7,"A")]:
        trials = {"A":[1,2,2,3,7],"B":[4]*5}
        feasible = [k for k,v in trials.items() if max(v)<=limit]
        require(min(feasible,key=lambda k:sum(trials[k])/len(trials[k]))==expected, "sign")
    require((100-20)+50-30 == 100 and 30+20 == 50 and 100-30 != 80, "bookstall")
    require(Fraction(90-100, 100-80) == Fraction(-1,2) and 65+12-80 == -3, "equity")
    require(sum([2,2,2,2,7]) == 15 and max([2,2,2,2,7]) > 5, "card trials")
    require([Fraction(k,n)*1000 for k,n in [(2,200),(6,1200),(1,200),(2,400)]]
            == [10,5,5,5], "walkway")
    require(2 + Fraction(6-2,2) == 4, "linear ramp area")
    for h in (Fraction(1,10),Fraction(-1,10),Fraction(1,100)):
        require((7+2*(3+h)**2-25)/h == 12+2*h, "difference quotient")
        require(abs(h)/h == (1 if h>0 else -1), "one-sided slopes")


def check_comparisons(models, cases):
    """A translated task and its counterexample must refer to the same chapter."""
    expected = dict(re.findall(r'(?m)^\| \[([MCPSLN]\d\d)\].*? · (\d+) \|', models))
    seen = set()
    for line in cases.splitlines():
        if not line.startswith('| ') or line.startswith('| Pair '):
            continue
        cells = [s.strip() for s in line.strip('|').split('|')]
        require(len(cells) == 4 and all(cells), 'incomplete comparison '+line)
        pair, number, answer, rival = cells
        require(pair not in seen and expected.get(pair) == number, 'comparison mismatch '+pair)
        require(re.search('[A-Za-z]', answer) and re.search('[一-鿿]', rival) and answer != rival,
                'missing alternative or reasoning '+pair)
        seen.add(pair)
    require(seen == expected.keys() and len(seen) == 53, 'missing comparison '+str(expected.keys()-seen))


def check_times(overview, chapters):
    """The last column in each timeline describes this edition. Earlier runs are historical."""
    for column, lang in enumerate(('zh', 'en'), 2):
        minutes = Counter()
        for slug in chapters:
            text = (ROOT/'src'/lang/slug).read_text()
            path = slug.split('/')[0]
            meta = yaml.safe_load(frontmatter_parts(text)[0])
            minutes[path] += meta['estimated_read_minutes']
        minutes['非数学合计'] = sum(minutes.values()) - minutes['math']
        for name, total in minutes.items():
            rows = [line for line in overview.splitlines()
                    if line.startswith('| '+name+' | ') and ' → ' in line.split('|')[2]]
            require(len(rows) == 1 and rows[0].split('|')[column].strip().endswith(' → '+str(total)),
                    f'REVIEW.md update current estimate for {lang} {name} to {total}')


def check():
    review = ROOT / "review"
    snapshot = json.loads((review/"edition.json").read_text())
    for lang in ("zh","en"):
        base = ROOT/"src"/lang
        current = {p.relative_to(base).as_posix() for p in base.glob("*/[0-9][0-9]-*.md")}
        require(current == set(snapshot) and len(current) == 59, "edition inventory "+lang)
        for slug in current:
            digest = hashlib.sha256((base/slug).read_bytes()).hexdigest()
            require(snapshot[slug][lang] == digest, "reassess edited chapter: "+lang+"/"+slug)
    teaching = {s for s in snapshot if not s.split("/")[1].startswith(
        "14-" if s.startswith("math/") else "09-")}
    check_times((ROOT/'REVIEW.md').read_text(), snapshot)
    require(len(teaching) == 53, "expected 53 teaching pairs")
    models = (review/"models.md").read_text()
    decisions = check_rows(models, (review/"questions.md").read_text(), teaching)
    english = (review/"questions-en.md").read_text()
    check_rows(models, english, teaching)
    require(not re.search('[一-鿿]', english), 'English model tasks expected')
    check_comparisons(models, (review/'model-trials.md').read_text())
    check_examples()
    for page in [ROOT/"REVIEW.md", *review.glob("*.md")]:
        check_review_links(page, page.read_text())
    print("59 pairs, 53 editorial comparisons, 6 transfer reviews", dict(decisions))


if __name__ == "__main__":
    try:
        check()
    except (OSError, KeyError, ValueError) as exc:
        sys.exit(f"Review check failed: {exc}")
