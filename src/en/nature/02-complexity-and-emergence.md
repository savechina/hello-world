---
title: Complexity and Emergence
path: nature
lang: en
difficulty: foundational
order: 2
prerequisites:
- 01-systems-and-feedback.md
estimated_read_minutes: 12
concepts:
- nature-case-2
assessment_points:
- check-nature-case-2
models:
- emergence
values:
- curiosity
misconceptions:
- An exit guarantees escape.
sources:
- "Czaczkes et al. (2013), Experiment 3, Appendix, Tables A1 and A2. https://www.socialinsect-research.com/resources/Publications/Czaczkesetal.2013.pdf"
- "Czaczkes et al., Ant foraging on complex trails. https://pubmed.ncbi.nlm.nih.gov/22972897/"
- "The Effect of Trail Pheromone and Path Confinement on Learning of Complex Routes in the Ant Lasius niger (2016). https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0149720"
- Holland (2014), Complexity, chapter on emergence. https://academic.oup.com/book/417/chapter-abstract/135216445
- Strogatz (2003), Sync. https://www.hachettebookgroup.com/titles/steven-h-strogatz/sync/9780786868445/
- Firefly synchrony, a behavioral strategy to minimize visual clutter (2010). https://pubmed.ncbi.nlm.nih.gov/20616271/
- Couzin et al. (2011), Uninformed individuals promote democratic consensus in animal groups. https://pubmed.ncbi.nlm.nih.gov/22174256/
- Princeton Engineering (2011), Golden shiner experiment. https://engineering.princeton.edu/news/2011/12/20/less-knowledge-more-power-uninformed-can-be-vital-democracy-study-finds
- Schneirla (1944), A unique case of circular milling in ants, abstract. https://eurekamag.com/research/029/824/029824092.php
- Ballerini et al. (2008), Starling flocks. https://pubmed.ncbi.nlm.nih.gov/18227508/
- Reciprocal relationships in collective flights of homing pigeons (2012). https://pubmed.ncbi.nlm.nih.gov/22463292/
- Reynolds (1987), Flocks, Herds and Schools. https://www.red3d.com/cwr/boids/
- Schneirla (1944), A unique case of circular milling in ants. https://agris.fao.org/search/en/providers/122376/records/6712671d7f591113e2a638e4
- Camazine et al. (2001), Self-Organization in Biological Systems
---

# Complexity and Emergence

## Who This Is For

A flock turns like a fold running through cloth. Rewind the film. Which bird turned first? Does the same bird move first next turn?

## What You Will Learn

Write rules for individuals, predict how a group moves and test whether other rules can produce the same pattern.

## Prerequisites and estimated reading time

Nature 2. Estimated reading time: 12 minutes. [Systems and Feedback](01-systems-and-feedback.md)

## Opening

Number six cards around a ring. Each arrow points to the next card. Six points back to one.

> **Stop and Think**: Follow ten arrows from one. When do you first return, and where do you finish?

**What did you just discover?** Two, three, four, five, six, then back to one at step six. Four more steps take you to five. Local instructions produce a repeating pattern.

## Historical Context

The cards cannot change their arrows. What if each walker leaves a trace that the next might follow?

### Does a circle need a leader?

Imagine a line of army ants. The tail of the line curves around a tree and meets the front. Each ant follows the next and arrives back where it started.

> **Stop and Think**: Does the circle need a leader who got lost? Try writing one rule that every ant could follow.

Suppose each ant follows a trail left by others and strengthens its signal. Once the line closes, each trip around the ring can encourage another.

**What did you just discover?** Following strengthens a signal that attracts more followers. That positive feedback loop can sustain a ring in this model.

This circling is called an ant mill. Trace the first circle in pencil.

In 1944 Schneirla reported army ants circling on concrete. Observations began on September 4, 1936. If the ants must follow a single fixed line, what could refute that explanation hours later?

<details><summary>Check the position of the loop</summary>

On page 12 the author reports a shift of about 30 cm in under 12 hours. That rules out a single fixed line. Ants leaving it might lay fresh trails. We cannot rule out trail following. He estimated over 24 hours of circling. The next morning he saw dead ants. Circling stopped by 7:30 (page 8). He did not report each ant’s fate. To estimate frequency, count groups with and without circles under comparable conditions.

</details>

### Can a flock form without a leader?

On an autumn evening, thousands of starlings dance in the sky, forming a huge rotating cloud. Every second, the whole cloud deforms, contracts, expands, like a living creature. You stand on the ground and think something must be directing them — a signal, a leader, a set of formation rules.

> **Stop and Think**: Someone claims that flock-like motion always requires a leader. How would you challenge that claim with virtual birds? What would success leave unknown about real birds?

Give each virtual bird the same rules. Align with neighbors, move toward them and separate when too close. No bird leads. Reynolds demonstrated flock-like motion in this simulation in 1987.

**What did you just discover?** A single simulated flock can show that the pattern is possible without a leader.

Simulated birds steered toward their neighbors’ average position and separated when close. These tendencies conflict. [Remove separation](../learning_path.md#flock-gap), keeping the same start. What happens to the smallest gap? Finding the cues real birds use requires observation.

How close is a neighbor? Within two meters a bird may find fewer neighbors as the flock spreads. Following the nearest six gives the same count in a large flock. Ballerini and colleagues (2008) mapped starlings in 3D. The latter fit better, with an estimated [six or seven neighbors on average](https://pubmed.ncbi.nlm.nih.gov/18227508/). Can that average tell you whom one bird will follow?

If simulated birds can turn together without a leader, must real birds fly without one? A 2012 study of homing pigeons found both mutual influence and a pattern of some birds leading more often. Both can happen in one flock. We need fresh observations before extending that to another species.

## Core Concepts

> **Stop and Think**: Add an exit by card three. Leave the arrows alone, then point three at the exit. From one, where does step three take you in each case?

**What did you just discover?** Both walks reach three in two steps. The next move goes to four or out. An exit can exist without a cue to find it.

### Different rules can produce the same line

Draw a ring and add a side path. People who follow marks may skip an unmarked path. Seal that path and even someone who wants to take it cannot get through.

Leave the side path open. Compare how many people turn with marks left in place and with marks erased each round. Then keep the marks fixed and vary access to the side path. The two comparisons test different explanations.

Use inversion in a meeting. Which rule would hide disagreement? A record of the final vote alone cannot tell you how many people disagreed at first.

**A hypothesis to test** Cues or walls could maintain a loop. Test erasing marks separately from opening an exit.

Camazine and colleagues (2001) discuss self-organization. If you remove both wall and marks together, can you tell which mattered?

## Common Misconceptions

“An exit guarantees escape.”

Three points to four. You circle despite the exit. Erase that arrow. Must you still circle? What if [a screen chooses](../craft/frontier.md#who-pressed-next-for-you)?

Who heads for the exit? If walkers stay an arm’s length apart, [do all stop together](06-networks-and-contagion.md#who-told-whom)? Do two lanes reflect painted lines, following others or both? What would you check?

Accurate following can still produce circles. Ten people point to one door. Ask what each saw. [Ten maps](../mental_models.md#map-is-not-territory-map-is-not-territory) or [one misleading sign](../society/07-information-media-and-networks.md#do-three-copies-of-a-picture-give-three-sources)?

## Examples for comparison

In [Institutions and Cooperation](../society/05-institutions-and-cooperation.md), as the designated critic, how would you record unspoken concerns? In [Design and Abstraction](../craft/02-design-and-abstraction.md), which sign still works after the bin moves?

### Does a ring prove imitation?

Draw four rings with one exit each. Mark only the square leading back around. Each walker chooses once. Ignore blocked paths, prefer more marks and break ties independently with a fair coin. Heads means exit. Mark the chosen square.

| Predict exit chances, then try six walkers per cell | Exit blocked | Exit open |
|---|---|---|
| Keep marks | Chance___ Count___ | Chance___ Count___ |
| Erase before each choice | Chance___ Count___ | Chance___ Count___ |

<details><summary>Is removing the wall enough?</summary>

Walls prevent exits. Remove the wall alone and the ring’s lead grows. Nobody leaves. Open it and erase before each choice. Every choice ties, giving a half chance of leaving. Six tails remain possible.

</details>

These [predictions](../philosophy/03-evidence-and-science.md#when-a-prediction-fails-what-went-wrong) fit paper walkers. Which cues can this species sense? How long do they last? One photograph cannot tell us.

An ant reaches food along a marked trail. A scent could guide a turn. Could it also help it learn the route? If you could watch one more trip, what would you change? Which other ants would you need for comparison?

<details><summary>Check choices after scent removal</summary>

Give two groups equal practice in the same maze. One can use scent marks on the path. The other gets an unmarked path each time. Test both on unmarked paths. Choose a fork in advance and count correct turns and total attempts in each group.

In a 2013 study of black garden ants, the group trained with scent marks still chose more accurately at the first fork after removal. At the second fork no significant difference was found. This result in another species does not explain why the army ants circled.

In a 2016 follow-up, researchers did not detect this advantage on [the seventh visit](frontier.md#both-forks) when neither group had marks. This does not establish that the ants learned nothing. Both groups may have learned. The unsettled question is whether scent during practice helps them remember more.

</details>

### Cars move forward. Which way does the gap move?

> **Stop and Think** Put five cars on a ring of six numbered spaces. Leave space six empty. Each car faces the next higher number, with one after six. Take a photo at the start of each round. All cars with an empty space ahead in that photo move one step together. Where is the gap after each of two rounds?

**What did you just discover?** Only the car in five can move, leaving five empty. Next the car in four moves, leaving four empty. Cars advance while the gap travels backward. This pattern of the whole arising from local actions illustrates emergence.

Order can arise through interactions without someone assigning positions. This process is called self-organization. Emergence asks what property appears at the group level. Self-organization asks how order forms.

In his chapter on emergence, Holland explains how adding up individual properties can miss a pattern of the whole. Try moving the car in space five first, then those in four, three, two and one, each once. The gap travels from six to one. The number of cars stays the same, but what each driver sees depends on who moved first. This result holds for our rules. Real traffic needs its own observations.

### Can you tell who led by watching a group move together?

In Sync, Steven Strogatz describes fireflies flashing together. To find out which signals females respond to, you could change the timing of several lights. Would watching females respond also tell you how males match their rhythms?

In one study, lights simulated the signals of male fireflies. Females of the species Photinus carolinus responded to an average of 82% of synchronous flashes. Responses fell as low as 3% under some asynchronous conditions. That low was not the average for all asynchronous signals. The experiment measured female responses. It cannot establish how males synchronize.

Now consider a school of fish. Couzin and colleagues trained a larger group to swim toward blue (six fish) and a smaller group toward yellow (five fish). The smaller group preferred its target more strongly. Together the fish tended to swim toward yellow. What would happen if some untrained fish joined them?

In this experiment the school went more often toward blue, the trained majority’s preference, after untrained fish joined. With ten added, the school chose blue in nearly 70% of trials. The final direction alone cannot tell you who drove the choice. Changing the composition of a school of fish cannot tell us whether adding uninformed classmates improves a class decision.

### Can a lead attract more votes?

> **Stop and Think**: Exhibit A leads B by one vote. Every newcomer visits the leader and each visit adds a vote. What is the gap after three visits? What if the board is hidden?

Three more votes for A make the lead 1 + 3 = 4. With the board hidden, the rule cannot predict visits without information about preferences.

**What did you just discover?** The ranking influences visits and visits update the ranking. If visitors still choose A with the board hidden, investigate the exhibit’s appeal.

### Can a unanimous vote reveal the first choices?

The club must pick Wednesday or Friday. Write W, F, F, F, F on five slips for five private choices. The first person reads their slip. Each later speaker copies the public choice if all earlier speakers agree. Otherwise they read their own slip. Keep a separate row for the spoken answers.

The first speaker says Wednesday. The second hears only Wednesday and repeats it. The third hears two Wednesdays. Soon all five have said Wednesday. Move the second slip to the front. The same five private choices now produce five Fridays.

A unanimous record fits both genuine agreement and this copying rule. Next time collect individual choices before discussion and compare them with the final vote. Even a changed vote could reflect a new reason someone heard. Ask what changed before inferring imitation.

### When does the fourth car start?

On a straight road each car moves one square right if that square was empty when the round began. All move together. If any car stays put both rounds, keep drawing until it starts.

> **Stop and Think**: A, B and C occupy squares 1, 2 and 3 with open road ahead. They face right. Draw the next two rounds. Who starts first and last?

Only C can move in round one, giving 1, 2, 4. B and C move in round two, giving 1, 3, 5. A first moves in round three, giving 2, 4, 6.

**What did you just discover?** Cars move right but the order of starts travels left. This group pattern illustrates emergence. Update from front to back in sequence instead and all three can start in one round. The update rule matters.

Restart with a fourth car in square 0 behind A. Under simultaneous updates it starts in round four. Starts spread backward. Real gaps and reaction times vary. Wave speed needs field measurements. [Read the photo backward](../learning_path.md#car-photo).

## A Word from the Author

Enlarge the exit and check whether the rule even mentions its size.

## Practical Takeaways

Make maps differing by one arrow. Stop at the exit. Ask someone to start at card one and mark the first difference within ten steps.

## Summary & Next Steps

You arranged the cards in a ring. Each car watches one space. Nobody placed the wave of starts. Which example better illustrates self-organization?

**Recall**  Point one arrow out of the ring. Does the six-step cycle survive?

## Knowledge check

**Try a new case** Everyone uses one door. Is the other locked? Answer unaided, mark the least certain step, and draw both doors and mark the flow you counted.

<details><summary>Check and retry</summary>

An unlocked door could go unused if everyone follows one arrow. Check whether the door is passable. Then draw two usable routes on paper. Give two groups of newcomers maps differing only in the arrow direction.

If choices shift with the arrow, investigate the sign. If people still choose the same side, check distance and visibility too.

</details>

**Try again** On a six-space ring, cars one to five start in matching spaces, facing higher numbers. Six is empty. Give cars four, five, three, two and one a turn each. Advance one space if free at that instant. Which space ends empty? Can you distinguish this from simultaneous moves using the starting positions?

<details><summary>Check the second attempt</summary>

Four waits behind five. Five moves to six. Three, two and one remain blocked. Space five ends empty, exactly as with simultaneous moves. Reset. Try five, four, three, two, one. Each move frees a space for the next car. Sequential moves now leave one empty. Simultaneous moves still leave five empty.

</details>

**Thinking moves you practiced in this chapter**: Repeat a local rule and watch the pattern it produces.
