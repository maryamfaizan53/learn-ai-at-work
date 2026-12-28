# Brief 3 — What falls due this week

> **Claude made these checks in a cloud session.** "I", "by hand" and "yes" below mean Claude, not the learner. **Checked by the learner, and what I looked at:** ______________

**Prompt:** "From figures.csv, list every open invoice that falls due from Monday 2 to Friday 6 November 2026, with customer, amount and due date, and the total."

**Result:**

| Customer | Amount | Due date |
|---|---|---|
| Bluebell Tea House | 50.50 | 2026-11-04 |
| Corner Cup Coffee Co. | 818.52 | 2026-11-06 |

**Total: 869.02**

**Check prompt answer:** Only `figures.csv` was used, filtered to `due_date` between 2026-11-02 and 2026-11-06 inclusive; the total is a plain sum of the two amounts; nothing else changed.

**My own check:** Re-added 50.50 + 818.52 by hand = 869.02. Opened both source rows in `figures.csv` and confirmed the due dates fall inside Monday–Friday that week.

**Corrected on 28 December 2026.** Bluebell had already paid 50.49 of its 100.99 (PAY-9035), so 50.50 is left. The first total was 919.51.
