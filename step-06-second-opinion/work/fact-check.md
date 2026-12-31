# Fact-check — bank-summary.md

> **Claude made these checks in a cloud session.** "I", "by hand" and "yes" below mean Claude, not the learner. **Checked by the learner, and what I looked at:** ______________

Every figure and claim in the final summary, traced and confirmed by hand.

| # | Claim in the summary | Source | Claude traced it | Confirmed by me |
| --- | --- | --- | --- | --- |
| 1 | Total owed: 36,878.25 | `figures.csv`, sum of `amount_open` across all 40 rows | Yes — recomputed independently with a Python sum over the CSV: 36878.25. | |
| 2 | Overdue: 17,765.64 (48.2% of total) | `figures.csv`, sum of `amount_open` where `disputed = no` and `age_band != Not yet due` | Yes — recomputed: 17765.64. 17765.64 / 36878.25 = 48.17%, rounds to 48.2%. | |
| 3 | Not yet due: 18,028.55 | `figures.csv`, sum where `age_band = Not yet due` | Yes. | |
| 4 | 1-30 days overdue: 12,441.91 | `figures.csv`, sum where `age_band = 1-30` | Yes. | |
| 5 | 31-60 days overdue: 3,908.97 | `figures.csv`, sum where `age_band = 31-60` | Yes. | |
| 6 | 61-90 days overdue: 1,414.76 | `figures.csv`, sum where `age_band = 61-90` | Yes. | |
| 7 | Over 90 days overdue: 0.00 | `figures.csv`, sum where `age_band = Over 90` | Yes — no rows in this band. | |
| 8 | One invoice, 1,084.06, is under dispute, included in the total but held out of the bands and overdue figure | `figures.csv` row INV-4199 (Brickyard Bistro, `disputed = yes`, amount_open 1084.06) | Yes — exactly one disputed row in the file. | |
| 9 | Policy stops reminders on a disputed invoice until resolved, and it's past its own due date | `copperleaf/policies/credit-and-collections-policy.md`, section 6.2; INV-4199's due date (2026-09-30) vs. the report date (2 Nov 2026) | Yes — section 6.2: "Reminders stop for a disputed invoice until the dispute is settled." The due date is 33 days before the report date, so it is also past due, which the summary states without claiming the policy calls it "overdue." | |
| 10 | Largest single exposure: Harbourline Hotels Group, 10,211.79 | `figures.csv`, sum of `amount_open` grouped by `customer_name` | Yes — recomputed per-customer totals: Harbourline 10,211.79, next highest The Lantern Room 6,484.91, then Westgate College Catering 4,699.53. Harbourline is highest. | |
| 11 | Harbourline's credit limit: 25,000; 10,211.79 is about 41% of it | `copperleaf/customers.csv`, Harbourline's row, `credit_limit` column | Yes — 25000 confirmed in the file; 10211.79 / 25000 = 40.85%, "about 41%" is a fair rounding. | |
| 12 | Harbourline's invoice INV-4141, 1,414.76, is 72 days overdue | `figures.csv` row INV-4141 (`days_overdue = 72`, `amount_open = 1414.76`) | Yes — both figures confirmed directly from the row. | |
| 13 | 72 days overdue is already past the policy's 60-day hold trigger | Policy section 4.1 | Yes — section 4.1 names 60+ days overdue as a hold trigger; 72 > 60. | |
| 14 | Policy escalation: reminders before a hold, triggered at 60+ days overdue or balance 10%+ over limit | Policy sections 5.1 (reminder schedule) and 4.1 (hold trigger) | Yes — both sections confirmed to say exactly this. | |

**Nothing extra.** Every figure and claim in the final summary appears in this table; nothing was found that couldn't be traced.

---

*Checked by: _____________________ (your name), _____________ (date) — fill in before this goes to Rosa. Everything above was traced and confirmed in this session; the final sign-off is yours to make, per the policy's own rule (section 10.4): "Every piece of work an AI tool prepares is checked by the person who uses it, who stays responsible for it."*

*Figures updated on 28 December 2026, after `figures.csv` was corrected in step 4. Rows 1 to 6 and 10 were worked out again.*
