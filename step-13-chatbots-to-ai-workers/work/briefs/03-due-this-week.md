# Brief 3: What falls due this week

**Prompt:**

> From figures.csv, list every open invoice that falls due from Monday 2 to Friday 6 November 2026, with customer, amount and due date, and the total.

**Result:**

| Customer | Amount | Due date | Invoice |
|---|---|---|---|
| Bluebell Tea House | 100.99 | 2026-11-04 | INV-4247 |
| Corner Cup Coffee Co. | 818.52 | 2026-11-06 | INV-4251 |

**Total: 919.51**

**Check (ran the check prompt after):**

- Used only `step-02-three-deliverables/work/claude/figures.csv`.
- Source of every figure: the `due_date` and `amount_open` columns, filtered to 2026-11-02 through 2026-11-06 inclusive.
- Nothing here is a guess — a direct date-range filter and a sum of two rows.
- No file other than this one was created or changed.

**My own check:** re-ran the date filter independently and got the same 2 invoices; opened `figures.csv` directly and confirmed both rows' due dates and amounts by eye. 100.99 + 818.52 = 919.51, checks out.

**Note:** this is the brief that gets handed off to run unattended in instruction 5 — its result here is the baseline to compare the hand-off against.
