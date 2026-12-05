# Step 04: Fact check of `bank-summary.md`

Every figure and policy claim in the final summary, its source, and how it was confirmed. Figures were re-computed from the source files with a short script, not copied from the draft.

## Figures

| # | In the summary | Source | Confirmed? |
| --- | --- | --- | --- |
| 1 | Total owed 40,048.40 | `figures.csv`, sum of `amount_open`, 43 rows | Yes: 40,048.40 |
| 2 | Not yet due 19,521.96 (48.7%) | `figures.csv`, band "Not yet due" | Yes: 19,521.96; 48.75% |
| 3 | Overdue 19,442.38 (48.5%) | `figures.csv`, bands 1-30 + 31-60 + 61-90 | Yes: 19,442.38; 48.55% |
| 4 | Disputed 1,084.06 (2.7%) | `figures.csv`, INV-4199, `disputed = yes` | Yes: one invoice, 1,084.06; 2.71% |
| 5 | Shares add to 99.9% | 48.7 + 48.5 + 2.7 | Yes: rounding only; unrounded shares add to 100% |
| 6 | 1 to 30 days 12,722.96 | `figures.csv`, band "1-30" | Yes |
| 7 | 31 to 60 days 5,304.66 | `figures.csv`, band "31-60" | Yes |
| 8 | 61 to 90 days 1,414.76 | `figures.csv`, band "61-90" | Yes: one invoice, INV-4141 |
| 9 | Over 90 days 0.00 | `figures.csv`, no row over 90 days (highest is 72) | Yes |
| 10 | About two thirds (65%) of overdue is under 31 days | 12,722.96 ÷ 19,442.38 | Yes: 65.4% |
| 11 | Unallocated: eight payments, 5,583.37 | `step-01-first-whole-job/work/claude/summary-for-rosa.md`, PAY-9035 to PAY-9042 | Yes: 50.49 + 401.05 + 495.46 + 2,838.61 + 792.45 + 152.91 + 640.00 + 212.40 = 5,583.37 |
| 12 | Harbourline owes 10,211.79 | `figures.csv`, C001: INV-4141, 4161, 4193, 4207, 4238 | Yes; also matches Step 00's check of `invoices.csv` |
| 13 | Harbourline is the largest exposure | `figures.csv`, balance by customer | Yes: next are Westgate College Catering 7,538.14 and The Lantern Room 6,484.91 |
| 14 | 25.5% of the total | 10,211.79 ÷ 40,048.40 | Yes: 25.50% |
| 15 | Credit limit 25,000 | `customers.csv`, C001 | Yes (the current customer list, not the superseded archive sheet) |
| 16 | 41% of limit used | 10,211.79 ÷ 25,000 | Yes: 40.8% |
| 17 | Oldest invoice 72 days overdue, 1,414.76, the whole 61-90 band | `figures.csv`, INV-4141 | Yes |

## Policy claims

| # | In the summary | Policy section | Confirmed? |
| --- | --- | --- | --- |
| 18 | Version 4.0, effective 1 March 2026 | Header table | Yes |
| 19 | 30-day terms for every account | 2.1, 2.2 | Yes |
| 20 | Reminders at 7, 21, 35 days; final notice signed by the Finance Manager at 45; hold at 60 | 5.1 | Yes, all five rows |
| 21 | Hold when any invoice is more than 60 days overdue or the balance is more than 10% over the limit; no new orders on credit | 4.1, 4.2 | Yes |
| 22 | Only the Finance Manager can lift a hold | 4.4 | Yes |
| 23 | Disputed invoices aren't chased; the customer's other invoices still are | 6.2 | Yes |
| 24 | Harbourline's 72-day invoice meets the hold trigger | 4.1 (72 > 60) | Yes |
| 25 | Hold is the Finance Manager's decision; Owner told the same day for limits above 10,000 | 4.3 | Yes. The summary does not say a hold was placed: no file shows one (`customers.csv` says "Active - under review"). |
| 26 | Unallocated payments are held until a person confirms them | 8.1, 8.2 | Yes |

## Nothing extra

No figure or claim in the summary was left untraced. One wording was removed during the rounds ("Two thirds" stated as if exact).

## Human check

Prepared and traced by Claude in a cloud session. The human check is still to do: the step says only a person can sign this line, so it is left blank for the learner.

Checked by ____________________, ____ 2026
