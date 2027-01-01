---
title: Models and Uncertainty
path: nature
lang: en
difficulty: advanced
order: 7
prerequisites:
- 01-systems-and-feedback.md
estimated_read_minutes: 12
concepts:
- nature-case-7
assessment_points:
- check-nature-case-7
models:
- measurement-error
values:
- critical-thinking
misconceptions:
- Repeated readings remove all errors.
sources:
- "JCGM, International Vocabulary of Metrology, VIM 3, §2.16 Measurement error. https://jcgm.bipm.org/vim/en/2.16.html"
- "Matthew Edney (2026), Maps, Territory, and Self-Reflexivity, December 1931 Lecture. Korzybski, Science and Sanity, Supplement III, pp. 750\u2013751. https://www.mappingasprocess.net/blog/2026/3/13/maps-territory-and-self-reflexivity-confusions-ofbyabout-korzybski"
- "Institute of General Semantics, Frequently Asked Questions. https://www.generalsemantics.org/Frequently-Asked-Questions"
- "MedlinePlus, How to Understand Your Lab Results. https://medlineplus.gov/lab-tests/how-to-understand-your-lab-results/"
- "Delamater et al. (2019), Complexity of the Basic Reproduction Number. https://pubmed.ncbi.nlm.nih.gov/30560777/"
- "Introduction to mathematical epidemiology, historical overview. https://pmc.ncbi.nlm.nih.gov/articles/PMC7123284/"
- "OpenStax, Principles of Microeconomics 3e, §6.3, Behavioral Economics. https://openstax.org/books/principles-microeconomics-3e/pages/6-3-behavioral-economics-an-alternative-framework-for-consumer-choice"
- "OpenStax, Physics, §1.1, Physics Definitions and Applications. https://openstax.org/books/physics/pages/1-1-physics-definitions-and-applications"
- "Box (1979), Robustness in the Strategy of Scientific Model Building, pp. 202–203. https://gwern.net/doc/statistics/decision/1979-box.pdf#page=2"
- "G. T. Fechner (1860), Elements of Psychophysics, excerpts in English (1912). https://psychclassics.yorku.ca/Fechner/"
- OpenStax, Psychology 2e (2020), §5.1. https://openstax.org/books/psychology-2e/pages/5-1-sensation-versus-perception
- https://itl.nist.gov/div898/handbook/mpc/section3/mpc31.htm
- "Hyndman & Athanasopoulos, Forecasting: Principles and Practice, ch. 5, training and test sets. https://otexts.com/fpp3/toolbox.html"
- Korzybski (1933), Science and Sanity, p. 58, excerpt at the Institute of General Semantics. https://www.generalsemantics.org/event-4967707
- Joshua M. Epstein (2008), Why Model? https://www.jasss.org/11/4/12.html
- Simultaneous lightness contrast (2013). https://pubmed.ncbi.nlm.nih.gov/23664881/
---

# Models and Uncertainty

## Who This Is For

You and a friend are choosing a display board. The same grey samples look different to each of you.

## What You Will Learn

From grey patches to a walk, find observations that can separate two explanations. Choose a rule and test it on fresh records.

## Prerequisites and estimated reading time

Nature 7. Estimated reading time: 12 minutes. Review [Systems](01-systems-and-feedback.md).

## Opening

Look at the two small squares. Write down which seems lighter. “The same” and “unsure” are possible answers too. If the picture is unavailable, try Zhou’s letter cards below.

![A grey square on a dark field and one on a pale field](../../images/grey-surround.svg)

> **Stop and Think**: If these were paper squares, how would you tell whether a difference follows the paper or the surround? Draw your next arrangement.

Swap the papers. If the left still looks lighter, the surround, lighting or position could matter. Keep one card in place and change only its surround. To compare the papers themselves, put each in the same spot in turn. Measure reflected light with the same surround, lighting and angle.

**What did you just discover?** When both paper and background change, either could matter. If one card’s reading barely changes but reports repeatedly follow the background, the surround may affect the judgment.

<details><summary>Check the two grey squares</summary>

![Both squares keep their positions and colour settings against one mid-grey background](../../images/grey-common.svg)

All four small squares across the two pictures have the same colour setting. Red, green and blue each have the value 128. That checks the drawing. It cannot guarantee that both sides of the screen emit equal light or tell you how they look. Record no difference if that is what you saw.

</details>

## Historical Context

In 1860 Gustav Fechner explored how physical stimuli relate to experience in Elements of Psychophysics. That relationship is the subject of psychophysics. Give the grey cards two columns, one for the meter reading and one for which card looks lighter.

## Core Concepts

A reference panel should give a reading of ten units. The meter gives 12, 12 and 12.

> **Stop and Think**: Add the readings and divide by three. How far is the result from ten? How will a fourth reading of twelve change it?

**What did you just discover?** First 36 ÷ 3 = 12, then 48 ÷ 4 = 12. The readings are steady. Subtract the reference value from the measured value to find the **measurement error**. Here 12 − 10 = +2 units. Will another panel also read two high?

Light reaches the retina at the back of the eye. Its light-sensitive cells convert light into electrical signals. This is where visual **sensation** begins. Seeing a patch as pale grey may draw on information from the surround as well as the patch. Organizing and interpreting sensory information is **perception**. A report of which patch looks lighter cannot locate the step in the visual system responsible for the difference.

**A hypothesis to test** If the surround affects perceived lightness, reversing the change may reverse the effect. Have a second observer view the backgrounds in the opposite order and record each judgment.

Use the distinction between [sensation and perception](https://openstax.org/books/psychology-2e/pages/5-1-sensation-versus-perception). What can the meter tell you, and what would you have to ask the observer?

### Did the grey letters change?

The same grey letters are mounted first on a white board and then on a black one. The meter reads 40 on the letters each time. Zhou says they look lighter on black. One friend blames the meter, another blames Zhou. How would you check both records?

<details><summary>Separate the readings from the reports</summary>

Check the meter against a standard. Keep the letters, lighting and viewpoint fixed. Change only the surround. Avoid hints. Reverse the order and repeat. If judgments alone keep following the background, consider its influence. If readings change too, check lighting and reflections. Compare “The meter read 40” with “The letters looked lighter to Zhou on black”. A meter cannot report what Zhou saw.

</details>

## Common Misconceptions

“Repeated readings remove all errors.”

Ten readings of twelve on the ten-unit panel still average twelve. Would a ten next time erase the earlier errors? Write two separately testable [factual claims](../philosophy/02-arguments-and-reasoning.md#a-factual-claim-can-be-wrong).

A map locates each junction and gives road lengths but omits gate hours. It may give the shortest route. What else must you check before using it at night? As with the grey squares, does measuring one thing well answer a different question?

Even if all the lab results on a checkup report fall within their reference ranges, they cannot guarantee good health. Now open the [bookstall’s double-entry ledger](../society/06-money-credit-and-debt.md#can-a-balanced-entry-be-wrong). If you miss a whole purchase, will total debits and credits still match?

## Examples for comparison

In [Knowledge and Expertise](../philosophy/05-knowledge-and-expertise.md), if the clock is right at noon, can you count on it an hour later? In [the chapter on emotions, stress and resilience](../life/03-emotions-stress-and-resilience.md), how much can your inbox tell you about the person who has yet to reply?

### Which map needs correction?

A scale map gives four hundred metres. At eighty metres a minute, divide four hundred by eighty to predict five minutes. You take nine. The four-minute error exceeds a two-minute tolerance.

If you walked for five and waited at lights for four, a waiting term explains the gap. If you never stopped and the actual route is 720 metres, check route or scale. At eighty per minute, 720 also gives nine.

You might walk more slowly. Measure distance and time walking and waiting separately. Should you change the map, pace or wait? Modelling means choosing conditions and stating how they combine. What would you change if a [float reacted a minute late](01-systems-and-feedback.md#put-a-minute-of-delay-into-the-table)?

### Check the alley before taking a detour

You open a map app, enter your destination, and it gives you a route. You follow it, only to find the road is under construction and you cannot pass. Was the map wrong? Or did reality change?

> **Stop and Think**: A map suggests a five-minute shortcut. A barrier blocks the alley today. How could you distinguish a bad map, a temporary closure and a wrong turn?

Check the street name and location, then the dates and restrictions on the barrier. If the closure lasts one day, yesterday’s route and today’s detour could both make sense.

**What did you just discover?** Check which time, place and mode of travel the map describes. Changing one condition can change whether a route works.

### Where can a good map fail?

Switch from a street view to a rail diagram. Trees, steps and weather may all disappear. Choosing what matters to a question is abstraction. Take a pushchair and suddenly steps at the exit matter.

A transit diagram spaces stops evenly to make transfers easy to see. Measuring walking time with a ruler assumes printed lengths track real distances. Ask what the model omits, where it has been checked and which trip might expose a failure. Two neighboring stops across a river may require a long walk to a bridge. The detour defeats the time estimate while leaving the transfer information useful.

In a 1931 conference paper Alfred Korzybski used the relative positions of three cities. In Science and Sanity (1933) he introduced general semantics. A map can help by preserving some relationships. It can guide transfers without making equal lengths on paper equal walking distances.

In 1979 statistician George Box described models as imperfect but sometimes useful. Leaving out a tree may cost you nothing on a train transfer. Leaving out a bridge could cost you the train. Would the omission put your estimate outside the two minutes you can afford?

Newtonian mechanics usually works for slow tiles on Earth. Near the speed of light that approximation breaks down. Some models of shopping assume that people weigh all their options. Would that account suffice if moving one choice to the top of a list changed what people picked?

In Why Model? Joshua Epstein distinguishes explanation from prediction. Adding four minutes at the light to five minutes of walking accounts for today’s nine minutes. Will you wait four minutes tomorrow? Write down your forecast before leaving and time the wait separately. Fitting today’s trip has yet to test tomorrow’s forecast.

You expect a four-minute wait each time. A friend expects two. Both allow five minutes for walking. Agree to count minutes early or late as positive and an exact arrival as zero. The smaller total over three trips wins. Write both forecasts before opening the log.

<details><summary>Check the next three trips</summary>

The trips took 6, 8 and 10 minutes. Your forecast of 9 minutes gives total error 3 + 1 + 1 = 5 minutes. Your friend’s 7 minutes gives 1 + 1 + 3 = 5 minutes. You tie. Who would win if you counted only the first trip?

After seeing the log, your friend changes the forecast to 8 minutes and gets 2 + 0 + 2 = 4 minutes. Test this forecast on trips unused when setting the rules. The three trips that helped set the new forecast cannot serve as fresh tests.

Fix the forecasts at 7, 8 and 9 minutes. Three new trips all take six minutes. Work out each total error. How long did you wait?

</details>

<details><summary>Check the revised forecast on fresh trips</summary>

Under the same rule, predicting seven costs 3 × 1 = 3 minutes, eight costs 3 × 2 = 6 and nine costs 3 × 3 = 9. Seven wins this time. You might have walked five minutes and waited one, or walked six minutes without stopping. Time the wait separately. Three lucky green lights might tell you little about a route with many red lights.

</details>

### Should you always subtract two?

A reference panel has a known value of ten units. The meter reads twelve. Jo writes “Always subtract two” on the case. A friend suspects the meter multiplies every value by 1.2. Both stories fit twelve. You may borrow one more reference panel. Which value would you choose?

Try twenty. A fixed offset predicts 20 + 2 = 22. A fixed multiplier predicts 20 × 1.2 = 24. Uncover the display. Repeated readings of twenty-four challenge the note if the scatter and reference uncertainty are both much smaller than one unit. What if you see twenty-three? Check the smallest difference the instrument can resolve and repeat under the same conditions. You may need a third explanation.

Calibration compares readings with known standards to establish their relationship. One point directly checks the difference only there. Even if the multiplier fits both panels, check another standard before relying on it far outside that range.

### When does the third generation arrive?

Ronald Ross discussed epidemic thresholds in 1911. In 1927 Kermack and McKendrick distinguished susceptible, infected and removed people. A curve labelled only “people” leaves open which group it counts.

Check the time axis on paper. Draw two trees starting on day zero. Each dot sprouts two branches with a new dot at each tip. A friend says generation three must appear on day three. Can you put times on the branches that show otherwise?

Check the time unit on a paper tree. Start with one dot at generation zero. Each dot connects to two new dots in the next generation. The next three rows contain 2, 4 and 8 new dots. Draw a row every two days and generation three falls on day six. Draw one every four days and it falls on day twelve.

The counts match but the dates differ. Real intervals vary and generations may overlap. A generation number alone cannot tell you the date.

On day six, the third generation appears in the first drawing. In the second, even generation two has yet to appear. To put the tree on a calendar, find the duration of each link.

### Does the third generation give twenty seven or forty?

Now give each point three new branches. From one starting point the next generations add 3, 9 and 27 points. Two readers count 27 and 40 on the same page. Circle what each counted.

Generation three alone gives 9 × 3 = 27. Include the starting point and earlier generations and you get 1 + 3 + 9 + 27 = 40. Check whether a figure counts new points or all points so far.

An average of three can include points with no branches. It guarantees neither three per person nor three per day.

### Will a notice cross the bridge?

Draw two separate triangles. Each corner is a student, each line a direct contact. If the notice starts on the left, who can receive it on the right?

Add one link between [the triangles](06-networks-and-contagion.md). If both people at the bridge pass on the notice, it can cross. If one misses it, the route exists but the message may stall. Probabilistic thinking separates the chance to receive a message from the chance of passing it on.

Classmates who fell ill the same day might have attended the same event elsewhere. Label seating, dates and any documented transmission separately. A seating plan alone cannot identify a source.

## A Word from the Author

I’d borrow the second panel. Ten trials on the first can test consistency. A different panel gives the guesses a chance to disagree.

## Practical Takeaways

Make columns for reference value, reading, judgment and background. Label gaps “unmeasured”. Name a possible error per column. As in [the club vote](02-complexity-and-emergence.md#can-a-unanimous-vote-reveal-the-first-choices), record judgments separately before comparing. Draw a new picture to challenge one explanation.

## Summary & Next Steps

Swapping backgrounds helps trace a difference. Check meter error separately. Test a correction on fresh data. Which observation of [circling ants](02-complexity-and-emergence.md#does-a-ring-prove-imitation) would you save?

**Recall**  After the swap, the same side still looks brighter. What would you check next?

## Knowledge check

**Try a new case** A ten-minute walk takes fifteen. Suggest two explanations. Which extra record could distinguish them? Answer unaided, mark the least certain step, and write which extra record each explanation needs.

<details><summary>Check and retry</summary>

Check the route and the timing points. Suppose 600 metres at 60 metres per minute gives 600 ÷ 60 = 10 minutes. Wait five more and the trip takes fifteen. Walk without stopping at 40 metres per minute, two thirds of the expected pace, and 600 ÷ 40 = 15 minutes too.

Time movement and stops separately and measure the distance. The explanations predict the same total time but different waiting times.

</details>

**Try again** Trips of one and three kilometers both take five extra minutes. Would you first check a fixed wait or walking pace?

<details><summary>Check the second attempt</summary>

First check for a shared five-minute wait. A uniform extra five minutes per kilometre would add 3 × 5 = 15 minutes on the longer route. Two different delays could each take five. Time each section and try a route that bypasses the waiting point.

</details>

**Thinking moves you practiced in this chapter**: Swap positions while keeping measurement conditions comparable.
