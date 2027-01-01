---
title: "Financial Cycles: Why Booms Turn to Busts"
path: society
lang: en
difficulty: intermediate
order: 3
prerequisites: ["02-debt-and-promises.md"]
estimated_read_minutes: 9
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
  - "U.S. Securities and Exchange Commission. Bankruptcy for a Public Company. https://www.investor.gov/introduction-investing/investing-basics/glossary/bankruptcy-public-company"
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
This is path chapter 3, difficulty intermediate, estimated reading time 9 minutes.

## Opening

In a class, a point-exchange system is popular. The teacher starts by issuing points generously. Everyone uses points to trade for stationery and privileges. The atmosphere is lively. Later, the teacher notices too many points were issued and starts tightening. Points become scarce. Some people start defaulting — they borrowed others' points and can't repay.

> **Stop and Think**: Suppose next week each student gets 2 points. A owes 5 and holds 4. B owes 5 and holds 1. With no other transactions before payment, can both repay?

A has 4 + 2 = 6 and keeps 1. B has 1 + 2 = 3 and lacks 2. An extension through another payment of 2 would change the outcome.

**What did you just discover?** The same cut has different effects depending on reserves and due dates. Adding unpaid interest to the next round’s principal would introduce compounding. The class example suggests questions for actual credit records.

## Historical Context

Financial cycle research goes back to the 19th century, and it has long treated boom and bust as a recurring pattern rather than an accident. Kindleberger (1978) in *Manias, Panics, and Crashes* summarized the common pattern of countless financial crises in history: first some new opportunity appears (new technology, new market, new policy), credit expands, asset prices rise, more people borrow to speculate, prices rise further, forming a bubble; then some triggering event (policy tightening, large default) pops the bubble, prices crash, debtors default, and the economy contracts. This is a scientific theory-level framework supported by many historical cases.

Minsky (1986) in *Stabilizing an Unstable Economy* offered a deeper explanation: stability itself breeds instability. When the economy is stable, people become more and more optimistic, borrowing more and more — from "hedge finance" (income covers principal and interest) to "speculative finance" (income only covers interest) to "Ponzi finance" (income can't even cover interest, relying on borrowing new to repay old). When Ponzi finance makes up too large a share, the system becomes fragile, and any small shock can trigger a collapse.

The preparation for these frameworks came from 19th-century systematic records of commercial crises and panics — early scholars treated crises as comparable objects, and only then did later cycle models accumulate their questions and materials. Before 2008, mainstream macroeconomics had formed a "Great Moderation" expectation: markets were believed to be self-stabilizing, and systemic crises were thought to have been tamed by policy tools; the corresponding models underestimated the systemic feedback between housing markets and financial leverage. The year 2008 exposed the limits of that expectation (a policy and model failure, not a claim that all markets necessarily fail), and Minsky's long-marginal financial-instability perspective returned to attention as a result (source: Financial Crisis Inquiry Commission, 2011).

**Counter-model boundary**: the efficient market hypothesis (EMH) and random-walk view hold that asset prices already incorporate available information, making it hard to profit reliably by forecasting cycles. This model is best suited to explaining systemic fragility built up by credit and leverage; it does not promise market timing and does not force every decline into the same invisible hand.

## Core Concepts

### How might a credit expansion reverse?

Consider one possible four-stage crisis. During expansion, borrowing may push up prices and rising prices may attract more borrowing, feeding a bubble. A crash may trigger defaults and lenders may then contract credit. Check borrowing, prices and defaults at each step. Expansion need not pass through all four stages.

> **Stop and Think**: Equipment worth 100 has debt of 90. What equity remains at values of 95, 90 and 85? Hold debt fixed and ignore fees.

Subtract 90 to get 5, zero and negative 5. With debt of only 60, a fall to 85 would still leave 25.

**What did you just discover?** Equity turns negative when the asset is worth less than the outstanding debt. A price drop alone cannot tell you that.

### Leverage Amplifies Both Gains and Losses

Assume positive starting equity and fixed debt. Leave out interest, fees and other cash flows. You put in 100,000 yuan of your own and borrow 900,000 yuan, so you buy assets worth 100,000 + 900,000 = 1,000,000 yuan. If the assets rise 10%, the gain is 1,000,000 × 0.10 = 100,000 yuan; measured against your own 100,000 yuan, that is 100,000 ÷ 100,000 = 1.00, or a 100% return. If the assets fall 10%, the loss is 1,000,000 × 0.10 = 100,000 yuan, and 100,000 ÷ 100,000 = 1.00 wipes out your principal.

What you just found, written as a relationship, is:

$$R_E = L \times R_A$$

Here $L$ is the leverage ratio (assets ÷ equity = 1,000,000 ÷ 100,000 = 10), $R_A$ is the asset return (+10% or −10%), and $R_E$ is the return on your own equity. The moves are named: add your money and the loan to get assets (100,000 + 900,000 = 1,000,000); multiply assets by the percentage move (1,000,000 × 0.10 = 100,000); divide by your equity (100,000 ÷ 100,000 = 100%); then check with the shortcut, multiply leverage by the asset return (10 × 10% = 100% on the way up, 10 × (−10%) = −100% on the way down). If you forget this relationship, walk back through the 100,000-yuan stake and rebuild it: leverage multiplies the asset's percentage move by the number of times your own money is geared.

If many borrowers have to sell to repay debt and few buyers step in, prices can fall further. Other income can ease that pressure.

## Common Misconceptions

**Misconception: What goes up will keep going up.**

What is missing when we predict another rise because prices rose yesterday? Suppose the equipment at two shops loses 20% of its value. One shop has a loan due today and no cash or new credit. It needs a quick sale. The other can pay and keep using its machine. The price change alone tells us neither who needs to sell nor what buyers will pay tomorrow.

A steep fall does not guarantee a rebound either. The US Securities and Exchange Commission explains in *Bankruptcy for a Public Company* that common shareholders may get nothing after debts are paid. Check debts due, available cash and bids to assess selling pressure. Even that evidence cannot pinpoint a turning date.

## Examples, Formulas & Diagrams

**Example 1. Class points.** The teacher awards fewer points and pupils buy fewer stickers. Has anyone defaulted? If everyone spends only what they have, nobody owes anything. Suppose Lin borrows 10 points due on Friday and repays only 6 by the deadline. Now 4 are overdue. To check for a credit contraction, find out whether classmates offer fewer loans next week.

**Example 2: 2008 financial crisis.** US house prices kept rising, banks issued large numbers of subprime loans, borrowers added leverage to buy houses; house prices turned downward, borrowers defaulted, banks held large amounts of bad debt, credit froze, and the global economy fell into recession. Source: Kindleberger (1978) supplies the boom-panic-crash pattern; for the 2008 events see Financial Crisis Inquiry Commission (2011).

## A Word from the Author

I would treat “stability encourages borrowing” as a prediction to check. If borrowing stays flat through a stable period, I need another explanation for rising debt elsewhere.

## Practical Takeaways

- Compare the shops’ ledgers. If next month’s income halves, how much would each shop lack to pay debts due?
- Use inversion. Work back from a forced sale. What record would make you drop the idea that a loan came due?

## Summary & Next Steps

Leverage can magnify gains and losses on equity. To trace a wider contraction, check who owes what, when payments fall due and how lenders respond.

> Review: the previous chapter said debt is time transport and interest is time's price. This chapter expanded individual debt to the whole financial system, seeing periodic booms and contractions.

The next chapter, [04-double-entry-bookkeeping.md](04-double-entry-bookkeeping.md), discusses from the individual perspective how to record and manage these lending activities — why a balanced ledger can omit a transaction. The whole chapter rebuilds concepts from everyday experience, using [inversion](../mental_models.md#inversion-inversion) (inversion) — reasoning backward from crash results to risks during the boom.

If you are interested in "why people make irrational decisions during bubbles," see the discussion in [cognitive biases](../philosophy/03-cognitive-biases.md) — herding effects and overconfidence are the psychological foundations of bubbles.

## Cross-path links

The social judgment in this chapter also connects to other paths: [Domino Effects and Physics Basics](../nature/06-domino-effect-physics.md), [Cognitive Biases](../philosophy/03-cognitive-biases.md). Follow the links to see how the same reasoning works in personal choices or natural systems.

## Knowledge check

Close the book and try to answer these questions. Don't aim for perfect answers — write your own version first, then check the reference points.

1. Trace one possible path from credit expansion to contraction. Where could it stop?
2. How does leverage amplify gains and risks?
3. What is wrong with "what goes up will keep going up"?
4. What records would weaken the claim that stability encourages borrowing?
5. With 200,000 yuan of equity and 800,000 borrowed, the asset gains 5%. Ignore interest and fees. Show each step to find the return on equity.

**Try a new case** Equipment worth 500 is backed by debt of 400. Its resale value falls to 450. Ignoring fees and interest, what percentage of equity was lost? Give your reasoning and mark how sure you are. If debt must stay within 80% of current value, how much must be repaid now? Is a sale inevitable?

<details>
<summary>Reference points</summary>

1. Expansion can feed a bubble. Defaults after a crash may cause credit to contract. If extra borrowing leaves prices unchanged, recheck the first link.
2. Leverage borrows to invest; when rising, gains are amplified; when falling, losses are amplified; principal can be wiped out.
3. Past gains alone cannot predict the next move. Funding costs, cash flow and prices can change. Leverage cannot date a reversal.
4. Flat or falling borrowing in otherwise comparable stable periods would weaken that explanation.
5. Assets: 200,000 + 800,000 = 1,000,000 yuan. Leverage ratio: 1,000,000 ÷ 200,000 = 5. Gain: 1,000,000 × 0.05 = 50,000 yuan. Return on your own money: 50,000 ÷ 200,000 = 0.25 = 25%, which matches 5 × 5% = 25%.

**Check and retry** Equity falls from 500 − 400 = 100 to 450 − 400 = 50. That is a 50% loss. Check the denominator if you got 10%. With no debt, equity would fall 10%. The new limit is 450×0.8 = 360. Repaying 400−360 = 40 restores compliance. Cash could cover it. A rule checked only at origination might require no payment today.

</details>

---

**Thinking moves you practiced in this chapter**: guess first, then verify + inversion

Subtract the debt before comparing equity. Repeat with a smaller loan.

---

When you meet the criteria, check off in your copy of the [learning checklist](../learning_path.md); if stuck, go back along the prerequisite chain.
