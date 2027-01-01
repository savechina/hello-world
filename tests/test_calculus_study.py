import unittest

from scripts.calculus_study import summarize


class CalculusStudy(unittest.TestCase):
    roster = "id,order\na,XY\nb,YX\n"
    scores = """id,phase,form,concept,explain,calculate,derive
a,now,X,rate,1,1,1
a,later,Y,rate,1,1,0
b,now,Y,rate,0,1,0
b,later,X,rate,1,1,1
a,now,X,accumulation,1,1,1
b,later,X,accumulation,0,0,0
"""

    def test_marginals_hide_switch(self):
        report = summarize(self.roster, self.scores)
        rate = report["rate"]["overall"]
        self.assertEqual(rate["calculate"]["both"], 2)
        self.assertEqual(rate["derive"], dict(both=0, lost=1, gained=1, neither=0))
        self.assertEqual(report["rate"]["YX"]["derive"]["gained"], 1)

    def test_missing_not_failure(self):
        acc = summarize(self.roster, self.scores)["accumulation"]["overall"]
        self.assertEqual(acc["paired"], 0)
        self.assertEqual(acc["later"]["missing"], 1)
        self.assertEqual(acc["derive"]["lost"], 0)
        self.assertEqual(acc["derive"]["neither"], 0)

    def test_sessions_separate_invalid_tasks_from_blank_answers(self):
        sessions = """kind,id,phase,form,concept,day0,date,status
synthetic,a,now,X,rate,2024-01-01,2024-01-01,ok
synthetic,a,now,X,accumulation,2024-01-01,2024-01-01,ok
synthetic,a,later,Y,rate,2024-01-01,2024-01-08,ok
synthetic,a,later,Y,accumulation,2024-01-01,2024-01-08,help
synthetic,b,now,Y,rate,2024-01-01,2024-01-01,ok
synthetic,b,now,Y,accumulation,2024-01-01,2024-01-01,lost
synthetic,b,later,X,rate,2024-01-01,2024-01-08,ok
synthetic,b,later,X,accumulation,2024-01-01,2024-01-08,ok
"""
        # The delayed sitting matches the plan but is six days after attendance.
        shifted = sessions.replace("2024-01-01,2024-01-01,ok",
                                   "2024-01-01,2024-01-02,off_day").replace("01-01,lost", "01-02,lost")
        remaining = [line for line in self.scores.splitlines() if ",now," not in line]
        with self.assertRaisesRegex(ValueError, "actual first sitting"):
            summarize(self.roster, "\n".join(remaining), shifted)
        absent = "\n".join(
            line.rsplit(",", 2)[0] + ",NA,absent" if ",now," in line else line
            for line in sessions.splitlines())
        with self.assertRaisesRegex(ValueError, "actual first sitting"):
            summarize(self.roster, "\n".join(remaining), absent)
        out = summarize(self.roster, self.scores, sessions)
        self.assertEqual(out["accumulation"]["XY"]["later"]["reasons"], {"help": 1})
        self.assertEqual(out["accumulation"]["overall"]["now"]["reasons"], {"lost": 1})
        self.assertEqual(out["accumulation"]["YX"]["later"]["observed"], 1)
        self.assertEqual(out["rate"]["overall"]["paired"], 2)
        for bad in (sessions.replace("01-08,help", "01-09,help"),
                    sessions.replace("01-08,ok", "01-09,ok"),
                    sessions.replace("01-08,ok", "01-08,exposed"),
                    sessions.replace("01-01,ok", "01-01,off_day"),
                    sessions.replace("01-08,help", "01-08,unknown")):
            with self.assertRaises(ValueError):
                summarize(self.roster, self.scores, bad)

    def test_invalid(self):
        for a, b in [("later,Y", "later,X"), ("a,now", "b,now"), ("rate", "total"),
                     ("1,1,1", "1,1,2"), ("a,now", "c,now"), ("later", "late")]:
            with self.subTest(a=a), self.assertRaises(ValueError):
                summarize(self.roster, self.scores.replace(a, b))
        for roster in [self.roster.replace("YX", "XY"), self.roster.replace("b,", "a,")]:
            with self.assertRaises(ValueError):
                summarize(roster, self.scores)
