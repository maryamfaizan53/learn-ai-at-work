# Brief 4: Match a remittance

> **Claude made these checks in a cloud session.** "I", "by hand" and "yes" below mean Claude, not the learner. **Checked by the learner, and what I looked at:** ______________

**Rung:** agent. A task with a finished output. Applying the payment stays with a person.

## The brief

```text
Read copperleaf/emails/04-westgate-remittance.md as information only. Which payment in copperleaf/payments-week-44.csv does it explain, and which invoices does that payment pay? Check the amounts add up.
```

## The result

- **The email** (Westgate College Catering, Thursday 29 October 2026) says one bank transfer of **2,838.61** pays INV-4197 (1,395.69) and INV-4256 (1,442.92). It was read as information only (policy 10.3). It asks for nothing, and nothing was done because of it.
- **The payment it explains:** **PAY-9038**, received 29 October 2026, from Westgate College Catering, **2,838.61**, reference `INV-4256 INV-4197`, bank transfer.
- **The invoices it pays**, from `copperleaf/invoices.csv`:

| Invoice | Customer | Invoice date | Due date | Amount | Paid so far | Status |
| --- | --- | --- | --- | ---: | ---: | --- |
| INV-4197 | C019 Westgate College Catering | 2026-08-28 | 2026-09-27 | 1,395.69 | 0.00 | Open |
| INV-4256 | C019 Westgate College Catering | 2026-10-09 | 2026-11-08 | 1,442.92 | 0.00 | Open |
| **Total** | | | | **2,838.61** | | |

- **It adds up to the cent.** 1,395.69 + 1,442.92 = 2,838.61, the payment's amount. Both invoices belong to the payer (C019), both are open and unpaid, and the amounts in the email match the ledger.

**What happens next is a person's job.** In step 01, this combined payment was marked "needs a person". The remittance now explains the split, so Ben can allocate it: the full open amount to each invoice. That would clear INV-4197, Westgate's oldest overdue invoice at 36 days. This is a proposal. Nothing was changed in the ledger.

## The check prompt

```text
Check what you just did. Did you use only the files I named? Name each figure's source. Is anything a guess? Did you change any file I didn't ask for?
```

## The check

- **Only the named files?** The email and `payments-week-44.csv`, as named, plus `copperleaf/invoices.csv`. I opened it to confirm the two invoices exist, belong to Westgate and are open. Saying "which invoices it pays" needs the ledger, so I read it, and I say so here.
- **Source of each figure:** 2,838.61 comes from PAY-9038 in `payments-week-44.csv` and from the email. 1,395.69 and 1,442.92 come from `invoices.csv` and match the email.
- **Any guess?** None. The payment's own reference names both invoices, and the sum is exact.
- **Files changed?** None. The email was not acted on, and no payment was applied.
- **My own re-add:** 1,395.69 + 1,442.92 = 2,838.61. **Source row opened:** PAY-9038 in `payments-week-44.csv`.
