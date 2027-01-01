---
title: "Nature · Frontier & Expert Perspective"
path: nature
lang: en
kind: frontier
as_of: "2026-12-28"
sources:
  - "Gompert, EstD.R, lines 53–59 https://github.com/zgompert/RepeatableEvolution/blob/64b582df9f20b57d5d1329b88b76491459ed04a6/EstD.R#L53-L59"
  - "Nosil et al. (2024), Data S1, FH, 2017–2019 https://pmc.ncbi.nlm.nih.gov/articles/PMC11122682/#supplementary-material2"
  - "Czaczkes et al. (2016), Trail pheromone and route memory, S1 Table, raw data https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0149720#pone.0149720.s002"
  - "Bo-Hua Sun (2020), Scaling law for the propagation speed of domino toppling, Table IV and eq. (11). https://doi.org/10.1063/5.0017928"
  - "Tinbergen’s four questions, Evolution, Medicine, and Public Health. https://pmc.ncbi.nlm.nih.gov/articles/PMC6343817/"
  - "Meadows (1999), Leverage Points, the structure of information flows. https://donellameadows.org/wp-content/userfiles/Leverage_Points.pdf"
  - "Federal Reserve, 2026 Stress Test Scenarios. https://www.federalreserve.gov/publications/2026-stress-test-scenarios.htm"
  - "ECMWF, Verification of probability forecasts, the Brier score. https://www.ecmwf.int/sites/default/files/elibrary/2007/15489-verification-probability-forecasts.pdf#page=15"
  - "ECMWF, IFS 50r1 and AIFS v2 (12 May 2026). https://www.ecmwf.int/en/about/media-centre/news/2026/ifs-cycle-50r1-aifsv2-live"
  - "Lorenz (1963), Deterministic Nonperiodic Flow. https://journals.ametsoc.org/abstract/journals/atsc/20/2/1520-0469_1963_020_0130_dnf_2_0_co_2.xml"
  - "Nosil et al. (2024), Evolution repeats itself in replicate long-term studies in the wild. https://doi.org/10.1126/sciadv.adl3149"
  - "Grant and Grant (2002), Unpredictable evolution in a 30-year study of Darwin’s finches. https://pubmed.ncbi.nlm.nih.gov/11976447/"
  - "ECMWF, Ensemble AI forecasts become operational (2025). https://www.ecmwf.int/en/about/media-centre/news/2025/ecmwfs-ensemble-ai-forecasts-become-operational"
  - "Barabási, Network Science, ch. 2, Graph Theory. https://www.networksciencebook.com/chapter/2/"
  - "Holme & Saramäki, Temporal networks, Time-respecting paths and reachability. https://arxiv.org/pdf/1108.1780"
  - "OpenStax, Concepts of Biology 11.2. https://openstax.org/books/concepts-biology/pages/11-2-mechanisms-of-evolution"
  - "ECMWF, Quantifying forecast uncertainty. https://www.ecmwf.int/en/research/modelling-and-prediction/quantifying-forecast-uncertainty"
  - "Meadows, Donella H., Thinking in Systems: A Primer (2008)"
  - "Barabási, Albert-László, Network Science (2016)"
  - "Anderson, Roy M. & May, Robert M., Infectious Diseases of Humans (1991)"
---

# Nature · Frontier & Expert Perspective

The gardener asks whether to water on Wednesday. The head teacher asks how many wet days to expect next month. Would one forecast answer both? After the nine Nature chapters, give each prediction a time horizon and an acceptable error.

## Frontier Academic Questions

### Can complex systems be predicted?

The hour of rain next Wednesday and the number of wet days next month need different tests. In 1963 Edward Lorenz studied equations where two very similar starts could lead to very different states. Such sensitivity is one clue to chaos. A small measurement error may grow enough to spoil a detailed forecast. Longer-term statistics deserve a separate test.

Start with ten and eleven and double each number every round. The gap grows from one to two, four, eight and after ten rounds to 1,024. Plot the next value against the current one and the points lie on a straight line. Even this linear rule magnifies error. Divergence alone cannot establish chaos.

Add feedback. Let one bean stand for the initial gap of one unit. Count the beans at the start of a round. Double the pile, then remove as many as you counted. Try two changes separately. Remove only half the opening count, or remove the previous round’s opening count, removing nothing in round one. Draw fractional beans on paper. Which pile is largest after three rounds?

<details><summary>Check the opening and closing counts</summary>

Removing the whole opening count leaves 1 × 2 − 1 = 1. It stays at one. Removing half leaves 2 − 0.5 = 1.5, then 3 − 0.75 = 2.25, then 4.5 − 1.125 = 3.375.

With a delay, two remain after round one. Subtract the first opening count in round two, leaving 2 × 2 − 1 = 3. In round three subtract two, leaving 3 × 2 − 2 = 4. This pile leads after three rounds. Go two more rounds. Does it still lead? Check your diagram for the strength and timing of the feedback.

</details>

The beans show how the rules work. Would more data buy another day of useful weather forecasts? Agree on a tolerance. Compare both models on the same dates, held out of training and tuning. Check one, two and three days ahead separately. What result would make you withdraw your prediction?

Ten forecasts for the same site each give a 40% chance of rain that day. Rain meets the same threshold on four days. With only this total, could you check whether it rained on Wednesday?

<details><summary>Check the rainy days</summary>

The observed share is 4/10 = 40%, matching the forecast value for this set. Move all four rainy days to different dates and the total still fits. Without dates you cannot check a particular day. Ten cases give little precision. Collect more comparable forecasts and check the 30% and 70% groups separately. To check the moment you left home, you would also need times within the day.

</details>

### Where is the next breakthrough in network science?

A, B, C and D stand in a line. Each neighbouring pair meets once. No other pairs meet. Only A knows the news at first. Anyone who knows tells the other person at a meeting and remembers all day. Schedule one meeting each at nine, ten and eleven. Can you make the news reach D in one schedule and miss D in another?

<details><summary>Check the order of three meetings</summary>

Let A meet B, then B meet C, then C meet D. B learns at nine, C at ten and D at eleven. Reverse the order. Neither C nor D knows the news when they meet. B hears it only at eleven, too late to tell C.

Draw a dot for each person and a line for each pair that met. The number of neighbours of a dot is its degree. Both schedules give the same graph. The degrees are 1, 2, 2, 1 and the path from A to D has three edges. Those numbers alone cannot tell you whether D heard the news.

</details>

For news to follow this path, contacts must occur in transmission order. Even with the right timing, you cannot assume real people will pass it on. If the log gives only the date, which meetings would you check for exact times?

List the schedules. There are three choices for the first meeting, two for the second and one for the last. Only A with B, then B with C, then C with D works. Is the chance one in six? You can divide one by six if all six schedules are equally likely. For meetings fixed by a timetable, check the timetable.

Number four dots. Draw one line for each pair, 1 and 2, 1 and 3, 2 and 3, then 2 and 4. Write down each degree and add them up. Someone tallied the last line against dots 1 and 4. Can you spot that mistake by checking just the sum?

<details><summary>Follow each line to both ends</summary>

Dot 1 touches 2 and 3. Dot 2 touches 1, 3 and 4. The degrees in order are 2, 3, 2, 1. Each line has two ends, so four lines give eight marks in all. The same argument works for a hundred lines.

With the wrong endpoint the list reads 3, 2, 2, 1. The sum is still eight. If you want to tell the person with the most neighbours first, will both lists send you to the same person? Try the example near Image 2.2 in Barabási’s *Network Science*. Match each end of the line to the dot that gets a mark.

</details>

### Is evolution predictable?

Dark beetles leave more offspring. Can we predict the next generation’s colours? Check inheritance, migration and chance variation. Persistent selection can favor a heritable trait. Changing environments, available variation and chance all affect how far a prediction holds. Check the [beetle photograph](04-evolution-and-genetics.md#how-many-copies-of-a-are-behind-three-dark-beetles). Can you count the copies of each gene variant from colour alone?

Compare two field records. In two species of Darwin’s finches, the Grants observed shifts in the direction of selection as conditions changed. Body and beak traits after thirty years were not predictable at the outset. In ten long field studies of stick insects, each spanning at least a decade, Nosil and colleagues reported repeated rises and falls in the shares of existing stripe patterns. Predicting proportions among existing forms differs from predicting the arrival of new ones.

<span id="stripe-check">The school paper needs a graph of the share of stick insects with stripes.</span> These counts come from site FH in [the public data](https://pmc.ncbi.nlm.nih.gov/articles/PMC11122682/#supplementary-material2). Compare striped and unstriped green insects here. Keep the dark ones separate. Plot the three percentages and write a caption before opening either note. Who belongs in the denominator?

| Year | Striped | Unstriped | Dark |
|---|---:|---:|---:|
| 2017 | 758 | 48 | 98 |
| 2018 | 144 | 9 | 3 |
| 2019 | 450 | 42 | 47 |

<details><summary>Read a submission and decide whether to print it</summary>

Suppose an AI writes, “The striped share plunged to about 6.54% in 2018 and rebounded the next year.” Row 94 really does list 0.06535947712 in the proportion column. Check the claim against your graph. Where would you look next to explain any difference?

</details>

<details><summary>Compare the counts with the researchers’ public calculation</summary>

The [analysis code](https://github.com/zgompert/RepeatableEvolution/blob/64b582df9f20b57d5d1329b88b76491459ed04a6/EstD.R#L53-L59) adds up striped and unstriped counts separately by site and year. It divides the striped count by the sum of those two counts. FH has one row for each of these three years. In 2018 the denominator is 144 + 9 = 153, giving 144 ÷ 153 ≈ 94.12%. Even including the three dark insects gives 144 ÷ 156 ≈ 92.31%, leaving 6.54% unexplained.

In 2017 we get 758 ÷ 806 ≈ 94.04%. In 2019 we get 450 ÷ 492 ≈ 91.46%. By the counts, the first two shares are close and the third is slightly lower. The striped count fell from 758 to 144 as the number in the comparison also fell sharply.

I would hold the caption and ask for the original tally sheet. We can redraw the line from the counts. We still cannot tell which column reflects the field tally, or settle a long-term pattern across ten sites with three rows. Design a blank row for a friend to fill in from your graph. Which fields would send them back to the original records?

</details>

## Industry & Practice Progress

The European Centre for Medium-Range Weather Forecasts (ECMWF) makes several forecasts for one place and time. Varying starting conditions and model assumptions gives a set of forecasts called an ensemble. Wide disagreement can reveal sensitivity. Close agreement can also hide a shared omission.

In July 2025 ECMWF began running an AI ensemble forecast alongside its physics-based system. Running both systems does not establish a winner for every location. On 12 May 2026 the centre updated both. Why log the version as well as the forecast date?

Try two forecasts for a school sports weekend. Both are issued two days ahead for the same field. A gives Saturday and Sunday rain chances of 80% and 20%. B gives 20% and 80%. Both average 50%. Is the number of rainy days enough to choose a winner?

Agree on the score first. Record 1 if rain meets a set threshold, 0 otherwise. For each day subtract that observation from the forecast probability, then multiply the difference by itself so opposite errors cannot cancel. Add the two results and divide by two. Lower is better. Try a weekend when only Saturday meets the threshold. What if only Sunday meets the threshold?

<details><summary>Check the two rain forecasts</summary>

Suppose only Saturday qualifies. A misses by 0.8 − 1 = −0.2 on Saturday. Squaring gives 0.04. On Sunday the difference is 0.2 − 0 = 0.2, again giving 0.04. The mean is (0.04 + 0.04) ÷ 2 = 0.04. B misses by −0.8 and 0.8. Its mean is (0.64 + 0.64) ÷ 2 = 0.64. A scores lower. Swap the rainy day and the scores trade places.

For a yes-or-no event this mean is called the Brier score. Try a third system that always gives 50%. What score would you use as your benchmark? The error has magnitude 0.5 either way, so the mean is 0.5 × 0.5 = 0.25. Two days check the arithmetic. To compare real systems, keep the rule fixed over many new dates left out of model development.

</details>

Change the question. Even without an exact rain forecast, could everyone get indoors in time if it poured for an hour? Financial stress tests ask similar questions. In 2026 the US Federal Reserve considered a hypothetical severe recession, estimating bank losses and remaining capital, a buffer against losses. The scenario did not predict a recession.

Compare message arrival times predicted from daily and hourly contact logs with actual receipts. In evolution, even counting copies of gene variants each generation leaves alternatives. Frequency changes can reflect selection, migration or random drift. What else would you need in [the beetle family diagram](04-evolution-and-genetics.md#forty-descendants-in-either-case)?

## How Experts Learn & Judge

**Cover the last row and make a prediction.** In [the domino example](06-networks-and-contagion.md#if-every-length-quadruples-does-the-speed-quadruple) we multiplied every length by four. What if we change only the gap? In Table IV of Bo-Hua Sun’s 2020 paper the tiles are 5.58 cm tall and 0.85 cm thick. At gaps of 1 and 2 cm the wave moved at 66.4 and 77 cm/s respectively. Start with just those rows.

Suppose each extra centimetre adds the same amount to the speed. What do you predict at 3 cm? Now try the paper’s approximation with tile size and coefficient fixed. Speed varies with the square root of the gap. Starting at the first row, tripling the gap multiplies speed by about 1.73, since 1.73 × 1.73 is close to 3. Write down both speeds. Agree to compare the size of each miss in cm/s.

<details><summary>Uncover the third row of Table IV</summary>

The third row reports 93 cm/s. Equal increments give 77 − 66.4 = 10.6, then 77 + 10.6 = 87.6, a miss of 5.4 below. The square root rule starting at row one gives 66.4 × 1.73, about 115, roughly 22 too high. Equal increments come closer on this row.

The guesses drew on different information. The first used two rows. The second set its scale using only the first. The published fit already used row three, even though you hid it. For a fairer trial, let both methods use the first two rows, specify how to score the errors and ask someone to measure new gaps neither has seen. How will you record a wave that stops halfway? Record whether each wave arrived. Compare full-course speeds only for waves that arrived.

</details>

<a id="choose-gap"></a>

**One more row. Which gap?** The wave of falling dominoes travelled at 66.4 cm/s with a 1 cm gap and at 77 cm/s with a 2 cm gap. You have two spacers, 1.5 cm and 2.5 cm wide. Suppose the wave can reach the end in either setup and the speed measurements have similar errors. You want one trial that helps tell the rules apart. Pick a spacer first. Check your choice using the agreement below.

Both rules now use the first two rows. Keep the increase of 10.6 cm/s per extra centimetre for the first rule. For the square root rule, estimate the speed at 1 cm. The first row gives 66.4. The second gives 77 at twice the gap. Divide by $\sqrt{2}$ to work back to 1 cm, getting about 54.4. We choose to give the two estimates equal weight. Their average is $(66.4+54.4)÷2=60.4$ cm/s, using the rounded values.

<details><summary>Compare how far apart the predictions are</summary>

At 1.5 cm the first rule gives $66.4+10.6×0.5=71.7$. The second gives $60.4×\sqrt{1.5}≈74.0$. The predictions differ by about 2.3 cm/s.

At 2.5 cm the first gives $77+10.6×0.5=82.3$. The second gives $60.4×\sqrt{2.5}≈95.5$. They differ by about 13.2 cm/s. I would try 2.5 cm first. Greater disagreement leaves the question of accuracy open.

</details>

With your own tiles, repeat the first two measurements using one table and one set of tiles. Put both predictions on the back of a sheet. Have a partner use the front to record the gap, measured stretch, elapsed time and whether the wave reached the end. If all they wrote was “stopped at tile eight”, can you judge the two speed predictions? Keep that record. Investigate what makes a wave stop separately.

Meadows lists changing information flows as a way to change a system. Suppose C meets D before B every day. Let A post the notice where C will pass before meeting D. What if C never looks? Decide who could change the schedule and how you would check the result. A possible intervention still needs testing.

Give B one more neighbour, Lee. At most three links can join B’s neighbours A, C and Lee to one another. If only A and Lee are linked, the fraction is one third. This is B’s local clustering coefficient, a measure of how tightly the neighbours connect. It cannot give meeting dates. Circle the triangle A, B, Lee. Circle C and D together. Which edge connects the two groups?

Listen to a singing bird. How does it produce the sound? If the song is learned, how does it learn it while growing up? These proximate questions concern mechanism and individual development. How has the song changed among related species? When might this way of singing help leave more offspring? Those are questions of evolutionary history and possible adaptive function. To study learning, compare recordings across ages in the same bird. To study reproductive consequences, compare songs and offspring records across birds and check alternatives such as age.

<span id="both-forks">In a maze with two forks, how many trips had two correct turns?</span> Try the [public records](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0149720#pone.0149720.s002) for black garden ants. Pick the two groups that could choose at each fork during practice. Scent marks could build up in one group. In the other they were cleared each time. Neither had marks on the seventh trip.

Start with the group that could leave marks. Of 80 rows for trip seven, five are blank at both forks. In the remaining 75 rows the first choice was correct 35 times and the second 50 times. A classmate says, “Both must have been correct 35 times.” Can you arrange these ticks in two different tables? What are the fewest and the most rows that can have two ticks?

<details><summary>Separate the ticks as far as possible, then line them up</summary>

The second column has 50 ticks, leaving 75 − 50 = 25 rows unticked. Put the first column’s ticks in those rows first. The remaining 35 − 25 = 10 must overlap. For the other extreme, put all 35 first ticks in rows with second ticks. Both layouts use all the ticks. The number of pairs can be as low as 10 or as high as 35.

To find the actual count, keep the two decisions on each trip together. Columns M and N in the workbook both show 1 on 24 rows. Only the first was correct on 35 − 24 = 11 rows and only the second on 50 − 24 = 26 rows. That leaves 75 − 24 − 11 − 26 = 14 rows with two wrong turns. The five blank rows are separate. We cannot count them as two wrong turns.

</details>

Now take the group whose marks were cleared during practice. On trip seven, six of 75 rows are blank at both forks. The first choice was again correct 35 times, the second 51 times and both on the same trip 23 times. Rank the groups by the number of trips with two correct choices. Would the ranking hold for percentages? Choose your denominators and write a sentence for the school paper.

<details><summary>Check the denominators and design the next record</summary>

Count rows with both choices recorded. The first group has 24 ÷ 75 = 32%. The other has 75 − 6 = 69 rows, with 23 ÷ 69 = 1/3, about 33.3%. Even the two counts of 35 give different rates when divided by 75 and 69. This comparison covers just the recorded choices in these two groups. Ants can share a colony. These rates alone cannot show that scent impairs learning.

At the [library desk](../learning_path.md#desk-swap), volunteers sorted the books into the right boxes on eight of ten handoffs and recorded the correct book number on seven. How many complete successes can you guarantee? What is the most there could be? Draw a form so the next volunteer need not guess. Try sorting each column separately. What did you lose?

</details>

<details><summary>Test the form on two possible sets of handoffs</summary>

Tick the first eight of ten rows for sorting. If you tick the last seven for book numbers, rows 4 through 8 overlap, giving five pairs. Tick the first seven instead and you get seven. At most seven book numbers were right. At least 8 − (10 − 7) = 5 handoffs got both steps right. Give each handoff its own row and ID. Allow correct, incorrect and unseen for each step. Move just the seven book-number ticks to the top of the first form. Five successes turn into seven because you joined steps from different handoffs.

</details>

## Sources

- [Nosil et al. (2024), Data S1, FH, 2017–2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC11122682/#supplementary-material2)
- [Gompert, EstD.R, lines 53–59](https://github.com/zgompert/RepeatableEvolution/blob/64b582df9f20b57d5d1329b88b76491459ed04a6/EstD.R#L53-L59)
- [Czaczkes et al. (2016), Trail pheromone and route memory, S1 Table, raw data](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0149720#pone.0149720.s002)
- [Bo-Hua Sun (2020), Scaling law for the propagation speed of domino toppling, Table IV and eq. (11)](https://doi.org/10.1063/5.0017928)
- [Tinbergen’s four questions, Evolution, Medicine, and Public Health](https://pmc.ncbi.nlm.nih.gov/articles/PMC6343817/)
- [Meadows (1999), Leverage Points, the structure of information flows](https://donellameadows.org/wp-content/userfiles/Leverage_Points.pdf)
- [Federal Reserve, 2026 Stress Test Scenarios](https://www.federalreserve.gov/publications/2026-stress-test-scenarios.htm)
- [ECMWF, Verification of probability forecasts, the Brier score](https://www.ecmwf.int/sites/default/files/elibrary/2007/15489-verification-probability-forecasts.pdf#page=15)
- [ECMWF, IFS 50r1 and AIFS v2 (12 May 2026)](https://www.ecmwf.int/en/about/media-centre/news/2026/ifs-cycle-50r1-aifsv2-live)
- [Lorenz (1963), Deterministic Nonperiodic Flow](https://journals.ametsoc.org/abstract/journals/atsc/20/2/1520-0469_1963_020_0130_dnf_2_0_co_2.xml)
- [Nosil et al. (2024), Evolution repeats itself in replicate long-term studies in the wild](https://doi.org/10.1126/sciadv.adl3149)
- [Grant and Grant (2002), Unpredictable evolution in a 30-year study of Darwin’s finches](https://pubmed.ncbi.nlm.nih.gov/11976447/)
- [ECMWF, Ensemble AI forecasts become operational (2025)](https://www.ecmwf.int/en/about/media-centre/news/2025/ecmwfs-ensemble-ai-forecasts-become-operational)
- [Barabási, Network Science, ch. 2, Graph Theory.](https://www.networksciencebook.com/chapter/2/)
- [Holme & Saramäki, Temporal networks, Time-respecting paths and reachability.](https://arxiv.org/pdf/1108.1780)
- OpenStax, Concepts of Biology 11.2. https://openstax.org/books/concepts-biology/pages/11-2-mechanisms-of-evolution
- ECMWF, Quantifying forecast uncertainty. https://www.ecmwf.int/en/research/modelling-and-prediction/quantifying-forecast-uncertainty
- Meadows, Donella H., *Thinking in Systems: A Primer* (Chelsea Green, 2008) [Publisher’s page](https://www.chelseagreen.com/product/thinking-in-systems/) A message arrived late. What would change if you altered the order of contacts or added a link?
- Barabási, Albert-László, *Network Science* (Cambridge University Press, 2016) [Online book](https://www.networksciencebook.com/) Arrange the same number of links around one person or several. What happens if you remove a link?
- Anderson, Roy M. & May, Robert M., *Infectious Diseases of Humans: Dynamics and Control* (Oxford University Press, 1991) [Publisher’s page](https://academic.oup.com/book/53038) Before drawing an arrow between two people, what do you know and what observation is still missing?
- Strogatz, Steven, *Sync: The Emerging Science of Spontaneous Order* (Hyperion, 2003)

---

Return to the [Introduction](../introduction.md) for the book map, or see the [Learning Path](../learning_path.md) for the progress checklist.
