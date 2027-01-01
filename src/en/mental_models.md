# Mental Models: Thinking Tools Across Paths {#mental-models-a-cross-path-latticework}

You read fifty pages this week. How many will you read next week? Write a prediction. Invent two reading logs that each add up to fifty pages but would lead you to different forecasts. What would you ask the reader?

<details><summary>Compare two records</summary>

Ten pages each weekday and fifty on Sunday both fit. If the daily time slots recur, the first log could support another fifty pages. If only Sunday is free and you are moving next Sunday, the second log gives reason to revise. Both forecasts need next week’s record.

</details>

Try five moves across paths. Predict and check, push to an extreme, find a counterexample, expose assumptions and return to experience. Start with seven common ways to frame a question or [find a model for your problem](#find-a-model-by-question). Try a case before checking its limits.

## Master Table

Follow a name to a short problem. The third column points to math chapters that use the idea or a useful contrast. Try another setting from the last column. What assumptions would you need?

| Approach | What to check | Math examples | Other settings |
|---|---|---|---|
| [Probabilistic thinking](#probabilistic-thinking-probabilistic-thinking) | List outcomes and chances | [01](math/01-probability-intuition.md), [02](math/02-statistics-judgment.md), [14](math/14-comprehensive-self-check.md) | Test results, weather, investment risk |
| [Compounding and accumulation](#compounding-compounding-and-accumulation) | Do earlier gains earn further gains? | [03](math/03-exponential-growth.md), [04](math/04-logarithms.md), [07](math/07-circles.md), [10](math/10-quadratic-families.md), [13](math/13-calculus-accumulation.md), [14](math/14-comprehensive-self-check.md) | Interest, fixed deposits, pages read |
| [Scale thinking](#scale-thinking-scale-thinking) | Choose a baseline for differences and ratios | [04](math/04-logarithms.md), [03](math/03-exponential-growth.md), [05](math/05-similar-triangles.md) | Magnitude, decibels, byte units |
| [First principles](#first-principles-first-principles) | Rebuild from definitions and constraints | [05](math/05-similar-triangles.md), [06](math/06-pythagorean-theorem.md), [07](math/07-circles.md), [08](math/08-rotation-projection.md), [09](math/09-logic-argumentation.md), [10](math/10-quadratic-families.md), [11](math/11-functions-modeling.md), [14](math/14-comprehensive-self-check.md) | Design, costs, arguments |
| [Thinking in reverse](#inversion-inversion) | Construct a case where the claim fails | [08](math/08-rotation-projection.md), [09](math/09-logic-argumentation.md), [14](math/14-comprehensive-self-check.md) | Contradiction, risk, working backward |
| [What a map leaves out](#map-is-not-territory-map-is-not-territory) | Check what a model leaves out | [11](math/11-functions-modeling.md), [02](math/02-statistics-judgment.md) | Maps, reports, assumptions |
| [Marginal thinking](#marginal-thinking-marginal-thinking) | Ask what changes and how big the step is | [12](math/12-calculus-rates.md), [13](math/13-calculus-accumulation.md), [14](math/14-comprehensive-self-check.md) | Pricing, time, costs |

## Unpacking Each One

### Probabilistic thinking {#probabilistic-thinking-probabilistic-thinking}

A box holds two red tickets and one blue one. Each is equally likely to be drawn. You draw red, replace the ticket and mix well again. What are all the possible colors and their chances on the second draw?

<details><summary>Check the replacement rule</summary>

Assume that whatever was drawn first, each ticket has the same chance on the second draw. All three tickets are back. Red has probability 2/3 and blue 1/3. They sum to 1. These possibilities with their probabilities form a distribution. Without replacement, one of each color would remain. The number of reds you actually draw is a separate observation. See [drawing tickets](math/01-probability-intuition.md) and [reading data](math/02-statistics-judgment.md).

One in ten unchanged games triggers a false alert. Does an alert mean a 90% chance of a change? Try two schedules with the same false alarm rate. Then check [both sets of alerts](society/07-information-media-and-networks.md#which-alerts-are-more-often-wrong).

</details>

### Compounding and accumulation {#compounding-compounding-and-accumulation}

Two balances start at 100. A adds 10 each period. B adds 10% of the balance at the start of each period. Both reach 110. Where do they end the next period? Does assembling a circle from sectors use the same rule?

<details><summary>Compare compounding, accumulation and squaring</summary>

A reaches 120. B adds 11 on 110 and reaches 121. The previous gain earned a further gain. That is [compounding](math/03-exponential-growth.md). Ten daily deposits of ten dollars without interest add only a hundred. [Summing sectors](math/07-circles.md) and [integrating a continuous rate](math/13-calculus-accumulation.md) need no compounding either. Doubling the side of a [square](math/10-quadratic-families.md) quadruples its area without any time passing.

Try practice instead of interest. Fix one copying error today and tomorrow you can start there. What would you have to measure to claim [one percent growth per day](life/02-motivation-goals-and-habits.md#does-one-percent-a-day-predict-next-years-skill)? Try finding it in a [desk log](craft/03-learning-and-mastery.md#where-did-you-stall-without-prompts).

</details>

### Scale thinking {#scale-thinking-scale-thinking}

Two reports each say “off by 90.” One uses a baseline of 100, the other 100 million. How large is each gap per million?

<details><summary>Put the gaps on one scale</summary>

90 out of 100 gives 900,000 per million. In 100 million there are 100 groups of a million, so the other gap is 90 ÷ 100 = 0.9 per million. Even a small relative gap can cross a limit. Name the baseline. Compare equal ratios on a [log scale](math/04-logarithms.md), orders of magnitude reached by [doubling](math/03-exponential-growth.md) and the proportional lengths of [shadows](math/05-similar-triangles.md).

Two groups record thirty clicks each. One group has thirty members and the other three hundred. Everyone who clicks reads the notice, and everyone who reads it clicks at least once. How many people have yet to read it? Try [forty clicks](society/07-information-media-and-networks.md#how-many-of-forty-notices-arrived) with one person making all the clicks or a separate reader for each.

</details>

### First principles {#first-principles-first-principles}

A 1.5 m pole casts a 2 m shadow. A tower casts a 6 m shadow. Someone keeps a half-meter difference and gets a height of 5.5 m. What relationship should survive enlargement?

<details><summary>Check the geometry and assumptions</summary>

Assume level ground, vertical objects and the same direction of sunlight. The right triangles share an acute angle. Corresponding lengths stay in proportion. The shadow is 6 ÷ 2 = 3 times as long, so the height is 1.5 × 3 = 4.5 m. On different slopes, redraw the triangles. Rebuild from definitions and constraints in an [area proof](math/06-pythagorean-theorem.md), an [argument](math/09-logic-argumentation.md) or a [function model](math/11-functions-modeling.md).

At a print shop the agreement names [who can change the box number](craft/07-collaboration-and-coordination.md). Does that settle who can stop the press? Write two job descriptions that respect the agreement but give different people the power to stop it. Try this with the [book return instructions](craft/04-writing-and-communication.md) too.

</details>

### Thinking in reverse {#inversion-inversion}

Will the same front view guarantee the same box depth? Draw one view that could belong to two boxes with very different capacities.

<details><summary>Check the missing view</summary>

Two rectangular boxes can both measure 4 cm across and 3 cm high, yet be 1 cm and 8 cm deep. A front projection drops depth. Request a dimensioned [side view](math/08-rotation-projection.md). Looking for a way a promise can fail is related to [testing an inference by counterexample](math/09-logic-argumentation.md). Finding none does not prove the claim. Try a capacity limit in the [review](math/14-comprehensive-self-check.md).

Back at the club everyone keeps the agreement. Why could the [brushes](society/05-institutions-and-cooperation.md#why-cant-anyone-find-the-returned-brushes) still go missing? Write the sequence of handoffs and ask a friend to find the first one they cannot check.

</details>

### What a map leaves out {#map-is-not-territory-map-is-not-territory}

Ten lunches arrive over two days. You need five a day. Leftovers cannot be stored. The report says five a day on average. Can you construct two schedules with that mean, one adequate and one with a shortage?

<details><summary>Look for what the report omits</summary>

Five each day works. Three then seven leaves two people short on day one. A mean preserves the relationship between total and day count but omits order. Check the [daily records](math/02-statistics-judgment.md). With storage, seven then three would work but three then seven still would not. Revisit the [model assumptions](math/11-functions-modeling.md). See also [Models and Uncertainty](nature/07-models-and-uncertainty.md).

Borrow the idea of [two rounds of proofreading](craft/03-learning-and-mastery.md#why-can-an-hour-yield-different-results). Make up a case with two readers. A report says only “two errors missed each.” Sketch one record where both people read the same amount and another where one read half as much.

</details>

### Marginal thinking {#marginal-thinking-marginal-thinking}

Suppose total cost in dollars is the square of output. For three units, what is the average cost? What would you pay for a whole extra unit? If output could change continuously, what about just 0.1 extra unit?

<details><summary>Distinguish the average, the increment and the local rate</summary>

Three cost 9, an average of 9 ÷ 3 = 3. Four cost 16. The extra unit costs 16 − 9 = 7. Suppose the rule extends to fractional amounts. At 3.1 units the cost is 3.1 × 3.1 = 9.61. The extra 0.61 buys only 0.1 of a unit. The rate over that step is 0.61 ÷ 0.1 = 6.1 dollars per unit.

Change output by h units. Multiply out (3 + h)² to get 9 + 3h + 3h + h². Subtract the original 9 to get a cost change of 6h + h². For h other than zero, divide by h to get (6h + h²) ÷ h = 6 + h. Set h to 1 to recover the 7 above.

As h approaches zero from either side, 6 + h approaches 6. This [local rate](math/12-calculus-rates.md) of 6 dollars per unit is the derivative. If only whole units count, use the whole increment for the price. To [recover a total](math/13-calculus-accumulation.md) from a continuous rate, accumulate the change and add the initial value.

One more message could stop a faulty print run. What about the next one? In the [ten minutes before deadline](craft/08-tools-and-ai.md), name two kinds of message that could change your choice. Compare individual steps without assuming a continuous rate.

</details>

## Inversion and Checklists

Choose a question before a chapter and record the error you most expect to make. Check your original answer afterward. If something else went wrong, add a question of your own.

- [ ] [Probabilistic thinking](#probabilistic-thinking-probabilistic-thinking): Did I force uncertainty into a definite statement?
- [ ] [Compounding and accumulation](#compounding-compounding-and-accumulation): Can I show how the previous gain changed the next one?
- [ ] [Scale thinking](#scale-thinking-scale-thinking): Have I compared the right orders of magnitude?
- [ ] [First principles](#first-principles-first-principles): Am I applying a conclusion I have not checked?
- [ ] [Thinking in reverse](#inversion-inversion): Have I worked out "how would this fail"?
- [ ] [What a map leaves out](#map-is-not-territory-map-is-not-territory): Did I treat the model as reality?
- [ ] [Marginal thinking](#marginal-thinking-marginal-thinking): Am I looking for the average, one extra unit or a local rate?

## The Same Models Across Six Paths

<a id="map-handoff"></a>
Your school paper has a week to read fifty pages of school history and make a map to an exhibit for new pupils. Five days remain. The team can read at most ten pages a day. The editor looks at the schedule and promises the map on time. Would you? Write down what you still need to ask.

The exhibit is in the library. The campus has one crossroads. The library is west of it and the hall is east. From either the south or north gate, walk straight to reach the crossing. The editor finds the same line in three old articles. “Turn left at the crossing.” If the map said only that, who would get there?

Draw one map for both entrances. Choose the route you worry about most and write your prediction on the back. Give someone just the map, with no explanation. Let them choose a gate and move a counter. Where did their route first differ from your prediction? If it went as planned, what would you change in another trial?

<details><summary>Write your own check, then compare six ways to start</summary>

- **Math**. Use [averages](math/02-statistics-judgment.md) to plan the work. With five days left, will ten pages per day suffice? What if two days become unavailable?
- **Philosophy**. What counts as finishing? [Define the task](philosophy/01-problem-framing.md). Think in reverse. Did you [record only the easy sessions](philosophy/04-cognitive-biases.md)?
- **Nature**. If wrong turns prompt edits that change later choices, draw the [feedback loop](nature/01-systems-and-feedback.md). Use a [network](nature/06-networks-and-contagion.md) to ask how many different people received the map in fifty forwards.
- **Society**. Trace [three citations](society/07-information-media-and-networks.md) to see whether they share one original. If someone compares reading progress to [credit expansion](society/08-financial-cycles.md), what plays the parts of principal, interest and repayment?
- **Life**. Use [ABZ planning](life/07-life-strategy-under-uncertainty.md) to plan for failure. Consider [one more hour](life/06-meaning-values-and-wellbeing.md). Choose a [cue to start writing](life/02-motivation-goals-and-habits.md) each day. When [reviewing experience](life/04-learning-from-experience.md), ask how practice changed the next session.
- **Craft**. Will [searchable notes](craft/03-learning-and-mastery.md) yield a usable map? Make a [paper prototype](craft/05-making-and-engineering.md). Ask a newcomer to follow it. Mark the first wrong turn.

</details>

<details><summary>Check both routes and the deadline</summary>

Draw north at the top, so west is on the left of the page. Enter at the south gate facing north. A left turn takes you to the library. Enter at the north gate facing south and your left hand points east, toward the hall. Even three independent reporters might all have entered from the south.

Mark both gates, the crossroads and the library. Draw arrows from each entrance to the crossing and on to the same building. Rotate the paper half a turn. Have the other person use the other entrance. Someone who navigates the drawing might still mistake the building on site. Which skill are you testing, and where could you check it?

At most you can read 5 × 10 = 50 pages. Working at that rate uses every reading day. Can someone draw and test the map in parallel? Suppose these jobs need a separate day and must wait for the whole team to finish reading. That leaves four days for 4 × 10 = 40 pages, ten short. Write down the conditions behind your promised date.

</details>

A few days later add a west gate. Enter there and walk east to the crossing. The new exhibit room is north of it. Which marks can stay and which might send you the wrong way? Ask someone who never saw the first version to try it. Keep their first route and your next draft.

## Ownership Map: Seven Models and the 5+1 Kernel

Why are you getting faster? Practice might help, or the later pages might have fewer words. Use [five groups of questions](world_logic.md#the-minimal-kernel-five-invariants-and-one-growth-loop) to find alternatives and [verification cards](independent_capability.md#domain-verification-cards) to check them. These seven approaches also fit into the verification loop.

| Model | Where to start | What else to check |
|---|---|---|
| [Probabilistic thinking](#probabilistic-thinking-probabilistic-thinking) | Invariant 5 "Information, models, and meaning" (uncertainty, base rates, probabilistic judgment) | The verification loop's independent prediction and confidence calibration |
| [Compounding and accumulation](#compounding-compounding-and-accumulation) | Invariant 2 "Causality and feedback" (interest retained at a positive rate earns interest) | The verification loop's spaced re-test and long-run iteration |
| [Scale thinking](#scale-thinking-scale-thinking) | The verification loop's predict/test step (order-of-magnitude checks) | Invariant 1 "Constraints and flows", Invariant 3 "Variation and selection" |
| [First principles](#first-principles-first-principles) | The verification loop's frame and independent-model step (unpacking assumptions and constraints) | Invariant 1 "Constraints and flows", Invariant 5 "Information, models, and meaning" |
| [Thinking in reverse](#inversion-inversion) | The verification loop's test step (counter-questions, counterexamples, reverse checks) | Invariant 2 "Causality and feedback" |
| [What a map leaves out](#map-is-not-territory-map-is-not-territory) | Invariant 5 "Information, models, and meaning" (the model is a map, not reality) | The verification loop's revise step |
| [Marginal thinking](#marginal-thinking-marginal-thinking) | The verification loop's predict/test step (small-step change and marginal trade-offs) | Invariant 1 "Constraints and flows" |

For streetlights, budget and prices determine what you can afford. What if every household waits for the neighbors to pay? That brings in question 4, agency and strategic interaction. Compare [incentives](#incentives-incentives) with [collective action](#collective-action-collective-action).

## Find a model by question

For a mathematical derivation, use the [master table](#master-table). Here you can try a method. Calculations depend on the stated conditions, explanations of real events need evidence and choices call for reasons. Each answer links to a chapter.

| Question | Starting points |
|---|---|
| Philosophy · Do the reasons hold? | [Problem framing](#problem-framing-problem-framing), [Argument anatomy](#argument-anatomy-argument-anatomy), [Causal inference](#causal-inference-causal-inference), [Heuristics and biases](#heuristics-and-biases-heuristics-and-biases), [Evidence and confidence](#epistemic-calibration-epistemic-calibration), [Value pluralism](#value-pluralism-value-pluralism), [Expected value and risk](#expected-value-and-risk-expected-value-and-risk), [What is up to you?](#dichotomy-of-control-dichotomy-of-control) |
| Nature · Which process left these traces? | [Feedback loops](#feedback-loops-feedback-loops), [Emergence](#emergence-emergence), [Energy conservation](#energy-conservation-energy-conservation), [Natural selection](#natural-selection-natural-selection), [Earth system cycles](#earth-system-cycles-earth-system-cycles), [Network diffusion](#network-diffusion-network-diffusion), [Measurement error](#measurement-error-measurement-error), [Tipping points](#tipping-points-tipping-points) |
| Society · Who faces which rules? | [Opportunity cost](#opportunity-cost-opportunity-cost), [Supply and demand](#supply-and-demand-supply-and-demand), [Externalities](#externalities-externalities), [Comparative advantage](#comparative-advantage-comparative-advantage), [Collective action](#collective-action-collective-action), [Incentives](#incentives-incentives), [Credit and time value](#credit-and-time-value-credit-and-time-value), [Information diffusion](#information-diffusion-information-diffusion), [Financial cycles](#financial-cycles-financial-cycles) |
| Life · What choice can I make? | [Checking your own predictions](#metacognitive-calibration-metacognitive-calibration), [Self-determination](#self-determination-self-determination), [Emotion regulation](#emotion-regulation-emotion-regulation), [Experiential learning](#experiential-learning-experiential-learning), [Social connection](#social-connection-social-connection), [Eudaimonic well-being](#eudaimonic-wellbeing-eudaimonic-wellbeing), [Keeping options open](#real-options-real-options), [Stakeholder analysis](#stakeholder-analysis-stakeholder-analysis) |
| Craft · Can others use it? | [Means–ends analysis](#means-ends-analysis-means-ends-analysis), [Functional decomposition](#functional-decomposition-functional-decomposition), [Retrieval practice](#retrieval-practice-retrieval-practice), [Audience design](#audience-design-audience-design), [Prototype testing](#prototype-testing-prototype-testing), [Multi-criteria decisions](#multi-criteria-decision-multi-criteria-decision), [Team coordination](#team-coordination-team-coordination), [Function allocation](#function-allocation-function-allocation), [Automation bias](#automation-bias-automation-bias) |

### Problem framing {#problem-framing-problem-framing}

Xiaohe enters the library at 12:00, joins the line at 12:04, reaches the desk at 12:07 and leaves at 12:10. The school wants a shorter wait in line. Where do you stand with your watch and what do you time?

<details><summary>Check the start and stop events</summary>

Stand where you can see the end of the line and the desk. Time from joining the line to the start of service, 3 minutes. The 10 minutes inside also include browsing and service. For a return to class before the bell, include the walk back too. See [Problem Framing](philosophy/01-problem-framing.md).

</details>

### Argument anatomy {#argument-anatomy-argument-anatomy}

All members can vote and nobody else can. Every member has a badge. Xiaohe has one. Can you let her vote? Make two rosters consistent with what you know.

<details><summary>Compare the rosters</summary>

Xiaohe could be a member with a badge. She could also be a coach with a badge and no membership. The second roster keeps all the given facts true while defeating the inference. Check the actual roster before deciding. See [Arguments and Reasoning](philosophy/02-arguments-and-reasoning.md).

</details>

### Causal inference {#causal-inference-causal-inference}

Volunteers for morning reading get higher scores on average. Would canceling the sessions next term necessarily erase the gap between the original groups? Find two possible explanations.

<details><summary>Check for a common cause</summary>

Extra practice might help, and students might keep what they learned after the sessions end. Keen readers might also volunteer more often and read more at home. Check prior scores and reading records. Follow each group after the sessions end. Both mechanisms can operate together. One comparison of group means cannot separate them. See [Evidence and Science](philosophy/03-evidence-and-science.md). Try [two columns for ten people](#one-try).

</details>

### Heuristics and biases {#heuristics-and-biases-heuristics-and-biases}

You expect the left line to be faster. In each trial two people join at the same time, one per line. Whoever finishes first wins. Your notebook shows just three wins for the left. Did it win more often? Which records could reverse the answer?

<details><summary>Restore missing trials</summary>

Assume there were no ties. A complete log of three wins on the left and two on the right puts the left ahead in five trials. Three on the left and four on the right puts it behind in seven. Missing unfavorable results may signal [confirmation bias](https://pages.ucsd.edu/~mckenzie/nickersonConfirmationBias.pdf) or a misunderstood task. Check the full log, then ask what the scorer thought the instructions meant. See [Cognitive Biases](philosophy/04-cognitive-biases.md).

</details>

### Evidence and confidence {#epistemic-calibration-epistemic-calibration}

On ten separate evenings a forecaster gives an 80% chance of at least 1 mm of rain at school from 6 a.m. to noon the next day. On four of the ten mornings the rain meets that threshold, including yesterday. How well did the probabilities fit?

<details><summary>Check this batch of forecasts</summary>

The event occurred 4 ÷ 10 = 40% of the time, 40 percentage points below 80%. Yesterday alone cannot settle calibration. Ten observations are few. Check another set of 80% forecasts matched on place, season, [forecast window](https://forecast.weather.gov/glossary.php?word=probability+of+precipitation) and lead time. See [Knowledge and Expertise](philosophy/05-knowledge-and-expertise.md).

</details>

### Value pluralism {#value-pluralism-value-pluralism}

You promised A the last hour in the rehearsal room. B competes tomorrow and has yet to try the stage. Each needs a full hour. Who gets the key? Write one sentence to the person who loses out.

<details><summary>Compare two reasons</summary>

Giving it to A honors the promise. Giving it to B meets an urgent need. Explain which you put first and who bears the cost. If A agrees to move, is an equivalent room available? If choosing A, you might tell B, “I made a commitment to A. I can help you look for another room.” See [Ethics and Values](philosophy/06-ethics-and-values.md).

</details>

### Expected value and risk {#expected-value-and-risk-expected-value-and-risk}

Each ticket gives a choice of four tokens for sure or a draw paying ten or zero with equal chances. Replace and mix after each draw. Which has the greater expected total for 100 tickets? What if one ticket is all you have and admission costs four?

<details><summary>Change the objective</summary>

The expected payout per draw is 10 × 1/2 + 0 × 1/2 = 5. That gives an expected 500 against a certain 400. You need not win exactly fifty times. If the only aim is guaranteed entry on one ticket, take four. See [Decisions Under Uncertainty](philosophy/07-decisions-under-uncertainty.md).

</details>

### What is up to you? {#dichotomy-of-control-dichotomy-of-control}

At 8:50 it is raining and two of thirty registered guests have arrived. You can adjust the start time and seats. What can you promise by 8:55? How will you check whether you kept that promise?

<details><summary>Separate actions from outcomes</summary>

You can decide whether to postpone, move seats closer and check the sound. If you promise a notice by 8:55, check the sending record. Delivery and attendance are further questions. Absence alone does not establish lack of interest. Separate your action from the channel and another person’s choice. See [Stoicism and Practical Wisdom](philosophy/08-stoicism-and-practical-wisdom.md).

</details>

### Feedback loops {#feedback-loops-feedback-loops}

A tank starts with five liters. Three liters enter and two leave each minute. There is no leakage or overflow. At seven liters a float signals the inlet to cut back to two liters per minute. If the valve responds a minute late, how much water is there after two and three minutes?

<details><summary>Match readings to valve times</summary>

The net gain is one liter per minute. The successive amounts are 6, 7 and 8 liters. With no delay, minute three would end at 7. Water moves the float, which changes inflow, which changes the water level. That closes the feedback loop. Check reading and action times before blaming a broken valve. See [Systems and Feedback](nature/01-systems-and-feedback.md).

</details>

### Emergence {#emergence-emergence}

Six cards numbered 1 through 6 point to the next number, with 6 pointing back to 1. Starting at 1, can you leave the ring in ten moves? Where do you stop?

<details><summary>Trace the local rules</summary>

Every arrow stays inside. Six moves return to 1. Four more take you to 5. Each card says only where to go next. Together they produce a repeating pattern. To explain the pattern, trace the links. An arrow from 6 to an outside card would break this cycle. See [Complexity and Emergence](nature/02-complexity-and-emergence.md).

</details>

### Energy conservation {#energy-conservation-energy-conservation}

Ten grams of ice melt in a sealed bottle, adding ten grams of liquid water. The temperature stays near the melting point. The outside is dry at each weighing. Does the bottle lose ten grams? Does steady temperature rule out heat entering?

<details><summary>Keep separate mass and energy accounts</summary>

On an ordinary scale the ten grams lost from the ice reappear in the liquid. A sealed wall can still transfer heat. [Melting can take up energy](https://openstax.org/books/university-physics-volume-2/pages/1-5-phase-changes) without warming the mixture. An energy balance must account for changes inside and transfers across the boundary. Weighing alone cannot measure heat transfer. See [Energy, Matter and Transformation](nature/03-energy-matter-and-transformation.md).

</details>

### Natural selection {#natural-selection-natural-selection}

One generation has ten dark and ten light beetles. The next has thirty dark and ten light. How did the dark share change? What else would support the idea that dark color helps reproduction here?

<details><summary>Separate frequency, inheritance and reproduction</summary>

The share went from 10/20 = 1/2 to 30/40 = 3/4. Check whether color is inherited. Compare the average number of offspring per beetle of each color under similar conditions. Dark beetles might also have moved in.

Versions of a gene are called alleles. Chance differences in which beetles leave more offspring can shift allele frequencies in a population. Such random changes are called [genetic drift](https://openstax.org/books/biology-2e/pages/19-1-population-evolution). Color counts alone cannot rule it out. If you counted only beetles visible on tree trunks each year, did you miss more pale ones? Missing beetles can change the counts even if the population stays the same. See [Evolution and Genetics](nature/04-evolution-and-genetics.md).

</details>

### Earth system cycles {#earth-system-cycles-earth-system-cycles}

Autumn leaves covered the ground. Only a thin layer remains in spring. Does weighing it tell you how much carbon the whole woodland lost? Draw three possible routes for the original carbon.

<details><summary>Trace the carbon</summary>

Some can remain in soil, some enter decomposers and some [return to the air as carbon dioxide through respiration](https://openstax.org/books/microbiology/pages/8-7-biogeochemical-cycles). Plants may take it up again. Separate transfers within the woodland from flows across its boundary to account for net change. Extra weight on wet leaves need not be added carbon. See [Ecology and Earth Systems](nature/05-ecology-and-earth-systems.md).

</details>

### Network diffusion {#network-diffusion-network-diffusion}

Only A knows the news initially. In round one A tells B and C. In round two B and C each tell only D. How many transmissions and how many distinct new listeners are there?

<details><summary>Count transmissions, then people</summary>

Two transmissions per round give four in all. The three new listeners are B, C and D. If C told E instead, there would still be four transmissions but four new listeners. The count of messages alone misses overlap. See [Networks and Contagion](nature/06-networks-and-contagion.md).

</details>

### Measurement error {#measurement-error-measurement-error}

Two gray cards sit on different backgrounds. The one on the left looks lighter. Swap only the cards, leaving the backgrounds in place. The left still looks lighter. How would you separate the effects of paper, lighting and background?

<details><summary>Change one condition at a time</summary>

Place the cards in turn at one spot on the same background. Use the same light, angle and instrument to measure reflected light. To compare backgrounds, keep the card, position and lighting fixed. To compare lights, change only the source. Make two columns each time, one for the meter reading and one for how light the paper looks to the observer.

Receptors in the eye [turn light into neural signals](https://openstax.org/books/psychology-2e/pages/5-1-sensation-versus-perception). [The background can affect perceived lightness](https://pubmed.ncbi.nlm.nih.gov/23664881/). Decide whether you are comparing readings or experiences. Ask someone else to look in the reverse order and record even a judgment of no difference. See [Models and Uncertainty](nature/07-models-and-uncertainty.md).

</details>

### Tipping points {#tipping-points-tipping-points}

Two bowls have curved bottoms inside and out. One ball rests at the lowest point inside a bowl. Another balances on top of the inverted bowl. Move each a little to the left and release it from rest. If both roll freely, which first moves right? Can two still photos establish stability?

<details><summary>Check motion after a disturbance</summary>

The one inside rolls right. The one near the top rolls farther left. The [component of gravity along the slope](https://openstax.org/books/university-physics-volume-1/pages/15-2-energy-in-simple-harmonic-motion) points downhill. A small disturbance reveals whether the ball moves toward or away from the original position. With damping and no sticking, the ball inside can settle at the bottom. With a ridge, ask what would carry it across. See [Tipping Points and Stability](nature/08-tipping-points-and-stability.md).

</details>

### Opportunity cost {#opportunity-cost-opportunity-cost}

You have half an hour. Your only options are rehearsal, a game and shelving books. They each take half an hour and cost nothing. You prefer them in that order. Which benefit do you give up by rehearsing?

<details><summary>Remove the first choice</summary>

Without rehearsal you would play. The value of that game is the opportunity cost. Adding the value of shelving books would count an impossible combination. If the court closes, rank the feasible alternatives again. See [Scarcity and Choice](society/01-scarcity-and-choice.md).

</details>

### Supply and demand {#supply-and-demand-supply-and-demand}

At two points a pack, ten buyers each want and can pay for one pack of stickers. The stall offers six packs. How many requests go unmet? What if three of those ten buyers have only one point and cannot borrow?

<details><summary>Check the quantities at this price</summary>

At this price, wanted and affordable purchases exceed supply by 10 − 6 = 4 packs. With only seven able to pay, the gap is 7 − 6 = 1. At a different price, ask both sides again. See [Markets and Prices](society/02-markets-and-prices.md).

</details>

### Externalities {#externalities-externalities}

If a drummer starts now, the studio next door must spend twenty minutes recording again. A ten-minute delay lets both finish without a retake. Considering only extra time, who would favor a delay for their own sake? What about total time?

<details><summary>Separate individual and combined time</summary>

Starting now saves the drummer ten minutes but costs the studio twenty. That uncounted cost to others is a negative externality. Delaying saves ten minutes overall. That sum cannot decide who should bear the wait. See [Market Failures](society/03-market-failures.md).

</details>

### Comparative advantage {#comparative-advantage-comparative-advantage}

A makes four cards or four boxes an hour. B makes two cards or one box. Rates are constant and partial work carries over. Who gives up fewer boxes per card?

<details><summary>Convert minutes into boxes</summary>

A needs 15 minutes, worth one box. B needs 30 minutes, worth half a box. A is faster at both jobs but B has the lower opportunity cost in cards. That is comparative advantage. Handoff time can still wipe out gains from specialization. See [Trade and Growth](society/04-trade-and-growth.md).

</details>

### Collective action {#collective-action-collective-action}

Two writers have one page each. Checking your page costs you three points and earns each writer two points. Scores can go below zero. This happens once. What should you do to maximize your own points, whatever the other writer does? What if both reason that way?

<details><summary>Compare one writer with both</summary>

Checking costs you a net 3 − 2 = 1 point either way. If neither checks, each gets 0. If both check, each gets 2 + 2 − 3 = 1. Private choices conflict with a shared interest. Future rounds could change the payoffs. See [Institutions and Cooperation](society/05-institutions-and-cooperation.md).

</details>

### Incentives {#incentives-incentives}

A school paper moves from a shared grade to one point per byline. Writing a news item takes Xiaohe a lesson. Checking a score takes just as long and earns no byline. Which job could get less attention? What should you track?

<details><summary>Check which reward changed</summary>

Writing earns one extra point. Checking earns none. These different rewards change incentives, so checking may fall. When someone talks more as chair, first check how often the role requires them to speak. It is too early to infer a change in personality. Record bylines, checks, corrections and the number of matches covered. If the next issue has no sports coverage, a drop in checks has another explanation. See [Institutions and Cooperation](society/05-institutions-and-cooperation.md#who-checks-the-score-when-everyone-gets-a-separate-grade).

</details>

### Credit and time value {#credit-and-time-value-credit-and-time-value}

A club borrows ten tokens and promises to repay eleven next week. What would be missing if the ten were recorded as sales income?

<details><summary>Separate receipt from repayment</summary>

The club holds ten more tokens and owes ten more in principal. Borrowing did not earn it ten. The extra token due is the agreed price of getting the funds early. An actual sale would also change the inventory of books. See [Money, Credit and Debt](society/06-money-credit-and-debt.md).

</details>

### Information diffusion {#information-diffusion-information-diffusion}

Three chats report a cancellation. The images share a typo. How many independent reports do you have? Draw two possible routes.

<details><summary>Trace the source</summary>

One sender might have posted in all three chats. The first chat might have forwarded to the second, then the second to the third. Either route could start from one source. Check times, the earliest available original and the organizer’s record. Reposts document circulation without confirming truth. See [Information, Media and Networks](society/07-information-media-and-networks.md).

</details>

### Financial cycles {#financial-cycles-financial-cycles}

A pays 100 points for equipment. B pays 20 and borrows 80 to buy the same item. Its price falls to 90. Debt stays fixed and interest is zero. After subtracting debt, how much is left? Who loses the larger share?

<details><summary>Use starting equity as the denominator</summary>

Both lose ten. A goes from 100 to 90, a loss of 10%. B has 90 − 80 = 10 left, half the original 20. Debt amplifies the relative change in equity. If forced sales depress prices further, feedback can follow. Debt alone cannot predict a crisis. See [Financial Cycles](society/08-financial-cycles.md).

</details>

### Checking your own predictions {#metacognitive-calibration-metacognitive-calibration}

Yesterday you asked three questions in four turns in a group of four. Today twenty people meet. Each can ask at most once per round. How many questions do you predict you will ask? If you ask one, what else should you check?

<details><summary>Check opportunities as well as actions</summary>

Keep your forecast and reasons. Count the turns you actually had. Asking once in one turn differs from asking once in four. Check your estimate of opportunities separately from your prediction of what you would do. Try again in a similar meeting. See [Self-Knowledge and Calibration](life/01-self-knowledge-and-calibration.md).

</details>

### Self-determination {#self-determination-self-determination}

A teacher chooses the music. You put the guitar by your usual chair and practice after dinner the next day. What might the move have changed? Does it show whether you practiced willingly?

<details><summary>Separate the cue from the motive</summary>

Seeing the guitar might cue a start. You might [freely endorse](https://selfdeterminationtheory.org/SDT/documents/2000_RyanDeci_IntExtDefs.pdf) learning a piece for the group even when someone else chose it. Ask why you played. Separate starting, feeling capable and feeling part of the group. One practice session cannot settle all three. See [Motivation, Goals and Habits](life/02-motivation-goals-and-habits.md).

</details>

### Emotion regulation {#emotion-regulation-emotion-regulation}

No reply has come in a day to the ending of your story. “They look down on me,” you think, angry enough to delete the draft. What could a camera or a shared check establish? What would you do first?

<details><summary>Separate event, interpretation, feeling and action</summary>

You can check the inbox together. Disrespect is an interpretation, anger a feeling and deleting the draft a possible response. Save it and ask whether it arrived. Even confirmed delivery leaves the reason for silence open. See [Emotions, Stress and Resilience](life/03-emotions-stress-and-resilience.md).

</details>

### Experiential learning {#experiential-learning-experiential-learning}

The final score is 46 to 50. You keep replaying your missed two-point shot at the buzzer. If only that shot changed, who won? What if the other team scored 47?

<details><summary>Change just one play</summary>

Adding two gives 48. That still loses to 50 but beats 47. A vivid moment need not explain an outcome. Here all other points are fixed. For an earlier play, ask whether the teams might have changed tactics afterward. See [Learning From Experience](life/04-learning-from-experience.md).

</details>

### Social connection {#social-connection-social-connection}

You are leaving on your first solo trip. Family members offer to pack everything. You say, “I’ll do it.” What two reasons might lie behind that? How would someone check what help you want?

<details><summary>Check with the person concerned</summary>

You might want practice, privacy or control over what gets packed. Ask which steps you want to handle and which you would like checked. Ask again if the equipment is unfamiliar. Neither age nor one reply determines the help someone needs. See [Relationships and Communication](life/05-relationships-and-communication.md).

</details>

### Eudaimonic well-being {#eudaimonic-wellbeing-eudaimonic-wellbeing}

At two on Saturday you have movie plans with a friend and a chance to show a new student around. Both sound enjoyable. What else would you compare?

<details><summary>Compare enjoyment and meaning</summary>

Separate how you expect to feel tonight from what you hope to remember in a month. Rest, keeping a promise, belonging and contributing can all matter. Ask about rescheduling. If only one fits, explain your priority and revisit your forecast in a month. See [Meaning, Values and Well-Being](life/06-meaning-values-and-wellbeing.md).

</details>

### Keeping options open {#real-options-real-options}

You can try rehearsal on Wednesday before deciding on Monday. You could buy or borrow an instrument. How could you learn about next-day fatigue before buying? When might waiting be costly?

<details><summary>Check the cost of keeping a choice open</summary>

Borrow once, stay for the full rehearsal and record travel time and energy the next day. This keeps the option to leave. If waiting would close enrollment or borrowing costs too much, the option comes at a price. One rehearsal might also be unusually easy. See [Life Strategy Under Uncertainty](life/07-life-strategy-under-uncertainty.md).

</details>

### Stakeholder analysis {#stakeholder-analysis-stakeholder-analysis}

You agreed to try a club once, then answered “yes” to “Coming next Wednesday too?” You want to leave but your name is on the duty roster. What can you still change? Whose time is already spent?

<details><summary>Check who is affected</summary>

Distinguish membership, attendance and staffing a shift. Ask how the organizer understood your reply. The organizer has already spent time on the roster. A substitute may have to reschedule and the organizer may need to redo the roster. List costs already incurred and what you can still repair. See [Choices and Responsibility](life/08-choices-and-responsibility.md).

</details>

### Means–ends analysis {#means-ends-analysis-means-ends-analysis}

Xiaohe drops a book in the box by the door and gets an overdue notice. That box takes donations. Returns go around the corner. Someone proposes a faster form. What would you check first? What would show an improvement?

<details><summary>Check the goal first</summary>

Walk the route from the door. A reader who uses the wrong box never reaches the faster form. Try a sign at the turn. Check whether newcomers choose the right box and log a return once. If the box is right, check for missing entries. See [Choosing Problems](craft/01-choosing-problems.md).

</details>

### Functional decomposition {#functional-decomposition-functional-decomposition}

The bin moves tomorrow. The logging procedure stays the same. You have one sheet at the junction and another on the bin. How could you avoid redrawing both?

<details><summary>Separate directions from procedure</summary>

Put directions at the junction. Keep the stable bin number and logging steps on the bin. Test two layouts. Turning an arrow might suffice for one move but fail on a different floor. A single map gives an overview yet can require more changes. See [Design and Abstraction](craft/02-design-and-abstraction.md).

</details>

### Retrieval practice {#retrieval-practice-retrieval-practice}

Read once, then cover the line. “Check the book code, enter the date, clip the sheet back to the clipboard.” A reader arrives with a return. What will you do first and last? Include the middle step.

<details><summary>Check omissions and order</summary>

Compare each step with the original. Mark omissions and swaps. The card supplies the sequence while you read. Recalling it with the card covered [is retrieval](https://ies.ed.gov/ncee/wwc/Docs/PracticeGuide/20072004.pdf). Try a different book tomorrow. Even if you remember the words, check where the sheet ends up. See [Learning and Mastery](craft/03-learning-and-mastery.md).

</details>

### Audience design {#audience-design-audience-design}

There is a book, a library card and a log on the table. You have just used a pen. The sign says “After logging the return, leave it nearby.” Draw two possible readings. How could you specify where the pen belongs?

<details><summary>Compare layouts and replace the pronouns</summary>

One reader might leave the pen by the log. Another might put the card next to the book. Try “After logging the return, put the pen to the right of the log.” A newcomer cannot see the writer’s mental picture. Ask someone else to arrange the items from the new instruction alone. See [Writing and Communication](craft/04-writing-and-communication.md).

</details>

### Prototype testing {#prototype-testing-prototype-testing}

The return instructions go on the flap above the slot. Can readers check the bin number with the flap up, just before releasing the book? What one-minute test could you run before printing 200 copies?

<details><summary>Try the motion</summary>

Draw the letters at actual size on scrap paper. Attach the mock-up where intended and lift the flap while holding a book. If the text turns away, move it to a fixed surface and retest. This prototype preserves size and location. It says little about rain resistance. See [Making and Engineering](craft/05-making-and-engineering.md).

</details>

### Multi-criteria decisions {#multi-criteria-decision-multi-criteria-decision}

Card A has a large picture and small print. It works in your hand but the bin number is illegible at two meters. Card B has a smaller picture and a number legible at two meters. Which do you post in the hall? Which would you hand out?

<details><summary>Check essential requirements</summary>

If people must choose from two meters away, A fails. Test handouts at reading distance. Among legible versions, compare scan time, spacing and distraction. Repeat with new readers and check for misread numbers. See [Quality and Taste](craft/06-quality-and-taste.md).

</details>

### Team coordination {#team-coordination-team-coordination}

The person labeling a bin and the person printing cards both say “done.” The bin says 2 and the card says 3. How could both have checked? Who should do what before printing 200 copies?

<details><summary>Check the handoff</summary>

They might have checked against lists of different dates. Ask the recipient to follow the card to the bin, read the number back and compare the current approved record. Agree who can halt printing and who can change a number. Pause if nobody can confirm. See [Collaboration and Coordination](craft/07-collaboration-and-coordination.md).

</details>

### Function allocation {#function-allocation-function-allocation}

An assistant can read a repair slip, suggest parts and place an order. The warehouse is closed and the stock list is a day old. Where should the tool start? Which permissions would you grant?

<details><summary>Separate suggestions from orders</summary>

Summarize the reported fault and list model numbers to verify. Check the device before choosing parts. Check stock and spending authority before ordering. Try a discontinued part. Even after the first steps work well, decide separately whether to allow orders. Swap the part for a projector in [What Can AI Do for a Product Team?](craft/08-tools-and-ai.md).

</details>

### Automation bias {#automation-bias-automation-bias}

Only the book code column of a return log survives. Its three rows are A, A and B. Names and times are absent. The school paper asks, “How many people returned books today?” Write a claim you can defend. What records are missing?

<details><summary>Check the unit behind each row</summary>

Suppose an AI summary says “Three people returned books today.” Hold the story. There are three rows and two distinct codes. One person can return several books. Two copies can share a title code. Trusting an automated summary enough to skip the check can be a [sign of automation bias](https://doi.org/10.1006/ijhc.1999.0252). For a head count, check dates and a deduplicated tally. Keep names private. See [What Can AI Do for a Product Team?](craft/08-tools-and-ai.md#chart-check).

</details>

## Which instructions helped? {#one-try}

Ten people tried a model for the first time. Five used the old instructions and three finished. Five used the new instructions and two finished. An editor asks how many more would have finished if all ten had started with the new version instead of all ten starting with the old.

Draw ten rows, one per person. Label the columns “Old on first try” and “New on first try”. Make up a number for each person. In ink, mark known finishes with circles and unfinished attempts with crosses. Keep materials and time limits fixed for a given model. Everyone works alone. Nobody is affected by which version someone else gets. Each person has a definite result under each arrangement.

Fill the blanks in pencil. Could the new version win? Erase just the pencil marks. Could the old version win? Find the largest possible win for each. Hand a friend one completed sheet. Tell them what the two kinds of marks mean. Can they recover your winning margin?

<details><summary>Stuck? Find one blank</summary>

Find someone who finished with the old version. What belongs in the other column? If they now try the new version, is it still their first attempt?

</details>

<details><summary>Check the two extremes with two sheets</summary>

Each person gets just one first attempt. The other cell asks [what would have happened with a different version](https://imai.fas.harvard.edu/teaching/files/causal.pdf#page=2). That is a **counterfactual** question. We cannot observe the other result in this trial. We know of three circles on the left and two on the right. Each column has five blanks.

Let the new version win. Fill every blank on the right with a circle and every blank on the left with a cross. The new version gets 2 + 5 = 7 finishes against just 3 for the old. The largest win for the new is 7 − 3 = 4. Reverse those marks. The old gets 3 + 5 = 8 against 2 for the new. The largest win for the old is 8 − 2 = 6.

Both versions could even work equally well for every person. Copy each known mark across its row. Both columns now have five circles. We have found [bounds on the effect](https://imai.fas.harvard.edu/teaching/files/obs.pdf#page=8). Both ends are possible. These observations alone cannot give us a narrower range.

</details>

A friend adds a guarantee. “Nobody who would finish with the old version would fail with the new one.” Take that as a condition. Check every row again. Which extreme can you still reach? Does the original record give you that guarantee?

<details><summary>Check one row before accepting the guarantee</summary>

A circle on the left with a cross on the right breaks the guarantee. Reject those ways of filling the blanks. Keep all ten people. Under the guarantee the old version cannot win. Copying across still gives a tie. The new version can still win by four without breaking the rule in any row. No row had both outcomes recorded. The guarantee is an extra assumption.

</details>

Suppose you want to compare results by difficulty. Erase the pencil marks. Give the same sheet of observed results to two imaginary schools. School A groups pupils by difficulty, then draws lots for versions within each group. School B draws lots for versions first. Pupils read their instructions and then pick a difficulty. Would you request the same breakdown from both schools? Give each school one reason.

<details><summary>Mark when each pupil chose a level</summary>

School A fixes difficulty before the draw. To ask what a switch does at a given level, compare versions within that level. Both need to be represented. Just a few experienced pupils landing together by chance can still distort a small comparison.

At School B the new version might encourage pupils to try harder tasks. Restricting attention to those who picked the hard task might put groups with different experience side by side. It could also hide the change in task choice itself. For the overall effect, start by comparing everyone as originally assigned. Count unfinished attempts too. Which comparison fits depends on [how the groups came about](https://plato.stanford.edu/entries/paradox-simpson/). If you lack that history, say so in your story.

Try this with [a deck of cards](learning_path.md#small-deck). Change only the order of decisions and leave the numbers untouched. See if your friend changes the story.

</details>

<span id="shuffle-ten">**How much does one more finish tell us?**</span> Go back to the ten people. Now everyone builds the same model. Draw five names for the old version, giving each set of five the same chance. The rest use the new version. Decide before seeing the results to count the size of the gap, whichever side leads.

Suppose switching versions would change nobody’s result. Number ten cards. Mark the five actual finishes with circles and the other five with crosses. Shuffle face down and deal five to the old version and the rest to the new one. Count the circles in each hand. Deal a few more times. Can you make a tie?

<details><summary>Exchange the two hands</summary>

The original result was three circles against two, a gap of one. Five circles cannot split evenly. Every deal gives a gap of at least one. What if you had asked in advance whether the old version would lead? Swap hands. Every lead for the old version pairs with a lead for the new one. Each side has a one-in-two chance.

</details>

What if all five circles end up in one hand? First estimate how many ways you could choose the five cards for the old version. How many choices give a gap of five?

<details><summary>Count the orders, then remove the repeats</summary>

There are 10 choices for the first card and 9 for the second. Continue to the fifth for 10 × 9 × 8 × 7 × 6 = 30,240 orders. Each set of five appears in 5 × 4 × 3 × 2 × 1 = 120 orders. That gives 30,240 ÷ 120 = 252 choices. Each determines the other hand too.

A gap of five requires the old version to get all circles or all crosses. The chance is 2 ÷ 252 = 1/126. Every deal gives at least the original gap of one. A gap of five can also arise by chance, but rarely.

To [repeat this draw](https://imai.fas.harvard.edu/teaching/files/tests.pdf#page=3), first assume nobody’s result would change. Then ask how often the gap would be this large or larger. You cannot read 1/126 backward as the probability that the versions make no difference to anyone. If the original draw was within difficulty levels, keep those groups and their quotas when you draw again.

</details>

A friend says, “All I meant was that the total would be the same with all ten on the new version as with all ten on the old.” Can you still leave the same five circles on the same people’s cards through every deal? Change two pencil marks and see.

<details><summary>What separates the two claims?</summary>

Pick two people from the old group. A finished and B did not. Suppose the new version would make A fail and B succeed. Each of the other eight has the same result either way. Assign everyone the same version and five finish either way.

Give A the old version and B the new one. Both finish. With the four circles among the other eight that makes six. Swap A and B and only four finish. If only the totals agree, a deck with five permanent circles can miss both outcomes. Write a line telling the next dealer when to change decks.

</details>

## Next

Choose a question on the [learning path](learning_path.md). Write an assumption and a possible counterexample. If your choice depends on whose interests take priority, compare reasons in [Values](values.md). You can also return to the [Introduction](introduction.md).
