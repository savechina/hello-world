---
title: "Math Path Comprehensive Self-Check: Seeing the World Anew"
path: math
lang: en
difficulty: advanced
order: 14
prerequisites:
  - "02-statistics-judgment.md"
  - "04-logarithms.md"
  - "08-rotation-projection.md"
  - "13-calculus-accumulation.md"
estimated_read_minutes: 19
concepts:
  - math-worldview-synthesis
assessment_points:
  - math-path-mastery
models:
  - probabilistic-thinking
  - compounding
  - first-principles
  - marginal-thinking
values:
  - rationality
  - curiosity
  - integrity
  - long-termism
self_check: true
misconceptions:
  - "Finishing the formulas means mastering math"
  - "Math is only useful in exams"
sources:
  - "Bastani et al., PNAS 122 (2025), e2422633122. https://doi.org/10.1073/pnas.2422633122"
  - "Roediger and Karpicke, Test-enhanced learning (2006). https://pubmed.ncbi.nlm.nih.gov/16507066/"
  - "Kent State, Pólya process strategy. https://literacy.kent.edu/eureka/strategies/PolyaProcessStrategy.pdf"
  - "Donella Meadows Project, Systems Thinking Resources. https://donellameadows.org/systems-thinking-resources/"
  - "Clinton-Lisell and Litzinger, 2024. Frontiers in Psychology 15:1428732. https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2024.1428732/full"
  - "Steven Strogatz, author bibliography. https://www.stevenstrogatz.com/books"
  - "MacTutor, Blaise Pascal. https://mathshistory.st-andrews.ac.uk/Biographies/Pascal/"
  - "Stanford Encyclopedia of Philosophy, Aristotle's Logic. https://plato.stanford.edu/entries/aristotle-logic/"
  - "Strogatz, Infinite Powers (2019)"
  - "Meadows, Thinking in Systems (2008)"
  - "Polya, How to Solve It (1945)"
---

# Math Path Comprehensive Self-Check: Seeing the World Anew

## Who this is for

Two trips, two kilometers each, ten minutes each. A report says the buses must have reached the finish at the same speed. Would you sign it? You have the tools from the first thirteen chapters. This time you decide which ones to use.

## What you will learn

Connect the thirteen chapters and check one attempt against three criteria.

- Show how each chapter helps you describe the world honestly.
- Explain a claim, derive it and find a new example.
- Trace a gap to an earlier chapter and try a different problem.
- Put probability, growth, logic, functions, rates and accumulation to work on an everyday judgment.

## Prerequisites

- Review as needed. [Statistics](02-statistics-judgment.md), [Logarithms](04-logarithms.md), [Projection](08-rotation-projection.md), [Accumulation](13-calculus-accumulation.md)
- Estimated reading time: 19 minutes
- Path position: chapter 14 in the math path, the closing comprehensive review.

Take a blank sheet. Beside a formula you want to recover, leave room for your assumptions, your reasons and a check.

> Recall Chapter 1. Why did it matter whether you replaced each ticket after drawing it? Put that question on your sheet too.

## Opening

You remember how to divide two kilometers by ten minutes. Is the log enough to judge the report? Write the quantities you want to use and label their units.

> **Stop and Think**: Close your notes and take three minutes. Write a question each of the thirteen chapters can answer. Which ones could help you check this report? How would you connect them?

If you wrote “derivative” and “integral,” cover those two words. Can you still ask a question? Which entry gives the distance for the whole trip? At what instant do you want the speed? These questions give you a start even if a term escapes you.

**What did you just discover?** You might lack a name for an idea or know the name but have no idea which numbers to use. Circle one uncertainty. Try a small problem later to see which difficulty you face.

## Historical context

In ancient Greece Aristotle studied when a conclusion must follow from two premises. In 1654 Pascal and Fermat exchanged letters about dividing stakes when a game stops early. That exchange is an established fact documented in the MacTutor history archive at St Andrews. A question about fair division led to a question about probability.

Here you meet probability first so you can reuse a ticket draw when you need a counterexample. Think back to the history of calculus in Steven Strogatz’s *Infinite Powers*. Questions about area long preceded precise modern accounts of limits. You too can begin with a table, guess and then ask what would justify the guess.

## Core concepts

Compare your sheet with these four groups of questions. If yours run in a different order, follow your own chain and check the reasons between steps.

**Chapters 1–4.** Use the draw rule to calculate a chance, then check the observed fraction and its variation. Return each ticket, mix well and give every ticket the same chance. With enough independent repeats the fraction is likely to be close to the probability. If tickets are added, are we adding a fixed number or multiplying by a fixed factor? Under repeated doubling a logarithm can work back from a growth factor to the number of rounds.

**Chapters 5–8.** Read the diameter of a wheel from a scale drawing. Use two sides of a right triangle to find the third. A radius gives the circumference. If you only have a photograph, check whether the projection flattened the circle.

**Chapters 9–11.** One pair of trips that fits the record but has different final speeds refutes “must.” If you model distance with a quadratic, compare the graph with the equation. Why choose a quadratic, and over what times can you use it?

**Chapters 12–13.** Given distance as a function of time, find the speed where the function is differentiable. Given continuous speed over a trip, add up the distance traveled.

That is what I mean by describing the world honestly. Label a guess about the model. If you can calculate an average, record it. Before giving a speed at the finish, list the extra conditions you need.

Try this on learning itself. Some people prefer pictures, others spoken explanations. If both groups benefit from a diagram on the same geometry problem, does that support the hypothesis that matching each group’s preference works best?

Compare both methods within each group. If both groups learn more from a diagram, perhaps the diagram suits the task. A 2024 analysis of 21 studies found a small average benefit from matching. The authors also checked 42 outcome measures. Only 11 showed a crossover favoring at least two preferences, as when those who prefer diagrams learn more from diagrams and those who prefer listening learn more from speech. Study quality was also a concern. The authors found insufficient grounds for widespread matching.

## Common misconceptions

**Misconception one: Finishing the formulas means mastering math.**

Keep Chapter 12 closed. Three displays start timing together. After $t$ seconds, A reads $t^2$, B reads $t^2+7$, and C reads $t^2+t-6$. At six seconds which two agree? Which two increase at the same rate? Derive your answer from readings a short time apart. At what step must the interval be nonzero?

<details><summary>Check both comparisons at six seconds</summary>

The readings are 36, 43 and 36. In another 0.1 seconds A gains $6.1^2-36=1.21$. The extra 7 on B cancels in the subtraction. B gains 1.21 too. On C the term $t-6$ goes from zero to 0.1, so C gains 1.31. Divide by 0.1. The average rates are 12.1, 12.1 and 13.1 per second.

Replace 0.1 by a nonzero $h$. A gains $(6+h)^2-36=12h+h^2$. Divide by $h$ to get $12+h$. Setting the interval to zero first would mean dividing by zero. B still matches A. C gains an extra $h$, adding 1 to the quotient. Let $h$ approach zero from either side. The three rates are 12, 12 and 13 per second.

A and C agree in value. A and B agree in rate. Working from first principles, the definition of rate lets us separate these comparisons. Can you design a fourth rule that differs from A in both value and rate at six seconds?

</details>

**Misconception two: Math is only useful in exams.**

In *Thinking in Systems*, Donella Meadows distinguishes a stock from flows into and out of it. How many sheets are in the cupboard? How many did the class use yesterday? How likely is a shortage next week? With only one day on record, check for upcoming exams. Probabilistic thinking asks how likely a shortage is and which past records are relevant to that estimate.

If savings buy reusable tools that save still more paper, look for the reinvestment behind [compounding](../mental_models.md#compounding-compounding-and-accumulation). To ask how much paper one extra copy will use, try [marginal thinking](../mental_models.md#marginal-thinking-marginal-thinking).

## Examples

A starts at 10 and adds 5 each round. B starts at 1 and doubles. “Doubling eventually grows fast” may sound familiar, but the log asks for the first round when B leads. Would the answer stand if B could never exceed 20? Predict before calculating.

<details><summary>Check the first round in the lead</summary>

Starting at round zero, A has 10, 15, 20, 25, 30, 35, 40. B has 1, 2, 4, 8, 16, 32, 64. B trails through round five and first leads in round six.

With the cap, B reaches 16 at round four and at most 20 in round five. A already has 35 and keeps growing. Checking only rounds five and six would leave earlier rounds unexamined. The two rows rule out an earlier lead.

</details>

George Pólya’s *How to Solve It* offers four steps. Understand the problem, make a plan, carry it out and look back. In our example the word “first” makes the earlier rounds matter. Can you leave yourself a check like that?

Why close the book? In 2006 Roediger and Karpicke had students read passages and either recall or reread them. After five minutes the repeated readers recalled more. After two days or a week those who practiced recall remembered more. This later benefit is often called the testing effect. Remembering a passage and deriving a new result need separate checks.

With AI too, check [which score sheet](frontier.md#two-sheets) you have. In a Turkish high school study reported in 2025, Bastani and colleagues randomly assigned practice conditions by class and excluded honours classes from the main analysis. Both a basic chatbot group and a group with a tutor designed to give hints outperformed controls during practice. On the following unaided exam the basic chat group did worse than controls and the tutor group showed no clear advantage. What about a month later, or with different tools?

> **Stop and Think**: Back to the buses. Both go two kilometers along a straight road in the same direction in ten minutes. Must their speeds agree as they approach the finish? Write two logs another person can check.

<details><summary>Check one log with two stretches</summary>

In a simple model A travels steadily at 200 meters per minute. B waits five minutes and travels steadily at 400 meters per minute for the next five. A covers $200×10=2{,}000$ meters and B covers $0×5+400×5=2{,}000$ meters. B approaches the finish twice as fast as A.

</details>

**What did you just discover?** Distance divided by duration gives average speed. Speeds near the finish can differ. To estimate one of them, time shorter and shorter final stretches. Remember the ruler that read only whole meters in Chapter 12. Check the precision too.

Add a constraint. A real bus cannot jump from rest to high speed. Let B start from rest and gain speed at a constant rate over ten minutes. How could B cover exactly two kilometers? Draw the graph and compare with A traveling at constant speed.

<details><summary>Check a trip with steady acceleration</summary>

Draw a triangle ten minutes wide and 400 meters per minute high. Its area is $10×400÷2=2{,}000$ meters. B accelerates uniformly from rest to 400 meters per minute. It averages 200 but still finishes faster than A. To find out what the buses actually did, check the records.

</details>

## Author's note

When I forget the formula, I sketch two tanks with different starting volumes and give them the same net flow curve. If I get the same final volume, I know which step to revisit. Try keeping a check like this for the step you tend to forget.

I also leave a line on the report for a question I still cannot answer. I can refute “they must finish at the same speed.” I cannot tell which actual bus, if either, was faster.

## Practical takeaways

Write a record someone else can check. Pick a real question, perhaps the first day you will need an extra pack of paper. Write a prediction with units, constraints and the records you plan to check. Try two calculations and mark the step you trust least.

<a id="last-minute"></a>Back to the buses. One log shows 200 meters each in the last minute. Does B’s speed triangle from rest still fit? Calculate its last minute first.

Save your first attempt before asking AI to check. Or inspect this simulated reply. “Each bus went 200 meters in the last minute, so they had the same speed at the finish.” Write a log that could disprove it. What did the extra measurement settle, and what is still missing? When would you check distance again?

<details><summary>Check the reply against the last minute</summary>

In the triangle B gains $400÷10=40$ meters per minute each minute. At minute nine its speed is $40×9=360$ meters per minute. It covers $(360+400)÷2×1=380$ meters in the final minute. This fits the ten-minute total but fails the new check.

A stays at 200 meters per minute. In the final minute B accelerates steadily from 100 to 300. Its average is $(100+300)÷2=200$ meters per minute. Each bus covers 200 meters but B finishes faster. In the first nine minutes let A keep its pace while B slows steadily from 300 to 100 meters per minute. Each covers $200×9=1{,}800$ meters, so both trips fit the original report. A shorter interval still leaves the motion inside it open. Compare your log with this one. What reading would distinguish them?

</details>

<details><summary>Try one more reading</summary>

Try one extra reading. Compare B, slowing down and speeding back up in the example above, with A at constant speed. Who leads at nine and a half minutes?

In the first half of the last minute A covers $200×0.5=100$ meters. B speeds up from 100 to 200 meters per minute and covers only $(100+200)÷2×0.5=75$ meters. A leads by 25 meters. A distance reading then would distinguish these two trips. Can you draw a different speed curve that also fits all readings?

</details>

<details><summary>Can the finish speed change again?</summary>

Keep B’s first 9½ minutes. That leaves $200-75=125$ meters. Raise its speed steadily from 200 to 300, then back to 200, a quarter minute each way. Both average 250 meters per minute, giving $250×0.5=125$ meters. B matches A’s final speed. How could you change the speed halfway through that last half minute so B finishes slower than A?

<details><summary>Choose a finish speed and work backward</summary>

I want B to finish at 100 meters per minute. Try raising the middle speed from 300 to 350. The two distances are $(200+350)÷2×0.25=68.75$ and $(350+100)÷2×0.25=56.25$ meters. They still add up to 125. Why does cutting 100 from the finish take only 50 more in the middle?

Label the speeds 200 at the start, $m$ in the middle and $v$ at the finish, all in meters per minute. Each segment of the graph is straight. Add its two speeds, divide by 2 and multiply by a quarter minute. The two distances give $(200+m)/8+(m+v)/8=125$. The middle speed counts twice.

Multiply by 8 for $200+2m+v=1000$. Subtract 200 for $2m+v=800$. To set the middle speed, subtract the requested finish speed from 800 and halve the result. A request for 900 gives $m=-50$. Speed cannot be negative, so these two segments cannot do it.

Choose a new finish speed. Cover the middle number on your graph. Ask a friend to recover it and check both distances. Would your recipe still work if you moved the join so the two segments lasted different lengths of time?

<details><summary>Move the join to 0.1 minutes</summary>

Split the half minute into 0.1 and 0.4 minutes. Keep 200, 350 and 100. The segments cover $275×0.1=27.5$ and $225×0.4=90$ meters, totaling 117.5. The faster part got shorter. Try 200, 300 and 200 again. Both averages are 250 and the distance stays 125 wherever you place the join. What would testing only this case miss?

</details>

</details>

</details>

## Summary and next steps

Return to the first problem you missed. Did you overlook a condition, pick the wrong model or make an arithmetic slip? A few days later, change the numbers and see which steps still work.

Compare the forecast with what happened. If you never used the extra paper, check planned against actual use. Revise one assumption and set a date to look again.

## Connections across paths

In the [Philosophy review](../philosophy/09-comprehensive-review.md), does faster reading imply better comprehension? In the [Nature review](../nature/09-comprehensive-review.md), check observation time before interpreting a drop in butterfly sightings.

Use [Systems and Feedback](../nature/01-systems-and-feedback.md) to check a water balance. Which quantities were measured and which were inferred? Try [Learning From Experience](../life/04-learning-from-experience.md). Separate the observed result, your explanation and the next test.

## Path Practice Project

| Field | Content |
|---|---|
| Where it fits | Work-outward · [Full brief](../independent_capability.md#path-practice-project-brief-math) |
| Goal | Teach the hardest step in “Reinvent It Yourself.” |
| Deliverable | One page of your own reasoning with units, plus a comparison with a known proof or an AI draft. |
| Success criteria | Rebuild it without notes. Identify the likeliest mistake. Can you start from a different value? |
| Feedback source | Ask a peer to challenge one step, or check by another method. Substitution may expose a counterexample. Several successes still leave the general case to prove. |

## Comprehensive review

The arrows show reading order. Pick a gap on your sheet. Can you give a reason for the arrow between two chapters? Some may be neighbors only in the book. Draw a connection you find more useful.

```mermaid
flowchart LR
    A["01 Probability Intuition<br/>Frequency and uncertainty"] --> B["02 Statistical Judgment<br/>Averages and base rates"]
    B --> C["03 Exponential Growth<br/>Linear vs exponential"]
    C --> D["04 Logarithms<br/>Working back from growth"]
    D --> E["05 Similar Triangles<br/>Proportion and scale"]
    E --> F["06 Pythagorean Theorem<br/>Distances and side lengths"]
    F --> G["07 Circles<br/>Pi, arc, and sector"]
    G --> H["08 Rotation and Projection<br/>Turning to see the world"]
    H --> I["09 Logic and Argument<br/>Proof and counterexample"]
    I --> J["10 Quadratics<br/>Three faces of squared relations"]
    J --> K["11 Functions and Modeling<br/>Domain and assumptions"]
    K --> L["12 Calculus: Rates<br/>Derivative and tangent"]
    L --> M["13 Calculus: Accumulation<br/>Integral and fundamental theorem"]
```

### Three criteria for mastery

After each chapter, measure yourself with the same three rulers. The standard is the same, so the comparisons are fair.

1. Without notes, explain the core concept in your own words.
2. Derive the key formula from scratch.
3. Give a new example that the book did not cover.

Pass all three, and you have mastered it. Fail one, and go back to patch that one. Do not skip past it.

Use “mastered” for this attempt at this task. In a logic problem without a formula, trace the conclusion back to its premises and name the condition used at each step. A few days later, try an unfamiliar problem and record that result separately.

### Remediation route

Mark the first step you cannot justify. Use the table to find a worked example, cover its solution and try it again before returning to the question.

| Stuck point | Return to | What to revisit |
|---|---|---|
| Cannot explain probability and statistics | [Probability](01-probability-intuition.md) → [Statistics](02-statistics-judgment.md) | Independent events, spread, base rates |
| Cannot compute growth and scale | [Exponential Growth](03-exponential-growth.md) → [Logarithms](04-logarithms.md) | Linear vs exponential, logarithm for working back |
| Cannot see relations in geometric shapes | [Similarity](05-similar-triangles.md) → [Pythagorean Theorem](06-pythagorean-theorem.md) → [Circles](07-circles.md) | Proportion, Pythagorean theorem, circles and arcs |
| Cannot draw rotations or orthographic views | [Rotation and Projection](08-rotation-projection.md) | Three elements of rotation, view alignment |
| Cannot tell quadratic equations from parabolas | [Quadratics](10-quadratic-families.md) | Radicals, discriminant, vertex and axis of symmetry |
| Cannot see holes in an argument | [Logic and Argument](09-logic-argumentation.md) | Premises and conclusion, building counterexamples |
| Cannot state the boundaries of a model | [Functions and Modeling](11-functions-modeling.md) | Domain and key assumptions |
| Can only apply the derivative as a formula | [Functions and Modeling](11-functions-modeling.md) → [Finding a Rate](12-calculus-rates.md) | Limit definition and tangent slope |
| Cannot connect integral and derivative | [Finding a Rate](12-calculus-rates.md) → [Finding a Total](13-calculus-accumulation.md) | Summing strips and the fundamental theorem |

Keep your earlier attempt and circle the first difference from the example. You might have subtracted two readings but divided by the whole trip time. Correct that line and check what happened to the units and the answer.

### Comprehensive self-check

These seven questions sample the path. Record your assumptions so you can spot which step needs another look.

1. Before a draw, what can you learn from the ticket counts by color and the drawing rule? Afterward, what can you say from a table of observed counts alone?
2. Give two sets of daily deliveries with the same mean. Define a shortage and compare days with shortages.
3. A quantity grows as $2^t$ from $t=0$. How long does it take to triple? What if doubling happens only at the end of each round?
4. Define a payoff, then build a counterexample to “Effort always pays off on this attempt.”
5. Give one sentence each on how differentiation and integration describe the same tank of water.
6. A rigid circular wheel rolls on a flat road with its axle through the center. Why does the axle stay at the same height? Use a radius and a tangent. Change one condition.
7. Where is the vertex of $y=ax^2+bx+c$? Use it to find how many distinct real roots $ax^2+bx+c=0$ has.

<details><summary>Reference points</summary>

1. Probability uses the drawing rule to assign chances to outcomes. Statistics summarizes observed frequencies and compares batches. A table of counts alone need not determine the chance on the next draw.
2. Daily deliveries are 5, 5, 5 and 0, 5, 10. Both total 15 and average 5. Suppose demand is four per day with no carryover. The first shop has no shortages and the second has one day short. Three days alone cannot establish future odds.
3. Since $2^1=2$ and $2^2=4$, tripling occurs between 1 and 2 under continuous growth. Rewrite $2^t=3$ as $t=\log_2 3≈1.585$. With doubling only after a whole round, one round gives twice the start and two give four times. At least triple takes two rounds. Exactly triple never occurs.
4. Define a payoff as a higher test score. A student with a perfect score studies hard and again earns full marks. The effort did not raise the score. The student may still have learned something.
5. Where the volume is differentiable, its derivative gives the net flow rate. Integrating a continuous net rate gives the change in volume, to which we add the initial volume for the final amount.
6. The road is tangent to the circle at the contact point. The radius there is perpendicular to the road. The axle stays one radius above the road as the contact point changes. Move it off center and it rises and falls.
7. For $a\ne0$, completing the square gives $y=a(x+\frac{b}{2a})^2+c-\frac{b^2}{4a}$. The square vanishes at the vertex $(-\frac{b}{2a},c-\frac{b^2}{4a})$. Set $y=0$, move the constant and divide by $a$. Now $(x+\frac{b}{2a})^2=(b^2-4ac)/(4a^2)$. The denominator is positive. The numerator is the discriminant. A positive discriminant gives two real roots and two crossings. Zero gives one distinct root at the vertex. A negative discriminant gives no real roots.

</details>

## Reinvent It Yourself

Do not look anything up. Finish the following from memory.

1. In three sentences, summarize what the whole math path is about.
2. Pick your weakest link. From its prerequisite chapter, re-derive one key conclusion.
3. Give a real problem you met this week, and say which chapter's view you would use to look at it.

**Try a new case** At time zero a screen has 2 dots lit. At each whole second the display doubles the count, up to a cap of 30 where it stays. Someone predicts 64 lit dots after 5 seconds. How would you check? Before checking, rate your confidence.

<details><summary>Reference points</summary>

1. Use probability to predict and statistics to compare predictions with data. Model with geometry and functions, use logarithms to count doublings, then test the logic with counterexamples. Differentiate to find a rate where the derivative exists, or integrate a continuous rate to recover the change.
2. Use the idea of a function from Chapter 11. Take $f(x)=x^2$, defined for every real input. Change the input by $h$. The output changes by $(x+h)^2-x^2=2xh+h^2$. Divide by the nonzero $h$ to get $2x+h$. As $h$ approaches zero from both sides, $f'(x)=2x$. Which step gave the numerator of $\lim_{h\to0}\frac{f(x+h)-f(x)}{h}$?
3. I expect shorter lunch queues. Try Chapter 2’s median. Suppose waits over the same three days are 2, 8, 3 minutes at lunch and 4, 1, 2 after school. Sort each list. The middle values, 3 and 2, reverse my prediction. What would change yours?

**Check and retry** The counts are 2, 4, 8, 16, 30, 30. The forecast ignores capacity. Check growth in Chapter 3 and the model constraints in Chapter 11. Try a cap of 80. Now 64 at five seconds is feasible.

</details>

**Try again** A screen shows two, four and eight lights. Must the next count be sixteen? Construct two rules that fit the observations. Give different fourth predictions and name an observation that could distinguish the rules.

<details><summary>Check the second attempt</summary>

Doubling gives sixteen. Doubling with a cap of ten gives ten. Check capacity and read the screen again. Even sixteen would not guarantee indefinite doubling. A cap of twenty also permits sixteen at the fourth reading.

</details>

---

**Thinking moves you practiced in this chapter**: all five

Turn one blank on your sheet into a problem. Predict and check, try an extreme, find a counterexample, uncover a hidden assumption and return to experience. Redraw a table as a graph and mark the step that became easier to check.

---

Mark your progress on the [learning path page](../learning_path.md) when you are ready. If something does not hold, follow the prerequisite chain back to patch it, then come back.
