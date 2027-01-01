"""Synthetic counterexamples only. No reader input or writes to the M1 register."""
import unittest
from scripts.check_m1 import HEADER, audit

from scripts.calculus_study import m1_items

# See pilot/rehearsal.md. Each string is in frozen question order.
# immediate, day seven, card, errors before, errors after, transfer
CASES = (
    ("11111111", "11111100", 1, "1001", "0000", 1),
    ("11111110", "11111100", 1, "0001", "0001", 0),
    ("11111101", "11111100", 1, "1100", "0000", 0),
    ("11111110", "11111100", 0, "1010", "0010", 0),
    ("11111100", "11111100", 1, "0000", "0001", 0),
    ("11111001", "11111000", 1, "1001", "0000", 1),
    ("11101001", "11111100", 0, "0110", "0100", 0),
    ("01111010", "01111000", 0, "1111", "1011", 0),
)
# Artificial boundary values in minutes, columns 01–14. Only chapter 12 varies.
TIMES = tuple([18] * 11 + [t] + [18, 18] for t in (16, 17, 18, 19.5, 20.5, 21, 22, 23))


def rehearse(cases=CASES, times=TIMES, day=7):
    registration = f"kind,revision,enrolled\nsynthetic,fixture,{len(cases)}\n"
    table = [",".join(HEADER)]
    for i, ((now, later, card, pre, post, transfer), minutes) in enumerate(zip(cases, times), 1):
        row = [f"reader-{i}", "synthetic", "fixture", "2025-01-01", "2025-01-01",
               f"2025-01-{day+1:02}", "ok", now, later, card, pre, post, transfer, *minutes]
        table.append(",".join("NA" if v is None else str(v) for v in row))
    return audit(registration, "\n".join(table), "fixture")["arithmetic"]


class Rehearsal(unittest.TestCase):
    def test_pass_can_hide_both_calculus_items(self):
        self.assertEqual(rehearse(), "SIMULATED_PASS")
        for index, expected in enumerate(([7, 8, 8, 7, 8, 5, 4, 4], [7, 8, 8, 8, 8, 6, 0, 0])):
            self.assertEqual([col.count("1") for col in zip(*(c[index] for c in CASES))], expected)
        self.assertEqual([sum(c[i].count("1") >= 6 for c in CASES) for i in (0, 1)], [6, 6])
        self.assertEqual([sum(c[i].count("1") for c in CASES) for i in (3, 4)], [15, 7])
        self.assertEqual(sum(c[2] for c in CASES), 5)
        self.assertEqual(sum(c[5] for c in CASES), 2)
        self.assertEqual(rehearse([(*c[:5], 0) for c in CASES]), "SIMULATED_PASS")

    def test_report_surfaces_hidden_failures(self):
        table = "id,q7_now,q7_later,q8_now,q8_later\n" + "".join(
            f"{i},{a[6]},{b[6]},{a[7]},{b[7]}\n" for i, (a, b, *_) in enumerate(CASES)
        )
        for item in ("q7", "q8"):
            self.assertEqual(m1_items(table)[item], dict(now=4, later=0, paired=8, both=0,
                                                         missing_now=0, missing_later=0))
        missing = m1_items(table.replace("0,1,0,1,0", "0,1,NA,1,0", 1))
        self.assertEqual(missing["q7"]["paired"], 7)
        self.assertEqual(missing["q7"]["missing_later"], 1)
        self.assertEqual(missing["q8"]["paired"], 8)

    def test_same_marginals_different_pairs(self):
        swap = list(CASES)
        for i, j in ((0, 7), (7, 0)):
            swap[i] = (CASES[i][0], CASES[j][1], *CASES[i][2:])
        self.assertEqual(rehearse(swap), "SIMULATED_FAIL")

    def test_card_and_errors(self):
        self.assertEqual(rehearse([(*CASES[0][:2], 0, *CASES[0][3:]), *CASES[1:]]), "SIMULATED_FAIL")
        equal = [(*c[:4], c[3], c[5]) for c in CASES]
        self.assertEqual(rehearse(equal), "SIMULATED_PASS")
        equal[0] = (*equal[0][:4], "1101", 1)
        self.assertEqual(rehearse(equal), "SIMULATED_FAIL")

    def test_median_no_rounding(self):
        times = [row.copy() for row in TIMES]
        times[4][11] = 20.51
        self.assertEqual(rehearse(times=times), "SIMULATED_FAIL")
        times[4][11] = None
        self.assertEqual(rehearse(times=times), "PENDING")

    def test_absence_or_wrong_day(self):
        self.assertEqual(rehearse(day=8), "PENDING")
        self.assertEqual(rehearse([(CASES[0][0], None, *CASES[0][2:]), *CASES[1:]]), "PENDING")
