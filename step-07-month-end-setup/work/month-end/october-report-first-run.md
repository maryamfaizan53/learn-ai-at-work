# Copperleaf month-end receivables report

> **Before any correction:** the same script, run with an empty `corrections.csv`. Made again on 28 December 2026 with the corrected script. The first version said 40,048.40 and is in the Git history.

Run date: 2026-11-02. Inputs: copperleaf/invoices.csv, copperleaf/payments-week-44.csv, copperleaf/customers.csv, copperleaf/policies/credit-and-collections-policy.md (Version 4.0), step-07-month-end-setup/work/month-end/corrections.csv.

**Total open (including disputed): 36878.25**

## Age bands

| Band | Total |
|---|---|
| Not yet due | 18028.55 |
| 1-30 | 12441.91 |
| 31-60 | 3908.97 |
| 61-90 | 1414.76 |
| Over 90 | 0.00 |

**Disputed total: 1084.06**

## Unallocated payments

Total unallocated: 2413.22

| Payment | Payer | Amount | Reference |
|---|---|---|---|
| PAY-9040 | Quarry Lane Café | 152.91 | INV-4122 |
| PAY-9041 | KESTREL EVENTS LTD | 640.00 | KESTREL 2211 |
| PAY-9036 | Station Square Kiosks | 120.00 | INV-4242 (excess of an overpayment) |
| PAY-9037 | Riverside Deli | 495.46 | OCT STATEMENT |
| PAY-9042 | Little Fern Café | 212.40 | INV-9999 |
| PAY-9039 | Sunny Side Diner | 792.45 | INV-4215 |

## Applied, for Ben to confirm

| Payment | Payer | Amount | Invoice | Why |
|---|---|---|---|---|
| PAY-9035 | Bluebell Tea House | 50.49 | INV-4247 | part payment: 50.50 stays open |
| PAY-9036 | Station Square Kiosks | 401.05 | INV-4242 | overpayment: 120.00 is unallocated |

## Five largest balances

| Customer | Balance | Credit limit |
|---|---|---|
| Harbourline Hotels Group | 10211.79 | 25000 |
| The Lantern Room | 6484.91 | 7000 |
| Westgate College Catering | 4699.53 | 15000 |
| Maple Court Care Home | 2417.84 | 7000 |
| Saltmarsh Inn | 2157.01 | 10000 |

## Accounts meeting the hold rule (policy 4.1)

| Customer | Balance | Credit limit | Why |
|---|---|---|---|
| Harbourline Hotels Group | 10211.79 | 25000 | invoice more than 60 days overdue |

## Invoices at the 45-day final-notice stage or beyond

| Invoice | Customer | Days overdue | Amount open |
|---|---|---|---|
| INV-4141 | Harbourline Hotels Group | 72 | 1414.76 |
| INV-4161 | Harbourline Hotels Group | 58 | 1115.12 |
