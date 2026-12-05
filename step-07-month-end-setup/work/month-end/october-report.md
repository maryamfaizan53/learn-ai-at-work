# Copperleaf Supply: month-end receivables report (October 2026)

> **Draft for Rosa's review.** Prepared by the month-end setup. Nothing has been sent, no hold has been placed and no input file has been changed.

- **Run date:** 2026-11-02 (invoices aged as of this date)
- **Policy:** `copperleaf/policies/credit-and-collections-policy.md`, version 4.0
- **Inputs:** `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv`, `copperleaf/customers.csv` (credit limits), `step-07-month-end-setup/work/month-end/corrections.csv` (1 confirmed correction)
- **Payments:** 42 received; 35 applied; 7 unallocated

## Totals

| | Amount |
| --- | ---: |
| **Total open** | **39,552.94** |
| Not yet due | 19,521.96 |
| 1-30 days overdue | 12,227.50 |
| 31-60 days overdue | 5,304.66 |
| 61-90 days overdue | 1,414.76 |
| Over 90 days overdue | 0.00 |
| Disputed (kept out of the bands) | 1,084.06 |

Check: the five bands plus disputed add up to 39,552.94, which equals the total open.

## Disputed invoices

| Invoice | Customer | Due | Open |
| --- | --- | --- | ---: |
| INV-4199 | Brickyard Bistro | 2026-09-30 | 1,084.06 |

## Unallocated payments (policy 8.1: need a person)

| Payment | Received | Payer | Amount | Reference | Why it was not applied |
| --- | --- | --- | ---: | --- | --- |
| PAY-9040 | 2026-10-26 | Quarry Lane Café | 152.91 | INV-4122 | INV-4122 is already paid in the ledger |
| PAY-9035 | 2026-10-27 | Bluebell Tea House | 50.49 | INV-4247 | payment is less than the 100.99 open on INV-4247 |
| PAY-9041 | 2026-10-27 | KESTREL EVENTS LTD | 640.00 | KESTREL 2211 | payer is not a Copperleaf customer |
| PAY-9036 | 2026-10-28 | Station Square Kiosks | 401.05 | INV-4242 | payment is more than the 281.05 open on INV-4242 |
| PAY-9038 | 2026-10-29 | Westgate College Catering | 2,838.61 | INV-4256 INV-4197 | reference names 2 invoices (INV-4256 INV-4197); a payment is applied to one invoice only unless a person confirms |
| PAY-9042 | 2026-10-29 | Little Fern Café | 212.40 | INV-9999 | INV-9999 is not a Copperleaf invoice |
| PAY-9039 | 2026-10-30 | Sunny Side Diner | 792.45 | INV-4215 | INV-4215 is already paid by an earlier payment this week (duplicate) |
| | | **Total** | **5,087.91** | | |

## Corrections applied

| Payment | Invoice | Confirmed by | Date | Note |
| --- | --- | --- | --- | --- |
| PAY-9037 | INV-4220 | Ben | 2026-11-02 | Riverside Deli confirmed by phone that the OCT STATEMENT payment pays INV-4220 |

## Five largest balances against credit limits

| Customer | Balance | Credit limit | Used |
| --- | ---: | ---: | ---: |
| Harbourline Hotels Group (C001) | 10,211.79 | 25,000.00 | 41% |
| Westgate College Catering (C019) | 7,538.14 | 15,000.00 | 50% |
| The Lantern Room (C015) | 6,484.91 | 7,000.00 | 93% |
| Maple Court Care Home (C024) | 2,417.84 | 7,000.00 | 35% |
| Saltmarsh Inn (C007) | 2,157.01 | 10,000.00 | 22% |

## Accounts that meet the hold rule (policy 4.1)

| Customer | Balance | Credit limit | Why |
| --- | ---: | ---: | --- |
| Harbourline Hotels Group (C001) | 10,211.79 | 25,000.00 | INV-4141 is 72 days overdue |

A hold is proposed by Ben and approved by Rosa (policy 4.3); for a limit above 10,000 the Owner is told the same day. This report places no hold.

## Invoices at the final-notice stage (45 or more days overdue, policy 5.1)

| Invoice | Customer | Due | Days overdue | Open | Note |
| --- | --- | --- | ---: | ---: | --- |
| INV-4141 | Harbourline Hotels Group | 2026-08-22 | 72 | 1,414.76 | also past the 60-day hold point |
| INV-4161 | Harbourline Hotels Group | 2026-09-05 | 58 | 1,115.12 |  |

A final notice is drafted by Ben and signed and sent by Rosa (policy 11). This report sends nothing.

## Needs a person

- 7 unallocated payments, 5,087.91 in total: Ben contacts each payer within 5 working days (policy 8.2) and records any confirmed match in `corrections.csv`.
- 1 account(s) meeting the hold rule: Ben proposes, Rosa approves.
- 2 invoice(s) at the final-notice stage: Rosa signs.
- Rosa reviews and approves this report before it is shared.
