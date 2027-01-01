---
title: Evidence and Science
path: philosophy
lang: en
difficulty: intermediate
order: 3
prerequisites:
- 02-arguments-and-reasoning.md
estimated_read_minutes: 12
concepts:
- philosophy-case-3
assessment_points:
- check-philosophy-case-3
models:
- causal-inference
values:
- critical-thinking
misconceptions:
- An earlier event caused the later one.
sources:
- "Stanford Encyclopedia of Philosophy, Science and Pseudo-Science. https://plato.stanford.edu/entries/pseudo-science/"
- "AAPOR, Reassessing Survey Methods. https://aapor.org/wp-content/uploads/2023/01/AAPOR_Reassessing_Survey_Methods_Report_Final.pdf#page=8"
- "What Works Clearinghouse, Standards Handbook 4.1, attrition. https://ies.ed.gov/ncee/WWC/Docs/referenceresources/WWC-Standards-Handbook-v4-1-508.pdf#page=12"
- "OpenStax, Introductory Statistics 2e, §1.4. https://openstax.org/books/introductory-statistics-2e/pages/1-4-experimental-design-and-ethics"
- "McKenzie, Revisiting the Difference-in-Differences Parallel Trends Assumption, Part I. World Bank. https://blogs.worldbank.org/en/impactevaluations/revisiting-difference-differences-parallel-trends-assumption-part-i-pre-trend"
- https://plato.stanford.edu/entries/francis-bacon/
- "Lean Language Reference, External Kernels. https://lean-lang.org/doc/reference/latest/External-Kernels/"
- Kuhn (1962), The Structure of Scientific Revolutions. See also Stanford Encyclopedia of Philosophy, Thomas Kuhn. https://plato.stanford.edu/entries/thomas-kuhn/
- Lakatos (1970), Falsification and the Methodology of Scientific Research Programmes. https://doi.org/10.1017/CBO9781139171434.009
- Stanford Encyclopedia of Philosophy, Imre Lakatos. https://plato.stanford.edu/entries/lakatos/
- Ioannidis (2005). Why Most Published Research Findings Are False. https://doi.org/10.1371/journal.pmed.0020124
- Carlson (1985), A double-blind test of astrology, table 2. https://doi.org/10.1038/318419a0
- Stanford Encyclopedia of Philosophy, Confirmation, introduction. https://plato.stanford.edu/entries/confirmation/
- OpenStax, Introduction to Philosophy (2022), chs. 2, 5, 7–9
- Popper, The Logic of Scientific Discovery (1959).
- Stanford Encyclopedia of Philosophy, Karl Popper. https://plato.stanford.edu/entries/popper/
---

# Evidence and Science

## Who This Is For

Your school wants to expand a promising programme. What would you ask first?

## What You Will Learn

Morning readers score higher. Choose groups and time periods to isolate the effect of reading.

## Prerequisites and estimated reading time

Philosophy 3. Estimated reading time: 12 minutes. [Arguments and Reasoning](02-arguments-and-reasoning.md)

## Opening

The school wants to make a voluntary morning reading session compulsory. Its reason? Readers score higher on average. The school paper asks you to check.

> **Stop and Think**: Would cancelling the sessions erase the gap? Tell two stories that fit the scores.

**What did you just discover?** Extra reading could help. Or keen readers volunteer and read more at home, scoring well anyway. In that story the two observations share a cause.

## Historical Context

Stories about high scorers leave someone out. In the Novum Organum (1620), Bacon proposed listing cases where an expected phenomenon was absent. A regular morning reader whose score stays flat challenges a guaranteed improvement. One case cannot measure the average benefit.

In *The Logic of Scientific Discovery* (English edition, 1959), Karl Popper proposed a test for distinguishing empirical science from other claims. Can you specify an observation that would clash with the theory? He called that possibility falsifiability.

That criterion is debated. A failed prediction could reflect a faulty idea or a broken instrument. To locate the error, list the other assumptions behind the test too (see “Karl Popper” in the Stanford Encyclopedia of Philosophy).

In Carlson’s 1985 double-blind test, neither the astrologers nor the experimenter knew whose code was whose. Keeping the key separate reduced the risk of hints. The astrologers matched birth charts to personality reports. Of 116 first choices, how many hits would random guessing among three give on average? The astrologers expected at least half. How many is that? Decide what would change your mind.

<details><summary>Check both expectations against the result</summary>

116 ÷ 3 gives about 38.67 and 116 ÷ 2 = 58. Table 2 prints 38.5 and 58.5. The 40 correct first choices did not significantly beat chance in the author’s test. Matching counts cannot tell you the correlation between zodiac sign and personality.

</details>

Astrology is a familiar example of pseudoscience. A testable claim still needs evidence. Specify what would count as support beforehand. Even a guess can be right.

## Core Concepts

> **Stop and Think**: Twenty people volunteer. Only ten can start now. The rest can start in four weeks. How would you use those weeks?

**What did you just discover?** Draw lots. Ten start, ten wait. Test both groups before week one and after week four. Compare changes and record withdrawals. Results may differ for nonvolunteers.

Our waitlist control group helps estimate change without morning reading. Random assignment balances starting differences on average. A single draw can still put more keen readers on one side.

**A hypothesis to test** With voluntary attendance, if both groups were improving equally fast, what would earlier tests show? Plot the two sets of averages.

For a source see David McKenzie (World Bank, 2020). Check whether both lines rose or fell by about the same amount over the same periods. Past parallel trends cannot guarantee future ones.

## Common Misconceptions

“An earlier event caused the later one.”

A ten-point lead both before and after reading could be mistaken for a gain if you see only the final scores.

Ten students arrive together. One free counter takes a minute each. Lin says the last must wait nine minutes whenever ten arrive together. Wei says it depends on the number of counters. Both fit today. All finish in ten minutes. Tomorrow two identical counters serve two per minute. The fifth pair starts after four. Which account survives?

A hundred posts say “Eighty percent support it.” [Trace the posts](../society/07-information-media-and-networks.md#how-do-several-messages-reduce-to-one-source) to the same hundred people at the playing field. Would another hundred posts add any students who stayed away?

## Examples for comparison

At a different follow-up, eight of ten readers improved, compared with twenty of forty others. That gives 8 ÷ 10 = 80% and 20 ÷ 40 = 50%. What if ten other readers were absent and all controls returned? Complete two possible records in [statistical judgment](../math/02-statistics-judgment.md#could-ten-missing-results-change-the-conclusion) before describing the whole group.

In [Evolution and Genetics](../nature/04-evolution-and-genetics.md), who survived? In [Self-Knowledge and Calibration](../life/01-self-knowledge-and-calibration.md), did you keep a record of your misses?

### Both groups improve. What can we infer?

Volunteers go from 70 to 78 on average, others from 60 to 66. Where did the paper get 12, 8 and 2? Without morning reading, what would volunteers score?

The final gap is 78 − 66 = 12 and the starting gap was 70 − 60 = 10. Readers gained 78 − 70 = 8 and the others 66 − 60 = 6. Their gains differ by 8 − 6 = 2. The gap also widened by 12 − 10 = 2.

Subtracting gains gives the difference-in-differences. Equal gains without it would give 70 + 6 = 76. Where did the extra two points come from? A teacher change for volunteers alone could explain both. Even with one teacher, how might volunteers differ? Before a [schoolwide change](09-comprehensive-review.md#a-result-that-could-change-either-sides-mind), [whose objections matter](06-ethics-and-values.md#how-can-you-tell-you-heard-the-objection)?

### Who is missing from the lunch figures?

The canteen reports a fall from ten minutes to six. Start the clock when a person joins the line and stop it when they collect a meal. Specifying a procedure someone else can repeat gives us an operational definition.

> **Stop and Think**: Yesterday both people got lunch in ten minutes. Today one got lunch in six minutes and one left after twelve without eating. How did the canteen get six? What would you record tomorrow?

**What did you just discover?** Only one person got lunch, in six minutes. Time in line averaged (6 + 12) ÷ 2 = 9 minutes. The number served fell from two to one. Record why people left and whether they got lunch.

People leave. You suspect a bottleneck. If another counter speeds up service, what might happen to the fraction served within ten minutes? Deriving a prediction from an explanation and testing it is the hypothetico-deductive method. Repeating can show variation but still miss everyone who leaves. Try the [unused path](../nature/02-complexity-and-emergence.md#different-rules-can-produce-the-same-line).

Suppose a larger share of people get lunch on time tomorrow. Did the extra counter help? Fewer arrivals could also produce that result. A successful prediction can leave rival explanations in play. Compare several lunch periods with similar crowds, menus and staffing, once with the counter open and once closed. If everyone gets lunch on time both days, can this measure still distinguish the two arrangements?

### When a prediction fails, what went wrong?

With the new counter the cafeteria promises everyone lunch within ten minutes. The entrance clock reads noon, the counter clock 12:12. Too late? Suppose the second clock stays four minutes fast and the first is accurate. How will the two-clock estimate compare with a single stopwatch next time?

<details><summary>Check the two clocks</summary>

When the counter shows 12:12, the actual time is 12:08. The first wait was eight minutes. If the offset holds, the two clocks should overstate the next wait by four minutes too. Have two people read the clocks simultaneously and ask a third person to time the wait with a stopwatch.

Suppose the stopwatch works, the endpoints are right and the next person waits twelve minutes. That is a counterexample to “everyone within ten minutes.” It leaves open whether the average wait fell. Compare the full sets of records before and after opening the counter.

</details>

Do scientists replace a theory at the first surprise? Kuhn used the term paradigm for shared examples and ways of solving problems. In normal science researchers often tackle puzzles with those tools. A single anomaly need not trigger a crisis. Persistent puzzles can erode confidence in the tools themselves.

Lakatos asked what a series of revisions achieves. He called a sequence of theories built around a shared core a research programme. Predicting unexpected new facts and getting some of them right counts as evidence of progress. An excuse for yesterday’s delay alone falls short. The clocks illustrate how to make a new prediction. One measurement cannot assess a whole research programme.

### How many reported discoveries are real?

Suppose we test 1,000 possible links and 100 are real. On average the test detects 80 of every 100 real links. It also flags 5 of every 100 absent links. Find the expected true hits and divide by the expected total flagged. What changes if 200 links are real instead?

<details><summary>Check the two sets of reports</summary>

Expect 80 true hits. Of 1,000 − 100 = 900 absent links, expect 9 × 5 = 45 false alarms. That gives 80 + 45 = 125 expected flags. The ratio of expected counts is 80 ÷ 125 = 64%.

Now expect 2 × 80 = 160 true hits and 8 × 5 = 40 false alarms among the other 1,000 − 200 = 800. We expect 160 + 40 = 200 flags. The ratio becomes 160 ÷ 200 = 80%. The starting mix changed. The test stayed the same.

</details>

In 2005 Ioannidis explored this kind of model. The probability of detecting a real link when it exists is called statistical power. The numbers are invented. We assume one test per link and keep every result. These figures cannot tell us how many published papers are wrong. If only attractive results get published, we also need to examine that selection process.

### What did the school survey prove?

A school has 500 students. A reporter asks 100 different students at the playing field about a longer lunch break. Eighty want one. The paper plans to say that 80% of the school wants a longer break.

> **Stop and Think**: How many would favor the change if everyone else agreed? What if everyone else opposed it? What headline would you write?

Start from first principles. Count only what the records establish. That leaves 500 − 100 = 400 people unheard. If all agree, 80 + 400 = 480 favor the change. If all oppose it, only the original 80 favor it. The reporter’s notes fit both cases.

**What did you just discover?** The notes support “80% of those surveyed at the field want a longer break.” To speak for the school, we need a reason to think those students represent the rest. The people asked form the sample.

An AI backs the headline with 80 ÷ 100 = 80%. How many of the students outside the sample would have to agree for the headline to be right by chance? Give another case where it fails.

<details><summary>Check two school lists</summary>

Schoolwide support of 80% requires 500 × 80% = 400 supporters. Subtract the 80 known to get 400 − 80 = 320 unseen supporters. Check it. 80 + 320 = 400 and 400 ÷ 500 = 80%. With no further support the share is 80 ÷ 500 = 16%. Both lists fit all 100 replies.

Try “80% of students surveyed at the field agree.” To estimate support across the school, first check whether students away from the field had a chance of being selected.

</details>

A proof assistant such as Lean lets you state assumptions and a conclusion in a language a machine can read. You then supply a proof. The Lean kernel checks whether the proof establishes the statement you entered under its rules. It cannot tell you what the other 400 students think.

Suppose the question says “Every integer has a positive square.” The proof covers only positive integers. What happens at zero? We have 0 × 0 = 0, enough to refute the original claim. Negative integers were also left out, yet two negative factors give a positive product. An omitted case needs checking before you call it a counterexample.

### Does a missing method make a headline false?

“Ten minutes of daily reading raises scores by eight marks,” says the school paper. Find the eight in the earlier figures. The reading group went from 70 to 78, yet the comparison group gained six too. Nothing there says how many minutes anyone read. Which words would you keep?

Try “This reading group averaged eight marks more than at the start.” Ask the reporter for the roster, actual reading times and test difficulty. An omitted method leaves you unable to check the claim from the article alone. Revisit it if the full record turns up.

### How many studies lie behind three stories?

“Coffee extends life.” Rewrite this headline given only an observed difference without random assignment. How many people? How large a difference?

Try “Lifespans differed between groups.” Check ages. Count three reports on one sample once. Does a new sample show the difference?

### Who was picked and who replied?

> **Stop and Think**: A headline says “80% of the class agrees.” Of 50 classmates invited, 10 replied and 8 agreed. Rewrite the headline.

Among respondents, 8 ÷ 10 = 80% agree. If all 40 who stayed silent disagree, only 8 ÷ 50 = 16% of the class agree.

**What did you just discover?** Write “8 of 10 respondents agree.” To describe the whole class, investigate the missing replies.

The paper randomly samples each class about extending lunch. It draws both supporters and opponents. If supporters reply at a higher rate, support is higher among respondents than among invitees. Randomly sample nonrespondents next.

## A Word from the Author

I circle the people in the headline and those in the records. If they differ, what justifies generalizing from one group to the other?

I want the earlier scores. Was there a gap before reading began?

## Practical Takeaways

Design a record for a voluntary activity. Include starting and final scores and missing tests. Name a prior difference the sheet still misses. Give a rival explanation. Ask a partner to make a separate prediction and check both another day. If both fail, inspect the record for omissions before revising the explanations.

## Summary & Next Steps

A prior gap complicates causal inference. If both accounts predict a gain, what could separate them?

**Recall**  If the reading group started ahead, what does its final lead tell you?

## Knowledge check

**Try a new case** People who take notes remember more in a survey. Should the school require everyone to take notes? Answer unaided, mark the least certain step, and write the missing premise between them.

<details><summary>Check and retry</summary>

More engaged readers might also take more notes. Randomly assign willing participants to take notes or read without taking notes. Use the same material and time. Test both groups several days later without notes. Even a higher score for note takers leaves the costs and freedom of choice to consider.

</details>

**Try again** Draw lots for two groups of ten. Give one follow-up question. Five note takers return and four answer correctly. All ten others return and six are right. What did the draw solve? If all twenty had taken the test that day, can you tell which group would have scored higher?

<details><summary>Check the second attempt</summary>

Random assignment balances starting groups in expectation. The returnees may differ if struggling readers stay away. Returnees score 4 ÷ 5 = 80% versus 6 ÷ 10 = 60%. Keep observed answers fixed. If all five absentees answered incorrectly, note takers would get 4 ÷ 10 = 40%. If all were right, (4 + 5) ÷ 10 = 90%. Either side could lead. With losses on both sides, count missing responses as right in one group and wrong in the other, then reverse to bound the gap.

</details>

**Thinking moves you practiced in this chapter**: Look for a factor that influences both participation and results.
