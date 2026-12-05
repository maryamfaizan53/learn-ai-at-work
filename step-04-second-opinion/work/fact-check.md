# Fact-check — bank-summary.md

Every figure and claim in the final summary, traced and confirmed by hand.

| # | Claim in the summary | Source | Confirmed |
| --- | --- | --- | --- |
| 1 | Total owed: 40,048.40 | `figures.csv`, sum of `amount_open` across all 43 rows | Yes — recomputed independently with a Python sum over the CSV: 40048.40. |
| 2 | Overdue: 19,442.38 (48.5% of total) | `figures.csv`, sum of `amount_open` where `disputed = no` and `age_band != Not yet due` | Yes — recomputed: 19442.38. 19442.38 / 40048.40 = 48.54%, rounds to 48.5%. |
| 3 | Not yet due: 19,521.96 | `figures.csv`, sum where `age_band = Not yet due` | Yes. |
| 4 | 1-30 days overdue: 12,722.96 | `figures.csv`, sum where `age_band = 1-30` | Yes. |
| 5 | 31-60 days overdue: 5,304.66 | `figures.csv`, sum where `age_band = 31-60` | Yes. |
| 6 | 61-90 days overdue: 1,414.76 | `figures.csv`, sum where `age_band = 61-90` | Yes. |
| 7 | Over 90 days overdue: 0.00 | `figures.csv`, sum where `age_band = Over 90` | Yes — no rows in this band. |
| 8 | One invoice, 1,084.06, under dispute, reported separately | `figures.csv` row for INV-4199 (`disputed = yes`, amount_open 1084.06) | Yes — exactly one disputed row in the file. |
| 9 | Policy stops chasing a disputed invoice until resolved | `copperleaf/policies/credit-and-collections-policy.md`, section 6.2 | Yes — "Reminders stop for a disputed invoice until the dispute is settled." (Does *not* say the invoice stops being overdue — the summary no longer claims that, after the independent review caught the earlier wording.) |
| 10 | Largest single exposure: Harbourline Hotels Group, 10,211.79 | `figures.csv`, sum of `amount_open` grouped by `customer_name`, Harbourline highest | Yes — recomputed the per-customer totals; Harbourline (10,211.79) is highest, next is Westgate College Catering (7,538.14). |
| 11 | Harbourline's credit limit: 25,000; 10,211.79 is about 41% of it | `copperleaf/customers.csv`, C001 row, `credit_limit` column | Yes — 25000 confirmed in the file; 10211.79 / 25000 = 40.8%, "about 41%" is a fair rounding. |
| 12 | Policy escalation: friendly reminder → second reminder → phone call → final notice → hold, triggered at 60+ days overdue or balance 10%+ over limit | Section 5.1 (reminder schedule table) and section 4.1 (hold trigger) | Yes — both sections confirmed to say exactly this. |
| 13 | Harbourline has an invoice 72 days overdue, past the hold trigger, which needs the Finance Manager's approval | `figures.csv` row for INV-4141 (`days_overdue = 72`); policy section 4.1 (trigger) and 4.3 ("The Credit Controller proposes a hold. The Finance Manager approves it.") | Yes — all three confirmed. The summary does **not** claim whether a hold has actually been placed, since neither source says so (the independent review's second finding). |

**Nothing extra.** Every figure and claim in the final summary appears in this table; nothing was found that couldn't be traced.

---

*Checked by: _____________________ (your name), _____________ (date) — fill in before this goes to Rosa. Everything above was traced and confirmed in this session; the final sign-off is yours to make, per the policy's own rule (section 10.4): "Every piece of work an AI tool prepares is checked by the person who uses it, who stays responsible for it."*
