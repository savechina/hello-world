---
title: "Mathematics · Frontier & Expert Perspective"
path: math
lang: en
kind: frontier
as_of: "2026-12-27"
historical: false
sources:
  - "Deng et al. (2025), Does ChatGPT enhance student learning? https://www.sciencedirect.com/science/article/pii/S0360131524002380"
  - "Bastani et al., open full report https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/"
  - "math-ai-org, IMO2026P4.lean, MulanWins.move https://github.com/math-ai-org/IMO2026/blob/main/IMO2026P4.lean"
  - "IMO 2026, Problem 4 https://www.imo-official.org/problems/2026/"
  - "AlphaGeometry2 (2025), preprint. https://arxiv.org/abs/2502.03544"
  - "Bastani et al. (2025), Generative AI without guardrails can harm learning. https://pubmed.ncbi.nlm.nih.gov/40560616/"
  - "OECD (2023). PISA 2022 Assessment and Analytical Framework. DOI: 10.1787/dfe0bf9c-en"
  - "Pepin, B., Buchholtz, N., Salinas-Hernández, U. (2025). A Scoping Survey of ChatGPT in Mathematics Education. Digital Experiences in Mathematics Education, 11, 9-41. DOI: 10.1007/s40751-025-00172-1"
  - "Walkington, C. (2025). The implications of generative artificial intelligence for mathematics education. School Science and Mathematics. DOI: 10.1111/ssm.18356"
  - "Awang, L. A., Yusop, F. D., Danaee, M. (2025). Current practices and future direction of artificial intelligence in mathematics education: A systematic review. DOI: 10.29333/iejme/16006"
  - "AlphaProof, Olympiad-level formal mathematical reasoning with reinforcement learning (2025). https://www.nature.com/articles/s41586-025-09833-y"
  - "AlphaGeometry, Solving olympiad geometry without human demonstrations (2024). https://www.nature.com/articles/s41586-023-06747-5"
  - "FunSearch, Mathematical discoveries from program search with large language models (2024). https://www.nature.com/articles/s41586-023-06924-6"
  - "GNoME, Scaling deep learning for materials discovery, Nature 624 (2023). https://www.nature.com/articles/s41586-023-06735-9"
  - "Klowden & Tao (2026). arXiv:2603.26524"
  - "Bastounis et al. (2026). arXiv:2610.08144"
  - "Google DeepMind (2025). Gemini with Deep Think at the IMO. https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/"
---

# Mathematics · Frontier & Expert Perspective

As of December 2026, start with one question. When someone says a solution was correct, who did the work and who checked it? After the path, return with a blank sheet. Can you reconstruct the crucial step for someone else?

## Frontier Academic Questions

### Question 1: How far is AI mathematical reasoning from "really understanding"?

**Consensus boundary**: Google DeepMind reported that an advanced Gemini system reached the gold-medal standard on the 2025 International Mathematical Olympiad problems. Graders awarded 35 points out of 42. This result describes one system on one problem set. It does not test whether a student using it can solve a problem alone.

**Dispute boundary**: How much reasoning carries over when the conditions change? Change one assumption and ask the system to identify the first step that fails.

**Strongest arguments compared**:

- Strongest argument for: a difficult solution that survives independent checking supplies usable reasoning on that problem.
- Strongest argument against: the preprint by Bastounis and colleagues illustrates a translation risk. A checked statement can differ from the question originally asked.
- First check the statement, then the reasoning. Review a written argument step by step. A proof checker can verify a formal proof. You might use AI for a draft. Check it independently. Asking the same tool to endorse its draft would leave the work unchecked.

Revisit [the three lights](09-logic-argumentation.md#three-questions-decide-whether-an-argument-holds). Can checking three lamps settle a claim about the whole box? Look for a missing assumption in an AI proof. A gap in the reasoning leaves the conclusion open.

A classmate claims there are four books because each box holds two. You count three in the first box and one in the second. A program verifies that three plus one equals four. Which part of the original answer would you accept?

<details><summary>Check the equality</summary>

The total is right. Both 2 + 2 and 3 + 1 give four. The original argument got both box counts wrong. The program never checked “two in each box.” Compare the original question, the statement submitted for checking and the reasons actually used.

</details>

Try an argument with an opponent. In Problem 4 of the 2026 International Mathematical Olympiad one player cuts a paper triangle from a vertex straight to the opposite side, making two triangles. The opponent chooses which piece remains. If it lacks the target angle, play continues. Examine a single cut with a target of 40°.

Start with angles of 90°, 60° and 30°. Cut from the right-angle vertex to the opposite side. Put 40° beside the original 60° and 50° on the other side. List the three angles of each piece. Does this cut guarantee success this turn?

<details><summary>Check both pieces and the guarantee</summary>

The missing angles are $180°-40°-60°=80°$ and $180°-50°-30°=100°$. The opponent can keep the piece with angles of 50°, 30° and 100°. The cut fails to guarantee immediate success. Whether later cuts can win remains open here.

Compare the Lean formulation published by math-ai-org. After a cut, the move rule needs a reason for winning from the left piece and another for the right piece. Picking the favorable one yourself would erase the opponent’s choice. We checked one rule. We have not solved the full contest problem.

</details>

Make your own puzzle. In the contest the opponent chooses the starting triangle. This time you draw it, with no 40° angle. Can you cut it once so that either choice leaves a triangle with a 40° angle? Try a sketch. You can change the starting shape.

<details><summary>Check both pieces of your design</summary>

One way to give each piece a 40° angle is to start with 80°. Draw a triangle with angles 80°, 55° and 45°. Bisect the 80° angle and cut to the opposite side. The third angles are $180°-40°-55°=85°$ and $180°-40°-45°=95°$. Together they make 180°. Make another. Add 7° to the 55° angle. What must happen to the other angle? What if you add only 5°? Would the puzzle still satisfy the starting rule? Write down and check all three angles. Could you count on getting an 80° angle if the opponent drew the triangle?

</details>

<span id="one-cut">Once you have one successful cut, what must every cut that guarantees this round have in common?</span> Keep the same rules. No original angle is 40°. Make one straight cut from a vertex to any interior point of the opposite side. Whichever piece your opponent keeps must have a 40° angle. Guess a necessary condition and try to break it.

![Cut from A to D between B and C. At A and D the left piece has angles x and p, the right piece y and q.](../../images/triangle-cut.svg)

Call the cut AD. Label the angles at A with x and y and those at D with p and q. Suppose the left angle at D is 40°. What would that leave for the three angles of the right piece? You can make progress without finding each angle.

<details><summary>Account for every possible place along the cut</summary>

At D the angles p and q together make a straight angle. If p is 40°, q is 180° − 40° = 140°. The angles of the piece on the right sum to 180°, so its other two angles add to 180° − 140° = 40°. Both are positive, so each is less than 40°. Your opponent can keep this piece and deny you a win this round. If q is 40°, swap left and right.

What positions remain? The cut leaves B and C unchanged. Neither angle was 40° to start with. Each piece must therefore get its 40° at A. Both x and y must be 40°. Before the cut, the angle at A must have been 40° + 40° = 80°, and the cut must bisect it.

Check the reverse direction. Bisect an 80° angle of any allowed starting triangle and each piece gets 40° at A. That suffices. So even a different cut cannot guarantee success on the first turn with the original 90°, 60°, 30° triangle. How much more does that tell you than seeing one cut fail?

</details>

Change the target to 90°. The starting triangle still cannot contain the target. Rewrite the argument a sentence at a time. Which step breaks? Draw a triangle and cut it so that your opponent cannot avoid the target.

<details><summary>Check the positions again with the new target</summary>

If the angle just left of D is 90°, the one on the right is 180° − 90° = 90° too. That gives both pieces the target. Take an equilateral triangle with three 60° angles. Bisect the top angle to give each piece 30°. Both angles at D are 180° − 60° − 30° = 90°.

</details>

Now set the target to 35°. Give a friend two triangles, one that allows a guaranteed first-turn win and one that never does. Put your reasons on the back. If your friend claims both work, ask to see both pieces of each.

<details><summary>Compare one pair of puzzles</summary>

I drew a triangle with angles of 70°, 60° and 50° and another with three 60° angles. Bisecting 70° gives both pieces 35°. In the second triangle, cutting 35° from any vertex leaves only 60° − 35° = 25° on the other side. Try putting 35° at D. The other piece gets 145° at D and two angles sharing 35°, both smaller than 35°. The same equilateral triangle that worked in the last puzzle fails here.

</details>

### Question 2: Will generative AI in the classroom raise or weaken students' math learning?

<span id="two-sheets">Which score sheet tells us how students fared on their own?</span> Bastani and colleagues ran a mathematics trial involving nearly a thousand students at one high school in Turkey. The school assigned students randomly to regular classes. Researchers then randomised classes to groups, allowing for timetables and limited laptops. The main analysis excluded honours classes, where placement worked differently.

Two groups used different GPT tools during practice. The control group used neither. All three groups sat the exam without the tools. Write one sentence for the school paper. By what percentage did the GPT Base group trail the control group when working alone?

In [Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/#t01), scores run from 0 to 1. Researchers estimate that GPT Base scored about 0.054 below controls on the exam. The control means were 0.284 for practice and 0.321 for the exam. Circle your denominator and say why you chose it.

<details><summary>Check the gap against its starting point</summary>

We are comparing unaided exams. Dividing 0.054 ÷ 0.321 ≈ 0.168 gives about 17%. We can also calculate 0.054 ÷ 0.284 ≈ 0.190, but that compares an exam gap with a practice score. On a scale from 0 to 100, the exam gap amounts to 0.054 × 100 = 5.4 marks.

**Consensus boundary**: Both GPT groups outscored the control group on average during practice. With the tools removed, the GPT Base group scored about 17% below the control group that had no access. This is a relative difference between groups. It does not mean each learner lost 17 marks.

Try a hypothetical control mean of 60 marks. A 17% gap means $60×0.17=10.2$ fewer marks, giving $60-10.2=49.8$. These scores only illustrate the arithmetic.

</details>

**Dispute boundary**: GPT Tutor encouraged students to try steps themselves. With the tool removed, the difference between this group and the control group was not statistically significant. That does not establish identical outcomes or tell us what students remembered months later.

**Strongest arguments compared**:

- A tool can help students finish the current exercise. To check learning, see whether they can reconstruct the steps after the hints disappear.
- Deng and colleagues reviewed 69 studies, pooling 62 studies across subjects. They reported average gains in academic performance, feelings and motivation, and higher-order thinking tendencies. Here the last measure includes how students view their own reasoning and problem solving. If you report feeling capable, can you also solve a fresh problem with the book closed?
- Check which subjects the review covered. Walkington notes how few studies addressed mathematics. In the review’s subject breakdown, only 3 of the 69 fall under mathematics and statistics. The pooled result cannot answer how these students did on a mathematics exam without the tool.

Use [the modelling checklist](11-functions-modeling.md#writing-down-the-assumptions-is-part-of-the-model) to read a learning report. Were hints available both in practice and on the test? If conditions changed, measure unaided performance separately.

Pepin and colleagues describe using ChatGPT for lesson and assessment design, alongside risks of errors and overreliance. Awang and colleagues review uses of AI including automated feedback. When a report says students used a tool, ask what they did. Adapting a problem, checking the first step and copying a solution do not measure the same skill.

### Question 3: In the AI era, what should math literacy actually measure?

**Consensus boundary**: The OECD PISA 2022 mathematics framework covers induction, which suggests patterns from cases, and deduction, which draws conclusions from premises. It connects reasoning with formulating a real problem mathematically, employing mathematics and interpreting and evaluating the result in context. An assessment framework cannot tell us which teaching method works best.

**Dispute boundary**: If the only answer you collect is a fare, how can you tell how it was obtained? What should a reader show if a tool does the arithmetic? Two people give the same total. One can estimate without a tool. The other spots a missed charge. How much credit would you give each skill, and why?

**Strongest arguments compared**:

- With a tool, you can ask whether the reader understood the fare rule and spotted missing charges.
- Without a tool, you can separately test estimation and the ability to spot a misplaced decimal point.
- Keep both records. Even a correct fare can hide a mistake about which kilometres the starting fee covers.

Use the [ten-kilometre fare](11-functions-modeling.md#opening) to make a prediction. Under the same pricing rule, how much should eight kilometres cost? Write the calculation before checking a hypothetical bill of 30.50 dollars for eight kilometres. How large is the difference? Which extra charges would you check?

<details><summary>Check the eight-kilometre fare</summary>

The first 13 dollars cover three kilometres. That leaves 8 − 3 = 5 kilometres. At 2.5 dollars each, they cost 5 × 2.5 = 12.5 dollars. The predicted fare is 13 + 12.5 = 25.5 dollars. The bill exceeds it by 30.5 − 25.5 = 5 dollars. Check the itemised charges for waiting time or a late-night fee.

</details>

## Industry & Practice Progress

For Question 1, compare human grading of olympiad solutions with AlphaProof’s use of Lean to check formal proofs. For the latter, translate the formal statement back into ordinary language and compare each assumption with the original problem.

For Question 2, make two cards about the runner who rested for twenty seconds. One shows a solution. The other asks “Which interval did you use?” Take the cards away and ask for the first step on a fresh problem. If one person sees the solution before the hint, the first trial can affect the second.

<a id="print-order"></a>

Put both cards away. The school magazine printed 240 sheets in 20 minutes yesterday, including a four-minute stop to reload paper. Tomorrow you have the same press for just 16 minutes. Can you promise 185 sheets? Each sheet takes the same running time on both days. The press stops only between sheets. Finishing the last sheet exactly on time counts. Write one sentence for the person accepting orders and leave a line of arithmetic.

<details><summary>Read the scheduling assistant’s suggestion after writing</summary>

Here is a simulated reply. “Yesterday we averaged 12 sheets per minute. In 16 minutes we can print 192 sheets. Take the order.” Circle what holds up. Which new record might change your mind? Give your classmate a condition to check before accepting.

</details>

<details><summary>Check two schedules and the condition for accepting</summary>

Yesterday the overall average was 12 sheets per minute. The press ran for 20 − 4 = 16 minutes, printing 240 ÷ 16 = 15 sheets per running minute. A three-minute stop tomorrow leaves time for 13 × 15 = 195 sheets. Four minutes leaves only 12 × 15 = 180. Both schedules fit what we know.

Each sheet takes 60 ÷ 15 = 4 seconds. Reserve 185 × 4 = 740 seconds. The 16 minutes give you 960 seconds. Subtract 740 to get 220 seconds, or 3 minutes 40 seconds. Your note might say “Accept only if you can keep total downtime to at most 3 minutes 40 seconds.” Even one second over leaves the last sheet unfinished.

Tomorrow shorten the booking by one minute. Put your first note away and write a new one for another classmate. Compare your first steps. Which interval did you use?

</details>

For Question 3, keep the fare rule and calculation on one sheet. On another, list what you would check after spotting the discrepancy. This separates arithmetic errors from uncertainty about what the fare covers.

<span id="geometry-sheet">Can you add two columns on the same score sheet?</span> The original paper reports that AlphaGeometry solved 25 of 30 Olympiad geometry tasks. A preprint on its successor AlphaGeometry2 gives two columns of results. Read across the row for the full system. On the left you see 42/50, on the right 30/30. Can the school paper run “72 solved out of 80 different tasks”? What would you ask the test makers for first?

<details><summary>Compare the two lists</summary>

Ask for the task numbers. The note to [Table 4](https://arxiv.org/pdf/2502.03544v3#page=15) says that all 30 on the right belong to the 50 on the left. Adding the columns counts those 30 twice. To compare the two systems on those 30 tasks, read 25 and 30 down the same column. A claim about algebra needs separate evidence.

</details>

One more wrinkle. According to [Section 7](https://arxiv.org/pdf/2502.03544v3#page=13), there were 45 geometry problems at the International Mathematical Olympiad from 2000 to 2024. When the team rewrote them for a computer, a few became two tasks each. The others took one task each, making 50 tasks in all. The full system solved 42.

Our paper wants to count original problems. Give a problem one tick only if **all** its tasks were solved. Keep the figure covered. Using only 45, 50 and 42, how few ticks could you have? How many at most? Draw two score sheets to make your case.

<details><summary>Try two arrangements on strips of paper</summary>

Each split adds one task. That gives 50 − 45 = 5 split problems and 45 − 5 = 40 others. Make 5 strips with two boxes each and 40 with one box each. Leave 50 − 42 = 8 boxes empty.

Put one empty box on each of 8 single strips. That leaves 45 − 8 = 37 ticks. One empty box can cost at most one tick, so we cannot get fewer. Put all the empty boxes on 4 double strips. That gives 45 − 4 = 41 ticks. No strip can hold more than two empty boxes, so we need at least 8 ÷ 2 = 4 strips.

If you could tell a friend just one more count to pin down the answer within this range, what could you count besides the ticks themselves?

</details>

Now consult [Figure 8 on page 14](https://arxiv.org/pdf/2502.03544v3#page=14). Read the lower key on the right for the second system. A square with a diagonal represents a problem split into two tasks. Count for yourself and write a caption that states your rule.

<details><summary>Check the key and your caption</summary>

Read the black symbols. Both D and a check mark count as solved. Leave two attempted but unsolved tasks and six unattempted tasks blank. Both halves of all 5 divided squares have symbols. The 8 blanks fall on 8 separate problems. Under our paper’s rule, 37 of the 45 original problems had all their tasks solved. We have not assigned competition marks.

You could report just the number of double strips with both boxes empty. When we subtract a strip for each of 8 blanks, we subtract one too many for every completely empty double. Add one back for each. Make a sheet with exactly 39 ticks and have a friend check it with this rule.

</details>

FunSearch uses a scoring program to compare candidate programs on selected inputs. Try building your own test. A program should double any nonnegative integer, but the scorer tests only 0 and 1. Can you write a rule that passes both tests and fails on a new input? Put the new test on a separate sheet first.

<details><summary>Add one test for the rule</summary>

Multiply the input by itself, then double the result. Both 0 and 1 stay the same when squared. Try 3. Doubling gives 3 × 2 = 6, but this rule gives 3 × 3 × 2 = 18. If the scorer adds 3 as its only new test, can you invent a rule that still fools it?

</details>

In materials research GNoME predicts the stability of crystal structures. A computational candidate still needs a separate check for experimental synthesis. For your own result, what can you check on paper and what would take a real test?

## How Experts Learn & Judge

**Methods**: Estimate the size of the result first. If the numbers differ widely, check the units, inputs and calculation. Your estimate may be wrong too. Cover the solution and try deriving the relationship again. Try a new tool on a case you can check independently.

**Habits**:

- When reading a conclusion, look for the source first.
- After using a model, go back and check its assumptions.
- Record the cases where your own judgment was wrong.

**Signals**: Pause to check when you notice any of the following.

1. The conclusion rests on a single source.
2. There are no intermediate steps to check.
3. Scores are high on familiar tasks, yet the original answer is repeated after a condition changes.
4. The data come from a period when the relevant conditions differed.

An old fare table still works for practising multiplication. Before using it to predict today’s bill, check whether the starting fare and mileage rules have changed.

In a preprint Klowden and Tao advocate keeping AI development and use centered on people. This is a value judgment. Make a choice for your own goal. If you need to solve a variation alone tomorrow, which step will you keep for yourself today?

## Sources

- [2026 International Mathematical Olympiad, Problem 4](https://www.imo-official.org/problems/2026/)
- [math-ai-org, Problem 4 in Lean, see MulanWins](https://github.com/math-ai-org/IMO2026/blob/main/IMO2026P4.lean)
- [Deng et al., systematic review and meta-analysis](https://www.sciencedirect.com/science/article/pii/S0360131524002380)
- [Bastani et al., trial results including the unaided exam](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/)
- [AlphaGeometry2 (2025), preprint](https://arxiv.org/abs/2502.03544)
- [Bastani et al., 2025 high school mathematics trial](https://pubmed.ncbi.nlm.nih.gov/40560616/)
- OECD (2023). *PISA 2022 Assessment and Analytical Framework*.
  DOI: [10.1787/dfe0bf9c-en](https://doi.org/10.1787/dfe0bf9c-en)
- Pepin, B., Buchholtz, N., Salinas-Hernández, U. (2025).
  *A Scoping Survey of ChatGPT in Mathematics Education*.
  DOI: [10.1007/s40751-025-00172-1](https://doi.org/10.1007/s40751-025-00172-1)
- Walkington, C. (2025).
  *The implications of generative artificial intelligence for mathematics education*.
  DOI: [10.1111/ssm.18356](https://doi.org/10.1111/ssm.18356)
- Awang, L. A., Yusop, F. D., Danaee, M. (2025).
  *Current practices and future direction of artificial intelligence in mathematics education: A systematic review*.
  DOI: [10.29333/iejme/16006](https://doi.org/10.29333/iejme/16006)
- [AlphaProof, Olympiad-level formal mathematical reasoning with reinforcement learning (2025)](https://www.nature.com/articles/s41586-025-09833-y)
- [AlphaGeometry, Solving olympiad geometry without human demonstrations (2024)](https://www.nature.com/articles/s41586-023-06747-5)
- [FunSearch, Mathematical discoveries from program search with large language models (2024)](https://www.nature.com/articles/s41586-023-06924-6)
- [GNoME, Scaling deep learning for materials discovery, Nature 624 (2023)](https://www.nature.com/articles/s41586-023-06735-9)
- Klowden & Tao (2026).
  arXiv: [2603.26524](https://arxiv.org/abs/2603.26524)
- Bastounis et al. (2026).
  arXiv: [2610.08144](https://arxiv.org/abs/2610.08144)
- [Google DeepMind, 2025 Olympiad report](https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/)

Back to the main entry, see [Introduction](../introduction.md).
To see the progress and checkpoints for this path, see [Learning path](../learning_path.md).
