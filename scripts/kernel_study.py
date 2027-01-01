"""T311 descriptive counts from locked assignments and adjudicated blind scores."""
import argparse
import csv
import io
import json
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

ARMS = ("solo", "domain", "kernel")
PHASES = ("now", "later")
ITEMS = ("frame", "alternatives", "predict", "update")
FORMS = "ABC"


def rows(data, header):
    reader = csv.reader(io.StringIO(data), strict=True)
    if next(reader, None) != header:
        raise ValueError(f"expected {','.join(header)}")
    for row in reader:
        if len(row) != len(header) or any(not v or v.strip() != v for v in row):
            raise ValueError(f"invalid fields on line {reader.line_num}")
        yield row


def reconcile_sessions(data, expected, scored, *, by_concept=False):
    """Match each scheduled unit to either an eligible score or a documented absence."""
    header = ["kind", "id", "phase", "form"]
    if by_concept:
        header.append("concept")
    header.extend(["day0", "date", "status"])
    kinds, seen, starts, sittings, excluded = set(), set(), {}, {}, {}
    for line, row in enumerate(rows(data, header), 2):
        kind, key, phase, form, *concept, start, actual, status = row
        unit = (key, phase, *concept)
        kinds.add(kind)
        if kind not in ("synthetic", "observed") or len(kinds) != 1:
            raise ValueError(f"unknown or mixed session kind on row {line}")
        if unit in seen or expected.get(unit) != form:
            raise ValueError(f"duplicate, unknown or wrongly assigned session on row {line}")
        seen.add(unit)
        if status not in {"ok", "absent", "lost", "help", "exposed", "off_day", "deviation", "incomplete"}:
            raise ValueError(f"unknown session status on row {line}")
        try:
            first = date.fromisoformat(start)
            day = None if actual == "NA" else date.fromisoformat(actual)
        except ValueError:
            raise ValueError(f"invalid session date on row {line}") from None
        if (first.isoformat() != start or first > date.today()
                or (day and (day.isoformat() != actual or day > date.today()))):
            raise ValueError(f"expected a nonfuture YYYY-MM-DD on row {line}")
        if starts.setdefault(key, first) != first or sittings.setdefault((key, phase), day) != day:
            raise ValueError(f"inconsistent session dates on row {line}")
        if (day is None) != (status == "absent"):
            raise ValueError(f"only absence uses NA on row {line}")
        if (unit in scored) != (status == "ok"):
            raise ValueError(f"score and session eligibility disagree on row {line}")
        if status != "ok":
            excluded[unit] = status
    if seen != expected.keys():
        raise ValueError("missing session records for assigned units")
    # Check after reading both phases, regardless of CSV row order.
    for unit in sorted(seen):
        key, phase = unit[:2]
        day = sittings[key, phase]
        first = sittings[key, "now"]
        on_time = day == starts[key] if phase == "now" else (
            day is not None and (day - starts[key]).days == 7
            and first is not None and (day - first).days == 7
        )
        status = excluded.get(unit, "ok")
        if (status == "ok" and not on_time) or (status == "off_day" and on_time):
            raise ValueError("status disagrees with schedule or actual first sitting")
    return {"kind": kinds.pop(), "scheduled": len(seen), "excluded": len(excluded)}, excluded


def counts(ids, results):
    seen = [results[key] for key in ids if key in results]
    complete = sum(all(answer) for answer in seen)
    transfer = sum(all(answer[:3]) for answer in seen)
    return {
        "transfer": transfer,
        "revision_without_transfer": sum(answer[3] for answer in seen) - complete,
        "assigned": len(ids), "observed": len(seen), "missing": len(ids) - len(seen),
        "complete": complete, "rate": complete / len(seen) if seen else None,
        **{item: sum(answer[i] for answer in seen) for i, item in enumerate(ITEMS)},
    }


def summarize(roster, scores, sessions=None):
    assignments = {}
    blocks = defaultdict(dict)
    for key, block, arm, order in rows(roster, ["id", "block", "arm", "order"]):
        if key in assignments or arm not in ARMS or arm in blocks[block]:
            raise ValueError("duplicate id, unknown arm or repeated arm in block")
        if order not in ("AB", "BC", "CA"):
            raise ValueError("expected AB, BC or CA")
        assignments[key] = arm, order
        blocks[block][arm] = order
    if not blocks or any(len(b) != 3 or len(set(b.values())) != 1 for b in blocks.values()):
        raise ValueError("each block needs three arms with the same order")
    for index in range(2):
        freq = Counter(b["solo"][index] for b in blocks.values())
        if len(freq) != 3 or len(set(freq.values())) != 1:
            raise ValueError("unbalanced forms")

    results = {phase: {} for phase in PHASES}
    for key, phase, form, *values in rows(scores, ["id", "phase", "form", *ITEMS]):
        if key not in assignments or phase not in PHASES or key in results[phase]:
            raise ValueError("unknown id, unknown phase or duplicate response")
        if form != assignments[key][1][PHASES.index(phase)] or not set(values) <= {"0", "1"}:
            raise ValueError("wrong form or nonbinary score")
        results[phase][key] = tuple(map(int, values))

    report = {}
    if sessions is not None:
        expected = {(k, p): order[i] for k, (_, order) in assignments.items()
                    for i, p in enumerate(PHASES)}
        scored = {(k, p) for p in PHASES for k in results[p]}
        report["sessions"], excluded = reconcile_sessions(sessions, expected, scored)
    paired = results["now"].keys() & results["later"].keys()
    for index, phase in enumerate(PHASES):
        section = report[phase] = {}
        for arm in ARMS:
            ids = {key for key, (group, _) in assignments.items() if group == arm}
            entry = section[arm] = counts(ids, results[phase])
            if sessions is not None:
                entry["reasons"] = dict(Counter(excluded[k, phase] for k in ids if (k, phase) in excluded))
            entry["paired"] = len(ids & paired)
            entry["paired_transfer_both"] = sum(
                all(all(results[p][k][:3]) for p in PHASES) for k in ids & paired
            )
            entry["paired_complete_both"] = sum(
                all(all(results[p][k]) for p in PHASES) for k in ids & paired
            )
            entry["by_form"] = {
                form: counts({k for k in ids if assignments[k][1][index] == form}, results[phase])
                for form in FORMS
            }
        for comparison in ("domain", "solo"):
            a, b = section["kernel"]["rate"], section[comparison]["rate"]
            section[f"kernel_minus_{comparison}_pp"] = (
                None if a is None or b is None else round(100 * (a - b), 2)
            )
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("roster", type=Path)
    parser.add_argument("scores", type=Path)
    parser.add_argument("--sessions", type=Path, help="check dates and exclusions against assigned sittings")
    args = parser.parse_args()
    try:
        print(json.dumps(summarize(args.roster.read_text(encoding="utf-8-sig"),
                                   args.scores.read_text(encoding="utf-8-sig"),
                                   args.sessions.read_text(encoding="utf-8-sig") if args.sessions else None), indent=2))
    except (ValueError, OSError, csv.Error) as error:
        parser.error(str(error))
