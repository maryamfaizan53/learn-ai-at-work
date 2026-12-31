# Checker report: allocations in step-18-review-contract/work/run/payment-matches.csv

Made by `the work-checker skill (scripts/check.py)` on 2026-12-31 15:04. It is a fixed set of rules, with no AI in it: the same files always give the same report. Don't edit this file; run the checker again instead.

**Inputs:** matches: `step-18-review-contract/work/run/payment-matches.csv`; payments: `copperleaf/payments-week-44.csv`; invoices: `copperleaf/invoices.csv` (open = amount minus amount_paid)

## Exceptions to look into (2)

- [ ] INV-9999 isn't in the invoices file
- [ ] INV-4256 INV-4197 isn't in the invoices file

## Results

| Measure | Result |
| --- | --- |
| Payments in the payments file | 42, totalling 31,367.91 |
| Payments with something applied | 42, applying 29,450.15 |
| Payments with nothing applied | 0: none |

## Files read

Each file's size, line count and fingerprint, so you can confirm the checker read your copy:

- `step-18-review-contract/work/run/payment-matches.csv`: 4,589 bytes, 43 lines, sha256 e880a3174684
- `copperleaf/payments-week-44.csv`: 3,018 bytes, 43 lines, sha256 d1fbe45049f3
- `copperleaf/invoices.csv`: 10,292 bytes, 188 lines, sha256 d4970b9fd3cd

Seal (lets `stepcheck` confirm this report is unedited): 03f68f2a5d76de4d
