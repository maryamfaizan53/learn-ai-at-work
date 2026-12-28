# Claims, sorted and checked

> **Claude made these checks in a cloud session.** "I", "by hand" and "yes" below mean Claude, not the learner. **Checked by the learner, and what I looked at:** ______________

| Claim | Type | Evidence | Checked? |
|---|---|---|---|
| Harbourline's open balance is 10,211.79 | Fact from a file | `figures.csv`, C001's 5 open invoices (1414.76+1115.12+2583.78+2852.39+2245.74) | Yes — added up by hand, matches. |
| Harbourline's credit limit is 25,000 | Fact from a file | `customers.csv`, C001 row, column `credit_limit` | Yes. |
| The balance (10,211.79) is under the limit (25,000), about 41% of it | Inference | Division of the two facts above | Yes — not over the limit; the 10%-over-limit half of 4.1 is not what's triggering this. |
| Harbourline's oldest open invoice (INV-4141) is 72 days overdue as of 2 Nov 2026 | Fact from a file | `figures.csv`, due date 2026-08-22, days_overdue column = 72 | Yes — worked out by hand (2026-08-22 to 2026-11-02 = 72 days), matches the file. |
| Harbourline's account status is "Active - under review" | Fact from a file | `customers.csv`, C001's status column | Yes — not yet on hold. |
| The 60-day half of the hold rule is met (72 > 60) | Inference | Policy 4.1 + the 72-day fact above | Yes. |
| Harbourline expects to pay all open invoices by end of November, and offers a two-part plan | What Harbourline says, not a checked fact | `copperleaf/emails/01-harbourline-payment-delay.md` | Marked as an unverified claim from the customer — there is no way to check it will happen. |
| Harbourline's three hotels are fully booked through December and rely on weekly orders | What Harbourline says, not a checked fact | Same email | Same — Harbourline's own stated reason, not verified. |
| Station Square Kiosks (C018) is also more than 60 days overdue | Looked like a fact, turned out false (the trap) | `copperleaf/invoices.csv` shows INV-4118 (due 2026-08-09, amount_paid 0.00, status "Open") which would be 85 days overdue as of 2 Nov 2026 — **but** `payments-week-44.csv` has PAY-9016 (29 Oct 2026, Station Square Kiosks, 511.09, reference INV-4118), the exact amount, matching that exact invoice. | Checked and rejected: once this week's payment is applied, INV-4118 is paid in full and not overdue at all. `figures.csv` already leaves INV-4118 out for this reason. A careless reading of raw `invoices.csv` alone, ignoring this week's payments, would wrongly flag Station Square the same way as Harbourline. |
| Credit limit above 10,000 means the Owner must be told the same day a hold is proposed | Fact from the policy | Policy 4.3 | Yes — Harbourline's limit (25,000) is above 10,000. |
| Only the Finance Manager may lift a hold, once the cause is cleared or a written payment plan is agreed | Fact from the policy | Policy 4.4 | Yes. |
