# Iterations

## Before the brief

Ben's version: "Do the Monday receivables run. Everything's in the copperleaf folder."

| Part | What a worker would have to guess |
| --- | --- |
| Outcome | Which files to make, and when it is finished. Whether "run" includes reminders |
| Context | Who reads it. Which credit-limit file wins: the folder holds two. Which date is "today" |
| Format | A chat answer, a sheet or letters. Which columns Ben needs |
| Constraints | Whether it may send, apply a payment that nearly matches, or place a hold |

**Steps Ben might add that are method, not controls:** "sort by customer first", "open the payments file before the invoices", "use a pivot table". A capable colleague could do these another way and still be right.

## Iteration 1: drafts that claimed something nobody could show

- **Weak:** the second reminders began "We wrote to you about the overdue amount below." No file records an earlier reminder.
- **Part at fault:** constraints. The brief said "never guess" about payments, but nothing about earlier contact.
- **The one change:** "Do not mention earlier contact with a customer unless a file shows it happened."
- **Result:** the line now reads "This is a second-stage reminder for the overdue amount below." The first version is kept in `runs/claude/iteration-1-reminders.md`.

## Iteration 2: Harbourline's offer was missing

- **Weak:** the hold recommendation did not mention that Harbourline had written on 29 October to offer a date or a plan. Rosa would have decided without it.
- **Part at fault:** context. The brief named only the Westgate email.
- **The one change:** emails 01 and 02 added as sources, information only.
- **Result:** the Harbourline section now opens with the offer, and says it is not an agreed plan.

Totals did not change in either iteration.

## Checked against the earlier steps

| Figure | This run | Earlier | Agrees? |
| --- | --- | --- | --- |
| Payments | 42, 31,367.91 | Step 03: the same | Yes |
| Payments needing a person | 4, plus 2 proposed. PAY-9037 and PAY-9038 are settled by evidence | Step 03's checks: 8 | Yes, all 8 accounted for |
| Still open | 36,382.79 | Step 04 saved 40,048.40. Its README's answer, with Riverside's payment applied, is 36,382.79 | **Not with the saved file.** `figures.csv` leaves out PAY-9035, 9036, 9037 and 9038 |
| Reminders | 11 | Step 15: 11 | Yes |

The gap to the saved file is 50.49 + 281.05 + 495.46 + 2,838.61 = 3,665.61, and 40,048.40 less 3,665.61 is 36,382.79.

## The generic prompt

> **Not run yet.** It needs an ordinary chat outside the project.

1. Ask: `Write a reminder to a customer about an overdue invoice.`
2. Then ask this, and compare:

```text
Write one friendly payment reminder, as a draft that I will read and send myself.
Outcome: a customer's accounts team knows which invoice is overdue and how to reply. Done when it names the invoice, the amount, the due date and the days overdue.
Context: Copperleaf Supply, a distributor to cafés. Seven Bridges Hostel owes 341.14 on INV-4217, due 14 October 2026, 19 days overdue on 2 November 2026. It is at the first reminder stage.
Format: a plain email under 90 words, with a subject line.
Constraints: polite. No threats, fees or mention of a hold. No contact names. Do not say we have written before.
```

**Missing from the first one:** all four parts. It has no reader, no facts, no stage and no limit on tone or on what may be promised.

**What came back:** _(your comparison)_

*Update, 28 December 2026: steps 4 and 9 have since been corrected. `figures.csv` now totals 36,878.25. With Riverside's 495.46 applied, that is 36,382.79, the same as this run.*
