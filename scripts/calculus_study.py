"""Offline, descriptive paired counts for the separate calculus rehearsal."""
import argparse
import csv
import json
from collections import Counter
from pathlib import Path

if __package__:
    from .kernel_study import reconcile_sessions, rows
else:
    from kernel_study import reconcile_sessions, rows

PHASES = ("now", "later")
ITEMS = ("explain", "calculate", "derive")
CONCEPTS = ("rate", "accumulation")


def summarize(roster, scores, sessions=None):
    orders = {}
    for key, order in rows(roster, ["id", "order"]):
        if key in orders or order not in ("XY", "YX"):
            raise ValueError("duplicate id or invalid order")
        orders[key] = order
    if not orders or abs(list(orders.values()).count("XY") * 2 - len(orders)) > 1:
        raise ValueError("empty or unbalanced roster")
    records = {}
    for key, phase, form, concept, *bits in rows(scores, ["id", "phase", "form", "concept", *ITEMS]):
        index = key, phase, concept
        if key not in orders or phase not in PHASES or concept not in CONCEPTS or index in records:
            raise ValueError("unknown or duplicate observation")
        if orders[key][PHASES.index(phase)] != form or not set(bits) <= {"0", "1"}:
            raise ValueError("wrong form or nonbinary score")
        records[index] = tuple(map(int, bits))

    report = {}
    if sessions is not None:
        expected = {(k, p, c): order[i] for k, order in orders.items()
                    for i, p in enumerate(PHASES) for c in CONCEPTS}
        report["sessions"], excluded = reconcile_sessions(sessions, expected, records, by_concept=True)

    def profile(ids, concept):
        summary = {"assigned": len(ids)}
        positives = {}
        for phase in PHASES:
            seen = {k: records[k, phase, concept] for k in ids if (k, phase, concept) in records}
            positives[phase] = {
                item: {k for k, bits in seen.items() if bits[i]} for i, item in enumerate(ITEMS)
            }
            positives[phase]["all_three"] = {k for k, bits in seen.items() if all(bits)}
            summary[phase] = {"observed": len(seen), "missing": len(ids) - len(seen),
                              **{name: len(group) for name, group in positives[phase].items()}}
            if sessions is not None:
                summary[phase]["reasons"] = dict(Counter(
                    excluded[k, phase, concept] for k in ids - seen.keys()))
        paired = {k for k in ids if all((k, p, concept) in records for p in PHASES)}
        summary["paired"] = len(paired)
        for name, now in positives["now"].items():
            later = positives["later"][name]
            summary[name] = {"both": len(now & later), "lost": len((now - later) & paired),
                             "gained": len((later - now) & paired), "neither": len(paired - now - later)}
        return summary

    report.update({concept: {"overall": profile(set(orders), concept),
                      **{order: profile({k for k, o in orders.items() if o == order}, concept)
                         for order in ("XY", "YX")}} for concept in CONCEPTS})
    return report


def m1_items(data):
    """One row per enrollee. Keep incomplete pairs out of overlap counts."""
    seen = set()
    result = {}
    for key, *bits in rows(data, ["id", "q7_now", "q7_later", "q8_now", "q8_later"]):
        if key in seen or not set(bits) <= {"0", "1", "NA"}:
            raise ValueError("duplicate id or invalid M1 score")
        seen.add(key)
        for name, (now, later) in zip(("q7", "q8"), (bits[:2], bits[2:])):
            item = result.setdefault(name, dict(now=0, later=0, paired=0, both=0,
                                                missing_now=0, missing_later=0))
            item["now"] += now == "1"
            item["later"] += later == "1"
            item["missing_now"] += now == "NA"
            item["missing_later"] += later == "NA"
            item["paired"] += "NA" not in (now, later)
            item["both"] += now == later == "1"
    if not 8 <= len(seen) <= 12:
        raise ValueError("expected all 8–12 M1 enrollees")
    return {"listed": len(seen), **result}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("roster", type=Path, help="calculus roster or M1 item table")
    parser.add_argument("scores", type=Path, nargs="?")
    parser.add_argument("--m1", action="store_true", help="describe original M1 Q7 and Q8 only")
    parser.add_argument("--sessions", type=Path, help="check dates and exclusions for calculus only")
    args = parser.parse_args()
    if args.m1 != (args.scores is None) or (args.m1 and args.sessions):
        parser.error("use --m1 with one file, or supply roster and scores")
    try:
        data = args.roster.read_text(encoding="utf-8-sig")
        report = m1_items(data) if args.m1 else summarize(
            data, args.scores.read_text(encoding="utf-8-sig"),
            args.sessions.read_text(encoding="utf-8-sig") if args.sessions else None)
        print(json.dumps(report, indent=2))
    except (ValueError, OSError, csv.Error) as error:
        parser.error(str(error))
