# Hand-off result: what falls due this week

Run unattended at 2026-12-06T21:17:54Z, as a scheduled task fired 3 minutes after being handed off, with no one watching.

**Instruction run:** From step-02-three-deliverables/work/claude/figures.csv, list every open invoice that falls due from Monday 2 to Friday 6 November 2026, with customer, amount and due date, and the total.

**Result:**

| Customer | Amount | Due date | Invoice |
|---|---|---|---|
| Bluebell Tea House | 100.99 | 2026-11-04 | INV-4247 |
| Corner Cup Coffee Co. | 818.52 | 2026-11-06 | INV-4251 |

**Total: 919.51**

**Check:**

- Used only `step-02-three-deliverables/work/claude/figures.csv` — the same single source as the original brief.
- Source of every figure: the `due_date` and `amount_open` columns, filtered to 2026-11-02 through 2026-11-06 inclusive.
- Nothing here is a guess.
- No file other than this one was created or changed.
- Nothing was sent anywhere; nothing was committed or pushed.
