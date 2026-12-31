# Checker report: figures in step-24-capstone/work/runs/claude-2/totals.md

Made by `the work-checker skill (scripts/check.py)` on 2026-12-31 12:10. It is a fixed set of rules, with no AI in it: the same files always give the same report. Don't edit this file; run the checker again instead.

**Inputs:** document: `step-24-capstone/work/runs/claude-2/totals.md`; checked against: `step-24-capstone/work/runs/claude-2/aged-invoices.csv`; checked against: `step-24-capstone/work/runs/claude-2/payment-matches.csv`; checked against: `copperleaf/invoices.csv`; checked against: `copperleaf/payments-week-44.csv`; checked against: `copperleaf/customers.csv`

## Exceptions to look into (10)

- [ ] 10,211.79 in the document doesn't match any figure, total or group total in the checked files
- [ ] 1,880.25 in the document doesn't match any figure, total or group total in the checked files
- [ ] 1,539.89 in the document doesn't match any figure, total or group total in the checked files
- [ ] 339.22 in the document doesn't match any figure, total or group total in the checked files
- [ ] 648.97 in the document doesn't match any figure, total or group total in the checked files
- [ ] 6,484.91 in the document doesn't match any figure, total or group total in the checked files
- [ ] 996.85 in the document doesn't match any figure, total or group total in the checked files
- [ ] 4,699.53 in the document doesn't match any figure, total or group total in the checked files
- [ ] 2,417.84 in the document doesn't match any figure, total or group total in the checked files
- [ ] 1,316.03 in the document doesn't match any figure, total or group total in the checked files

## Results

| Figure in the document | Where it comes from |
| --- | --- |
| 31,367.91 | the total of `amount` in `step-24-capstone/work/runs/claude-2/payment-matches.csv` |
| 29,450.15 | the total of `applied` in `step-24-capstone/work/runs/claude-2/payment-matches.csv` |
| 1,917.76 | the total of `unallocated` in `step-24-capstone/work/runs/claude-2/payment-matches.csv` |
| 65,832.94 | the total of `amount` where `status` is Disputed, Open in `copperleaf/invoices.csv` |
| 36,382.79 | the total of `open` in `step-24-capstone/work/runs/claude-2/aged-invoices.csv` |
| 18,028.55 | the total of `open` where `band` is Not yet due in `step-24-capstone/work/runs/claude-2/aged-invoices.csv` |
| 11,946.45 | the total of `open` where `band` is 1-30 in `step-24-capstone/work/runs/claude-2/aged-invoices.csv` |
| 3,908.97 | the total of `open` where `band` is 31-60 in `step-24-capstone/work/runs/claude-2/aged-invoices.csv` |
| 1,414.76 | a value in the `open` column of `step-24-capstone/work/runs/claude-2/aged-invoices.csv` |
| 0.00 | a value in the `applied` column of `step-24-capstone/work/runs/claude-2/payment-matches.csv` |
| 1,084.06 | a value in the `open` column of `step-24-capstone/work/runs/claude-2/aged-invoices.csv` |
| 17,270.18 | the total of `open` where `band` is 1-30, 31-60, 61-90 in `step-24-capstone/work/runs/claude-2/aged-invoices.csv` |
| 10,211.79 | **not found in the checked files** |
| 25,000.00 | a value in the `credit_limit` column of `copperleaf/customers.csv` |
| 431.80 | a value in the `open` column of `step-24-capstone/work/runs/claude-2/aged-invoices.csv` |
| 2,500.00 | a value in the `credit_limit` column of `copperleaf/customers.csv` |
| 1,880.25 | **not found in the checked files** |
| 6,000.00 | a value in the `credit_limit` column of `copperleaf/customers.csv` |
| 1,539.89 | **not found in the checked files** |
| 773.13 | a value in the `open` column of `step-24-capstone/work/runs/claude-2/aged-invoices.csv` |
| 8,000.00 | a value in the `credit_limit` column of `copperleaf/customers.csv` |
| 2,157.01 | a value in the `open` column of `step-24-capstone/work/runs/claude-2/aged-invoices.csv` |
| 10,000.00 | a value in the `credit_limit` column of `copperleaf/customers.csv` |
| 339.22 | **not found in the checked files** |
| 1,500.00 | a value in the `credit_limit` column of `copperleaf/customers.csv` |
| 648.97 | **not found in the checked files** |
| 3,000.00 | a value in the `credit_limit` column of `copperleaf/customers.csv` |
| 208.04 | a value in the `open` column of `step-24-capstone/work/runs/claude-2/aged-invoices.csv` |
| 2,000.00 | a value in the `credit_limit` column of `copperleaf/customers.csv` |
| 6,484.91 | **not found in the checked files** |
| 7,000.00 | a value in the `credit_limit` column of `copperleaf/customers.csv` |
| 50.50 | a value in the `open` column of `step-24-capstone/work/runs/claude-2/aged-invoices.csv` |
| 471.09 | a value in the `open` column of `step-24-capstone/work/runs/claude-2/aged-invoices.csv` |
| 996.85 | **not found in the checked files** |
| 4,699.53 | **not found in the checked files** |
| 15,000.00 | a value in the `credit_limit` column of `copperleaf/customers.csv` |
| 2,417.84 | **not found in the checked files** |
| 1,316.03 | **not found in the checked files** |
| 818.52 | a value in the `open` column of `step-24-capstone/work/runs/claude-2/aged-invoices.csv` |
| 596.28 | a value in the `open` column of `step-24-capstone/work/runs/claude-2/aged-invoices.csv` |
| 4,000.00 | a value in the `credit_limit` column of `copperleaf/customers.csv` |
| 341.14 | a value in the `open` column of `step-24-capstone/work/runs/claude-2/aged-invoices.csv` |

## Files read

Each file's size, line count and fingerprint, so you can confirm the checker read your copy:

- `step-24-capstone/work/runs/claude-2/aged-invoices.csv`: 2,812 bytes, 40 lines, sha256 597bbd1c7057
- `step-24-capstone/work/runs/claude-2/payment-matches.csv`: 4,838 bytes, 43 lines, sha256 3690cfc93108
- `copperleaf/invoices.csv`: 10,292 bytes, 188 lines, sha256 d4970b9fd3cd
- `copperleaf/payments-week-44.csv`: 3,018 bytes, 43 lines, sha256 d1fbe45049f3
- `copperleaf/customers.csv`: 3,242 bytes, 31 lines, sha256 cd8c3018e814

Seal (lets `stepcheck` confirm this report is unedited): 18e79a0c667e0507
