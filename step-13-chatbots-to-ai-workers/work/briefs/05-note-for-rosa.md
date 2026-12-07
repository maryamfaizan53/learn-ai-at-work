# Brief 5: A note for Rosa

**Prompt:**

> Write a half-page note to Rosa on what the four briefs above found, citing each file. Save it as step-13-chatbots-to-ai-workers/work/briefs/05-note-for-rosa.md.

**Result:**

---

**To:** Rosa, Finance Manager
**From:** Receivables desk
**Date:** Monday 2 November 2026
**Re:** Four quick checks on receivables

Hi Rosa,

Four quick things from this week's data:

**1. Total credit exposure we're carrying.** Across all 30 customers, our combined credit limits add up to **198,500.00** (source: `copperleaf/customers.csv`). This is the ceiling, not what's actually owed — just useful context for how much headroom the book runs.

**2. Overdue customers, for Ben.** Nine customers currently have an overdue invoice, led by Harbourline Hotels Group (10,211.79 overdue, oldest invoice 72 days past due) and Westgate College Catering (5,374.68 overdue, oldest 36 days). Full list with balance, overdue amount and oldest days overdue is in `briefs/02-overdue.xlsx` (source: `step-02-three-deliverables/work/claude/figures.csv`). One note: Brickyard Bistro's INV-4199 (1,084.06) is also past due but is disputed, so it's deliberately left off this list per policy 6.2.

**3. What's due this coming week.** Only two invoices fall due between Monday 2 and Friday 6 November: Bluebell Tea House (100.99, due 11/04) and Corner Cup Coffee Co. (818.52, due 11/06) — total **919.51** (source: `step-02-three-deliverables/work/claude/figures.csv`).

**4. Westgate's remittance, matched.** Their email about a 2,838.61 transfer matches PAY-9038 in this week's payments file exactly, covering INV-4197 and INV-4256 (source: `copperleaf/emails/04-westgate-remittance.md` and `copperleaf/payments-week-44.csv`). No action needed — it's already fully explained.

Happy to go deeper on any of these.

---

**Check (ran the check prompt after):**

- Used only the four briefs' own results above, and cited each source file — nothing new was looked up.
- Every figure here traces straight back to briefs 1-4; nothing is a guess.
- No file other than this note was created or changed.

**My own check:** compared each figure in this note against its brief file (01 through 04) line by line — all match exactly.
