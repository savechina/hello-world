---
title: What Can AI Do for a Product Team?
path: craft
lang: en
difficulty: advanced
order: 8
prerequisites:
- 02-design-and-abstraction.md
- 07-collaboration-and-coordination.md
estimated_read_minutes: 12
concepts:
- craft-case-8
assessment_points:
- check-craft-case-8
models:
- function-allocation
- automation-bias
values:
- critical-thinking
misconceptions:
- Hand it to AI and save work.
- A correct total validates the summary.
sources:
- "Parasuraman, Sheridan and Wickens (2000), A Model for Types and Levels of Human Interaction with Automation, Fig. 2. https://doi.org/10.1109/3468.844354"
- "Simon (1971), Designing Organizations for an Information-Rich World. https://atelierdesfuturs.org/wp-content/uploads/2025/07/1971-simon.pdf"
- "Newport, Deep Work, author introduction. https://calnewport.com/deep-work-rules-for-focused-success-in-a-distracted-world/"
- "Stothart, Mitchum and Yehnert (2015), The attentional cost of receiving a cell phone notification. https://pubmed.ncbi.nlm.nih.gov/26121498/"
- Parasuraman & Riley (1997), Humans and Automation, Human Factors 39, 230–253. https://doi.org/10.1518/001872097778543886
- Skitka, Mosier and Burdick (1999), Does automation bias decision-making? https://doi.org/10.1006/ijhc.1999.0252
---

# What Can AI Do for a Product Team?

## Who This Is For

<span id="tools-and-ai"></span>Yu wants to show a film outdoors. If she carries a screen across town for forty minutes, can she pick up a projector tonight? You and a friend run the lending service.

## What You Will Learn

Design a way to take requests, reply and handle cancellations. Run the same slips with and without AI help. Which step gets faster? Which promise would you take back?

## Prerequisites and estimated reading time

Craft 8. Estimated reading time: 12 minutes. Review [Design](02-design-and-abstraction.md) and [Teamwork](07-collaboration-and-coordination.md).

## Opening

North has one projector, P7, for one crew per evening. An operator has photographed it on the shelf. The keeper is next door with the booking ledger. Yu writes, “Can we pick it up at six?” She is waiting for your reply before leaving.

> **Stop and Think** Write the operator’s reply. What would the keeper have to do before you told Yu to set out? Would live video of the shelf change your answer?

**What did you just discover?** Someone may have reserved it for seven. Even a perfect picture cannot show that promise. Try “Message received. Please wait before leaving. Which location and date? I’ll check and get back to you.”

## Historical Context

In 1997 Parasuraman and Riley described how relying too heavily on automation can lead people to skip checks. Frequent false alarms can also lead people to ignore warnings. Look for each problem separately.

In a 1999 flight simulation study, Skitka and colleagues reported missed events when the aid gave no prompt. Some followed advice despite other reliable signals to the contrary. Letting a machine’s judgment replace a check can lead to automation bias. This experiment did not measure errors in AI captions.

In 2000 Parasuraman, Sheridan and Wickens distinguished [acquiring information, analyzing it, choosing and acting](https://doi.org/10.1109/3468.844354). Each can have a different degree of automation. What changes when a tool can send a reply as well as draft it?

## Core Concepts

### Give the tool a useful job {#service-team}

It is 3 pm on Saturday. Yu adds “Today, North.” The operator joins her two messages as R17. Each request has its own number, never reused after cancellation. R18 asks for North P7 that evening. On paper, draft both replies unaided, and write your reasons on the back.

> **Stop and Think** What would you give AI to help design this service? What should it return? Write a request before opening a teammate’s attempt.

<details><summary>Try two proposals</summary>

Using only fictional requests, a teammate writes, “Suggest two ways people can borrow without phones. Give each a short customer message and an example that would break it. Leave missing facts blank.”

A simulated reply suggests a sign outside saying “In stock? Come collect.” Another lets both desks take slips, with receipts issued only on the keeper’s approval. “What if a call and a walk-in arrive together?” That gives a test for two helpers. Yet the reply ends by drafting “Reserved for you” for both crews.

</details>

**What did you just discover?** One response gave you a test worth running and made two promises the center cannot keep together. Send both and at least one crew loses out.

Draw four boxes. First the operator records the original words and request number. Next AI lists the site, time and gaps. A person checks against the request. Who chooses in box three? Who acts in box four, and what evidence remains?

<details><summary>Walk through Saturday</summary>

The keeper holds [one ticket](02-design-and-abstraction.md#one-ticket) for North, P7, this Saturday evening. Take complete requests in the order received. Draw lots for ties. Both crews request pickup at 6 pm. R17 arrives first.

The keeper tests P7 and checks the ledger. Only if available does the keeper clip the ticket to R17, log it and notify the operator. The operator checks the receipt before replying. Yu gets “R17 booked. Collect P7 at North this Saturday at 6 pm.” The other crew gets “R18 still pending until 6 pm today. Please wait.” What changes if R18 arrives first?

</details>

Deciding who does each job is called function allocation. A tool could send “Request received. Wait for confirmation.” When could it book equipment too? Test outages, retries and simultaneous requests. Until the service can guarantee at most one active booking per machine and time slot, leave the ticket with the keeper.

### Who can collect P7 if a cancellation arrives twice?

At 5 pm R17 cancels. The keeper verifies the cancellation, releases the ticket and logs the change. The crew behind R18 asks again. The keeper checks that R18 is still active and confirms it. The old R17 cancellation arrives again. AI condenses it to “Saturday, North, P7, cancel.” What could go wrong?

<details><summary>Add one check</summary>

Compare the incoming request number with the one holding the ticket. Release it only for a match and a verified cancellation by the holder. Ask about a missing number. Log the old one as already handled. Otherwise R18 expects to collect a machine you might promise again.

If the ledger is missing, accept requests but pause confirmations. At handover two people reconcile the ticket and ledger before resuming. Let a newcomer try. Give no hint about which message repeats.

</details>

Use the same practice slips for both versions. Time preparation, checks and repairs. Count false promises and unanswered requests separately. Reverse the order with fresh slips. Can time saved serve more borrowers? Try [a second site](../learning_path.md#second-site). Hand it to someone who has not read this chapter: try the [studio handoff](../learning_path.md#studio-handoff).

## Common Misconceptions

“Hand it to AI and save work.”

Suppose one reply takes six minutes by hand. AI drafts it in one minute. Checking takes two and fixing errors takes three. Still six. What if the draft needs no correction? When would it be worth making a form so people could tick a location themselves?

Your phone holds two hundred notes. You can take one sheet to the talk. State a conclusion from memory, then [find its source](../society/07-information-media-and-networks.md#how-do-several-messages-reduce-to-one-source). Giving the wrong source and finding it without being able to explain the argument are different problems. How long would it take to learn a new app, move the notes and check both versions?

You switch between three apps to copy the same list as someone reads it aloud. All three copies lack the final two digits. With a recording you can replay them. If someone reads the list once, who can check it later? Try taking one set of notes and checking it before copying. Count replay and repair time in both trials. If the speaker keeps going, fixing one line may cost you the next.

In 1971 Herbert Simon argued that information consumes the attention of its recipients. He did not measure how long short videos might keep you watching. Cal Newport calls undistracted concentration on a demanding task deep work. Confirming a meeting time and checking an argument line by line can both happen by email. The definition does not set an ideal work period for everyone.

In one experiment, participants performed worse on an attention task when they received notifications, even without interacting with the phone. That experiment cannot show what switching off autoplay would do. Keep autoplay off and alternate ordinary message alerts on and off for comparable proofreading tasks. Count missed errors and keep urgent contacts reachable.

What if you miss a cancellation? Try [the interruption test](frontier.md#which-alert-is-worth-an-interruption). What can you do with [five spare minutes](frontier.md#attention-and-scattered-minutes)?

### What can a chart tell the school paper? {#chart-check}

Your operator had to distinguish a request from a reservation. Now the school paper needs a similar distinction.

Tomorrow’s chart is headed “How many people returned books today?” A teammate sent an unlabeled column, A, A and B. She says these are book codes. Names and times are missing. With ten minutes left, the editor asks AI for a caption. First write one you would sign.

> **Stop and Think**: Before reading the summary, count the rows and the distinct codes. Can you put a number in the headline?

**What did you just discover?** Three rows show two codes. A simulated AI summary says three distinct books came back. To check it, find out what the codes mean. If a code identifies a title, two copies may share one code.

> **Stop and Think**: The summary now says two people visited today. Can the same codes fit a different number of people?

**What did you just discover?** One person can return several books. Leave the count unknown without evidence that distinguishes people. Check the date too. Avoid [collecting personal details](../life/08-choices-and-responsibility.md#a-new-recipient-calls-for-a-fresh-check) to fill an empty box.

**A hypothesis to test** Repeat scans may inflate counts. Compare with an independent inventory and check for returns during counting.

Could three rows distinguish blind trust in a summary from ignoring repeated alerts? See [Parasuraman and Riley (1997)](https://doi.org/10.1518/001872097778543886).

“A correct total validates the summary.”

Draw two histories for the log. One person returns everything in one history. Two people split the items in the other. Both leave identical codes.

## Examples for comparison

Use [Knowledge and Expertise](../philosophy/05-knowledge-and-expertise.md) to ask who handled the data. In [Models and Uncertainty](../nature/07-models-and-uncertainty.md), ask which field can stand for the act of returning a book.

### What is missing from the copy count?

Suppose each physical copy has a unique barcode. A, A, B shows two distinct codes. The first pair might be a duplicate scan or the same book borrowed and returned twice in a day. Distinguishing those histories needs an ordered record of loans and returns.

If A and B mark titles, three copies are possible, as are two. Rewrite the tool’s sentence as “Three rows contain two distinct codes.” Check it line by line. Add an unresolved question and the field needed before signing.

Put the tool away. Write a rule for blank codes. Retain the row and flag it for review. Treating blanks as one book or every blank as a new book turns uncertainty into a count.

### Leave your reasoning for the next shift

Write a caption you can publish and a condition that would invalidate it. The clerk had marked all three rows as returns. A check leaves A and A as returns but changes B to a renewal. Give your card and the corrected log to someone new. Ask them to revise the headline, caption and counts unaided.

<details><summary>Check two counts after the correction</summary>

“How many codes appear in the log?” still has the answer two. All three rows, A, A and B, remain. Count only rows marked as returns and you have A, A. Two rows, one code. Can we report two scans? Someone might have copied a row.

If the reader still says “two books”, find the line that needs to specify what to count.

</details>

Try the card on another reader with A, B, B. Mark one B as a renewal and both other entries as returns. Which counts change?

<details><summary>Check the caption for the new log</summary>

There are still two return rows. A and B each appear once among them, so the number of different codes among returns rises from one to two. We still cannot count people.

</details>

## A Word from the Author

I would leave the visitor count blank. Filling it with a title count hides the question from the next reader.

## Practical Takeaways

An error could come from confusing rows with visitors or from trusting a tool. Save a manual count first. If it already equates three rows with three people, work on units. If you wrote “unknown” and changed to three after reading the tool’s answer, identify any new evidence. One change of mind cannot separate trust in the tool from wording or other influences.

Change only the label. Twelve people wrote “unknown.” Each draws a mock card at random. All say “Three visitors.” Of eight who see “AI suggestion,” four switch to three. Of four who see “Peer suggestion,” two switch. Did the first group switch more readily?

<details><summary>Check the two labels</summary>

The first group had twice as many people and twice as many switches. Both 4 ÷ 8 and 2 ÷ 4 give half. A tie here cannot rule out a label effect elsewhere. The log still gives no visitor count.

</details>

Audit this draft against the original log. “The log has three rows. All three codes differ. Exactly two people visited today.” Give evidence for each sentence.

<details><summary>Check each sentence</summary>

Count the rows to confirm the first. Two As refute the second. The third is unresolved. If you marked it false, try the two histories again.

</details>

## Summary & Next Steps

Automation bias can lead us to trust a neat summary and skip the original rows. Ask for alternative designs, then use the original records to decide what to delegate.

**Recall**  What can the tool still do while the keeper is out? Write the three codes from memory. Which two counts could the summary confuse?

## Knowledge check

**Try a new case** A tool reports four orders delivered. The table has four payment times and no order IDs. What can you accept? What record would establish delivery? Write judgment and what to check, then mark the least certain step.

<details><summary>Check and retry</summary>

Only four payment times are certain. Fill four rows with one ID: could one order paid four times await dispatch? With four delivered IDs, hide them and compare tables. Check IDs, payment status and receipts; repeating adds no delivery evidence.

</details>

**Try again** The tool adds a delivery date to each row. All four match the payment dates. An independent signed receipt shows one order paid Monday and signed for Wednesday; delivery means the signed-for date. Given only the order ID and payment record, will the tool write Monday? How does the receipt test it?

<details><summary>Check the second attempt</summary>

The signed receipt shows Wednesday, so Wednesday is the delivery date. Given only the ID and payment record, a Monday output contradicts the receipt; a blank does not match “always copies.” Check the four original rows separately.

Try a paid order cancelled before dispatch. Reporting delivery gets the status wrong. A single match cannot prove copying. A tool that always says Monday would also match once.

</details>

**Thinking moves you practiced in this chapter** Count independently, assign work and test promises against duplicate messages and original records.
