---
title: "Financial Cycles: Why Booms Turn to Busts"
path: society
lang: en
difficulty: intermediate
order: 3
prerequisites: ["02-debt-and-promises.md"]
estimated_read_minutes: 10
concepts: [credit-cycles, leverage-and-bubbles]
assessment_points: [explain-cycle-turning-point]
models: [compounding, inversion]
values: [prudence, long-termism]
misconceptions:
  - "What goes up will keep going up"
sources:
  - "Kindleberger, C. (1978). Manias, Panics, and Crashes: A History of Financial Crises. Wiley."
  - "Minsky, H. (1986). Stabilizing an Unstable Economy. Yale University Press."
  - "Financial Crisis Inquiry Commission (2011). The Financial Crisis Inquiry Report."
---

# Financial Cycles: Why Booms Turn to Busts

## Who This Is For

You already know the basic logic of debt and interest. This chapter takes one step further: when a whole society's lending activities come together, why do periodic booms and contractions form? You need to have read the previous chapter, understanding that debt is time transport and interest is time's price.

## What You Will Learn

- You will be able to re-derive the four stages of a credit cycle: expansion, bubble, crash, contraction.
- You will be able to calculate how leverage amplifies both gains and losses.
- You will be able to explain why "what goes up will keep going up" fails as a forecast.
- You will be able to recognize "stability breeds instability" in a real economy.

## Prerequisites, Path Position & Estimated Reading Time

Prerequisites: [02-debt-and-promises.md](02-debt-and-promises.md).
This is path chapter 3, difficulty intermediate, estimated reading time 10 minutes.

## Opening

In a class, a point-exchange system is popular. The teacher starts by issuing points generously. Everyone uses points to trade for stationery and privileges. The atmosphere is lively. Later, the teacher notices too many points were issued and starts tightening. Points become scarce. Some people start defaulting — they borrowed others' points and can't repay.

> **Stop and Think**: Why did the teacher start loose and then tighten? If the teacher stayed loose forever, what would happen? Answer from intuition before reading on.

One possible answer is "staying loose is fine — everyone gets to use points." But if it stays loose forever, points keep multiplying, each point buys less and less, and eventually points become worthless. The teacher tightens to prevent the point system from collapsing.

**What did you just discover?** The credit cycle works the same way — looseness breeds boom, boom breeds over-borrowing, over-borrowing breeds risk, risk breeds tightening, tightening breeds contraction. It is a self-reinforcing feedback loop. In its expansion phase it shows compounding: each round of lending builds on the last. But the whole cycle is not monotonic compounding — the contraction phase runs the feedback in reverse; compounding describes only the sustained expansion segment, not the claim that the cycle only goes up.

## Historical Context

Financial cycle research goes back to the 19th century, and it has long treated boom and bust as a recurring pattern rather than an accident. Kindleberger (1978) in *Manias, Panics, and Crashes* summarized the common pattern of countless financial crises in history: first some new opportunity appears (new technology, new market, new policy), credit expands, asset prices rise, more people borrow to speculate, prices rise further, forming a bubble; then some triggering event (policy tightening, large default) pops the bubble, prices crash, debtors default, and the economy contracts. This is a scientific theory-level framework supported by many historical cases.

Minsky (1986) in *Stabilizing an Unstable Economy* offered a deeper explanation: stability itself breeds instability. When the economy is stable, people become more and more optimistic, borrowing more and more — from "hedge finance" (income covers principal and interest) to "speculative finance" (income only covers interest) to "Ponzi finance" (income can't even cover interest, relying on borrowing new to repay old). When Ponzi finance makes up too large a share, the system becomes fragile, and any small shock can trigger a collapse.

The preparation for these frameworks came from 19th-century systematic records of commercial crises and panics — early scholars treated crises as comparable objects, and only then did later cycle models accumulate their questions and materials. Before 2008, mainstream macroeconomics had formed a "Great Moderation" expectation: markets were believed to be self-stabilizing, and systemic crises were thought to have been tamed by policy tools; the corresponding models underestimated the systemic feedback between housing markets and financial leverage. The year 2008 exposed the limits of that expectation (a policy and model failure, not a claim that all markets necessarily fail), and Minsky's long-marginal financial-instability perspective returned to attention as a result (source: Financial Crisis Inquiry Commission, 2011).

**Counter-model boundary**: the efficient market hypothesis (EMH) and random-walk view hold that asset prices already incorporate available information, making it hard to profit reliably by forecasting cycles. This model is best suited to explaining systemic fragility built up by credit and leverage; it does not promise market timing and does not force every decline into the same invisible hand.

## Core Concepts

### The Four Stages of a Credit Cycle

A credit cycle typically goes through four stages. Stage one is expansion: a new opportunity appears, banks are willing to lend, borrowers are willing to borrow, and economic activity increases. Stage two is bubble: asset prices rise, more people borrow to speculate, prices rise further, forming positive feedback. Stage three is crash: some triggering event pops the bubble, asset prices plunge, debtors default, and banks tighten credit. Stage four is contraction: credit shrinks, economic activity decreases, unemployment rises, until excess debt is worked off and the cycle starts again.

> **Stop and Think**: If you see house prices rising continuously during the bubble stage, what would you do? Borrow to buy a house, or wait? Answer from intuition before reading on.

You might choose "borrow to buy a house" because "what goes up will keep going up." But if you borrow to buy at the bubble's peak, when the crash stage comes, house prices fall but your loan remains — you are left with negative equity.

**What did you just discover?** Each stage of the cycle looks reasonable on its own — borrowing during expansion is right, chasing rises during the bubble is also "rational" — but together they produce an irrational result. This is the cycle's counter-intuitive nature.

### Leverage Amplifies Both Gains and Losses

Start with real numbers. You put in 100,000 yuan of your own and borrow 900,000 yuan, so you buy assets worth 100,000 + 900,000 = 1,000,000 yuan. If the assets rise 10%, the gain is 1,000,000 × 0.10 = 100,000 yuan; measured against your own 100,000 yuan, that is 100,000 ÷ 100,000 = 1.00, or a 100% return. If the assets fall 10%, the loss is 1,000,000 × 0.10 = 100,000 yuan, and 100,000 ÷ 100,000 = 1.00 wipes out your principal.

What you just found, written as a relationship, is:

$$R_E = L \times R_A$$

Here $L$ is the leverage ratio (assets ÷ equity = 1,000,000 ÷ 100,000 = 10), $R_A$ is the asset return (+10% or −10%), and $R_E$ is the return on your own equity. The moves are named: add your money and the loan to get assets (100,000 + 900,000 = 1,000,000); multiply assets by the percentage move (1,000,000 × 0.10 = 100,000); divide by your equity (100,000 ÷ 100,000 = 100%); then check with the shortcut, multiply leverage by the asset return (10 × 10% = 100% on the way up, 10 × (−10%) = −100% on the way down). If you forget this relationship, walk back through the 100,000-yuan stake and rebuild it: leverage multiplies the asset's percentage move by the number of times your own money is geared.

When the whole society is adding leverage, asset prices are pushed up, and the system becomes fragile. Once prices turn, the deleveraging process is very painful — everyone sells assets to repay debts, prices fall further, forming a vicious cycle.

## Common Misconceptions

**Misconception: What goes up will keep going up.**

This misconception comes from "trend extrapolation" — it went up in the past, so it will go up in the future. It sounds right because many assets do have long-term upward trends. But it wrongly ignores cycles. Any asset's price fluctuates around value — what rises too much will fall, what falls too much will rise. More critically, when everyone believes "what goes up will keep going up," they add leverage to chase rises, pushing prices far above value. At that point, a crash is imminent. The correct model is: trends exist, but trends are not linear; cycles interrupt trends.

## Examples, Formulas & Diagrams

**Example 1: Class point exchange.** When the teacher issues points generously, everyone feels points are abundant and spends wildly; when the teacher tightens, points are scarce and some start defaulting. This is a miniature credit cycle.

**Example 2: 2008 financial crisis.** US house prices kept rising, banks issued large numbers of subprime loans, borrowers added leverage to buy houses; house prices turned downward, borrowers defaulted, banks held large amounts of bad debt, credit froze, and the global economy fell into recession. Source: Kindleberger (1978) supplies the boom-panic-crash pattern; for the 2008 events see Financial Crisis Inquiry Commission (2011).

## A Word from the Author

Financial cycles tell us that stability itself breeds instability. When the economy is good, people become more optimistic, borrow more, and take more risk; when the economy is bad, people become more pessimistic, borrow less, and risk is actually being worked off. Understanding cycles is not about predicting when the next crash will come, but about staying prudent during booms and maintaining confidence during contractions.

## Practical Takeaways

- When you see an asset that "keeps going up," first ask: what stage of the cycle are we in? How high is the leverage ratio?
- When borrowing yourself, assess your future repayment ability. Don't add too much leverage at the boom's peak.
- Understand "stability breeds instability": when the economy is good, prepare for when it's bad.
- Inversion exercise: pick an asset you currently think "will keep rising," reason backward from a crash, and write three trigger conditions that turn a boom into contraction (for example: credit tightens, defaults rise, leverage breaks). Then check each one: is it showing up now?

## Summary & Next Steps

Credit cycles run on a self-reinforcing loop: expansion breeds a bubble, a crash turns debt into contraction, and leverage magnifies both the rise and the fall. This chapter rebuilt those ideas from the class point-exchange scene, and together they show why "what goes up will keep going up" is a trend-extrapolation illusion.

> Review: the previous chapter said debt is time transport and interest is time's price. This chapter expanded individual debt to the whole financial system, seeing periodic booms and contractions.

The next chapter, [04-double-entry-bookkeeping.md](04-double-entry-bookkeeping.md), discusses from the individual perspective how to record and manage these lending activities — how double-entry bookkeeping makes every account balance. The whole chapter rebuilds concepts from everyday experience, using [inversion](../mental_models.md#inversion-inversion) (inversion) — reasoning backward from crash results to risks during the boom.

If you are interested in "why people make irrational decisions during bubbles," see the discussion in [cognitive biases](../philosophy/03-cognitive-biases.md) — herding effects and overconfidence are the psychological foundations of bubbles.

## Cross-path links

The social judgment in this chapter also connects to other paths: [Domino Effects and Physics Basics](../nature/06-domino-effect-physics.md), [Cognitive Biases](../philosophy/03-cognitive-biases.md). Follow the links to see how the same reasoning works in personal choices or natural systems.

## Knowledge check

Close the book and try to answer these questions. Don't aim for perfect answers — write your own version first, then check the reference points.

1. What are the four stages of a credit cycle?
2. How does leverage amplify gains and risks?
3. What is wrong with "what goes up will keep going up"?
4. Why does "stability breed instability"?
5. With 200,000 yuan of equity and 800,000 borrowed, the asset gains 5%. Ignore interest and fees. Show each step to find the return on equity.

<details>
<summary>Reference points</summary>

1. Expansion, bubble, crash, contraction.
2. Leverage borrows to invest; when rising, gains are amplified; when falling, losses are amplified; principal can be wiped out.
3. Past gains alone cannot predict the next move. Funding costs, cash flow and prices can change. Leverage cannot date a reversal.
4. During stability, people become more optimistic, borrow more, and take more risk; the system becomes fragile.
5. Assets: 200,000 + 800,000 = 1,000,000 yuan. Leverage ratio: 1,000,000 ÷ 200,000 = 5. Gain: 1,000,000 × 0.05 = 50,000 yuan. Return on your own money: 50,000 ÷ 200,000 = 0.25 = 25%, which matches 5 × 5% = 25%.

</details>

---

**Thinking moves you practiced in this chapter**: guess first, then verify + inversion

You guessed "what goes up will keep going up"; actually cycles interrupt trends. Go back to the "class point exchange" scene, and the cycle's logic grows on its own.

---

When you meet the criteria, check off in your copy of the [learning checklist](../learning_path.md); if stuck, go back along the prerequisite chain.
