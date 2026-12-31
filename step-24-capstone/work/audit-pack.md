# Audit pack: the weekly receivables run, 2 November 2026

**For Amira.** *Run on 30 December 2026, with a person at every stop. The learner has reviewed it and given a verdict on every output. The Harbourline message is signed. Nothing has been sent.*

**The job in one sentence:** match last week's 42 payments, age what is still open, and prepare the reminders and any hold for Rosa and Ben to decide.

**The result:** 36,382.79 is still open, of which 17,270.18 is overdue. One account meets the hold rule, Harbourline, and Rosa has approved the hold. 1,917.76 of last week's money has no invoice yet.

## Still to do

1. **Rosa:** tell Amira about the Harbourline hold.
2. **Ben:** check for payments that came after 30 October, before anything is sent.
3. **Rosa's Harbourline message:** signed, not sent. It goes after 1 and 2.
4. **Ben:** call Harbourline about INV-4193, after the message has gone.
5. **Ben:** read and send the other reminders. None has been sent.
6. **Ben:** find out where the 1,917.76 with no invoice belongs.
7. **Not known yet:** how PAY-9037 was confirmed, whether earlier reminders were sent, and where the approved templates are.

## Follow the job

| # | What | File |
| --- | --- | --- |
| 1 | What was asked | [`brief.md`](brief.md) |
| 2 | The rules it used | [`ksor/`](ksor/), five concepts taken from policy 4.0 |
| 3 | What it may and may not do | [`authority-envelope.md`](authority-envelope.md) |
| 4 | How it would be checked, agreed **before** the run | [`review-contract.md`](review-contract.md) |
| 5 | The run, from prompt 3 in [`prompts.md`](prompts.md), written by the learner with help from Claude's draft | [`summary.md`](runs/claude-2/summary.md), [`totals.md`](runs/claude-2/totals.md), [`reminders.md`](runs/claude-2/reminders.md), [`payment-matches.csv`](runs/claude-2/payment-matches.csv), [`aged-invoices.csv`](runs/claude-2/aged-invoices.csv) |
| 6 | What it read and did | [`record.md`](runs/claude-2/record.md) |
| 7 | The review and verdicts | [`review.md`](review.md) |
| 8 | The worker's job description | [`role-contract.md`](role-contract.md) |

**Proof of the order:** each of these is in the history, oldest first.

| Commit | What |
| --- | --- |
| [`b91abf6`](https://github.com/maryamfaizan53/learn-ai-at-work/commit/b91abf6), 28 December | The brief and the review contract. Neither has changed since. First versions of the concepts and the envelope |
| [`bce9cf9`](https://github.com/maryamfaizan53/learn-ai-at-work/commit/bce9cf9), 30 December | All five concepts approved |
| [`572d76f`](https://github.com/maryamfaizan53/learn-ai-at-work/commit/572d76f), 30 December | The envelope approved, with three added limits |
| [`c7b8a95`](https://github.com/maryamfaizan53/learn-ai-at-work/commit/c7b8a95), 30 December | **The run** |
| [`666a14e`](https://github.com/maryamfaizan53/learn-ai-at-work/commit/666a14e), 30 December | Harbourline's three drafts replaced by one message. The review then found two gaps in it, and they were fixed in the next update |

An earlier trial run, with no person at the stops, is kept in [`runs/claude/`](runs/claude/). It is not the run to audit.

## Who signs what

| Decision | Who | Signed |
| --- | --- | --- |
| The five concepts | Rosa | 30 December 2026, by the learner in role ([check](ksor-check.md)) |
| The role contract | Rosa | 31 December 2026, by the learner in role ([contract](role-contract.md)) |
| The payment matches | Ben | The three proposed payments were confirmed on 30 December 2026, by the learner ([record](runs/claude-2/record.md)) |
| Harbourline's hold | Rosa | Approved on 30 December 2026, by the learner in role. Telling Amira the same day (4.3) is still to do |
| The one Harbourline message | Rosa | Signed on 31 December 2026, by the learner in role. **Not sent:** Rosa tells Amira first, and Ben checks for new payments |
| The call to Harbourline about INV-4193 | Ben, after Rosa's message has gone | **Not made** |
| Each other reminder | Ben, who reads and sends it | Wording approved on 30 December 2026, by the learner. **Not sent** |

## What was checked, and by whom

- **By the learner:** `payment-matches.csv`, with Claude's help on the line-by-line match. The totals: received, applied and open summed in Excel, then the ledger, the overdue total and the invoices with drafts. PAY-9040, PAY-9041 and PAY-9042 in the client's own files. Six more claims, about Harbourline, The Lantern Room, PAY-9037 and Brickyard, which Claude also verified. The decisions after each stage.
- **By Claude, a second way:** the totals to the cent, all 39 ages, and every invoice in the reminders. This was done in a different thread from the run, but by the same AI.
- **By code:** the totals, every age and every payment against the client's files, with the work-checker ([reports](checker/README.md)). Its exceptions are explained there, and the learner still has to look into them.
- **By nobody:** whether earlier reminders were sent, how PAY-9037 was confirmed, payments after 30 October, and where the approved templates are (5.2).

The details and the verdicts are in [`review.md`](review.md).

**Portability:** the same job was run in ChatGPT on 31 December 2026, from the same brief, rules and limits ([files](runs/chatgpt/), [comparison](review.md#chatgpt-the-same-job-checked-against-the-same-contract)). Every payment, open amount and hold test agrees to the cent. The overdue total differs, 18,354.24 against 17,270.18, because ChatGPT counts the disputed invoice. Its Harbourline message is weaker, so the signed one comes from Claude's run. ChatGPT could not open the uploaded files, so the text was pasted in, and it was given decisions already made on the first run.
