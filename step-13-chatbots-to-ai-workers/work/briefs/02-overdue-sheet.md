# Brief 2: A sheet for Ben (customers with an overdue invoice)

**Rung:** agent. A delegated task with a finished output (a spreadsheet) for review.

## The brief

```text
From step-02-three-deliverables/work/claude/figures.csv, make a spreadsheet of every customer with an overdue invoice, with balance, overdue amount and oldest days overdue, saved as step-13-chatbots-to-ai-workers/work/briefs/02-overdue.xlsx.
```

## The result

Saved as [`02-overdue.xlsx`](02-overdue.xlsx), one sheet, sorted from the oldest invoice down. **Overdue** means `days_overdue` above 0 in `figures.csv`, not counting the disputed invoice. **Balance** is everything the customer still owes, due or not yet due.

| Customer | Balance | Overdue | Overdue invoices | Oldest days overdue |
| --- | ---: | ---: | ---: | ---: |
| C001 Harbourline Hotels Group | 10,211.79 | 10,211.79 | 5 | 72 |
| C009 Pocket Espresso Bar | 339.22 | 339.22 | 2 | 37 |
| C019 Westgate College Catering | 7,538.14 | 5,374.68 | 3 | 36 |
| C030 Seven Bridges Hostel | 341.14 | 341.14 | 1 | 19 |
| C010 Riverside Deli | 1,144.43 | 495.46 | 1 | 17 |
| C024 Maple Court Care Home | 2,417.84 | 1,487.44 | 1 | 16 |
| C025 Fig & Honey Patisserie | 1,316.03 | 708.88 | 2 | 8 |
| C005 Morning Tide Coffee | 1,539.89 | 202.72 | 1 | 5 |
| C018 Station Square Kiosks | 1,277.90 | 281.05 | 1 | 3 |
| **Total (9 customers)** | **26,126.38** | **19,442.38** | **17** | |

Brickyard Bistro (C004) is left off. Its only past-due invoice, INV-4199 (1,084.06), is disputed, and reminders stop while a dispute is open (policy 6.2). The sheet says so in a note under the table.

## The check prompt

```text
Check what you just did. Did you use only the files I named? Name each figure's source. Is anything a guess? Did you change any file I didn't ask for?
```

## The check

- **Only the named file?** Yes. Only `step-02-three-deliverables/work/claude/figures.csv` was read.
- **Source of each figure:** balance is the sum of `amount_open` for the customer. Overdue is the sum of `amount_open` where `days_overdue` > 0 and `disputed` = no. Oldest is the largest `days_overdue`. The sheet's totals are `=SUM()` formulas over those rows.
- **Any guess?** One judgment, labelled here and in the sheet: the disputed invoice is left out of "overdue", as in step 02.
- **Files changed?** Only the new `02-overdue.xlsx`.
- **My own re-add:** the overdue total 19,442.38 matches the overdue total in `step-02-three-deliverables/NOTES.md`. **Source row opened:** Harbourline's INV-4141, 1,414.76 open and 72 days overdue, the oldest on the sheet, as in `figures.csv`.

> ⚠️ **This doesn't match the step's expected figure, and the reason is upstream.** Step 13's "Check your answer" expects **17,765.64 across eight customers**. The 1,676.74 difference is exactly two payments that step 02 left unapplied as "needs a person" (`step-01-first-whole-job/work/claude/payment-matches.csv`):
> - PAY-9038 (Westgate, 2,838.61), which pays INV-4197 (1,395.69, overdue) and INV-4256. See brief 4.
> - PAY-9036 (Station Square, 401.05), which pays INV-4242 (281.05) in full and leaves 120.00 unallocated (policy 8.1). Station Square then drops off the list.
>
> 19,442.38 − 1,395.69 − 281.05 = 17,765.64. The sheet faithfully follows `figures.csv`. If you decide those payments can be applied, `figures.csv` in step 02 is where to fix it, not here.
