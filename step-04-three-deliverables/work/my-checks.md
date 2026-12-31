# My checks — Step 04

> **Claude made these checks in a cloud session.** "I", "by hand" and "yes" below mean Claude, not the learner. **Checked by the learner, and what I looked at:** ______________

- **The grand total, by hand.** Summed the `amount_open` column of `figures.csv` directly: **36,878.25**. This matches the "Grand total" cell on the xlsx's Summary sheet (`Summary!B8`, a `=SUM(...)` formula) and the total in the memo and slides.

- **Three ages, by hand**, worked out from each invoice's due date to 2 November 2026:
  | Invoice | Due date | Days to 2 Nov 2026 | Band shown |
  | --- | --- | --- | --- |
  | INV-4286 (Morning Tide Coffee) | 2026-11-29 | not yet due (−27 days) | Not yet due — agrees |
  | INV-4206 (Pocket Espresso Bar) | 2026-10-04 | 29 days overdue | 1-30 — agrees |
  | INV-4141 (Harbourline Hotels Group) | 2026-08-22 | 72 days overdue | 61-90 — agrees |

- **The payments really were applied.** INV-4240 (paid by PAY-9020) and INV-4254 (paid by PAY-9030) do not appear in `figures.csv` at all — both fully closed. Confirmed against `step-03-first-whole-job/work/claude/payment-matches.csv`: both show `result = matched`.

- **The disputed invoice is on its own line.** INV-4199 (Brickyard Bistro, 1,084.06) appears with `age_band = Disputed` and an empty `days_overdue`, and its 1,084.06 is reported separately in the memo and slides, not folded into any age band total.

- **The sheet uses formulas.** Opened `aged-receivables.xlsx` and recalculated it (I don't have Excel here, so I used LibreOffice Calc to force a recalculation and exported the result): every Summary cell — the five age-band totals, the grand total, and each customer's total and oldest days overdue (`MAXIFS`) — is a formula reading from the Invoices sheet, not a typed number. The recalculated values matched my own hand totals exactly.

- **All three agree.** The grand total (36,878.25), the overdue total (17,765.64), the disputed total (1,084.06) and the top-five customer balances are identical across `aged-receivables.xlsx`, `overdue-memo.docx` and `monday-slides.pptx`, because all three were generated from the same `figures.csv`.

- **Every policy claim in the memo is right.** Checked each citation against `copperleaf/policies/credit-and-collections-policy.md`:
  - Section 4.1: a hold triggers at more than 60 days overdue, or balance more than 10% over the credit limit. Harbourline's oldest invoice is 72 days overdue — triggers the first condition. (Its balance, 10,211.79, is well under its 25,000 limit, so only the days-overdue condition applies, which the memo doesn't overclaim.)
  - Section 4.3: a limit above 10,000 means the Owner is told the same day a hold is proposed. Harbourline's limit is 25,000 — condition applies, as the memo says.
  - Section 5: the reminder schedule's milestones are 7, 21, 35, 45 and 60 days. Pocket Espresso Bar (37 days) has passed the 35-day phone-call point but not the 45-day final notice — matches the memo.

**Corrected on 28 December 2026.** These totals replace the first version (40,048.40). See the correction in `../NOTES.md`. The sheet was recalculated and the memo and slides were opened again after the change.

## The learner's log

*Claude made this list on 31 December 2026 from the step's **Check it** list. The second column says where to look. The last two columns are the learner's, and Claude leaves them empty until the learner sends the words.*

| Check | Where to look | How I checked | Result |
| --- | --- | --- | --- |
| The figures tie out | `checker-figures.md`: 36,878.25 open | | |
| The edges: INV-4197, INV-4247 and INV-4199 | Ctrl+F in `claude/figures.csv` | | |
| Every age, and the rule behind them | `checker-ages.md`: no exceptions | | |
| The sheet uses formulas | Click the grand total in the sheet. Harbourline is 10,211.79 | | |
| Each deliverable matches the checked figures | Total owed 36,878.25 and overdue 17,765.64, in the memo and the slides | | |
| The memo's policy claims hold | Policy 4.1, 4.3 and 5.1 | | |
| All three are still private, and the copies match | Your app. The three artifacts are not made yet | | |
| The fourth rule, before and after | A fresh thread in your project. Not run | | |
