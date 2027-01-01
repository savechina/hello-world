import unittest

from scripts.kernel_study import summarize


class KernelStudy(unittest.TestCase):
    def setUp(self):
        self.roster = "id,block,arm,order\n"
        self.scores = "id,phase,form,frame,alternatives,predict,update\n"
        for block, order in enumerate(("AB", "BC", "CA")):
            for i, arm in enumerate(("solo", "domain", "kernel")):
                code = f"R{block}{i}"
                self.roster += f"{code},{block},{arm},{order}\n"
                self.scores += f"{code},now,{order[0]},1,1,1,1\n"
                if block != 2:
                    self.scores += f"{code},later,{order[1]},1,1,{int(i == 1)},1\n"

    def test_missing_and_reverse_effect(self):
        out = summarize(self.roster, self.scores)
        self.assertEqual(out["later"]["kernel"]["complete"], 0)
        self.assertEqual(out["later"]["domain"]["complete"], 2)
        self.assertEqual(out["later"]["domain"]["missing"], 1)
        self.assertEqual(out["later"]["domain"]["paired"], 2)
        self.assertEqual(out["later"]["domain"]["by_form"]["A"]["observed"], 0)
        self.assertEqual(out["later"]["kernel_minus_domain_pp"], -100)
        self.assertEqual(out["now"]["kernel_minus_domain_pp"], 0)

    def test_revision_does_not_backfill_prediction(self):
        report = summarize(self.roster, self.scores)["later"]
        self.assertEqual(report["kernel"]["revision_without_transfer"], 2)
        self.assertEqual(report["kernel"]["transfer"], 0)
        self.assertEqual(report["domain"]["paired_complete_both"], 2)
        changed = self.scores.replace("R01,later,B,1,1,1,1", "R01,later,B,1,1,1,0")
        domain = summarize(self.roster, changed)["later"]["domain"]
        self.assertEqual(domain["paired_transfer_both"], 2)
        self.assertEqual(domain["paired_complete_both"], 1)

    def test_no_results(self):
        out = summarize(self.roster, self.scores.splitlines()[0])
        self.assertIsNone(out["later"]["kernel_minus_domain_pp"])
        self.assertEqual(out["now"]["solo"]["observed"], 0)

    def test_session_reconciliation(self):
        sessions = "kind,id,phase,form,day0,date,status\n"
        for line in self.roster.splitlines()[1:]:
            key, block, _, order = line.split(",")
            sessions += f"synthetic,{key},now,{order[0]},2024-02-27,2024-02-27,ok\n"
            end = "NA,absent" if block == "2" else "2024-03-05,ok"
            sessions += f"synthetic,{key},later,{order[1]},2024-02-27,{end}\n"
        # The delayed sitting matches the plan but is six days after attendance.
        shifted = sessions.replace("2024-02-27,2024-02-27,ok",
                                   "2024-02-27,2024-02-28,off_day")
        remaining = [line for line in self.scores.splitlines() if ",now," not in line]
        with self.assertRaisesRegex(ValueError, "actual first sitting"):
            summarize(self.roster, "\n".join(remaining), shifted)
        absent = "\n".join(
            line.rsplit(",", 2)[0] + ",NA,absent" if ",now," in line else line
            for line in sessions.splitlines())
        with self.assertRaisesRegex(ValueError, "actual first sitting"):
            summarize(self.roster, "\n".join(remaining), absent)
        out = summarize(self.roster, self.scores, sessions)
        self.assertEqual(out["sessions"]["kind"], "synthetic")
        self.assertEqual(out["later"]["kernel"]["reasons"], {"absent": 1})
        self.assertEqual(out["later"]["kernel_minus_domain_pp"], -100)
        delayed = sessions.replace("NA,absent", "2024-03-06,off_day")
        self.assertEqual(summarize(self.roster, self.scores, delayed)["later"]["domain"]["reasons"],
                         {"off_day": 1})
        for bad in (sessions.replace("03-05", "03-06", 1), sessions.replace("ok", "help", 1),
                    sessions.replace("NA,absent", "NA,lost"),
                    sessions.replace("NA,absent", "2024-03-05,absent"),
                    sessions.replace("2024-02-27", "20240227"), sessions.replace("03-05", "02-30"),
                    sessions.replace("2024-", "2999-"),
                    sessions.replace("now,A", "now,B", 1), sessions.replace("synthetic", "observed", 1),
                    sessions.replace("02-27,2024-03", "02-28,2024-03", 1),
                    sessions + sessions.splitlines()[1], sessions.rsplit("\n", 2)[0],
                    sessions.replace("NA,absent", "2024-03-05,ok")):
            with self.subTest(row=bad[-40:]), self.assertRaises(ValueError):
                summarize(self.roster, self.scores, bad)

    def test_invalid_design(self):
        reverse = self.roster.replace("AB", "BA").replace("BC", "CB").replace("CA", "AC")
        for roster in (reverse, self.roster.replace("AB", "AA"), self.roster.replace("AB", "BC"),
                       self.roster.replace("solo", "domain"), self.roster.replace("R00", "R01"),
                       self.roster.replace("AB", "AC", 1), "id,block,arm,order"):
            with self.subTest(roster=roster), self.assertRaises(ValueError):
                summarize(roster, self.scores.splitlines()[0])

    def test_invalid_scores(self):
        for scores in (self.scores.replace("now,A", "now,B"), self.scores.replace("1,1", "2,1"),
                       self.scores.replace("R00", "R99"), self.scores + self.scores.splitlines()[1],
                       self.scores.replace("1,1", ",1"), self.scores.replace("later", "day1")):
            with self.subTest(scores=scores), self.assertRaises(ValueError):
                summarize(self.roster, scores)
