# Audit pack: the weekly receivables run, 2 November 2026

**For Amira.** *Trial run on 28 December 2026. Not yet reviewed or signed by a person.*

**The job in one sentence:** match last week's 42 payments, age what is still open, and prepare the reminders and any hold for Rosa and Ben to decide.

**The result:** 36,382.79 is still open, of which 17,270.18 is overdue. One account meets the hold rule, Harbourline. 1,917.76 of last week's money has no invoice yet.

## Follow the job

| # | What | File |
| --- | --- | --- |
| 1 | What was asked | [`brief.md`](brief.md) |
| 2 | The rules it used | [`ksor/`](ksor/), five concepts taken from policy 4.0 |
| 3 | What it may and may not do | [`authority-envelope.md`](authority-envelope.md) |
| 4 | How it would be checked, agreed **before** the run | [`review-contract.md`](review-contract.md) |
| 5 | The run | [`summary.md`](runs/claude/summary.md), [`totals.md`](runs/claude/totals.md), [`reminders.md`](runs/claude/reminders.md), [`payment-matches.csv`](runs/claude/payment-matches.csv), [`aged-invoices.csv`](runs/claude/aged-invoices.csv) |
| 6 | What it read and did | [`record.md`](runs/claude/record.md) |
| 7 | The review and verdicts | [`review.md`](review.md) |
| 8 | The worker's job description | [`role-contract.md`](role-contract.md) |

**Proof of the order:** items 1 to 4 were saved in commit [`b91abf6`](https://github.com/maryamfaizan53/learn-ai-at-work/commit/b91abf6). The run was saved in the next commit.

## Who signs what

| Decision | Who | Signed |
| --- | --- | --- |
| The five concepts | Rosa | Three on 30 December 2026: payment terms, disputes and credit notes, write-off approval ([check](ksor-check.md)). Two are pending |
| The payment matches | Ben | |
| Harbourline's hold and final notice | Rosa. She tells Amira the same day | |
| Each reminder | Ben, who reads and sends it | |

## What was checked, and by whom

- **By Claude, a second way:** the totals to the cent, all 39 ages, and every reminder against the ledger and the payments.
- **By a person:** nothing yet.
- **By nobody:** whether earlier reminders were sent, and how PAY-9037 was confirmed.

**Portability:** planned for ChatGPT, not tested. The plan is in [`NOTES.md`](../NOTES.md).
