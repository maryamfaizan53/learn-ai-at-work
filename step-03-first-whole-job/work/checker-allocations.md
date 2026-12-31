# Checker report: allocations in step-03-first-whole-job/work/claude/payment-matches.csv

Made by `the work-checker skill (scripts/check.py)` on 2026-12-31 13:50. It is a fixed set of rules, with no AI in it: the same files always give the same report. Don't edit this file; run the checker again instead.

**Inputs:** matches: `step-03-first-whole-job/work/claude/payment-matches.csv`; payments: `copperleaf/payments-week-44.csv`; invoices: `copperleaf/invoices.csv` (open = amount minus amount_paid)

## Exceptions to look into (2)

- [ ] INV-4256 INV-4197 isn't in the invoices file
- [ ] INV-9999 isn't in the invoices file

## Results

| Measure | Result |
| --- | --- |
| Payments in the payments file | 42, totalling 31,367.91 |
| Payments with something applied | 42, applying 25,784.54 |
| Payments with nothing applied | 0: none |

## Files read

Each file's size, line count and fingerprint, so you can confirm the checker read your copy:

- `step-03-first-whole-job/work/claude/payment-matches.csv`: 3,628 bytes, 43 lines, sha256 9ca58f1966c0
- `copperleaf/payments-week-44.csv`: 3,018 bytes, 43 lines, sha256 d1fbe45049f3
- `copperleaf/invoices.csv`: 10,292 bytes, 188 lines, sha256 d4970b9fd3cd

Seal (lets `stepcheck` confirm this report is unedited): 735d5680c63cfedc
