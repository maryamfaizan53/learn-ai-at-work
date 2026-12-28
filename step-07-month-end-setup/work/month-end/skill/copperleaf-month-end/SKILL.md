---
name: copperleaf-month-end
description: Build Copperleaf's month-end receivables report from the ledger, this week's payments, and any confirmed corrections.
---

1. Read `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv`, `copperleaf/customers.csv`, and `step-07-month-end-setup/work/month-end/corrections.csv`.
2. Apply any row in corrections.csv first: a confirmed-by-a-person payment-to-invoice match always counts, even if the reference text doesn't name the invoice.
3. For every other payment, match it only if the reference names exactly one Copperleaf invoice number (or a combined reference naming several), the payer matches the invoice's customer, and the amount matches the open balance exactly. If only the amount differs, apply it up to the open balance, list it for Ben to confirm, and leave any excess unallocated. Anything else is unallocated — never guessed (policy 8).
4. Age every invoice that is still open as of the run date. Disputed invoices are reported on their own, never placed in an age band (policy 6.2).
5. Flag any account with an invoice more than 60 days overdue, or more than 10% over its credit limit as meeting the hold rule (policy 4.1) — this is a proposal for a person to approve, never an automatic hold.
6. Write `work/month-end/october-report.md` with the run date and inputs at the top, then: total open, age-band totals, disputed total, unallocated payments, the five largest balances against credit limits, hold-rule accounts, and invoices at 45+ days overdue. Never send anything — this is a draft for Rosa to check.
