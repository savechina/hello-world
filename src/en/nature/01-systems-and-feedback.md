---
title: Systems and Feedback
path: nature
lang: en
difficulty: foundational
order: 1
prerequisites: []
estimated_read_minutes: 12
concepts:
- nature-case-1
assessment_points:
- check-nature-case-1
models:
- feedback-loops
values:
- rationality
misconceptions:
- Negative feedback always reduces the stock.
sources:
- "OpenStax, College Physics, 14.5, Conduction. https://openstax.org/books/college-physics/pages/14-5-conduction"
- "OpenStax, Chemistry 2e, chapter 5 summary. https://openstax.org/books/chemistry-2e/pages/5-summary"
- "Meadows (2008), Thinking in Systems, publication record. https://www.chelseagreen.com/product/thinking-in-systems/"
- "Wiener (1948), Cybernetics. MIT Press overview. https://mitpress.mit.edu/9780262537841/cybernetics-or-control-and-communication-in-the-animal-and-the-machine/"
- "Black (1934), Stabilized Feedback Amplifiers https://onlinelibrary.wiley.com/doi/abs/10.1002/j.1538-7305.1934.tb00652.x"
- https://donellameadows.org/a-visual-approach-to-leverage-points/
- Senge (1990), The Fifth Discipline. https://books.google.com/books/about/The_Fifth_Discipline.html?id=NmLcAAAACAAJ
- MIT News (2016), Jay Forrester and system dynamics. https://news.mit.edu/2016/professor-emeritus-jay-forrester-digital-computing-system-dynamics-pioneer-dies-1119
- Meadows (2008), Thinking in Systems. https://www.donellameadows.org/wp-content/userfiles/bathtubs101.pdf
---

# Systems and Feedback

## Who This Is For

Why does a room keep swinging from hot to cold? Start with a water tank.

## What You Will Learn

Calculate the water left. Design a test for three valves. One follows the water level, one follows a clock and one sticks.

## Prerequisites and estimated reading time

Nature 1. Estimated reading time: 12 minutes. Start here.

## Opening

Jo marks seven litres with red tape on the school garden tank. A hollow ball floats on the water and can move the inlet valve. After lunch the water is above the tape. Is the float broken? Could a working float allow this? Could a photo settle it?

Start with two minutes you can check. The tank has room to spare and no leaks. It holds five litres at first. Three litres enter and two leave each minute.

> **Stop and Think**: As with the [coin](../math/01-probability-intuition.md#long-run-frequency-is-what-probability-predicts), predict the reading after one minute, then two. What if three litres enter and three leave each minute from the start?

**What did you just discover?** In the first minute, five litres plus three minus two leaves six. Start the next minute with those six. Six plus three minus two leaves seven. If three litres enter and three leave each minute, water keeps moving but the tank still holds five litres.

The stock is the water in the tank now. Flows measure litres entering or leaving per minute. Three in and two out add one litre per minute. Start with the initial amount and add each minute’s change.

## Historical Context

In *Thinking in Systems*, published in 2008, Meadows used a [bathtub to explain stocks and flows](https://www.donellameadows.org/wp-content/userfiles/bathtubs101.pdf). Draw a boundary and track what crosses it.

Replace the tank with a refrigerator factory. Inventory exceeds the target. A request to slow down has reached the factory, yet more units are coming in. Did customers suddenly buy fewer fridges, or are earlier orders still in production? Which two records would you compare?

Compare sales records with the production schedule. In the 1950s Jay Forrester studied orders, inventory, production and staffing at a General Electric appliance plant. He simulated how decisions could produce cycles. Hold weekly sales constant and vary the delay before production adjusts. Would swings in inventory prove demand changed?

Forrester published Industrial Dynamics in 1961. His 1971 book *World Dynamics* modelled population, resources and economic growth. Peter Senge explored how organizations learn in *The Fifth Discipline* in 1990. Those dates rule out 1990 as the start of systems thinking in management. The work on factories came decades earlier.

## Core Concepts

> **Stop and Think**: At seven litres the float sends a signal to reduce inflow. It takes a minute for the valve to move. Three litres still enter and two leave during that minute. Does the water stop at the mark?

**What did you just discover?** Seven plus three minus two leaves eight. Even with a working float, the water overshoots by a litre. Water level affects inflow and inflow affects the level. Feedback loops work this way. Here the narrowing inlet opposes the rise. That is negative feedback.

Harold Black published a paper on using feedback to stabilize amplifiers in 1934. Norbert Wiener’s *Cybernetics*, first published in 1948, brought control and communication in animals and machines together. A book can connect ideas that predate it.

**A hypothesis to test** Valve delay may cause overshoot. Use the same tank and starting volume. Keep the outflow, trigger volume and two inlet settings fixed. Change only the delay before switching settings. Compare peak levels in the first three minutes.

Can we time the response if the first three minutes never reach the trigger?

## Common Misconceptions

“Negative feedback always reduces the stock.”

Reduce inflow from three to two and a half litres a minute. Two still leave. The tank gains 2.5 − 2 = 0.5 litres per minute. It fills more slowly.

Water lifts the float, which narrows the inlet. Inflow changes the level, closing the loop. A broken link lets the float rise without moving the valve. Below the trigger, even a working valve stays still.

## Examples for comparison

In [Financial Cycles](../society/08-financial-cycles.md), trace what happens when you reinvest interest. In [Collaboration and Coordination](../craft/07-collaboration-and-coordination.md), what does each “done” refer to? How would you check whether a change had reached the other person?

### Which way will the level move?

Try an on-off inlet. The tank is half full and draining.

> **Stop and Think**: A float opens an inlet when water falls and closes it when water rises. The outlet stays open. What happens if the float disconnects?

If the inlet sticks shut, water falls. If it sticks open and inflow exceeds outflow, water rises. Both break the same link.

**What did you just discover?** You also need the valve position. Drawing a loop tells you what to measure. It cannot supply the reading.

### Put a minute of delay into the table

Now the inlet switches from three litres a minute to one at seven litres and stays low. Outflow stays at two. Start with five litres and room to spare. After one minute we have six. After two we have seven. Switching immediately leaves seven plus one minus two, or six, after minute three.

A minute of delay leaves the inflow at three for minute three. The tank reaches eight. In minute four it falls to seven. Both systems received the same signal but reached different peaks. Predicting oscillations also requires the rule for reopening.

```mermaid
timeline
    title Tank volume with a one-minute delay
    Start : 5 L
    Minute 1 : 6 L
    Minute 2 : 7 L, signal sent
    Minute 3 : 8 L, inflow reduced
    Minute 4 : 7 L
```

Now choose when to reopen the valve. There are eight litres at the end of minute three. Low flow starts in minute four. What remains at the end of minutes five and six if the valve stays low? What if you check at each minute’s end and switch back to high flow as soon as the tank falls to six litres?

Low flow costs one litre per minute. Starting from eight, the next three readings are 7, 6, 5 litres. Reopening at six adds a litre during minute six, giving 7, 6, 7 litres. Both rules fit every reading through minute five. Check the inflow during minute six or measure the volume at its end to tell them apart.

Extra staff may arrive after a queue clears. Log arrivals and completions each minute. Mark when help was requested and arrived. Count walkouts separately or a shorter queue may look like faster service. After [a dispute](../life/03-emotions-stress-and-resilience.md#what-can-a-slap-on-the-table-tell-us), which duty rosters would you check?

### How far does the temperature fall after shutdown?

At home Jo wants to cool a room from 30°C to 24°C. Even after the cooler switches off, the temperature keeps falling. The tank valve was slow to act. Here the switch has already moved and the reading still changes.

> **Stop and Think**: Suppose the room cools another 2 degrees after shutdown. Your target is 24. Predict the low if you switch off at 24 or 26. What if cooling continues for only half a degree?

The first assumption gives 24 − 2 = 22 and 26 − 2 = 24 degrees. Half a degree instead gives 23.5 and 25.5.

**What did you just discover?** A delayed effect can carry the temperature past the target. Measure the change after shutdown before choosing a cutoff. One cold room cannot identify the cause.

Switch off at 26°C every time. One room reaches the target. The other stays 25.5 − 24 = 1.5°C too warm. What would you measure before borrowing the rule? Back at the tank, measure both the delay and the net inflow per minute.

Temperature does not add like water volume. Combine two cups of water at 24°C with no heat exchange or appreciable work. You still have water at 24°C. Heat measures energy transferred because of a temperature difference. Adding thermometer readings cannot give an energy balance.

### With the window fixed, which path still loops back?

> **Stop and Think**: A window is fixed open. It is hotter outside. The AC increases cooling as the room warms. Draw arrows for the window opening and the AC. Which path leads back?

Warm air entering heats the room, but the opening stays fixed. A warmer room triggers more cooling, which opposes the rise. Redraw the diagram if someone opens the window wider as the room warms.

**What did you just discover?** Temperature, cooling and temperature form a negative loop. For a reinforcing loop through the window setting, warming must cause a wider opening that in turn brings in more heat.

A fixed opening does not guarantee a constant rate of heat transfer. For example, heat flows at steady state more slowly through the same glass pane when the temperature difference across it shrinks, other things equal. We ruled out only a loop through the action of opening the window.

### Which valve makes the rise faster?

Draw two versions of the tank. Both start with five litres. In each, three litres enter and two leave per minute. Check at each minute’s end. At seven litres or above, set A to one litre per minute and B to four. Below seven, use the original setting. Hold each setting for the next minute. Predict both volumes at the end of minute three.

| Time | Tank A (litres) | Tank B (litres) |
|---|---:|---:|
| Start | 5 | 5 |
| End of minute 1 | 5 + 3 − 2 = 6 | 5 + 3 − 2 = 6 |
| End of minute 2 | 6 + 3 − 2 = 7 | 6 + 3 − 2 = 7 |
| End of minute 3 | 7 + 1 − 2 = 6 | 7 + 4 − 2 = 9 |

Trace B with a finger. More water opens the valve wider. Inflow rises and water accumulates faster. A change that feeds back to reinforce the original trend is called positive feedback. A opposes the rise, giving negative feedback. Each valve has only two settings. Once B is fully open, a further rise cannot open it any wider. The signs describe direction. To avoid a spill you might prefer A.

Have someone turn B’s valve up after exactly two minutes regardless of level. The table still fits. Start with four litres. At minute two there are six. The timer triggers a change. The float waits. At minute three the clock gives 6 + 4 − 2 = 8 litres and the float gives 6 + 3 − 2 = 7 litres. Changing the start separates the rules. Measure actual inflow before and after switching to check for a stuck valve.

### How much water after twenty minutes?

Start with 10 litres. Each minute 2 litres enter and 1.5 leave. With no overflow, how much water is there after ten minutes? After twenty? How would you catch a gain mistaken for a total?

<details><summary>Check your starting volume</summary>

Net inflow is 2 − 1.5 = 0.5 litres per minute. In ten minutes, 2 × 10 = 20 litres enter and 1.5 × 10 = 15 leave. The gain is 20 − 15 = 5 litres. Add the initial 10 for a total of 10 + 5 = 15 litres.

In twenty minutes 2 × 20 = 40 litres enter and 1.5 × 20 = 30 leave. The gain is 40 − 30 = 10 litres. Add the initial 10 to get 10 + 10 = 20 litres. Check both gains by multiplying 0.5 litres per minute by the number of minutes.

| Time (min) | In, 2 × t (L) | Out, 1.5 × t (L) | Gain, (2 − 1.5) × t (L) | Stock, 10 + gain (L) |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 10 |
| 10 | 20 | 15 | 5 | 15 |
| 20 | 40 | 30 | 10 | 20 |

The gain is the amount in minus the amount out. Both contain the same time factor. Pull it out to get the difference of the rates times the time. Let t count minutes and S(t) give the volume in litres, starting at S(0) = 10. The inflow rate I is 2 litres per minute, the outflow rate O is 1.5. Combining the last two columns gives

$$S(t) = S(0) + (I-O)t = 10 + 0.5t$$

If you forget this formula, walk back through the table to rebuild it. At ten minutes, 10 + 0.5 × 10 = 15 litres. After a valve switch, restart with the current volume. If the tank fills, account for overflow.

</details>

Restart at 10 litres. Keep the inflow fixed and avoid overflow. Can the opening alone tell you the outflow? It measures 0.75 litres per minute throughout. At 10 and 20 minutes how much more water than in the first run?

<details><summary>Check the differences</summary>

Flow speed matters too. Each minute adds 2 − 0.75 = 1.25 litres. After ten minutes, 10 + 1.25 × 10 = 22.5 litres, up 22.5 − 15 = 7.5. After twenty, 10 + 1.25 × 20 = 35 litres, up 35 − 20 = 15. Check both differences using the outflow saved per minute, 1.5 − 0.75 = 0.75 litres.

</details>

## A Word from the Author

Mark the starting level so the change does not get mistaken for the final amount.

## Practical Takeaways

Design a record for Jo. Give each minute a row with starting volume, inflow, outflow, ending volume, signal and actual valve movement. Start at five. Fill four rows with a one-minute delay, then repeat without delay. Now the delayed tank reads eight litres at minute three and nine at minute four. Write two stories, changing one condition in each. Could a partner distinguish them using your record?

<details><summary>Check two possible fourth minutes</summary>

A valve stuck high gives eight plus three minus two, leaving nine. A valve that switched low while outflow stopped gives eight plus one minus zero, also nine. A column of volumes alone would look identical. Measure what actually entered during minute four to distinguish the two stories.

</details>

Try the record on inventory. What if you reorder whenever a shelf looks empty, even when yesterday’s order is in transit? Add a column for orders due. Two weeks of practice without visible progress? Record practice dates and later attempts at fresh problems separately. If you still get stuck at the same step, check the method.

## Summary & Next Steps

Trace the changing stock and draw the arrows affecting its flows. Follow them back to the start to see whether they oppose or reinforce the change. With a delay, check how strongly the system responds.

**Recall** Draw both flow arrows from memory. Next, can you spot a leader from [a flock turning together](02-complexity-and-emergence.md#can-a-flock-form-without-a-leader)?

## Knowledge check

**Try a new case** Five books return and six leave daily. No other books move. Would more borrowing slots refill the shelf? Design a rule that responds to the number left. Design the rule on your own and show how it adjusts loans to the number left, then mark the least certain step.

<details><summary>Check and retry</summary>

Five returns and six loans leave one fewer book each day. Extra slots put no books back. If loans rise to seven while returns stay at five, the shelf loses two a day.

Six returns would only replace six loans. If fewer than eight remain, try limiting tomorrow’s loans to four. Five returns then add at least one book. With only three returns and four loans the shelf still loses one.

</details>

**Try again** Another shelf starts with ten books. The log shows five returns and six loans each day. After three days you count nine. Should you add two returns?

<details><summary>Check the second attempt</summary>

The log implies a loss of one per day, or three in all. It predicts 10 − 3 = 7 books. The count is 9 − 7 = 2 higher. Two donations fit. So would two loans entered twice each. Flag the discrepancy and check book identifiers, loan slips and receipts before changing any entry.

</details>

**Thinking moves you practiced in this chapter**: Add net inflow to the starting amount minute by minute. Change the start and test one arrow in the loop.
