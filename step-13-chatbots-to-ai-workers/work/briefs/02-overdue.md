# Brief 2 — A sheet for Ben

**Prompt:** "From step-02-three-deliverables/work/claude/figures.csv, make a spreadsheet of every customer with an overdue invoice, with balance, overdue amount and oldest days overdue, saved as step-13-chatbots-to-ai-workers/work/briefs/02-overdue.xlsx."

**Result:** `02-overdue.xlsx` — 9 customers with at least one overdue invoice, sorted by overdue amount, largest first:

| Customer | Balance | Overdue amount | Oldest days overdue |
|---|---|---|---|
| Harbourline Hotels Group | 10211.79 | 10211.79 | 72 |
| Westgate College Catering | 7538.14 | 5374.68 | 36 |
| Maple Court Care Home | 2417.84 | 1487.44 | 16 |
| Fig & Honey Patisserie | 1316.03 | 708.88 | 8 |
| Riverside Deli | 1144.43 | 495.46 | 17 |
| Seven Bridges Hostel | 341.14 | 341.14 | 19 |
| Pocket Espresso Bar | 339.22 | 339.22 | 37 |
| Station Square Kiosks | 1277.90 | 281.05 | 3 |
| Morning Tide Coffee | 1539.89 | 202.72 | 5 |

**Flagged assumption:** Brickyard Bistro has one invoice (INV-4199, 1,084.06) that is past its due date but marked disputed — it's deliberately left off this list, matching policy 6.2 (reminders stop for a disputed invoice) and matching how `figures.csv` itself treats it (`disputed = yes`, no `days_overdue` value).

**Check prompt answer:** Only `figures.csv` was used; "balance" is each customer's full open-invoice total, "overdue amount" is only the overdue portion — both sums, not guesses; nothing else changed.

**My own check:** Re-added Harbourline's row by hand from `figures.csv` (5 invoices, matches 10,211.79 for both columns since all 5 are overdue) and opened the source rows for Westgate College Catering to confirm 36 days is its oldest.
