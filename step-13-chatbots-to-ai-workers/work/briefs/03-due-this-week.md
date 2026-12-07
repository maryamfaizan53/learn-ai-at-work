# Brief 3: What falls due this week

**Rung:** agent. This is the brief that instruction 5 hands off to run on its own.

## The brief

```text
From figures.csv, list every open invoice that falls due from Monday 2 to Friday 6 November 2026, with customer, amount and due date, and the total.
```

## The result

From `step-02-three-deliverables/work/claude/figures.csv` (rows with a `due_date` from 2026-11-02 to 2026-11-06):

| Invoice | Customer | Amount open | Due date |
| --- | --- | ---: | --- |
| INV-4247 | C016 Bluebell Tea House | 100.99 | Wednesday 4 November 2026 |
| INV-4251 | C026 Corner Cup Coffee Co. | 818.52 | Friday 6 November 2026 |
| **Total** | | **919.51** | |

No invoice falls due on 2, 3 or 5 November.

## The check prompt

```text
Check what you just did. Did you use only the files I named? Name each figure's source. Is anything a guess? Did you change any file I didn't ask for?
```

## The check

- **Only the named file?** Yes. The brief says "figures.csv", which I took to mean the step 02 file every later step uses (`step-02-three-deliverables/work/claude/figures.csv`).
- **Source of each figure:** `amount_open` and `due_date` from those two rows. The total is their sum.
- **Any guess?** None in the list. I checked the weekdays against a 2026 calendar.
- **Files changed?** None.
- **My own re-add:** 100.99 + 818.52 = 919.51. **Source row opened:** INV-4251, invoiced 7 October, due 6 November (30 days, policy 2.1), 818.52 open, as in `figures.csv` and `copperleaf/invoices.csv`.

> ⚠️ **This differs from the step's expected 869.02, for the same upstream reason as brief 2.** Bluebell paid **50.49** against INV-4247 last week (PAY-9035), a part payment. Step 01 marked it "needs a person" and step 02 didn't apply it, so `figures.csv` still shows 100.99. Applied, INV-4247 has **50.50** left and the week's total is **869.02**. Keep this in mind in instruction 5: the hand-off should come back with 919.51 if it reads the same `figures.csv`.
