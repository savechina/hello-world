"""Offline M1 arithmetic cross-check. Never writes a verdict or authorizes migration."""
import argparse
import csv
import hashlib
import io
import json
import re
from datetime import date
from decimal import Decimal, localcontext
from pathlib import Path
from statistics import median

if __package__:
    from .audit_baseline import DOCS, M1, ROOT, digest, inventory, verify_judgments
else:
    from audit_baseline import DOCS, M1, ROOT, digest, inventory, verify_judgments

MANIFEST = "2fd6a26b4495f4430bc2bfc657a8837d04709d9caa38aa2e888eb8a8341670cb"
KEY = "f51e26152b1b770094296ec529fb2fa64c1c6153094d952884b2fca092b2af67"
MINUTES = [f"m{i:02}" for i in range(1, 15)]
HEADER = ["id", "kind", "revision", "finished", "now", "later", "protocol",
          "immediate", "delayed", "card", "pre", "post", "transfer", *MINUTES]


def preflight():
    book = inventory(M1)
    if book != json.loads((DOCS / "baseline-inventory.json").read_text()):
        raise ValueError("active source differs from registered baseline")
    counts = verify_judgments(book, DOCS / "baseline-audit")
    if any(counts[lang, "PASS"] != 48 for lang in ("zh", "en")):
        raise ValueError("baseline editorial records need review")
    manifest = DOCS / "pilot/M1.sha256"
    if digest(manifest) != MANIFEST:
        raise ValueError("frozen M1 manifest changed")
    for line in manifest.read_text().splitlines():
        expected, name = line.split()
        if digest(ROOT / name) != expected:
            raise ValueError(f"changed form: {name}")
    guide = (DOCS / "quickstart.md").read_text()
    spec = (DOCS / "spec.md").read_text()
    key = guide[guide.index("### M1 ·"):guide.index("#### 匿名汇总表")]
    if hashlib.sha256(key.encode()).hexdigest() != KEY or KEY not in spec:
        raise ValueError("frozen M1 key or registration changed")
    revision = book["revision"]
    for text, marker in ((guide, "本轮使用 **M1"), (spec, "**Pre-enrollment correction")):
        if not any(marker in line and revision in line for line in text.splitlines()):
            raise ValueError("check the registered pre-enrollment revision")
    if revision[:12] not in (DOCS / "pilot/host.html").read_text():
        raise ValueError("host worksheet edition differs from registration")
    if f'REVISION = "{revision}"' not in (ROOT / "scripts/pack_m1_reader.py").read_text():
        raise ValueError("reader export configuration differs from registration")
    return revision


def calculate(records):
    """Apply the four registered rules to a complete list of validated paired rows."""
    n = len(records)
    paired = sum(min(row["immediate"].count("1"), row["delayed"].count("1")) >= 6
                 for row in records)
    cards = sum(row["card"] == "1" for row in records)
    pre, post = (sum(row[k].count("1") for row in records) for k in ("pre", "post"))
    with localcontext() as ctx:
        ctx.prec = max(len(r[k]) for r in records for k in MINUTES) + 3
        times = {k: median(Decimal(row[k]) for row in records) for k in MINUTES}
    rules = {"paired": 2 * paired > n, "card": 2 * cards > n,
             "misconceptions": post <= pre, "reading": max(times.values()) <= 20}
    items = {}
    for index in range(8):
        now = {r["id"] for r in records if r["immediate"][index] == "1"}
        later = {r["id"] for r in records if r["delayed"][index] == "1"}
        items[f"Q{index+1}"] = dict(now=len(now), later=len(later), both=len(now & later))
    return dict(rules=rules, paired=paired, cards=cards, pre_errors=pre, post_errors=post,
                delta=post-pre, medians={k: str(v) for k, v in times.items()},
                items=items, transfer=sum(r["transfer"] == "1" for r in records))


def session_date(row, field):
    value = row[field]
    try:
        parsed = date.fromisoformat(value)
    except ValueError:
        parsed = None
    # fromisoformat also accepts compact and week dates outside the M1 contract.
    if parsed is None or parsed.isoformat() != value:
        raise ValueError(f"{row['id']}: invalid {field} date, expected YYYY-MM-DD")
    return parsed


def audit(registration, observations, revision):
    enrolled = list(csv.reader(io.StringIO(registration), strict=True))
    if len(enrolled) != 2 or enrolled[0] != ["kind", "revision", "enrolled"] or len(enrolled[1]) != 3:
        raise ValueError("expected kind,revision,enrolled and one fixed registration")
    kind, version, count = enrolled[1]
    if kind not in ("observed", "synthetic") or version != revision or count not in {str(n) for n in range(8, 13)}:
        raise ValueError("invalid cohort type, edition or enrollment count")
    n = int(count)
    expected = {f"reader-{i}" for i in range(1, n+1)}
    reader = csv.reader(io.StringIO(observations), strict=True)
    if next(reader, None) != HEADER:
        raise ValueError("expected " + ",".join(HEADER))
    records, problems = [], []
    for line, fields in enumerate(reader, 2):
        if len(fields) != len(HEADER):
            raise ValueError(f"wrong column count on row {line}")
        row = dict(zip(HEADER, fields))
        key = row["id"]
        if key not in expected or row["revision"] != version or row["kind"] != kind:
            raise ValueError(f"duplicate or unknown reader, mixed data or wrong edition on row {line}")
        expected.remove(key)
        records.append(row)
        missing = [k for k, value in row.items() if value in ("", "NA")]
        if missing:
            problems.append(f"{key}: missing {','.join(missing)}")
            continue
        if row["protocol"] != "ok":
            problems.append(f"{key}: check protocol deviation")
        finished, now, later = (session_date(row, k) for k in ("finished", "now", "later"))
        if finished != now or (later-now).days != 7 or later > date.today():
            problems.append(f"{key}: check immediate and day-seven dates")
        for field, width in (("immediate", 8), ("delayed", 8), ("card", 1),
                             ("pre", 4), ("post", 4), ("transfer", 1)):
            if len(row[field]) == width and "?" in row[field] and set(row[field]) <= set("01?"):
                problems.append(f"{key}: missing {field} item")
            elif len(row[field]) != width or set(row[field]) - set("01"):
                raise ValueError(f"{key}: invalid {field} score")
        for field in MINUTES:
            value = row[field]
            if not re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", value) or Decimal(value) <= 0:
                raise ValueError(f"{key}: invalid {field} net minutes")
    problems.extend(f"{key}: missing observation row" for key in sorted(expected))
    report = dict(kind=kind, revision=version, enrolled=n, problems=problems, arithmetic="PENDING")
    if not problems:
        report.update(calculate(records))
        result = "PASS" if all(report["rules"].values()) else "FAIL"
        report["arithmetic"] = ("SIMULATED_" if kind == "synthetic" else "PROVISIONAL_") + result
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("registration", nargs="?", type=Path)
    parser.add_argument("observations", nargs="?", type=Path)
    args = parser.parse_args()
    if bool(args.registration) != bool(args.observations):
        parser.error("provide both the fixed registration and observations")
    try:
        version = preflight()
        if not args.registration:
            print(json.dumps(dict(source_and_forms="verified", revision=version, arithmetic="PENDING",
                                  reason="no observations supplied"), indent=2))
            return 1
        report = audit(args.registration.read_text(encoding="utf-8-sig"),
                       args.observations.read_text(encoding="utf-8-sig"), version)
        print(json.dumps(report, indent=2))
        return 0 if report["arithmetic"] == "PROVISIONAL_PASS" else 1
    except (ValueError, OSError, csv.Error) as error:
        parser.error(str(error))


if __name__ == "__main__":
    raise SystemExit(main())
