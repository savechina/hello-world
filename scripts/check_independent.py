"""Check rendered independent exercises against both editorial ledgers."""
from html.parser import HTMLParser
import json
import re

if __package__:
    from .audit_baseline import M1, DOCS
else:
    from audit_baseline import M1, DOCS


class Exercise(HTMLParser):
    """Collect visible text and the contents of each closed disclosure separately."""
    VOID = set("area base br col embed hr img input link meta param source track wbr".split())

    def __init__(self):
        super().__init__()
        self.stack = []
        self.parts = [[]]
        self.invalid = False

    def handle_starttag(self, tag, attrs):
        if tag in self.VOID:
            return
        attr = dict(attrs)
        hidden = (tag in {"style", "script", "code", "pre", "template"} or "hidden" in attr
                  or attr.get("aria-hidden") == "true"
                  or re.search(r"display\s*:\s*none|visibility\s*:\s*hidden", attr.get("style") or "", re.I))
        if tag == "details":
            self.invalid |= "open" in attr or len(self.parts) % 2 == 0
            self.parts.append([])
        self.stack.append((tag, hidden))

    def handle_endtag(self, tag):
        if tag == "details":
            self.parts.append([])
        if self.stack and self.stack[-1][0] == tag:
            self.stack.pop()

    def handle_data(self, data):
        tags = {tag for tag, _ in self.stack}
        if "main" not in tags or "summary" in tags or any(hidden for _, hidden in self.stack):
            return
        if "strong" in tags and data in ("换个条件", "核对与再试", "Try a new case", "Check and retry"):
            data = "#" + data
        self.parts[-1].append(data)

    def valid(self, lang, tank=False):
        zh = lang == "zh"
        question, answer = (("换个条件", "核对与再试") if zh else ("Try a new case", "Check and retry"))
        if tank:
            question, answer = (("小林说", "12 升/秒") if zh else ("A friend says", "12 liters per second"))
        else:
            question, answer = "#" + question, "#" + answer
        parts = ["".join(chunk) for chunk in self.parts]
        if self.invalid or len(parts) % 2 == 0 or any(tag == "details" for tag, _ in self.stack):
            return False
        if sum(s.count(question) for s in parts) != 1 or sum(s.count(answer) for s in parts) != 1:
            return False
        i = next(i for i, s in enumerate(parts) if question in s)
        if i % 2 or i + 1 >= len(parts) or answer not in parts[i + 1]:
            return False
        before, _, case = parts[i].partition(question)
        confidence = re.compile("把握|拿不准" if zh else r"\b(?:un)?sure\b|confiden", re.I)
        # Math 12 gives the cue before the tank problem. Elsewhere the cue
        # may follow the case or sit between two questions.
        cue = before[-2200:] if tank else case
        sentences = re.split(r"[。！？!?\n]|\.(?=\s|$)", case)
        has_task = any(re.search(r"\w", s) and not confidence.search(s) for s in sentences)
        return bool(has_task and confidence.search(cue)
                    and re.search(r"\w", parts[i + 1].split(answer)[1]))


def check_pages():
    chapters = json.loads((DOCS / "baseline-inventory.json").read_text())["chapters"]
    expected = {f"{lang}/{name}" for lang in ("zh", "en") for name in chapters}
    errors = []
    for ledger in ("independent-review.md", "reconstruction-review.md"):
        links = re.findall(r"src/((?:zh|en)/[\w/-]+\.md)#L(\d+)", (DOCS / ledger).read_text())
        if len(links) != len(expected) or {p for p, _ in links} != expected:
            errors.append(f"{ledger}: chapter coverage mismatch")
        for name, number in links:
            lines = (M1 / "src" / name).read_text().splitlines()
            marker = "停下来想一想|Stop and Think" if ledger.startswith("reconstruction") else (
                "小林说|A friend says" if "/math/12-" in name else "换个条件|Try a new case")
            if not 0 < int(number) <= len(lines) or not re.search(marker, lines[int(number)-1]):
                errors.append(f"{ledger}: stale {name}#L{number}")
    for name in sorted(expected):
        path = (M1 / "book" / name).with_suffix(".html")
        parser = Exercise()
        parser.feed(path.read_text())
        parser.close()
        if not parser.valid(name[:2], "/math/12-" in name):
            errors.append(f"{path}: check visible prompt, confidence cue and next closed key")
    if errors:
        raise ValueError("\n".join(errors))
    return len(expected)


if __name__ == "__main__":
    print(check_pages(), "rendered independent exercises and both ledgers checked")
