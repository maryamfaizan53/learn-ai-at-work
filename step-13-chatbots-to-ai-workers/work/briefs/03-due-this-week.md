# Brief 3 — What falls due this week

**Prompt:** "From figures.csv, list every open invoice that falls due from Monday 2 to Friday 6 November 2026, with customer, amount and due date, and the total."

**Result:**

| Customer | Amount | Due date |
|---|---|---|
| Bluebell Tea House | 100.99 | 2026-11-04 |
| Corner Cup Coffee Co. | 818.52 | 2026-11-06 |

**Total: 919.51**

**Check prompt answer:** Only `figures.csv` was used, filtered to `due_date` between 2026-11-02 and 2026-11-06 inclusive; the total is a plain sum of the two amounts; nothing else changed.

**My own check:** Re-added 100.99 + 818.52 by hand = 919.51. Opened both source rows in `figures.csv` and confirmed the due dates fall inside Monday–Friday that week.
