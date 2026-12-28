# Weekly receivables run: summary for Rosa

As of Monday 2 November 2026. **TRIAL RUN, DRAFT.** Nothing has been sent, and the ledger has not been changed.

**Files read:** `customers.csv` (current list), `invoices.csv` and `payments-week-44.csv` (week of 26 to 30 October 2026), policy version 4.0 (in force from 1 March 2026), `corrections.csv` (2 November 2026), emails 01, 02 and 04, and the five concepts (all still draft, so each rule was checked against the policy). No two sources gave different values.

## Needs a decision

1. **Harbourline Hotels Group: approve a hold?** INV-4141 is 72 days overdue, past the 60-day limit (4.1). Balance 10,211.79, all of it overdue. Its credit limit is above 10,000, so Amira is told the same day (4.3). It has offered to pay by the end of November or in two halves. A written plan would let you lift the hold (4.4).
2. **Harbourline's other drafts wait for that decision.** The final notice for INV-4161 needs your signature (5.1), and that invoice passes 60 days on Thursday 5 November.
3. **Two proposed allocations** for Ben to confirm: PAY-9035 (part payment, 50.50 stays open on INV-4247) and PAY-9036 (clears INV-4242, 120.00 too much).
4. **1,917.76 is unallocated.** Ben contacts each payer within 5 working days of the payment (8.2):

| Payment | Payer | Unallocated | Why | Contact by |
| --- | --- | ---: | --- | --- |
| PAY-9039 | Sunny Side Diner | 792.45 | INV-4215 was cleared by PAY-9001. Likely a duplicate | Fri 6 Nov |
| PAY-9041 | KESTREL EVENTS LTD | 640.00 | Not a customer, and no invoice named | Tue 3 Nov |
| PAY-9042 | Little Fern Café | 212.40 | INV-9999 is not in the ledger | Thu 5 Nov |
| PAY-9040 | Quarry Lane Café | 152.91 | INV-4122 was already paid | **Today** |
| PAY-9036 | Station Square Kiosks | 120.00 | Overpaid INV-4242 | Wed 4 Nov |

## Totals

| Figure | Amount |
| --- | ---: |
| Payments received (42) | 31,367.91 |
| Applied, including the two proposed | 29,450.15 |
| Still open (39 invoices) | 36,382.79 |
| Overdue, not disputed | 17,270.18 |
| Disputed (INV-4199) | 1,084.06 |

11 invoices have reached a reminder stage. The drafts are in `reminders.md`.

## Not verified

- Whether earlier reminders were sent. No file records them.
- That PAY-9037 was confirmed by phone with the customer. `corrections.csv` says only that it was confirmed.

## Hold test, both rules (4.1)

| Customer | Balance | Limit | Used | Oldest overdue | Result |
| --- | ---: | ---: | ---: | --- | --- |
| Harbourline Hotels Group | 10,211.79 | 25,000 | 40.8% | 72 days | **Meets the rule, by age** |
| The Lantern Room | 6,484.91 | 7,000 | 92.6% | Not overdue | No hold |

The Lantern Room is the closest of all 19 customers to its limit. No customer is over.
