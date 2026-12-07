# Brief 2: A sheet for Ben

**Prompt:**

> From step-02-three-deliverables/work/claude/figures.csv, make a spreadsheet of every customer with an overdue invoice, with balance, overdue amount and oldest days overdue, saved as step-13-chatbots-to-ai-workers/work/briefs/02-overdue.xlsx.

**Result:** saved as `02-overdue.xlsx`, 9 customers, sorted by overdue amount:

| Customer | Balance | Overdue amount | Oldest days overdue |
|---|---|---|---|
| Harbourline Hotels Group | 10,211.79 | 10,211.79 | 72 |
| Westgate College Catering | 7,538.14 | 5,374.68 | 36 |
| Maple Court Care Home | 2,417.84 | 1,487.44 | 16 |
| Fig & Honey Patisserie | 1,316.03 | 708.88 | 8 |
| Riverside Deli | 1,144.43 | 495.46 | 17 |
| Seven Bridges Hostel | 341.14 | 341.14 | 19 |
| Pocket Espresso Bar | 339.22 | 339.22 | 37 |
| Station Square Kiosks | 1,277.90 | 281.05 | 3 |
| Morning Tide Coffee | 1,539.89 | 202.72 | 5 |

**Flagged assumption:** Brickyard Bistro's INV-4199 (1,084.06) is past its due date (2026-09-30) but is **disputed**. The source file itself excludes disputed invoices from the age bands and leaves `days_overdue` blank for them, consistent with policy 6.2 ("reminders stop for a disputed invoice until the dispute is settled"). I followed that and left Brickyard Bistro out of this overdue list rather than guess a days-overdue figure for a disputed invoice.

**Check (ran the check prompt after):**

- Used only `step-02-three-deliverables/work/claude/figures.csv` — no other file was read.
- Source of every figure: the `amount_open` and `days_overdue` columns of that file, grouped by `customer_id`.
- The one thing that wasn't a plain sum: the decision to exclude the disputed invoice from "overdue" — flagged above, not hidden.
- No file other than `02-overdue.xlsx` and this note was created or changed.

**My own check:** re-ran the aggregation independently; opened `02-overdue.xlsx` and checked Harbourline Hotels Group's row against the three source rows for customer C001 in `figures.csv` by hand — 1,414.76 + 1,115.12 + 2,583.78 + 2,852.39 + 2,245.74 = 10,211.79, matches, and the oldest (72 days, INV-4141) matches too.
